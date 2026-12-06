# RUN-SOJITZ-ER-01｜双日 Scope1+2の年度変化・調達属性項・電化指標
作成：SOJITZ-equipment-W5（2026-12-06）。標準ライブラリのみ。`python3 -I run.py input.csv > output.json`

- 入力：input.csv（FY2019・FY2020はFY2022有報 PDF p.27 の万t表記＝S-SOJITZ-E-006、CO2のみ・リステート前の版。FY2021〜FY2025は環境データサマリ2025年度 p.1・p.6・p.7＝S-TRG-E-002、★保証系列）。各行の ref 列は対応する M- ID。
- 出力：output.json（年度間差・Scope別寄与、ロケーション−マーケット差＝調達属性項の大きさ、電力使用量・熱量・Scope1の変化率、HFC漏洩のScope1+2比、NOx/SOx変化率）。
- 注意：FY2020→FY2021 は版をまたぐ（FY2024有報の範囲見直し後は2020年度93万t・2021年度94万t、C-TRG-E-006）。電力使用量には自家発電を含むため、Scope2/電力量の比は排出係数ではない。万t表記の丸め誤差（±5kt）を含む。
- 用途：V-SOJITZ-ER-001・003・004・007、H-SOJITZ-ER-01。
