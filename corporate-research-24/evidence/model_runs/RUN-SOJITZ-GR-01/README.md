# RUN-SOJITZ-GR-01｜双日：本体/連結人員の分解・持分の近似・商品価格の年度平均

作成：SOJITZ-general-W5（opus/high）、2026-12-06。

## 1. panel_decomposition.py
- 入力：`evidence/model_runs/RUN-TRG-G-01/input_panel.csv`（XFER-general-TRG-W2 が有報から手入力した5社パネル。本runは双日行のみ使用）。
- 実行：`python3 -I panel_decomposition.py evidence/model_runs/RUN-TRG-G-01/input_panel.csv`
- 出力：`panel_decomposition_output.txt`。年次対数変化のOLS傾き（全年・M&A年除外）、長期差分弾性、年別の本体変化と長期増加への寄与、持分の近似（持分比率×総資産）。
- 主結果：年次OLS傾き −0.023（n=15）、連結+10%未満の年のみ 0.061（n=12）、長期差分 0.397（FY2011→FY2025）。本体対数増加の89%がFY2016・FY2020の2年に集中。連結+10%以上の3年（FY2017・FY2023・FY2024）の本体変化は+0.3〜+0.7%。
- 限界：持分の近似値は丸め誤差を含む。人員の定義は「就業人員（出向者除く）」。

## 2. commodity_fy_average.py
- 入力：World Bank Commodity Price Data（Pink Sheet）月次 `CMO-Historical-Data-Monthly.xlsx`（S-SOJITZ-GR-003、原本は保存しない）。
- 実行：`python3 -I commodity_fy_average.py <xlsx>`
- 出力：`commodity_fy_average_output.txt`。4〜3月の会計年度平均（原油平均・豪州一般炭・鉄鉱石・銅）。
- 限界：豪州一般炭は双日の原料炭事業の価格とは異なる代理指標。
