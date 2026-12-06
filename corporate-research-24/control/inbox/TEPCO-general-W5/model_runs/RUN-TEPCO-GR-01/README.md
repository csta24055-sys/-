# RUN-TEPCO-GR-01｜TEPCO総合W5の再現可能な検定計算

- 作成：TEPCO-general-W5（opus/high）、2026-12-06。
- 実行：`python3 -I run.py <repo_root>`（出力は output.txt）。
- 入力：FRED月次CSV（evidence/model_runs/RUN-PWR-G-01/input、S-PWR-G-006/007/008/009 のスナップショット）と、台帳の数値ID（M-TEPCO-G-055〜059、M-PWR-G-039〜046、M-PWR-G-082、M-TEPCO-GR-001〜030）を定数として記載。
- 内容：[A] FY2026上期の円建て燃料指標の前年同期比、[B] FY2026上期セグメント経常損益の変化と符号（S-TEPCO-G-006）、[C] H-PWR-G-01予測1（総特年度＋翌年度への集中）の窓検定、[D] 設備投資のPG比率、[E] 境界変更年度の連結・提出会社人員変化（S-TEPCO-G-004）。
- 限界：IMFアジアLNG指標は日本の輸入価格・長期契約価格ではない。上期は年度ではない。四次総特の認定年月は台帳で未確認（仮説記載の2021年を使用）。PG設備投資は消去前、連結は消去後で基準が異なる。
- 使用先：V-TEPCO-GR-003、V-TEPCO-GR-007〜V-TEPCO-GR-014。
