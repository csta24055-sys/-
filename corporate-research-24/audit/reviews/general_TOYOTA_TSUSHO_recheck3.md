# 再検証記録（最終監査の指摘への修正）｜TOYOTA_TSUSHO｜general

- 再検証タスク：AUDIT-general-RSF-W7（opus/xhigh）、2026-12-06。本タスクは報告書・最終監査・後継版確認・修正のいずれにも関与していない。
- 対象：修正版 control/inbox/TOYOTA_TSUSHO-general-W7FIX3/files/report.md（→ reports/general/08_TOYOTA_TSUSHO.md）、fixlog.md・fixes.json（新規記録なし）。比較対象：現行の reports/general/08_TOYOTA_TSUSHO.md（diff 137行。本文の変更は l.2 の状態行と l.211 だけで、残りは自動生成の出典表の削除）。後継版確認 audit/findings/general_TOYOTA_TSUSHO_successor.md は「結論に影響 0件」で、そのブロックは修正版に残っている。
- 台帳照合：shared/counterexamples.jsonl の K-TOYOTA_TSUSHO-GR-01（hypothesis H-XG-04、status_history open→returned→revalidated、ref V-ALL-G-003）、V-ALL-G-003・V-ALL-GF-001・V-ALL-GF-002、hypotheses.jsonl（H-KEPCO-GR-02 は H-XG-04 を supersedes、H-ALL-G-01 は H-KEPCO-GR-02 を supersedes）。

| issue | fixer status | recheck result | evidence checked |
|---|---|---|---|
| AUD-FIN-GEN-07 | fixed | confirmed | l.211 で returned を還元時点の状態と明記し、ALL-general-W7 の V-ALL-G-003（mixed）による再検証と現在の状態 revalidated、訂正後の独立判定 V-ALL-GF-001（H-XG-04、mixed）・V-ALL-GF-002（H-XG-04 の後継 H-KEPCO-GR-02、inconclusive）を併記。台帳と一致 |

## 差分の抜き取り確認（3件）
1. 「ALL-general-W7 が V-ALL-G-003（mixed）で独立に再検証し、現在の状態は revalidated」：status_history（returned→revalidated、by ALL-general-W7、ref V-ALL-G-003）と一致。
2. V-ALL-GF-001 の要約（OCI が主経路という方向と「利益の符号と外部資本だけでは機構を記述できない」判定を維持）：V-ALL-GF-001 の result（親会社帰属 OCI 267,182百万円、増加の約73%、判定不変）と一致。
3. V-ALL-GF-002 の要約（回復年数の比は判別力が低く支持の証拠にならない、inconclusive）：result と一致。「後継版H-KEPCO-GR-02」は H-XG-04 に対する後継として正しい（その後 H-ALL-G-01 に置換されている点は後継版確認ブロックに記載がある）。新たな誤りなし。

## その他の確認
- 必須見出し（general_individual の13個）は順序どおり存在する。
- 「この反例は H-XG-04 の変数不足としては独立に確認されたが、後継版の回復年数規則を支持する証拠にはなっていない」は、未検証の仮説を確立したものとして述べていない。

判定：**pass**
