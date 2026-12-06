# 修正記録｜MARUBENI｜general

- 対象：reports/general/06_MARUBENI.md（W5草稿）→ W7修正版
- 修正タスク：MARUBENI-general-W7FIX（opus/high）、2026-12-06
- 入力：audit/reviews/general_MARUBENI.md（AUDIT-general-B2-W7）、audit/issues.csv（owner=MARUBENI-general-W5の4件）、shared/models/general_w6_validation.md、shared/dependencies/general_hypothesis_branches.md、shared/record_corrections.md
- 本報告に回された反例（W6V）はない。記録訂正一覧のうち、本報告が引用する記録に関わる項目もない。伊藤忠丸紅鉄鋼は、本報告では元から持分法の関連会社等として記述している。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-GEN-MARUBENI-01 | major | 監査は、提出会社の従業員数4,225人を他社への出向者を含まない外数と読み、「本体人員の約3割が常時出向」を範囲の誤りとした（監査の示した在籍比は約24〜26%）。再取得した原本5点では、どの時点でも「従業員数＋海外現地社員＋受入出向者−他社への出向者＝注記の人員数」が成立する（FY2025：4,225+306+97−1,349=3,279）。したがって従業員数は出向者を含む在籍ベースで、31.9%は在籍に対する割合として正しい。監査の読みでは、この算術が成立しない。ただし草稿には、定義の明記がない、「常時」「中堅」の帰属に根拠がない、FY2005の比率に「定義差の可能性」を残している、他社比較の分母がそろっていない、という不備があった。 | §企業境界（定義を追記）、§若手・中堅・ベテラン（定義の段落と監査の読みを採らない理由を追加。FY2005を37.1%に確定。「中堅」の記述を、在籍の約3割と年代内訳は非開示、出向者の役割は推測、に修正）、§知見4（在籍ベースにそろえた4社比較に修正。豊田通商は未確認、伊藤忠の外部配置率は比較から除外）、§構造モデル（s は P の内数、就業ベース約3,280人を明記）、§条件付き将来像E、§結論第1項（うち約1,350人が出向中）、model.md（P・s の定義、限界、固有要素） | S-MARUBENI-G-001 p.139注1、S-TRG-G-001 p.18注1、S-MARUBENI-G-002 p.19注1、S-MARUBENI-G2-001 p.16注1、S-MARUBENI-G2-002 p.18-19注1（EDINET S100YAY4・S100LO78・S1004YP4・S1007V9Sとミラーを再取得、R-MARUBENI-GF-005〜009）。新規：C-MARUBENI-GF-001、C-MARUBENI-GF-003、M-MARUBENI-GF-001・002。他社の定義：C-TRG-G-018、C-TRG-G-006、C-TRG-G-008、C-TRG-G-009、C-SUMITOMO_CORP-GR-011、C-ITOCHU-GR-006 | fixed |
| AUD-GEN-MARUBENI-02 | minor | FY2001損失・自己資本比率5.49%・2003年優先株755億円・外部資本34%の根拠が、第三者ミラー（kabupro.jp配信のFY2005有報）1点に依存していた。 | §方法、§歴史的全期間（危機と再建）、§歴史・株価・財務（FY2001行）、§出典の主な限界、model.md。日本貿易会の決算一覧で、FY2001・FY2002・FY2003・FY2005の連結の総資産・株主資本・当期純利益が一致することを確認した（5.49%、14.47%、純資産増加403,736百万円を再現）。優先株755億円と転換額61,678百万円は、引き続きミラーだけに依拠することを本文と全期間考察・結論に明記した。資本金行の+37,750百万円が発行額の半額と整合する点は、推論として記載した。 | S-MARUBENI-GF-001〜004（https://www.jftc.or.jp/english/balancesheet_e_pdfs/{200203,200303,200403,200603}Shoshas-eng.pdf、Consolidated表のMARUBENI列、R-MARUBENI-GF-001〜004）。新規：C-MARUBENI-GF-002、M-MARUBENI-GF-003・004。会社のIRアーカイブ（marubeni.com）は404・403で取得できず、2003年の適時開示も検索で見つからなかった。 | partial |
| AUD-GEN-MARUBENI-03 | minor | 結論第2項と全期間考察の「外部依存から内部生成への移行」「最大の構造変化」は、次の3点の限定を欠いていた。FY2015後の回復は劣後ローンなしでも成立していた（自社の反実仮想）。1回目の回復年数は判定できない。3回目は市況・為替と交絡する。 | §歴史的全期間の考察（「持分増加の構成の変化」に限定し、3点の限定を列挙。資本政策の構造的な転換とは断定しないと明記）、§知見2（同じ限定を追加）、§結論第2項（3点を併記）、model.md §6 モデルB | C-MARUBENI-GR-005、C-MARUBENI-GR-006（限界：OCI未分離）、C-MARUBENI-GR-008、C-MARUBENI-GF-002 | fixed |
| AUD-GEN-MARUBENI-04 | minor | FY2015の当期利益が、622億円と623億円で表記揺れしていた（原典62,264百万円）。 | §企業境界（W1B処理1）を「623億円（62,264百万円）」に統一した。 | S-MARUBENI-G2-001 p.2（監査の再取得値）、C-MARUBENI-G2-004 | fixed |

## 共有記録の反映（1c）
- W6Vの検証結果を、§仮説・検証・反例の表と新しい小節、§限界、§結論、§出典、model.md §4に反映した。
  - H-MARUBENI-GR-02：V-VAL-G-009でsupports
  - H-MARUBENI-GR-03：V-VAL-G-006でsupports
  - H-MARUBENI-GR-04：V-VAL-G-003でsupports
  - H-MARUBENI-GR-01：V-VAL-G-028でinconclusive
  - H-MARUBENI-GR-05：V-VAL-G-029でinconclusive
- 並行改訂の統合仮説H-VAL-G-01・H-VAL-G-02・H-VAL-G-03を参照として明記した。いずれも未検証のため、本報告は丸紅の改訂版を引き続き引用する。
- contradicts・mixedと判定された丸紅の仮説はない。本タスクは仮説の改訂を登録していない。

## 残る課題
- 優先株の発行額・割当先と転換社債の転換額は、独立の原典では照合できていない。会社の臨時報告書・適時開示（2003年）の原本が必要である。
- 他社の出向比率は、既存主張に依拠している。豊田通商の出向比率は台帳にない。
- 監査が示した数値（在籍ベース約24〜26%）は、原本の算術と整合しない。統括と監査担当には、AUD-GEN-MARUBENI-01の再検証で注記の算術（C-MARUBENI-GF-001）を確認するよう求める。
