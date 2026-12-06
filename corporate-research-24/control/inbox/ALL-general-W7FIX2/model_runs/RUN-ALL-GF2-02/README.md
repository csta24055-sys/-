# RUN-ALL-GF2-02 三機の受注残の厚い年の量（売上/人）と価格（経常利益率）（RUN-ALL-GF-02 [C] の訂正版）
- タスク：ALL-general-W7FIX2（opus/high）、2026-12-06。対応する指摘：AUD-ALL-GEN-R-01。
- 再現手順（標準ライブラリのみ）：`python3 extract.py`（正本台帳 evidence/metrics.jsonl・claims.jsonl と evidence/model_runs/RUN-SANKI-GR-01/output.txt から input/sanki_obs.csv を再生成）→ `python3 run.py > output.txt`
- 入力：売上・経常利益（FY2020 M-HVC-G-023・M-HVC-E-087、FY2021〜FY2025 M-SANKI-G-001/002/005/006/009/010/013/014/017/018）、連結人員（FY2020 M-HVC-G-082、FY2021〜FY2025 C-SANKI-GR-015）、期首受注残/売上（RUN-SANKI-GR-01 [1]）。
- 変更点：RUN-ALL-GF-02 [C] は受注残比の FY2024 を「台帳になし」とし、FY2020 を持たないため FY2021 の前年比を出していなかった。正本の RUN-SANKI-GR-01 [1] には FY2024 0.79 がある。
- 主結果：受注残の厚い年（過去平均0.69超）は FY2020〜FY2025 の全年。前年比が計算できる FY2021〜FY2025 の5年のうち、売上/人と経常利益率がともに上がったのは FY2023（+14.9%、+2.47pt）と FY2024（+14.3%、+3.37pt）、利益率だけが上がったのは FY2021（−0.7%、+0.77pt）と FY2025（−1.3%、+2.39pt）、ともに下がったのは FY2022（−2.0%、−1.81pt）。
- 限界：FY2021は収益認識基準の変更年で、FY2020→FY2021の比較は基準変更を調整していない。受注残比は恒等式による延長計算。売上/人は臨時雇用・協力会社を含まない。
