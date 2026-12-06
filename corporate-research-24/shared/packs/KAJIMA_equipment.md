# 証拠パック｜KAJIMA｜equipment（正本台帳からの自動生成・引用は各レコードIDで行う）

## 法人同定

```json
{
 "status": "verified",
 "legal_name": "鹿島建設株式会社",
 "legal_name_en": "Kajima Corporation",
 "corporate_number": "8010401006744",
 "securities_code": "1812",
 "listed": true,
 "established": "1930-03（株式会社鹿島組設立）／創業1840",
 "headquarters": "東京都港区元赤坂一丁目3番1号",
 "boundaries": [
  {
   "period": "1840〜1930",
   "entity": "大岩／鹿島組",
   "relation": "predecessor",
   "scope_note": "個人事業・組織",
   "source_ids": [
    "S-KAJIMA-G-001",
    "S-KAJIMA-G-006"
   ]
  },
  {
   "period": "1930〜1947",
   "entity": "株式会社鹿島組",
   "relation": "predecessor",
   "scope_note": "同一法人の旧商号",
   "source_ids": [
    "S-KAJIMA-G-001",
    "S-KAJIMA-G-006"
   ]
  },
  {
   "period": "1947〜現在",
   "entity": "鹿島建設株式会社",
   "relation": "self",
   "scope_note": "単体と連結（子会社219・関連106）を区別。持分法含む",
   "source_ids": [
    "S-KAJIMA-G-001"
   ]
  },
  {
   "period": "2010-03〜",
   "entity": "鹿島道路株式会社",
   "relation": "subsidiary",
   "scope_note": "完全子会社化（連結子会社）",
   "source_ids": [
    "S-KAJIMA-G-001"
   ]
  }
 ],
 "consolidation_notes": "有報は連結（5セグメント）と提出会社（土木・建築・開発事業等）を併記。従業員・給与は提出会社、売上・利益は連結を区別して使用。法人番号は未取得。",
 "single_source_fields": [
  "corporate_number"
 ],
 "verification_issues": [],
 "source_ids": [
  "S-KAJIMA-G-001",
  "S-KAJIMA-G-002",
  "S-KAJIMA-G-006",
  "S-KAJIMA-E-001",
  "S-KAJIMA-E-009",
  "S-KAJIMA-E-010",
  "S-KAJIMA-E-019"
 ]
}
```

## 資料（32）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-013 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 1812.T (Kajima Corporation) | https://query1.finance.yahoo.com/v8/finance/chart/1812.T?range=max&interval=1mo&events=div,split |
| S-GCN-E-001 | company_esg_data | 鹿島建設株式会社 | None | FY2021〜FY2025 | partial |  | 鹿島環境データ集2026（脱炭素：単体・グループ スコープ別CO2排出量、省エネ設計に伴う削減量） | https://www.kajima.co.jp/sustainability/data/pdf/data_report2026r.pdf |
| S-GCN-E-010 | recruitment_platform | 株式会社マイナビ（企業提供情報） | None | 2026-03時点 | partial |  | 株式会社クリマテック 会社概要（マイナビ2027） | https://job.mynavi.jp/27/pc/search/corp224836/outline.html |
| S-GCN-E-017 | statutory_filing | 鹿島建設株式会社（EDINET提出） | None | FY2018 | partial | S-KAJIMA-G-004 | 鹿島建設 有価証券報告書 第122期（2018-04〜2019-03）（EDINET S100G4O0） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100G4O0.pdf |
| S-KAJIMA-E-001 | securities_report | 鹿島建設株式会社（EDINET提出） | 2026-06-24 | FY2025 (2025-04-01〜2026-03-31) | partial |  | 鹿島建設 有価証券報告書 第129期（2025-04〜2026-03） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YGGI.pdf |
| S-KAJIMA-E-002 | securities_report | 鹿島建設株式会社（EDINET提出） | 2020-06-26 | FY2019 (2019-04-01〜2020-03-31) | partial |  | 鹿島建設 有価証券報告書 第123期（2019-04〜2020-03） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100J072.pdf |
| S-KAJIMA-E-003 | securities_report | 鹿島建設株式会社（EDINET提出） | None | FY2017 (2017-04-01〜2018-03-31) | partial |  | 鹿島建設 有価証券報告書 第121期（2017-04〜2018-03） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100D6JZ.pdf |
| S-KAJIMA-E-004 | securities_report | 鹿島建設株式会社（EDINET提出） | None | FY2021 (2021-04-01〜2022-03-31) | partial |  | 鹿島建設 有価証券報告書 第125期（2021-04〜2022-03） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100OBLA.pdf |
| S-KAJIMA-E-005 | securities_report | 鹿島建設株式会社（EDINET提出） | None | FY2024 (2024-04-01〜2025-03-31) | partial |  | 鹿島建設 有価証券報告書 第128期（2024-04〜2025-03） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100W14C.pdf |
| S-KAJIMA-E-006 | securities_report | 鹿島建設株式会社（EDINET提出） | None | FY2020 (2020-04-01〜2021-03-31) | partial |  | 鹿島建設 有価証券報告書 第124期（2020-04〜2021-03） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100LN57.pdf |
| S-KAJIMA-E-007 | securities_report | 鹿島建設株式会社（EDINET提出） | None | FY2022 (2022-04-01〜2023-03-31) | partial |  | 鹿島建設 有価証券報告書 第126期（2022-04〜2023-03） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100R2GR.pdf |
| S-KAJIMA-E-008 | securities_report | 鹿島建設株式会社（EDINET提出） | None | FY2023 (2023-04-01〜2024-03-31) | partial |  | 鹿島建設 有価証券報告書 第127期（2023-04〜2024-03） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100TP3I.pdf |
| S-KAJIMA-E-009 | government | 国税庁 | 2026-12-06 | 2026-12-06時点 | partial |  | 国税庁 法人番号公表サイト 鹿島建設株式会社（法人番号8010401006744） | https://www.houjin-bangou.nta.go.jp/henkorireki-johoto.html?selHouzinNo=8010401006744 |
| S-KAJIMA-E-010 | corporate_history | 鹿島建設株式会社 | None | 1840〜現在 | partial |  | 鹿島建設 沿革（企業情報） | https://www.kajima.co.jp/prof/history/ |
| S-KAJIMA-E-011 | company_web | 鹿島建設株式会社 | None | 現行ページ(2026-12取得) | full |  | 鹿島建設 ZEB（ゼロ・エネルギー・ビル）トップ | https://www.kajima.co.jp/tech/energy_save/ |
| S-KAJIMA-E-012 | company_web | 鹿島建設株式会社 | None | 現行ページ(2026-12取得) | full |  | 鹿島建設 ZEB 01 エコ・デザイン | https://www.kajima.co.jp/tech/energy_save/design/index.html |
| S-KAJIMA-E-013 | company_web | 鹿島建設株式会社 | None | 現行ページ(2026-12取得) | partial |  | 鹿島建設 ZEB 03 エネルギーマネジメント | https://www.kajima.co.jp/tech/energy_save/e_management/index.html |
| S-KAJIMA-E-014 | company_web | 鹿島建設株式会社 | None | 現行ページ(2026-12取得) | partial |  | 鹿島建設 ZEB 広い視点でZEBを捉えて普及を目指します | https://www.kajima.co.jp/tech/energy_save/dissemination/index.html |
| S-KAJIMA-E-015 | company_web | 鹿島建設株式会社 | None | 現行ページ(2026-12取得) | full |  | 鹿島建設 エネルギーサービス（ES） | https://www.kajima.co.jp/technology/data/energy_service/ |
| S-KAJIMA-E-016 | company_web | 鹿島建設株式会社 | None | 現行ページ(2026-12取得) | full |  | 鹿島建設 エネルギーマネージメント（鹿島オペレーションアシスト） | https://www.kajima.co.jp/technology/data/energy/ |
| S-KAJIMA-E-017 | company_web | 鹿島建設株式会社 | None | 現行ページ(2026-12取得) | full |  | 鹿島建設 環境・省エネ技術（エンジニアリング事業） | https://www.kajima.co.jp/technology/data/energy_saving_technology/ |
| S-KAJIMA-E-018 | company_web | 鹿島建設株式会社 | None | 現行ページ(2026-12取得) | full |  | 鹿島建設 クリーンルームリニューアル技術 | https://www.kajima.co.jp/technology/data/clean_renewal/ |
| S-KAJIMA-E-019 | government | シンガポール経済開発庁（EDB） | 2024-06-20 | The GEAR 2023年8月開業〜2024年 | full |  | シンガポールのR&Dエコシステムで人的ネットワークを構築——技術革新を追求し続ける鹿島建設（シンガポール経済開発庁 進出企業事例） | https://www.edb.gov.sg/ja/industries-case-studies/case-studies-library/r-d-kajima.html |
| S-KAJIMA-E-020 | recruitment | 鹿島建設株式会社 | None | 現行ページ(2026-12取得) | full |  | 鹿島建設 新卒採用 活躍する職種と社員を知る｜設備技術系 | https://www.kajima.co.jp/prof/recruit/new/jobs/jobs05/index.html |
| S-KAJIMA-E-021 | recruitment | 鹿島建設株式会社 | None | 現行ページ(2026-12取得) | full |  | 鹿島建設 新卒採用 活躍する職種と社員を知る｜設備設計系 | https://www.kajima.co.jp/prof/recruit/new/jobs/jobs06/index.html |
| S-KAJIMA-E-022 | recruitment | 鹿島建設株式会社 | None | 現行ページ(2026-12取得) | full |  | 鹿島建設 新卒採用 活躍する職種と社員を知る｜エンジニアリング系 | https://www.kajima.co.jp/prof/recruit/new/jobs/jobs07/index.html |
| S-KAJIMA-E-023 | company_web | 鹿島建設株式会社 | None | 現行ページ(2026-12取得) | partial |  | 鹿島建設 データセンターソリューション リスクに強い！高信頼性の確保 | https://www.kajima.co.jp/technology/data_center/quality/ |
| S-KAJIMA-E-024 | academic_paper | ASHRAE | 2026-04 | The GEAR 設計 | not_retrieved |  | ASHRAE Journal 2026年4月号 Passive and Active Design in Singapore Headquarters | https://www.ashrae.org/technical-resources/publications-library/ashrae-journal/featured-articles/april-2026-passive-and- |
| S-KAJIMA-E-025 | company_web | 鹿島建設株式会社 | None | 現行ページ(2026-12取得) | partial |  | 鹿島建設 脱炭素ソリューション（M+3R） | https://www.kajima.co.jp/tech/carbon_neutral/ |
| S-KAJIMA-ER-001 | academic_index | 科学技術振興機構（J-STAGE） | 2026-12-06 | 2015〜2026年発行の登載論文 | partial | S-XE-001 | J-STAGE WebAPI 論文検索（service=3）所属照会：鹿島建物総合管理・クリマテック・鹿島建設（2015〜2026年発行、全文語別件数と題名） | https://api.jstage.jst.go.jp/searchapi/do?service=3 |
| S-KAJIMA-ER-002 | academic_paper | 公益社団法人空気調和・衛生工学会 | 2025 | 2025年大会 | partial |  | AI技術を用いたスマートウェルネスオフィスの設計に関する研究（第1報）適用建物の概要とAI制御システムの概要（空気調和・衛生工学会大会 学術講演論文集 2025 | https://www.jstage.jst.go.jp/article/shasetaikai/2025.09/0/2025.09_197/_article/-char/ja/ |
| S-KAJIMA-ER-003 | academic_paper | 公益社団法人空気調和・衛生工学会 | 2025 | 2025年大会 | partial |  | 立体的な環境場を持つワークプレイスの計画と検証（第2報）ワークプレイスのコンセプトと空調計画の概要（空気調和・衛生工学会大会 学術講演論文集 2025, p.5 | https://www.jstage.jst.go.jp/article/shasetaikai/2025.10/0/2025.10_57/_article/-char/ja/ |

## 査読記録の範囲と限界（32）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-KAJIMA-E-001 | S-KAJIMA-E-001 | partial | EDINETのPDFはpdftotextでは日本語フォント不足で抽出不能のためpdfminerで全文抽出したが、表・図は行順が崩れ（列と値の対応が分離する）、数値の列対応は文脈推定を含む。全150頁超のうち下記以外は未精読。 財務諸表注記、セグメント詳細、リスク全文、設備投資の数値は未精読。 |
| R-KAJIMA-E-002 | S-KAJIMA-E-002 | partial | EDINETのPDFはpdftotextでは日本語フォント不足で抽出不能のためpdfminerで全文抽出したが、表・図は行順が崩れ（列と値の対応が分離する）、数値の列対応は文脈推定を含む。全150頁超のうち下記以外は未精読。 |
| R-KAJIMA-E-003 | S-KAJIMA-E-003 | partial | EDINETのPDFはpdftotextでは日本語フォント不足で抽出不能のためpdfminerで全文抽出したが、表・図は行順が崩れ（列と値の対応が分離する）、数値の列対応は文脈推定を含む。全150頁超のうち下記以外は未精読。 |
| R-KAJIMA-E-004 | S-KAJIMA-E-004 | partial | EDINETのPDFはpdftotextでは日本語フォント不足で抽出不能のためpdfminerで全文抽出したが、表・図は行順が崩れ（列と値の対応が分離する）、数値の列対応は文脈推定を含む。全150頁超のうち下記以外は未精読。 |
| R-KAJIMA-E-005 | S-KAJIMA-E-005 | partial | EDINETのPDFはpdftotextでは日本語フォント不足で抽出不能のためpdfminerで全文抽出したが、表・図は行順が崩れ（列と値の対応が分離する）、数値の列対応は文脈推定を含む。全150頁超のうち下記以外は未精読。 ZEB Ready記述は文が行の途切れで一部欠落している。 |
| R-KAJIMA-E-006 | S-KAJIMA-E-006 | excerpt | 総額以外は未読。 |
| R-KAJIMA-E-007 | S-KAJIMA-E-007 | excerpt | 総額以外は未読。 |
| R-KAJIMA-E-008 | S-KAJIMA-E-008 | partial | EDINETのPDFはpdftotextでは日本語フォント不足で抽出不能のためpdfminerで全文抽出したが、表・図は行順が崩れ（列と値の対応が分離する）、数値の列対応は文脈推定を含む。全150頁超のうち下記以外は未精読。 |
| R-KAJIMA-E-009 | S-KAJIMA-E-009 | partial | 変更履歴の詳細は未読。 |
| R-KAJIMA-E-010 | S-KAJIMA-E-010 | partial | 年表の全項目は精読せず、設備関連項目の網羅確認なし。 |
| R-KAJIMA-E-011 | S-KAJIMA-E-011 | full | リンク先（K-ZeX詳細、認証実績表）は未取得。画像内情報は読めない。 |
| R-KAJIMA-E-012 | S-KAJIMA-E-012 | full | 定量値の記載は読み取れず。 |
| R-KAJIMA-E-013 | S-KAJIMA-E-013 | partial | 後半（再エネ・制御詳細）は未精読。 |
| R-KAJIMA-E-014 | S-KAJIMA-E-014 | partial | 認証実績の建物名・削減率は未読。 |
| R-KAJIMA-E-015 | S-KAJIMA-E-015 | full | 契約件数・資産規模は記載なし。 |
| R-KAJIMA-E-016 | S-KAJIMA-E-016 | full | 導入実績は記載なし。 |
| R-KAJIMA-E-017 | S-KAJIMA-E-017 | full | 定量効果は記載なし。 |
| R-KAJIMA-E-018 | S-KAJIMA-E-018 | full | 定量性能（清浄度クラス等）は記載なし。 |
| R-KAJIMA-E-019 | S-KAJIMA-E-019 | full | EDBによる進出企業事例記事であり、鹿島への取材に基づく。数値性能は記載なし。 |
| R-KAJIMA-E-020 | S-KAJIMA-E-020 | full | 資格名の記載なし。 |
| R-KAJIMA-E-021 | S-KAJIMA-E-021 | full | 氏名は記録しない。 |
| R-KAJIMA-E-022 | S-KAJIMA-E-022 | full |  |
| R-KAJIMA-E-023 | S-KAJIMA-E-023 | partial | thermal_airflowの節（熱・気流）は本文を精読していない。 |
| R-KAJIMA-E-024 | S-KAJIMA-E-024 | metadata | 本文未取得。記事内容を主張根拠に使用しない。 |
| R-KAJIMA-E-025 | S-KAJIMA-E-025 | partial | 各手法の詳細ページは未取得。 |
| R-GCN-E-001 | S-GCN-E-001 | partial | 自社開示（第三者検証付き項目あり）。他頁未読。表はpdftotextで抽出し列対応を目視確認。 |
| R-GCN-E-004 | S-GCN-E-010 | partial | 求人媒体掲載の企業提供値。売上の顧客別内訳（鹿島向け比率）は不明。 |
| R-KAJIMA-ER-001 | S-KAJIMA-ER-001 | partial | 件数・題名のみで本文未読。所属は部分一致で共著による重複を含み、鹿島建物総合管理の論文は大学・本体との共著が多い可能性がある。索引の収録範囲に偏り。個人名は記録しない。 |
| R-KAJIMA-ER-002 | S-KAJIMA-ER-002 | partial | 抄録のみ。建物名（The GEAR）は抄録に明記されておらず、シンガポールの研究開発オフィスという記述からの同定は推論。性能値は未取得。 |
| R-KAJIMA-ER-003 | S-KAJIMA-ER-003 | partial | 抄録にThe GEAR・シンガポールへの言及はない。施主名・所在地は抄録から不明。本文未読。 |
| R-KAJIMA-ER-004 | S-KAJIMA-E-001 | partial | セグメント注記・設備投資・リスク全文は未精読。語句検索は表記揺れを取りこぼす可能性。 |
| R-KAJIMA-ER-005 | S-GCN-E-001 | partial | p.8以降（資源循環・自然再興・第三者検証書）は未精読。カテゴリ11の用途別内訳・面積は非開示。FY2025グループScope1はカーボンニュートラル都市ガス反映値（25.5）と未反映値（25.8）が併記。 |

## 主張（74）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-KAJIMA-E-001 | fact | 2026-12時点 | connections | 鹿島建設株式会社の法人番号は8010401006744で、本店は東京都港区元赤坂一丁目3番1号である。 | S-KAJIMA-E-009@法人番号詳細ページ(support); S-KAJIMA-E-001@【表紙】(support) | 法人番号公表サイト取得内容は部分的。 |
| C-KAJIMA-E-002 | fact | 1840〜1930 | connections | 有価証券報告書の沿革によれば創業は1840（天保11）年で、1930年3月に株式会社鹿島組として会社組織に変更した。 | S-KAJIMA-E-001@【沿革】冒頭(support) | 創業年は自社記述。年表の各イベントの日付と事項はPDF抽出で分離し、個別日付の対応は一部未確認。 |
| C-KAJIMA-E-003 | fact | 1949 | people_roles,connections | 鹿島建設は建設業界初の研究所として1949年に鹿島建設技術研究所を設立したと自社沿革が記す。 | S-KAJIMA-E-010@年表1949年項(support) | 「業界初」の独立検証は未実施。 |
| C-KAJIMA-E-004 | fact | 1968 | connections | 1968年に日本初の超高層ビルとして霞が関ビルディング（地上36階）が完成したと自社沿革が記す。 | S-KAJIMA-E-010@年表1968年項(support) | 設備面（空調方式等）の記述は本資料に無い。 |
| C-KAJIMA-E-005 | fact | 2026-03-31 | connections | 鹿島建設の株式は東京証券取引所プライム市場に上場しており（ティッカー1812）、大株主上位は信託銀行の信託口が占め、最大は日本マスタートラスト信託銀行（信託口）の約15.20%で、単独で過半を持つ株主は大株主表に現れない。 | S-KAJIMA-E-001@【大株主の状況】/【株価情報】(support); S-KAJIMA-E-001@S-CORE-013参照(1812.T)(context) | 表のレイアウト崩れにより2位以下の持株比率と氏名の対応は未確認。実質株主は未確認。 |
| C-KAJIMA-E-006 | inference | 2026-03-31 | connections | 大株主表には公益財団法人鹿島学術振興財団・同鹿島美術財団、鹿島社員持株会、個人名義株主が含まれるが、有価証券報告書からは創業家（鹿島家）との同族支配の程度は確認できない。 | S-KAJIMA-E-001@【大株主の状況】(support) | 創業家関係の判断には株主名簿・有報外資料が必要。個人名は記録しない。同族経営の変遷は未確認。 |
| C-KAJIMA-E-007 | fact | FY2025 | connections,people_roles | 第129期の事業系統は、土木事業・建築事業・開発事業等のセグメントと、国内関係会社・海外関係会社から成り、設計（意匠・構造設計、その他設計、エンジニアリング）は開発事業等に区分される旨が記される。 | S-KAJIMA-E-001@【事業の内容】(support) | 該当文は行が途切れており「その他設計」の範囲（設備設計を含むか）は文面から確定できない。 |
| C-KAJIMA-E-008 | fact | FY2017〜FY2025 | connections,people_roles | 給排水衛生・空調設備工事等の設計・施工を行う株式会社クリマテックが鹿島建設の連結子会社として有報の関係会社に掲載されている（第121・123・129期で確認）。 | S-KAJIMA-E-001@【関係会社の状況】(1)連結子会社(support); S-KAJIMA-E-002@【関係会社の状況】(support); S-KAJIMA-E-003@【関係会社の状況】(support) | 議決権割合・資本金・従業員数は表の抽出が崩れ対応を確定できず未確認。 |
| C-KAJIMA-E-009 | fact | FY2017,FY2019 | connections | 第121期・第123期の有報は、クリマテック等が専門工事の請負を行い、その一部を鹿島が発注していると記す。 | S-KAJIMA-E-003@【事業の内容】国内関係会社(support); S-KAJIMA-E-002@【事業の内容】国内関係会社(support) | 第129期では同文の社名列挙が行末で欠け、クリマテックの明記を直接確認できていない。発注額は不明。 |
| C-KAJIMA-E-010 | fact | FY2025 | connections | 鹿島建物総合管理株式会社が建物総合管理業、鹿島リース株式会社が総合リース業を行い、その一部を鹿島が発注していると第129期有報が記す。 | S-KAJIMA-E-001@【事業の内容】国内関係会社(support) | 発注規模は不明。 |
| C-KAJIMA-E-011 | fact | 2026-03 | connections | 鹿島八重洲開発株式会社（グラントウキョウ サウスタワー）など、グループが保有・賃貸する不動産が有報の設備の状況に記載されている。 | S-KAJIMA-E-001@【設備の状況】賃貸中の主なもの(support) | 賃貸ビルの設備（熱源等）や運営主体は有報から不明。 |
| C-KAJIMA-E-012 | fact | FY2017〜FY2025 | energy,connections | 研究開発費総額（連結）は第121期103億円から第129期242億円へ増加し、研究開発は土木・建築のセグメント別に区分せず建設事業として記載される。 | S-KAJIMA-E-001@【研究開発活動】(support); S-KAJIMA-E-003@【研究開発活動】(support); S-KAJIMA-E-002@【研究開発活動】(support) | 設備・環境工学分野の研究費内訳は非開示。 |
| C-KAJIMA-E-013 | inference | FY2025 | hvac_air,thermal,energy | 第129期の研究開発の主要成果は施工自動化（A4CSEL等）、UHPFRC、制震、CO2コンクリート、メタン発酵装置などで、空調・換気・熱環境を主題とする成果は研究開発活動の節には見当たらない。 | S-KAJIMA-E-001@【研究開発活動】(support) | 節の先頭〜中盤を精読した範囲での判断で、後半未精読部分は未確認。有報は主要成果の抜粋に過ぎず、非掲載＝非実施ではない。 |
| C-KAJIMA-E-014 | fact | FY2025 | hvac_air,thermal,energy | 第129期の経営方針の成果事例として、アジア地域統括拠点「The GEAR」で自然換気を活用して空調依存を大幅に低減し、ASHRAE Technology AwardsのNew Commercial Building部門最優秀賞を獲得したと記す。 | S-KAJIMA-E-001@【経営方針…】技術立社として新たな価値を創る(support) | 受賞の独立確認（ASHRAE本文）は403で未取得。 |
| C-KAJIMA-E-015 | fact | 2023-08〜2024 | hvac_air,thermal,energy,connections | The GEARはシンガポールで2023年8月に開業した延べ床面積約13,000m2の建物で、アジア本社・R&Dセンター・オープンイノベーションハブの機能を持ち、自然換気と天井ファンを組み合わせた半屋外ワークスペースやセンサーデータに基づく空調・照明制御を採用したとEDB記事が述べる。 | S-KAJIMA-E-019@「鹿島の建設技術が凝縮されたショーケース「The GEAR」」(support) | エネルギー消費量・快適性指標など定量実績は記載なし。 |
| C-KAJIMA-E-016 | fact | 2013〜2024 | people_roles,connections,thermal | 鹿島技術研究所シンガポール（KaTRIS）は2013年9月開設の鹿島初の海外研究開発拠点で、スタッフは約30人（日本人・シンガポール人が中心）、建物内の快適環境の研究も担うとEDB記事が述べる。 | S-KAJIMA-E-019@KaTRIS記述(support) | 組織上の位置づけ（技術研究所との指揮関係）と研究費は不明。個人名は記録しない。 |
| C-KAJIMA-E-017 | fact | 2018〜2024 | hvac_air,thermal | EDB記事は、シンガポール国立大学（NUS）と2018年にMOUを締結し、新型コロナ飛沫に関する研究を進めたこと、天井ファンの活用が感染リスクの低減に関わることを述べる（本文は途中までの記述で結果の詳細は未取得）。 | S-KAJIMA-E-019@NUS MOU・飛沫研究の段落(support) | 効果の大きさ・条件は記事に無く、換気・空気質と省エネのトレードオフは評価不能。 |
| C-KAJIMA-E-018 | fact | 現行 | energy,thermal,connections | 鹿島のZEBは「エコ・デザイン」「エコ・ワークスタイル」「エネルギーマネジメント」「再生可能エネルギー」の4アプローチで、エコ・デザインは建築と設備を統合した省エネデザインと位置づけられる。 | S-KAJIMA-E-011@ページ全体(support); S-KAJIMA-E-012@01 エコ・デザイン(support) | 実績数値は当ページに無し。 |
| C-KAJIMA-E-019 | fact | 現行 | hvac_air,thermal,energy | 温熱環境計画として、日射制御・断熱・自然換気等のパッシブデザインと高度な空調制御（ビル用マルチ空調機の高効率制御等）のアクティブデザインを組み合わせると自社ページが説明する。 | S-KAJIMA-E-012@温熱環境計画(support) | 性能指標（一次エネ削減率等）の個別値は未取得。 |
| C-KAJIMA-E-020 | fact | 現行 | energy,hvac_air | エネルギーフォルト検知システム「EF Detector」は、鹿島が蓄積した建築設備の運用知見に基づく検知ルールでBEMS等の計測データを解析し運用上のエネルギー無駄を検知し、B・OAネットでビル設備系と業務系を統合したデータ可視化も行うと自社ページが説明する。 | S-KAJIMA-E-013@エネルギーの見える化(support) | 導入件数・削減効果は記載なし。 |
| C-KAJIMA-E-021 | fact | 現行 | energy,connections | 鹿島はZEBの究極目標をNet ZEBとしつつ、経済的に実現性の高いNearly ZEBやZEB Readyの普及も重視し、顧客ニーズに応じて高度な提案と汎用技術の組合せを使い分けると説明する。 | S-KAJIMA-E-014@本文(support) | 認証実績の件数は未取得。 |
| C-KAJIMA-E-022 | fact | FY2024 | energy,connections | 第128期有報は、鹿島設計施工のHareza Tower（東京都豊島区）が超高層複合用途ビルとして初のZEB Ready認証（認証の文言は行末で一部欠落）を得たと記す。 | S-KAJIMA-E-005@経営成績等の事例記述（テキスト行2502付近）(support) | 「初」は自己申告で独立確認なし。一次エネ削減率は不明。 |
| C-KAJIMA-E-023 | fact | FY2019 | energy,hvac_air,connections | 2019年度に鹿島と鹿島建物総合管理は日本マイクロソフトと連携し、空調・照明の稼働状況、室内環境、エネルギー消費等をIoTでクラウドに蓄積しAIで分析する建物管理プラットフォーム「鹿島スマートBM」を開発し、同年度中に国内既存建物へ適用したと第123期有報が記す。 | S-KAJIMA-E-002@【研究開発活動】③(support) | 適用建物数・効果は不明。 |
| C-KAJIMA-E-024 | fact | 現行 | energy,connections | 鹿島オペレーションアシストはBEMSの進化形として設備機器の運転効率・エネルギー費用・CO2排出量をリアルタイムで見える化し、運転領域曲線からの逸脱でメンテナンス時期を通知し、需要率・負荷率の集計で将来の設備容量選定を支援すると説明される（エネルギー製造設備を持つ施設が主な対象）。 | S-KAJIMA-E-016@ページ全体(support) | 導入実績・削減率の記載なし。 |
| C-KAJIMA-E-025 | fact | 現行 | connections,energy,thermal,people_roles | 鹿島のエネルギーサービス（ES）は、顧客に代わり鹿島が熱源（冷凍機・ボイラ）、電気、再エネ、水処理等の設備の所有者となり、計画・設計・施工・維持管理・最適運用をワンストップで提供する契約で、期間は原則15年、毎月定額料金で、資格保有者を含む専門家が管理する。 | S-KAJIMA-E-015@ページ全体(support) | 契約件数・資産額・実績はページ上不明。電気・ガス契約は顧客が行うとの注記あり。 |
| C-KAJIMA-E-026 | fact | 現行 | thermal,energy,hvac_air | エンジニアリング事業向けの環境・省エネ手法として、適切な機器選定、搬送動力の低減、機器運転の高効率化、廃熱利用、再生可能エネルギーの利用、脱フロン・脱炭素化対応を挙げる。 | S-KAJIMA-E-017@手法メニュー(support) | 定量効果は記載なし。 |
| C-KAJIMA-E-027 | fact | 現行 | hvac_air,connections | クリーンルームリニューアル技術として、低振動・発塵・アウトガスに配慮した「居ながらリニューアル」を提供し、リニューアルに併せてBCP・省エネ対策を実施する需要を挙げる。 | S-KAJIMA-E-018@ページ全体(support) | 清浄度クラス・換気回数・電力等の性能値は記載なし。 |
| C-KAJIMA-E-028 | fact | 現行 | connections,people_roles | 鹿島のエンジニアリング系業務は製造施設のプラント・物流設備を計画から設計・施工・試運転まで担い、対象は医薬品・化粧品・食品の製造施設や物流施設で、有報の役員職位にはエンジニアリング事業本部が存在する。 | S-KAJIMA-E-022@ページ全体(support); S-KAJIMA-E-001@【役員の状況】職位(support) | 専業エンジニアリング会社との分業差は自社主張。 |
| C-KAJIMA-E-029 | fact | 現行 | connections,people_roles | 設備技術系の採用ページは、鹿島の設計施工案件の比率が7割を超え、施工の知見を設計に早期にフィードバックでき、現場ではBIMを活用し、工事図面は設備専門会社の協力のもとで作成して施工すると述べる。 | S-KAJIMA-E-020@phase 01・phase 03(support) | 比率の対象年度・定義（件数か金額か）は未記載。 |
| C-KAJIMA-E-030 | fact | 現行 | people_roles | 設備技術系のキャリアパスは新入社員→設備担当者→設備主任→設備課長代理→設備課長を経て、現場スペシャリスト系（設備次長・設備長）、職場マネジメント系（副所長・所長）、管理部門系（グループ長・設備工事管理部長）に分岐すると示される。 | S-KAJIMA-E-020@キャリアパス(support) | 年次の目安は記載なし。 |
| C-KAJIMA-E-031 | fact | 現行 | people_roles | 設備設計系は電気・空調・給排水・防災設備の計画・設計・設計監理・検収を担い、年次区分は1年次新入社員、2〜5年次設計担当、6〜10年次アシスタントチーフ・チーフ、11年次以降チーフ・グループリーダーとされる。 | S-KAJIMA-E-021@about・キャリアパス(support) | 年次は目安で実際の昇格実態は不明。 |
| C-KAJIMA-E-032 | fact | 現行（2010年入社） | people_roles,connections | 設備設計系の公開例として、2010年入社の建築設計本部 設備設計統括グループのチーフエンジニアが、マンション・複合ビル・学校・公共施設・研究所を経て現在は半導体工場の設備設計に従事すると紹介される（氏名は記録しない）。 | S-KAJIMA-E-021@社員紹介(support) | 選抜された紹介事例で代表性不明。 |
| C-KAJIMA-E-033 | fact | 現行（2017年入社） | people_roles | 設備技術系の公開例として、2017年入社（電気工学科卒）が九州支店で電気設備の施工管理に従事し、担当プロジェクトのコスト管理を任されていると紹介される（氏名は記録しない）。 | S-KAJIMA-E-020@社員紹介(support) | 選抜された紹介事例。 |
| C-KAJIMA-E-034 | fact | 現行 | people_roles | 新卒採用の設備技術系・設備設計系・エンジニアリング系の各職種紹介ページには、建築設備士・管工事施工管理技士・エネルギー管理士など資格名の記載は検出されなかった。 | S-KAJIMA-E-020@全文語句検索(support); S-KAJIMA-E-021@全文語句検索(support); S-KAJIMA-E-022@全文語句検索(support) | 未記載は資格非重視を意味しない。採用要項・研修制度ページは未取得。 |
| C-KAJIMA-E-035 | inference | 2026-06 | people_roles,connections | 第129期有報の役員職位一覧には建築設計本部、建築管理本部、エンジニアリング事業本部、環境本部、開発事業本部、メカトロニクス・ソリューション部、技術研究所などがあり、「設備」を冠する本部名は確認できない。 | S-KAJIMA-E-001@【役員の状況】職位(support) | 執行役員レベルの記載のみで、部・グループレベル（設備設計統括グループ等）は役員表に現れない。 |
| C-KAJIMA-E-036 | fact | 2026-03-31 | people_roles,connections | 連結従業員は21,170人（建築事業6,086、土木2,582、開発事業等291、国内関係会社5,612、海外関係会社6,599）、提出会社は8,959人（平均41.2歳、勤続15.7年）で、設備関連職の人員数は有報に開示されていない。 | S-KAJIMA-E-001@【従業員の状況】(support) | 設備系人員は未確認（未開示であり0ではない）。表のレイアウト崩れで一部の数値対応は推定。 |
| C-KAJIMA-E-037 | fact | FY2021〜FY2050 | wlc,energy,people_roles | CO2排出目標は2021年度比で2030年度までにスコープ1・2を42%、スコープ3（カテゴリ1・11）を25%削減し、2050年度に実質ゼロとし、サステナビリティ委員会（社長が委員長）と環境委員会が気候変動施策を審議し、環境本部地球環境室が評価の中心となる。 | S-KAJIMA-E-001@気候変動・指標と目標(support) | 中間目標（2026年度23%/10%）の列対応は表崩れのため推定。 |
| C-KAJIMA-E-038 | fact | FY2025 | wlc,energy,connections | 有報は建設業の特性として、セメント・鉄の製造時排出が大きいこと、建物の運用年数が長く発注者の排出に大きく影響することを挙げ、ZEBや再エネ関連工事市場・低炭素施工技術を関連性の高い移行リスク・機会として特定している。 | S-KAJIMA-E-001@気候変動 リスクと機会(support) | 機会・リスクの財務影響額は記載を確認できていない。 |
| C-KAJIMA-E-039 | inference | FY2021〜FY2024 | wlc,energy | 連結のスコープ1・2は2021年度約37.4万t、2023年度約41.4万t、2024年度約43.2万tで、2021年度比で約15%増となっている（列対応は表の並びからの推定）。 | S-KAJIMA-E-001@CO2排出量実績表(support) | 2025年度実績は2026年7月頃ウェブ掲載予定で本資料には無い。基準年からの増加は活動量増も一因と考えられるが原単位は未確認。 |
| C-KAJIMA-E-040 | inference | FY2021〜FY2024 | wlc | 連結のスコープ3は2021年度約1,345万t、2023年度約1,936万t、2024年度約1,355万tと年度間の振れが大きく、2024年度はスコープ1・2の約31倍で、うちカテゴリ1+11が約1,183万tと大半を占める（列対応は推定）。 | S-KAJIMA-E-001@CO2排出量実績表(support) | カテゴリ1とカテゴリ11の個別値は未分離。振れの原因（工事量・材料構成・算定条件変更）は未確認。 |
| C-KAJIMA-E-041 | fact | FY2021〜FY2025 | wlc,connections | 低炭素・CO2固定コンクリート（CUCO・CO2-SUICOM等）は、NEDOグリーンイノベーション基金事業への参画のもと、第125〜129期の研究開発活動で継続的に取り上げられ、第127期はCO2排出量70%削減コンクリート、第129期は横浜市との地産地消モデル連携を記す。 | S-KAJIMA-E-004@【研究開発活動】NEDO GI基金(support); S-KAJIMA-E-008@【研究開発活動】(support); S-KAJIMA-E-001@【研究開発活動】横浜市連携(support) | ライフサイクル全体（運用・設備）のCO2算定ではなく材料側（セメント）対策が中心。 |
| C-KAJIMA-E-042 | fact | FY2025 | wlc | 第129期有報の抽出テキストでは「ホールライフカーボン」「LCA」「ライフサイクル」の語は検出されず、建物全体のライフサイクル評価手法の記述は有報本文からは確認できない。 | S-KAJIMA-E-001@全文語句検索(support) | 抽出テキストの文字化けで語を取りこぼす可能性があり、非記載＝非実施ではない。 |
| C-KAJIMA-E-043 | fact | 現行 | wlc,energy | ZEBページはK-ZeX（Kajima - net Zero X）を「ライフサイクルで建物のZeXを実現、CO2排出量をゼロに」と紹介するが、リンク先の算定境界・手法は取得していない。 | S-KAJIMA-E-011@ページ下部(support) | K-ZeXの算定境界（A1-A5等）・原単位・機能単位は未確認。 |
| C-KAJIMA-E-044 | fact | FY2021 | thermal,energy,connections | 2021年度に鹿島はゼネラルヒートポンプ工業とNEDO事業で天空熱源ヒートポンプ（SSHP）システムをトヨタ自動織機大府工場に設置して実証を開始し、設計から運用までのコンソーシアムでコスト低減と削減を目指したと第125期有報が記す。 | S-KAJIMA-E-004@【研究開発活動】③(support) | 実証結果（COP・削減量）は本資料に無い。 |
| C-KAJIMA-E-045 | fact | FY2019,FY2025 | connections | 第129期・第123期の有報の抽出テキストに「地域冷暖房」「熱供給」の語は検出されず、鹿島の地域冷暖房・熱供給事業との連結は有報上確認できない（非関連〜未確認）。 | S-KAJIMA-E-001@全文語句検索(support); S-KAJIMA-E-002@全文語句検索(support) | 日本熱供給事業協会等の外部台帳は未確認。 |
| C-KAJIMA-E-046 | fact | 現行 | connections,thermal,hvac_air | データセンター向けソリューションの公開ページはBCPリスク分析、免震、構造計画を主に示し、熱・気流（thermal_airflow）の節へのリンクが存在するが本文は未精読である。 | S-KAJIMA-E-023@ページ冒頭〜構造計画(support) | 冷却方式・PUE等の熱環境記述は未確認。 |
| C-KAJIMA-E-047 | fact | FY2025 | connections,people_roles | 海外関係会社として米国（北米）、欧州、アジア（シンガポール等）、オセアニアに現地法人があり建設・開発事業を行い、海外関係会社の従業員は6,599人、シンガポール法人は1988年設立とEDB記事は述べる。 | S-KAJIMA-E-001@【事業の内容】(5)海外関係会社,【従業員の状況】(support); S-KAJIMA-E-019@The GEAR段落(support) | 現地法人別の設備関連事業内容は不明。 |
| C-KAJIMA-E-048 | fact | FY2017〜FY2025 | connections | 連結売上高は第121期1兆8,306億円、第123期2兆107億円、第129期3兆672億円で、第129期の営業利益は2,407億円（前期比+58.5%）である。 | S-KAJIMA-E-001@経営成績(support); S-KAJIMA-E-002@経営成績(support); S-KAJIMA-E-003@経営成績(support) | 名目値。セグメント別・設備関連の収益は非開示。 |
| C-KAJIMA-E-049 | estimate | FY2017〜FY2025 | energy,connections | 研究開発費の連結売上高比は第121期約0.56%、第123期約0.82%、第129期約0.79%と算出される。 | S-KAJIMA-E-001@売上・R&D総額から算出(support); S-KAJIMA-E-002@同(support); S-KAJIMA-E-003@同(support) | R&D総額は連結で、売上は連結（セグメント間含む定義差は未調整）。 |
| C-KAJIMA-E-050 | interpretation | 現行 | connections,energy,people_roles | ES（所有型）と設計施工（請負型）の双方を提供しており、設備の費用・運用リスクの負担者が契約形態により鹿島側（ES）と顧客側（請負・引渡し後）に分かれる構造が公開資料から読み取れる。 | S-KAJIMA-E-015@ES概要(support); S-KAJIMA-E-020@設計施工・施工管理(support) | ES実績の規模が不明で、事業全体における比重は未確認。引渡し後の保守を鹿島グループが担う範囲（鹿島建物総合管理）も未確認。 |
| C-KAJIMA-E-051 | interpretation | FY2025 | connections,energy | 環境・省エネ技術の公開説明の多くは製造施設や顧客施設向けのメニューで、鹿島のR&D・成果事例の語りでは構造・施工・材料側（制震、自動化、CO2コンクリート）の比重が大きい。 | S-KAJIMA-E-001@【研究開発活動】全体(support); S-KAJIMA-E-017@ページ全体(support) | 件数の定量集計はしていない。 |
| C-KAJIMA-E-052 | fact | 2026-04 | hvac_air,thermal | The GEAR関連のASHRAE Journal 2026年4月号記事の存在は検索結果のタイトルで示唆されるが、サイトがHTTP 403で本文を取得できず、内容の検証はできていない。 | S-KAJIMA-E-024@URLのみ(support) | 本文未取得につき内容主張には使用しない。 |
| C-GCN-E-003 | fact | FY2021〜FY2025 | wlc,energy | 鹿島環境データ集2026によれば、グループのScope3カテゴリ11（当該年度竣工建物の60年分の運用時CO2）はFY2021〜FY2025に615.7・935.3・944.7・488.4・831.2万t-CO2、カテゴリ1は615.3・921.6・828.4・695.0・610.5万t、Scope3合計は1,345.3・2,030.0・1,936.0・1,355.1・1,557.8万tである。単体のカテゴリ11は409.7・546.6・543.1・201.3・502.4万t。カテゴリ13は2021・2022年度のグループ内ダブルカウントを見直し、カテゴリ15は2023年度から子会社・関連会社 | S-GCN-E-001@p.4 単体表、p.5 グループ表・注記(support) | カテゴリ11の用途別原単位・面積は非開示。2025年度は速報か確定かの区別をデータ集上で確認していない。 |
| C-GCN-E-004 | inference | FY2021〜FY2025 | wlc,model | 鹿島グループのカテゴリ11の年次対数変化の標準偏差（0.54）は連結売上高（0.04）の約14.6倍で、売上高との相関はr≈0（水準−0.004、変化率−0.006、n=5/4）。FY2024は売上高+9%に対しカテゴリ11は−48%、Scope3合計は−30%であった。 | S-GCN-E-001@p.5 グループ表(support); S-KAJIMA-E-001@【主要な経営指標等の推移】売上高(support) | n=5の短系列。竣工時期・用途の分布は非開示で、竣工コホートが主因かは間接推論。 |
| C-GCN-E-005 | fact | FY2021〜FY2025 | energy,wlc | 鹿島の「建物の省エネルギー設計に伴うCO2削減量」（当該年度竣工の自社設計建物の年間削減量×20年）はFY2021〜FY2025に20.5・42.2・42.2・45.3・76.4万t-CO2と増加した。 | S-GCN-E-001@p.6 建物の省エネルギー設計に伴うCO2削減量(support) | 設計値ベースの削減貢献量で、カテゴリ11（60年）とは年数・対象（自社設計）が異なり直接比較できない。 |
| C-GCN-E-010 | fact | FY2025 | people_roles,connections | 鹿島建設の100%子会社クリマテック（空気・衛生・電気設備の設計施工）の売上高は286億円（2026年3月期）、従業員375名で、鹿島の建築事業セグメントの外部顧客売上高1兆1,809億円（FY2025）の2.4%に相当する。 | S-GCN-E-010@会社概要(support); S-KAJIMA-E-001@セグメント情報 外部顧客への売上高（建築事業）(support) | クリマテック売上の鹿島向け比率は不明（他社・官庁向けを含む）。比率は上限の目安。 |
| C-GCN-E-017 | estimate | FY2017〜FY2025 | rd,model | 鹿島の有報【研究開発活動】節における空調・換気・ZEB・省エネ等の語の出現比率（空調エネルギー系÷（空調エネルギー系＋材料系＋構造施工系））はFY2017〜FY2025に0・0・0.08・0.21・0.15・0.02・0・0・0で、FY2025は材料系21・構造施工系66に対し空調エネルギー系0であった。 | S-KAJIMA-E-001@【研究開発活動】(support); S-KAJIMA-E-003@【研究開発活動】(support); S-GCN-E-017@【研究開発活動】(support) | 語の計数は粗い代理で、研究費の配分そのものではない。 |
| C-KAJIMA-ER-001 | fact | FY2021〜FY2025 | connections,model | 提出会社（単体）の売上高はFY2021〜FY2025に12,449・14,328・15,530・15,600・17,101億円、経常利益は924・1,033・1,150・1,270・1,901億円で、単体経常利益率は約7.4%・7.2%・7.4%・8.1%・11.1%と算出される。 | S-KAJIMA-E-001@PDF p.3 (2)提出会社の経営指標等(support) | 利益率は本タスクの算出値。単体は開発事業等を含む。 |
| C-KAJIMA-ER-002 | fact | FY2021〜FY2025 | wlc,energy | 鹿島建設単体のScope3カテゴリ11（当該年度竣工建築物の運用時CO2×60年）はFY2021〜FY2025に409.7・546.6・543.1・201.3・502.4万t-CO2、カテゴリ1は405.6・570.2・500.8・437.9・375.0万t、Scope3合計は878.8・1,208.2・1,143.7・738.6・946.8万tである。カテゴリ15は2023年度から子会社・関連会社分を計上し、カテゴリ13は2021・2022年度のグループ内ダブルカウントを見直している。 | S-GCN-E-001@p.5 鹿島建設単体 スコープ別CO2排出量・注記(support) | 用途別・面積は非開示。カテゴリ11は設計段階の推計で運用実測ではない。 |
| C-KAJIMA-ER-003 | estimate | FY2021〜FY2025 | wlc,model | RUN-KAJIMA-ER-01で、単体カテゴリ11の年次対数変化の標準偏差は単体売上の14.1倍（グループでは連結売上の14.7倍）であった。水準の相関は単体r=0.05・グループr≈0、対数変化の相関は単体0.77・グループ−0.01（いずれもn=4〜5）で、単体の符号一致は4年中2年。FY2024は単体売上+0.5%に対し単体カテゴリ11は−63%（対数−0.99）であった。 | S-KAJIMA-E-001@PDF p.3 単体売上(support); S-GCN-E-001@p.5・p.6 カテゴリ11(support) | n=4の差分で相関は外れ値（FY2024・FY2025）に支配され不安定。売上は進行基準で竣工時点とずれる。 |
| C-KAJIMA-ER-004 | fact | FY2024〜FY2025 | connections,model | 提出会社の建築工事の完成工事高はFY2024 10,535億円→FY2025 11,829億円（+12.3%）、建築受注高は13,347億円→15,557億円で、建築受注の特命比率（請負金額比）は45.0%→52.7%に上昇した。建築工事の期末繰越高は1兆7,503億円（FY2024末）から2兆1,231億円（FY2025末）に増えた。 | S-KAJIMA-E-001@PDF pp.30-31 提出会社単独の受注高及び売上高の状況 a・c・d(support) | 完成工事高は竣工棟数・床面積ではない。特命比率は2期のみ。 |
| C-KAJIMA-ER-005 | fact | FY2025 | connections,hvac_air | FY2025の提出会社の主な完成工事には、Rapidus新工場IIM-1、SMC Japan Technical Center building A〜C、MoN Takanawa、豊洲セイルパークビル、BASEGATE横浜関内タワー、表参道Grid Tower、神楽山風力発電所などが含まれる。 | S-KAJIMA-E-001@PDF p.31 完成工事のうち主なもの(support) | 各工事の設備内容（クリーンルーム仕様、空調方式）・設計者・設備施工者は有報に記載がない。 |
| C-KAJIMA-ER-006 | fact | FY2025 | hvac_air,thermal,energy | 第129期有報の【研究開発活動】節（PDF pp.37-39）全文の語句検索で「空調」「換気」「ZEB」「省エネ」等の空調・換気・熱系の語は検出されず、The GEARの自然換気活用による空調依存低減とASHRAE賞は【経営方針】側の成果事例（PDF p.15）として記載されている。 | S-KAJIMA-E-001@PDF pp.37-39 研究開発活動（全節）・PDF p.15 経営方針の成果事例(support) | 語句検索は表記揺れを取りこぼす可能性。非記載は非実施を意味しない。 |
| C-KAJIMA-ER-007 | fact | FY2021〜FY2025 | energy,wlc | 鹿島グループのScope1はFY2021〜FY2025に24.5・29.1・27.1・28.3・25.5万t（FY2025はカーボンニュートラル都市ガス反映値、未反映25.8）、Scope2は12.9・13.8・14.3・14.9・13.9万tで、FY2025のScope1+2の内訳は単体22.0、国内グループ会社8.7、海外グループ会社8.8万tである。 | S-GCN-E-001@p.6 鹿島グループ スコープ別CO2排出量・会社区分表・注記(support) | 係数基準（マーケット/ロケーション）の別は当該頁で未確認。 |
| C-KAJIMA-ER-008 | fact | FY2021〜FY2026 | wlc,energy | 2025年度実績はScope1,2が39.5万t（2021年度比+5.4%、年度目標は−18.4%）、Scope3（サプライチェーン上流・下流、カテゴリ1+11に相当）が1,442万t（同+17.1%、年度目標は−8%）で、いずれも目標に届いていない。3か年（2024〜2026年度）目標はScope1,2が−23%、Scope3が−10%である。 | S-GCN-E-001@p.3 3か年目標と2025年度実績(support) | 1,442万tはグループのカテゴリ1（610.5）+カテゴリ11（831.2）の和に一致し、Scope3全体（1,557.8）ではない（本タスクの照合）。 |
| C-KAJIMA-ER-009 | fact | FY2021〜FY2025 | energy | 鹿島建設単体の建設現場の化石燃料使用量はFY2021〜FY2025に59.7・75.2・70.7・74.5・65.5万MWh、電力購入量は9.4・11.4・11.8・13.2・13.3万MWhで、グリーン電力購入はFY2025に初めて2.8万MWh（建設現場1.1、オフィス・不動産1.7）計上された。オフィス・不動産（共用部）の電力購入量は2.8万MWh（FY2021）から5.0万MWh（FY2025）に増えた。FY2025のオフィス・不動産（共用部）のCO2排出量は2.2万tで、単体Scope1+2（22.0万t）の約1割である。 | S-GCN-E-001@p.7 鹿島建設単体 エネルギー使用量、p.4 マテリアルフロー（オフィス・不動産）、p.6 会社区分表(support) | オフィス・不動産の増加理由（対象施設の増加か使用増か）は記載なし。 |
| C-KAJIMA-ER-010 | inference | FY2021〜FY2025 | energy,model | RUN-KAJIMA-ER-01で、グループScope1+2の前年比はFY2022 +14.7%、FY2023 −3.5%、FY2024 +4.3%、FY2025 −8.8%で、Scope1の対数変化は単体の建設現場化石燃料の対数変化とr=0.996で連動した。年5%超の2回のうち、FY2025には調達属性の変更（グリーン電力の初計上、カーボンニュートラル都市ガス反映）が同年度に開示されているが、FY2022（+14.7%、現場化石燃料+26%）には資産イベント・算定定義変更・調達属性変更の開示は環境データ集に見当たらない（同年の注記はカテゴリ13のダブルカウント見直しでScope1+2には及 | S-GCN-E-001@p.5〜p.7 系列・注記(support) | n=4。単体の現場燃料でグループScope1を代理。有報・統合報告書の増減説明は未照合。 |
| C-KAJIMA-ER-011 | fact | FY2025〜FY2030 | energy,hvac_air,wlc | 設計段階の2025年度実績は、ZEB/ZEH等ラベリング制度の活用65.86%（年度目標：新築JOBの60%以上）、ZEB/ZEH認証取得6件（同10件以上）、社内省エネ基準（ZEB/ZEH水準）の達成（事務所・学校・工場BEI≦0.504、ホテル・物販・飲食・病院・集会BEI≦0.554）である。3か年目標は運用段階CO2削減40%以上（2013年省エネ基準比）、2030年度目標は単体の設計でZEB水準100%実現である。 | S-GCN-E-001@p.2 2050年に向けたKPIと目標、p.3 【設計】スコープ3（下流）(support) | BEIは設計値（省エネ計算）で運用実測ではない。対象件数・面積は記載なし。認証取得件数は目標未達。 |
| C-KAJIMA-ER-012 | estimate | FY2021〜FY2025 | energy,wlc,model | RUN-KAJIMA-ER-01で、省エネ設計削減量（自社設計竣工建物の年間削減量×20年）と単体カテゴリ11（全竣工建物×60年）の前年差の相関は0.82（グループ0.79、n=4）だが符号一致は4年中2年で、FY2024は削減量+7%に対しカテゴリ11−63%と逆向きだった。年換算削減量÷年換算単体カテゴリ11は0.15・0.23・0.23・0.68・0.46と推移した。 | S-GCN-E-001@p.5 カテゴリ11、p.7 省エネ設計削減量・注記(support) | 母集団が異なる（自社設計竣工のみ vs 全竣工）ため比は性能指標ではなく混合比。n=4。 |
| C-KAJIMA-ER-013 | fact | 2015〜2026 | people_roles,connections,hvac_air,energy | J-STAGEの所属照会（2015〜2025年発行）で、建物総合管理子会社の鹿島建物総合管理は27件（全文語「空調」21件）あり、題名は竣工後の運用実績、保全・運用データに基づく維持管理の合理化（AHU・送風機の信頼性解析）、大学キャンパスの換気量・外気量制御の実測など運用・保全側に集中する。設備工事子会社クリマテックは6件（同4件）で設計用単位給水量等、本体（鹿島建設）は空調226件、BEMS34件、自然換気26件（2015〜2026年）であった。 | S-KAJIMA-ER-001@totalResults・題名（affil=鹿島建物総合管理/クリマテック/鹿島建設）(support) | 所属は部分一致で共著を含み、本文は未読。件数は規模で正規化していない。 |
| C-KAJIMA-ER-014 | fact | 2025 | hvac_air,energy,thermal,people_roles | 2025年の空気調和・衛生工学会大会で、鹿島建設（4名）とアズビル（2名）の所属の論文が、シンガポールに建設した研究開発オフィスで在室者の環境嗜好性情報を用いて快適性と省エネルギー性を最適化するAI制御システムを開発したと報告している（第2報・第3報で人流解析と測定データを報告予定）。 | S-KAJIMA-ER-002@抄録・著者所属(support) | 建物がThe GEARであることは抄録に明記がなく推論（C-KAJIMA-E-015の記述と整合）。性能値は未取得。 |
| C-KAJIMA-ER-015 | fact | 2025 | hvac_air,thermal,connections | 2025年の同学会大会で鹿島建設所属の論文が、空調・衛生施工会社の研究開発拠点の新築計画（デシカント外調機の運用検討、装置容量・空調運転モード移行条件の検証）を報告しているが、抄録にはThe GEAR・シンガポールへの言及はない。 | S-KAJIMA-ER-003@抄録・著者所属(support) | 本文未読。シーリングファンの語は索引の全文検索一致のみで、本文での用途は未確認。 |
| C-KAJIMA-ER-016 | inference | 2025〜2026 | hvac_air,thermal,connections | 2026年12月時点で、FY2025有報の研究開発活動節と、J-STAGEで確認した鹿島建設所属の2025〜2026年の題名・抄録の範囲では、The GEAR/KaTRISを出所として明示した国内案件への空調・換気技術の適用記載は確認できなかった。The GEARの知見は、国内では経営方針の成果事例（有報）と国内学会での技術報告（本体・制御メーカー共著）として現れている。 | S-KAJIMA-E-001@PDF pp.37-39・p.15(support); S-KAJIMA-ER-002@抄録(support); S-KAJIMA-ER-001@affil=鹿島建設×シンガポール/シーリングファン/自然換気 題名(support) | ニュースリリース・技術ページの網羅検索は未実施で、不存在の証明ではない。 |
| C-KAJIMA-ER-017 | fact | FY2024〜FY2026（予想） | connections,wlc,model | 第129期有報は、建築事業（提出会社の建築工事）の売上高がFY2025に複数の大型竣工工事の進捗を主因に1兆1,829億円となり、売上総利益率は受注時利益率の向上が緩やかに継続したことと施工中のリスク管理により9.6%から11.8%に上昇したと記す。2027年3月期（FY2026）は売上高が伸びない施工初期段階の工事が多く減収の1兆500億円を予想し、竣工工事による利益の押し上げが少ない時期に当たると述べる。 | S-KAJIMA-E-001@PDF p.34 セグメントごとの経営成績 b 建築事業(support) | 予想は会社見通しで実績ではない。竣工の棟数・床面積・用途は示されない。 |

## 数値（78）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-049 | share_price_first_available_monthly_close | 2000-01-31 | 560.0 | JPY | listed share (ticker 1812.T) | S-CORE-013@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-050 | share_price_latest_monthly_close | 2026-12-04 | 4707.0 | JPY | listed share (ticker 1812.T) | S-CORE-013@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-051 | share_price_max_drawdown_monthly | 2005-12-31→2009-10-31 | -0.7834 | ratio | listed share (ticker 1812.T) | S-CORE-013@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-052 | share_price_cagr_ex_dividend | 2000-01-31〜2026-12-04 | 0.0825 | ratio/yr | listed share (ticker 1812.T) | S-CORE-013@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-KAJIMA-E-001 | rd_expense_total | FY2017 (2017-04-01〜2018-03-31) | 103 | 億円 | 連結 | S-KAJIMA-E-003@【研究開発活動】冒頭 | J-GAAP、名目、有報記載の総額（億円単位、四捨五入後の公表値） |
| M-KAJIMA-E-002 | rd_expense_total | FY2019 (2019-04-01〜2020-03-31) | 164 | 億円 | 連結 | S-KAJIMA-E-002@【研究開発活動】冒頭 | J-GAAP、名目、有報記載の総額（億円単位、四捨五入後の公表値） |
| M-KAJIMA-E-003 | rd_expense_total | FY2020 (2020-04-01〜2021-03-31) | 150 | 億円 | 連結 | S-KAJIMA-E-006@【研究開発活動】冒頭 | J-GAAP、名目、有報記載の総額（億円単位、四捨五入後の公表値） |
| M-KAJIMA-E-004 | rd_expense_total | FY2021 (2021-04-01〜2022-03-31) | 173 | 億円 | 連結 | S-KAJIMA-E-004@【研究開発活動】冒頭 | J-GAAP、名目、有報記載の総額（億円単位、四捨五入後の公表値） |
| M-KAJIMA-E-005 | rd_expense_total | FY2022 (2022-04-01〜2023-03-31) | 182 | 億円 | 連結 | S-KAJIMA-E-007@【研究開発活動】冒頭 | J-GAAP、名目、有報記載の総額（億円単位、四捨五入後の公表値） |
| M-KAJIMA-E-006 | rd_expense_total | FY2023 (2023-04-01〜2024-03-31) | 207 | 億円 | 連結 | S-KAJIMA-E-008@【研究開発活動】冒頭 | J-GAAP、名目、有報記載の総額（億円単位、四捨五入後の公表値） |
| M-KAJIMA-E-007 | rd_expense_total | FY2024 (2024-04-01〜2025-03-31) | 222 | 億円 | 連結 | S-KAJIMA-E-005@【研究開発活動】冒頭 | J-GAAP、名目、有報記載の総額（億円単位、四捨五入後の公表値） |
| M-KAJIMA-E-008 | rd_expense_total | FY2025 (2025-04-01〜2026-03-31) | 242 | 億円 | 連結 | S-KAJIMA-E-001@【研究開発活動】冒頭 | J-GAAP、名目、有報記載の総額（億円単位、四捨五入後の公表値） |
| M-KAJIMA-E-009 | net_sales | FY2025 (2025-04-01〜2026-03-31) | 30672 | 億円 | 連結 | S-KAJIMA-E-001@経営成績 | 名目 |
| M-KAJIMA-E-010 | net_sales | FY2019 (2019-04-01〜2020-03-31) | 20107 | 億円 | 連結 | S-KAJIMA-E-002@経営成績 | 名目 |
| M-KAJIMA-E-011 | net_sales | FY2017 (2017-04-01〜2018-03-31) | 18306 | 億円 | 連結 | S-KAJIMA-E-003@経営成績 | 名目 |
| M-KAJIMA-E-012 | operating_profit | FY2025 (2025-04-01〜2026-03-31) | 2407 | 億円 | 連結 | S-KAJIMA-E-001@経営成績 | 名目、前期1,518億円 |
| M-KAJIMA-E-013 | operating_profit | FY2017 (2017-04-01〜2018-03-31) | 1583 | 億円 | 連結 | S-KAJIMA-E-003@経営成績 | 名目 |
| M-KAJIMA-E-014 | employees_consolidated | 2026-03-31 | 21170 | 人 | 連結 | S-KAJIMA-E-001@【従業員の状況】① | 就業人員、臨時従業員4,417人を外数 |
| M-KAJIMA-E-015 | employees_parent | 2026-03-31 | 8959 | 人 | 単体 | S-KAJIMA-E-001@【従業員の状況】② | 就業人員、臨時従業員2,478人を外数 |
| M-KAJIMA-E-016 | employees_overseas_subsidiaries | 2026-03-31 | 6599 | 人 | セグメント名:海外関係会社 | S-KAJIMA-E-001@【従業員の状況】① | 就業人員 |
| M-KAJIMA-E-017 | employees_architecture_segment | 2026-03-31 | 6086 | 人 | セグメント名:建築事業 | S-KAJIMA-E-001@【従業員の状況】① | 就業人員 |
| M-KAJIMA-E-018 | parent_average_age | 2026-03-31 | 41.2 | 歳 | 単体 | S-KAJIMA-E-001@【従業員の状況】② |  |
| M-KAJIMA-E-019 | parent_average_tenure | 2026-03-31 | 15.7 | 年 | 単体 | S-KAJIMA-E-001@【従業員の状況】② |  |
| M-KAJIMA-E-020 | scope12_emissions | FY2021（基準年） | 374000 | t-CO2e | 連結 | S-KAJIMA-E-001@CO2排出量実績表 | 有報記載37.4万t-CO2（万t単位を換算、列対応は推定） |
| M-KAJIMA-E-021 | scope12_emissions | FY2024 (2024-04-01〜2025-03-31) | 432000 | t-CO2e | 連結 | S-KAJIMA-E-001@CO2排出量実績表 | 有報記載43.2万t-CO2（換算、列対応は推定） |
| M-KAJIMA-E-022 | scope12_emissions | FY2024 (2024-04-01〜2025-03-31) | 244000 | t-CO2e | 単体 | S-KAJIMA-E-001@CO2排出量実績表 | 有報記載24.4万t-CO2（換算、列対応は推定） |
| M-KAJIMA-E-023 | scope3_emissions | FY2021（基準年） | 13453000 | t-CO2e | 連結 | S-KAJIMA-E-001@CO2排出量実績表 | 有報記載1,345.3万t-CO2（換算、列対応は推定） |
| M-KAJIMA-E-024 | scope3_emissions | FY2023 (2023-04-01〜2024-03-31) | 19360000 | t-CO2e | 連結 | S-KAJIMA-E-001@CO2排出量実績表 | 有報記載1,936.0万t-CO2（換算、列対応は推定） |
| M-KAJIMA-E-025 | scope3_emissions | FY2024 (2024-04-01〜2025-03-31) | 13551000 | t-CO2e | 連結 | S-KAJIMA-E-001@CO2排出量実績表 | 有報記載1,355.1万t-CO2（換算、列対応は推定） |
| M-KAJIMA-E-026 | scope3_cat1_plus_cat11_emissions | FY2024 (2024-04-01〜2025-03-31) | 11834000 | t-CO2e | 連結 | S-KAJIMA-E-001@CO2排出量実績表 | 有報記載1,183.4万t-CO2（換算、列対応は推定） |
| M-KAJIMA-E-027 | scope12_reduction_target_2030_vs_2021 | FY2030目標 | 42 | % | 連結 | S-KAJIMA-E-001@当社グループのCO2排出量削減目標 | 基準年2021年度 |
| M-KAJIMA-E-028 | scope3_cat1_cat11_reduction_target_2030_vs_2021 | FY2030目標 | 25 | % | 連結 | S-KAJIMA-E-001@当社グループのCO2排出量削減目標 | 基準年2021年度、カテゴリ1・11対象 |
| M-KAJIMA-E-029 | largest_shareholder_ratio | 2026-03-31 | 15.2 | % | 日本マスタートラスト信託銀行(信託口) | S-KAJIMA-E-001@【大株主の状況】 | 自己株式を除く発行済株式総数に対する割合 |
| M-KAJIMA-E-030 | katris_staff_headcount | 2024-06 | 30 | 人 | シンガポール技術研究所(KaTRIS) | S-KAJIMA-E-019@KaTRIS段落 | 「30人ほど」の概数 |
| M-KAJIMA-E-031 | design_build_ratio_lower_bound | 現行(2026-12取得) | 70 | % | 設計施工案件比率（下限、「7割を超える」） | S-KAJIMA-E-020@phase 01 | 定義（件数/金額）不明 |
| M-GCN-E-011 | scope3_cat11_emissions | FY2021 | 6157000 | t-CO2 | グループ（当該年度竣工建物×60年） | S-GCN-E-001@p.5 グループ表 | 万t表示の値を換算 |
| M-GCN-E-012 | scope3_cat11_emissions | FY2022 | 9353000 | t-CO2 | グループ（当該年度竣工建物×60年） | S-GCN-E-001@p.5 グループ表 | 万t表示の値を換算 |
| M-GCN-E-013 | scope3_cat11_emissions | FY2023 | 9447000 | t-CO2 | グループ（当該年度竣工建物×60年） | S-GCN-E-001@p.5 グループ表 | 万t表示の値を換算 |
| M-GCN-E-014 | scope3_cat11_emissions | FY2024 | 4884000 | t-CO2 | グループ（当該年度竣工建物×60年） | S-GCN-E-001@p.5 グループ表 | 万t表示の値を換算 |
| M-GCN-E-015 | scope3_cat11_emissions | FY2025 | 8312000 | t-CO2 | グループ（当該年度竣工建物×60年） | S-GCN-E-001@p.5 グループ表 | 万t表示の値を換算 |
| M-GCN-E-020 | equipment_subsidiary_sales_climatec | FY2025 (2026-03期) | 28600 | 百万円 | クリマテック単体（推定） | S-GCN-E-010@会社概要 売上高 | 企業提供値、億円表示を換算 |
| M-GCN-E-025 | design_energy_saving_co2_reduction_20y | FY2021 | 205000 | t-CO2 | 当該年度竣工の自社設計建物（年間削減量×20年） | S-GCN-E-001@p.6 | 万t表示を換算 |
| M-GCN-E-026 | design_energy_saving_co2_reduction_20y | FY2025 | 764000 | t-CO2 | 当該年度竣工の自社設計建物（年間削減量×20年） | S-GCN-E-001@p.6 | 万t表示を換算 |
| M-KAJIMA-ER-001 | net_sales | FY2021 (2021-04-01〜2022-03-31) | 1244923 | 百万円 | 単体 | S-KAJIMA-E-001@PDF p.3 (2)提出会社の経営指標等 | 原値 |
| M-KAJIMA-ER-002 | net_sales | FY2022 (2022-04-01〜2023-03-31) | 1432774 | 百万円 | 単体 | S-KAJIMA-E-001@PDF p.3 (2)提出会社の経営指標等 | 原値 |
| M-KAJIMA-ER-003 | net_sales | FY2023 (2023-04-01〜2024-03-31) | 1552950 | 百万円 | 単体 | S-KAJIMA-E-001@PDF p.3 (2)提出会社の経営指標等 | 原値 |
| M-KAJIMA-ER-004 | net_sales | FY2024 (2024-04-01〜2025-03-31) | 1560016 | 百万円 | 単体 | S-KAJIMA-E-001@PDF p.3 (2)提出会社の経営指標等 | 原値 |
| M-KAJIMA-ER-005 | net_sales | FY2025 (2025-04-01〜2026-03-31) | 1710084 | 百万円 | 単体 | S-KAJIMA-E-001@PDF p.3 (2)提出会社の経営指標等 | 原値 |
| M-KAJIMA-ER-006 | ordinary_profit | FY2021 (2021-04-01〜2022-03-31) | 92403 | 百万円 | 単体 | S-KAJIMA-E-001@PDF p.3 (2)提出会社の経営指標等 | 原値 |
| M-KAJIMA-ER-007 | ordinary_profit | FY2022 (2022-04-01〜2023-03-31) | 103309 | 百万円 | 単体 | S-KAJIMA-E-001@PDF p.3 (2)提出会社の経営指標等 | 原値 |
| M-KAJIMA-ER-008 | ordinary_profit | FY2023 (2023-04-01〜2024-03-31) | 114964 | 百万円 | 単体 | S-KAJIMA-E-001@PDF p.3 (2)提出会社の経営指標等 | 原値 |
| M-KAJIMA-ER-009 | ordinary_profit | FY2024 (2024-04-01〜2025-03-31) | 126985 | 百万円 | 単体 | S-KAJIMA-E-001@PDF p.3 (2)提出会社の経営指標等 | 原値 |
| M-KAJIMA-ER-010 | ordinary_profit | FY2025 (2025-04-01〜2026-03-31) | 190064 | 百万円 | 単体 | S-KAJIMA-E-001@PDF p.3 (2)提出会社の経営指標等 | 原値 |
| M-KAJIMA-ER-011 | scope3_cat11_emissions | FY2021 (2021-04-01〜2022-03-31) | 4097000 | t-CO2 | 単体（当該年度竣工建物×60年） | S-GCN-E-001@p.5 単体スコープ別 | 万t表示を換算 |
| M-KAJIMA-ER-012 | scope3_cat11_emissions | FY2022 (2022-04-01〜2023-03-31) | 5466000 | t-CO2 | 単体（当該年度竣工建物×60年） | S-GCN-E-001@p.5 単体スコープ別 | 万t表示を換算 |
| M-KAJIMA-ER-013 | scope3_cat11_emissions | FY2023 (2023-04-01〜2024-03-31) | 5431000 | t-CO2 | 単体（当該年度竣工建物×60年） | S-GCN-E-001@p.5 単体スコープ別 | 万t表示を換算 |
| M-KAJIMA-ER-014 | scope3_cat11_emissions | FY2024 (2024-04-01〜2025-03-31) | 2013000 | t-CO2 | 単体（当該年度竣工建物×60年） | S-GCN-E-001@p.5 単体スコープ別 | 万t表示を換算 |
| M-KAJIMA-ER-015 | scope3_cat11_emissions | FY2025 (2025-04-01〜2026-03-31) | 5024000 | t-CO2 | 単体（当該年度竣工建物×60年） | S-GCN-E-001@p.5 単体スコープ別 | 万t表示を換算 |
| M-KAJIMA-ER-016 | scope1_emissions | FY2021 (2021-04-01〜2022-03-31) | 245000 | t-CO2 | グループ | S-GCN-E-001@p.6 グループスコープ別 | 万t表示を換算。FY2025はカーボンニュートラル都市ガス反映値（未反映258,000） |
| M-KAJIMA-ER-017 | scope1_emissions | FY2022 (2022-04-01〜2023-03-31) | 291000 | t-CO2 | グループ | S-GCN-E-001@p.6 グループスコープ別 | 万t表示を換算。FY2025はカーボンニュートラル都市ガス反映値（未反映258,000） |
| M-KAJIMA-ER-018 | scope1_emissions | FY2023 (2023-04-01〜2024-03-31) | 271000 | t-CO2 | グループ | S-GCN-E-001@p.6 グループスコープ別 | 万t表示を換算。FY2025はカーボンニュートラル都市ガス反映値（未反映258,000） |
| M-KAJIMA-ER-019 | scope1_emissions | FY2024 (2024-04-01〜2025-03-31) | 283000 | t-CO2 | グループ | S-GCN-E-001@p.6 グループスコープ別 | 万t表示を換算。FY2025はカーボンニュートラル都市ガス反映値（未反映258,000） |
| M-KAJIMA-ER-020 | scope1_emissions | FY2025 (2025-04-01〜2026-03-31) | 255000 | t-CO2 | グループ | S-GCN-E-001@p.6 グループスコープ別 | 万t表示を換算。FY2025はカーボンニュートラル都市ガス反映値（未反映258,000） |
| M-KAJIMA-ER-021 | scope2_emissions | FY2021 (2021-04-01〜2022-03-31) | 129000 | t-CO2 | グループ | S-GCN-E-001@p.6 グループスコープ別 | 万t表示を換算 |
| M-KAJIMA-ER-022 | scope2_emissions | FY2022 (2022-04-01〜2023-03-31) | 138000 | t-CO2 | グループ | S-GCN-E-001@p.6 グループスコープ別 | 万t表示を換算 |
| M-KAJIMA-ER-023 | scope2_emissions | FY2023 (2023-04-01〜2024-03-31) | 143000 | t-CO2 | グループ | S-GCN-E-001@p.6 グループスコープ別 | 万t表示を換算 |
| M-KAJIMA-ER-024 | scope2_emissions | FY2024 (2024-04-01〜2025-03-31) | 149000 | t-CO2 | グループ | S-GCN-E-001@p.6 グループスコープ別 | 万t表示を換算 |
| M-KAJIMA-ER-025 | scope2_emissions | FY2025 (2025-04-01〜2026-03-31) | 139000 | t-CO2 | グループ | S-GCN-E-001@p.6 グループスコープ別 | 万t表示を換算 |
| M-KAJIMA-ER-026 | architecture_completed_construction | FY2024 (2024-04-01〜2025-03-31) | 1053474 | 百万円 | 単体 建築工事 | S-KAJIMA-E-001@PDF p.31 d 完成工事高 | 原値 |
| M-KAJIMA-ER-027 | architecture_completed_construction | FY2025 (2025-04-01〜2026-03-31) | 1182901 | 百万円 | 単体 建築工事 | S-KAJIMA-E-001@PDF p.31 d 完成工事高 | 原値 |
| M-KAJIMA-ER-028 | architecture_orders_negotiated_ratio | FY2024 (2024-04-01〜2025-03-31) | 45.0 | % | 単体 建築工事 特命（請負金額比） | S-KAJIMA-E-001@PDF p.30 c 受注方法別比率 | 原値 |
| M-KAJIMA-ER-029 | architecture_orders_negotiated_ratio | FY2025 (2025-04-01〜2026-03-31) | 52.7 | % | 単体 建築工事 特命（請負金額比） | S-KAJIMA-E-001@PDF p.30 c 受注方法別比率 | 原値 |
| M-KAJIMA-ER-030 | zeb_zeh_certifications | FY2025 (2025-04-01〜2026-03-31) | 6 | 件 | 設計（年度実績） | S-GCN-E-001@p.3 【設計】2025年度実績 | 目標10件以上 |
| M-KAJIMA-ER-031 | labeling_scheme_utilization_ratio | FY2025 (2025-04-01〜2026-03-31) | 65.86 | % | 新築JOB件数比（ZEB/ZEH・CASBEE・SITES等 | S-GCN-E-001@p.3 【設計】2025年度実績 | 目標60%以上 |
| M-KAJIMA-ER-032 | inhouse_design_bei_office_school_factory | FY2025 (2025-04-01〜2026-03-31) | 0.504 | BEI | 社内省エネ基準達成値（事務所・学校・工場） | S-GCN-E-001@p.3 【設計】2025年度実績 | 設計値 |
| M-KAJIMA-ER-033 | green_power_purchase | FY2025 (2025-04-01〜2026-03-31) | 2.8 | 万MWh | 単体（建設現場1.1・オフィス不動産1.7） | S-GCN-E-001@p.7 エネルギー使用量 | FY2024以前は記載なし |
| M-KAJIMA-ER-034 | jstage_papers_affiliation | 2015〜2025発行 | 27 | 件 | 鹿島建物総合管理（所属部分一致） | S-KAJIMA-ER-001@totalResults affil=鹿島建物総合管理 | 索引件数 |
| M-KAJIMA-ER-035 | jstage_papers_affiliation | 2015〜2025発行 | 6 | 件 | クリマテック（所属部分一致） | S-KAJIMA-ER-001@totalResults affil=クリマテック | 索引件数 |

## 仮説（全版・全状態 16）

- **H-KAJIMA-E-01** v1 状態=candidate 置換元=- 作成=KAJIMA-equipment-W1 企業=KAJIMA
  - 主張：鹿島の設備関連の価値と責任は、設計施工一貫と専門子会社・協力会社への外注で成り立つ請負型が主体であり、運用段階の性能リスクは引渡し後に顧客が負うが、エネルギーサービス（所有型）の範囲に限り鹿島が運用段階の費用・リスクを負う。
  - 予測：ES契約の資産が有報の設備投資・リース等に有意に現れる場合は所有型の比重が大きい（現状は非開示）; 設備技術系職の施工は専門会社発注が主で、クリマテック等への発注比率が開示・報道で高いと見込まれる ／ 反証条件：ES関連資産・収益が連結で重要性を持つ（例：セグメント外で数百億円規模）と判明し、かつ施工も大半が内製であれば撤回
- **H-KAJIMA-E-02** v1 状態=candidate 置換元=- 作成=KAJIMA-equipment-W1 企業=KAJIMA
  - 主張：鹿島のCO2・環境R&Dの重心は運用側（空調・設備）より材料側（コンクリート・セメント）にあり、スコープ3の大半を占めるカテゴリ1+11の変動は工事量・材料構成に支配されるため、運用側施策（ZEB）の寄与は排出量の変動に現れにくい。
  - 予測：スコープ3の前年比変動は売上（工事量）変動と同方向で、ZEB件数の増減とは相関が弱い; R&D成果事例の件数は材料側が設備側より多い ／ 反証条件：スコープ3の変動が工事量でなく運用側対策（ZEB・運用効率）の指標と明確に関連し、設備側R&Dが材料側と同等以上と判明すれば撤回
- **H-KAJIMA-E-03** v1 状態=candidate 置換元=- 作成=KAJIMA-equipment-W1 企業=KAJIMA
  - 主張：シンガポールの技術研究所（KaTRIS）とThe GEARは、熱帯気候下での自然換気・天井ファン・センサー制御の実証場として機能し、その知見が国内・海外案件のZEB／空調提案に移転される。
  - 予測：国内案件の公開事例で自然換気・天井ファン・運用データ解析の採用が増える; EF DetectorやKSBMが海外拠点のデータ解析から派生した記録が見つかる ／ 反証条件：国内案件へ移転された技術がなく、The GEARの知見が海外案件にも展開していない（拠点が象徴的ショーケースにとどまる）ことが確認されれば撤回
- **H-GCN-E-01** v1 状態=registered 置換元=- 作成=XFER-equipment-GCN-W2 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA
  - 主張：総合建設のScope3カテゴリ11は「当該年度に竣工（引渡し）した建物の設計段階の運用時CO2×想定供用年数」の一括計上であるため、(i) 年次変動は竣工コホートの大小・用途構成と算定範囲変更に支配されて売上高変動の数倍に達し、(ii) 社間の水準差は供用年数（鹿島60年、大林組35年〔FY2021〕等）と範囲（単体/グループ、自社設計/施工全体）に支配され、(iii) 設備性能（ZEB化・高効率化）の効果は複数年の面積当たり原単位のトレンドにのみ現れ、単年のカテゴリ11増減には現れない。
  - 予測：清水建設・大成建設がカテゴリ11の年次系列（4年以上）を公表した場合、年次対数変化の標準偏差は連結売上高の3倍以上となる。; いずれの社でも、単年のカテゴリ11増減とZEB化率（または件数）の増減の符号一致率は偶然水準（約50%）を有意に超えない。; 5社のカテゴリ11÷連結売上高の比は2倍以上ばらつき、その順位は供用年数・範囲の設定で大半が説明される（同一年数・範囲に換算すると差が縮小する）。; 算定方法が固定された期間の面積当たり原単位は年率で低下傾向を示す（竹中では年−13.5%、C-GCN-E-002）。 ／ 反証条件：算定方法が固定された4年以上の系列で、カテゴリ11の年次変動が売上高変動の1.5倍以下に収まる社が2社以上ある、または竣工面積・用途構成を固定してもカテゴリ11の単年増減がZEB指標の増減と有意に連動する場合は棄却。
- **H-GCN-E-03** v2 状態=registered 置換元=H-KAJIMA-E-02 作成=XFER-equipment-GCN-W2 企業=KAJIMA
  - 主張：鹿島のScope3の年次変動は、売上高（工事量）ではなく、カテゴリ11の竣工コホート（60年分の一括計上）とカテゴリ1の資材量・原単位に支配される。環境R&Dの公開事例は材料・構造施工側に偏り空調・設備側の比重は小さいが、この偏りは総合建設5社に共通する開示特性であり鹿島固有ではない。
  - 予測：FY2026以降もカテゴリ11の年次変化と売上高変化の相関は／r／<0.3にとどまり、カテゴリ11の振幅は売上高の5倍以上となる。; 鹿島の有報【研究開発活動】の空調エネルギー系語比率は0.1未満が続き、他4社の平均（約0.15）を下回る。; 省エネ設計削減量（C-GCN-E-005）の増減はカテゴリ11の増減と連動しない。 ／ 反証条件：カテゴリ11またはScope3の年次変化が売上高変化と同方向で相関r>0.7を3年以上示す、または鹿島の空調エネルギー系R&D比率が他社平均以上になる場合は棄却。
  - 改訂理由：V-GCN-E-006で予測1「スコープ3の前年比変動は売上と同方向」がFY2021〜FY2025で不成立（r≈0、FY2024は売上+9%・カテゴリ11−48%、K-GCN-E-003）。予測2（材料側優位）は未使用期間FY2017〜FY2020でも成立したが他社にも共通（RUN-GCN-E-04）。駆動変数を竣工コホートへ修正し、R&D偏りを共通構造として位置づけ直した。
- **H-GCN-E-05** v2 状態=registered 置換元=H-SHIMIZU-E-03 作成=XFER-equipment-GCN-W2 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA
  - 主張：Scope3（特にカテゴリ11）の基準年・算定範囲の再定義と遡及修正は総合建設5社に共通して頻発しており、清水建設の再定義頻度は同社固有のWLC管理未成熟の指標ではなく、業界横断の算定ルール未確立（WLC制度化・SSBJ開示の移行期）を反映する。
  - 予測：2026〜2028年度に5社のうち3社以上がカテゴリ11の範囲・年数・基準値を変更または遡及修正する。; 清水建設の変更頻度は5社の中央値から大きく外れない（±1回）。; 建築物ライフサイクルカーボン算定の制度化後、各社の供用年数・範囲が収斂し、社間の換算差が縮小する。 ／ 反証条件：同期間に清水建設のみが再定義を繰り返し、他4社の基準・範囲が固定される場合は棄却（原仮説の社固有解釈に戻る）。
  - 改訂理由：V-GCN-E-003で、鹿島（カテゴリ13・15の遡及修正・追加、2021年度値の訂正）、竹中（遡及修正・2022年の目標再設定）、大林組（面積当たりの不連続から推定される範囲変更）にも同種の再定義が見られ（K-GCN-E-009）、清水固有の指標とは言えないため。
- **H-GCN-E-07** v1 状態=registered 置換元=- 作成=XFER-equipment-GCN-W2 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA
  - 主張：総合建設の研究開発費の2019〜2025年の増勢は、所有構造による緩衝ではなく、上場各社の中期経営計画・SBT・資本市場向けコミットメントに結びついた水準目標として維持されており、利益急減年にも削減されにくい。非上場の竹中工務店はこのコミットメント経路が弱く、研究開発費が利益と同方向に調整される。
  - 予測：上場4社は今後の利益減少年度にも研究開発費を前年比で減らさない（4社×年のうち減少は2割以下）。; 竹中工務店の研究開発費売上高比は2025〜2027年も上場4社の中央値（約0.8〜1.0%）を下回る。; 中期経営計画2030（2026年〜）で竹中が研究開発投資の数値目標を掲げた場合、その後の利益感応度は低下する。 ／ 反証条件：上場4社が利益減少年に研究開発費を一斉に削減する、または竹中が利益減少下でも研究開発費を上場社並みに増やす（数値目標の有無と無関係に）場合は棄却。
- **H-GCN-E-09** v2 状態=registered 置換元=H-TAISEI-E-04 作成=XFER-equipment-GCN-W2 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA
  - 主張：2022〜2024年度の総合建設の大型建築工事損失は、見積・契約から資材調達までの期間が長い固定価格請負と投入物価（資材・労務・設備工事価格）の上昇の組合せで生じたものであり、設備工事価格は損失要因の一部として監査人の記載に現れるが、会社開示の粒度では構造・資材と設備の寄与を分離できない。
  - 予測：損失を計上した社（清水FY2023、大成FY2022〜23、大林FY2021）の会社開示は設備工事を独立の損失要因として数値化しない。; 監査上の主要な検討事項または決算説明資料のいずれかで設備工事価格・設備業者の逼迫に言及する社が損失計上社の過半に達する（今後の追加取得で検証）。; 同時期に大型損失を計上しなかった社（鹿島・竹中）は契約時の価格転嫁条項や工事構成で差がある。 ／ 反証条件：損失計上社の開示で設備工事が主要因として数値付きで特定され、構造・資材より大きい寄与が示される場合は「分離できない」部分を棄却。
  - 改訂理由：V-GCN-E-009で、大成自身の開示には設備要因の記載がない一方、同時期の清水建設FY2023の監査上の主要な検討事項が「資材・設備工事価格の高騰」を明記しており（K-GCN-E-005）、原仮説の「設備固有ではない」は開示粒度の産物である可能性が高い。また原予測2（工事損失引当金と建築損益の同方向）は会計上の同義反復で検定力がないため除外。
- **H-GCN-E-10** v2 状態=registered 置換元=H-SHIMIZU-E-04 作成=XFER-equipment-GCN-W2 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA
  - 主張：総合建設5社では、設備の技術判断（設計・積算・仕様決定・施工管理）は本体に置かれ、設備工事の施工実体の大半はグループ外の専門設備工事業者が担い、グループ設備子会社（第一設備工業、クリマテック、大成設備、オーク設備工業、TAKイーヴァック）の売上は本体の国内建築売上の1〜4%規模の補完的存在にとどまる。
  - 予測：オーク設備工業の売上が判明した場合も大林組国内建築売上の5%未満である。; 5社いずれも、設備子会社の売上に占める親会社向け比率は100%未満（他ゼネコン・官公庁向けを含む）。; 5社の公開施工事例で設備施工者が判明する案件の過半はグループ外の設備工事業者である。 ／ 反証条件：いずれかの社でグループ設備子会社の売上が本体国内建築売上の10%以上、または公開事例の過半でグループ子会社が設備施工者である場合は棄却。
  - 改訂理由：V-GCN-E-004で、第一設備工業の売上（約147億円）は清水建設の国内建築売上の約1.4%で、原予測「施工は第一設備工業の関与となる」は過大（K-GCN-E-007）。鹿島・大成・竹中でも子会社比率は1.2〜3.9%で共通構造と判断し、クラスタ仮説として再定義。技術判断の本体帰属は原仮説を維持。
- **H-GCN-E-12** v2 状態=registered 置換元=H-KAJIMA-E-03 作成=XFER-equipment-GCN-W2 企業=KAJIMA
  - 主張：鹿島のThe GEAR・KaTRIS（シンガポール）での自然換気・天井ファン・センサー制御の知見は、2028年度末までに国内案件の公開事例または有報【研究開発活動】に、出所（The GEAR/KaTRIS）を明示した形で少なくとも1件移転される。
  - 予測：2027〜2028年度に、鹿島のニュースリリース・技術ページ・有報のいずれかでThe GEAR由来の空調・換気技術の国内適用が1件以上記載される。; FY2023〜FY2025の有報【研究開発活動】には空調系の語がなく（C-GCN-E-017）、移転は研究開発記述より事例紹介に先に現れる。 ／ 反証条件：2028年度末までに国内適用の記載が1件もない場合は「象徴的ショーケース」仮説を採る（原仮説の移転部分を棄却）。
  - 改訂理由：V-GCN-E-007で、原仮説の反証条件が「移転がないこと」の確認に依存し期限がなく反証不能に近いため、期限と観測媒体を指定した形へ修正。現時点のデータ（有報R&D節に空調系語なし）は移転の証拠を示さない。
- **H-XE-01** v1 状態=registered 置換元=- 作成=XFER-equipment-CROSS-W4 企業=TEPCO,KEPCO,CHUBU,JPOWER,SOJITZ,MARUBENI,KANEMATSU,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,MISI,TOBU_REAL_ESTATE,MEC,MJD,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SHINRYO,SANKI,KANDENKO,EXEO
  - 主張：【層横断・知識所在】設備（空調・熱）の技術知識が法人本体の名義に現れるかは、業種や需要側事業の有無ではなく、その法人本体が設計・施工・運転（技術判断）の役割を担うかで決まる。資本保有体（総合商社本体、デベロッパー本体、持株会社）では技術成果は設計・施工・運転子会社の名義に現れる。
  - 予測：クラスタ外の資本保有型デベロッパー・商社の本体所属の空調論文は、同グループの設計・熱供給・設備子会社より少ない; 本体が設計・運転を内製するデベロッパー（森ビル型）では本体所属の論文・特許が専門子会社と同等以上; 需要側事業を新設しても本体の役割が資本保有にとどまる場合、本体所属の設備研究は増えない ／ 反証条件：資本保有型の本体が設計・運転子会社を持ちながら自ら設備研究を継続的に発表する例が複数、または技術者・運転者型の本体（電力・ガス・総合建設）で設備研究が途絶し子会社のみに移る例が複数見つかる場合。
- **H-XE-02** v1 状態=registered 置換元=- 作成=XFER-equipment-CROSS-W4 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SHINRYO,SANKI,KANDENKO,EXEO
  - 主張：【層横断・採算の分担】投入物価・需要の同時変動の下で、採算の変化は契約上の価格再設定の時点で分かれる：長期の固定価格請負を抱える元請（総合建設）は投入物価上昇を損失として吸収し、受注時に価格を再設定できる専門工事会社（空調・電気）は1〜2期遅れで採算を改善する。利益率の先行指標は業種により繰越比（空調）または受注伸び（電気）として現れ、共通の駆動差は「受注時点の需給逼迫×価格転嫁可能性」である。
  - 予測：次の投入物価上昇局面で、総合建設の利益率低下が専門工事会社より先行し大きい; 専門工事会社の採算改善は受注時点の逼迫から1〜2期遅れる; 未使用の空調・電気同業（ダイダン、新日本空調、きんでん等）でもFY2023〜2025の採算上昇は同期する ／ 反証条件：総合建設と専門工事会社の利益率が同一局面で同方向・同程度に動く局面が2回以上、または専門工事会社の採算改善が受注逼迫より先行する場合。
- **H-XE-03** v1 状態=registered 置換元=- 作成=XFER-equipment-CROSS-W4 企業=TEPCO,KEPCO,CHUBU,JPOWER,SOJITZ,MARUBENI,KANEMATSU,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,MISI,TOBU_REAL_ESTATE,MEC,MJD,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SHINRYO,SANKI,KANDENKO,EXEO
  - 主張：【層横断・運用炭素の会計回路】建物設備の運用排出は算定境界で所在が決まり（自社Scope1+2／Scope3カテゴリ11・13・14）、自社Scope1+2の変化は ΔE ≒ 資産イベント＋算定定義変更＋電力調達属性＋運用効率 で、運用効率項は年数%以下にとどまる。カテゴリ11の変動様式は業種ではなく算定アルゴリズム（竣工コホート×供用年数／金額原単位／自社原単位連動）で決まる。
  - 予測：どのクラスタでも年5%超のScope1+2変化の大半に、資産イベント・定義変更・調達属性変更のいずれかが同年度に開示される; 竣工コホート型のカテゴリ11は売上の5倍以上変動し、金額原単位型は売上並み以下; 建築物LCA制度化後、カテゴリ11の算定アルゴリズムが収斂すると社間の変動様式差が縮小する ／ 反証条件：同一境界・同一係数で運用効率のみによる年5%超の削減が複数社で定量開示される、または同じアルゴリズムのカテゴリ11で変動様式が大きく異なる場合。
- **H-XE-05** v1 状態=registered 置換元=- 作成=XFER-equipment-CROSS-W4 企業=KAJIMA,KEPCO,MEC,MJD,TAKASAGO,SANKI,KANDENKO,EXEO,SOJITZ,ITOCHU
  - 主張：【層横断・運用価値の帰属】空調・熱設備の運用段階の便益（省エネ・需給調整・性能）は、熱源設備を所有し運転責任を持つ主体（電力のエネルギーサービス子会社、DHC会社、所有型ESの総合建設、商社の省エネ事業会社）に収益として帰属し、設計者・施工者・専門工事会社には設計料・工事・保守（売上の数%）として変換されて戻る。
  - 予測：施工・設計側の保守・運用系売上比は買収なしでは10%未満にとどまる; 所有型のエネルギーサービスを開示する会社では、その収益が契約期間（10〜15年）にわたる定額・使用料として記載される; 運転責任を持つ法人の開示にのみ性能指標（COP・PUE・供給熱量）が現れる ／ 反証条件：施工・設計会社が所有を伴わずに運用成果連動の収益を主要収益として開示する、または所有型主体が性能指標を一切持たない場合。
- **H-KAJIMA-ER-01** v3 状態=registered 置換元=H-GCN-E-03 作成=KAJIMA-equipment-W5 企業=KAJIMA
  - 主張：鹿島の建物運用時CO2の開示指標（Scope3カテゴリ11＝竣工建物×60年、省エネ設計削減量＝自社設計竣工建物×20年）はいずれも当該年度の竣工コホートの一括計上であり、単年の増減は売上高ではなくコホートの大小に支配される。両者は同じコホートを共有するため大型竣工年には同方向に動き得るが、設計性能（ZEB化・BEI）の変化は両者の比（年換算削減量÷年換算カテゴリ11）と複数年の原単位にのみ現れる。単体とグループの二層で同じ様式が成立する。有報の研究開発記述の空調・設備語の少なさ（5社最低水準）は開示経路の特性で、学会発表で見た研究活動の量（本体の空調論文226件）を反映しない。
  - 予測：会社が『竣工工事による利益の押し上げが少ない時期』とするFY2026（C-KAJIMA-ER-017）には、単体カテゴリ11がFY2025（502.4万t）より減少し、省エネ設計削減量も同方向に減少する（売上高の減収幅より大きい対数変化）; FY2026〜FY2028に単体・グループとも、カテゴリ11の年次対数変化の標準偏差は売上高の5倍以上を保つ; カテゴリ11と売上高の対数変化の符号一致は各層で年数の3分の2未満にとどまる; 年換算削減比（削減量/20 ÷ 単体カテゴリ11/60）はFY2026〜FY2028に0.3以上を保ち（社内基準BEI≦0.6とZEB水準100%目標の下で）、単年のカテゴリ11の増減とは独立に推移する; 有報【研究開発活動】の空調エネルギー系語比率は0.1未満が続く一方、J-STAGEの本体所属の空調論文は年10件以上が続く ／ 反証条件：単体またはグループで、カテゴリ11の対数変化と売上高の対数変化の符号が3年以上連続で一致しかつ振幅比が3倍未満になる、年換算削減比が算定定義の変更なく2年連続で0.2を下回る、または有報R&D記述の空調語比率が0.1以上かつ他4社平均以上になる場合は棄却。
  - 改訂理由：V-KAJIMA-ER-002：H-GCN-E-03の予測3『省エネ設計削減量の増減はカテゴリ11と連動しない』は前年差の相関0.82（n=4）で支持されず、両指標が同じ竣工コホートを共有する構造が見落とされていた。また単体系列では対数変化の相関0.77（n=4、符号一致2/4）で、グループ水準のr≈0だけでは『売上と無関係』を十分に示せない。予測を符号一致・振幅比・年換算削減比で再定式化し、R&D偏りを開示経路の特性として明示した。
- **H-KAJIMA-ER-02** v1 状態=registered 置換元=- 作成=KAJIMA-equipment-W5 企業=KAJIMA
  - 主張：鹿島の設備価値は二つの回路で流れる。(A)設計施工回路：本体が設計・仕様決定・施工管理を担い（設計施工比率7割超）、施工実体は外部専門工事会社が担い、性能は設計値（BEI、省エネ設計削減量）で評価・開示され、引渡しで運用リスクは顧客へ移る。(B)運用回路：熱源を自ら所有するES（15年定額）と建物総合管理子会社が運用・保全データを持ち、その知見は運用子会社と本体の学会発表やEF Detector等の検知ルールとして本体へ戻るが、企業開示の性能指標には現れない。(A)の規模が(B)を大きく上回り、(B)は(A)の受注支援として機能する。
  - 予測：FY2026〜FY2028の環境データ集・有報は、顧客建物の複数年の運用実測値（エネルギー・CO2）を設計値と対照した集計を開示しない; 鹿島建物総合管理所属のJ-STAGE論文は2026〜2028年も年1件以上あり、題名の過半が運用実績・保全・換気量実測など運用側の主題である; ES・建物管理の収益は有報で独立のセグメント・注記として開示されず、連結売上の1%以上と特定される開示は現れない ／ 反証条件：鹿島が顧客建物ポートフォリオの運用実測対設計値を複数年集計で開示する、ES関連収益・資産が連結売上の1%以上として特定開示される、または鹿島建物総合管理の論文が途絶し運用知見が本体単独名義のみで現れる場合は棄却または改訂。

## 検証（80）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|
| V-GCN-E-001 | H-SHIMIZU-E-01 | inconclusive | True | FY2024〜FY2025 | XFER-equipment-GCN-W2 (opus/high) | 反証条件の照合（清水FY2024有報のセグメント区分）と同業転用：鹿島・大林・大成・竹中で建物熱・エネルギーサービス収益の独立開示の有無を確認（定性的プロセストレーシング）。 | 5社とも建物の熱供給・設備運転収益を独立セグメントで開示していない（反証条件は不成立）。ただし鹿島はES（熱源設備を自ら所有し15年定額で運転）を提供しており、所有・運転主体と技術開発主体の分離はクラスタ普遍ではない（K-GCN-E-011）。規模はどの社も非開示で、「限定的」かどうかは量的に判定できない。判定：register（原文のまま登録）。 |  |
| V-GCN-E-002 | H-SHIMIZU-E-02 | mixed | True | FY2014〜FY2025（竹中）、FY2022〜FY202 | XFER-equipment-GCN-W2 (opus/high) | 説明変数の変動確認（5社のカテゴリ11目標の有無）、竹中への転用、清水の有報【研究開発活動】主題比率の算出（RUN-GCN-E-04）。 | カテゴリ11を目標に含む点は5社共通で説明変数に変動がない。竹中は2022年12月以降Scope3（カテゴリ11含む）目標を持つが研究開発費は2019〜2024年に横ばい（K-GCN-E-008）。一方、清水の研究開発記述に占める空調エネルギー系語の比率は0.136→0.204→0.213と上昇し、予測1の「脱炭素関連テーマ比率上昇」とは整合。総額との連結は検証不能、主題配分は弱い支持。判定：revise→H-GCN-E-11。 |  |
| V-GCN-E-005 | H-KAJIMA-E-01 | mixed | True | FY2025 | XFER-equipment-GCN-W2 (opus/high) | 規模比較（クリマテック売上÷鹿島建築売上）と他社比較、ES規模の開示確認。 | クリマテックの売上286億円は鹿島の建築事業売上の約2.4%で、施工の大半はグループ外の専門会社への発注という請負型の記述と整合（予測2の「クリマテック等への発注比率が高い」は逆で、子会社比率は低い）。ES資産・収益は有報で識別できず、反証条件（ESが数百億円規模）は判定不能。判定：register（原文のまま登録。ただし予測2の「クリマテック等」は外部専門会社が主と読み替えが必要）。 |  |
| V-GCN-E-006 | H-KAJIMA-E-02 | mixed | True | FY2017〜FY2025 | XFER-equipment-GCN-W2 (opus/high) | RUN-GCN-E-01：グループScope3・カテゴリ11・カテゴリ1（FY2021〜FY2025、新規取得の環境データ集2026）と連結売上の相関・変動比。RUN-GCN-E-04：有報【研究開発活動】の主題比率（FY2017〜FY2020は仮説形成に未使用）。 | 予測1（スコープ3の変動は売上と同方向）は不成立：カテゴリ11と売上の相関r≈0、FY2024は売上+9%に対しカテゴリ11−48%（K-GCN-E-003）。予測2（材料側の事例が設備側より多い）は成立（空調エネルギー系比率FY2017〜FY2025で0〜0.21、FY2023〜25は0）が、大成（FY2025 0.012）等にも共通。判定：revise→H-GCN-E-03。 |  |
| V-GCN-E-007 | H-KAJIMA-E-03 | inconclusive | True | FY2023〜FY2025 | XFER-equipment-GCN-W2 (opus/high) | 反証可能性の点検と、有報【研究開発活動】（FY2023〜FY2025）における空調・換気系語の有無の確認。 | 原反証条件は「移転がないこと」の確認に依存し期限がないため実質的に反証困難。FY2023〜FY2025の研究開発記述には空調系語がなく、国内移転の証拠は得られなかった（移転不存在の証明でもない）。判定：revise→H-GCN-E-12（期限・媒体を指定）。 |  |
| V-GCN-E-010 | H-TAISEI-E-02 | supports | True | FY2019〜FY2025 | XFER-equipment-GCN-W2 (opus/high) | 同業転用：鹿島・大林組・竹中の性能・排出指標が設計値ベースか運用実測かを各社データで確認。 | 竹中の運用時CO2はCASBEEの設計値、鹿島の省エネ削減量は設計値×20年、大林組の運用時CO2削減量・削減率も設計施工案件の評価値で、顧客建物の複数年実測対設計の公表は取得資料に見られない。鹿島はEF Detector等の運用データ解析を提供するが結果の公表はない。予測1は同業にも成立し、運用実測の希少性はクラスタ共通の構造と判断。判定：register（原文のまま登録）。 |  |
| V-GCN-E-018 | H-TAKENAKA-E-01 | inconclusive | True | 2019〜2025 | XFER-equipment-GCN-W2 (opus/high) | 予測2（エネルギーサービス売上<1%）の同業転用（鹿島ES）、予測1（設計施工比率とZEB件数）のデータ有無の確認。 | 竹中で熱供給・ESCO等の収益は取得資料に見当たらず反証条件は不成立だが、不在の確認にとどまる。同業の鹿島はES（所有型）を提供し、設計施工価値移転型がクラスタ普遍ではないことを示す（K-GCN-E-012）。設計施工比率の年次系列は竹中で非開示のため予測1・3は未検証。判定：register（原文のまま登録）。 |  |
| V-XE-009 | H-GCN-E-09 | supports | True | FY2019〜FY2025 | XFER-equipment-CROSS-W4 (opus/high) | 固定価格請負×投入物価の損失構造を、同時期の専門工事会社の採算と対照（RUN-XE-01） | 2019→2023年度の連結経常利益率は総合建設4社すべてで低下（−1.7〜−7.7pt）、専門工事会社は−0.1〜+4.0ptで、2024〜25年に専門工事会社の率が大きく上昇（高砂+11.3pt等）。ダイダンはFY2022に資機材高騰で率が下がった後、改善した受注価格で回復。投入物価の上昇局面で、長期の固定価格を抱える元請が損失を負い、受注時に価格を再設定できる専門工事会社が採算を取り戻すという分担と整合。 |  |
| V-XE-010 | H-GCN-E-07 | mixed | True | FY2019〜FY2022 | XFER-equipment-CROSS-W4 (opus/high) | 研究開発費の下方硬直を電気・通信工事の上場2社の利益減少年に転用 | 関電工FY2020（経常利益−12.7%）に研究開発費+6.6%、エクシオFY2022（セグメント利益−23%）に−2.0%。前者は予測どおり、後者は小幅な削減で「減少しない」に反するが削減幅は利益より遥かに小さい。 |  |
| V-XE-012 | H-GCN-E-01 | mixed | True | FY2019〜FY2025 | XFER-equipment-CROSS-W4 (opus/high) | カテゴリ11の竣工コホート構造を空調設備・通信工事・不動産に転用（RUN-XE-03） | 鹿島14.6・大林組6.6に対し、三機2.1、エクシオ0.8でいずれも単調減少、三菱地所は自社運用原単位×50年の算定で調達属性に連動。(i)「売上の数倍の変動」は竣工コホート×供用年数型のアルゴリズムでのみ成立し、(iii)「性能は単年に現れない」は三菱地所型では成立しない。総合建設内の主張は棄却されないが、適用範囲は算定アルゴリズムで限定される。 |  |
| V-XE-014 | H-GCN-E-05 | supports | True | FY2020〜FY2025 | XFER-equipment-CROSS-W4 (opus/high) | 基準年・範囲の再定義の業界横断性を、通信工事・総合商社の版間再表示に転用 | エクシオはカテゴリ11の基準年値を版ごとに再表示（1,389,872→1,418,400t）、双日は2024年度値の改訂の約95%が算定定義の変更。再定義は総合建設固有でもなく、建設業固有でもない移行期の共通現象として成立。 |  |
| V-XE-024 | H-EIC-E-10 | supports | True | FY2011〜FY2025 | XFER-equipment-CROSS-W4 (opus/high) | 運用便益→工事受注への変換（運用成果は顧客・出資先に帰属）を空調設備・設計・総合建設に転用 | 高砂の保守売上比は約8%で12年以上横ばい、三機のファシリティシステムは2〜7%、三菱地所設計の収益は件数×単価で、施工・設計側は運用便益を工事・保守・設計料に変換して受け取る構造が共通。運用成果を直接受け取るのは、熱源設備を自ら所有する主体（鹿島ES、Kenes、丸の内熱供給）に限られる。仮説の境界（施工会社は直接受け取らない）は転用先でも成立。 |  |
| V-XE-025 | H-GCN-E-10 | supports | True | FY2022〜FY2023 | XFER-equipment-CROSS-W4 (opus/high) | 総合建設側の「施工の大半はグループ外の専門設備工事業者」を、受注側（クラスタ外の設備工事会社）の主要工事一覧で双方向に検定 | 九電工の主な完成工事の発注者に清水建設・竹中工務店・大林組・鹿島建設、ユアテックに大成建設・清水建設・鹿島建設が並び、総合建設5社の建築工事の設備（電気）施工をグループ外の専門工事会社が担う事例が受注側の開示でも確認された。 |  |
| V-MISI-ER-010 | H-XE-01 | supports | True | 2023〜2026 | MISI-equipment-W5 (opus/high) | MISIへの適用：本体の役割と本体名義の知識成果の対応を、RUN-XE-02とは別の索引（CiNii）と、本体名義で公表された算定支援事業の記述で点検 | MISIは本体が設計・施工・運転を担わず（流通・加工・算定支援）、RUN-XE-02で本体名義の空調論文は0件（C-XE-015）、別索引のCiNii検索でもSHASE/AIJ等の技術論文は一致しなかった（C-MISI-E2-017、索引メタデータのみの確認で未確認扱い）。一方、本体名義で外部に現れる知識成果は、本体が実際に担う算定支援の役割（MIeCO2、CFP/EPD支援、建設業向けデータ収集の仕組み）に対応している（C-MISI-E2-011、C-MISI-ER-006）。『本体名義の知識成果は本体の役割で決まる』という関係とMISIの観測は整合する。ただしMISIは設備子会社を持つ資本 |  |
| V-MISI-ER-011 | H-XE-03 | inconclusive | True | FY2020〜FY2025 | MISI-equipment-W5 (opus/high) | MISIへの適用：Scope1+2の年変化と開示された要因、Scope3カテゴリ11の算定状況による予測1・2の点検 | 予測1（年5%超のScope1+2変化には資産イベント・定義変更・調達属性変更が同年度に開示される）は、MISIの観測年（FY2024→FY2025）が+2.7%で5%未満のため適用できない（C-MISI-ER-010）。内訳ではScope1が+15.2%、Scope2が-3.5%で、構成変化の理由は非開示。基準年比-26.3%（5年間）の期間には、算定範囲の拡大（81社→99社、C-TRS-E-017）、加工拠点の太陽光・倉庫の非化石証書付電力（C-TRS-E-016）、本社移転とグリーン電力（C-MISI-E2-007）が開示され、分解式の項（資産イベント・調達属性）と整合するが、年次系列 |  |
| V-MARUBENI-ER-007 | H-XE-03 | inconclusive | True | FY2021〜FY2025 | MARUBENI-equipment-W5 (opus/high) | 丸紅の5か年データで予測1（年5%超のScope1+2変化の大半に資産イベント・定義変更・調達属性変更が同年度に開示される）を判定。予測2（Cat11の変動様式）は丸紅のCat11が化石燃料等で建物の算定アルゴリズムに当たらないため対象外。 | 丸紅で年5%超のScope1+2変化はFY2024→25の1件のみで、同年度に定義変更・調達属性変更（再エネ比率は22→20%と逆方向）はなく、資産イベントは特定できない（燃料活動量−11.4%）。1件中0件が説明されるが標本1で、予測の『大半』は判定できない。サブ系列ではScope2のFY2023→24（−15.8%）が係数基準の変更と同年度で一致し、調達属性・定義の項の必要性は支持。運用効率のみで年5%超の削減を示す開示はなく反証条件は発動しない。 |  |
| V-MARUBENI-ER-008 | H-XE-01 | inconclusive | True | 1955〜2026 | MARUBENI-equipment-W5 (opus/high) | 丸紅について、作成者が用いた2015〜2025年の件数照会（S-XE-001）と異なる全期間のJ-STAGE所属検索（S-MARUBENI-ER-004）と、運転・開発主体側の開示（Yondr、MDA）で、本体の名義に設備技術成果が現れるかを点検。 | 丸紅本体の有報の研究開発欄は記載なし、気候関連研究開発費は年1千万円前後で、設備研究組織は確認できない（既存証拠）。DCの冷却・PUEの判断はYondr（Energy and Sustainability専門家、Development Team）とMDAの名義で現れ、M1の型と整合。一方、J-STAGE所属検索は1970〜90年代の空気調和・衛生工学会の記録を含む可能性を示すが、所属未照合のため未確認であり、『資本保有体の本体には設備研究が現れない』を全期間について確定できない。 |  |
| V-TOYOTA_TSUSHO-ER-006 | H-XE-01 | supports | True | 1980〜2026 | TOYOTA_TSUSHO-equipment-W5 (opus/high) | 予測（資本保有型の本体では設備技術の成果が設計・施工・運転子会社の名義に現れる）を、J-STAGE所属検索（本体・ユーラスエナジー・エネ・ビジョン）で判定。V-XE-018は空調誌に限った件数だったため、本検証は全誌の書誌と、運転子会社の担当技術（風力）への拡張で行った。 | 判定：支持（弱）。空調・建築環境系は本体・子会社とも0件で、この分野では識別力がない。運転子会社ユーラスは自らの運転対象である風力で17件を法人名義で発表し、全額出資の親会社である本体には風力の論文がない。本体47件は燃料（DME・BDF）・水素・金属・LCA等で、本体自身が実証の主体となった領域に偏る。研究開発欄は2016年3月期から一貫して特記事項なし（C-TOYOTA_TSUSHO-ER-001、C-TOYOTA_TSUSHO-E-011）。技術知識は技術判断を担う法人の名義に現れるという型と整合する。 |  |
| V-TOYOTA_TSUSHO-ER-007 | H-XE-03 | inconclusive | True | 2019〜2025 | TOYOTA_TSUSHO-equipment-W5 (opus/high) | 予測（年5%超のScope1+2変化には資産イベント・定義変更・調達属性変更が伴う、運用効率項は年数%以下）を、豊田通商の2019・2025実績、FY2025両基準値、2030計画で点検。 | 判定：未決。端点比較では2019→2025年のScope1+2は約−2.5%（6年）で、LED化・太陽光設置等の運用施策を続けても効率項が年数%以下にとどまるという主張と矛盾しない。属性項がFY2025に15.3%の大きさを持つことは分解式に属性項を含む本仮説と整合する。ただし年度別系列がなく、年5%超の変化とその同年度事象の照合（予測1）は実施できない。カテゴリ11（35,038千t）の算定アルゴリズムも未確認で予測2は判定できない。 |  |
| V-SUMITOMO_CORP-ER-004 | H-XE-01 | supports | True | 1990〜2025 | SUMITOMO_CORP-equipment-W5 (opus/high) | 予測1・3を住友商事グループ内で検定：J-STAGE所属検索を本体と運営会社（北海道地域暖房、エス・シー・ビルサービス、住商ビルマネージメント、SCSK、住友商事マシネックス）および空調関連の政策保有先（東テク）に拡張し（作成者のRUN-XE-02は本体のみ）、ヒットの書誌を読んで誤一致を除いた。 | 本体（資本保有体）の空調関連書誌は誤一致2件を除くと0件。設備の運用・熱供給を担う会社には書誌がある（住商ビルマネージメント2013年1件のエネルギーマネジメント実践、北海道地域暖房1990〜91年3件の廃熱利用・温熱生理）。取引先の東テクは2020〜2024年に7件。予測1（本体＜設計・熱供給・設備子会社）は成立。予測3（需要側事業を新設しても本体の役割が資本保有なら本体研究は増えない）も、ZEB認証9棟を開発した2015〜2025年に本体0件で整合。ただし運営会社の記録も2015年以降は0件で、子会社側も『継続的な研究発表』ではない点に注意（知識は論文ではなく運用実務・資格に置かれている可 |  |
| V-SUMITOMO_CORP-ER-005 | H-XE-03 | supports | True | FY2021〜FY2025 | SUMITOMO_CORP-equipment-W5 (opus/high) | 予測1（年5%超のScope1+2変化の大半に資産・定義・調達属性変更が同年度開示）と主命題（建物設備の運用排出の所在は算定境界で決まる）を、住友商事の2021〜2025年度系列と電力使用量注記で点検。予測2（カテゴリ11の様式）は2年度分で点検可能性を確認。 | 予測1：±5%超の3回のうち2回（2023・2024年度）に定義変更・資産イベントが同年度開示、2022年度は未分類で、『大半』（3分の2）は成立。主命題：2025年度にデータセンター利用者が管理権原を持つ機器の電力（DC冷却・空調を含む建物設備の運用電力）がScope2からScope3カテゴリ13へ移され、建物設備の運用排出の所在が算定境界の規則で決まることを住友商事の一次資料で直接確認した。予測2：住友商事のカテゴリ11は『販売物量×使用シナリオ』型で建物ではなく、2年度（38,015→33,273千t、−12.5%）しかなく変動様式は検定不能。 |  |
| V-TOBU_REAL_ESTATE-ER-006 | H-XE-01 | supports | True | J-STAGE発行2000〜2026、開発2022〜2027 | TOBU_REAL_ESTATE-equipment-W5 (opus/high | 予測1（資本保有型の本体所属の空調論文は同グループの設計・熱供給・設備子会社より少ない）と予測3（需要側事業を新設しても本体の役割が資本保有にとどまれば本体所属の設備研究は増えない）を、東武グループ5法人のJ-STAGE所属検索と東武不動産の新規開発の設計・施工体制で判定。 | 予測1は東武グループで支持：資本保有・発注型の東武不動産0件、東武鉄道の空調0件（RUN-XE-02）に対し、熱供給子会社（運転者）計16件。予測3も支持：東武不動産は2020年以降開発を新設し第三弾まで進めたが、設計・施工は外部で本体所属の設備研究は0件。補足：同じ「運転・保守」でも建物管理受託会社（東武ビルマネジメント）は0件で、M1の「技術者・運転者型」は中央熱源プラントの運転・改善判断を担う主体に限って成果が出ると読むのが東武グループの観察と整合する。 |  |
| V-TOBU_REAL_ESTATE-ER-007 | H-XE-03 | mixed | True | FY2022〜FY2025 | TOBU_REAL_ESTATE-equipment-W5 (opus/high | 予測1（年5%超のScope1+2変化の大半に資産イベント・定義変更・調達属性変更のいずれかが同年度に対応する）を、東武グループの保証付き4年系列（マーケット・ロケーション両基準、電気使用量、CO2フリー電力量）で分解。反証条件（同一境界・同一係数での運用効率のみによる年5%超削減の定量開示）を点検 | 年5%超の変化は3回（FY22→23 −6.9%、FY23→24 ＋7.2%、FY24→25 −7.7%）。前2回は電気使用量がほぼ不変（＋3.6%・−0.6%）でマーケット基準とロケーション基準が逆向きに動き、係数・調達属性の項が支配（支持）。FY24→25はScope2が減少の98.8%を占め、うち約3分の1がCO2フリー電力の増加（調達属性、同年度に東武のでんきCO2フリー化を開示）、約3分の2は電気使用量−7.1%で、その原因（資産・事業変動か運用効率か）は開示されず判定不能。反証条件の定量開示は無い。加えて、有報（保証前）と環境データ頁（保証付き）でScope1が約18%異なり、集計 |  |
| V-JPOWER-ER-003 | H-XE-01 | mixed | True | J-STAGE収録全期間 | JPOWER-equipment-W5 (opus/high) | pending validation：電源開発の本体・子会社のJ-STAGE所属件数（領域別語・子会社名、作成者未使用の照会）で予測3と反証条件を照合 | 反証条件（技術者・運転者型の本体で設備研究が途絶し子会社のみに移る例）には当たらない：電源開発の空調研究は本体でも子会社でも乏しく、子会社への移転は見られない（C-JPOWER-ER-003）。本体は技術者・運転者型として自らの運転・建設領域（ダム・ボイラ・ガス化・揚水・石炭灰・脱硫）で多数の成果を本体名義で出しており（C-JPOWER-ER-001）、『技術成果は技術判断を担う法人の名義に現れる』という関係自体は支持される。予測3（需要側事業を新設しても本体の役割が資本保有にとどまれば本体研究は増えない）は、卸供給・VPP参画・オンサイトPPA等のメニュー（C-JPOWER-E-039）の下 | K-JPOWER-ER-001 |
| V-JPOWER-ER-004 | H-XE-03 | mixed | True | FY2023〜FY2025 | JPOWER-equipment-W5 (opus/high) | pending validation：電源開発のFY2023〜FY2025のScope1（国内・海外）・Scope2・Scope3カテゴリ11の年次変化を分解式の各項と照合（作成者未使用の会社データ） | 部分的に支持、部分的に不適合。①定義変更項：FY2025のScope2は揚水動力の全量計上で14→107万tとなり、定義変更が同年度に開示されている（C-JPOWER-E-019）点は予測1と整合。②運用効率項は小さい：石炭1t当たりCO2は2.64〜2.66 t/tで一定、国内原単位0.67〜0.68 kg/kWhで、運用効率による年5%超の削減は観察されない（支持）。③しかしScope1+2の年変化はFY2024 +3.5%、FY2025 -3.7%でいずれも5%未満となり、予測1の対象（年5%超）に当たる合計変化は存在しない。その内部で、国内Scope1のFY2024 +6.4%は石炭使 | K-JPOWER-ER-002 |
| V-KANEMATSU-ER-012 | H-XE-01 | supports | True | 2003〜2026 | KANEMATSU-equipment-W5 (opus/high) | 兼松グループ内の法人別知識所在の点検（本体と子会社のJ-STAGE名義を比較、子会社名義はRUN-XE-02未使用） | 資本保有・取引を担う本体（兼松株式会社）名義ではSHASE・AIJ系の論文が確認できない一方、施工・製造を担う子会社兼松サステック（旧兼松日産農林）は木材保存・地盤工学分野で学会誌論文を持ち、2025年の土木学会論文集論文で所属（木材・住建事業部開発部）を原本で確認した。技術成果が技術判断を担う法人の名義に現れるという機構と整合し、反証条件（資本保有型本体が自ら設備研究を継続発表）は兼松では満たされない。ただし空調・熱に限ると、グループのどの法人にも研究が確認できず、予測1（本体＜設計・設備子会社）は0対0で兼松では識別力がない。機構の支持は空調以外の技術領域による。 |  |
| V-KANEMATSU-ER-013 | H-XE-03 | mixed | True | FY2021〜FY2025 | KANEMATSU-equipment-W5 (opus/high) | 兼松の年次Scope1+2変化の分解（RUN-TRS-E-01の入力を年次差分で再計算、対象会社数の年次系列を追加） | 兼松で年5%超のScope1+2変化はFY2022→FY2023（−6.2%）の1回のみで、その主因はScope2原単位の低下（−1,153t）とScope1の減少（−726t）であり、同年度に資産売却・算定定義変更・再エネ調達切替の開示は見当たらない（対象会社数は+3社で逆方向）。予測1（年5%超変化の大半に資産イベント・定義変更・調達属性変更が同年度開示される）は兼松の1事例では成立しない。原単位低下は電力事業者の排出係数の年次更新（外生）と推定され、分解式に『系統・事業者排出係数（外生）』の項がないことが限界として現れる。一方、運用効率項が小さいという主張とは矛盾せず（Scope1の減少 |  |
| V-CHUBU-ER-008 | H-XE-01 | mixed | True | 2014〜2026 | CHUBU-equipment-W5 (opus/high) | 中部電力の法人別役割（研究・実装・施工）と所属名義の対応を、著者未使用の議事録・過去有報・査読論文で検定 | 法人単位で見ると、提出会社は分社後も研究所を持ち原子力・再エネを運転する技術者・運転者型の本体で、本体所属の空調研究が継続しており（C-CHUBU-ER-013、C-CHUBU-ER-014）予測と整合。一方、建物空調という領域単位で見ると、設計・施工・運転（技術判断）の実務はミライズ（製品）、シーエナジー（設備運転）、トーエネック（施工）にありながら、研究成果は提出会社名義に現れる（C-CHUBU-ER-007、C-CHUBU-E-040）。『その法人本体が設計・施工・運転の役割を担うか』を領域単位で解すると中部電力は例外となり、法人単位で解すると整合する。仮説の判定単位（法人／技術領域）を |  |
| V-TEPCO-ER-011 | H-XE-01 | mixed | True | 2015〜2025 | TEPCO-equipment-W5 (opus/high) | 転用検定：本体の役割で技術名義が決まるという関係を東京電力グループ内の法人名義（10法人）に適用（作成者が使わなかった法人別照会） | 方向は整合：技術者・運転者型のHD（空調149件）・JFS（67件）・EP（61件）・東京都市サービス（11件）に名義が現れ、資本保有型のアット東京は0件。ただし2点で役割分類の精緻化が必要。(1) アット東京はDCの運用者（設備の運転主体）とみられるのに0件で、『運転者型』に分類すると例外になる（運転の技術判断を外部の設計・保守会社に委ねている可能性、または表記揺れ）。(2) 設計・施工型の東電設計は全187件と多いが空調は2件で、『設計者』の役割は分野（電力土木・構造か建築設備か）を限定しないと予測を誤る。H-XE-01の業種横断の予測は本データでは検定していない。 | K-TEPCO-ER-002 |
| V-TEPCO-ER-012 | H-XE-03 | inconclusive | True | FY2023〜FY2024 | TEPCO-equipment-W5 (opus/high) | 予測1の東京電力への転用：FY2023→FY2024のScope1+2の変化と、同年度の資産イベント・定義変更・調達属性の開示の有無 | Scope2（マーケット基準）は590万t→490万t（−16.9%）、Scope1は20万tで不変。年5%超の変化だが、有報には増減理由の記載がなく、マーケット基準（電力購入先ごとの排出係数）という算定注記のみ。調達属性の変化が寄与している可能性は算定方法から示唆されるが、予測1の『同年度に開示される』は有報では確認できない。建物設備の運用排出がScope2のどの部分に含まれるかも開示がない。ESGデータ集は未取得。 |  |
| V-ITOCHU-ER-006 | H-XE-01 | supports | True | 2015〜2025 | ITOCHU-equipment-W5 (opus/high) | 予測1（資本保有型本体の空調論文は同グループの設計・熱供給・設備子会社より少ない）を、RUN-XE-02と同一手順のJ-STAGE所属照会で、作成者が照会していない伊藤忠のグループ・持分会社12名義に拡張して検定（RUN-ITOCHU-ER-02）。 | 本体0件に対し、熱供給の運転法人（東京都市サービス11件）、建材製造（大建工業9件、換気9件）、設備施工（中設エンジ2件）に成果があり、資本保有・管理・開発の名義（アーバンコミュニティ、都市開発、プランテック、エネクス本体の空調）は0件だった。知識が「技術判断を担う法人」の名義に現れる型は伊藤忠グループ内でも再現した。例外的に、総合建設の西松建設（持分22%）は全70件中空調2件と少なく、施工者型本体なら研究が出るという対の命題は弱い（M1の閾値5件を下回る）。 |  |
| V-ITOCHU-ER-007 | H-XE-03 | supports | True | FY2021〜FY2025 | ITOCHU-equipment-W5 (opus/high) | 予測1（年5%超のScope1+2変化の大半に資産・定義・調達属性の事象が同年度に開示）と、建物設備の運用排出がScope3側に置かれる命題を伊藤忠の5か年系列で検定（RUN-ITOCHU-ER-01）。 | ±5%超の2回とも同年度に資産イベントまたは境界・係数の事象があり（2/2）、運用効率のみで5%超を説明する開示はない。建物設備の運用排出は加盟店分がカテゴリ14（Scope1+2の約0.5倍）に置かれ、命題と整合する。予測2（カテゴリ11の変動様式）は伊藤忠のカテゴリ11が2年度（70・73百万t）しかなく、商品の使用（燃料等）で建物ではないため検定できない。 |  |
| V-ITOCHU-ER-008 | H-XE-05 | inconclusive | True | 2025〜2026 | ITOCHU-equipment-W5 (opus/high) | 予測3（運転責任を持つ法人の開示にのみ性能指標が現れる）を、伊藤忠本体の地域熱供給・建材・店舗設備の記載と、運転/製造法人側の開示・業界団体一覧で照合。予測1・2（収益形態）は取得データがなく未検定。 | 本体の地域熱供給の記載は機会と仮設プラント建造にとどまり、供給熱量・効率は現れない。店舗設備の効果値（換気制御約2%等）は運転・管理主体のファミリーマートが開示する。一方、本体のサステナビリティレポートはグループ製造会社DAIKENの床吹出し空調対応床材の「約10%省エネ」を記載しており、運転責任を持たない本体が製品性能値を引用する事例がある（ただし製造者の性能主張の転載で、運転実績ではない）。北青山二丁目地区の熱供給事業者は伊藤忠名義ではなく、運転主体が別法人であることは整合するが、その資本関係と性能開示は未確認。 |  |
| V-SOJITZ-ER-006 | H-XE-01 | supports | True | FY2014〜FY2025 | SOJITZ-equipment-W5 (opus/high) | 予測3（需要側事業を新設しても本体の役割が資本保有にとどまる場合、本体所属の設備研究は増えない）を、作成者が用いたJ-STAGE所属件数ではなく、双日の有報研究開発欄（FY2020を補完）と、空調事業会社取得（2021・2023・2025年）後の本体の役割記述で判定。 | 双日は2021年以降、空調・機械設備の事業会社を相次いで取得した（需要側事業の新設）が、研究開発欄はFY2014・FY2020・FY2023〜FY2025で特記事項なしのままで、本体は「資金面の支援」「自律経営を目指し主導権を握らない」と役割を資本・経営支援に限定している。設計、NEBB調整、BIM・予知保全などの技術は事業会社の名義で示される。予測3と整合。 |  |
| V-SOJITZ-ER-007 | H-XE-03 | supports | True | FY2019〜FY2025 | SOJITZ-equipment-W5 (opus/high) | 予測（年5%超のScope1+2変化に資産・定義・属性のいずれかが同年度に開示される、Cat11の変動様式は算定アルゴリズムで決まる）を、双日のFY2019〜FY2025系列（版の違いを明記）と環境データサマリのScope3算定方法で判定（RUN-SOJITZ-ER-01）。 | ±5%超の年度変化は2回（2019→2020年度−18.8%、2022→2023年度−18.1%）で、いずれも資産事象と同年。他の4回は±3.4%以内。属性項は0.4〜2.8%。運用効率の定量開示はない。建物設備の排出の所在については、冷凍空調機器の冷媒HFC漏洩が2024年度から連結Scope1の内側に計上された（約0.5%）ことが新たに確認され、建物・施設設備の排出が算定定義の変更で境界内へ入る経路があることを示す。Cat11は「使用時に直接排出する物品（自動車・機械等）」「販売重量×原単位」の数量型だが、単年度しかなく変動様式の予測は検定できない。 |  |
| V-SOJITZ-ER-008 | H-XE-05 | mixed | True | 2011〜2025 | SOJITZ-equipment-W5 (opus/high) | 予測3（性能指標は運転責任を持つ法人の開示にのみ現れる）と、仮説文が「商社の省エネ事業会社」を所有・運転主体に分類している点を、双日の空調・設備事業会社の役割記述と自社開示で判定。 | 予測3は整合：運転責任を持った子会社（石狩DC）は性能値を示し、請負型の子会社（Ellis Air・Freestate）は示さない。しかし仮説文の分類は双日について成立しない：双日の「省エネ事業会社」（McClure、Ellis Air、Climatech、Freestate）は顧客設備の設計・施工・保守の請負主体で、運用便益（省エネ）は設備を所有する顧客に帰属し、事業会社には工事・保守売上として戻る。所有・運転型への移行はNGGとのBTM-PPA計画にとどまる。McClureの売上・人員の倍増（3年以内）も施工・保守の拡大として説明されている。発見元へ反例K-SOJITZ-ER-001として | K-SOJITZ-ER-001 |
| V-KEPCO-ER-010 | H-XE-01 | supports | True | 2015〜2025 | KEPCO-equipment-W5 (opus/high) | 関西電力グループ10名義の役割（技術者・運転者／設計／資本保有・通信）と空調文献件数の対応を検定 | 技術者・運転者型の本体（126件）と熱源の所有・運転法人Kenes（18件、比率75%）、設計法人ニュージェック（16件）に空調文献があり、不動産保有の関電不動産開発（3件）、施設管理受託の関電ファシリティーズ（0件）、通信のオプテージ（0件）、送配電（0件）で少ない。本体の研究は途絶していない。予測の向きと整合し反証条件は不成立。ただし施設の運転管理を担う関電ファシリティーズと、DCを運営するオプテージに空調文献が無い点は、『運転者なら成果が出る』の単純形に対する緊張として残る。 |  |
| V-KEPCO-ER-011 | H-XE-03 | supports | True | FY2021〜FY2024 | KEPCO-equipment-W5 (opus/high) | 関西電力のScope1+2・Scope3の年次変化（FY2021〜FY2024、図版から取得）と資産イベント・定義変更の同時性を検定 | Scope1+2の年5%超の変化は2023年度（−13.8%）のみで、同年度に高浜1・2号機の再稼働による火力発電電力量−13.6%という資産イベントがある。火力1MWh当たりの原単位変化は年4%以内。Scope3の大変化（カテゴリ3の2022年度+131%、カテゴリ13の2023年度の急増）は算定対象の拡大・計上区分の再整理と同年度。カテゴリ11（ガス・不動産・通信販売、売却量×原単位型）は+6〜9%・0%で緩やか。予測1と整合し、反証条件（運用効率のみで年5%超の削減）は不成立。 |  |
| V-KEPCO-ER-013 | H-XE-05 | supports | True | 2005〜2026 | KEPCO-equipment-W5 (opus/high) | Kenes（熱源を所有・運転する法人）の契約形態と性能指標の所在を、著者未使用のKenesサービス・事例ページで検定 | 予測2（所有型エネルギーサービスの収益は契約期間10〜15年の定額・使用料）：Kenesは熱源を所有し標準15年契約・初期費用0円で提供し（C-KEPCO-ER-010）、中之島の投資回収試算15.4年（補助金あり）とも整合。予測3（運転責任を持つ法人の開示にのみ性能指標）：COP・往還温度差・エネルギー削減率はKenesの資料と運営当事者の論文に現れ、関西電力の有報には現れない。予測1（施工・設計側の保守売上比10%未満）は本タスクで未検定。反証条件は不成立。所有の境界が熱源で切れ、空気側設備は顧客所有に残るという点は、運用便益が熱源効率に限定されるという補足条件を加える。 |  |
| V-OBAYASHI-ER-006 | H-XE-03 | mixed | True | FY2021〜FY2025 | OBAYASHI-equipment-W5 (opus/high) | 事前登録予測1の照合。大林組の連結・単体Scope1+2の年次系列（FY2021〜FY2025）で年5%超の変化を抽出し、同年度の再エネ調達・燃料属性・資産・定義の記載と対照（作成者が使っていない単体エネルギー表を使用）。 | 年5%超の変化は連結3件（−22.6・−5.2・+7.4%）、単体3件（−27.7・−7.2・−8.5%）。連結2021→22・2022→23と単体2021→22は再エネ調達（単体再エネ822→63,084→111,864MWh）と同年度、単体2024→25は軽油代替燃料の拡大と同年度で、調達属性の項が大きいことは支持される。ただし（a）連結2023→24の+7.4%（単体以外のScope1+29%）は同年度の資産・定義事象を確認できず、（b）2021→22の連結減少の過半（45.6千t）はScope1（建設現場の軽油使用量−9%）で、属性・資産・定義・運用効率のいずれでもない「施工量（活動量 |  |
| V-OBAYASHI-ER-007 | H-XE-01 | supports | True | 1966〜2026 | OBAYASHI-equipment-W5 (opus/high) | 反証条件の照合（技術者・施工者型の本体で設備研究が途絶し子会社のみに移るか）。大林組本体名義の技術研究所報（1966創刊〜2026）と、設備子会社オーク設備工業の公開情報を対照。 | 大林組本体は設計・施工の技術判断を担い（設計本部設備設計部、技術研究所、C-OBAYASHI-E-048、C-OBAYASHI-E-049）、本体名義の研究所報は1966年創刊から2025年号まで空調・換気・熱環境の題名を継続して含む（C-GCN-E-016、C-OBAYASHI-E-022）。設備子会社オーク設備工業は一級建築士事務所と設計・監理を営業種目に持つが（C-OBAYASHI-ER-011）、研究刊行物は今回の取得範囲にない。反証条件（本体の研究途絶・子会社への移転）は成立しない。判定：supports（弱）。総合建設本体は「技術判断を担う本体」の典型であり、識別力は資本保有型の本 |  |
| V-SHIMIZU-ER-001 | H-SHIMIZU-E-01 | supports | True | FY2019〜FY2024 | SHIMIZU-equipment-W5 (opus/high) | origin re-validation after counterexample K-GCN-E-011（鹿島ESの所有・運転型サービスを、清水の作成者未使用のFY2019有報〔技術の回収経路の記載〕と既存のセグメント・関係会社記載に照合） | 反例は清水自身への反証ではない。清水のFY2019有報はクリーンEYEを「設計提案に織り込み…案件受注に結び付ける」、手術室空調を100%子会社テクネット経由で提供し「技術提案に織り込み…受注に結び付ける」と明記し（C-SHIMIZU-ER-004）、予測2（熱・空調技術が受注の付帯技術として記録される）と整合。反証条件（熱融通の運転・保守収益の独立開示）は依然不成立（C-SHIMIZU-E-005）。ただしK-GCN-E-011により「所有・運転主体と技術開発主体の分離」は業界構造ではなく企業の選択であることが示され、原仮説を清水固有の選択として限定し、所有運転への移行を反証条件に加えたH- | K-GCN-E-011 |
| V-SHIMIZU-ER-007 | H-GCN-E-09 | mixed | True | FY2021〜FY2024 | SHIMIZU-equipment-W5 (opus/high) | 清水の作成者未使用年（FY2021・FY2022・FY2024）のKAMと事業等のリスクの価格変動条項記載で予測1・予測3を照合 | 予測1（損失計上社は設備工事を独立の損失要因として数値化しない）は清水で4年とも成立。予測3（大型損失を出さなかった社は価格転嫁条項等で差がある）に対しては、清水自身がFY2021時点で「原則として」物価変動に基づく請負代金変更条項を盛り込むとしながら損失を計上しており（C-SHIMIZU-ER-008）、条項の有無ではなく適用の実効性（契約・着工から調達までの期間、交渉力）が差を生む可能性を示す。条項の存在で損失社と非損失社を分ける説明には清水が弱い反例となる。 |  |
| V-SHIMIZU-ER-008 | H-XE-02 | mixed | True | FY2017〜FY2024 | SHIMIZU-equipment-W5 (opus/high) | 清水の連結経常利益率FY2017〜FY2024（作成者未使用のFY2017〜FY2020・FY2024を含む）を、V-XE-009の専門工事会社の同時期の率変化と対照 | 方向と大きさは支持：清水の経常利益率はFY2019 8.12%→FY2023 −0.99%（−9.1pt）で、V-XE-009の総合建設4社（−1.7〜−7.7pt）より大きく、専門工事会社（−0.1〜+4.0pt）と対照的。FY2024に+4.7pt回復し、損失を引当金で吸収した後の回復局面にある。ただし時期は機構だけでは説明できない：率の低下はFY2020（7.24%）・FY2021（3.40%）と投入物価上昇が本格化する前に始まっており、受注時の価格競争（低採算受注）という別の変数が必要。予測1・2（次の局面）は将来値で未検証。 |  |
| V-SHIMIZU-ER-009 | H-XE-03 | supports | True | FY2017〜FY2025 | SHIMIZU-equipment-W5 (opus/high) | 清水のScope1+2の版間変化（有報FY2022・FY2024、公式サイト）を予測1（年5%超の変化には資産イベント・定義変更・調達属性変更が同年度に開示される）に照合 | 2022年度実績214,709t（2017年度基準275,575t比−22%）から2023年度基準325,340tへの+51.5%の跳ねは、基準年の再設定と目標体系の変更（定義変更）と同時に開示されており、運用効率では説明できない規模で予測1と整合。2023年度基準→2025年度実績の−5.6%（2年、年率約−2.8%）は年5%未満で、同時期に新規着工現場の電力100%再エネ化（調達属性、C-SHIMIZU-E-025）が開示されている。運用効率のみによる年5%超の削減の開示はなく、反証条件は不成立。 |  |
| V-SHIMIZU-ER-010 | H-XE-01 | supports | True | FY2017〜FY2024 | SHIMIZU-equipment-W5 (opus/high) | 清水の研究開発費の本体（単体）比率8年系列と、技術成果の名義・流通経路（FY2019有報）を予測（技術者・運転者型の本体では本体名義の設備研究が継続）に照合 | 設計・施工の技術判断を担う本体型の清水では、研究開発費の94.9〜98.6%が当社（単体）に計上され（FY2017〜FY2024）、技術研究所（252人）を本体が保有し（C-SHIMIZU-E-015）、空調・熱の成果は本体名義で8年連続記載される（C-SHIMIZU-ER-005）。子会社（テクネット）は技術商品の流通を担うが研究名義は本体に残る。研究の子会社への移転は観測されず、予測と整合。 |  |
| V-SHIMIZU-ER-011 | H-GCN-E-07 | supports | True | FY2017〜FY2024 | SHIMIZU-equipment-W5 (opus/high) | 清水の作成者未使用年（FY2017〜FY2020）を含む研究開発費と経常利益の前年比で、利益減少年の研究開発費の方向を照合 | 清水の経常利益減少年はFY2020（−23.6%）、FY2021（−52.2%）、FY2023（損失転落）で、研究開発費はそれぞれ+12.1%、+9.5%、+11.8%と増加。予測1（上場社は利益減少年にも研究開発費を減らさない）と整合し、作成者未使用のFY2020でも成立。 |  |
| V-TAKENAKA-ER-003 | H-TAKENAKA-E-01 | mixed | True | FY2010〜FY2025 | TAKENAKA-equipment-W5 (opus/high) | origin re-validation after counterexample K-GCN-E-012：鹿島ES（所有型）の定義（C-KAJIMA-E-025）に照らし、竹中の開示（事業の内容、関係会社、設備の状況、再エネ発電、有価証券明細表）で所有・運転の経路を再点検。予測1の代替として性能指 | K-GCN-E-012は竹中への反証ではなく、竹中の取得資料に第三者向けの所有型エネルギーサービス・熱供給・ESCOの事業開示は見当たらない（反証条件は不成立、ただし不在の確認）。一方、竹中自身の開示を再点検すると、開発事業で当社が事務所ビル賃貸を営み（建物簿価65,047百万円、管理はアサヒファシリティズに委託）、地熱50kW・バイオマス330kW等の小規模発電を持ち、熱供給事業者の少額株式も過去に保有していた。原仮説の『自社が設備を所有・運転して稼ぐ形ではなく』は、第三者向けサービスについては成立するが、自社保有資産の所有者としての経路を見落としている。2025年はZEB件数（−32%）、 | K-GCN-E-012 |
| V-TAKENAKA-ER-005 | H-XE-01 | supports | True | 全期間（2026-12-06時点） | TAKENAKA-equipment-W5 (opus/high) | 竹中グループ内の法人別検定：著者が用いたC-XE-006（2015〜2025年・本文語『空調』の法人横断件数）とは別に、グループ内の役割の異なる法人（設計施工本体、土木子会社、建物管理子会社、設備工事子会社、持株会社）のJ-STAGE所属件数を取得（S-TAKENAKA-ER-002）。反証条件の後 | 設計・施工・研究を担う本体（竹中工務店）は全誌3,867件・空調学会大会1,019件で、索引上の年代別件数も1990年代138件→2020〜2026年330件と途絶していない（C-TAKENAKA-E2-024。年代別内訳はmetadata_onlyの索引応答のみに依拠し未確認、総数は本タスクで再確認）。資本保有体の持株会社TAKプロパティは該当なし、設備工事子会社TAKイーヴァックも該当なし、建物の運転・管理を担うアサヒファシリティズは8件（2024年のスマートビル研究を含む）と少数ながら存在した。空調特許の出願人も本体である（C-TAKENAKA-E2-025）。予測（資本保有体の本体は少 |  |
| V-TAKENAKA-ER-006 | H-XE-02 | mixed | True | FY2014〜FY2025 | TAKENAKA-equipment-W5 (opus/high) | 著者のRUN-XE-01（竹中は2014〜2024年の連結経常利益率）に、未使用のFY2025決算概要（S-TAKENAKA-E-003）を加え、投入物価上昇局面での元請の利益率低下と回復の時期を確認。 | 竹中の連結経常利益率は2019年6.62%から2022年2.86%へ3.8ポイント低下し（RUN-XE-01入力）、同期間に専門工事会社の率は横ばい〜上昇であった（V-XE-009）。元請の利益率低下が先行し大きいという予測1の過去局面版と整合する。2023年3.68%、2024年4.43%と回復し、FY2025は営業利益929億円（+75.0%、売上比約5.8%）で『建設事業の採算性改善』が主因とされた（C-TAKENAKA-E-037）。固定価格の旧契約の消化と再価格設定済み案件への入替えという解釈と矛盾しないが、FY2025の単体営業利益には退職給付会計の見直し等131億円の一時的利益が |  |
| V-TAKENAKA-ER-007 | H-XE-03 | mixed | True | 2019〜2025 | TAKENAKA-equipment-W5 (opus/high) | 竹中グループのScope1+2の年次変化（2019〜2025年）を、同年度に開示された資産イベント・定義変更・調達属性の変更と照合し、単体の建設活動量（延べ床面積・軽油・電力）との連動を確認（RUN-TAKENAKA-ER-01 §1・§2、著者未使用の単体マテリアルフロー系列）。予測2は既存の竹中 | 前年比5%超の変化は4年（2021年−8.6%、2023年+47.5%、2024年−33.2%、2025年−27.9%）。2025年は合計の算定基準がロケーション基準からマーケット基準に切り替わり（減少の約51%）、GHG化の注記もあり、予測1の『調達属性・定義変更』に該当する。2023年は第三者検証開始の注記があるが数値への影響は不明。2021年・2024年は開示された定義・資産イベントがなく、グループScope1は単体の軽油使用量とr=0.97で連動しており、主因は施工活動の燃料使用量（工事の進捗・工種構成）である。運用効率のみで年5%超の削減を同一境界で定量開示した例はなく、反証条件は成 | K-TAKENAKA-ER-001 |
| V-MJD-ER-010 | H-XE-05 | mixed | True | 2009〜2026 | MJD-equipment-W5 (opus/high) | 予測2・3（運転責任を持つ法人の開示にのみ性能指標が現れる、設計・施工側は設計料等として戻る）を、設計者である当社の資料（DHCページの業務形態、決算公告の資産構成、当社所属者共著の運用論文、当社コラム）で点検。予測1（保守・運用系売上比10%未満）は当社の売上内訳が非開示のため検定不能。 | 帰属の主命題は当社で整合する：当社は熱源資産を持たず（有形固定資産213百万円、C-MJD-E-019）、DHCの運転支援も設計監理・コンサルとして提供し（C-MJD-ER-009）、収益は件数×単価で説明される（C-MJD-ER-006）。一方、予測3の『運転責任を持つ法人の開示にのみ性能指標が現れる』は、設計者である当社の所属者が熱供給会社・施工者との共著でシステムCOP17%向上・COP4.9→5.7等を公表し（C-MJD-E2-016、C-MJD-E2-012）、当社コラムもCOP推移図を掲載する（C-MJD-E-017）ため、『開示』を企業の法定・IR開示に限らなければ成り立たない。 |  |
| V-TAISEI-ER-002 | H-GCN-E-09 | mixed | True | FY2022〜FY2025 | TAISEI-equipment-W5 (opus/high) | 大成建設のFY2022〜FY2025のKAM・全文語検索（著者が用いた損失期の経営成績記述とは別の節）で予測1・2を点検 | 予測1（損失計上社の会社開示は設備工事を独立の損失要因として数値化しない）は大成で成立。予測2（KAMまたは決算説明資料で設備工事価格に言及する社が損失計上社の過半）は、KAMに限れば清水のみ（大成・大林組は言及なし）で3社中1社にとどまり、決算説明資料が未確認のため判定保留。「分離できない」という中核主張には反しない。 |  |
| V-TAISEI-ER-003 | H-XE-02 | supports | True | FY2022〜FY2025 | TAISEI-equipment-W5 (opus/high) | 元請側の予測を、著者が用いていない大成建設の経営成績の説明文（価格転嫁・不採算工事減少）、受注・繰越表、工事損失引当金の推移で点検 | 大成はFY2022〜23に見積提出後の長期化した固定価格の大型工事で損失を吸収し（C-TAISEI-E-013）、工事損失引当金はFY2024末1,027億円をピークにFY2025末764億円へ減少（C-TAISEI-E-015）、FY2025に「価格転嫁が着実に進展」し建築は不採算工事の減少で利益率が好転した（C-TAISEI-ER-003）。建築の繰越/売上はFY2025で約2.2年分（C-TAISEI-ER-004）で、損失の底（FY2023）から回復（FY2025）まで2期の遅れは契約期間の長さと整合する。元請側の機構（固定価格の吸収→再価格設定後の回復）は支持。ただし専門工事会社の1 |  |
| V-TAISEI-ER-004 | H-XE-03 | inconclusive | True | FY2022〜FY2024 | TAISEI-equipment-W5 (opus/high) | 大成建設のScope1+2・Scope3（カテゴリ1+11）の基準年更新と変化幅で会計回路の各項を点検 | Scope1+2は2022年度318千t→2024年度305千t（−4%、2年で年5%未満）で、基準年値は対象会社追加により更新されており「定義・範囲変更」項の存在は確認できる。ただし年5%超の変化がなく予測1の検定対象にならない。カテゴリ1+11は7,458千t→5,393千t（−28%）でScope1+2の約18倍の規模にあり、建物設備の運用排出がScope3側に置かれる構図とは整合するが、カテゴリ11単独の系列・算定方法は未取得で、変動様式の判定はできない。 |  |
| V-TAISEI-ER-005 | H-XE-01 | supports | True | 2015〜2025 | TAISEI-equipment-W5 (opus/high) | 大成グループ内の本体（設計施工・技術判断）と設備施工子会社（大成設備）のJ-STAGE所属件数を比較（著者のRUN-XE-02とは別に検索を再実行） | 所属「大成建設」×「空調」（2015〜2025年）は253件で著者の集計（C-XE-006）を再現し、所属「大成設備」は3件（実測解析1件、取扱説明書指針2件）にとどまった。大成設備は空調・衛生・電気の施工を担う専門工事会社だが技術判断（設計・仕様決定）は本体にあり、知識の名義は施工の担い手ではなく技術判断の担い手に現れるという予測と整合する。同時に「設計・施工・専門工事の本体」を一括りにすると、グループ内で技術判断を持たない施工子会社は例外となるため、役割の判定は「施工」ではなく「技術判断」で行う必要がある。 |  |
| V-TAISEI-ER-008 | H-GCN-E-10 | supports | True | FY2021〜FY2025 | TAISEI-equipment-W5 (opus/high) | 大成単体の完成工事原価の外注費構成（著者未使用）と大成設備の売上規模を対比するモデルB（S/外注費）の点検 | 外注費は単体完成工事原価の61〜68%（FY2025 7,564億円）で、大成設備の売上486億円は外注費の約6.4%に相当する。大成設備の売上が全額親会社向けでも外注の9割超はグループ外に向かうため、「施工実体の大半はグループ外の専門工事業者」はより保守的でない前提（設備比率φの仮定不要）でも成立する。ユアテックの主要完成工事に大成建設発注案件がある（C-XE-003）こととも整合。子会社の親会社向け比率（予測2）と公開事例の設備施工者（予測3）は大成では未取得。 |  |
| V-TAISEI-ER-009 | H-GCN-E-05 | supports | True | FY2022〜FY2025 | TAISEI-equipment-W5 (opus/high) | 大成建設の排出目標の基準年更新（著者未使用のC-TAISEI-E-041）で再定義の業界共通性を点検 | 大成もScope1+2の基準年値・目標値を対象会社追加（ピーエス三菱・東洋建設の連結化等）により更新しており、総合建設5社に算定範囲の再定義が共通するという主張と整合する。予測1（2026〜2028年に3社以上の変更）は将来であり未判定。 |  |
| V-EXEO-ER-009 | H-XE-02 | mixed | True | FY2021〜2026中間 | EXEO-equipment-W5 (opus/high) | 予測の検定（エクシオ旧都市インフラ・社会インフラ系列とCFO説明） | 予測2（専門工事会社の採算改善は受注時点の逼迫から1〜2期遅れる）：エクシオ都市インフラは受注急増（FY2023 +29.7%）の2期後のFY2025に利益率+0.70pt、2026年度中間にさらに上昇し、CFOは低利益案件の工期長期化による残存を要因に挙げる（C-EXEO-ER-012）。契約時点の価格設定が遅れて採算に出るという機構は支持。ただし仮説の付随命題『先行指標は電気では受注伸び』はエクシオ（電気・通信）では成立せず、繰越代理の方が利益率変化と同方向（C-EXEO-ER-017）。予測1（総合建設の利益率低下が先行）・予測3（未使用同業の同期）はエクシオ単独では検定不能。 |  |
| V-EXEO-ER-011 | H-XE-05 | supports | True | 2013〜2026 | EXEO-equipment-W5 (opus/high) | 予測の検定（DLC・エッジDC・匿名組合出資・発電子会社の開示） | 予測3（性能指標は運転責任を持つ法人の開示にのみ現れる）：エクシオは二相式DLCでPUE改善を説明するが自社の実測PUEは示さず（C-EXEO-ER-009）、エッジDCでも冷却性能値は非開示で冷却モジュール設計はIIJ（C-EXEO-E-024、025）、DASの空調電力量改善もベンダー事例値（C-EXEO-ER-016）で、施工側は性能指標を持たないことと整合。予測1（施工側の保守・運用系売上比は買収なしでは10%未満）：建築設備の保守売上は区分されず未検定。運用便益を直接受け取り得るのは、エクシオが所有・運転する発電子会社（C-EXEO-E-033）と匿名組合出資（C-EXEO-E-02 |  |
| V-EXEO-ER-014 | H-XE-03 | supports | True | FY2020〜FY2025 | EXEO-equipment-W5 (opus/high) | 予測の検定（エクシオFY2024→FY2025のScope1+2変化） | FY2025のScope1+2変化は−7.5%（5%超）で、同年度に電力調達属性の変更（自社管理拠点の再エネ由来電力100%達成）と車両の電動化（EV等100%）が開示されており、予測1（5%超の変化の大半に資産・定義・調達属性の変化が同年開示される）と整合。運用効率（拠点設備の運転改善）による削減の定量開示は無い。予測2（Cat11の変動様式は算定アルゴリズムで決まる）について、エクシオのCat11は売上原単位が年々低下（1.25→1.15t/百万円）しつつ当年は売上と同方向で、金額原単位型の変種とみられるが算定法は非開示。 |  |
| V-KAJIMA-ER-001 | H-KAJIMA-E-02 | mixed | True | FY2021〜FY2025（単体） | KAJIMA-equipment-W5 (opus/high) | origin re-validation after counterexample K-GCN-E-003（作成者・W2が用いていない単体系列：単体売上〔有報p.3〕と単体カテゴリ11〔環境データ集p.5〕、およびFY2025有報研究開発節の全文語句検索で再点検、RUN-KAJIMA-ER-01） | 反例K-GCN-E-003は単体でも再確認された。予測1『スコープ3の前年比変動は売上（工事量）変動と同方向』は、単体カテゴリ11と単体売上の対数変化の符号一致が4年中2年、FY2024は単体売上+0.5%に対しカテゴリ11−63%で成立しない（単体の対数変化相関0.77はFY2024・FY2025の2点に支配され、n=4で頑健ではない）。カテゴリ11の振幅は単体でも売上の14.1倍で、工事量よりも竣工コホートに支配されるという改訂方向（H-GCN-E-03）を支持する。予測2『R&D成果事例は材料側が設備側より多い』はFY2025の研究開発節全文でも空調系語が0件で成立。原仮説は予測1につい | K-GCN-E-003 |
| V-KAJIMA-ER-002 | H-GCN-E-03 | mixed | True | FY2021〜FY2025 | KAJIMA-equipment-W5 (opus/high) | 事前登録予測の検定：予測1（／r／<0.3・振幅5倍以上）を作成者未使用の単体系列で、予測3（省エネ設計削減量とカテゴリ11の非連動）を前年差相関と符号一致で、予測2（R&D空調語比率0.1未満）をFY2025研究開発節の全文語句検索で確認（RUN-KAJIMA-ER-01） | 予測1：振幅は単体14.1倍・グループ14.7倍で5倍以上を満たす。相関はグループr≈0（水準・変化率）で満たすが、単体の対数変化相関は0.77（n=4、符号一致2/4）で／r／<0.3を満たさない。反証条件（同方向でr>0.7が3年以上）は符号一致が2年のため不成立。予測2：FY2025の研究開発節に空調系語0件で比率0（<0.1）、成立。ただし本体所属のJ-STAGE空調論文は226件（2015〜2025）あり、偏りは研究量ではなく開示経路の特性である。予測3：省エネ設計削減量とカテゴリ11の前年差は相関0.82（グループ0.79）で『連動しない』に反する。符号一致は2/4で、FY2024 |  |
| V-KAJIMA-ER-003 | H-GCN-E-12 | inconclusive | True | 2025〜2026-12 | KAJIMA-equipment-W5 (opus/high) | 中間点検：FY2025有報（研究開発節全文・経営方針）、J-STAGEの鹿島建設所属（シンガポール・シーリングファン・自然換気、2015〜2026）の題名と抄録で、The GEAR/KaTRIS出所を明示した国内適用記載の有無を確認 | 期限（2028年度末）前の中間点検で、出所を明示した国内適用記載は確認できなかった。The GEARの知見は、国内では有報の経営方針の成果事例（研究開発節ではない）と、2025年の国内学会でのAI制御システムの技術報告（本体4名・制御メーカー2名、C-KAJIMA-ER-014）として現れた。国内の新築研究開発拠点の空調計画報告（C-KAJIMA-ER-015）は天井扇に関わる語を含む可能性があるが、出所の明示はない。予測2『移転は研究開発記述より事例紹介に先に現れる』に対し、最初に現れた国内の経路は学会報告であり、観測媒体の想定（ニュース・技術ページ・有報）に学会を加える必要がある。期限前の |  |
| V-KAJIMA-ER-004 | H-XE-01 | supports | True | 2015〜2026 | KAJIMA-equipment-W5 (opus/high) | 鹿島グループ内の法人別検定：本体（設計・施工の技術判断）、建物総合管理子会社（運用・保全）、設備工事子会社（施工）のJ-STAGE所属件数と題名の主題を照会（作成者は本体の件数のみ使用、子会社は未使用） | 技術判断を担う本体は空調226件・BEMS34件で予測と整合。運用・保全を担う鹿島建物総合管理は27件（空調21件）で、題名は竣工後の運用実績・保全データ解析・換気量実測など自らの役割（運転・保全）に対応した主題に集中した。施工実体の一部を担うクリマテックは6件と少なく、主題は給水設計原単位など設計寄り。技術知識は役割を担う法人の名義に、役割に対応した主題で現れるという機構はグループ内でも再現した。反証条件（技術者型本体での研究途絶）には当たらない。補足：施工を担う子会社の件数が少ないことは、施工実務の知識が論文化されにくいことを示唆し、M1を『設計・運転の判断』に限定する方が精確である。 |  |
| V-KAJIMA-ER-005 | H-XE-02 | mixed | True | FY2019〜FY2025 | KAJIMA-equipment-W5 (opus/high) | 作成者未使用の単体経常利益率（FY2021〜FY2025）と建築受注の特命比率で、元請の採算回復の時点を確認（連結はRUN-XE-01の既存系列） | 連結経常利益率は2019→2023年に−1.7pt（総合建設4社で最小）、FY2024も5.5%と低位で、FY2025に7.8%へ回復した。単体経常利益率は7.2〜7.4%（FY2021〜FY2023）→8.1%（FY2024）→11.1%（FY2025）。元請側の採算回復が投入物価上昇局面の後に遅れて現れ、同時期に建築受注の特命比率が45.0%→52.7%へ上昇したことは、『採算は価格再設定の時点で分かれる』という駆動差の記述と整合する。会社自身も建築事業の売上総利益率上昇（9.6%→11.8%）を『受注時利益率の向上』に帰しており（C-KAJIMA-ER-017）、価格再設定が受注時点で起 |  |
| V-KAJIMA-ER-006 | H-XE-03 | mixed | True | FY2021〜FY2025 | KAJIMA-equipment-W5 (opus/high) | 予測1の検定：グループScope1+2の年5%超変化と同年度の開示事象の照合、Scope1と単体建設現場化石燃料の連動（作成者未使用のScope1・2別系列と単体エネルギー表、RUN-KAJIMA-ER-01）。予測2は単体カテゴリ11で確認 | 年5%超の変化は2回（FY2022 +14.7%、FY2025 −8.8%）。FY2025は調達属性の変更（グリーン電力の初計上、カーボンニュートラル都市ガス）が同年度に開示され整合するが、属性項で説明できるのは一部で、現場化石燃料も−12%であった。FY2022は資産イベント・定義変更・属性変更の開示がなく、現場化石燃料+26%（活動量）と同時に起きた。Scope1の変化は現場燃料とr=0.996で連動し、総合建設のScope1+2は建物設備の運用ではなく施工の活動量が支配する。予測1の『大半』は1/2で成立しない。予測2（竣工コホート×供用年数型のカテゴリ11は売上の5倍以上変動）は単体1 | K-KAJIMA-ER-001 |
| V-KAJIMA-ER-007 | H-XE-05 | inconclusive | True | 現行（2026-12取得） | KAJIMA-equipment-W5 (opus/high) | 鹿島ES（所有型）と運用子会社・設計施工の開示の照合：ES契約形態（C-KAJIMA-E-025）、性能指標の所在（環境データ集・ESページ・運用子会社の学会題名） | 予測2（所有型ESは契約期間10〜15年の定額で収益化）はES契約（原則15年・毎月定額）の記述と整合するが、収益額は有報で識別できない。予測3（運転責任を持つ法人の開示にのみ性能指標）については、設計施工側の会社開示はBEI・設計削減量など設計値に限られ（C-KAJIMA-ER-011）、運用実績・熱源機の運用実績は運用子会社と本体の学会発表に現れる（C-KAJIMA-ER-013）一方、熱源を所有・運転する鹿島自身もESの性能指標（COP等）を公開ページで開示していない。『所有型主体が性能指標を一切持たない』かは開示からは判定できない。予測1（保守・運用系売上比10%未満）は鹿島建物総合管 |  |
| V-KANDENKO-ER-009 | H-XE-02 | mixed | True | FY2014〜FY2025 | KANDENKO-equipment-W5 (opus/high) | 関電工への適用検証：予測2（専門工事会社の採算改善は受注時点の逼迫から1〜2期遅れる）と反証条件（採算改善が受注逼迫より先行）を、作成者未使用の提出会社完成工事総利益率系列（RUN-KANDENKO-ER-01）で検定し、予測1をRUN-XE-01の総合建設との比較で確認 | 総利益率の年差分は繰越比変化の1期遅れと−0.02、2期遅れと−0.55で、『1〜2期遅れの採算改善』は関電工では観察されず、採算は受注伸び(t)と同時に動く（+0.65）。仮説は先行指標が電気では受注伸びとして現れることを許容しているため主張の型とは整合するが、予測2の時間遅れ構造は関電工に当てはまらない。予測1（総合建設の利益率低下が先行し大きい）は、2019→2023年に総合建設4社の経常利益率が全て低下した期間に関電工の提出会社総利益率は+2.29pt上昇しており（C-KANDENKO-ER-014、RUN-XE-01）方向は一致。判定：mixed。 |  |
| V-KANDENKO-ER-011 | H-XE-05 | mixed | True | 2026-03〜2026-09 | KANDENKO-equipment-W5 (opus/high) | 関電工への適用検証：予測1（施工・設計側の保守・運用系売上比は買収なしでは10%未満）と予測3（運転責任を持つ法人の開示にのみ性能指標が現れる）を、作成者未使用の統合報告書2026・半期報告書で確認 | 中核命題（運用便益は所有・運転主体に帰属し、施工側には工事等として戻る）は関電工で整合する：WATTMILLの実証値は顧客の電気料金・契約電力の削減として示され、便益は建物所有者・使用者に帰属し、関電工はEMS販売・工事・将来のO&Mとして収益化を図る（C-KANDENKO-ER-002、C-KANDENKO-ER-003）。予測1は保守・運用系売上が区分開示されず（C-KANDENKO-ER-010、保守子会社の売上も未取得）検定不能。予測3には弱い不一致がある：熱源設備を所有せず運転責任も負わない関電工が、統合報告書で契約電力削減kW・年間削減額・CO2削減量・省エネ率という運用性能の指標 |  |
| V-MEC-ER-007 | H-XE-05 | mixed | True | 2009〜2026 | MEC-equipment-W5 (opus/high) | 予測3（運転責任を持つ法人の開示にのみ性能指標が現れる）と主張（運用便益は熱源所有・運転主体に収益として帰属）を、三菱地所グループの法人別の公表性能指標（論文の著者所属）と地域冷暖房の収益・関係会社記載で点検。予測1（施工・設計側の保守売上比）は三菱地所に該当せず、予測2（契約期間の定額・使用料）は | 熱源設備の性能指標（COP、変温度制御・フリークーリングの電力量）は運転主体の丸の内熱供給を含む論文に現れ、地域冷暖房の収益は運転子会社に計上される（FY2009〜FY2019で7,828〜9,386百万円、本体は『冷温熱の購入』の需要家）点は主張と整合。一方、建物側の性能指標は運転主体以外にも現れる：本体（建物所有者）は大手町ビル窓の熱貫流率実測、設計子会社は改修事例のBEI0.56を公表しており、予測3の『のみ』は熱源設備に限定しない限り不成立（K-MEC-ER-003）。省エネ便益の需要家への配分（熱料金への反映）は未確認。 | K-MEC-ER-003 |
| V-MEC-ER-009 | H-XE-03 | mixed | True | FY2019〜FY2025 | MEC-equipment-W5 (opus/high) | 予測1（年5%超のScope1+2変化の大半に資産イベント・定義変更・調達属性変更のいずれかが同年度に対応）と反証条件（同一境界・同一係数での運用効率のみによる年5%超削減の定量開示）を、三菱地所のESGデータ年次系列FY2019〜FY2025（境界注記・延床面積・再エネ量・ガス熱量）で年度ごとに分 | 5%超の変化5回のうち4回（FY2021境界変更＋再エネ、FY2022再エネ、FY2023延床面積−13.2%＋ガス係数低下、FY2025再エネ61.9→100%）は同年度の資産・定義・調達属性で説明でき、予測1は成立。反証条件の定量開示は無く、統合報告書2026は省エネ・運用改善を挙げるが寄与量を示さない（C-MEC-ER-012）。ただしFY2020の−13.3%は電力使用量−17.5%（テナント込み境界）が主因で、再エネは+2ポイントのみ、延床面積は+2.8%であり、4項のどれにも当たらない需要側の活動量（在館）変動である（K-MEC-ER-001）。分解式に需要・活動量項が必要。 | K-MEC-ER-001 |
| V-TAKASAGO-ER-009 | H-XE-01 | supports | True | 2015〜2025 | TAKASAGO-equipment-W5 (opus/high) | 作成者が用いた本体件数（RUN-XE-02）に加え、未使用の子会社名義（日本ピーマック、TMES、旧丸誠）のJ-STAGE所属件数と題名で、技術判断を担う法人の名義に成果が出るかを確認 | 設計・施工を担う本体（211件）、機器の設計・製造を担う日本ピーマック（20件：水熱源ヒートポンプ、潜顕分離、ウォールスルー空調等の機器開発・実証）、運転・保守・設備総合管理を担うTMES（11件：データセンター熱源改修後の性能検証、LCC削減、異常検知）のいずれにも、それぞれの役割に対応する主題の成果が名義として現れた。役割に応じて知識の所在が分かれるという命題と整合する。ただし高砂グループには資本保有のみの本体が無く、予測1・3の対照（資本保有体に成果が出ない）は検定できないため、支持は弱い。 |  |
| V-TAKASAGO-ER-010 | H-XE-02 | mixed | True | FY2020〜FY2026上期 | TAKASAGO-equipment-W5 (opus/high) | 高砂の単体系列（投入物価上昇局面FY2021〜FY2022とその後）と、作成者が使っていないFY2026上期の同業比較で予測2・3を点検 | 高砂の完成工事総利益率はFY2020 12.9%→FY2021 14.1%→FY2022 13.9%と資機材高騰期に小幅に下がり、FY2023 17.0%から上昇した。受注伸び（FY2022 +9.2%、FY2023 +14.0%）の後に採算が改善した順序は「受注時に価格を再設定できる専門工事会社は1〜2期遅れて採算化する」と整合する。他方、仮説が空調の先行指標とする繰越比はFY2023の採算改善に先行しておらず（C-TAKASAGO-ER-009）、FY2026上期には受注+35.8%の下で高砂だけが同業の採算上昇から外れた。機構の向きは整合するが、先行指標と個社の時期は一致しない。 |  |
| V-TAKASAGO-ER-011 | H-XE-03 | inconclusive | False | 2019〜FY2025 | TAKASAGO-equipment-W5 (opus/high) | 高砂の有報でScope1+2の年度系列・変化要因の開示を点検 | 高砂の有報は2019→2024年度の累計△24.4%と施策（HV・EV化、LED化、コーポレートPPA等の再エネ電力、空調の効率的利用、施工プロセス改革）を記すが、年度別系列がなく、年5%超の変化の年度と同年度の事象を対応づけられない。施策に調達属性（PPA）が含まれる点は分解式と矛盾しない。Scope1+2（約8千t）はScope3（約5,402千t）の約0.15%で、建物設備の運用排出がScope3側に置かれるという命題と整合するが、予測1・2は検定できない。 |  |
| V-TAKASAGO-ER-012 | H-XE-05 | supports | True | FY2013〜FY2026上期 | TAKASAGO-equipment-W5 (opus/high) | 保守比率の全期間再計算（買収前後）と、運転・保守子会社名義の性能検証成果（J-STAGE）で予測1・3を点検 | 予測1：買収寄与のないFY2013〜FY2025の保守売上比は7.4〜8.8%で10%未満にとどまり、受注ベースで10%を超えたのは海外の運用保守・EMS子会社の損益を初めて含むFY2026上期だけである（整合）。予測3：有報・イノベーションセンターの記載は設備容量であり実測COP等はない一方、データセンター熱源改修後の性能検証の書誌はTMES（運転・保守・設備総合管理）と設備所有側（東電系）の共著として現れる。性能の知見が運転・保守の側に現れる点は整合する。ただしTMESは所有者ではなく受託者であり、便益の帰属（所有者側）は書誌からは確認できない。 |  |
| V-SANKI-ER-007 | H-XE-01 | supports | True | 2000〜2025 | SANKI-equipment-W5 (opus/high) | pre-registered prediction check（予測2：本体が設計・施工を内製する技術者型では本体名義の成果が子会社以上）：作成者未使用の2000〜2014年と子会社6名義のJ-STAGE所属件数（RUN-SANKI-ER-03）、R&D体制の一次資料 | 三機は本体が設計・施工管理・研究を担う専門工事会社で、R&Dセンター（53名）と三機テクノセンターは本体にある。J-STAGEの所属件数は本体が2000〜2014年360件・2015〜2025年159件に対し、施工を受託する100%子会社（三機テクノサポート2件、三機産業設備は応答なし）や環境系子会社（三機化工建設4件ほか応答なし）はごく少ない。技術判断を担う法人本体に設備知識の名義が現れるという予測と整合し、反証条件（技術者型の本体で研究が途絶し子会社に移る）には当たらない。補足：本体の年あたり件数は約24件→約14件に減ったが、研究開発費は増えており（C-SANKI-ER-012）、名義の |  |
| V-SANKI-ER-008 | H-XE-02 | mixed | True | FY2011〜FY2026 H1 | SANKI-equipment-W5 (opus/high) | pre-registered prediction check（予測2：専門工事会社の採算改善は受注時点の逼迫から1〜2期遅れる／反証：採算改善が逼迫に先行）：三機のFY2011〜FY2026中間期の受注伸び・繰越比と粗利率（RUN-SANKI-ER-01、作成者未使用の受注伸び遅れ相関とFY202 | 三機では粗利率変化と受注伸び(t−1)の相関0.38が同時(t)0.19を上回り、FY2022・FY2024の受注増（+18%、+16%）の後にFY2023〜FY2025の粗利率上昇、FY2026中間期は受注減でも粗利率上昇と、1期程度の遅れは予測と整合する。一方、FY2015には繰越比低下・受注微増の直後に粗利率が+3.0pt上がっており（C-SANKI-ER-020）、採算改善が逼迫に先行した事例が1回ある。総合建設との比較（予測1）は本タスクで新データを加えていない。 |  |
| V-SANKI-ER-009 | H-XE-03 | mixed | True | 2020〜2025年度 | SANKI-equipment-W5 (opus/high) | pre-registered prediction check（予測1：年5%超のScope1+2変化の大半に資産イベント・定義変更・調達属性変更が同年度開示）：W2未使用の2021年度を含む三機のScope1・Scope2系列（ESGデータ2026、RUN-SANKI-ER-02） | 年5%超の変化は3回（2022年度−30.5%、2023年度−14.7%、2025年度−20.2%）。2023年度は自己託送型太陽光PPAの運用開始、2025年度は他拠点の再エネ電力契約という調達属性・資産イベントが同年度に開示され、Scope2の減少（−17.7%、−26.4%）が主因で整合する。2022年度（Scope2−41%）は同年度の開示を確認できず、3回中2回の説明で「大半」は形式上成立する。ただし2023年度・2025年度はエネルギー使用量も−10.5%・−8.7%と大きく、Scope1も−11%・−13%で、運用・活動量の項が年数%以下にとどまるとは言い切れない（効率と活動量の |  |
| V-SANKI-ER-010 | H-XE-05 | mixed | True | FY2011〜FY2025、2024-01〜2047-03 | SANKI-equipment-W5 (opus/high) | pre-registered prediction check（予測1：施工・設計側の保守・運用系売上比は買収なしで10%未満／予測3：性能指標は運転責任を持つ法人の開示に現れる）：三機のファシリティシステム部門比率、森ヶ崎DBO事業の行政資料（作成者未使用）、SANKI YOU制度の開示 | 予測1は三機で支持（ファシリティシステム部門の比率は最大7.1%、FY2025 5.7%）。予測3も概ね整合：森ヶ崎事業の性能指標（供給電力量、温水熱量、温室効果ガス削減効果、電力コスト円/kWh）は発注者（都）の要求水準・審査資料に現れ、三機自身の開示は顧客分のCO2削減提案量（設計段階の推計）にとどまりCOP・PUE等の運用実績はない。ただし森ヶ崎はDBO方式で、三機が所有を伴わずに20年間の運転管理・保全・改築更新の責任を負い（副産物利活用施設のみ事業者所有）、電力コスト縮減の便益は所有者（都）に帰属する。仮説の「所有し運転責任を持つ主体」は、DBOでは所有者と運転者が分離するため、運転 |  |

## 転用（13）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|
| X-GCN-E-003 | H-SHIMIZU-E-04 | SHIMIZU | KAJIMA | supported | V-GCN-E-004,V-GCN-E-005 | クリマテック売上は鹿島建築売上の約2.4%。設計・設備技術系は本体、施工図は設備専門会社と協働（C-KAJIMA-E-029）。 |
| X-GCN-E-007 | H-TAKENAKA-E-02 | TAKENAKA | KAJIMA | partially_supported | V-GCN-E-016,V-GCN-E-006 | 鹿島のカテゴリ11は売上と無相関で振幅は売上の約14.6倍＝竣工コホート要因が支配的という点は成立。面積・用途データがないため性能寄与の分解は不能。 |
| X-GCN-E-010 | H-OBAYASHI-E-01 | OBAYASHI | KAJIMA | testing | V-GCN-E-006 | 鹿島は竣工面積を非開示。カテゴリ11は売上と無相関。面積データ取得後に検証。 |
| X-GCN-E-011 | H-SHIMIZU-E-03 | SHIMIZU | KAJIMA | supported | V-GCN-E-003 | カテゴリ13の遡及見直し、カテゴリ15の2023年度追加。現象の転用は成立し、清水固有解釈を弱める。 |
| X-GCN-E-014 | H-KAJIMA-E-02 | KAJIMA | TAISEI | supported | V-GCN-E-006 | 大成FY2025の研究開発記述の空調エネルギー系比率0.012（材料17・構造施工65）。R&D開示の材料・構造偏重は共通。 |
| X-GCN-E-015 | H-KAJIMA-E-02 | KAJIMA | SHIMIZU | partially_supported | V-GCN-E-006,V-GCN-E-002 | 清水は空調エネルギー系比率が0.14→0.21と上昇しており、偏りの程度は鹿島より小さい。 |
| X-GCN-E-018 | H-TAISEI-E-02 | TAISEI | KAJIMA | partially_supported | V-GCN-E-010 | 省エネ削減量は設計値×20年。運用データ解析サービス（EF Detector）はあるが結果の公表はない。 |
| X-GCN-E-022 | H-SHIMIZU-E-01 | SHIMIZU | KAJIMA | testing | V-GCN-E-001 | 鹿島ESは所有・運転型で分離の例外。規模非開示のため「限定的」か判定不能。 |
| X-XE-009 | H-GCN-E-09 | GCN | HVC・EIC（専門工事会社の同時期採算） | supported | V-XE-009 | 投入物価上昇局面で元請（固定価格）が損失、専門工事会社（受注時再価格設定）が採算改善という分担の対照。 |
| X-XE-010 | H-GCN-E-07 | GCN | EIC（関電工・エクシオ） | partially_supported | V-XE-010 | 利益減少年に関電工は増額、エクシオは−2%（小幅）。 |
| X-XE-012 | H-GCN-E-01 | GCN | HVC（三機）・EIC（エクシオ）・RED（三菱地所） | partially_supported | V-XE-012 | 竣工コホート×供用年数型の算定でのみ高変動。算定アルゴリズムが適用条件。 |
| X-XE-014 | H-GCN-E-05 | GCN | EIC（エクシオ）・TRG（双日） | supported | V-XE-014 | 算定再定義は業種横断の移行期現象。 |
| X-XE-025 | H-GCN-E-10 | GCN | クラスタ外の設備工事会社（受注側） | supported | V-XE-025 | 受注側の主要工事一覧でゼネコン発注の設備施工を確認。 |

## 反例（16）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-GCN-E-003 | H-KAJIMA-E-02 | KAJIMA | KAJIMA | revalidated | KAJIMA-equipment-validation | FY2024に売上+9%に対しカテゴリ11−48%、Scope3−30%。カテゴリ11と売上の相関r≈0。 |
| K-GCN-E-009 | H-SHIMIZU-E-03 | KAJIMA | SHIMIZU | revalidated | SHIMIZU-equipment-validation | 鹿島・竹中でもScope3の遡及修正・範囲追加・目標再設定があり、再定義頻度は清水固有の未成熟指標ではない。 |
| K-GCN-E-010 | H-OBAYASHI-E-03 | KAJIMA | OBAYASHI | revalidated | OBAYASHI-equipment-validation | カテゴリ1は鹿島（FY2022）・竹中（2021）でも同時期にピーク後低下しており、大林組のカテゴリ1低下を自社の低炭素資材採用に帰属させる予測は識別力がない。 |
| K-GCN-E-011 | H-SHIMIZU-E-01 | KAJIMA | SHIMIZU | revalidated | SHIMIZU-equipment-validation | 鹿島ES：ゼネコンが熱源設備を所有し15年定額で運転する所有型サービス。所有・運転主体と技術開発主体の分離はクラスタ普遍ではない（清水自身への反証ではなく一般化への反例）。 |
| K-GCN-E-012 | H-TAKENAKA-E-01 | KAJIMA | TAKENAKA | revalidated | TAKENAKA-equipment-validation | 鹿島ESの存在は「設計段階ツールを通じた価値移転（自社所有・運転で稼がない）」型が総合建設で普遍ではないことを示す。竹中自身への反証ではない。 |
| K-JPOWER-ER-001 | H-XE-01 | J-STAGE所属：電源開発（本体）と設計・施工・環境設備子会社（S-JPOWER-ER-001） | JPOWER,TEPCO,KEPCO,CHUBU | revalidated | XFER-equipment-CROSS | 電源開発の本体は技術者・運転者型で全1,140件を本体名義で発表するが、空調は15件（建物主題5件）で、発表はダム・ボイラ・ガス化・揚水・石炭灰・脱硫に集中し、子会社名義でも空調0件。『本体の役割』を領域横断で分類すると技術者・運転者型の例外になる。役割を設備領域（プラント・土木／建物・需要側）ごとに定義し直すべき。 |
| K-JPOWER-ER-002 | H-XE-03 | 電源開発 ESGデータ FY2023〜FY2025（S-JPOWER-E-002） | JPOWER,KEPCO,SUMITOMO_CORP | revalidated | XFER-equipment-CROSS | 発電事業者の国内Scope1のFY2024 +6.4%は石炭使用+5.6%・発電+4.2%の活動量（稼働）が主項で、分解式『資産イベント＋定義変更＋調達属性＋運用効率』のいずれにも当たらない。またFY2025はScope1 -5.7%（海外-25.8%）をScope2の定義変更+93万tが相殺し、合計の年変化が5%未満に隠れる。燃焼資産を持つ主体では活動量項を加え、項別に検定すべき。 |
| K-TEPCO-ER-002 | H-XE-01 | TEPCO | TEPCO | revalidated | XFER-equipment-CROSS | 東京電力グループ内で、DCを運用する持分法会社アット東京の名義の文献は0件、設計会社の東電設計は全187件中空調2件。役割『運転者』『設計者』は対象分野（建築設備か否か）と運転の内製・委託を限定しないと名義の所在を予測できない。 |
| K-SOJITZ-ER-001 | H-XE-05 | SOJITZ（本体発表2023〜2025、Ellis Air・Freestateの自社サイト） | SOJITZ | revalidated | XFER-equipment-CROSS-validation | H-XE-05は「商社の省エネ事業会社」を熱源設備を所有・運転し運用便益を収益として受ける主体に分類するが、双日の省エネ・空調事業会社（McClure、Ellis Air、Climatech、Freestate）は顧客設備の設計・施工・保守の請負主体で、運用便益は設備所有者に帰属し、事業会社には工事・保守売上として戻る。所有・運転型はNGGとのBTM-PPA計画にとどまる。仮説の機構（運転責任主体に便益と性能指標が帰属）とは整合するが、商社事業会社の例示が誤分類。 |
| K-OBAYASHI-ER-001 | H-XE-03 | OBAYASHI | OBAYASHI | open | equipment-CROSS-validation | 大林組連結のScope1+2は2021→2022年度に−22.6%（83.7千t減）で、再エネ調達（Scope2）の寄与は38.1千tにとどまり、過半はScope1（建設現場の軽油使用量−9%）の減少であった。総合建設の自社排出は施工量（活動量）に比例する燃料燃焼が支配的で、H-XE-03の分解式（資産イベント＋定義変更＋調達属性＋運用効率）には活動量の項がない。施工会社に適用する際は活動量項を加えるか、資産イベントの定義に施工量変動を含めることを明示する必要がある。 |
| K-TAKENAKA-ER-001 | H-XE-03 | TAKENAKA | TAKENAKA,SHIMIZU,KAJIMA,TAISEI,OBAYASHI | revalidated | XFER-equipment-CROSS-revalidation（H-XE-03 発見元） | 竹中グループのScope1+2の前年比5%超の変化4年のうち、資産イベント・定義変更・調達属性の開示を伴うのは2025年（マーケット基準への切替が減少の約51%）と2023年（第三者検証開始、影響不明）のみで、2021年・2024年はグループScope1が単体の施工用軽油使用量（r=0.97）と連動した。元請の自社排出には『施工活動量（工事の燃料・電力投入）』の項が支配的で、H-XE-03の関係式（資産イベント＋定義変更＋調達属性＋運用効率）に欠けている。また竹中のカテゴリ11振幅は売上の4.6倍で予測2の5倍閾値をわずかに下回る。 |
| K-TAISEI-ER-001 | H-TAISEI-E-02 | TAISEI | TAISEI,TAKENAKA,OBAYASHI,KAJIMA | open | TAKENAKA-equipment-validation,OBAYASHI-equipment-validation,KAJIMA-equipment-validation | 大成建設所属の学会講演論文で、顧客建物（公共研究施設FY2019の太陽光抜き実績/計画0.74、大規模生産施設の運用1〜3年目で3年目は計画比+11%）の複数年の計画対実績が公表されている。H-TAISEI-E-02の反証条件が成立し、V-GCN-E-010・X-GCN-E-016〜018の「顧客建物の複数年実測対設計値の公表は見られない（クラスタ共通）」は有報・事業化資料に限った不在確認であり、学会経路（J-STAGE）で竹中・大林組・鹿島についても再確認が必要。 |
| K-EXEO-ER-002 | H-XE-02 | EXEO（旧都市インフラFY2022〜2025、2026年度中間期、統合報告書2026 CFOメッセージ） | KANDENKO,EXEO | open | KANDENKO-equipment-validation | H-XE-02の付随命題『利益率の先行指標は電気では受注伸び』に対し、電気・通信系のエクシオでは受注伸びと利益率変化が負相関（−0.51）、繰越代理と正相関（+0.44）で、空調型（繰越比）の挙動を示した（n=3）。会社は過去低利益案件の工期長期化による残存を要因に挙げる。業種別の先行指標の割当ては業種ではなく契約・繰越構成で決まる可能性。 |
| K-KAJIMA-ER-001 | H-XE-03 | KAJIMA（S-GCN-E-001 pp.5-7、FY2021〜FY2025） | SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA | revalidated | SHIMIZU-equipment-validation,TAISEI-equipment-validation,OBAYASHI-equipment-validation,TAKENAKA-equipment-validation | 鹿島グループのScope1+2のFY2022の+14.7%は、資産イベント・算定定義変更・調達属性変更の開示を伴わず、単体の建設現場化石燃料+26%と同時に起きた（Scope1と現場燃料の対数変化r=0.996）。総合建設のScope1+2は施工の活動量に支配され、H-XE-03の分解式（資産イベント＋定義変更＋調達属性＋運用効率）には活動量の項が欠けている。予測1『年5%超変化の大半に同年度の事象開示』は鹿島で1/2。 |
| K-MEC-ER-001 | H-XE-03 | 三菱地所 ESGデータFY2019〜FY2020（S-MEC-E2-030）・クラウドBEMS論文（S-MEC-ER-002） | MEC | revalidated | XFER-equipment-CROSS | 三菱地所のFY2020のScope1+2 −13.3%は、テナント込み境界の電力使用量−17.5%がScope2 −17.3%とほぼ同率で動いたもので、再エネ比率は+2ポイント、総延床面積は+2.8%であり、分解式『資産イベント＋定義変更＋調達属性＋運用効率』のどれにも当たらない需要側の活動量（在館）変動である（COVID-19下と同時期）。K-JPOWER-ER-002の活動量項を需要側にも加える必要を示す。 |
| K-MEC-ER-003 | H-XE-05 | 三菱地所本体・三菱地所設計の公表実測（S-MEC-ER-004、S-MEC-E-010） | MEC,MJD | revalidated | XFER-equipment-CROSS | 建物側の性能指標（窓の熱貫流率実測、改修後BEI）は熱源の運転主体ではない建物所有者（三菱地所本体）と設計者（三菱地所設計）が公表しており、予測3『運転責任を持つ法人の開示にのみ性能指標が現れる』は熱源設備の指標（COP等）に限定しない限り成立しない。 |
