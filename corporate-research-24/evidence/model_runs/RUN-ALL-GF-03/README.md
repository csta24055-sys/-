# RUN-ALL-GF-03 結論群別の支持指数の、重み付けスキームと独立性の分類に対する感度（RUN-ALL-G-03の補強）
- タスク：ALL-general-W7FIX（opus/xhigh）、2026-12-06。対応する監査指摘：AUD-ALL-GEN-09・12・16。
- 再現手順：`python3 extract.py`（正本台帳の hypotheses/validations/claims/metrics/sources から input/*.csv を再生成）→ `python3 run.py > output.txt`
- 入力：`hypotheses.csv`（layer=general、228件）、`validations.csv`（その仮説への検証、抽出時点432件）、`ref_sources.csv`（data_refsの主張・指標→資料ID、主張の重み）、`sources.csv`、`verdict_corrections.csv`（本タスクの訂正記録V-ALL-GF-002・004・006・007・008による判定の訂正）。
- 方法：支持指数 S=Σw·d/Σw（supports+1、mixed 0、contradicts−1、inconclusive除外）、|S|≥0.33で支持/反する。重みW0（信頼性＋独立性＋直接性、欠損4.5＝RUN-ALL-G-03と同じ）、W1（(1+独立性)²）、W2（同一原典系統を共有する検証の数で割る）、W3（重みのある検証のみ）。独立原典の分類I0（RUN-ALL-G-03と同じ）とI1（S-SOJITZ-G-006を除外）。判定は正本のまま（as-is）と訂正後（corr）。
- 主結果：W0の重みは432件中418件が5〜8。代替スキームでも10結論群の区分は不変で、支持指数の変化は最大約0.13。独立原典のみ：MC7 +0.31（13件、混合）、MC9 +0.67（3件）、MC3 −0.10（10件）、MC4 −0.33（3件）。MC1の独立原典3件はすべてS-SOJITZ-G-006経由で、I1では判定できない。
- 限界：重みは主張の作成者が付けた値。系統の減衰は原典系統の組が同一の検証に限る単純な方法。正本の検証件数は抽出時点のもので、RUN-ALL-G-03（406件）と母集団が異なる。
