# RUN-XG-03 人員の粘着性・自己資本の回復時定数・中計投資の実行率（転用検定）
- タスク：XFER-general-CROSS-W4（opus/high）、2026-12-06
- 検定対象：H-HVC-G-002、H-TRG-G-04、H-HVC-G-009、新規H-XG-03・H-XG-04
- 入力（input/）：`ledger_headcount.csv`、`gcn_panel_RUN-GCN-G-01.csv`、EICパネル2本、`equity_ratio.csv`（東京電力FY2010・FY2011は新規S-XG-002 第91期有報 p.2-3から本タスクで転記、他は台帳のM-ID）、`plan_execution.csv`（既存主張C-HVC-G-013、C-HVC-G-015、C-SANKI-G-056、C-SHIMIZU-G-013、C-OBAYASHI-G-017から転記）
- 手順：`python3 run.py > output.txt`
- 主結果：[A] 人員sd/売上sd 関電工0.15、大成0.20、エクシオ0.35。売上減少年に3%超の人員削減は無いがエクシオFY2022（単体−8.2%）は例外。[B] 東京電力はFY2011 5.1%→FY2013 10.5%に2年で戻ったがFY2012は機構の1兆円出資による。中部は2年で利益回復。[C] 経過按分実行率 HVC 0.29〜0.40、清水0.98、大林0.72。
- 限界：総合建設の年次本体人員は大成の4組のみ。大林の計画期間（5年）は仮定。高砂の実行率は既存推算値（約28%）。東京電力の震災前の自己資本比率は未取得。
