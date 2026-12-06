# 修正記録（最終監査）｜SOJITZ｜equipment

修正担当：SOJITZ-equipment-W7FIX3（opus/high）・2026-12-06。対象：reports/equipment/05_SOJITZ.md。本担当は本文・監査・後継版確認のいずれの作成者でもない。新規の資料取得・台帳記録（S/C/M/V）は行っていない。AUDIT-STATUS・SUCCESSOR-CHECK の各ブロックは変更していない。AUTO-SOURCES ブロックは統括が再生成するため削除した。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs | status |
|---|---|---|---|---|---|
| AUD-FIN-EQU-05 | minor | WLC・LCA・LCC の考察が「請負型の事業会社には LCC 改善が工事・保守売上として戻る」と双日の事業会社全体に一般化していた。出典節の限界は K-SOJITZ-ER-001 を「別担当による検証を待つ」としたままで、独立再検証 V-KRV-E-008 の補正（McClure は成果保証型の請負）が本文に入っていなかった | WLC・LCA・LCC > 考察：一般化を Ellis Air・Climatech に限定し、McClure は保証型省エネ契約と M&V を掲げる成果保証型の請負である（V-KRV-E-008 の補正）こと、保証型契約の比率・方式は未確認であることを追記。企業境界と研究方法 > 研究方法：後の独立再検証が McClure のトップページを取得した事実を追記（本担当は取得していない）。空調・換気 > 限界、出典 > 主要な限界：McClure 未取得の記述を同旨で更新。仮説・検証・反例：検証表の H-XE-05 行と棄却記録に V-KRV-E-008（真の反例・補正）と V-ALL-EF-005 を追記。構造モデル > 適用限界：成果保証型では「R＝請負なら性能値は開示されない」が当てはまらない可能性を追記。出典 > 主要な限界：K-SOJITZ-ER-001 を独立再検証済み（revalidated）に更新 | K-SOJITZ-ER-001、V-KRV-E-008、V-ALL-EF-005、C-KRV-E-009、S-KRV-E-002、V-SOJITZ-ER-008、C-SOJITZ-ER-013・014・017 | fixed |
| AUD-EQU-SOJITZ-05 | minor | 結論2・知見と考察2が「性能指標が開示に現れるかは法人の役割で決まる」と断定していた。双日固有の根拠は時期・業種・法人で交絡した一組の対比と、少数頁での不在の観察、未検証の改訂仮説だった（AUD-FIN-EQU-05 が併せて扱うよう指示） | 結論2：「整合する観測がある」に改め、交絡・不在の観察・McClure の M&V（V-KRV-E-008）・H-SOJITZ-ER-02 が独立検証で inconclusive（V-VAL-E-025）であることを明記。知見と考察2：見出しを条件付きに改め、限界の小項目を追加 | C-TRG-E-012、C-SOJITZ-ER-019、C-KRV-E-009、V-KRV-E-008、V-VAL-E-025 | fixed |
| AUD-EQU-SOJITZ-03 | minor | 境界(2)の連結従業員が FY2024 の 25,118 名のみで、最新年度 FY2025 の値がなかった | 企業境界と研究方法 > 対象法人と境界：FY2025 末 26,789 名（就業人員、臨時は別掲）を併記。FY2024 値は年度を明記済みで残した | M-SOJITZ-G-011（S-SOJITZ-G-001 p.117、第23期有報）、M-SOJITZ-E-017 | fixed |
| AUD-EQU-SOJITZ-04 | minor | Scope1 の 2021→2025 年度 −23.8% が、2024 年度の算定対象の追加をまたぐ比較であるとの注記がなかった | 熱環境・エネルギー・制御 > 観測事実：定義変更をまたぐ比較であること（Scope1+2 の改訂約 +9 万t）を明記し、同一定義の系列は作成していないと記載 | C-SOJITZ-ER-008、RUN-SOJITZ-ER-01、M-SOJITZ-ER-003、M-SOJITZ-E-023 | fixed（同一定義での比較の併記は未実施） |
| （付随） | — | 「本タスクで登録した改訂仮説」節と出典の限界が H-SOJITZ-ER-01・02 を「未検証」「別担当による検証を待つ」としたまま | 仮説・検証・反例 > 本タスクで登録した改訂仮説：独立検証 V-VAL-E-024・025 がいずれも inconclusive（検定年度未到来）で未確立と更新 | V-VAL-E-024、V-VAL-E-025 | fixed |

未対応（本担当の範囲外・軽微でない作業を要するため）：AUD-EQU-SOJITZ-01（FY2025 ののれん 13,213 百万円・割引率 8.5〜15.9% は台帳に数値記録がなく、新規登録と査読記録を要する）、AUD-EQU-SOJITZ-02（「熱量」系列の範囲の再解釈には原典での換算確認と再計算を要する）。いずれも open のまま。
