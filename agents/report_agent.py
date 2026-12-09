# Markdown 表頭（在 綜合指數(HRI) 旁新增 指數(HI)）
header = (
    "| 馬號 | 馬名 | 綜合指數(HRI) | 指數(HI) | 獨贏賠率 | 值博率評估 | 跑法 | 檔位 | 負磅 | 現時評分 | 排位體重 | 體重狀態 | 騎師 | 練馬師 | 6次近績 |\n"
    "| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |"
)

# 每匹馬的資料列
hi_val = runner.get("horse_index", compute_pure_horse_index(runner, race.get("distance", "1400")))
row = (
    f"| {runner['no']} | **{runner['name']}** | **{runner['hri']:.1f}** | **{hi_val:.1f}** "
    f"| {odds_str} | {value_tag} | {runner['running_style']} | {runner['draw']} "
    f"| {runner['weight_display']} | {runner['rating_display']} | {runner['bw_display']} "
    f"| {runner.get('bw_status', '待公佈')} | {runner['jockey']} | {runner['trainer']} | {runner['recent_runs']} |"
)
