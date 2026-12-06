# RUN-TEPCO-ER-01｜東京電力｜設備層の検証用集計

作成：TEPCO-equipment-W5（2026-12-06）。再現：`python3 -I analysis.py <このディレクトリ>`。

| 部 | 目的 | 入力 | 資料 |
|---|---|---|---|
| A | セグメント別設備投資のPG比率・F&P比率（H-PWR-E-09） | input_capex_segments.csv | S-TEPCO-E-001〜004、S-TEPCO-E-008、S-TEPCO-G-001 |
| B | 所属=東京電力ホールディングス×空調（2016〜2025、149件）の題名分類（H-PWR-E-01予測2、H-XE-01） | input_jstage_hd_hvac_titles_2016_2025.csv | S-TEPCO-ER-001 |
| C | 関電工の2工種合計のアンカー比率と非アンカー工種の伸び（H-XE-04予測3） | input_kandenko_works.csv（RUN-PWR-E-03入力の関電工行） | S-KANDENKO-E-001/005/008 |

参考入力：input_jstage_group_counts.csv（法人10名義×全文語4種）、input_jstage_hd_pg_hvac_by_year.csv、input_jstage_tepco_storage_titles_2012_2020.csv。J-STAGE照会は2026-12-06実施、件数要素なしは0件と解釈。

限界：Bは題名語の正規表現分類で本文未読（分類語彙はanalysis.py内）。所属は文字列一致で共著者を含む。Aは消去前総計を分母とし、FY2018・FY2021〜2023は未抽出。Cは2工種のみで全工種の比率ではない。
