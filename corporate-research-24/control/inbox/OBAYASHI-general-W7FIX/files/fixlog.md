# 修正記録｜OBAYASHI｜general

- 修正タスク：OBAYASHI-general-W7FIX（opus/high）・2026-12-06
- 対象：reports/general/18_OBAYASHI.md（W5草稿）。監査記録：audit/reviews/general_OBAYASHI.md（AUDIT-general-B4-W7）
- 新規記録（名前空間 OBAYASHI-GF）：S-OBAYASHI-GF-001、R-OBAYASHI-GF-001〜004、C-OBAYASHI-GF-001〜007、M-OBAYASHI-GF-001〜008
- W6V・記録訂正の反映：H-OBAYASHI-GR-01（V-VAL-G-015 supports）、H-OBAYASHI-GR-02（V-VAL-G-012 mixed）、H-OBAYASHI-GR-03（V-VAL-G-034 inconclusive）、統合仮説H-VAL-G-04・H-VAL-G-05。K-EIC-G-003の言及箇所に、C-KANDENKO-G-015の訂正記録C-KANDENKO-GR-006を併記した。本報告に還元された反例（K）はない。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-GEN-OBAYASHI-01 | major | 利益率の転換点（FY2007・FY2009・FY2015・FY2021・FY2024〜25）が「いずれも」採算見積りの改定と共通局面で説明されるとし、結論でも一般化していた。機構を一次資料で確認できたのはFY2021だけだった | 歴史的全期間（時期区分②③④に原因の会社説明を追記、考察を年別に書き分け）／歴史・株価・財務 考察（三つの年の共通点を「売上で説明できない」に限定し、FY2015は引当金の取崩しを伴わないと明記）／知見と考察 知見1・W1B対応2／仮説・検証・反例（FY2009を検定に使わない理由）／構造モデル 検証状態・適用限界（期間の外挿）／結論（考察・限界・モデルの限定）／model.md | 再取得：S-OBAYASHI-G-005（AR2008 PDF p.4・p.37）、S-OBAYASHI-G2-002（EDINET S1007ZDM p.11・19・51・66）。新規取得：S-OBAYASHI-GF-001（AR2010 PDF p.8-9・13・41・42・59）。記録：C-OBAYASHI-GF-001〜005、M-OBAYASHI-GF-001〜008、R-OBAYASHI-GF-001〜003 | fixed |
| AUD-GEN-OBAYASHI-02 | minor | 株価系列を「分割・配当調整後」と誤記していた（系列は配当調整なし）。台帳C-OBAYASHI-G-051も同じ | 歴史・株価・財務 株価と市場評価を「分割調整済み・配当調整なしの月末終値」に訂正し、訂正記録を併記 | S-CORE-015 notes、RUN-CORE-MARKET-001 summary.csv（OBAYASHI行 price_cagr_ex_div 0.0938）。訂正記録C-OBAYASHI-GF-007（related_claim_ids: C-OBAYASHI-G-051）。統括へ：shared/record_corrections.md への登録を依頼 | fixed |
| AUD-GEN-OBAYASHI-03 | minor | 同一原典（S-OBAYASHI-G-001とS-OBAYASHI-G2-001、S-OBAYASHI-G-003とS-OBAYASHI-G2-002）が別資料として並んでいた | 出典・証拠ID・独立監査 証拠の基盤：EDINET版を主とし、同一書類の別掲載として原典単位で1点と数える注記を追加 | 台帳の資料記録（同一の期・書類番号）。duplicate_of の連結は正本台帳の変更のため統括に依頼（manifest blockers） | partial |
| AUD-GEN-OBAYASHI-04 | minor | 歴代社長が表紙の代表者3名だけで、白石・蓮輪両氏の略歴・在任期・在任期の判断がなかった | 経営者・組織・事業：両氏の略歴、就任時期、在任期の会社としての主な判断（会社開示の範囲）、退任日は推定であること、交代理由は未確認であることを追記。考察に歴代社長の出自の変遷を追記 | 再取得：S-OBAYASHI-G2-002 PDF p.31（役員の状況）、S-OBAYASHI-GR-001 PDF p.45（役員の状況）。記録：C-OBAYASHI-GF-006、R-OBAYASHI-GF-003・004 | fixed |
