# RUN-KAJIMA-ER-01｜鹿島 単体/グループのカテゴリ11・売上・省エネ設計削減量・Scope1+2の変動検定
作成 KAJIMA-equipment-W5・2026-12-06。入力：input.csv（出典：単体売上＝S-KAJIMA-E-001 p.3【提出会社の経営指標等】、連結売上＝RUN-XE-03 input_gcn_sales.csv（S-KAJIMA-E-001等）、単体/グループScope別＝S-GCN-E-001 p.5・p.6、省エネ設計削減量・単体エネルギー＝S-GCN-E-001 p.7。FY2025グループScope1はカーボンニュートラル都市ガス反映値25.5（未反映25.8）。
目的：H-KAJIMA-E-02（K-GCN-E-003の発見元再検証）、H-GCN-E-03（予測1・3）、H-XE-03（予測1）を、仮説作成者が用いていない単体系列・Scope1+2系列で検定する。
実行：python3 run.py > output.txt（標準ライブラリのみ）。n=5（差分n=4）の短系列で統計的有意性は主張しない。
J-STAGE照会：python3 jstage_query.py jstage_counts.csv（S-KAJIMA-ER-001、2026-12-06実行）。
