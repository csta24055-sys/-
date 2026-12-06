# 修正記録（最終監査）｜CHUBU｜general

- 修正タスク：CHUBU-general-W7FIX3（opus/high）、2026-12-06。対象：reports/general/03_CHUBU.md。監査記録：audit/reviews/final_general.md（FINAL-general-W7）。
- 本修正では新しい資料・主張・検証記録を登録していない。仮説の再検証も行っていない。数値はC-KRV-G-003の算術を台帳値（FY2018発電116,925・PG114,686・総額327,120百万円、FY2025 PG226,382・総額327,998百万円）から再計算して一致を確認した（境界+19.5／+18.1pt、絶対額+14.5／+15.8pt）。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs | status |
|---|---|---|---|---|---|
| AUD-FIN-GEN-05 | minor | 本文（仮説・検証・反例の「新規の反例」）はK-CHUBU-GR-002を発見者の判定のまま「反例としての向きは変わらない」と記し、独立再検証の「真の反例とは認めず」（V-KRV-G-002 supports）は自動生成の状況欄にしかなかった。関連して、知見3と仮説節の段落が「主に後者（絶対額）」の重みづけを無条件に記していた | 「仮説・検証・反例」：K-CHUBU-GR-002を発見者の読み（V-CHUBU-GR-010 mixed）と明示し、独立判定（V-KRV-G-002 supports、真の反例とは認めない、発見者と不一致、反実仮想分解で境界約19pt・絶対額約15pt、関電の発電除き57.8%）を併記。台帳のrevalidatedは処理段階であり真偽を表さないこと（plan §5i の統括判断）を付記し、H-PWR-G-07の反証としては扱わないと明記。同節のH-CHUBU-GR-03の段落で「主に後者」の重みづけを独立検証が支持しない旨に改め、重みは未確定とした。「知見と考察」の知見3と「結論」の観測事実に、重みづけが分解法に依存する旨を1文ずつ追加。状態行を更新し、自動出典ブロックを除去 | V-KRV-G-002、V-CHUBU-GR-010、C-KRV-G-003、C-KRV-G-004、C-CHUBU-GF-002、K-CHUBU-GR-002、H-PWR-G-07、H-CHUBU-GR-03 | fixed |

残る事項：統括による状態の扱いの判断記録は control/plan.md §5i に既にある（本タスクは台帳を変更しない）。H-CHUBU-GR-03の予測（FY2026〜27の中部PG投資額）は未到来。
