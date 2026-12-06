# 再検証記録（最終監査の指摘への修正）｜CHUBU｜general

- 再検証タスク：AUDIT-general-RSF-W7（opus/xhigh）、2026-12-06。本タスクは報告書・最終監査・後継版確認・修正のいずれにも関与していない。
- 対象：修正版 control/inbox/CHUBU-general-W7FIX3/files/report.md（→ reports/general/03_CHUBU.md）、fixlog.md・fixes.json（新規記録なし）。比較対象：現行の reports/general/03_CHUBU.md（diff 160行。変更は l.2・l.267・l.320・l.324〜326・l.417 と自動生成の出典表の削除）。後継版確認 audit/findings/general_CHUBU_successor.md は「結論に影響 0件」で、そのブロックは修正版に残っている。
- 台帳照合：V-KRV-G-002（supports、XFER-general-W7K）、V-CHUBU-GR-010（mixed、発見者）、C-KRV-G-003、C-KRV-G-004、shared/counterexamples.jsonl の K-CHUBU-GR-002（status_history）、control/plan.md §5i。

| issue | fixer status | recheck result | evidence checked |
|---|---|---|---|
| AUD-FIN-GEN-05 | fixed | confirmed | l.324 で K-CHUBU-GR-002 を発見者の読み（V-CHUBU-GR-010 mixed）と明示し、l.325 で独立再検証 V-KRV-G-002（supports、真の反例とは認めない、発見者と不一致）を本文に併記。l.326 の「revalidated は処理段階で真偽を表さない」は control/plan.md §5i（AUD-FIN-GEN-05 への統括の判断）と一致。統括の判断記録の要望も plan §5i で満たされている |

## 差分の抜き取り確認（3件）
1. l.267（分解法依存の限定）：FY2018 発電投資116,925百万円の反実仮想で、境界先の順 114,686/210,195＝54.6%（境界+19.5pt・絶対額+14.5pt）、絶対額先の順 226,382/444,923＝50.9%（絶対額+15.8pt・境界+18.1pt）を再計算し、C-KRV-G-003 と一致。
2. l.325（関電との比較）：関電FY2025 30.5%、発電除き57.8%、中部69.0%との差38.5ptのうち約27pt（57.8−30.5＝27.3）が境界は C-KRV-G-004 と一致。
3. l.320・l.417（H-CHUBU-GR-03 と結論の観測事実）：「主に後者」の重みづけを V-KRV-G-002 が支持しないこと、H-CHUBU-GR-03 を二成分の命題として読み重みは未確定とすることは V-KRV-G-002 の result と一致。新たな誤りなし。

## その他の確認
- 必須見出し（general_individual の13個）は順序どおり存在する。
- 登録のみの H-CHUBU-GR-03（v3）は、二成分の命題として記述され、重みの大小は未確定と明記されている。確立した事実として述べる箇所はない。知見3（l.284）は「分母の効果だけでは説明できない」にとどまり、重みづけを断定していない。
- 発見者の判定を示す表の行（l.302、V-CHUBU-GR-010 mixed）は、発見者自身の記録としての表示で、問題ない。

判定：**pass**
