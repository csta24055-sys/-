# 再検証記録（最終監査の指摘への修正）｜SOJITZ｜equipment

再検証担当：AUDIT-equipment-RSF-W7（opus/xhigh）・2026-12-06。本担当は報告本文・修正・後継版確認のいずれの作成者でもない。照合対象：修正版 control/inbox/SOJITZ-equipment-W7FIX3/files/report.md、修正記録 fixlog.md・fixes.json、新規記録 *.jsonl、後継版確認 audit/findings/equipment_SOJITZ_successor.md、現行 reports/equipment/05_SOJITZ.md、正本台帳 evidence/*.jsonl・shared/counterexamples.jsonl・shared/transfers.jsonl。

| issue | fixer status | recheck result | evidence checked |
|---|---|---|---|
| AUD-FIN-EQU-05 | fixed | confirmed | 05_SOJITZ §WLC・LCA・LCC 考察（l.198-199）の一般化をEllis Air・Climatechに限定し、McClureを成果保証型の請負（C-KRV-E-009、V-KRV-E-008の補正）として追記。K-SOJITZ-ER-001は検証表（l.347）・棄却記録（l.367）・出典の限界（l.460）で独立再検証済み（V-KRV-E-008 mixed・V-ALL-EF-005 mixed、台帳status revalidated）に更新され、『別担当による検証を待つ』は残っていない。S-KRV-E-002（partial、XFER-equipment-W7K、トップページのみ）の記述も台帳どおり。結論2はH-SOJITZ-ER-02がV-VAL-E-025でinconclusive・未確立と明記。 |

## 必須見出しと仮説の扱い

- 必須見出し（config/report_sections.json equipment_individual）：欠落なし。
- 必須見出し14節はすべて残存。K-SOJITZ-ER-001 の反例台帳 status は revalidated で本文と一致。l.293『法人の役割で決まる』は H-XE-01 に関する既存の考察（今回不変更、既監査済み）で本指摘の範囲外。修正担当は AUD-EQU-SOJITZ-03〜05 にも対応しているが、本再検証の対象は AUD-FIN-EQU-05 で、その範囲で結論2の過剰な一般化が『整合する観測』に弱められたことを確認した。新規指摘なし。

## 変更箇所の抜き取り確認（現行版との差分から3件）

1. l.8：FY2025末の連結従業員26,789名は M-SOJITZ-G-011（value 26789、FY2025〈2026-03-31現在〉）と一致。
2. l.23・l.139・l.455：McClureサイトは後の独立再検証（XFER-equipment-W7K）がトップページのみ取得したとする記述は S-KRV-E-002（access_status partial、provenance XFER-equipment-W7K、notes：トップページのみ）と一致。
3. l.361・l.438・l.460：H-SOJITZ-ER-01/02 が V-VAL-E-024・V-VAL-E-025 でいずれも inconclusive（予測窓未到来）で未確立とする記述は台帳どおり。l.148 の定義変更（Scope1+2 改訂約+9万t）は現行 l.394・K-TRG-E-003（71→79.9万t）と整合。

判定（verdict）：pass
