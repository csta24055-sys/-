# 再検証記録（最終監査の指摘への修正）｜ALL｜equipment

再検証担当：AUDIT-equipment-RSF-W7（opus/xhigh）・2026-12-06。本担当は報告本文・修正・後継版確認のいずれの作成者でもない。照合対象：修正版 control/inbox/ALL-equipment-W7FIX3/files/report.md、修正記録 fixlog.md・fixes.json、新規記録 *.jsonl、後継版確認 audit/findings/equipment_ALL_successor.md、現行 reports/equipment/25_ALL.md、正本台帳 evidence/*.jsonl・shared/counterexamples.jsonl・shared/transfers.jsonl。

| issue | fixer status | recheck result | evidence checked |
|---|---|---|---|
| AUD-FIN-EQU-01 | fixed | confirmed | 修正版25_ALL §共通構造と固有構造 観測事実（l.197）でK-MEC-ER-003をH-XE-05の反例列挙から外し、V-KRV-E-015（inconclusive：予測3の指標COP・PUE・供給熱量に当たらない）と統括判断（control/plan.md §5h：外皮・設計指標の事例は反例として数えない）を注記。V-ALL-E-008段落（l.265）・上位仮説の改訂（l.340）・結論2（l.398）でも『予測が崩れる』を削除し、指標範囲を広げた改訂の動機として記述。残る『崩れる』はK-SOJITZ-ER-001（真の反例）・H-XE-04・H-HVC-E-06に関するもので対象外。末尾の自動生成AUDIT-STATUSブロックの記載は統括生成で本文修正の対象外。 |
| AUD-FIN-EQU-02 | fixed | confirmed | 類型(c)（l.205）、H-ALL-EF-05（l.280）、結論2（l.398）にMcClureの保証型省エネ契約（計測・検証つき、C-KRV-E-009）とV-KRV-E-008の補正（性能リスクを負う請負の中間型）をJFS（C-TEPCO-E-024）と並べて未判定の反例候補として記載。保証方式（不足額補填か成果配分か）・売上比率は未確認とする限定はV-KRV-E-008・C-KRV-E-009のlimitationsと一致。H-ALL-EF-05はregisteredのまま『未検証の仮説』と明記。 |
| AUD-FIN-EQU-03 | fixed | confirmed | 役割表の中部電力行（l.151）『個別報告との差』に、03_CHUBU §接続の分類（l.172：直接＝…提出会社研究所の空調研究）との定義差（本稿の定義では研究は直接に入らず本体は間接）をV-CHUBU-ER-008・C-CHUBU-ER-013つきで注記。03_CHUBUの記述と一致。 |
| AUD-FIN-EQU-04 | fixed | confirmed | l.303にH-XG-01→H-ALL-G-05の改訂関係のみを併記（evidence/hypotheses.jsonl H-ALL-G-05.supersedes=H-XG-01と一致）。tools/common.TEXT_ID_REで修正版本文を走査し、後継を伴わない被置換仮説の引用は0件（check.pyの superseded 判定と同じ論理で再現）。AUTO-SOURCESブロックは除去済みで統括の再生成待ち（他の修正担当と同じ扱い）。 |
| AUD-EQU-ALL-RSB-01 | fixed | confirmed | l.257を境界ごとに書き分け：グループScope1×連結売上高では5%超の4件（2021・2023・2024・2025年）すべてで原単位項が支配（売上項が大きいのは0件、C-KRV2-E-003）、単体建設活動CO2×建設事業売上高では2021・2024・2025年に支配（2023年は記録に示されていない、V-KRV2-E-002）。C-KRV2-E-003（2021年−0.086対+0.018、2023年+0.432対+0.159、2024年−0.567対−0.008、2025年−0.228対+0.009；単体2024・2025・2021年）およびV-KRV2-E-002 result②と一致。 |

## 必須見出しと仮説の扱い

- 必須見出し（config/report_sections.json equipment_ALL）：欠落なし。
- 必須見出し（config/report_sections.json equipment_ALL の9節）はすべて残存。後継を伴わない被置換仮説の引用は0件（tools/common.TEXT_ID_RE で再現）。H-ALL-EF-05・H-ALL-EF-03 などの登録仮説は『未検証』と明記され、確立した事実として述べた箇所はない。AUTO-SOURCES ブロックは除去済み（統括が再生成）、AUDIT-STATUS・SUCCESSOR-CHECK ブロックは現行と同一。後継版確認（equipment_ALL_successor.md：影響なし1・限定3・結論への影響0）の対象箇所は今回の修正で変わっていない。新規指摘なし。

## 変更箇所の抜き取り確認（現行版との差分から3件）

1. l.36・l.197・l.380（AUD-FIN-EQU-09の付随追記）：感度S1の『標本外』の限定は docs/02_hypotheses.md l.12（v1.3追補：is_out_of_sample=trueは作成者が形成時に使わなかったデータが主であることを示すにとどまり混在標本を区別しない）と一致。
2. l.205：McClureの記述（設備を所有しないまま保証型省エネ契約・計測検証、保証方式と売上比率は未確認）は V-KRV-E-008 result②・limitations と C-KRV-E-009 statement・limitations に一致。新しい断定はない。
3. l.151：中部電力行の定義差の注記は 03_CHUBU l.172（直接に提出会社研究所の空調研究を含む）と V-CHUBU-ER-008（法人単位と領域単位で判定が分かれる）に一致。

判定（verdict）：pass
