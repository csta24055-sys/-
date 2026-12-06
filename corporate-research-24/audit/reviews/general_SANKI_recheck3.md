# 再検証記録（最終監査の指摘への修正）｜SANKI｜general

- 再検証タスク：AUDIT-general-RSF-W7（opus/xhigh）、2026-12-06。本タスクは報告書・最終監査・後継版確認・修正のいずれにも関与していない。
- 対象：修正版 control/inbox/SANKI-general-W7FIX3/files/report.md（→ reports/general/22_SANKI.md）、fixlog.md・fixes.json（新規記録なし）。比較対象：現行の reports/general/22_SANKI.md（diff 180行、本文の変更14箇所と自動生成の出典表の削除）。後継版確認 audit/findings/general_SANKI_successor.md は「結論に影響 0件」で、そのブロックは修正版に残っている。
- 台帳照合：V-KRV3-G-001（mixed、XFER-general-K3-W7K）、C-KRV3-G-001〜003、V-ALL-G-010・V-ALL-GF-005・V-ALL-GF2-001、V-VAL-G-040、shared/counterexamples.jsonl の K-SANKI-GR-001・K-SANKI-GR-002（status_history）、shared/models/general_k_revalidation_3.md §3・§6。

| issue | fixer status | recheck result | evidence checked |
|---|---|---|---|
| AUD-FIN-GEN-06 | fixed | confirmed | l.184 で「執筆時点の状態は open」と明記し、V-ALL-G-010→V-ALL-GF-005→V-ALL-GF2-001（mixed）を経た現在の状態 revalidated（2026-12-06 時点）を併記。status_history（open→returned→revalidated、ref V-ALL-G-010）と一致。V-ALL-GF2-001 の要点（5年中2年で成立、FY2021・FY2022・FY2025 は低下、H-ALL-G-06 の「量ではなく価格」とも合わない）は result と一致 |
| AUD-FIN-GEN-K3-02 | fixed | confirmed | l.22・l.154・l.182・l.197・l.201〜202・l.226・l.234・l.249・l.258・l.260 に (i) 高砂でも1年遅れが再現（r=+0.83、n=10、FY2019 除外で+0.37）、(ii) 2年遅れは再現しない（−0.03）、(iii) 6仕様の Bonferroni 補正後は有意でない（片側 p 0.012・0.032）、(iv) 近年に偏る（+0.45／+0.80）と、共通の需要循環の未排除を併記。K-SANKI-GR-002 の経緯（自己検証のみの revalidated→統括が returned→V-KRV3-G-001 で revalidated）と「予測・反証条件の成立ではなく、文言の一般化への反例」は V-KRV3-G-001 と一致 |

## 差分の抜き取り確認（3件）
1. l.154（知見2）：r=+0.83・n=10・+0.37、2年後−0.03、受注成長率どうしの+0.69（n=8）は C-KRV3-G-002 と一致。片側 p 0.012・0.032、部分期間+0.45／+0.80 は C-KRV3-G-003 と一致。
2. l.182（V-SANKI-GR-003・009 項）：プラセボ r=−0.05、偏相関+0.65、「再実行で出力一致」は C-KRV3-G-003 と一致。「2社が同時に経た共通の需要循環は排除されていない」は general_k_revalidation_3.md §5 と一致。
3. l.234（限界）：「受注/売上比は報告値だけで計算され、FY2019 以前の受注残推計に依存しない」は C-KRV3-G-003 と一致（§6 の「推計は受注/売上比の相関の留保には当たらない」に沿う）。新たな誤りなし。

## その他の確認
- 必須見出し（general_individual の13個）は順序どおり存在する。
- 登録のみの H-SANKI-GR-01（v3）は「registered。V-VAL-G-040 は inconclusive で確定的な検証はない」（l.171）と明示され、H-ALL-G-06 も「registered、未検証」と記述されている。結論（l.260）の1年遅れは「共通の需要循環との識別は未了」の限定付きで、確立した事実として述べていない。
- 状況欄（AUDIT-STATUS、l.272〜273）は統括の自動生成で、K-SANKI-GR-002 は revalidated・V-KRV3-G-001 mixed と既に台帳どおりである。
- fixes.json の AUD-GEN-SANKI-02（本タスクの対象外）は今回確認していない。

判定：**pass**
