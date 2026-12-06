# RUN-SHIMIZU-GR-01｜清水建設 総合層 検証計算（SHIMIZU-general-W5）

- 目的：H-SHIMIZU-G-01 / H-GCN-G-001（建設と投資開発の緩衝）、H-SHIMIZU-G-03（売却と還元）、H-GCN-G-016（特命比率）、H-XG-03（中計実行率）の検証用の算出。
- 入力：
  - `input/shimizu_segments.csv`：セグメント利益（億円）。FY2022・FY2023は S-SHIMIZU-G-002 p.122 の百万円表、FY2024・FY2025は S-SHIMIZU-G-001 セグメント情報（M-SHIMIZU-G-030〜035）、FY2015〜FY2021は C-GCN-G-015（一部は前年比からの逆算値）。
  - `input/shimizu_cash_returns.csv`：連結CF（S-SHIMIZU-G-002 p.96）、政策保有株式売却額（p.20、S-SHIMIZU-G-001 p.20、FY2024は算出）。
  - `input/gcn_panel_RUN-GCN-G-01.csv`：RUN-GCN-G-01 の入力パネルの複製（重複行は run.py で除去）。
- 実行：`python3 -I run.py <このディレクトリ>` → `output/results.txt`
- 結果の要点：[A] r(Δ建設,Δ投資開発)=−0.55（n=10、FY2023を含む）、FY2021除外で−0.11。[B] FY2022→FY2023の連結営業利益−793億円のうち建設＋調整額−865億円、非建設+71億円。[C] 清水固有の特命比率→利益率の先行相関 k=1 −0.28、k=2 +0.31、同年 +0.56。[D] 中計成長投資の経過按分比0.98（M&A枠込み1.35）。
- 限界：逆算値の丸め誤差、小標本、調整額は消去等を含む。
