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

## 資料（29）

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

## 査読記録の範囲と限界（27）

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

## 主張（57）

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

## 数値（43）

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

## 仮説（全版・全状態 14）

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

## 検証（13）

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

## 反例（5）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-GCN-E-003 | H-KAJIMA-E-02 | KAJIMA | KAJIMA | returned | KAJIMA-equipment-validation | FY2024に売上+9%に対しカテゴリ11−48%、Scope3−30%。カテゴリ11と売上の相関r≈0。 |
| K-GCN-E-009 | H-SHIMIZU-E-03 | KAJIMA | SHIMIZU | returned | SHIMIZU-equipment-validation | 鹿島・竹中でもScope3の遡及修正・範囲追加・目標再設定があり、再定義頻度は清水固有の未成熟指標ではない。 |
| K-GCN-E-010 | H-OBAYASHI-E-03 | KAJIMA | OBAYASHI | returned | OBAYASHI-equipment-validation | カテゴリ1は鹿島（FY2022）・竹中（2021）でも同時期にピーク後低下しており、大林組のカテゴリ1低下を自社の低炭素資材採用に帰属させる予測は識別力がない。 |
| K-GCN-E-011 | H-SHIMIZU-E-01 | KAJIMA | SHIMIZU | returned | SHIMIZU-equipment-validation | 鹿島ES：ゼネコンが熱源設備を所有し15年定額で運転する所有型サービス。所有・運転主体と技術開発主体の分離はクラスタ普遍ではない（清水自身への反証ではなく一般化への反例）。 |
| K-GCN-E-012 | H-TAKENAKA-E-01 | KAJIMA | TAKENAKA | returned | TAKENAKA-equipment-validation | 鹿島ESの存在は「設計段階ツールを通じた価値移転（自社所有・運転で稼がない）」型が総合建設で普遍ではないことを示す。竹中自身への反証ではない。 |
