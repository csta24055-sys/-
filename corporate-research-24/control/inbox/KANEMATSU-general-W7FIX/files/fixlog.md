# 修正記録｜KANEMATSU｜general

- 対象：reports/general/07_KANEMATSU.md（W5草稿）→ W7修正版
- 修正タスク：KANEMATSU-general-W7FIX（opus/high）・2026-12-06。監査記録：audit/reviews/general_KANEMATSU.md（AUDIT-general-B1-W7、needs_fix：major 1／minor 5）
- 再取得した原典：EDINET S100ZF30（S-KANEMATSU-G-002、注記13 重要な後発事象 p.33-34）、会社サイト掲載の第132期有報PDF（S-TRS-G-001、p.10・p.12・p.19）、the-shashi.com 解説記事（S-KANEMATSU-G-006、再取得して記載値と改定表示を確認）。1999〜2001年の一次資料（決算短信・有報）は取得できなかった。
- 新規記録（namespace KANEMATSU-GF）：C-KANEMATSU-GF-001〜003、R-KANEMATSU-GF-001〜003。新規資料の登録はない。
- W6V（shared/models/general_w6_validation.md）を反映した：H-KANEMATSU-GR-01はV-VAL-G-021でinconclusive。K-KANEMATSU-GR-002はALL-general-W7へ還元済み。本報告へ還元された反例はない。記録訂正一覧に該当項目はない。
- 構造モデル（companies/KANEMATSU/general/models/README.md）は、J・P・図・検証状況・適用限界を同じ趣旨で修正し、files/model.md として置き換える。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-GEN-KANEMATSU-01 | major | IDAJ取得・GSX売却を「親会社ではなく事業子会社の経営判断」と読み、「取得判断の権限の所在を評価できる資料はない」としていた。原典では、親会社（当社）の取締役会が決議し、親会社の代表取締役社長に一任している | 最新年度・現況（考察）、経営者・組織・事業（観測事実・考察）、技術・文化・外部環境（技術獲得の経路・考察）、知見と考察（比較・資本配分）、仮説・検証・反例（V-KANEMATSU-GR-002の注記、H-KANEMATSU-GR-01の「事業子会社による」を実行主体の意味と明記）、構造モデル（離散スイッチ）、結論、model.md（J・図） | C-KANEMATSU-GF-001、R-KANEMATSU-GF-001／S-KANEMATSU-G-002（EDINET S100ZF30）注記13 p.33-34 | fixed |
| AUD-GEN-KANEMATSU-02 | minor | 「DX＋強み分野約600億円の約128%」は分子（全投資的支出）と分母（成長投資のみ）の範囲が一致しない。IDAJの現金対価が取得現金控除前の総額であることも明記していなかった | 仮説・検証・反例（検証結果6・7）、知見と考察（知見3）、主な限界3、model.md §3。128%は実行率として使わないと注記し、範囲が対応する930億円基準の約82%に統一した。参考値（IDAJ現金対価/DX配分約400億円≈86%）は推定として明示 | C-KANEMATSU-GF-003／S-KANEMATSU-G-002 注記13(2) p.34・CF計算書 p.21、S-KANEMATSU-G-001 資本配分方針、S-TRS-G-001 p.79 | fixed |
| AUD-GEN-KANEMATSU-03 | minor | 「計画名称を変更した理由は未確認」としていたが、原典にMVV策定に伴うアップデートと記載されていた | 最新年度・現況（FY2025）：理由（MVV策定、2025年8月のアップデート）を記載し、目標値がintegration 1.0と同じであることを照合した | C-KANEMATSU-GF-002、R-KANEMATSU-GF-002、C-KANEMATSU-G-025／S-TRS-G-001 p.10・p.12・p.19 | fixed |
| AUD-GEN-KANEMATSU-04 | minor | 「危機は3回、資金供給者による救援と組織の縮小という同じ形」「繰り返し確認できる要素」「危機期には資金供給者がトップを派遣」は過度な一般化。一次で裏付けられるのは1999年の1例 | 歴史的全期間（考察）、知見5（見出し・考察）、歴史的全期間と最新年度の比較（資本・まとめ）、構造モデル（定性経路）、条件付き将来像S6、主な限界6、model.md（P・図・適用限界）。1999年の1例として限定し、仮説の候補にとどめた | C-KANEMATSU-G-010、C-KANEMATSU-G-011、C-KANEMATSU-GR-001、C-TRS-G-007（FY2005有報の役員略歴） | fixed |
| AUD-GEN-KANEMATSU-05 | minor | 1999年の数値（債務免除1,550億円、自己資本8億円、本社人員1,938→785名など）は二次集約サイト1件のみに依拠するのに、比較節「資本はほぼ消失していた」等で構造の論拠に使っていた。同一ドメインの信頼性評価も報告間で不整合だった | 歴史的全期間（1999年）：二次・未確認と明記し、豊田通商単位の扱い（S-TOYOTA_TSUSHO-G-012、不採用）に揃えた。比較節の資本の記述を国会発言の範囲に置き換え、経営者節の銀行出身社長はFY2005有報（C-TRS-G-007）で裏付けた。若手・中堅・ベテラン節の人員数を未確認とし、主な限界1を更新した | R-KANEMATSU-GF-003（S-KANEMATSU-G-006を2026-12-06に再取得、2026-11-29最終改定の表示）、C-KANEMATSU-GR-001、C-TRS-G-007 | partial（重み付けの統一と未確認化は完了。当時の決算短信・有報・新聞による一次照合は取得できず未了で、限界に明記） |
| AUD-GEN-KANEMATSU-06 | minor | 時期区分(4)「FY2014〜現在：IFRS連結」は、FY2014の法定連結がJ-GAAPである事実と本文のJ-GAAP FY2014値の使用に矛盾していた | 企業境界と研究方法（区分(3)を1999年〜FY2014のJ-GAAP、(4)をFY2015〜のIFRSに変更。FY2014のIFRS組替値の併存を注記）、歴史的全期間（IFRS期の冒頭の記述）、model.md 適用限界 | S-KANEMATSU-G-003（第121期有報）、C-KANEMATSU-G-033、C-KANEMATSU-G-034 | fixed |
