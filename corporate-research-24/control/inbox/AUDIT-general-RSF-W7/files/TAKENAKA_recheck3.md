# 再検証記録（最終監査の指摘への修正）｜TAKENAKA｜general

- 再検証タスク：AUDIT-general-RSF-W7（opus/xhigh）、2026-12-06。本タスクは報告書・最終監査・後継版確認・修正のいずれにも関与していない。
- 対象：修正版 control/inbox/TAKENAKA-general-W7FIX3/files/report.md（→ reports/general/19_TAKENAKA.md）、fixlog.md・fixes.json（新規記録なし）。比較対象：現行の reports/general/19_TAKENAKA.md（diff 198行、本文の変更16箇所と自動生成の出典表の削除）。後継版確認 audit/findings/general_TAKENAKA_successor.md は「結論に影響 0件」で、そのブロックは修正版に残っている。
- 台帳照合：V-KRV3-G-002（contradicts、XFER-general-K3-W7K）、C-KRV3-G-004・C-KRV3-G-005、V-TAKENAKA-GR-005、V-VAL-G-041（inconclusive）、shared/counterexamples.jsonl の K-TAKENAKA-GR-001（status_history）、shared/models/general_k_revalidation_3.md §4・§6・§7。

| issue | fixer status | recheck result | evidence checked |
|---|---|---|---|
| AUD-FIN-GEN-K3-01 | fixed | confirmed | 「改訂版で吸収済み」を削除し、l.288 で「吸収済みとはいえない」に改めた。V-KRV3-G-002（contradicts、発見者 mixed と不一致）を l.238・l.264〜276 に反映。60円未満 FY2008〜2014 の7年、FY2014（3.33%で50円、60円復帰は FY2015 5.35%）、FY2009 の減配（経常減益・連結純利益増益、FY2008 配当性向167.4%）を財務（l.101〜105）・知見2（l.209）・構造モデル（l.325・l.337・l.344）・将来像（l.361・l.367）・結論（l.384〜386）に併記。改訂版 H-TAKENAKA-GR-01 は未検証（V-VAL-G-041 inconclusive）で確立していないと明記 |

## 差分の抜き取り確認（3件）
1. l.209（知見2）：FY2008〜2013 の連結経常利益率1.97・1.57・2.14・1.12・1.26・2.13%（すべて2.2%未満）、配当50円（FY2008）・40円（FY2009〜2013）は §4.1・C-KRV3-G-004 と一致。FY2014 38,367/1,150,663＝3.33%、FY2015 68,666/1,284,362＝5.35% を再計算して一致。
2. l.268〜269（FY2009 の定義依存）：経常25,519→18,408、純利益8,183→11,845、FY2008 配当性向167.4%、反証条件第1項／予測2 の読み分けは C-KRV3-G-005・V-KRV3-G-002 と一致。ただし同じ行の「減配の理由は有報に記載がなく」は台帳の記録で裏付けがない（下記 AUD-GEN-TAKENAKA-RSF-01）。
3. l.104（中堅層、AUD-GEN-TAKENAKA-03 の修正）：2008〜2012年に新卒で入社した世代は2025年に概ね30代半ば〜40歳前後で、算術と整合する。別の読みは推測と明記されている。新たな誤りなし。

## 新たに見つけた問題
- **AUD-GEN-TAKENAKA-RSF-01（minor）**：l.269 の「減配の理由は有報に記載がなく」は、C-KRV3-G-005・V-KRV3-G-002・general_k_revalidation_3.md §4 のどれにも書かれていない不在の主張で、根拠の資料・位置がない。修正タスクは原典を再取得していない。「理由・意図は台帳の記録では未確認」とするか、有報の該当位置を確認して記録すること。

## その他の確認
- 必須見出し（general_individual の13個）は順序どおり存在する。
- 登録のみの仮説（H-TAKENAKA-GR-01・GR-02）は、表（l.238「登録のみ・未検証」）、構造モデル（θ のスイッチ「未検証」）、将来像（「未検証の改訂版…確立していない」）、結論5（「仮説（未検証）」）で一貫して未検証と明示されている。知見2の見出し「二つの体制で動く」は観測期間の記述で、閾値が事後的で未検証である旨と FY2014 の例外が同じ段落にある。
- fixes.json の AUD-GEN-TAKENAKA-01〜05（本タスクの対象外）は、抜き取り3（AUD-GEN-TAKENAKA-03）以外は確認していない。

判定：**pass_with_minor**
