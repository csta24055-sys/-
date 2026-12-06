# RUN-KANDENKO-GR-01 関電工｜作成者未使用期間での共通仮説・改訂仮説の点検
- タスク：KANDENKO-general-W5（opus/high）、2026-12-06
- 検定対象：H-XG-01（[A]）、H-XG-02（[B]）、H-EIC-G-002（[C]）。結果は V-KANDENKO-GR-008/010/011、C-KANDENKO-GR-005。
- 入力：`input_kandenko_panel_RUN-EIC-G-01.csv`（RUN-EIC-G-01の写し）、`input_mlit_deflator_RUN-XG-02.csv`（RUN-XG-02の写し、S-XG-001）、`input_gcn_panel_RUN-GCN-G-01.csv`（RUN-XG-02入力の写し）、`input_new_W5.csv`（本タスクの新規転記：S-EIC-G-004 第95期有報の連結人員FY2004–08・提出会社FY2007、S-EIC-G-018 半期報告書のCF・自己株式、S-KANDENKO-G-006 の予想）。
- 手順：`python3 -I run.py > output.txt`
- 限界：n=4〜6の年次少標本。利益率の定義は層で異なる。配当性向は会社予想と期中株数からの概算。
