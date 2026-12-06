# RUN-TAKENAKA-GR-01 竹中工務店 総合 W5 検証計算

- 作成：TAKENAKA-general-W5（opus/high）、2026-12-06
- 実行：`python3 -I run.py > output.txt`（標準ライブラリのみ。入力値は run.py 内に証拠ID付きで固定）
- 入力の出典：有報原本 S-TAKENAKA-G2-001・S-TAKENAKA-G2-004〜S-TAKENAKA-G2-007（本タスクで再取得、R-TAKENAKA-GR-001〜005）、既存の主張・数値 C-TAKENAKA-G-019・C-TAKENAKA-G-032・C-GCN-G-021・C-GCN-G-026、M-GCN-G-*（特命比率・経常利益率パネル）、M-TAKENAKA-G2-*。
- 区画：[A] H-GCN-G-014（V-TAKENAKA-GR-002・005）、[B] H-GCN-G-015（V-TAKENAKA-GR-003・006）、[C] H-GCN-G-009（V-TAKENAKA-GR-004）、[D] H-XG-02（V-TAKENAKA-GR-008）、[E] H-TAKENAKA-G-01（V-TAKENAKA-GR-001）
- 限界：n=5の順位相関、単純な前年差の比較で年次共通成分を除去していない。閾値2.2%/2.8%は観測値の間に置いた事後的な境界。
