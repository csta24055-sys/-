# RUN-XE-03 運用炭素の会計回路の異業種横断検定
- 目的：(a) Scope2主導（H-EIC-E-07）、(b) カテゴリ11の変動様式（H-GCN-E-01・H-HVC-E-05）、(c) カテゴリ2/設備投資の一定比（H-PWR-E-07）、(d) Scope1+2/Scope3（H-TRS-E-008）を他クラスタに転用。
- 入力：`input_metrics.csv`（evidence/metrics.jsonlから該当IDを抽出した写し）、`input_eic_ghg_vintages.csv`（RUN-EIC-E-03入力の写し）、`input_gcn_sales.csv`（RUN-GCN-E-02入力の写し）。
- 手順：`python3 run.py`。
- 出力：`output.json`。主要結果は C-XE-011〜014。
- 限界：境界・係数基準・算定版が社ごとに異なる。住友商事の値は台帳単位欄がt表記だが千t値（比は不変）。エクシオのカテゴリ11は版の異なる値を連結している。
