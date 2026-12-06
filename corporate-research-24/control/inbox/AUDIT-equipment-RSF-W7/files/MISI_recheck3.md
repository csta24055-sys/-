# 再検証記録（最終監査の指摘への修正）｜MISI｜equipment

再検証担当：AUDIT-equipment-RSF-W7（opus/xhigh）・2026-12-06。本担当は報告本文・修正・後継版確認のいずれの作成者でもない。照合対象：修正版 control/inbox/MISI-equipment-W7FIX3/files/report.md、修正記録 fixlog.md・fixes.json、新規記録 *.jsonl、後継版確認 audit/findings/equipment_MISI_successor.md、現行 reports/equipment/11_MISI.md、正本台帳 evidence/*.jsonl・shared/counterexamples.jsonl・shared/transfers.jsonl。

| issue | fixer status | recheck result | evidence checked |
|---|---|---|---|
| AUD-FIN-ALL-03 | fixed | confirmed | 11_MISI l.21で設備層の再読記録があるのをS-MISI-G-008（R-MISI-ER-008）とS-MISI-G-017（R-MISI-ER-009）に限定し（evidence/reviews.jsonlで対応を確認）、S-MISI-G-001は設備層の再読記録がなく（査読は総合層R-MISI-G-001のみ）companies/MISI/identity.jsonの会社同定・境界記録としてのみ参照すると明記。l.64・l.84・出典節（l.539）にも同じ限定。identity.json boundariesの2016-01統合・各50%出資はS-MISI-G-001を根拠としており記述と一致。設備層の主張でS-MISI-G-001を根拠とするものは台帳に0件。 |

## 必須見出しと仮説の扱い

- 必須見出し（config/report_sections.json equipment_individual）：欠落なし。
- 必須見出し14節はすべて残存。設備層の主張で S-MISI-G-001 を根拠とするものは台帳に0件。新規記録なし。新規指摘なし。

## 変更箇所の抜き取り確認（現行版との差分から3件）

1. l.21：R-MISI-ER-008→S-MISI-G-008、R-MISI-ER-009→S-MISI-G-017（いずれも MISI-equipment-W5、full）、S-MISI-G-001 の査読は R-MISI-G-001（MISI-general-W1）のみ、を evidence/reviews.jsonl で確認。
2. l.84：2016年1月の伊藤忠丸紅住商テクノスチールの統合と IFRS 連結境界は companies/MISI/identity.json の boundaries（source_ids に S-MISI-G-001）に記録されており、記述と一致。
3. l.564：参照先の最終監査記録 audit/reviews/final_audit.md は存在し、AUD-FIN-ALL-03 を含む。

判定（verdict）：pass
