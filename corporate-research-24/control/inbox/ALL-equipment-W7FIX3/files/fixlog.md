# 修正記録（最終監査）｜ALL｜equipment

修正タスク：ALL-equipment-W7FIX3（2026-12-06）。対象：reports/equipment/25_ALL.md。根拠の記録：audit/reviews/final_equipment.md（FINAL-equipment-W7）、audit/reviews/equipment_ALL_recheck2.md（AUDIT-equipment-RSB-W7）。新しい資料・記録・計算の追加はない（既存の台帳記録で照合）。一般層の報告・記録の本文は読んでいない（H-ALL-G-05 は supersedes の ID 関係のみ確認）。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs | status |
|---|---|---|---|---|---|
| AUD-FIN-EQU-01 | minor | K-MEC-ER-003 を H-XE-05 の反例として数え、「建物側指標の開示主体でも予測が崩れる」と記述していた（独立再検証は登録どおりの予測に当たらないとし、統括も反例として数えない） | §共通構造と固有構造 観測事実（反例の列挙から外し、V-KRV-E-015・統括判断を注記）／§横断仮説・検証・反例 V-ALL-E-008 段落（予測不成立の表現を削除し、指標範囲を広げる改訂の動機として記述）／同 §上位仮説の改訂 H-XE-05→H-ALL-E-05（反例ではなく動機と明記）／§結論2（反例として数えない旨を追記） | K-MEC-ER-003、V-KRV-E-015、V-KRV-E-008、control/plan.md §5h | fixed |
| AUD-FIN-EQU-02 | minor | 類型(c)と H-ALL-EF-05 の反例候補に、V-KRV-E-008 が補正した McClure の保証型省エネ契約（性能リスクを負う請負の中間型）が反映されていなかった | §共通構造と固有構造 考察5（M5′）類型(c)に McClure の中間型と未判定の候補を追記／§横断仮説・検証・反例 H-ALL-EF-05 に JFS と並べて未判定の候補として追記／§結論2 に JFS と並べて追記 | C-KRV-E-009、V-KRV-E-008、C-TEPCO-E-024、C-SOJITZ-ER-014 | fixed |
| AUD-FIN-EQU-03 | minor | 役割表の中部電力行「個別報告との差」が「－」だが、03_CHUBU は提出会社研究所の空調研究を「直接」に分類しており、本稿の定義と差がある | §企業別・業界別マトリクス 価値連鎖の役割×会社表 中部電力行に定義差を注記 | V-CHUBU-ER-008、C-CHUBU-ER-013、reports/equipment/03_CHUBU.md「接続の分類」 | fixed |
| AUD-FIN-EQU-04 | minor | 一般層の H-XG-01 を引用し、後継 H-ALL-G-05 を併記していなかった（check.py の残エラー） | §横断仮説・検証・反例 一般層の正本反例との照合：「H-XG-01は一般層の統合でH-ALL-G-05に改訂。本稿は層の独立のため内容を参照しない」を併記（出典表は自動生成ブロックのため除去し、統括の再生成に委ねる） | H-XG-01、H-ALL-G-05（evidence/hypotheses.jsonl supersedes） | fixed |
| AUD-EQU-ALL-RSB-01 | minor | V-KRV2-E-002 の結果を一文にまとめ、単体の建設事業売上でも5%超の4件すべてで原単位項が支配したかのように読めた | §横断仮説・検証・反例 V-ALL-E-002 段落：連結売上（4件すべて、売上項が大きいのは0件）と単体の建設事業売上（2021・2024・2025年、2023年は記録に示されていない）を境界ごとに書き分けた | V-KRV2-E-002、C-KRV2-E-003 | fixed |
| AUD-FIN-EQU-09（統括で解決済み、文脈） | minor | 感度S1「標本外のみ」の is_out_of_sample が混在標本を区別しない点の限定がなかった | §研究範囲と方法 RUN-ALL-E-01／§共通構造と固有構造 観測事実／§統合モデル・限界・感度 に docs/02 v1.3追補の限定（作成者未使用のデータが主、混在標本は区別しない）を追記 | docs/02_hypotheses.md v1.3追補 | fixed |

その他：2行目の状態行を更新、§出典・独立監査の証拠の基盤に「本版（W7FIX3）」の項を追加、自動生成の出典表ブロック（AUTO-SOURCES）を除去。AUDIT-STATUS と SUCCESSOR-CHECK のブロックは変更していない。
