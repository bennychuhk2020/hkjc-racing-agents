from agents.fetch_agent import compute_pure_horse_index

def render_race_markdown_table(race: dict) -> str:
  lines = [
      "| 馬號 | 馬名 | 綜合指數(HRI) | 指數(HI) | 獨贏賠率 | 值博率評估 | 跑法 | 檔位 | 負磅 | 現時評分 | 排位體重 | 體重狀態 | 騎師 | 練馬師 | 6次近績 |",
      "| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
  ]
  for r in race.get("runners", []):
    hi_score = r.get(
        "horse_index",
        compute_pure_horse_index(r, str(race.get("distance", "1400"))),
    )
    odds_val = r.get("win_odds")
    odds_str = f"{odds_val:.1f}" if isinstance(odds_val, (int, float)) else "N/A"
    lines.append(
        f"| {r['no']} | **{r['name']}** | **{r['hri']:.1f}** | **{hi_score:.1f}** "
        f"| {odds_str} | {r['value_label']} | {r['running_style']} | {r['draw']} "
        f"| {r['weight_display']} | {r['rating_display']} | {r['bw_display']} "
        f"| {r.get('bw_status', '待公佈')} | {r['jockey']} | {r['trainer']} | {r['recent_runs']} |"
    )
  return "\n".join(lines)
