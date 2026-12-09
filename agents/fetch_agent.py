async def debug_race_9_fetch(
    context: BrowserContext,
    page: Page,
    race_date: str,
    course: str,
    race_no: int = 9,
) -> dict[str, Any] | None:
  """專門針對指定場次（如第 9 場）做多路徑嘗試與除錯記錄。"""
  target_url = build_local_url(race_date=race_date, course=course, race_no=race_no)
  diag: dict[str, Any] = {"race_no": race_no, "target_url": target_url}

  try:
    await page.goto(target_url, wait_until="networkidle", timeout=20000)
    await page.wait_for_timeout(1200)
    await click_local_race_tab(page, race_no)
    await page.wait_for_timeout(1000)

    runners, meta, eval_info = await parse_runners_from_dom(page, course, race_no=race_no)
    diag["dom_url"] = eval_info.get("url")
    diag["detected_race_no"] = meta.get("detected_race_no")
    diag["dom_runner_count"] = len(runners)

    # 只有當頁面確實顯示第 race_no 場，或網址明確包含 RaceNo={race_no} 時才採用
    url_has_race_no = bool(re.search(rf"[?&]race_?no={race_no}\b", str(eval_info.get("url", "")), re.I))
    detected_matches = safe_int(meta.get("detected_race_no"), -1) == race_no
    if runners and (detected_matches or url_has_race_no):
      return {
          "race_type": "local",
          "venue_code": course,
          "race_date_used": race_date,
          "race_time": meta.get("race_time", ""),
          "race_status": meta.get("race_status", "UPCOMING"),
          "race_no": race_no,
          "race_label": f"第{race_no}場",
          "distance": meta.get("distance", ""),
          "course": meta.get("course", "跑馬地" if course == "HV" else "沙田"),
          "class_name": meta.get("class_name", "讓賽"),
          "track_feature": meta.get("track_feature", "標準賽道"),
          "runners": runners,
      }
  except Exception as exc:
    diag["dom_error"] = str(exc)

  # 備援：改走 bet.hkjc.com
  bet_race, bet_info = await fetch_race_via_bet_page(
      context, race_date, course, race_no, race_type="local"
  )
  diag["bet_info"] = bet_info
  diag["bet_runner_count"] = len(bet_race["runners"]) if bet_race else 0
  print(f"[DEBUG Race {race_no}] {json.dumps(diag, ensure_ascii=False)}")
  return bet_race
