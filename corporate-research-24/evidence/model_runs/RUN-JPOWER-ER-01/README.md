# RUN-JPOWER-ER-01 電源開発：維持更新投資・排出原単位・知識所在の比率計算
- 作成：JPOWER-equipment-W5（opus/high）・2026-12-06。
- 目的：V-JPOWER-ER-001〜004 と報告書（reports/equipment/04_JPOWER.md）で使う比率（既存設備改良工事費/設備投資、石炭1t当たりNOx・SOx・ばいじん・CO2、Scope1+2の前年比、J-STAGE所属件数の領域比）を再現可能にする。
- 入力：`input.csv`（各行に source_id と所在。有報第67〜71期は S-JPOWER-ER-002〜006、第72期 S-PWR-E-011、第73期 S-JPOWER-E-001、第74期 S-PWR-E-010、ESGデータ S-JPOWER-E-002、J-STAGE索引 S-JPOWER-ER-001）。
- 手順：`python3 run.py` → `output.csv`、`output_stdout.txt`。
- 限界：FY2023の既存設備改良工事費は未抽出（欠測、ゼロ扱いしない）。FY2018〜2022の設備投資は「電気事業」一括で発電/送変電の内訳は非開示。J-STAGE件数は所属文字列の部分一致・本文語ヒットで、論文本文は未読（索引観測）。キーワード間の重複があり件数は加算できない。ESGデータは出資比率相当の集計範囲。
