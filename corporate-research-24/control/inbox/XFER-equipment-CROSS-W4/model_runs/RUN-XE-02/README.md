# RUN-XE-02 設備知識の所在：本体の役割 vs 需要側事業（J-STAGE所属件数）
- 目的：H-PWR-E-12・H-RED-E-09・H-TRG-E-09・H-EIC-E-09・H-PWR-E-05・H-PWR-E-08を、24社と比較対象（ガス3社、他デベロッパー、電力系設備工事会社、日建設計）のJ-STAGE所属件数で横断検定。
- 入力：`input_jstage_affil_counts.csv`（J-STAGE WebAPI service=3のtotalResults、2015〜2025年発行、2026-12-06照会。照会は`query_script_q1.py`・`query_script_q2.py`）、`input_org_roles.csv`（本タスクの役割分類）。ERR_001応答は0件。
- 手順：`python3 run.py`。三菱地所は三菱地所設計を部分一致で含むため差を本体上限として扱う。
- 出力：`output.json`、`output_table.csv`。主要結果は C-XE-006〜009・C-XE-015。
- 限界：所属の部分一致・表記揺れ・共著重複、本文未読、組織規模で未正規化、役割分類は判断。個人名は保存していない。
