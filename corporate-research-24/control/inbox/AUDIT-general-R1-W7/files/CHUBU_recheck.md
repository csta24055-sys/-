# 再検証記録｜CHUBU｜general

- 再検証タスク：AUDIT-general-R1-W7（opus/xhigh）、2026-12-06。対象：control/inbox/CHUBU-general-W7FIX/files/report.md（W7修正版）、fixlog.md、fixes.json、claims/metrics/reviews.jsonl、model.md。原監査：audit/reviews/general_CHUBU.md（AUDIT-general-B1-W7）。
- 方法：owner=CHUBU-general-W5 の2件（major 1／minor 1）を照合した。修正版が引用するID 213件は全件解決した（未解決0）。必須見出し13節はそろっている。原典の再取得は EDINET S100YDH0（FY2025有報、164頁、pdftotext -layout）。
- 未確認扱いの点検：not_retrieved の S-CHUBU-G-008 は「根拠に使わない」と明記されている。

| issue | fixer status | recheck result | evidence/location checked |
|---|---|---|---|
| AUD-GEN-CHUBU-01（major） | fixed | confirmed | S100YDH0 p.3「(2)提出会社の経営指標等」配当性向61.1。【配当政策】「連結配当性向30％以上を目指してまいります」、〔参考〕第102期 連結配当性向23.2（期ずれ補正の注記あり）。最新年度表・§資本と株主還元・§公式発信と実際の行動の比較（「一致」を撤回し「方針の水準を下回った（理由未確認）」）・将来像3・結論・限界9で、範囲付きの値に訂正されている。台帳M-CHUBU-G-038の範囲誤りは shared/record_corrections.md に登録済みで、本文は訂正値M-CHUBU-GF-003を引用している。 |
| AUD-GEN-CHUBU-02（minor） | fixed | confirmed | 知見3・H-CHUBU-GR-03の注記・K-CHUBU-GR-002・結論・限界8。計画値代理の近似（約11pt／約23pt）であることを明記し、実績ベース（118,361÷242,646＝48.8%、段差13.7pt、その後20.2pt）を併記している。再計算と一致した。約14ptが上限寄りの近似であることも注記されている。S100J0BWは本再検証では再取得していない。 |

## 修正で新たな誤りが入っていないかの点検（変更箇所3点）
1. 最新年度表「提出会社61.1%、連結23.2%（期ずれ補正後23.9%）」：原典と一致する。
2. 「FY2019の比率は48.8%で、段差は約14pt、その後の上昇は約20pt」：算術を再現した。
3. 公式発信比較の「開示と整合する点：自己資本比率の目安（30%半ばから後半）、FY2025末41.0%」：配当の評価を切り離したうえで、既存記録C-CHUBU-G-010に依拠している。将来像3の「目安（30%半ば〜後半）」は自己資本比率の目安を指し、配当性向の「30%以上」とは区別して書かれている。

いずれも新たな誤りはなかった。W6V判定（V-VAL-G-018〜020・025）の反映は、shared/models の記載と整合する。

## 新規の指摘
なし。

## 判定
**pass**。
