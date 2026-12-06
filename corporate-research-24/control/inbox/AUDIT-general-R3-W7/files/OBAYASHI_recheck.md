# 再検証記録｜OBAYASHI｜general

- **タスク**：AUDIT-general-R3-W7（opus/xhigh）、2026-12-06。再検証者は、報告・監査・修正のいずれにも関与していない。
- **対象**：
  - 修正版報告：control/inbox/OBAYASHI-general-W7FIX/files/report.md（reports/general/18_OBAYASHI.md へ統合予定）
  - 修正記録：fixlog.md・fixes.json
  - 新規記録：claims・metrics・reviews・sources の各 jsonl
- **原監査**：audit/reviews/general_OBAYASHI.md（AUDIT-general-B4-W7）。対象の指摘は owner=OBAYASHI-general-W5 の4件（major 1、minor 3）。
- **方法**：
  - **ID解決**：修正版が引用するID 192件を全件解決した（未解決0）。
  - **見出し**：必須見出し13節はそろっている。
  - **原典の再取得**（pdftotext -layout）：
    - アニュアルレポート2010（S-OBAYASHI-GF-001、ir.obayashi.co.jp、60頁）
    - EDINET S1007ZDM（第112期有報、FY2015）
    - 第118期有報（S-OBAYASHI-GR-001、118_20220331.pdf）p.45
- **未確認扱いの点検**：公取委の原本 S-OBAYASHI-G2-015（not_retrieved）は、根拠に使っていないと明記されている。創業家との親族関係、社外取締役の独立性、FY2015 の改善の内訳、社長交代の理由も、**未確認**として扱われている。

| issue | fixer status | recheck result | evidence/location checked |
|---|---|---|---|
| AUD-GEN-OBAYASHI-01（major） | fixed | confirmed | 歴史的全期間の考察、損益の振れの考察、知見1、構造モデルの適用限界（期間の外挿）、結論を読んだ。機構の確認は FY2021 に限定され、FY2007・FY2009 は会社説明、FY2015 は原因未確認と書き分けられている。AR2010 で、営業損失625・経常損失596・純損失533億円（PL △53,354百万円）、ドバイ工事の原価「概ね3倍程度」、引当金 18,614→25,723 を確認した。S1007ZDM で、引当金 12,731→12,808、繰入 10,629→8,095、「国内工事における工事利益率の改善」「119.8％増」を確認した。 |
| AUD-GEN-OBAYASHI-02（minor） | fixed | confirmed | 株価の節は「分割調整済み・配当調整なし」と記されている。訂正記録 C-OBAYASHI-GF-007 は shared/record_corrections.md に登録済み。 |
| AUD-GEN-OBAYASHI-03（minor） | partial | confirmed | 証拠の基盤に、同一書類を原典単位で1点と数える注記が入り、報告側の対応は完了した。正本台帳の duplicate_of（S-OBAYASHI-G-001・S-OBAYASHI-G-003）はまだ未設定で、統括への依頼は manifest の blockers に記載済み。 |
| AUD-GEN-OBAYASHI-04（minor） | fixed | confirmed | 白石・蓮輪両氏の略歴、在任期（退任は推定と明記）、在任期の会社判断、交代理由が未確認であることが追記された。S1007ZDM の役員の状況（白石 昭和22年6月29日生、昭和46年東大建築卒）と、Y118 p.45（蓮輪 1953年11月15日生、2018年3月社長、女性3名・17.6%）で一致を確認した。 |

## 修正で新たな誤りが入っていないかの点検（変更箇所3点）
1. FY2009 の損失と原因（ドバイ工事、625／596／533億円）：AR2010 p.8-9 と連結PLに一致した。本文の時期区分の「純損失534億円」（W1 の C-OBAYASHI-G2-003）は、△53,354百万円の四捨五入で、矛盾しない。
2. FY2015 の引当金残高と繰入額：S1007ZDM の連結BSと注記※2 に一致した。なお「国内建築の利益の約427億円の増加」の数値の典拠は、同じ段落の前文が引く C-OBAYASHI-G-028 であり、C-OBAYASHI-GF-004 ではない。追跡は可能なので、指摘にはしない。
3. 役員の女性比率（FY2021 に17名中3名）：Y118 p.45 の「男性14名 女性3名（役員のうち女性の比率17.6％）」に一致した。

## 新規の指摘
なし。

## 判定
**pass**。major 1件と minor 3件は、報告側ですべて解消を確認した。AUD-GEN-OBAYASHI-03 の duplicate_of 連結は、統括の台帳作業として残る。
