# 再検証記録（最終監査の指摘への修正）｜TAKENAKA｜equipment

再検証担当：AUDIT-equipment-RSF-W7（opus/xhigh）・2026-12-06。本担当は報告本文・修正・後継版確認のいずれの作成者でもない。照合対象：修正版 control/inbox/TAKENAKA-equipment-W7FIX3/files/report.md、修正記録 fixlog.md・fixes.json、新規記録 *.jsonl、後継版確認 audit/findings/equipment_TAKENAKA_successor.md、現行 reports/equipment/19_TAKENAKA.md、正本台帳 evidence/*.jsonl・shared/counterexamples.jsonl・shared/transfers.jsonl。

| issue | fixer status | recheck result | evidence checked |
|---|---|---|---|
| AUD-FIN-EQU-06 | fixed | confirmed | 19_TAKENAKA『性能値の性質』（l.149）を『有報・統合報告・ESGデータの経路』に限定し、X-GCN-E-016（notes：CASBEE設計値で実測の公表なし）が自社開示の観察であること、学会経路は索引件数（M-TAKENAKA-E2-044＝330件、2020-2026）のみで内容未探索、学会経路を含めた不在は主張できないこと、H-ALL-E-06（registered、検証はV-OBAYASHI-EF-001 supportsの1件のみ）の検定対象であることを明記。転用節（l.345）にも同じ限定。C-TAKENAKA-E2-020（2019年度・単一建物）とV-ALL-E-005（所有者未確認）に一致。 |

## 必須見出しと仮説の扱い

- 必須見出し（config/report_sections.json equipment_individual）：欠落なし。
- 必須見出し14節はすべて残存。X-GCN-E-016（status supported、notes：CASBEE設計値で実測の公表なし）の転用判定に経路限定（V-ALL-E-005）が付された。新規の資料・主張・検証記録はない。新規指摘なし。

## 変更箇所の抜き取り確認（現行版との差分から3件）

1. l.149：学会経路の索引件数330件（2020〜2026年）は M-TAKENAKA-E2-044（value 330、period 2020-2026）と一致。
2. l.149：H-ALL-E-06 は registered、検証は V-OBAYASHI-EF-001（supports、大林組、所有者・複数年は未確認の弱い支持）の1件のみで、『竹中については検定していない』は台帳どおり。
3. l.149：73%事例を『2019年度の単年、所有者は未確認』とする記述は C-TAKENAKA-E2-020（period 2019年度、単一建物・単一年度）と V-ALL-E-005（所有者は未確認）に一致。l.124・l.293 の『読んだ資料／論文には開示・記載がない』への限定も妥当。

判定（verdict）：pass
