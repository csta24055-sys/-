# 再検証記録｜JPOWER｜general

- 再検証タスク：AUDIT-general-R1-W7（opus/xhigh）、2026-12-06。対象：control/inbox/JPOWER-general-W7FIX/files/report.md（W7修正版）、fixlog.md、fixes.json、claims/metrics/reviews.jsonl、model.md。原監査：audit/reviews/general_JPOWER.md（AUDIT-general-B2-W7）。
- 方法：owner=JPOWER-general-W5 の5件（major 2／minor 3）を照合した。修正版が引用するID 177件は全件解決した（未解決0）。必須見出し13節はそろっている。
- 原典の再取得：EDINET S100YISC（FY2025有報、163頁、pdftotext -layout）。数値の再計算：evidence/model_runs/RUN-JPOWER-GR-01/input/jpower_series.csv、RUN-PWR-G-01/output/deltas.csv。
- 未確認扱いの点検：metadata_only の S-JPOWER-G-012 と C-JPOWER-G-055 は「内容は未確認」と明記されている。

| issue | fixer status | recheck result | evidence/location checked |
|---|---|---|---|
| AUD-GEN-JPOWER-01（major） | fixed | confirmed | S100YISC で次を確認した。<br>・連結損益計算書：特別損失51,817（減損32,988、固定資産除却損18,829）、持分法による投資利益14,464→63,878。<br>・減損注記：GENEX等23,235、高砂4,849、高砂は2028年度末廃止を決定。<br>・経営成績：「米国火力発電事業の持分譲渡による持分法投資利益の増加等」「計測制御機器類等…一部の機器類を除却」。<br>・(3)2026年度工事費支出額：「工程が未定であることから、公表を行いません」。<br>・重要な訴訟事件等：函館地裁2018/3/19棄却→札幌高裁で係争中、東京地裁2014年提起で係争中。<br>本文の最新年度・知見1/4・技術外部環境（司法）・構造モデル・将来像1/2/4・結論・限界に、いずれも反映されている。目標超過の感度（158,532−49,414＝109,118）も再現した。 |
| AUD-GEN-JPOWER-02（major） | fixed | confirmed | 知見1の見出しは観測と仮説を分離し、構造モデルP_genとmodel.mdは機構を「仮定」とし、H-JPOWER-GR-01（V-VAL-G-027 inconclusive）を引用している。変動係数を再計算すると、FY2013〜15は0.056、FY2016〜25は0.497、FY2016〜23は0.452、FY2016〜20は0.391で、本文と一致した。 |
| AUD-GEN-JPOWER-03（minor） | fixed | confirmed | 「3pt以上の低下なく概ね上昇」に改められ、FY2011（−0.5）・FY2018（−0.9）・FY2020（−0.3pt）が明記されている。系列の値と一致した。 |
| AUD-GEN-JPOWER-04（minor） | fixed | confirmed | 指標がIMFアジアLNGであることが明記された。豪州炭での感度を再計算すると、Pearson 0.53、Spearman 0.38、符号逆行8/15で本文と一致した（LNGのSpearmanは0.19）。 |
| AUD-GEN-JPOWER-05（minor） | fixed | confirmed | 知見2は分離年の段差に限定された。就業+209人（1,785→1,994）、在籍合計+128人（3,026→3,154、+4.2%）、出向人員等−81人（1,241→1,160）の算術は一致した。 |

## 修正で新たな誤りが入っていないかの点検（変更箇所3点）
1. 「特別損失51,817百万円…GENEX等23,235・高砂4,849・除却損18,829」：原典と一致する。
2. 差止め訴訟の経過（函館地裁の判決日・札幌高裁、東京地裁）：原典と一致する。
3. 「持分法投資利益の前年差49,414百万円をすべて除いた単純計算でも約1,091億円」：63,878−14,464＝49,414、158,532−49,414＝109,118で一致する。

いずれも新たな誤りはなかった。

## 新規の指摘
- **AUD-GEN-JPOWER-R-01（minor、W7修正以前からの記述）**：§最新年度・現況の「配当性向は32.9%」は提出会社（単体）の値（M-JPOWER-G-063、scope＝単体）だが、範囲が書かれていない。同じ有報の【配当政策】（p.57）は「配当性向は32.9％（連結配当性向は30.7％）」と併記し、方針は総還元性向30%目安で示している。姉妹報告の同型指摘（KEPCO-03、CHUBU-01）に合わせて範囲を明記すること。

## 判定
**pass_with_minor**。major 2件・minor 3件はすべて解消を確認した。新規のminor 1件は範囲の表記だけで、論証には影響しない。
