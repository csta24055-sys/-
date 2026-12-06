# 証拠パック｜TOYOTA_TSUSHO｜equipment（正本台帳からの自動生成・引用は各レコードIDで行う）

## 法人同定

```json
{
 "status": "verified",
 "legal_name": "豊田通商株式会社",
 "legal_name_en": "TOYOTA TSUSHO CORPORATION",
 "corporate_number": "6180001031731",
 "securities_code": "8015",
 "listed": true,
 "established": "1948-07（日新通商株式会社として設立。1956-07に豐田通商へ商号変更、1987-07に豊田通商へ表記変更）。創業系譜はトヨタ金融1936-10発足まで遡る",
 "headquarters": "名古屋市中村区名駅四丁目9番8号（登記上の本店）／東京本社：東京都港区港南二丁目3番13号",
 "boundaries": [
  {
   "period": "1936-1948",
   "entity": "トヨタ金融／豊田産業",
   "relation": "predecessor",
   "scope_note": "設立法人としては1948年の日新通商が現法人。系譜の連続は沿革の自社叙述",
   "source_ids": [
    "S-TOYOTA_TSUSHO-G-001",
    "S-TOYOTA_TSUSHO-G-006"
   ]
  },
  {
   "period": "1948-2006",
   "entity": "日新通商→豐田通商（単体）",
   "relation": "self",
   "scope_note": "2000年に加商を合併。連結範囲は拡大継続（FY2010〜FY2014の連結従業員31,081→53,241人）",
   "source_ids": [
    "S-TOYOTA_TSUSHO-G-006"
   ]
  },
  {
   "period": "2006-04以降",
   "entity": "豊田通商（旧トーメン統合後）",
   "relation": "merger",
   "scope_note": "トーメンは吸収されFY2025時点でもトーメン出身役員・関係会社が残存",
   "source_ids": [
    "S-TOYOTA_TSUSHO-G-001",
    "S-TOYOTA_TSUSHO-G-012"
   ]
  },
  {
   "period": "〜FY2014",
   "entity": "豊田通商グループ連結",
   "relation": "self",
   "scope_note": "J-GAAP連結。売上高。FY2015以降はIFRS収益で非連続",
   "source_ids": [
    "S-TOYOTA_TSUSHO-G-006",
    "S-TOYOTA_TSUSHO-G-005"
   ]
  },
  {
   "period": "FY2015〜",
   "entity": "豊田通商グループ連結",
   "relation": "self",
   "scope_note": "IFRS連結。FY2025は連結子会社815社・持分法適用227社、連結従業員74,927人。提出会社（単体）従業員は2,466人で連結の約3.3%",
   "source_ids": [
    "S-TOYOTA_TSUSHO-G-001"
   ]
  },
  {
   "period": "全期間",
   "entity": "トヨタ自動車株式会社",
   "relation": "parent",
   "scope_note": "筆頭株主（約21.7%）で「その他の関係会社」。連結子会社ではなく、トヨタグループ向け収益は連結収益の20.0%（FY2025）",
   "source_ids": [
    "S-TOYOTA_TSUSHO-G-001"
   ]
  }
 ],
 "consolidation_notes": "分析単位は①豊田通商（単体）②豊田通商グループ連結（IFRS）の二つを明示的に区別する。FY2014以前J-GAAP売上高とFY2015以降IFRS収益、単体従業員（有報2,466人 対 マイナビ掲載3,292人、出向者含むなど定義差）、トヨタグループ向け比率（FY2014単体11.3%／FY2022以降連結ベース）は非連続。法人番号は二次集約サイト情報（国税庁サイトでの照合未了）。CFAOの買収時期は有報（2012-12）とマイナビ掲載沿革（2012-06）で表記が異なる。",
 "single_source_fields": [],
 "verification_issues": [],
 "source_ids": [
  "S-TOYOTA_TSUSHO-G-001",
  "S-TOYOTA_TSUSHO-G-005",
  "S-TOYOTA_TSUSHO-G-006",
  "S-TOYOTA_TSUSHO-G-007",
  "S-TOYOTA_TSUSHO-G-012",
  "S-TOYOTA_TSUSHO-G-013",
  "S-TOYOTA_TSUSHO-E-001",
  "S-TOYOTA_TSUSHO-E-002",
  "S-TOYOTA_TSUSHO-E-007",
  "S-TOYOTA_TSUSHO-E-008"
 ]
}
```

## 資料（23）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-008 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 8015.T (Toyota Tsusho Corporation) | https://query1.finance.yahoo.com/v8/finance/chart/8015.T?range=max&interval=1mo&events=div,split |
| S-ITOCHU-E-001 | integrated_report | 伊藤忠商事株式会社 | 2026 | FY2025 (2025-04〜2026-03)、環境データは2021〜2025 | partial |  | 伊藤忠商事 サステナビリティレポート2026（全編・276頁） | https://www.itochu.co.jp/ja/csr/pdf/26fullj-all.pdf |
| S-MARUBENI-E-004 | company_web | 丸紅株式会社 | 2026 | 2021年度〜2026年3月期 | partial |  | 丸紅 環境データ（GHG排出量・エネルギー消費量ほか） | https://www.marubeni.com/jp/sustainability/environment/env_data/ |
| S-SUMITOMO_CORP-E-004 | company_web | 住友商事株式会社 | None | FY2024実績・2035/2050目標 | full |  | 住友商事グループのカーボンニュートラル化（気候関連資料・2026年2月目標更新） | https://www.sumitomocorp.com/-/media/Files/hq/sustainability/climate/climate_ja |
| S-TOYOTA_TSUSHO-E-001 | securities_report | 豊田通商株式会社（EDINET） | 2026-06-18 | FY2025 (2025-04〜2026-03) | partial |  | 豊田通商 有価証券報告書 第105期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YD8J.pdf |
| S-TOYOTA_TSUSHO-E-002 | securities_report | 豊田通商株式会社（EDINET） | None | FY2020 (2020-04〜2021-03) | partial |  | 豊田通商 有価証券報告書 第100期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100LJ65.pdf |
| S-TOYOTA_TSUSHO-E-003 | securities_report | 豊田通商株式会社（EDINET） | 2026-11-12 | FY2026中間 (2026-04〜2026-09) | partial |  | 豊田通商 半期報告書 第106期中 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100ZFDD.pdf |
| S-TOYOTA_TSUSHO-E-004 | integrated_report | 豊田通商株式会社 | 2026 | FY2025 (2025-04〜2026-03) | partial |  | 豊田通商 統合報告書 2026（Integrated Report 2026） | https://www.toyota-tsusho.com/ir/library/integrated-report/pdf/ar2026_all.pdf |
| S-TOYOTA_TSUSHO-E-005 | recruitment | 豊田通商グループ（HRMOS掲載） | None | 2026-12時点の募集 | full |  | 豊田通商グループ 求人：【エネ・ビジョン】プラントエンジニア（名古屋／千種区） | https://hrmos.co/pages/toyota-tsusho-grp/jobs/ENV_001 |
| S-TOYOTA_TSUSHO-E-006 | recruitment | 豊田通商株式会社（HRMOS掲載） | None | 2026-12時点の募集 | full |  | 豊田通商 求人：グリーンインフラ本部 ボデー機械部 接合・工場営業グループ | https://hrmos.co/pages/toyota-tsusho/jobs/4025 |
| S-TOYOTA_TSUSHO-E-007 | company_web | 豊田通商株式会社 | 2017-11-06 | 2017-11時点 | full |  | 愛媛県初の木質バイオマス発電所を竣工（プレスリリース） | https://www.toyota-tsusho.com/press/detail/171106_004049.html |
| S-TOYOTA_TSUSHO-E-008 | corporate_history | 豊田通商株式会社 | None | 1920〜2006（トーメン沿革） | full |  | Tomen's History (Toyota Tsusho English site) | https://www.toyota-tsusho.com/english/company/history_tomen.html |
| S-TOYOTA_TSUSHO-E-009 | other | the-shashi.com | None | 2000〜2006 | metadata_only |  | 経営再建中のトーメンとの統合——資本提携から吸収合併への総合商社化（解説記事） | https://the-shashi.com/tse/8015/decisions/tomen-merger-2006/ |
| S-TOYOTA_TSUSHO-ER-001 | securities_report | 豊田通商株式会社（EDINET） | 2016-06-23 | FY2015 (2015-04〜2016-03) | partial |  | 豊田通商 有価証券報告書 第95期（2016年3月期） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S1007UEV.pdf |
| S-TOYOTA_TSUSHO-ER-002 | company_press_release | 豊田通商株式会社 | 2025-08-08 | 基準年2019・目標2030/2050 | full |  | 豊田通商 プレスリリース「温室効果ガス排出削減目標が『ネットゼロ目標』においてSBT認定を取得」（2025-08-08） | https://www.toyota-tsusho.com/press/detail/250808_006665.html |
| S-TOYOTA_TSUSHO-ER-003 | company_press_release | 豊田通商株式会社 | 2026-05-14 | 2026〜2040（目標） | full |  | 豊田通商 プレスリリース「RE100に加盟」（2026-05-14） | https://www.toyota-tsusho.com/press/detail/260514_006842.html |
| S-TOYOTA_TSUSHO-ER-004 | company_press_release | 豊田通商株式会社（3社連名） | 2017-09-20 | 2015-07〜2018-02（実証）、2017〜2020（削減想定） | full |  | 豊田通商・IIJ・三菱UFJモルガン・スタンレー証券 プレスリリース「ラオス 省エネデータセンタープロジェクト」JCM登録（2017-09-20） | https://www.toyota-tsusho.com/press/detail/170920_004026.html |
| S-TOYOTA_TSUSHO-ER-005 | government_report | 国立研究開発法人 新エネルギー・産業技術総合開発機構（NEDO） | 2020-04 | 〜2020（事業一覧） | partial |  | NEDO「Profile of NEDO in Asian Region (Thailand)」（アジア事業一覧、2020年4月作成PDF） | https://www.nedo.go.jp/content/100920700.pdf |
| S-TOYOTA_TSUSHO-ER-006 | integrated_report | 豊田通商株式会社 | 2026 | FY2025（2026年3月期）・2019基準・2030予想 | partial |  | 豊田通商 統合報告書2026 章別PDF「09 サステナビリティ情報／コーポレートデータ」 | https://www.toyota-tsusho.com/ir/library/integrated-report/pdf/ar2026_09.pdf |
| S-TOYOTA_TSUSHO-ER-007 | academic_index | 科学技術振興機構（J-STAGE） | None | 1980〜2026（収録論文） | full |  | J-STAGE 検索API 所属機関検索（affil=豊田通商／ユーラスエナジー／エネ・ビジョン／豊通、2026-12-06実行） | https://api.jstage.jst.go.jp/searchapi/do?service=3&affil=%E8%B1%8A%E7%94%B0%E9%80%9A%E5%95%86&count=100 |
| S-TRG-E-002 | company_esg_data | 双日株式会社 | None | 2021年度〜2025年度 | full |  | 双日 環境データサマリ2025年度（esg-data.pdf、Scope1・2・3、第三者保証★付） | https://www.sojitz.com/pdf/jp/sustainability/sojitz_esg/e/data/esg-data.pdf |
| S-TRG-E-003 | company_press_release | 豊田通商株式会社 | 2026-01-14 | 2026〜2027（計画） | full |  | 豊田通商 プレスリリース「国内初の風力発電所直結型グリーンデータセンター事業開始」（2026-01-14） | https://www.toyota-tsusho.com/press/detail/260114_006755.html |
| S-TRG-E-004 | company_presentation | 豊田通商株式会社／株式会社ユーラスエナジーホールディングス | 2026-01-14 | 2025〜2027（計画） | full |  | 宗谷グリーンデータセンターⅠ（仮称）概要（豊田通商・ユーラスエナジーHD、2026-01-14、PDF 11頁） | https://www.toyota-tsusho.com/press/upload_files/202601141400_03.pdf |

## 査読記録の範囲と限界（29）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-MARUBENI-E-004 | S-MARUBENI-E-004 | partial | ☆印の意味はページ抜粋内で確認できず（速報／第三者保証の区別等は未確認）。水・廃棄物等は未精読。 |
| R-TOYOTA_TSUSHO-E-001 | S-TOYOTA_TSUSHO-E-001 | partial | 全文は未読（財務諸表注記の大部分、役員経歴の詳細、リスク全項目は未精読）。空調・換気・熱供給等のキーワードgrepは0件（抽出テキスト範囲）。会社自己開示で独立性は低い。 |
| R-TOYOTA_TSUSHO-E-002 | S-TOYOTA_TSUSHO-E-002 | partial | 全体は読んでいない。気候変動・主要設備等は未精読。ページ番号は未確定のため節名で記録。 |
| R-TOYOTA_TSUSHO-E-003 | S-TOYOTA_TSUSHO-E-003 | partial | 30頁のうち該当箇所のみ。財務情報は未精読。 |
| R-TOYOTA_TSUSHO-E-004 | S-TOYOTA_TSUSHO-E-004 | partial | PDFが多段組で抽出テキストが崩れ、頁番号を確定できない。全文精読ではない。空調・換気・熱供給・ZEB・ホールライフカーボン・電気集塵のgrepは0件。 |
| R-TOYOTA_TSUSHO-E-005 | S-TOYOTA_TSUSHO-E-005 | full | 求人票であり実態を代表しない。募集背景は会社側の主張。募集時点は2026-12。 |
| R-TOYOTA_TSUSHO-E-006 | S-TOYOTA_TSUSHO-E-006 | full | 求人票であり実態を代表しない。対象は車両工場向け生産設備で建築設備ではない。 |
| R-TOYOTA_TSUSHO-E-007 | S-TOYOTA_TSUSHO-E-007 | full | 2017年時点で古い。現在の株主構成・規模は未確認。 |
| R-TOYOTA_TSUSHO-E-008 | S-TOYOTA_TSUSHO-E-008 | full | 英語版沿革の要約表で詳細背景は不明。 |
| R-TOYOTA_TSUSHO-E-009 | S-TOYOTA_TSUSHO-E-009 | metadata | 本体未取得のため主張の根拠には採用しない（参考）。 |
| R-SUMITOMO_CORP-E-004 | S-SUMITOMO_CORP-E-004 | partial | pdftotextの文字化け・字間スペースにより一部数値表を完全には検証していない。日付は文書メタデータ(2026-09作成)と本文中の2026年2月設定からの推定で公表日は未確認。 |
| R-ITOCHU-E-001 | S-ITOCHU-E-001 | partial | 全頁の通読ではない。表レイアウト抽出で列ずれの可能性があり、熱使用量表(p.134)は行ラベルの対応が曖昧なため一部のみ採用。第三者保証(★)の対象はごく一部の値のみ。公式自己開示であり独立性は低い。 |
| R-TRG-E-002 | S-TRG-E-002 | full | 自社開示（第三者保証は★付項目のみ、Scope3合計は★なし）。表の列ずれは原文の並びで確認した。 |
| R-TRG-E-003 | S-TRG-E-003 | full | 自社広報。将来計画であり変更可能性あり。 |
| R-TRG-E-004 | S-TRG-E-004 | full | 図表中心で文の説明は少ない。空調方式は記載なし。 |
| R-TRG-E-013 | S-MARUBENI-E-004 | partial | ウェブページのHTMLをテキスト化。☆★の保証区分以外の値は未保証。 |
| R-TRG-E-014 | S-ITOCHU-E-001 | partial | pdftotext -layoutで段組みが崩れる箇所があり、列の対応は原文の並びで再確認した。 |
| R-TRG-E-015 | S-SUMITOMO_CORP-E-004 | full | Scope3全カテゴリの合計値は本資料にない（サステナビリティサイト未取得）。 |
| R-MARUBENI-ER-004 | S-MARUBENI-E-004 | partial | ウェブページのHTMLをテキスト化。輸送・水・廃棄物は未精読。事業別・会社別の内訳は非開示。 |
| R-TOYOTA_TSUSHO-ER-001 | S-TOYOTA_TSUSHO-ER-001 | partial | 財務諸表注記・関係会社表の全体は未精読。日本基準でありFY2020以降のIFRS値と非連続。表の列対応は抽出テキスト上で確認したが、一部の欄は崩れている可能性。 |
| R-TOYOTA_TSUSHO-ER-002 | S-TOYOTA_TSUSHO-ER-002 | full | 自社広報。Scope3目標の対象カテゴリ（境界）は記載がない。SBTi側の公表文は未取得。 |
| R-TOYOTA_TSUSHO-ER-003 | S-TOYOTA_TSUSHO-ER-003 | full | 自社広報で目標の表明。電力使用量の現状値・再エネ比率は記載なし。 |
| R-TOYOTA_TSUSHO-ER-004 | S-TOYOTA_TSUSHO-ER-004 | full | 3社連名の広報で、省エネ率は見込み値。PUE実測値・運転主体・契約上の責任分担は記載なし。2016年1月・11月の既報リリースは未取得。 |
| R-TOYOTA_TSUSHO-ER-005 | S-TOYOTA_TSUSHO-ER-005 | partial | 36頁のうち該当行のみ。日・タイ語併記の表で抽出が崩れる。実施者間の役割分担は記載がない。 |
| R-TOYOTA_TSUSHO-ER-006 | S-TOYOTA_TSUSHO-ER-006 | partial | 図中の丸め値（約）で、有報の確定値（Scope1+2ロケーション884千t・マーケット749千t）と一致しない。算定基準の別は図に記載がない。15頁のうち2頁のみ精読。 |
| R-TOYOTA_TSUSHO-ER-007 | S-TOYOTA_TSUSHO-ER-007 | full | 所属文字列一致で、共著者所属・子会社名の部分一致を含みうる。J-STAGE非収録誌（空気調和・衛生工学会大会論文集の一部等）は対象外。件数は研究活動の代理指標にすぎない。 |
| R-TOYOTA_TSUSHO-ER-008 | S-TOYOTA_TSUSHO-E-001 | partial | 会社自己開示。低炭素品の取扱量KPIは読んだ範囲で見つからない（不存在の証明ではない）。 |
| R-ITOCHU-ER-006 | S-ITOCHU-E-001 | partial | 表レイアウトの段組み崩れを原文の並びで再確認したが、国内拠点のエネルギー消費量表（MWh）と電力使用量表（MWh）の値の関係（22,314と9,360）は単位換算の定義が記載されず未確認。カテゴリ14は有効数字1桁。自己開示で独立性は低い。 |
| R-SOJITZ-ER-009 | S-TRG-E-002 | partial | ★のない項目（HFC内訳、NOx・SOx、水）は保証外。電力使用量には自家発電を含む。 |

## 主張（56）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-TOYOTA_TSUSHO-E-001 | fact | 1936〜1956 | connections | 豊田通商は1948年7月に日新通商株式会社として設立され（豐田産業の商事部門を継承）、1956年7月に商号を豐田通商に変更した。 | S-TOYOTA_TSUSHO-E-001@p.4 【沿革】(support) | 創業前史（豊田産業・トヨタ金融）は有報の要約記載のみ。 |
| C-TOYOTA_TSUSHO-E-002 | fact | 2000〜2006 | connections,people_roles | 豊田通商は2000年4月に加商㈱と合併、2000年11月にトーメン及び同社子会社の鉄鋼部門営業の一部を譲り受け、2006年4月にトーメンと合併した。 | S-TOYOTA_TSUSHO-E-001@p.4 【沿革】(support); S-TOYOTA_TSUSHO-E-008@沿革表 2000/2003/2006(support) | 合併後に旧トーメンのどの事業が設備関連事業を担ったかは本研究では未確認。 |
| C-TOYOTA_TSUSHO-E-003 | fact | 2012〜2016 | connections | 2012年12月にCFAO SASの株式を買収し、2016年12月に完全子会社化した。CFAOはアフリカ本部の主要関係会社として記載される。 | S-TOYOTA_TSUSHO-E-001@p.4 【沿革】 / p.5 事業の内容(support) | CFAOの建築設備・施設関連事業の有無は未確認。 |
| C-TOYOTA_TSUSHO-E-004 | fact | 2026-03-31 | connections | トヨタ自動車㈱は「その他の関係会社」で、議決権の被所有割合は21.8%（うち間接0.1%）、大株主第1位（21.69%）である。連結子会社ではない。 | S-TOYOTA_TSUSHO-E-001@p.8 関係会社の状況 / p.42 大株主の状況(support) | 実質支配の有無の判断は会計上の記載に依存。他の大株主（豊田自動織機等）の比率は未転記。 |
| C-TOYOTA_TSUSHO-E-005 | fact | FY2025 | connections | 豊田通商グループの収益のうちトヨタ自動車㈱グループへの収益比率は20.0%で、同社グループへの依存が事業等のリスクとして開示されている。 | S-TOYOTA_TSUSHO-E-001@p.29 事業等のリスク④特定の販売先への依存(support) | FY2025の比率のみ。長期推移は未取得。 |
| C-TOYOTA_TSUSHO-E-006 | fact | 2026-03-31 | connections,people_roles | 当社グループは当社及び連結子会社815社・持分法適用会社227社で構成され、メタル＋、サーキュラーエコノミー、サプライチェーン、モビリティ、グリーンインフラ、デジタルソリューション、ライフスタイル、アフリカの8営業本部で事業を区分している。 | S-TOYOTA_TSUSHO-E-001@p.5 【事業の内容】(support) | 区分は営業本部単位で建築設備に専業の本部はない。 |
| C-TOYOTA_TSUSHO-E-007 | inference | FY2025 | connections,hvac_air,thermal | 有報の事業区分・主な関係会社欄および統合報告書の抽出テキストに、空調・換気・熱供給・ZEB・ホールライフカーボン・電気集塵・地域冷暖房を事業として掲げる記載は確認できなかった（グリーンインフラ本部は製造・物流設備、建設機械、再エネ発電等、サプライチェーン本部に「環境ソリューション」、ライフスタイル本部に「建築・住宅資材、オフィス家具」）。 | S-TOYOTA_TSUSHO-E-001@pp.5-6 事業の内容 / 全文キーワード検索0件(context); S-TOYOTA_TSUSHO-E-004@全文キーワード検索0件（多段組で抽出欠落の可能性）(context) | 未検出は不存在を意味しない。子会社内の個別案件は有報に現れない可能性。 |
| C-TOYOTA_TSUSHO-E-008 | fact | FY2025 | connections,energy | グリーンインフラ本部は自動車産業を中心とした製造・物流設備、部品・工具類、建設機械等、風力・太陽光・水力・地熱・バイオマス等の再エネ発電、バイオ燃料・水素・LNG、カーボンクレジット、電力・空港・港湾等のインフラ事業を扱い、主な関係会社に㈱ユーラスエナジーホールディングス、㈱豊通マシナリー、豊田通商マリンフューエル㈱が記載される。 | S-TOYOTA_TSUSHO-E-001@p.5 【事業の内容】(support) | 従業員3,081人（FY2025）で連結の約4%。 |
| C-TOYOTA_TSUSHO-E-009 | fact | FY2025 | connections | サプライチェーン本部の事業内容には「テクノパーク、空港運営、環境ソリューション」等が含まれる。具体的な環境ソリューションの内容（空気・熱・水等）は有報から特定できない。 | S-TOYOTA_TSUSHO-E-001@p.5 【事業の内容】(support) | 「環境ソリューション」の定義が不明で設備工学上の意味は未確認。 |
| C-TOYOTA_TSUSHO-E-010 | fact | FY2025 | connections | ライフスタイル本部の事業内容には建築・住宅資材、オフィス家具、ホテルレジデンス事業、総合病院事業が含まれ、関係会社にPT. Toyota Tsusho Real Estate Cikarang（インドネシア）が挙がる。 | S-TOYOTA_TSUSHO-E-001@p.5 【事業の内容】(support) | これらの施設の空調・設備仕様や所有・運営形態は未確認。 |
| C-TOYOTA_TSUSHO-E-011 | fact | FY2020, FY2025 | hvac_air,people_roles,energy | 有報の【研究開発活動】は第105期（FY2025）・第100期（FY2020）ともに「特記すべき事項はありません」であり、設備・環境技術の自社研究開発組織・研究所報は有報上は確認されない。 | S-TOYOTA_TSUSHO-E-001@p.38 【研究開発活動】(support); S-TOYOTA_TSUSHO-E-002@【研究開発活動】(support) | 有報の記載であり、事業部門・子会社の技術検討や外部委託は含まれない。 |
| C-TOYOTA_TSUSHO-E-012 | fact | FY2020, FY2025 | energy,connections | 設備投資額（使用権資産含む）はFY2025が224,934百万円、FY2020が143,970百万円で、いずれも主に風力発電関連施設への投資とされる。 | S-TOYOTA_TSUSHO-E-001@p.39 【設備投資等の概要】(support); S-TOYOTA_TSUSHO-E-002@設備投資等の概要(support) | 投資のうち建築設備相当（空調・熱源等）の内訳は開示されない。 |
| C-TOYOTA_TSUSHO-E-013 | fact | 2026-03-31 | connections,thermal | 提出会社の主要設備は本社（名古屋）、東京本社、シンフォニー豊田ビルのオフィスビルで、いずれも賃借であり、年間賃借料はそれぞれ1,678百万円、2,715百万円、1,119百万円である。 | S-TOYOTA_TSUSHO-E-001@p.39 【主要な設備の状況】（１）提出会社(support) | 賃貸人（ビル所有者）の特定や建物の環境性能は未確認。 |
| C-TOYOTA_TSUSHO-E-014 | fact | 2026-03-31 | energy,connections | 国内子会社の主要設備の上位は風力・太陽光発電設備及び風力送電設備（合同会社道北風力の機械装置帳簿価額81,840百万円等）で、建築物ではなく発電・送電設備が資産の中心である。 | S-TOYOTA_TSUSHO-E-001@p.39 【主要な設備の状況】（２）国内子会社(support) | 一部のみ抽出。他の子会社の工場・倉庫設備は海外子会社欄にも記載。 |
| C-TOYOTA_TSUSHO-E-015 | fact | 2026-03 | energy,people_roles | 気候変動のガバナンスとして、社長を議長とするカーボンニュートラル推進会議が毎月開催され、事務局はカーボンニュートラル推進部（2022年4月設置）である。省エネ目標達成状況・法令対応は副社長が議長の安全・環境会議（年1回）で審議される。 | S-TOYOTA_TSUSHO-E-001@p.13 気候変動（a）ガバナンス(support) | 会議体の存在を示すのみで議論内容・実効性は不明。 |
| C-TOYOTA_TSUSHO-E-016 | fact | FY2025 | energy,people_roles,wlc | 社内カーボンプライシング制度を導入し、GHG削減の進捗を各営業本部の業績に反映し、取締役（社外除く）及び営業本部CEOの報酬に反映している。2025年度からCN／CE関連の取組をライン部長の人事評価指標にも反映した。 | S-TOYOTA_TSUSHO-E-001@p.13 / p.18 気候変動(support) | 価格水準・反映比率は有報では確認できない。 |
| C-TOYOTA_TSUSHO-E-017 | fact | 2026-03 | wlc,energy | 投融資委員会等に上げられた一定要件以上の案件はカーボンニュートラルに関する事前評価が必須で、投資に伴うScope1・2排出量の増加とその削減方法、Scope3の削減効果、社会のGHG削減貢献が確認される。 | S-TOYOTA_TSUSHO-E-001@p.18 リスク管理（投融資案件）(support) | 「一定要件」の閾値と、評価にLCA/WLC手法が使われるかは未確認。 |
| C-TOYOTA_TSUSHO-E-018 | fact | 2019〜2050 | energy,wlc | 2030年までに2019年比でScope1・2を50%、Scope3を27.5%削減し、2050年にバリューチェーン全体（Scope1+2+3）の実質ネットゼロを目指す。 | S-TOYOTA_TSUSHO-E-001@p.18 指標及び目標(support) | 目標は会社の意図の表明であり達成を意味しない。2019年基準値は本研究で未取得。 |
| C-TOYOTA_TSUSHO-E-019 | fact | FY2025 | energy,thermal | FY2025のScope1は499千t-CO2、Scope2はロケーション基準385千t-CO2・マーケット基準250千t-CO2で、Scope1+2はロケーション基準884千t-CO2、マーケット基準749千t-CO2（第三者保証取得済みの確定値と記載）。 | S-TOYOTA_TSUSHO-E-001@p.19 GHG排出量データ(support) | 電力・燃料別内訳、拠点別（オフィス/工場/発電/物流）内訳は未取得。 |
| C-TOYOTA_TSUSHO-E-020 | fact | FY2025 | wlc,energy,connections | FY2025のScope3合計は113,024千t-CO2で、カテゴリー1（購入した製品・サービス）70,832千、カテゴリー11（販売した製品の使用）35,038千、カテゴリー2（資本財）538千、カテゴリー15（投資）903千t-CO2。 | S-TOYOTA_TSUSHO-E-001@p.19 Scope3排出量(support) | カテゴリー別の商品内訳（鋼材・化学品・燃料等）は未取得。カテゴリー11の対象製品は未確認。 |
| C-TOYOTA_TSUSHO-E-021 | inference | FY2025 | wlc,energy | Scope3合計（113,024千t）はScope1+2（884千t、ロケーション基準）の約128倍であり、排出の大半は自社の設備運用ではなく取り扱い商品・購入品・販売製品の使用側にある。 | S-TOYOTA_TSUSHO-E-001@p.19（比の算出は研究者）(support) | Scope3は算定境界・原単位の不確実性が大きく、比率は目安。 |
| C-TOYOTA_TSUSHO-E-022 | fact | 2026-03 | energy,people_roles | ISO14001を取得し、3年に1度、国内外の連結子会社を対象に本社による環境内部監査を実施している。 | S-TOYOTA_TSUSHO-E-001@p.18 リスク管理(support) | 認証範囲と監査結果は未確認。 |
| C-TOYOTA_TSUSHO-E-023 | fact | 2026〜2027 | connections,energy,hvac_air,thermal | 北海道稚内市で風力発電由来のグリーンデータセンター事業「宗谷グリーンデータセンターI」を、ユーラスエナジーグループの樺岡ウインドファームに隣接して建設し、直結の「生グリーン電力」を供給する計画で、2026年4月着工・2027年中の本格稼働を目指す（半期報告書では2026年7月に立柱式、2027年度中の稼働開始）。 | S-TOYOTA_TSUSHO-E-001@pp.34-35 事業の状況（Ⅵ）デジタルソリューション(support); S-TOYOTA_TSUSHO-E-003@p.4/30 （Ⅵ）デジタルソリューション(support) | 冷却方式、受電容量（MW）、PUE、顧客・テナント、投資額は取得資料に記載がない。 |
| C-TOYOTA_TSUSHO-E-024 | fact | FY2025〜FY2027 | connections,people_roles | 統合報告書は、風力発電所とデータセンターを直結し、グリーン電力のみでサーバーを稼働させる国内初の取り組みで、デジタルソリューション本部とグリーンインフラ本部に属するグループ会社（ユーラスエナジーHD）の共創で進めていると述べ、部門横断ビジネスの創出を課題とする。 | S-TOYOTA_TSUSHO-E-004@社長メッセージ/事業戦略（頁未確定）(support) | 発言の主体（役員名）は本研究では特定していない。 |
| C-TOYOTA_TSUSHO-E-025 | inference | 2026 | hvac_air,thermal,connections | 取得した有報・半期報告書・統合報告書の抽出テキストには、宗谷グリーンデータセンターIの冷却・空調方式、PUE、排熱利用に関する記述は確認できなかった。 | S-TOYOTA_TSUSHO-E-001@pp.34-35 / キーワード検索(context); S-TOYOTA_TSUSHO-E-004@キーワード検索(context) | 未公表か、取得範囲外の資料（プレスリリース等）にある可能性がある。 |
| C-TOYOTA_TSUSHO-E-026 | fact | FY2025 | energy,connections | グリーンインフラ本部は再エネを「つくる」機能と蓄電所・エネルギーマネジメントによる「集め、整え、届ける」機能の一体強化を掲げ、㈱ユーラスエナジーホールディングスは2025年4月にテラスエナジー㈱と統合して国内で風力・太陽光の発電容量No.1の事業者になったと有報が記載する。 | S-TOYOTA_TSUSHO-E-001@p.34 事業の状況（Ⅴ）グリーンインフラ(support); S-TOYOTA_TSUSHO-E-004@グリーンインフラ本部ページ(support) | 発電容量値（GW）や蓄電所規模は本研究で未確認。 |
| C-TOYOTA_TSUSHO-E-027 | fact | 1987〜2022 | connections,energy | トーメンは1987年に電力供給事業と米国での風力発電を開始し、2001年に電力事業の一部をTomen Power Holdings（現ユーラスエナジーホールディングス）に分割した。豊田通商は2012年1月にユーラスの株式を追加取得し、2022年8月に完全子会社化した。 | S-TOYOTA_TSUSHO-E-008@沿革表 1987/2001(support); S-TOYOTA_TSUSHO-E-001@p.4 【沿革】2012年1月・2022年8月(support) | 2006年合併とユーラスの関係（合併による承継の直接証拠）は本研究では未確認。 |
| C-TOYOTA_TSUSHO-E-028 | fact | 2017 | connections,hvac_air,thermal,energy,people_roles | 株式会社エネ・ビジョン（2002年3月設立、名古屋市）は豊田通商グループ会社として、コージェネレーション設備及び省エネルギー設備の提案・設計・施工・メンテナンスを事業とする。2017年時点の株主は豊田通商56.5%、ヤンマー26.1%、㈱豊通マシナリー8.7%、東邦瓦斯8.7%、従業員32名。 | S-TOYOTA_TSUSHO-E-007@エネ・ビジョンの概要(support) | 現在の資本構成・連結範囲・規模は未確認。有報の主な関係会社欄にはエネ・ビジョンは出てこない。 |
| C-TOYOTA_TSUSHO-E-029 | fact | 2026-12 | people_roles,hvac_air,energy | エネ・ビジョンの求人（2026年12月時点）は、省エネプラント設備の施工管理（設計・積算・書類作成から現場の施工管理、顧客協議、進捗・安全・品質管理）を担う技術部配属のプラントエンジニアで、技術部は18人（管理職5、建築士1、CADオペレーター1、現場担当30〜40代10人等）と記載される。 | S-TOYOTA_TSUSHO-E-005@募集背景・職務・組織構成(support) | 求人は特定時点・特定職種のみ。事業の収益規模や設備種別（空調か熱源か）は不明。 |
| C-TOYOTA_TSUSHO-E-030 | fact | 2026-12 | people_roles,hvac_air | 同求人は業界未経験・第2新卒を歓迎し、歓迎資格に電気工事施工管理技士または管工事施工管理技士（2級以上）を挙げ、入社後はOJTリーダー同行で4〜5件の案件を経験した後に専任担当となる。1案件は半年〜1年で複数並行しないと記載される。 | S-TOYOTA_TSUSHO-E-005@求める人物像・入社後の流れ(support) | 「管工事施工管理技士」は空調衛生設備工事に関わる国家資格だが、実際の担当設備は求人から特定できない。 |
| C-TOYOTA_TSUSHO-E-031 | fact | 2026 | people_roles | 同求人は予定年収400〜700万円、モデル年収は32〜35歳で約600〜750万円、37〜46歳で約850〜950万円と記載する。本体の提出会社平均年間給与は14,213,845円（平均43.0歳・勤続16.7年）である。 | S-TOYOTA_TSUSHO-E-005@給与(support); S-TOYOTA_TSUSHO-E-001@p.81 従業員の状況(support) | 子会社と提出会社は法人・職種・年齢構成が異なり単純比較不可。 |
| C-TOYOTA_TSUSHO-E-032 | fact | 2017 | energy,thermal,connections | エネ・ビジョンの100%出資子会社である合同会社えひめ森林発電が愛媛県松山市で松山バイオマス発電所（12.5MW、年間予定電力量約87,000MWh、受電会社は小売電気事業者）を2017年11月に竣工した。 | S-TOYOTA_TSUSHO-E-007@発電所の概要(support) | 稼働実績（利用率・熱利用の有無）は未確認。排熱の利用記載はなし。 |
| C-TOYOTA_TSUSHO-E-033 | fact | FY2025, 2017 | connections,people_roles | ㈱豊通マシナリーは有報上グリーンインフラ本部の主な関係会社（100%子会社）で、取引内容は「機械器具の販売、仕入及びエンジニアリング業務委託」と記載され、エネ・ビジョンの株主の一つ（2017年時点8.7%）でもある。 | S-TOYOTA_TSUSHO-E-001@p.6 【関係会社の状況】(support); S-TOYOTA_TSUSHO-E-007@株主構成(support) | 豊通マシナリーの扱う機械が建築設備に及ぶかは未確認。 |
| C-TOYOTA_TSUSHO-E-034 | fact | 2026-12 | people_roles,connections | グリーンインフラ本部ボデー機械部の求人は、国内外の車両工場向け生産設備の調達・物流・据付（SV派遣）と技術者派遣を扱い、キャリアパス例は豊田支店で海外向け営業を3〜4年、海外現法またはエンジニアリング会社へ出向（3〜5年）、帰国後グループリーダーとされる。対象は車両生産設備であり、建築設備ではない。 | S-TOYOTA_TSUSHO-E-006@仕事内容・キャリアパス(support) | この職種を設備工学的な空調・熱環境の担当とみなす根拠はなく、非関連と整理する。 |
| C-TOYOTA_TSUSHO-E-035 | fact | FY2020, FY2025 | people_roles,connections | FY2025の連結従業員数は74,927人（アフリカ20,879、サプライチェーン13,961、モビリティ12,264、グリーンインフラ3,081、デジタルソリューション4,835、ライフスタイル4,043、サーキュラーエコノミー8,435、メタル＋4,437、その他2,992）で、提出会社は2,466人（平均43.0歳、勤続16.7年）である。FY2020は連結64,402人、うち旧「機械・エネルギー・プラントプロジェクト」2,945人、提出会社2,692人。 | S-TOYOTA_TSUSHO-E-001@p.81 従業員の状況(support); S-TOYOTA_TSUSHO-E-002@従業員の状況（セグメント別）(support) | セグメント名称が変更されており（FY2020とFY2025）単純連続比較は不可。 |
| C-TOYOTA_TSUSHO-E-036 | inference | 2026 | people_roles | 取得した有報・統合報告書・求人票の範囲では、建築設備士・エネルギー管理士等を本体の採用・配置要件や育成制度として明示した記載は確認できず、管工事・電気工事施工管理技士の記載はグループ会社エネ・ビジョンの求人に限られる。 | S-TOYOTA_TSUSHO-E-001@キーワード検索(context); S-TOYOTA_TSUSHO-E-005@求める人物像(support) | 本体の採用ページ・研修制度・資格補助の全体は未取得。 |
| C-TOYOTA_TSUSHO-E-037 | fact | FY2024〜FY2025 | connections | 豊田通商はトヨタ不動産㈱の株式をその他の包括利益を通じて公正価値で測定する資本性金融商品として保有し（2026年3月末56,550百万円、2025年3月末55,361百万円）、投資不動産の帳簿価額は2025年3月末23,974百万円から2026年3月末9,851百万円に減少した（13,733百万円を売却目的資産へ振替）。 | S-TOYOTA_TSUSHO-E-001@p.115 資本性金融商品 / p.133 投資不動産(support) | 取引関係維持目的の保有とされ、トヨタ不動産の開発物件の設備仕様への関与は確認できない。 |
| C-TOYOTA_TSUSHO-E-038 | fact | FY2025 | connections | ライフスタイル本部の当期利益（親会社所有者帰属）は国内不動産事業における一過性利益等により前期を54億円（34.6%）上回る207億円となった。 | S-TOYOTA_TSUSHO-E-001@p.36 業績（Ⅶ）ライフスタイル(support) | 対象不動産の種類・設備性能は不明。一過性利益で恒常的価値ではない。 |
| C-TOYOTA_TSUSHO-E-039 | fact | FY2020, FY2025 | connections | 連結収益はFY2020の6,309,303百万円からFY2025の11,561,935百万円へ増加し、連結総資産はFY2025で8,523,667百万円である（IFRS）。 | S-TOYOTA_TSUSHO-E-001@p.2 主要な経営指標等(support); S-TOYOTA_TSUSHO-E-002@主要な経営指標等(support) | 収益の大半は取引・販売で、設備関連収益の内訳は取得できない。 |
| C-TOYOTA_TSUSHO-E-040 | inference | 2026-12 | hvac_air,connections | 「豊田通商 ESCO／ZEB／空調」等の公開検索（WebSearch）では、豊田通商本体による空調・ZEB・ESCO事例はヒットせず、エネ・ビジョン（省エネ設備施工）の記載のみが出現した。 | S-TOYOTA_TSUSHO-E-005@求人・プレスリリース(context) | 検索エンジンの網羅性限界。社内・子会社の事例は未収集。 |
| C-TRG-E-020 | fact | 2026-01（2027年稼働予定） | hvac_air,thermal,energy,people_roles | 宗谷グリーンデータセンターⅠの公表資料（2026年1月）は、豊田通商の役割を営業とコンテナ型データセンター/IT設備の運営、ユーラスエナジーの役割を土地・建屋・電力設備の運営とし、工程表で「空調設備工事」をユーラス側に割り当てている。受電容量3MW・再エネ100%供給は記載されるが、冷却方式・PUE・排熱利用は記載されない。 | S-TRG-E-003@本文全体(support); S-TRG-E-004@p.9 役割分担表・工程表、p.10 サービス(support) | 稼働前の計画。空調方式は不明。 |
| C-TRG-E-021 | estimate | FY2024〜FY2025 | energy,wlc | 同一の比較（最新年度、全カテゴリScope3/連結Scope1+2、ロケーション基準）では、双日約76倍、丸紅約79倍（Cat14該当なし）、伊藤忠約92倍、豊田通商約128倍で、4社は同じ桁に収まる。住友商事はVan Phong火力を連結するためScope1+2が7.2百万tと大きく、取得できたCat13+15のみでも比は約5倍で、比の大小は大型燃焼資産を連結（Scope1）で持つか持分（Cat15）で持つかに強く依存する。 | S-TOYOTA_TSUSHO-E-001@p.19 Scope1・2・3(support); S-TRG-E-002@p.1-3(support); S-MARUBENI-E-004@Scope1・2・3表(support); S-ITOCHU-E-001@p.135-136(support); S-SUMITOMO_CORP-E-004@p.5-7(support) | Scope2基準・算定カテゴリ・年度が完全には揃わない。RUN-TRG-E-01参照。 |
| C-TOYOTA_TSUSHO-ER-001 | fact | FY2015 | energy,connections,hvac_air | 第95期（FY2015、日本基準）の設備投資は総額1,050億61百万円で、主に太陽光発電施設への投資とされ、【研究開発活動】は「特記すべき事項はありません」である。 | S-TOYOTA_TSUSHO-ER-001@p.20 設備投資等の概要／p.18 研究開発活動(support) | 日本基準で使用権資産の計上がなく、FY2020以降のIFRS値（使用権資産含む）と直接比較できない。 |
| C-TOYOTA_TSUSHO-ER-002 | fact | FY2015 | people_roles,connections | FY2015末の連結従業員は58,082人（機械・エネルギー・プラントプロジェクト3,531人）、提出会社は2,829人（平均41.1歳、勤続15.6年、平均年間給与9,532,100円）で、提出会社の機械・エネルギー・プラントプロジェクト所属は337人である。 | S-TOYOTA_TSUSHO-ER-001@p.13 従業員の状況（1）（2）(support) | セグメント区分はFY2020・FY2025と異なり連続比較できない。 |
| C-TOYOTA_TSUSHO-ER-003 | fact | 2016-03-31 | connections,thermal | FY2015末の提出会社の主要設備は、賃借の本社（年間賃借料1,611百万円）・東京本社（同2,715百万円）・大阪支店等のオフィスに加え、保有する共同住宅5棟（グラン・アベニュー各棟）、賃貸倉庫（成田）、物流センター、社員寮であり、国内子会社の主要設備の上位はユーラス各社の太陽光・風力発電設備（例：ユーラス六ヶ所太陽光の機械装置33,412百万円）だった。 | S-TOYOTA_TSUSHO-ER-001@p.20-21 主要な設備の状況（1）提出会社・（2）国内子会社(support) | 保有建物の設備仕様・運用者は記載なし。FY2025時点の保有継続は未確認。 |
| C-TOYOTA_TSUSHO-ER-004 | fact | FY2015 | energy,thermal,connections,hvac_air | 第95期有報は、機械・エネルギー・プラントプロジェクトで米国St.Joseph天然ガス火力の建設・運営参画、仙台国際空港㈱設立によるビル施設等の運営事業開始、グループ会社エネ・ビジョンの江津バイオマス発電所（島根県）の完工・稼働を、化学品・エレクトロニクスでラオスにおけるモジュール型データセンター構築・運用技術によるGHG排出削減の有効性検証の実証事業開始を記載する。 | S-TOYOTA_TSUSHO-ER-001@p.14 業績 ④機械・エネルギー・プラントプロジェクト／⑤化学品・エレクトロニクス(support) | 空港ビル施設の空調・設備の運用責任範囲は記載なし。 |
| C-TOYOTA_TSUSHO-ER-005 | fact | 2015-07〜2020 | hvac_air,thermal,energy,connections,people_roles | 豊田通商・IIJ・三菱UFJモルガン・スタンレー証券は、NEDO委託（2015年7月〜）のJCM実証「ラオス 省エネデータセンタープロジェクト」で、IIJのモジュール型DC（20フィートコンテナにIT機器と間接外気冷却の空調設備を一体搭載したco-IZmo/I）によりビエンチャンに国営DCを構築し、一般的なDC比約40%の省エネ性を見込み、2017〜2020年のCO2削減量2,269tを想定した。2017年7月31日のJCM合同委員会でラオス第1号のJCMプロジェクトとして登録された。 | S-TOYOTA_TSUSHO-ER-004@本文・注記※2・※3(support); S-TOYOTA_TSUSHO-ER-005@ラオス案件表（省エネデータセンター行）(support) | 省エネ率は見込み値でPUE実測は未確認。豊田通商の具体的役割（取りまとめ・調達・資金等）は資料に記載がない。 |
| C-TOYOTA_TSUSHO-ER-006 | inference | 2017（ラオス）、2026（宗谷） | hvac_air,thermal,connections | 豊田通商名義（連名）のDC関連公表で空調・熱の性能が主題になった例（ラオス、2017年：冷却方式と省エネ率）と、ならなかった例（宗谷、2026年：電力のみ）の差は、時期ではなく、案件の価値源泉（省エネ技術の実証か、電力直結か）と、性能を帰属させる技術保有者（IIJ／ユーラス）の違いに対応する。ラオスでも性能主張は技術保有者IIJの技術として記述され、PUE値は豊田通商・NEDOの取得資料に現れない。 | S-TOYOTA_TSUSHO-ER-004@本文・注記※3(support); S-TOYOTA_TSUSHO-ER-005@ラオス案件表(support); S-TRG-E-004@p.9 役割分担表・工程表(support) | 2事例の比較で、一般化には不足。ラオスの既報（2016年）と運用実績報告は未取得。 |
| C-TOYOTA_TSUSHO-ER-007 | fact | 2019〜2050 | wlc,energy | 豊田通商グループのGHG目標は2025年7月1日付でSBTiの短期目標（1.5℃水準：2030年にScope1+2を2019年比50%、Scope3を27.5%削減）とネットゼロ目標（2050年、Scope1+2を95%、Scope3を90%以上削減の上で残余を中立化）の認定を受けた。Scope3目標は2021年の宣言には含まれず、2025年のネットゼロ宣言で加わった。 | S-TOYOTA_TSUSHO-ER-002@目標表・注記(support); S-TOYOTA_TSUSHO-ER-003@参考1・参考2の表(support) | Scope3目標の対象カテゴリ（境界）は両資料とも記載がなく未確認。SBTi側の公表文は未取得。 |
| C-TOYOTA_TSUSHO-ER-008 | fact | 2026〜2040 | energy | 豊田通商は2026年5月にRE100に加盟し、2040年までに事業活動で使用する電力を100%実質再エネとする目標を掲げ、手段としてグループ工場への太陽光パネル設置、蓄電池・エネルギーマネジメントの活用、再エネ電力メニュー、非化石証書等の環境価値活用を挙げる。 | S-TOYOTA_TSUSHO-ER-003@本文(support) | 現状の電力使用量・再エネ比率、手段別の寄与は未開示。 |
| C-TOYOTA_TSUSHO-ER-009 | fact | 2019, 2025, 2030（予想） | energy,wlc | 統合報告書2026のGHG排出の図は、Scope1、2を約80万t（2019基準年）、約78万t（2025実績）、約40万t（2030予想）、Scope3を約1.5億t、約1.1億t、約1.08億tと示す。 | S-TOYOTA_TSUSHO-ER-006@PDF p.2（印刷頁81）GHG排出実績と予想の図(support) | 丸め値で算定基準（ロケーション／マーケット）の記載がない。有報のFY2025確定値（Scope1+2：ロケーション884千t、マーケット749千t、C-TOYOTA_TSUSHO-E-019）と一致せず、差の理由は未確認。 |
| C-TOYOTA_TSUSHO-ER-010 | fact | FY2021〜FY2025 | energy,wlc,people_roles | 統合報告書2026は、脱炭素設備投資助成制度（GHG排出削減投資に伴う減価償却費や金利等の負担を全社で支援）、排出量の増減を各営業本部の業績に反映する社内カーボンプライシング（単価30,000円/t-CO2）、その結果の取締役（社外除く）・本部CEO報酬への反映、2026年3月期からの部長職業績目標へのCN取組の反映を記載する。 | S-TOYOTA_TSUSHO-ER-006@PDF p.3（印刷頁82）CNを加速させる社内制度(support) | 助成の金額・対象案件、炭素価格の適用範囲（Scope1+2のみか）と業績への反映額は未開示。 |
| C-TOYOTA_TSUSHO-ER-011 | fact | 2021〜2030（投資計画）、2026-03累計 | energy,connections | 豊田通商は2021〜2030年の脱炭素関連投資計画を総額2兆円規模とし、5つのWG別の投資枠と2026年3月期累計投資額を、再エネ・エネマネWG 1兆円／6,120億円、バッテリーWG 4,500億円／1,010億円、水素・代替燃料WG 2,000億円／10億円、資源循環・3R WG 2,500億円／1,810億円、Economy of Life WG 1,000億円／220億円、計2兆円／9,170億円と示す。 | S-TOYOTA_TSUSHO-ER-006@PDF p.3（印刷頁82）5WGの投資枠と進捗(support) | 投資額の定義（出資・設備投資・融資の別）と会計上の設備投資との対応は未確認。建築設備（空調・熱）に当たる投資は区分されていない。 |
| C-TOYOTA_TSUSHO-ER-012 | fact | 2025-04〜2025-07 | wlc,connections | FY2025の有報は、2025年4月の米国Electra Steel Inc.（グリーンスチールの原料となる電解鉄を製造）への出資と、2025年7月の米国Radius Recycling, Inc.（電炉を保有）の完全子会社化を記載する。 | S-TOYOTA_TSUSHO-E-001@p.34 事業の状況（Ⅰ）メタル＋・（Ⅱ）サーキュラーエコノミー(support) | 低炭素鋼材の取扱量やScope3削減への寄与は開示されていない。 |
| C-TOYOTA_TSUSHO-ER-013 | inference | 1980〜2026（J-STAGE収録） | people_roles,hvac_air,energy | J-STAGEの所属検索では、豊田通商47件に空気調和・建築環境系の誌はなく、エネルギー系は燃料・水素・LCA・産業排熱輸送等である。運転子会社ユーラスエナジーは29件中17件が『風力エネルギー』で、自らが建設・運転する風力の技術・事業知見を法人名義で発表している。エネ・ビジョンは0件。空調分野では本体・子会社とも記録がなく、技術知識は運転・事業実装を担う法人の担当領域に現れる。 | S-TOYOTA_TSUSHO-ER-007@検索結果全件（誌名・表題）(support) | 所属文字列一致で精度に限界。件数は知識の所在の代理指標であり、社内技術資料・特許は含まない。 |
| C-TOYOTA_TSUSHO-ER-014 | estimate | FY2025 | energy,wlc | 研究者の算定：FY2025のScope2はマーケット基準250千tがロケーション基準385千tの0.65倍で、差135千tはScope1+2（ロケーション基準884千t）の15.3%に当たる。社内炭素価格30,000円/t-CO2をScope1+2に乗じた名目額はロケーション基準で約265億円、マーケット基準で約225億円で、同年度の設備投資224,934百万円の約1割に相当する。Scope3ではカテゴリ1（62.7%）とカテゴリ11（31.0%）が計93.7%を占める。 | S-TOYOTA_TSUSHO-E-001@p.19 GHG排出量データ／p.39 設備投資等の概要(support); S-TOYOTA_TSUSHO-ER-006@PDF p.3 社内カーボンプライシング単価(support) | 炭素価格の実際の課金対象・範囲は未開示で、名目額は仮想的な規模比較にすぎない。 |

## 数値（46）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-029 | share_price_first_available_monthly_close | 2000-01-31 | 107.0 | JPY | listed share (ticker 8015.T) | S-CORE-008@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-030 | share_price_latest_monthly_close | 2026-12-04 | 6300.0 | JPY | listed share (ticker 8015.T) | S-CORE-008@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-031 | share_price_max_drawdown_monthly | 2006-09-30→2009-01-31 | -0.766 | ratio | listed share (ticker 8015.T) | S-CORE-008@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-032 | share_price_cagr_ex_dividend | 2000-01-31〜2026-12-04 | 0.164 | ratio/yr | listed share (ticker 8015.T) | S-CORE-008@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-TOYOTA_TSUSHO-E-001 | revenue | FY2025 (2025-04-01〜2026-03-31) | 11561935 | 百万円 | 連結 | S-TOYOTA_TSUSHO-E-001@p.2 主要な経営指標等 | IFRS 原値 名目 |
| M-TOYOTA_TSUSHO-E-002 | revenue | FY2020 (2020-04-01〜2021-03-31) | 6309303 | 百万円 | 連結 | S-TOYOTA_TSUSHO-E-002@主要な経営指標等 | IFRS 原値 名目 |
| M-TOYOTA_TSUSHO-E-003 | total_assets | FY2025 (2025-04-01〜2026-03-31) | 8523667 | 百万円 | 連結 | S-TOYOTA_TSUSHO-E-001@p.2 | IFRS 原値 |
| M-TOYOTA_TSUSHO-E-004 | employees | FY2025 (2025-04-01〜2026-03-31) | 74927 | 人 | 連結 | S-TOYOTA_TSUSHO-E-001@p.81 従業員の状況 | 就業人員（臨時雇用者除く） |
| M-TOYOTA_TSUSHO-E-005 | employees | FY2020 (2020-04-01〜2021-03-31) | 64402 | 人 | 連結 | S-TOYOTA_TSUSHO-E-002@従業員の状況 | 就業人員 |
| M-TOYOTA_TSUSHO-E-006 | employees | FY2025 (2025-04-01〜2026-03-31) | 2466 | 人 | 単体 | S-TOYOTA_TSUSHO-E-001@p.81 | 提出会社 |
| M-TOYOTA_TSUSHO-E-007 | employees_green_infra | FY2025 (2025-04-01〜2026-03-31) | 3081 | 人 | グリーンインフラ | S-TOYOTA_TSUSHO-E-001@p.81 | 就業人員 |
| M-TOYOTA_TSUSHO-E-008 | employees_machinery_energy_plant | FY2020 (2020-04-01〜2021-03-31) | 2945 | 人 | 機械・エネルギー・プラントプロジェクト | S-TOYOTA_TSUSHO-E-002@従業員の状況 | FY2020旧セグメント |
| M-TOYOTA_TSUSHO-E-009 | capex | FY2025 (2025-04-01〜2026-03-31) | 224934 | 百万円 | 連結 | S-TOYOTA_TSUSHO-E-001@p.39 設備投資等の概要 | 使用権資産含む |
| M-TOYOTA_TSUSHO-E-010 | capex | FY2020 (2020-04-01〜2021-03-31) | 143970 | 百万円 | 連結 | S-TOYOTA_TSUSHO-E-002@設備投資等の概要 | 使用権資産含む |
| M-TOYOTA_TSUSHO-E-011 | ghg_scope1 | FY2025 (2025-04-01〜2026-03-31) | 499000 | t-CO2e | グループ | S-TOYOTA_TSUSHO-E-001@p.19 | 有報は千t-CO2表記をt換算 |
| M-TOYOTA_TSUSHO-E-012 | ghg_scope2_location | FY2025 (2025-04-01〜2026-03-31) | 385000 | t-CO2e | グループ | S-TOYOTA_TSUSHO-E-001@p.19 | 有報は千t表記をt換算、ロケーション基準 |
| M-TOYOTA_TSUSHO-E-013 | ghg_scope2_market | FY2025 (2025-04-01〜2026-03-31) | 250000 | t-CO2e | グループ | S-TOYOTA_TSUSHO-E-001@p.19 | 有報は千t表記をt換算、マーケット基準 |
| M-TOYOTA_TSUSHO-E-014 | ghg_scope3_total | FY2025 (2025-04-01〜2026-03-31) | 113024000 | t-CO2e | グループ | S-TOYOTA_TSUSHO-E-001@p.19 | 有報は千t表記をt換算 |
| M-TOYOTA_TSUSHO-E-015 | ghg_scope3_cat1 | FY2025 (2025-04-01〜2026-03-31) | 70832000 | t-CO2e | グループ | S-TOYOTA_TSUSHO-E-001@p.19 | 有報は千t表記をt換算、購入した製品・サービス |
| M-TOYOTA_TSUSHO-E-016 | ghg_scope3_cat11 | FY2025 (2025-04-01〜2026-03-31) | 35038000 | t-CO2e | グループ | S-TOYOTA_TSUSHO-E-001@p.19 | 有報は千t表記をt換算、販売した製品の使用 |
| M-TOYOTA_TSUSHO-E-017 | toyota_group_revenue_share | FY2025 (2025-04-01〜2026-03-31) | 20.0 | % | 連結 | S-TOYOTA_TSUSHO-E-001@p.29 事業等のリスク④ | 収益比率 |
| M-TOYOTA_TSUSHO-E-018 | toyota_motor_voting_ratio | FY2025 (2025-04-01〜2026-03-31) | 21.8 | % | 提出会社 | S-TOYOTA_TSUSHO-E-001@p.8 関係会社の状況 | 被所有割合（間接0.1含む） |
| M-TOYOTA_TSUSHO-E-019 | investment_property_carrying | FY2025 (2025-04-01〜2026-03-31) | 9851 | 百万円 | 連結 | S-TOYOTA_TSUSHO-E-001@p.133 投資不動産 | IFRS 2026-03-31 |
| M-TOYOTA_TSUSHO-E-020 | ppe_machinery_domu_wind_fy25 | FY2025 (2025-04-01〜2026-03-31) | 81840 | 百万円 | 合同会社道北風力 | S-TOYOTA_TSUSHO-E-001@p.39 国内子会社の設備 | 機械装置帳簿価額 |
| M-TOYOTA_TSUSHO-E-021 | avg_age_parent | FY2025 (2025-04-01〜2026-03-31) | 43.0 | 歳 | 単体 | S-TOYOTA_TSUSHO-E-001@p.81 | 提出会社 |
| M-TOYOTA_TSUSHO-E-022 | avg_tenure_parent | FY2025 (2025-04-01〜2026-03-31) | 16.7 | 年 | 単体 | S-TOYOTA_TSUSHO-E-001@p.81 | 提出会社 |
| M-TOYOTA_TSUSHO-E-023 | enevision_employees | 2017-10 | 32 | 人 | エネ・ビジョン | S-TOYOTA_TSUSHO-E-007@エネ・ビジョンの概要 | 2017年10月現在 |
| M-TOYOTA_TSUSHO-E-024 | target_scope12_reduction_2030_vs_2019 | 2030目標 | 50 | % | グループ | S-TOYOTA_TSUSHO-E-001@p.18 | 2019年比目標値 |
| M-TOYOTA_TSUSHO-E-025 | target_scope3_reduction_2030_vs_2019 | 2030目標 | 27.5 | % | グループ | S-TOYOTA_TSUSHO-E-001@p.18 | 2019年比目標値 |
| M-TOYOTA_TSUSHO-E-026 | subsidiaries_count | FY2025 (2025-04-01〜2026-03-31) | 815 | 件 | 連結子会社 | S-TOYOTA_TSUSHO-E-001@p.5 | 社数 |
| M-TOYOTA_TSUSHO-ER-001 | capex | FY2015 (2015-04-01〜2016-03-31) | 105061 | 百万円 | 連結（日本基準） | S-TOYOTA_TSUSHO-ER-001@p.20 設備投資等の概要 | 日本基準、使用権資産なし |
| M-TOYOTA_TSUSHO-ER-002 | employees | FY2015 (2016-03-31) | 58082 | 人 | 連結 | S-TOYOTA_TSUSHO-ER-001@p.13 従業員の状況 | 就業人員 |
| M-TOYOTA_TSUSHO-ER-003 | employees_machinery_energy_plant | FY2015 (2016-03-31) | 3531 | 人 | 機械・エネルギー・プラントプロジェクト（連結） | S-TOYOTA_TSUSHO-ER-001@p.13 | 就業人員 |
| M-TOYOTA_TSUSHO-ER-004 | employees | FY2015 (2016-03-31) | 2829 | 人 | 提出会社 | S-TOYOTA_TSUSHO-ER-001@p.13 （2）提出会社の状況 | 平均41.1歳・勤続15.6年 |
| M-TOYOTA_TSUSHO-ER-005 | revenue_jgaap_sales | FY2015 (2015-04-01〜2016-03-31) | 8170237 | 百万円 | 連結（日本基準 売上高） | S-TOYOTA_TSUSHO-ER-001@p.2 主要な経営指標等 | 日本基準。IFRS収益と非連続 |
| M-TOYOTA_TSUSHO-ER-006 | laos_dc_energy_saving_expected | 2017（見込み） | 40 | % | ラオス省エネDC（一般的DC比） | S-TOYOTA_TSUSHO-ER-004@本文 | 見込み値（約） |
| M-TOYOTA_TSUSHO-ER-007 | laos_dc_co2_reduction_expected_2017_2020 | 2017〜2020 | 2269 | t-CO2 | ラオス省エネDC（JCM） | S-TOYOTA_TSUSHO-ER-004@本文 | 想定値 |
| M-TOYOTA_TSUSHO-ER-008 | ghg_scope12_base_2019_approx | 2019 | 800000 | t-CO2 | グループ | S-TOYOTA_TSUSHO-ER-006@PDF p.2（印刷頁81）図 | 約80万（丸め） |
| M-TOYOTA_TSUSHO-ER-009 | ghg_scope12_2025_approx_ir | FY2025 | 780000 | t-CO2 | グループ | S-TOYOTA_TSUSHO-ER-006@PDF p.2（印刷頁81）図 | 約78万（丸め）。有報確定値と不一致 |
| M-TOYOTA_TSUSHO-ER-010 | ghg_scope3_base_2019_approx | 2019 | 150000000 | t-CO2 | グループ | S-TOYOTA_TSUSHO-ER-006@PDF p.2（印刷頁81）図 | 約1.5億（丸め） |
| M-TOYOTA_TSUSHO-ER-011 | ghg_scope3_2025_approx_ir | FY2025 | 110000000 | t-CO2 | グループ | S-TOYOTA_TSUSHO-ER-006@PDF p.2（印刷頁81）図 | 約1.1億（丸め） |
| M-TOYOTA_TSUSHO-ER-012 | internal_carbon_price | FY2025 | 30000 | 円/t-CO2 | グループ（営業本部業績反映） | S-TOYOTA_TSUSHO-ER-006@PDF p.3（印刷頁82） | 社内制度の単価 |
| M-TOYOTA_TSUSHO-ER-013 | cn_investment_cumulative_5wg | 2021〜2026-03累計 | 917000 | 百万円 | 5WG計 | S-TOYOTA_TSUSHO-ER-006@PDF p.3（印刷頁82）表 | 9,170億円 |
| M-TOYOTA_TSUSHO-ER-014 | cn_investment_cumulative_re_em_wg | 2021〜2026-03累計 | 612000 | 百万円 | 再エネ・エネマネWG | S-TOYOTA_TSUSHO-ER-006@PDF p.3（印刷頁82）表 | 6,120億円（枠1兆円） |
| M-TOYOTA_TSUSHO-ER-015 | jstage_affil_hits_parent | 1980〜2026 | 47 | 件 | affil=豊田通商 | S-TOYOTA_TSUSHO-ER-007@検索結果総数 | 2026-12-06実行 |
| M-TOYOTA_TSUSHO-ER-016 | jstage_affil_hits_eurus | 1980〜2026 | 29 | 件 | affil=ユーラスエナジー（うち風力エネルギー誌17） | S-TOYOTA_TSUSHO-ER-007@検索結果総数 | 2026-12-06実行 |

## 仮説（全版・全状態 16）

- **H-TOYOTA_TSUSHO-E-01** v1 状態=candidate 置換元=- 作成=TOYOTA_TSUSHO-equipment-W1 企業=TOYOTA_TSUSHO
  - 主張：豊田通商では設備・環境工学的価値は建築設備（空調・熱環境）ではなく、電力供給側（再エネ発電・蓄電・EMS）と製造設備調達に配置され、建築設備に近い技能（施工管理・コージェネ・省エネ設備）は小規模子会社に局在する。本体は資金・調達・仲介が主機能で、設備の設計・施工・運転責任は顧客または子会社にある。
  - 予測：設備投資の内訳開示では発電設備が建築設備相当を桁で上回る（FY2026以降も同様）; 設備関連の専門資格・求人はグループ会社に偏る; 本体の有報に空調・熱供給事業の記載が新規に現れない ／ 反証条件：本体または主要子会社が建築設備（空調・熱供給・ZEB改修）の受注・所有・運営を継続的事業として開示し、その収益・資産が発電設備投資と同程度の規模になること。
- **H-TOYOTA_TSUSHO-E-02** v1 状態=candidate 置換元=- 作成=TOYOTA_TSUSHO-equipment-W1 企業=TOYOTA_TSUSHO
  - 主張：豊田通商のGHGはScope3が自社運用（Scope1+2）の約128倍で、ホールライフカーボン／LCA的な意思決定の実効経路は自社設備の運用ではなく、取扱商品の調達・販売（鋼材・資材等）と投融資審査・社内カーボンプライシングにある。
  - 予測：鋼材・建材等の低炭素材（グリーンスチール等）の取扱KPIがScope3削減策として開示される; Scope3削減の進捗がScope1+2より取扱商品構成の変化で説明される; 投融資事前評価の対象案件でScope3効果が定量開示される ／ 反証条件：低炭素材・資材の取扱いや建築LCAが開示されず、Scope3の主要削減がサプライヤー電力や物流改善等の自社近傍要因のみで説明される場合、または比率が数倍〜数十倍に収まる場合。
- **H-TOYOTA_TSUSHO-E-03** v1 状態=candidate 置換元=- 作成=TOYOTA_TSUSHO-equipment-W1 企業=TOYOTA_TSUSHO
  - 主張：宗谷グリーンデータセンターIでは、事業価値の中心変数は電力（風力直結による再エネ供給・立地・稼働）であり、空調・冷却・排熱（熱環境）は公表変数として現れにくい。熱環境の公表が始まるのは顧客誘致・稼働段階以降である。
  - 予測：2027年稼働前後のリリースで電力契約・再エネ・顧客誘致が先に出て、PUE・冷却方式・排熱利用は出ない; 熱環境が出る場合は顧客仕様または寒冷地外気利用として部分的に出る ／ 反証条件：稼働前に冷却方式・PUE・排熱利用が事業KPIとして公表され、投資判断の説明に含まれること。
- **H-TOYOTA_TSUSHO-E-04** v1 状態=candidate 置換元=- 作成=TOYOTA_TSUSHO-equipment-W1 企業=TOYOTA_TSUSHO
  - 主張：豊田通商グループ内の設備工学系の職務（施工管理・省エネプラント）は小規模子会社に集約され、新入社員の初期配置は営業・調達中心の本体と分離している。専門資格（管工事施工管理技士等）の要求は子会社求人に現れ、本体の採用・人事評価はCN/CE指標等の非技術的指標が中心である。
  - 予測：本体の求人・社員紹介で建築設備資格の要求がほとんどない; 設備工学系求人は子会社名義が多い; 人事評価にCN/CE指標が入る（2025年度〜） ／ 反証条件：本体の採用・配置で建築設備士・エネルギー管理士等が明示的要件・育成目標として確認される、または子会社の技術職が本体の営業本部へ体系的にローテーションされると確認される。
- **H-TRG-E-07** v2 状態=registered 置換元=H-TOYOTA_TSUSHO-E-02 作成=XFER-equipment-TRG-W2 企業=TOYOTA_TSUSHO
  - 主張：豊田通商のScope3/Scope1+2比（約128倍、ロケーション基準）は同業4社（双日約76、丸紅約79、伊藤忠約92）と同じ桁で、固有構造ではなく総合商社の会計境界（大型燃焼資産を持分法で持つかどうか、取扱商品カテゴリ1・11の計上）の産物である。WLC/LCA的意思決定が取扱商品経由で働くかどうかは、比の大きさではなく、削減目標の境界にカテゴリ1・11が入っているか、および取扱商品の低炭素化KPIの有無で判定される。
  - 予測：豊田通商のScope3目標（2030年27.5%削減）の対象カテゴリにカテゴリ1・11が含まれるなら、2027年度までに鋼材・資材等の低炭素品取扱いKPIが開示される; カテゴリ1・11を目標から除外した住友商事・丸紅では、取扱商品の低炭素化KPIは目標進捗として現れない; 大型火力を新たに連結する商社では比が1桁低下する ／ 反証条件：豊田通商の目標がカテゴリ1・11を含むのに2027年度統合報告書まで取扱商品KPIが一切示されない、または同業でカテゴリ1・11を目標外とする会社が取扱商品の低炭素KPIを目標進捗として示す場合に棄却。
  - 改訂理由：同一基準の比較（V-TRG-E-008、RUN-TRG-E-01）で、128倍は4社の範囲（約76〜128倍、マーケット基準では最大151倍）の上端にすぎず、住友商事は大型火力を連結するため約5倍（下限）と1桁異なった。旧版の反証条件（比が数倍〜数十倍）は比の大きさを機構の証拠と取り違えており、他社に移すと双日・丸紅で即座に発動してしまう設計だった。比の大きさと意思決定経路を切り離した。
- **H-TRG-E-09** v1 状態=registered 置換元=- 作成=XFER-equipment-TRG-W2 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU
  - 主張：【クラスタ仮説：運転責任所在＝性能指標の開示所在】総合商社グループでは、施設の物理性能指標（冷却方式・PUE・エネルギー原単位・冷媒）は、その施設の設備運転責任を持つ法人の開示にのみ現れ、商社本体の開示では資本（のれん・投資額）、電力量・電源属性、算定境界区分（Scope1・2/Cat13・14・15）へ変換される。本体の研究開発欄は「特記事項なし」で、技術判断は運転法人・提携先に置かれる。
  - 予測：5社の今後のDC・地域冷暖房・熱供給案件で、PUE・冷却方式・供給熱量が開示されるのは運転法人の資料（または運転法人を引用した本体資料）に限られる; 本体が運転責任を持たない案件の本体リリースは、MW・再エネ比率・投資額・パートナー名を記載し、冷却・熱性能を記載しない; 運転責任が本体の連結子会社にある場合でも、本体の有報・統合報告書には子会社の性能指標は数値として現れない ／ 反証条件：本体が運転責任を持たない施設について、本体が自らPUE・熱性能を目標や経営指標として開示する事例、または運転法人が性能指標を持たないまま性能で価値を訴求する事例が、5社のうち2社以上で確認された場合に棄却。
- **H-TRG-E-10** v1 状態=registered 置換元=- 作成=XFER-equipment-TRG-W2 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU
  - 主張：【クラスタ等価構造モデル：排出の段差】総合商社のScope1+2の年度変化は ΔE ≒ Σ(連結燃焼資産の出入り・稼働開始/停止) ＋ 算定定義の変更項 ＋ 運用効率項 で表され、前2項が支配的で、建物設備を含む運用効率項は年1〜2%程度以下にとどまる。本体（単体）の建物運用はScope1+2の0.2%未満である。
  - 予測：5社で今後3年間に生じるScope1+2の±5%超の年度変化の大半（3分の2以上）は、資産イベントまたは算定定義の変更が同年度に開示される; 単体/本社のScope1+2はいずれの社でもグループの0.2%未満のまま; 運用効率のみで年5%超の削減を同一境界で示す開示は出ない ／ 反証条件：±5%超の年度変化の過半が資産イベント・定義変更のいずれも伴わずに起きる、または同一境界の運用効率改善が年5%超の削減を説明すると定量開示される場合に棄却。
- **H-TRG-E-11** v1 状態=registered 置換元=- 作成=XFER-equipment-TRG-W2 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU
  - 主張：【クラスタ仮説：建物設備排出の境界外化】総合商社グループでは、建物設備（空調・冷凍冷蔵・照明）を起源とする運用排出の所在が算定境界の選択で決まる：直営・連結施設はScope2（住友商事の店舗・倉庫、伊藤忠の国内グループ会社）、加盟店舗はScope3カテゴリ14（伊藤忠）、賃貸先のテナント消費はカテゴリ13または算定外となり、本社建物（0.1%台）だけを見ると建物設備の比重を2桁過小評価する。
  - 予測：小売・店舗網を連結する商社では建物設備起因の電力がScope2の主要部分になる（住友商事・伊藤忠）; 加盟店モデルを持つ商社ではカテゴリ14が本社建物の100倍以上になる; 小売・店舗網を持たない商社（丸紅はCat14該当なし、双日はCat14該当なし）ではこの構造は現れない ／ 反証条件：店舗網を持つ社でScope2の主因が店舗・倉庫以外（例：製造の動力）と開示される、または加盟店の建物設備エネルギーがScope1+2に含まれると開示される場合に棄却。
- **H-XE-01** v1 状態=registered 置換元=- 作成=XFER-equipment-CROSS-W4 企業=TEPCO,KEPCO,CHUBU,JPOWER,SOJITZ,MARUBENI,KANEMATSU,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,MISI,TOBU_REAL_ESTATE,MEC,MJD,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SHINRYO,SANKI,KANDENKO,EXEO
  - 主張：【層横断・知識所在】設備（空調・熱）の技術知識が法人本体の名義に現れるかは、業種や需要側事業の有無ではなく、その法人本体が設計・施工・運転（技術判断）の役割を担うかで決まる。資本保有体（総合商社本体、デベロッパー本体、持株会社）では技術成果は設計・施工・運転子会社の名義に現れる。
  - 予測：クラスタ外の資本保有型デベロッパー・商社の本体所属の空調論文は、同グループの設計・熱供給・設備子会社より少ない; 本体が設計・運転を内製するデベロッパー（森ビル型）では本体所属の論文・特許が専門子会社と同等以上; 需要側事業を新設しても本体の役割が資本保有にとどまる場合、本体所属の設備研究は増えない ／ 反証条件：資本保有型の本体が設計・運転子会社を持ちながら自ら設備研究を継続的に発表する例が複数、または技術者・運転者型の本体（電力・ガス・総合建設）で設備研究が途絶し子会社のみに移る例が複数見つかる場合。
- **H-XE-03** v1 状態=registered 置換元=- 作成=XFER-equipment-CROSS-W4 企業=TEPCO,KEPCO,CHUBU,JPOWER,SOJITZ,MARUBENI,KANEMATSU,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,MISI,TOBU_REAL_ESTATE,MEC,MJD,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SHINRYO,SANKI,KANDENKO,EXEO
  - 主張：【層横断・運用炭素の会計回路】建物設備の運用排出は算定境界で所在が決まり（自社Scope1+2／Scope3カテゴリ11・13・14）、自社Scope1+2の変化は ΔE ≒ 資産イベント＋算定定義変更＋電力調達属性＋運用効率 で、運用効率項は年数%以下にとどまる。カテゴリ11の変動様式は業種ではなく算定アルゴリズム（竣工コホート×供用年数／金額原単位／自社原単位連動）で決まる。
  - 予測：どのクラスタでも年5%超のScope1+2変化の大半に、資産イベント・定義変更・調達属性変更のいずれかが同年度に開示される; 竣工コホート型のカテゴリ11は売上の5倍以上変動し、金額原単位型は売上並み以下; 建築物LCA制度化後、カテゴリ11の算定アルゴリズムが収斂すると社間の変動様式差が縮小する ／ 反証条件：同一境界・同一係数で運用効率のみによる年5%超の削減が複数社で定量開示される、または同じアルゴリズムのカテゴリ11で変動様式が大きく異なる場合。
- **H-MARUBENI-ER-002** v2 状態=registered 置換元=H-TRG-E-10 作成=MARUBENI-equipment-W5 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU
  - 主張：【クラスタ等価構造モデル：排出の段差（改訂）】総合商社のScope1+2の年度変化は ΔE ≒ 資産・境界イベント（連結燃焼資産の出入り、連結範囲規則）＋算定定義の変更（係数基準・GWP）＋電力調達属性（再エネ契約・証書と暗黙係数）＋保持資産の活動量（燃料熱量）＋運用効率 で表される。建物設備（本社・事務所の空調、冷凍空調の冷媒）を含む運用効率項はグループの年1〜2%以下である。本社建物の比重は算定基準で1桁変わり、マーケット基準では0.2%未満、ロケーション基準・自治体制度基準では1%未満である。
  - 予測：5社で年5%超のScope1+2変化の3分の2以上に、資産・境界イベント、定義変更、調達属性変更、または同符号の燃料活動量変化のいずれかが同年度に対応する; 建物設備起因の運用効率のみで年5%超の削減を同一境界で示す開示は出ない; 本社建物の排出比重はマーケット基準で0.2%未満、ロケーション基準・自治体制度基準で1%未満 ／ 反証条件：年5%超の変化の過半が上記5項のいずれとも対応しない、同一境界・同一係数で建物設備の運用効率のみによる年5%超の削減が定量開示される、または本社比重がロケーション基準で1%を超える社が2社以上ある場合に棄却。
  - 改訂理由：K-XE-010（三菱地所FY2025のScope2−79%が調達属性で生じた）を丸紅のデータで再検討した結果（V-MARUBENI-ER-006）、丸紅でもScope2の4年変化は係数項が支配的で、調達属性項（暗黙係数を含む）が必要だった。さらに丸紅の唯一の5%超変化（FY2025 −9.9%）は同年度の定義変更・特定済み資産イベントを伴わず燃料活動量の減少として現れ、『保持資産の活動量』項を分離しないと分類できない。本社比重は東京都計画書の基準値で約0.7〜0.8%（ロケーション相当）となり旧版の『0.2%未満』は基準を明示しないと成立しないため、基準別の閾値に改めた。
- **H-TOYOTA_TSUSHO-ER-01** v2 状態=registered 置換元=H-TOYOTA_TSUSHO-E-03 作成=TOYOTA_TSUSHO-equipment-W5 企業=TOYOTA_TSUSHO
  - 主張：豊田通商のデータセンター案件で公表される主変数は、時期（着工前か稼働後か）ではなく、案件の価値源泉（電力供給・電源属性か、省エネ技術か）と、技術・運転を担う法人（宗谷DCのユーラス、ラオスDCのIIJ）で決まる。豊田通商名義の資料に空調・熱性能が現れるのは技術保有者との連名で性能をその技術に帰属させる場合に限られ、PUE等の運転実績値は豊田通商本体の法定開示・統合報告書には現れない。
  - 予測：宗谷グリーンデータセンターIの稼働（2027年度予定）前後に冷却方式・PUEが公表される場合、ユーラス等の技術・運転法人の名義または連名資料で、設計値・目標値として現れる; FY2026・FY2027の豊田通商有報・統合報告書に宗谷DCのPUE実績値は現れず、受電容量・再エネ比率・稼働開始等の電力・事業変数で記述される; 豊田通商が今後、省エネ技術を価値源泉とする施設案件（JCM・補助事業等）を公表する場合、空調・熱性能は技術保有者に帰属する省エネ率として連名資料に現れる ／ 反証条件：豊田通商が単独名義の有報・統合報告書で宗谷DCのPUEや冷却性能を自社KPIとして開示する場合、または省エネ技術を価値源泉とする連名案件で性能が一切記載されない場合に棄却。
  - 改訂理由：反例K-TRG-E-004（さくら石狩、開所時にPUE）・K-TRG-E-005（SCSK、開設前にPUE目標）に加え、形成時に未使用だった豊田通商自身のラオス省エネDC（2015〜2018、連名リリースで間接外気冷却と約40%省エネを記載、C-TOYOTA_TSUSHO-ER-005）を確認した（V-TOYOTA_TSUSHO-ER-001・002）。旧版の「熱環境の公表は稼働段階以降」という時間仮説は他社でも自社史でも支持されず、宗谷で電力が前面に出たのは価値源泉と技術法人の違いによると解釈を改めた。
- **H-TOYOTA_TSUSHO-ER-02** v2 状態=registered 置換元=H-TRG-E-10 作成=TOYOTA_TSUSHO-equipment-W5 企業=TOYOTA_TSUSHO
  - 主張：【H-TRG-E-10の豊田通商適用版】豊田通商のScope1+2の変化は ΔE ≒ 連結燃焼資産の出入り＋算定定義の変更＋電力調達属性（再エネメニュー・証書・自家発）＋運用効率 で表され、2030年の半減計画（2025年の約78万t→約40万t）では、調達属性項が最大の削減項となり、建物・工場設備の運用効率項は削減量の2割未満にとどまる。
  - 予測：FY2028までにScope2のマーケット基準/ロケーション基準の比がFY2025の0.65から0.5未満へ下がり、その間ロケーション基準Scope2の減少は10%未満にとどまる; Scope1+2の年5%超の変化には、同年度に資産イベント・定義変更・調達属性変更（RE100手段、証書購入等）のいずれかが開示される; 運用効率のみで年5%超の削減を同一境界で示す開示は出ない ／ 反証条件：ロケーション基準Scope2がマーケット基準と同程度以上の率で減少する（物理的消費の削減が主因になる）、または同一境界の運用効率改善が2025→2030年削減量の2割以上を説明すると定量開示される場合に棄却。
  - 改訂理由：反例K-XE-010（三菱地所Scope2−79%が調達属性の切替）を豊田通商のデータで再検証した結果（V-TOYOTA_TSUSHO-ER-004）、FY2025時点でマーケット基準とロケーション基準の差がScope1+2の15.3%あり、2019→2025年のScope1+2はほぼ横ばい（約80万→約78万t）、2030年半減の手段としてRE100（再エネメニュー・非化石証書等）が掲げられた。旧版の「前2項（資産イベント・定義変更）が支配的」は豊田通商の計画上の削減経路を説明しないため、調達属性項を独立項として加え、豊田通商に適用範囲を限った。クラスタ全体の改訂は統括判断に委ねる。
- **H-SUMITOMO_CORP-ER-003** v2 状態=registered 置換元=H-TRG-E-10 作成=SUMITOMO_CORP-equipment-W5 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU
  - 主張：【クラスタ等価構造モデル：排出の段差 v2】総合商社のScope1+2の年度変化は ΔE ≒ 資産イベント（連結燃焼資産の出入り・稼働開始/停止）＋ 算定定義変更（集計範囲・閾値・エネルギー管理権原による再分類を含む）＋ 電力調達属性（係数基準・再エネ証書/契約）＋ 運用効率 で表す。調達属性項の大きさは Scope2比率 s2（=Scope2/(Scope1+2)）× 係数の相対変化 で上限づけられ、s2が小さい（概ね0.2未満）燃焼資産型の商社では前2項が±5%超の変化を支配し、s2が大きい場合（不動産・小売型）は調達属性項が支配し得る。建物設備を含む運用効率項はグループ合計では識別できない大きさ（年1〜2%程度以下）にとどまる。
  - 予測：s2<0.2の総合商社では、今後3年間のScope1+2の±5%超の年度変化の3分の2以上に、資産イベントまたは算定定義変更が同年度に開示される; Scope2単独の±10%超の変化の過半には、調達属性（係数基準変更・再エネ調達）、算定定義変更、資産イベントのいずれかが同年度に開示される; 運用効率のみで同一境界のScope1+2を年5%超削減したとする定量開示は出ない ／ 反証条件：s2<0.2の商社で±5%超のScope1+2変化の過半が資産イベント・定義変更を伴わずに起きる、s2<0.2の商社で調達属性の切替だけでScope1+2が5%超変化したと開示される、または同一境界の運用効率で年5%超の削減が定量開示される場合に棄却。
  - 改訂理由：反例K-XE-010（三菱地所のScope2−79%が調達属性で生じた）を受けた発見元再検証V-SUMITOMO_CORP-ER-002で、分解式に調達属性項が欠けていることを認め追加した。住友商事の系列（s2=6.7%）では調達属性項はScope1+2の5%超の変化を説明できず前2項優位は維持されるため、『前2項が支配的』を s2 の条件付き命題に改めた。2025年度のデータセンター電力のカテゴリ13への再分類（エネルギー管理権原基準）を定義変更項に明示した。旧版の予測2『本体建物運用は0.2%未満』は住友商事の単体データが無く未検定のため削除した。
- **H-ITOCHU-ER-001** v2 状態=registered 置換元=H-TRG-E-10 作成=ITOCHU-equipment-W5 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU
  - 主張：【クラスタ等価構造モデル：排出の段差（改訂）】総合商社のScope1+2の年度変化は ΔE ≒ 資産イベント項（連結燃焼資産の出入り・稼働開始/停止）＋ 算定定義・境界項（集計対象社数・GWP・推計値・算定規則）＋ 排出係数・調達属性項（系統係数の年次更新、調整後係数に反映される証書・契約）＋ 運用効率項 で表され、±5%超の段差は前3項のいずれかの開示事象を伴い、運用効率項（建物設備を含む）は単独で年5%超の変化を説明しない。Scope2については複数年で係数・属性項が量（電力使用量）の項と同程度以上になりうる。本社建物の比率は算定定義の切替で桁が変わるため、0.1%台という値は算定規則に条件づけて読む。
  - 予測：5社で今後3年間に生じるScope1+2の±5%超の年度変化の3分の2以上に、資産イベント・算定定義/境界の変更・排出係数/調達属性の変更のいずれかが同年度に開示される; 伊藤忠グループで電力使用量の変化が±2%以内の年度は、Scope2の変化の半分以上が見かけの係数（Scope2÷電力使用量）の変化で説明される; 単体/本社のScope1+2比は、算定規則が変わらない限り各社でグループの0.2%未満にとどまり、規則の切替年度にのみ段差が生じる ／ 反証条件：±5%超の年度変化の過半が前3項のいずれの開示事象も伴わずに起きる、または同一境界・同一係数の運用効率改善が年5%超の削減を説明すると定量開示される場合に棄却。
  - 改訂理由：K-XE-010（三菱地所・丸紅で調達属性の切替がScope1+2の段差を生む）を受けた発見元再検証（V-ITOCHU-ER-003、RUN-ITOCHU-ER-01）で、伊藤忠では2回の±5%超の段差がいずれも資産イベント（2022年度の子会社除外・事業所売却）または算定境界・係数（2025年度の対象社数拡大・推計値・係数更新）と同年度だった一方、2021→2025年度のScope2では係数・属性項（−107.5千t）が量の項（+90.5千t）を上回り、本社比率は2023年度の算定方法切替で0.34%→0.12%に下がった。旧版の3項分解では係数・調達属性を独立に扱えず、本社0.2%未満の予
- **H-SOJITZ-ER-01** v2 状態=registered 置換元=H-TRG-E-10 作成=SOJITZ-equipment-W5 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU
  - 主張：【クラスタ等価構造モデル：排出の段差（改訂）】総合商社のScope1+2の年度変化は ΔE ≒ Σ(連結燃焼資産の出入り・稼働開始/停止) ＋ 算定定義の変更項 ＋ 電力調達属性項（証書・契約・係数基準） ＋ 運用効率項 で表す。Scope2比率が低く燃焼資産を連結する社・年度（双日：Scope2はScope1+2の約3分の1以下、属性項は0.4〜2.8%）では前2項が±5%超の変化の大半を説明するが、Scope2比率が高い社や本社単体では属性項が単独で支配しうる（双日単体マーケット基準−97%）。建物設備を含む運用効率項は、同一境界で年5%超の削減として識別できる大きさでは現れない。本体（単体）の建物運用はScope1+2の0.2%未満である。
  - 予測：5社で今後3年間に生じるScope1+2の±5%超の年度変化の3分の2以上は、資産イベント・算定定義の変更・調達属性の変更のいずれかが同年度に開示される; 調達属性項（ロケーション−マーケット差の年度変化）がScope1+2の5%を超えるのは、Scope2比率が30%以上の社・年度、または本社単体に限られる; 双日では属性項がScope1+2の3%未満にとどまり、±5%超の年度変化は資産イベントか定義変更の開示を伴う; 単体/本社のScope1+2はいずれの社でもグループの0.2%未満のまま ／ 反証条件：±5%超の年度変化の過半が3項（資産・定義・属性）のいずれの開示も伴わずに起きる、またはScope2比率30%未満の社・年度で属性項が単独で±5%超の変化を説明する、または同一境界の運用効率改善が年5%超の削減を説明すると定量開示される場合に棄却。
  - 改訂理由：K-XE-010（三菱地所FY2025のScope2−79%、丸紅のScope2減少の68%が属性要因、V-XE-019）を受けた発見元再検証（V-SOJITZ-ER-003、RUN-SOJITZ-ER-01）。双日連結では属性項が0.4〜2.8%で旧版の「前2項が支配的」は成立したが、双日単体では証書使用でマーケット基準が−97%となり、属性項は独立の項として必要だった。支配項をScope2比率で条件づけ、閾値を設け直した。

## 検証（66）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|
| V-TRG-E-007 | H-TOYOTA_TSUSHO-E-01 | supports | True | 2026-01公表（2027年稼働予定） | XFER-equipment-TRG-W2 (opus/high) | 未使用の宗谷DC公表資料（2026年1月、役割分担表・工程表）で、設備（空調・建屋・電力設備）の設計・施工・運転責任の所在を確認（プロセストレーシング）。 | 判定：登録（原文のまま）。宗谷DCでは空調設備工事・建屋・電力設備がユーラスエナジー（連結子会社）、豊田通商本体は営業とコンテナ型DC/IT設備の運営と明記され、建築設備に近い工事責任は子会社に置かれた。本体が空調・熱供給を継続事業として開示する反証条件は見つからない。 |  |
| V-TRG-E-008 | H-TOYOTA_TSUSHO-E-02 | mixed | True | FY2024〜FY2025（5社横断） | XFER-equipment-TRG-W2 (opus/high) | 競合仮説「商社全体でScope3比は同程度で固有性なし」を、5社の同一基準比較（最新年度、ロケーション/マーケット両基準、RUN-TRG-E-01）で検定。目標境界（住友商事・丸紅）を確認し、取扱商品経由の意思決定経路が他社でも成り立つかを点検。 | 判定：改訂（H-TRG-E-07へ）。比は双日76、丸紅79、伊藤忠92、豊田通商128（マーケット基準151）で同じ桁、住友商事は大型火力の連結で約5倍（下限）。比の大きさは会計境界の産物で、豊田通商固有の構造を示さない（競合仮説を支持）。旧版の反証条件は「比が数倍〜数十倍」で、他社に移すと双日・丸紅で発動してしまい、機構の検定になっていない。住友商事・丸紅は目標からカテゴリ1・11を除外しており、取扱商品経由の意思決定経路はクラスタ共通ではない。豊田通商の低炭素材KPI（予測1）は未確認。 | K-TRG-E-008 |
| V-TRG-E-009 | H-TOYOTA_TSUSHO-E-03 | supports | True | 2026-01（豊田通商）、2011・2014（他社子会社） | XFER-equipment-TRG-W2 (opus/high) | 予測1（稼働前のリリースで電力・再エネ・顧客誘致が先に出てPUE・冷却方式・排熱は出ない）を、形成に未使用の2026年1月のリリース・概要PDFで判定。時間仮説の一般性を同クラスタの他DC（さくらインターネット石狩、SCSK netXDC）で点検。 | 判定：登録（原文のまま、豊田通商について）。着工前の公表資料は電力（自営線・生グリーン電力・3MW）とサービス形態を記載し、冷却方式・PUE・排熱は0件で、工程表の「空調設備工事」はユーラス担当として現れるのみ。豊田通商については予測どおり。ただし「熱環境の公表は稼働段階以降」という時間仮説は、同クラスタの運転主体子会社（石狩：開所時にPUE、netXDC：開設前にPUE目標）では成り立たず、時期ではなく運転責任の所在（H-TRG-E-09）で説明すべき可能性がある。 | K-TRG-E-004,K-TRG-E-005 |
| V-TRG-E-010 | H-TOYOTA_TSUSHO-E-04 | inconclusive | False | 2026-12時点（転用先） | XFER-equipment-TRG-W2 (opus/high) | 本体の採用ページ・求人は今回も未取得（W1ブロッカー継続）。代わりに同クラスタの持分会社（伊藤忠・中設エンジ）で、設備施工職能が本体外に局在する構造が再現されるかを点検（転用、X-TRG-E-014）。 | 判定：登録（原文のまま）。豊田通商自身の新データはなく、予測は未判定。転用先の伊藤忠では、設備・建築工事の設計施工職能が50%持分会社（従業員320人、元請9割）に置かれ、本体の設備資格開示はない。構造の類似は仮説の適用範囲を示すが、豊田通商での独立証拠にはならない（仮説移植は独立証拠としない）。 |  |
| V-TRG-E-019 | H-SOJITZ-E-01 | supports | False | 2017〜2026 | XFER-equipment-TRG-W2 (opus/high) | 転用（双日→豊田通商）：省エネ・設備事業の子会社局在と本体R&Dの不変を確認。 | 豊田通商でもコージェネ・省エネ設備の設計施工はエネ・ビジョン（56.5%、2017年時点）、DCの空調設備工事はユーラス（子会社）に置かれ、本体R&Dは特記事項なし。のれんとしての取込ではなく設立・出資による。 |  |
| V-TRG-E-024 | H-TOYOTA_TSUSHO-E-03 | contradicts | True | 2011 | XFER-equipment-TRG-W2 (opus/high) | 転用（豊田通商→双日）：DCの事業価値の中心が電力で、熱環境は稼働段階まで公表されないか。 | 双日が親会社だった施設運営子会社の石狩DC（2011年）は、外気冷房・PUE1.11・空調コスト約4割減を開所時の中心メッセージとした。熱環境は電力より前面に出ており、転用は反証された。差分：運営主体が自らDC設備を運転する事業会社であり、豊田通商の宗谷DC（建屋・空調はユーラス、電力直結が差別化）とは条件が異なる。 |  |
| V-TRG-E-025 | H-TOYOTA_TSUSHO-E-03 | contradicts | True | 2014 | XFER-equipment-TRG-W2 (opus/high) | 転用（豊田通商→住友商事）：稼働前の公表で冷却・PUEが出ないか。 | 住友商事の連結子会社SCSKはnetXDC千葉第2の開設前（2014年12月）に外気冷却とPUE目標1.3を公表しており、「熱環境の公表は稼働段階以降」は成り立たない。 |  |
| V-TRG-E-026 | H-TOYOTA_TSUSHO-E-03 | supports | False | 2022〜2024 | XFER-equipment-TRG-W2 (opus/high) | 転用（豊田通商→丸紅）：DC案件の公表変数が電力中心か。 | 丸紅のDC関連公表（丸の内DA 2022、Yondr 2024）は再エネ電力・証書が主題で、冷却・PUEの記載はない。転用は支持されるが、丸紅は両案件で運転主体ではない。 |  |
| V-TRG-E-027 | H-TOYOTA_TSUSHO-E-02 | mixed | True | FY2024〜FY2025 | XFER-equipment-TRG-W2 (opus/high) | 転用（豊田通商→伊藤忠・住友商事）：Scope3がScope1+2の約128倍で、意思決定の実効経路が取扱商品・投融資審査にあるか。 | 伊藤忠は約92倍で同じ桁、Scope1/2/3＋化石権益の総合目標（174百万t）を持ち、取扱商品を含む経路は形式上成立。住友商事は大型火力の連結で比が約5倍（下限）と構造が異なり、目標からカテゴリ1・11を除外しているため取扱商品経由の経路は目標上存在しない（not_applicable）。 |  |
| V-TRG-E-030 | H-TOYOTA_TSUSHO-E-04 | supports | False | 2017〜2026 | XFER-equipment-TRG-W2 (opus/high) | 転用（豊田通商→伊藤忠）：設備施工職能がグループ内の小規模会社に集約され本体と分離しているか。 | 伊藤忠では設備・建築工事の設計施工職能が50%持分会社の中設エンジ（320人、元請9割）に置かれ、本体の設備資格は開示されない。構造は類似。差分：豊田通商のエネ・ビジョンは過半出資子会社（32人規模、2017年）、中設エンジは名鉄との50%合弁で規模が10倍。 |  |
| V-XE-018 | H-TRG-E-09 | supports | True | 2015〜2025 | XFER-equipment-CROSS-W4 (opus/high) | 運転責任＝性能指標の開示所在を、J-STAGE所属（本体と運転法人）で別媒体検定し、不動産・電力に転用 | 総合商社5社本体の空調研究は0〜1件（有報以外の媒体でも本体に技術成果なし）。不動産では運転法人の丸の内熱供給12件に対し三菱地所本体は最大5件、電力では熱源の保有・運転を担うKenes等の事業実装層と本体研究層が併存。運転責任を持つ法人に性能の記録が現れるという型は不動産・電力でも整合。 |  |
| V-XE-019 | H-TRG-E-10 | mixed | True | FY2019〜FY2025 | XFER-equipment-CROSS-W4 (opus/high) | ΔE≒資産イベント＋定義変更＋運用効率 を不動産・専門商社に転用（RUN-XE-03） | 三菱地所のFY2025のScope2−79%は資産イベント・定義変更ではなく電力調達属性（再エネ証書・契約）の切替で生じ、丸紅でもScope2減少の68%が属性要因。分解式には「調達属性項」が別に必要で、それを欠くと前2項が支配的とはいえない。兼松は数%規模の変動で3項いずれとも識別困難。 | K-XE-010 |
| V-XE-020 | H-TRG-E-11 | supports | True | FY2023〜FY2025 | XFER-equipment-CROSS-W4 (opus/high) | 建物設備排出の境界外化を不動産・総合建設・通信工事に転用 | 三菱地所FY2025はカテゴリ11 405,802t がScope1+2 124,635t の3.3倍、鹿島カテゴリ11 8.3百万t がScope1+2 0.43百万t の約19倍、エクシオはScope3の72%がカテゴリ11、関電工単体はScope3が97%。建物の空調・設備の運用排出が自社Scope1+2の外（カテゴリ11/13/14）に置かれる構造は建物に関わる全クラスタで成立。 |  |
| V-MISI-ER-010 | H-XE-01 | supports | True | 2023〜2026 | MISI-equipment-W5 (opus/high) | MISIへの適用：本体の役割と本体名義の知識成果の対応を、RUN-XE-02とは別の索引（CiNii）と、本体名義で公表された算定支援事業の記述で点検 | MISIは本体が設計・施工・運転を担わず（流通・加工・算定支援）、RUN-XE-02で本体名義の空調論文は0件（C-XE-015）、別索引のCiNii検索でもSHASE/AIJ等の技術論文は一致しなかった（C-MISI-E2-017、索引メタデータのみの確認で未確認扱い）。一方、本体名義で外部に現れる知識成果は、本体が実際に担う算定支援の役割（MIeCO2、CFP/EPD支援、建設業向けデータ収集の仕組み）に対応している（C-MISI-E2-011、C-MISI-ER-006）。『本体名義の知識成果は本体の役割で決まる』という関係とMISIの観測は整合する。ただしMISIは設備子会社を持つ資本 |  |
| V-MISI-ER-011 | H-XE-03 | inconclusive | True | FY2020〜FY2025 | MISI-equipment-W5 (opus/high) | MISIへの適用：Scope1+2の年変化と開示された要因、Scope3カテゴリ11の算定状況による予測1・2の点検 | 予測1（年5%超のScope1+2変化には資産イベント・定義変更・調達属性変更が同年度に開示される）は、MISIの観測年（FY2024→FY2025）が+2.7%で5%未満のため適用できない（C-MISI-ER-010）。内訳ではScope1が+15.2%、Scope2が-3.5%で、構成変化の理由は非開示。基準年比-26.3%（5年間）の期間には、算定範囲の拡大（81社→99社、C-TRS-E-017）、加工拠点の太陽光・倉庫の非化石証書付電力（C-TRS-E-016）、本社移転とグリーン電力（C-MISI-E2-007）が開示され、分解式の項（資産イベント・調達属性）と整合するが、年次系列 |  |
| V-MARUBENI-ER-006 | H-TRG-E-10 | mixed | True | FY2021〜FY2025 | MARUBENI-equipment-W5 (opus/high) | origin re-validation after counterexample K-XE-010：三菱地所のScope2−79%（調達属性）という反例を、丸紅の5か年データ（中間年度を含む）と東京本社の計画書基準値で再検討（RUN-MARUBENI-ER-01）。 | 丸紅のScope1+2の年5%超の変化はFY2024→25（−9.9%）の1回で、同年度に定義変更はなく（定義変更はFY2023→24に集中、その年は−4.2%）、特定済みの資産イベントもなく、燃料活動量の減少（−11.4%）として現れた。旧版の2項（資産イベント・定義変更）ではこの変化を分類できない。Scope2の4年変化は係数（暗黙係数−21%）が支配し、調達属性項が必要という反例の指摘は丸紅でも成立（ただし丸紅では再エネ比率ではなく係数側）。予測2（本体建物運用は0.2%未満）は、東京本社の計画基準値8,111tがグループScope1+2の約0.7〜0.8%に当たり、マーケット基準以外で | K-XE-010 |
| V-MARUBENI-ER-007 | H-XE-03 | inconclusive | True | FY2021〜FY2025 | MARUBENI-equipment-W5 (opus/high) | 丸紅の5か年データで予測1（年5%超のScope1+2変化の大半に資産イベント・定義変更・調達属性変更が同年度に開示される）を判定。予測2（Cat11の変動様式）は丸紅のCat11が化石燃料等で建物の算定アルゴリズムに当たらないため対象外。 | 丸紅で年5%超のScope1+2変化はFY2024→25の1件のみで、同年度に定義変更・調達属性変更（再エネ比率は22→20%と逆方向）はなく、資産イベントは特定できない（燃料活動量−11.4%）。1件中0件が説明されるが標本1で、予測の『大半』は判定できない。サブ系列ではScope2のFY2023→24（−15.8%）が係数基準の変更と同年度で一致し、調達属性・定義の項の必要性は支持。運用効率のみで年5%超の削減を示す開示はなく反証条件は発動しない。 |  |
| V-MARUBENI-ER-008 | H-XE-01 | inconclusive | True | 1955〜2026 | MARUBENI-equipment-W5 (opus/high) | 丸紅について、作成者が用いた2015〜2025年の件数照会（S-XE-001）と異なる全期間のJ-STAGE所属検索（S-MARUBENI-ER-004）と、運転・開発主体側の開示（Yondr、MDA）で、本体の名義に設備技術成果が現れるかを点検。 | 丸紅本体の有報の研究開発欄は記載なし、気候関連研究開発費は年1千万円前後で、設備研究組織は確認できない（既存証拠）。DCの冷却・PUEの判断はYondr（Energy and Sustainability専門家、Development Team）とMDAの名義で現れ、M1の型と整合。一方、J-STAGE所属検索は1970〜90年代の空気調和・衛生工学会の記録を含む可能性を示すが、所属未照合のため未確認であり、『資本保有体の本体には設備研究が現れない』を全期間について確定できない。 |  |
| V-TOYOTA_TSUSHO-ER-001 | H-TOYOTA_TSUSHO-E-03 | contradicts | True | 2015〜2017（ラオス）、2026（宗谷） | TOYOTA_TSUSHO-equipment-W5 (opus/high) | origin re-validation after counterexample K-TRG-E-004：さくらインターネット石狩DC（双日が親会社、開所時にPUE1.11・外気冷房を中心に公表）を受け、豊田通商自身の形成時未使用データ（第95期有報のラオスDC実証記載、2017年連名リリース、N | 判定：改訂（H-TOYOTA_TSUSHO-ER-01へ）。宗谷DC単体では予測どおり電力・サービス形態のみ（V-TRG-E-009）。しかし豊田通商自身が2015〜2018年にラオスで実施した省エネDC実証では、連名リリースが間接外気冷却の空調一体型コンテナと一般DC比約40%の省エネ見込みを主題とした（C-TOYOTA_TSUSHO-ER-005）。熱・空調性能が前面に出るかは企業の性質や時期でなく、案件の価値源泉と技術保有者に依存し、石狩DCの反例と同じ型に入る。旧版の一般化（豊田通商のDCでは熱環境は電力に従属）は成り立たない。 | K-TRG-E-004 |
| V-TOYOTA_TSUSHO-ER-002 | H-TOYOTA_TSUSHO-E-03 | contradicts | True | 2014（SCSK）、2015〜2017（ラオス）、2026 | TOYOTA_TSUSHO-equipment-W5 (opus/high) | origin re-validation after counterexample K-TRG-E-005：SCSK netXDC千葉第2（開設前にPUE目標1.3）を受け、旧版の時間仮説（熱環境の公表は顧客誘致・稼働段階以降）を、豊田通商の宗谷DC（着工前資料）とラオスDC（実証期間中の連名資料） | 判定：改訂（H-TOYOTA_TSUSHO-ER-01へ）。時間仮説は、他社の連結子会社（開設前にPUE目標）で反証され、豊田通商内でも公表時期と熱情報の有無は対応しない（ラオスは事業開始段階から省エネ性が事業目的そのもの、宗谷は着工前に電力のみ）。時期ではなく価値源泉・技術法人を説明変数とする版に置き換えた。宗谷DCで稼働前にPUEが出ていないという観測事実自体は維持される。 | K-TRG-E-005 |
| V-TOYOTA_TSUSHO-ER-003 | H-TOYOTA_TSUSHO-E-02 | contradicts | True | 2019〜2026 | TOYOTA_TSUSHO-equipment-W5 (opus/high) | origin re-validation after counterexample K-TRG-E-008：Scope3/Scope1+2比（約128倍）が同業と同じ桁であるという反例を受け、旧版の機構主張（WLC/LCA的意思決定は取扱商品・投融資審査・炭素価格経由）を、形成時未使用の統合報告書2 | 判定：旧版は棄却側（比の大きさは機構の証拠にならない）。改訂版H-TRG-E-07（比と経路の分離）で足り、追加改訂は行わない。新データ：Scope3は約1.5億t（2019）→約1.1億t（2025）と約27%減で、2030年目標（約1.08億t）にほぼ到達しているが、その要因は開示されず、低炭素品取扱いKPIも見当たらない。社内炭素価格（30,000円/t）と脱炭素設備投資助成はScope1+2の自社排出削減を促す制度として記述され、取扱商品経由の経路を制度的に示すのは投融資のCN事前評価（Scope3削減効果の確認）とグリーンスチール原料への出資等の個別投資にとどまる。 | K-TRG-E-008 |
| V-TOYOTA_TSUSHO-ER-004 | H-TRG-E-10 | contradicts | True | 2019〜2030（実績と計画） | TOYOTA_TSUSHO-equipment-W5 (opus/high) | origin re-validation after counterexample K-XE-010：Scope1+2の段差が電力調達属性の切替で生じる反例を受け、豊田通商のFY2025両基準Scope2、2019→2025→2030の推移と計画、RE100の手段記述で、分解式（資産イベント＋定義変 | 判定：改訂（豊田通商適用版H-TOYOTA_TSUSHO-ER-02へ）。FY2025でマーケット基準とロケーション基準のScope2差は135千tでScope1+2の15.3%に達し、属性項は単年でも資産イベントに匹敵しうる大きさを持つ。2019→2025年のScope1+2はほぼ横ばい（約80万→約78万t）で、2030年の半減（約40万t）の手段としてRE100（再エネメニュー・非化石証書等）が明示された。豊田通商の計画上の削減経路は調達属性項を欠く旧版では記述できない。 | K-XE-010 |
| V-TOYOTA_TSUSHO-ER-005 | H-TRG-E-07 | inconclusive | True | 2019〜2026 | TOYOTA_TSUSHO-equipment-W5 (opus/high) | 事前登録の予測1（Scope3目標にカテゴリ1・11が含まれるなら2027年度までに低炭素品取扱いKPIが開示）と反証条件を、SBT認定・RE100リリース、有報FY2025の再読、統合報告書2026章別PDFで判定（作成者未使用データ）。 | 判定：未決（期限前）。目標は「Scope3排出量を27.5%削減」とされ対象カテゴリの限定記載はなく、境界は未確認（FY2025ではカテゴリ1と11が計93.7%を占めるため、両者を除外した目標は総量目標として記述しえないという推論にとどまる）。2026年12月時点で低炭素品取扱いKPIは見当たらず、代わりに削減貢献量（社会の排出削減）の数値ロードマップとグリーンスチール原料企業への出資が示される。期限（2027年度統合報告書）前のため反証条件は未発動。なお2025年時点でScope3が既に目標水準近く（約1.1億t対約1.08億t）まで減っており、取扱商品KPIを示す誘因が弱まる可能性がある |  |
| V-TOYOTA_TSUSHO-ER-006 | H-XE-01 | supports | True | 1980〜2026 | TOYOTA_TSUSHO-equipment-W5 (opus/high) | 予測（資本保有型の本体では設備技術の成果が設計・施工・運転子会社の名義に現れる）を、J-STAGE所属検索（本体・ユーラスエナジー・エネ・ビジョン）で判定。V-XE-018は空調誌に限った件数だったため、本検証は全誌の書誌と、運転子会社の担当技術（風力）への拡張で行った。 | 判定：支持（弱）。空調・建築環境系は本体・子会社とも0件で、この分野では識別力がない。運転子会社ユーラスは自らの運転対象である風力で17件を法人名義で発表し、全額出資の親会社である本体には風力の論文がない。本体47件は燃料（DME・BDF）・水素・金属・LCA等で、本体自身が実証の主体となった領域に偏る。研究開発欄は2016年3月期から一貫して特記事項なし（C-TOYOTA_TSUSHO-ER-001、C-TOYOTA_TSUSHO-E-011）。技術知識は技術判断を担う法人の名義に現れるという型と整合する。 |  |
| V-TOYOTA_TSUSHO-ER-007 | H-XE-03 | inconclusive | True | 2019〜2025 | TOYOTA_TSUSHO-equipment-W5 (opus/high) | 予測（年5%超のScope1+2変化には資産イベント・定義変更・調達属性変更が伴う、運用効率項は年数%以下）を、豊田通商の2019・2025実績、FY2025両基準値、2030計画で点検。 | 判定：未決。端点比較では2019→2025年のScope1+2は約−2.5%（6年）で、LED化・太陽光設置等の運用施策を続けても効率項が年数%以下にとどまるという主張と矛盾しない。属性項がFY2025に15.3%の大きさを持つことは分解式に属性項を含む本仮説と整合する。ただし年度別系列がなく、年5%超の変化とその同年度事象の照合（予測1）は実施できない。カテゴリ11（35,038千t）の算定アルゴリズムも未確認で予測2は判定できない。 |  |
| V-TOYOTA_TSUSHO-ER-008 | H-TRG-E-09 | mixed | True | 2015〜2017 | TOYOTA_TSUSHO-equipment-W5 (opus/high) | 追加検証（任意）：豊田通商の過去案件（ラオス省エネDC、2015〜2018）で、施設の物理性能指標が運転責任法人の開示にのみ現れるかを、豊田通商連名リリースとNEDO事業一覧で判定。 | 判定：混合。豊田通商名義（3社連名）のリリースに冷却方式と省エネ率が現れ、予測3（本体開示に性能指標は数値として現れない）の文言に対する部分的な例外となる。ただし性能は技術保有者IIJの製品・技術に帰属して記述され、PUE値は豊田通商・NEDOの資料に出ない。運転責任ではなく「技術保有者」が性能記述の所在を決める場合があることを示し、本仮説の条件に技術保有者を加える必要がある。 |  |
| V-TOYOTA_TSUSHO-ER-009 | H-TOYOTA_TSUSHO-E-01 | supports | True | FY2015 | TOYOTA_TSUSHO-equipment-W5 (opus/high) | 追加検証（任意）：形成時未使用の約10年前の法定開示（第95期有報）で、設備・環境工学的価値が電力供給側に置かれ建築設備系の技能が子会社に局在するという構造が歴史期間にも成り立つかを判定。 | 判定：支持。FY2015の設備投資1,050億円は主に太陽光発電施設で、国内子会社の主要設備上位はユーラス各社の発電設備。提出会社は共同住宅5棟・賃貸倉庫を保有していたが、空調・熱供給を事業として掲げる記載はなく、研究開発は特記事項なし。省エネ・発電設備の施工はエネ・ビジョン（江津バイオマス）に置かれた。構造は約10年間持続している。 |  |
| V-SUMITOMO_CORP-ER-002 | H-TRG-E-10 | mixed | True | FY2021〜FY2025 | SUMITOMO_CORP-equipment-W5 (opus/high) | origin re-validation after counterexample K-XE-010：住友商事のScope1・2とScope2の5年度系列（W2時点で未使用）、電力使用量・再エネ電力・係数基準の注記で、分解式の4項（資産・定義・調達属性・運用効率）を年度ごとに点検し、調達属性項の上限 | 住友商事ではScope1・2の±5%超の変化3回のうち2回（2023年度＋145.2%＝集計基準変更が同年開示、2024年度＋40.3%＝Van Phong稼働開始）が資産イベント・定義変更で説明され、予測1は住友商事単独では成立。2025年度のScope2比率は6.7%で、調達属性項がScope1・2を5%動かすには係数の約75%変化が必要であり、K-XE-010の機構（不動産会社のScope2−79%）は住友商事の合計値の段差を説明しない。一方、(a)2024年度に国内単体の係数基準が変わり、2025年度に再エネ電力160,221MWh（電力の12.3%）を開示するなど調達属性項は実在し、 | K-XE-010 |
| V-SUMITOMO_CORP-ER-004 | H-XE-01 | supports | True | 1990〜2025 | SUMITOMO_CORP-equipment-W5 (opus/high) | 予測1・3を住友商事グループ内で検定：J-STAGE所属検索を本体と運営会社（北海道地域暖房、エス・シー・ビルサービス、住商ビルマネージメント、SCSK、住友商事マシネックス）および空調関連の政策保有先（東テク）に拡張し（作成者のRUN-XE-02は本体のみ）、ヒットの書誌を読んで誤一致を除いた。 | 本体（資本保有体）の空調関連書誌は誤一致2件を除くと0件。設備の運用・熱供給を担う会社には書誌がある（住商ビルマネージメント2013年1件のエネルギーマネジメント実践、北海道地域暖房1990〜91年3件の廃熱利用・温熱生理）。取引先の東テクは2020〜2024年に7件。予測1（本体＜設計・熱供給・設備子会社）は成立。予測3（需要側事業を新設しても本体の役割が資本保有なら本体研究は増えない）も、ZEB認証9棟を開発した2015〜2025年に本体0件で整合。ただし運営会社の記録も2015年以降は0件で、子会社側も『継続的な研究発表』ではない点に注意（知識は論文ではなく運用実務・資格に置かれている可 |  |
| V-SUMITOMO_CORP-ER-005 | H-XE-03 | supports | True | FY2021〜FY2025 | SUMITOMO_CORP-equipment-W5 (opus/high) | 予測1（年5%超のScope1+2変化の大半に資産・定義・調達属性変更が同年度開示）と主命題（建物設備の運用排出の所在は算定境界で決まる）を、住友商事の2021〜2025年度系列と電力使用量注記で点検。予測2（カテゴリ11の様式）は2年度分で点検可能性を確認。 | 予測1：±5%超の3回のうち2回（2023・2024年度）に定義変更・資産イベントが同年度開示、2022年度は未分類で、『大半』（3分の2）は成立。主命題：2025年度にデータセンター利用者が管理権原を持つ機器の電力（DC冷却・空調を含む建物設備の運用電力）がScope2からScope3カテゴリ13へ移され、建物設備の運用排出の所在が算定境界の規則で決まることを住友商事の一次資料で直接確認した。予測2：住友商事のカテゴリ11は『販売物量×使用シナリオ』型で建物ではなく、2年度（38,015→33,273千t、−12.5%）しかなく変動様式は検定不能。 |  |
| V-SUMITOMO_CORP-ER-008 | H-TRG-E-09 | supports | True | 2014〜2026 | SUMITOMO_CORP-equipment-W5 (opus/high) | 予測3（運転責任が連結子会社にあっても本体の有報・統合報告には子会社の性能指標が数値で現れない）と予測1（PUE・冷却方式・供給熱量の開示は運転法人の資料に限られる）を、住友商事本体のサステナビリティサイト（SCSK DCの記述）と北海道地域暖房（運転法人）の開示で点検。 | 本体サイトはSCSKのDCを『高効率の冷却用空調機器』と定性的に記すのみでPUE等の数値は無く、PUE目標1.3は運転法人SCSK側の公表（報道経由）にある。熱供給では運転法人の北海道地域暖房が140℃高温水・廃熱/RDF熱源・吸収式冷凍機利用を自社サイトで示し、住友商事本体の資料には熱性能の記述が無い。予測1・3と整合。 |  |
| V-SUMITOMO_CORP-ER-009 | H-TRG-E-11 | supports | True | FY2024〜FY2025 | SUMITOMO_CORP-equipment-W5 (opus/high) | 予測1（小売・店舗網を連結する商社では建物設備起因の電力がScope2の主要部分）と主命題（運用排出の所在は算定境界で決まる）を、2025年度ESGデータの注記で点検。 | Scope2は『主に連結子会社の製造・保管設備及び店舗の電力』（C-SUMITOMO_CORP-E-021）で、2025年度注記からデータセンター電力も含まれていたことが分かる。2025年度にDC利用者が管理権原を持つ機器の電力をScope3カテゴリ13へ移したことは、同じ建物設備の電力が算定境界の規則一つでScope2から下流リース資産へ移る実例で、主命題を支持する。予測1は施設種別内訳が無く量的には未確認。 |  |
| V-TOBU_REAL_ESTATE-ER-006 | H-XE-01 | supports | True | J-STAGE発行2000〜2026、開発2022〜2027 | TOBU_REAL_ESTATE-equipment-W5 (opus/high | 予測1（資本保有型の本体所属の空調論文は同グループの設計・熱供給・設備子会社より少ない）と予測3（需要側事業を新設しても本体の役割が資本保有にとどまれば本体所属の設備研究は増えない）を、東武グループ5法人のJ-STAGE所属検索と東武不動産の新規開発の設計・施工体制で判定。 | 予測1は東武グループで支持：資本保有・発注型の東武不動産0件、東武鉄道の空調0件（RUN-XE-02）に対し、熱供給子会社（運転者）計16件。予測3も支持：東武不動産は2020年以降開発を新設し第三弾まで進めたが、設計・施工は外部で本体所属の設備研究は0件。補足：同じ「運転・保守」でも建物管理受託会社（東武ビルマネジメント）は0件で、M1の「技術者・運転者型」は中央熱源プラントの運転・改善判断を担う主体に限って成果が出ると読むのが東武グループの観察と整合する。 |  |
| V-TOBU_REAL_ESTATE-ER-007 | H-XE-03 | mixed | True | FY2022〜FY2025 | TOBU_REAL_ESTATE-equipment-W5 (opus/high | 予測1（年5%超のScope1+2変化の大半に資産イベント・定義変更・調達属性変更のいずれかが同年度に対応する）を、東武グループの保証付き4年系列（マーケット・ロケーション両基準、電気使用量、CO2フリー電力量）で分解。反証条件（同一境界・同一係数での運用効率のみによる年5%超削減の定量開示）を点検 | 年5%超の変化は3回（FY22→23 −6.9%、FY23→24 ＋7.2%、FY24→25 −7.7%）。前2回は電気使用量がほぼ不変（＋3.6%・−0.6%）でマーケット基準とロケーション基準が逆向きに動き、係数・調達属性の項が支配（支持）。FY24→25はScope2が減少の98.8%を占め、うち約3分の1がCO2フリー電力の増加（調達属性、同年度に東武のでんきCO2フリー化を開示）、約3分の2は電気使用量−7.1%で、その原因（資産・事業変動か運用効率か）は開示されず判定不能。反証条件の定量開示は無い。加えて、有報（保証前）と環境データ頁（保証付き）でScope1が約18%異なり、集計 |  |
| V-JPOWER-ER-003 | H-XE-01 | mixed | True | J-STAGE収録全期間 | JPOWER-equipment-W5 (opus/high) | pending validation：電源開発の本体・子会社のJ-STAGE所属件数（領域別語・子会社名、作成者未使用の照会）で予測3と反証条件を照合 | 反証条件（技術者・運転者型の本体で設備研究が途絶し子会社のみに移る例）には当たらない：電源開発の空調研究は本体でも子会社でも乏しく、子会社への移転は見られない（C-JPOWER-ER-003）。本体は技術者・運転者型として自らの運転・建設領域（ダム・ボイラ・ガス化・揚水・石炭灰・脱硫）で多数の成果を本体名義で出しており（C-JPOWER-ER-001）、『技術成果は技術判断を担う法人の名義に現れる』という関係自体は支持される。予測3（需要側事業を新設しても本体の役割が資本保有にとどまれば本体研究は増えない）は、卸供給・VPP参画・オンサイトPPA等のメニュー（C-JPOWER-E-039）の下 | K-JPOWER-ER-001 |
| V-JPOWER-ER-004 | H-XE-03 | mixed | True | FY2023〜FY2025 | JPOWER-equipment-W5 (opus/high) | pending validation：電源開発のFY2023〜FY2025のScope1（国内・海外）・Scope2・Scope3カテゴリ11の年次変化を分解式の各項と照合（作成者未使用の会社データ） | 部分的に支持、部分的に不適合。①定義変更項：FY2025のScope2は揚水動力の全量計上で14→107万tとなり、定義変更が同年度に開示されている（C-JPOWER-E-019）点は予測1と整合。②運用効率項は小さい：石炭1t当たりCO2は2.64〜2.66 t/tで一定、国内原単位0.67〜0.68 kg/kWhで、運用効率による年5%超の削減は観察されない（支持）。③しかしScope1+2の年変化はFY2024 +3.5%、FY2025 -3.7%でいずれも5%未満となり、予測1の対象（年5%超）に当たる合計変化は存在しない。その内部で、国内Scope1のFY2024 +6.4%は石炭使 | K-JPOWER-ER-002 |
| V-KANEMATSU-ER-012 | H-XE-01 | supports | True | 2003〜2026 | KANEMATSU-equipment-W5 (opus/high) | 兼松グループ内の法人別知識所在の点検（本体と子会社のJ-STAGE名義を比較、子会社名義はRUN-XE-02未使用） | 資本保有・取引を担う本体（兼松株式会社）名義ではSHASE・AIJ系の論文が確認できない一方、施工・製造を担う子会社兼松サステック（旧兼松日産農林）は木材保存・地盤工学分野で学会誌論文を持ち、2025年の土木学会論文集論文で所属（木材・住建事業部開発部）を原本で確認した。技術成果が技術判断を担う法人の名義に現れるという機構と整合し、反証条件（資本保有型本体が自ら設備研究を継続発表）は兼松では満たされない。ただし空調・熱に限ると、グループのどの法人にも研究が確認できず、予測1（本体＜設計・設備子会社）は0対0で兼松では識別力がない。機構の支持は空調以外の技術領域による。 |  |
| V-KANEMATSU-ER-013 | H-XE-03 | mixed | True | FY2021〜FY2025 | KANEMATSU-equipment-W5 (opus/high) | 兼松の年次Scope1+2変化の分解（RUN-TRS-E-01の入力を年次差分で再計算、対象会社数の年次系列を追加） | 兼松で年5%超のScope1+2変化はFY2022→FY2023（−6.2%）の1回のみで、その主因はScope2原単位の低下（−1,153t）とScope1の減少（−726t）であり、同年度に資産売却・算定定義変更・再エネ調達切替の開示は見当たらない（対象会社数は+3社で逆方向）。予測1（年5%超変化の大半に資産イベント・定義変更・調達属性変更が同年度開示される）は兼松の1事例では成立しない。原単位低下は電力事業者の排出係数の年次更新（外生）と推定され、分解式に『系統・事業者排出係数（外生）』の項がないことが限界として現れる。一方、運用効率項が小さいという主張とは矛盾せず（Scope1の減少 |  |
| V-CHUBU-ER-008 | H-XE-01 | mixed | True | 2014〜2026 | CHUBU-equipment-W5 (opus/high) | 中部電力の法人別役割（研究・実装・施工）と所属名義の対応を、著者未使用の議事録・過去有報・査読論文で検定 | 法人単位で見ると、提出会社は分社後も研究所を持ち原子力・再エネを運転する技術者・運転者型の本体で、本体所属の空調研究が継続しており（C-CHUBU-ER-013、C-CHUBU-ER-014）予測と整合。一方、建物空調という領域単位で見ると、設計・施工・運転（技術判断）の実務はミライズ（製品）、シーエナジー（設備運転）、トーエネック（施工）にありながら、研究成果は提出会社名義に現れる（C-CHUBU-ER-007、C-CHUBU-E-040）。『その法人本体が設計・施工・運転の役割を担うか』を領域単位で解すると中部電力は例外となり、法人単位で解すると整合する。仮説の判定単位（法人／技術領域）を |  |
| V-TEPCO-ER-011 | H-XE-01 | mixed | True | 2015〜2025 | TEPCO-equipment-W5 (opus/high) | 転用検定：本体の役割で技術名義が決まるという関係を東京電力グループ内の法人名義（10法人）に適用（作成者が使わなかった法人別照会） | 方向は整合：技術者・運転者型のHD（空調149件）・JFS（67件）・EP（61件）・東京都市サービス（11件）に名義が現れ、資本保有型のアット東京は0件。ただし2点で役割分類の精緻化が必要。(1) アット東京はDCの運用者（設備の運転主体）とみられるのに0件で、『運転者型』に分類すると例外になる（運転の技術判断を外部の設計・保守会社に委ねている可能性、または表記揺れ）。(2) 設計・施工型の東電設計は全187件と多いが空調は2件で、『設計者』の役割は分野（電力土木・構造か建築設備か）を限定しないと予測を誤る。H-XE-01の業種横断の予測は本データでは検定していない。 | K-TEPCO-ER-002 |
| V-TEPCO-ER-012 | H-XE-03 | inconclusive | True | FY2023〜FY2024 | TEPCO-equipment-W5 (opus/high) | 予測1の東京電力への転用：FY2023→FY2024のScope1+2の変化と、同年度の資産イベント・定義変更・調達属性の開示の有無 | Scope2（マーケット基準）は590万t→490万t（−16.9%）、Scope1は20万tで不変。年5%超の変化だが、有報には増減理由の記載がなく、マーケット基準（電力購入先ごとの排出係数）という算定注記のみ。調達属性の変化が寄与している可能性は算定方法から示唆されるが、予測1の『同年度に開示される』は有報では確認できない。建物設備の運用排出がScope2のどの部分に含まれるかも開示がない。ESGデータ集は未取得。 |  |
| V-ITOCHU-ER-003 | H-TRG-E-10 | mixed | True | FY2021〜FY2025 | ITOCHU-equipment-W5 (opus/high) | origin re-validation after counterexample K-XE-010：伊藤忠の2021〜2025年度Scope1+2を年度段差ごとにScope1・Scope2、国内・海外に分け、Scope2を電力量項と見かけの係数項に分解（RUN-ITOCHU-ER-01）。段差と同 | 伊藤忠の±5%超の段差2回（2022年度−19.8%、2025年度+7.8%）は、いずれも資産イベント（子会社除外・事業所売却の注記）または算定境界・推計・係数更新と同年度で、予測1と整合する。しかし2025年度のScope2増の大半（+57.6/59千t）は電力量ではなく係数の項で、2021→2025年度ではScope2の係数・属性項（−107.5千t）が量の項（+90.5千t）を上回った。本社比率は2021・2022年度に0.27%・0.34%で0.2%を超え、2023年度の算定方法切替で0.12%へ下がった（予測2は算定規則に依存）。K-XE-010の指摘（調達属性・係数の項が独立に必要 | K-XE-010 |
| V-ITOCHU-ER-006 | H-XE-01 | supports | True | 2015〜2025 | ITOCHU-equipment-W5 (opus/high) | 予測1（資本保有型本体の空調論文は同グループの設計・熱供給・設備子会社より少ない）を、RUN-XE-02と同一手順のJ-STAGE所属照会で、作成者が照会していない伊藤忠のグループ・持分会社12名義に拡張して検定（RUN-ITOCHU-ER-02）。 | 本体0件に対し、熱供給の運転法人（東京都市サービス11件）、建材製造（大建工業9件、換気9件）、設備施工（中設エンジ2件）に成果があり、資本保有・管理・開発の名義（アーバンコミュニティ、都市開発、プランテック、エネクス本体の空調）は0件だった。知識が「技術判断を担う法人」の名義に現れる型は伊藤忠グループ内でも再現した。例外的に、総合建設の西松建設（持分22%）は全70件中空調2件と少なく、施工者型本体なら研究が出るという対の命題は弱い（M1の閾値5件を下回る）。 |  |
| V-ITOCHU-ER-007 | H-XE-03 | supports | True | FY2021〜FY2025 | ITOCHU-equipment-W5 (opus/high) | 予測1（年5%超のScope1+2変化の大半に資産・定義・調達属性の事象が同年度に開示）と、建物設備の運用排出がScope3側に置かれる命題を伊藤忠の5か年系列で検定（RUN-ITOCHU-ER-01）。 | ±5%超の2回とも同年度に資産イベントまたは境界・係数の事象があり（2/2）、運用効率のみで5%超を説明する開示はない。建物設備の運用排出は加盟店分がカテゴリ14（Scope1+2の約0.5倍）に置かれ、命題と整合する。予測2（カテゴリ11の変動様式）は伊藤忠のカテゴリ11が2年度（70・73百万t）しかなく、商品の使用（燃料等）で建物ではないため検定できない。 |  |
| V-ITOCHU-ER-011 | H-TRG-E-11 | supports | True | FY2021〜FY2025 | ITOCHU-equipment-W5 (opus/high) | 予測2（加盟店モデルを持つ商社ではカテゴリ14が本社建物の100倍以上）を伊藤忠の未使用年度（2021〜2024年度）で検定。 | カテゴリ14÷国内拠点Scope1+2は2021年度約167倍、2022年度約167倍、2023〜2025年度約450〜500倍で、5年度とも100倍以上。予測1（店舗網を連結する商社では建物設備起因の電力がScope2の主要部分）は、伊藤忠グループScope2の会社別・用途別内訳がなく未検定。 |  |
| V-SOJITZ-ER-003 | H-TRG-E-10 | mixed | True | FY2019〜FY2025 | SOJITZ-equipment-W5 (opus/high) | origin re-validation after counterexample K-XE-010：反例の機構（電力調達属性の切替でScope2が大きく動く）が双日に存在するか、その大きさはどうかを環境データサマリ2025の連結・単体のロケーション/マーケット両基準と証書使用量で計測（RUN-SO | 双日連結では属性項（ロケーション−マーケット差）は2023〜2025年度に3・22・13千t（Scope1+2の0.38〜2.75%）で、±5%超の2回の段差はいずれも資産事象と同年であり、双日についての旧版の「前2項が支配的」は成立した。しかし双日単体では証書使用によりマーケット基準が0.94→0.03千t（−96.8%）となり、消費量不変のまま属性だけで段差が生じた。反例の機構は双日にも存在し、その効果の大きさはScope2比率と証書の適用範囲で決まる。分解式に属性項がないこと自体が欠陥であり、改版した（H-SOJITZ-ER-01、v2）。 | K-XE-010 |
| V-SOJITZ-ER-006 | H-XE-01 | supports | True | FY2014〜FY2025 | SOJITZ-equipment-W5 (opus/high) | 予測3（需要側事業を新設しても本体の役割が資本保有にとどまる場合、本体所属の設備研究は増えない）を、作成者が用いたJ-STAGE所属件数ではなく、双日の有報研究開発欄（FY2020を補完）と、空調事業会社取得（2021・2023・2025年）後の本体の役割記述で判定。 | 双日は2021年以降、空調・機械設備の事業会社を相次いで取得した（需要側事業の新設）が、研究開発欄はFY2014・FY2020・FY2023〜FY2025で特記事項なしのままで、本体は「資金面の支援」「自律経営を目指し主導権を握らない」と役割を資本・経営支援に限定している。設計、NEBB調整、BIM・予知保全などの技術は事業会社の名義で示される。予測3と整合。 |  |
| V-SOJITZ-ER-007 | H-XE-03 | supports | True | FY2019〜FY2025 | SOJITZ-equipment-W5 (opus/high) | 予測（年5%超のScope1+2変化に資産・定義・属性のいずれかが同年度に開示される、Cat11の変動様式は算定アルゴリズムで決まる）を、双日のFY2019〜FY2025系列（版の違いを明記）と環境データサマリのScope3算定方法で判定（RUN-SOJITZ-ER-01）。 | ±5%超の年度変化は2回（2019→2020年度−18.8%、2022→2023年度−18.1%）で、いずれも資産事象と同年。他の4回は±3.4%以内。属性項は0.4〜2.8%。運用効率の定量開示はない。建物設備の排出の所在については、冷凍空調機器の冷媒HFC漏洩が2024年度から連結Scope1の内側に計上された（約0.5%）ことが新たに確認され、建物・施設設備の排出が算定定義の変更で境界内へ入る経路があることを示す。Cat11は「使用時に直接排出する物品（自動車・機械等）」「販売重量×原単位」の数量型だが、単年度しかなく変動様式の予測は検定できない。 |  |
| V-KEPCO-ER-010 | H-XE-01 | supports | True | 2015〜2025 | KEPCO-equipment-W5 (opus/high) | 関西電力グループ10名義の役割（技術者・運転者／設計／資本保有・通信）と空調文献件数の対応を検定 | 技術者・運転者型の本体（126件）と熱源の所有・運転法人Kenes（18件、比率75%）、設計法人ニュージェック（16件）に空調文献があり、不動産保有の関電不動産開発（3件）、施設管理受託の関電ファシリティーズ（0件）、通信のオプテージ（0件）、送配電（0件）で少ない。本体の研究は途絶していない。予測の向きと整合し反証条件は不成立。ただし施設の運転管理を担う関電ファシリティーズと、DCを運営するオプテージに空調文献が無い点は、『運転者なら成果が出る』の単純形に対する緊張として残る。 |  |
| V-KEPCO-ER-011 | H-XE-03 | supports | True | FY2021〜FY2024 | KEPCO-equipment-W5 (opus/high) | 関西電力のScope1+2・Scope3の年次変化（FY2021〜FY2024、図版から取得）と資産イベント・定義変更の同時性を検定 | Scope1+2の年5%超の変化は2023年度（−13.8%）のみで、同年度に高浜1・2号機の再稼働による火力発電電力量−13.6%という資産イベントがある。火力1MWh当たりの原単位変化は年4%以内。Scope3の大変化（カテゴリ3の2022年度+131%、カテゴリ13の2023年度の急増）は算定対象の拡大・計上区分の再整理と同年度。カテゴリ11（ガス・不動産・通信販売、売却量×原単位型）は+6〜9%・0%で緩やか。予測1と整合し、反証条件（運用効率のみで年5%超の削減）は不成立。 |  |
| V-OBAYASHI-ER-006 | H-XE-03 | mixed | True | FY2021〜FY2025 | OBAYASHI-equipment-W5 (opus/high) | 事前登録予測1の照合。大林組の連結・単体Scope1+2の年次系列（FY2021〜FY2025）で年5%超の変化を抽出し、同年度の再エネ調達・燃料属性・資産・定義の記載と対照（作成者が使っていない単体エネルギー表を使用）。 | 年5%超の変化は連結3件（−22.6・−5.2・+7.4%）、単体3件（−27.7・−7.2・−8.5%）。連結2021→22・2022→23と単体2021→22は再エネ調達（単体再エネ822→63,084→111,864MWh）と同年度、単体2024→25は軽油代替燃料の拡大と同年度で、調達属性の項が大きいことは支持される。ただし（a）連結2023→24の+7.4%（単体以外のScope1+29%）は同年度の資産・定義事象を確認できず、（b）2021→22の連結減少の過半（45.6千t）はScope1（建設現場の軽油使用量−9%）で、属性・資産・定義・運用効率のいずれでもない「施工量（活動量 |  |
| V-OBAYASHI-ER-007 | H-XE-01 | supports | True | 1966〜2026 | OBAYASHI-equipment-W5 (opus/high) | 反証条件の照合（技術者・施工者型の本体で設備研究が途絶し子会社のみに移るか）。大林組本体名義の技術研究所報（1966創刊〜2026）と、設備子会社オーク設備工業の公開情報を対照。 | 大林組本体は設計・施工の技術判断を担い（設計本部設備設計部、技術研究所、C-OBAYASHI-E-048、C-OBAYASHI-E-049）、本体名義の研究所報は1966年創刊から2025年号まで空調・換気・熱環境の題名を継続して含む（C-GCN-E-016、C-OBAYASHI-E-022）。設備子会社オーク設備工業は一級建築士事務所と設計・監理を営業種目に持つが（C-OBAYASHI-ER-011）、研究刊行物は今回の取得範囲にない。反証条件（本体の研究途絶・子会社への移転）は成立しない。判定：supports（弱）。総合建設本体は「技術判断を担う本体」の典型であり、識別力は資本保有型の本 |  |
| V-SHIMIZU-ER-009 | H-XE-03 | supports | True | FY2017〜FY2025 | SHIMIZU-equipment-W5 (opus/high) | 清水のScope1+2の版間変化（有報FY2022・FY2024、公式サイト）を予測1（年5%超の変化には資産イベント・定義変更・調達属性変更が同年度に開示される）に照合 | 2022年度実績214,709t（2017年度基準275,575t比−22%）から2023年度基準325,340tへの+51.5%の跳ねは、基準年の再設定と目標体系の変更（定義変更）と同時に開示されており、運用効率では説明できない規模で予測1と整合。2023年度基準→2025年度実績の−5.6%（2年、年率約−2.8%）は年5%未満で、同時期に新規着工現場の電力100%再エネ化（調達属性、C-SHIMIZU-E-025）が開示されている。運用効率のみによる年5%超の削減の開示はなく、反証条件は不成立。 |  |
| V-SHIMIZU-ER-010 | H-XE-01 | supports | True | FY2017〜FY2024 | SHIMIZU-equipment-W5 (opus/high) | 清水の研究開発費の本体（単体）比率8年系列と、技術成果の名義・流通経路（FY2019有報）を予測（技術者・運転者型の本体では本体名義の設備研究が継続）に照合 | 設計・施工の技術判断を担う本体型の清水では、研究開発費の94.9〜98.6%が当社（単体）に計上され（FY2017〜FY2024）、技術研究所（252人）を本体が保有し（C-SHIMIZU-E-015）、空調・熱の成果は本体名義で8年連続記載される（C-SHIMIZU-ER-005）。子会社（テクネット）は技術商品の流通を担うが研究名義は本体に残る。研究の子会社への移転は観測されず、予測と整合。 |  |
| V-TAKENAKA-ER-005 | H-XE-01 | supports | True | 全期間（2026-12-06時点） | TAKENAKA-equipment-W5 (opus/high) | 竹中グループ内の法人別検定：著者が用いたC-XE-006（2015〜2025年・本文語『空調』の法人横断件数）とは別に、グループ内の役割の異なる法人（設計施工本体、土木子会社、建物管理子会社、設備工事子会社、持株会社）のJ-STAGE所属件数を取得（S-TAKENAKA-ER-002）。反証条件の後 | 設計・施工・研究を担う本体（竹中工務店）は全誌3,867件・空調学会大会1,019件で、索引上の年代別件数も1990年代138件→2020〜2026年330件と途絶していない（C-TAKENAKA-E2-024。年代別内訳はmetadata_onlyの索引応答のみに依拠し未確認、総数は本タスクで再確認）。資本保有体の持株会社TAKプロパティは該当なし、設備工事子会社TAKイーヴァックも該当なし、建物の運転・管理を担うアサヒファシリティズは8件（2024年のスマートビル研究を含む）と少数ながら存在した。空調特許の出願人も本体である（C-TAKENAKA-E2-025）。予測（資本保有体の本体は少 |  |
| V-TAKENAKA-ER-007 | H-XE-03 | mixed | True | 2019〜2025 | TAKENAKA-equipment-W5 (opus/high) | 竹中グループのScope1+2の年次変化（2019〜2025年）を、同年度に開示された資産イベント・定義変更・調達属性の変更と照合し、単体の建設活動量（延べ床面積・軽油・電力）との連動を確認（RUN-TAKENAKA-ER-01 §1・§2、著者未使用の単体マテリアルフロー系列）。予測2は既存の竹中 | 前年比5%超の変化は4年（2021年−8.6%、2023年+47.5%、2024年−33.2%、2025年−27.9%）。2025年は合計の算定基準がロケーション基準からマーケット基準に切り替わり（減少の約51%）、GHG化の注記もあり、予測1の『調達属性・定義変更』に該当する。2023年は第三者検証開始の注記があるが数値への影響は不明。2021年・2024年は開示された定義・資産イベントがなく、グループScope1は単体の軽油使用量とr=0.97で連動しており、主因は施工活動の燃料使用量（工事の進捗・工種構成）である。運用効率のみで年5%超の削減を同一境界で定量開示した例はなく、反証条件は成 | K-TAKENAKA-ER-001 |
| V-TAISEI-ER-004 | H-XE-03 | inconclusive | True | FY2022〜FY2024 | TAISEI-equipment-W5 (opus/high) | 大成建設のScope1+2・Scope3（カテゴリ1+11）の基準年更新と変化幅で会計回路の各項を点検 | Scope1+2は2022年度318千t→2024年度305千t（−4%、2年で年5%未満）で、基準年値は対象会社追加により更新されており「定義・範囲変更」項の存在は確認できる。ただし年5%超の変化がなく予測1の検定対象にならない。カテゴリ1+11は7,458千t→5,393千t（−28%）でScope1+2の約18倍の規模にあり、建物設備の運用排出がScope3側に置かれる構図とは整合するが、カテゴリ11単独の系列・算定方法は未取得で、変動様式の判定はできない。 |  |
| V-TAISEI-ER-005 | H-XE-01 | supports | True | 2015〜2025 | TAISEI-equipment-W5 (opus/high) | 大成グループ内の本体（設計施工・技術判断）と設備施工子会社（大成設備）のJ-STAGE所属件数を比較（著者のRUN-XE-02とは別に検索を再実行） | 所属「大成建設」×「空調」（2015〜2025年）は253件で著者の集計（C-XE-006）を再現し、所属「大成設備」は3件（実測解析1件、取扱説明書指針2件）にとどまった。大成設備は空調・衛生・電気の施工を担う専門工事会社だが技術判断（設計・仕様決定）は本体にあり、知識の名義は施工の担い手ではなく技術判断の担い手に現れるという予測と整合する。同時に「設計・施工・専門工事の本体」を一括りにすると、グループ内で技術判断を持たない施工子会社は例外となるため、役割の判定は「施工」ではなく「技術判断」で行う必要がある。 |  |
| V-EXEO-ER-014 | H-XE-03 | supports | True | FY2020〜FY2025 | EXEO-equipment-W5 (opus/high) | 予測の検定（エクシオFY2024→FY2025のScope1+2変化） | FY2025のScope1+2変化は−7.5%（5%超）で、同年度に電力調達属性の変更（自社管理拠点の再エネ由来電力100%達成）と車両の電動化（EV等100%）が開示されており、予測1（5%超の変化の大半に資産・定義・調達属性の変化が同年開示される）と整合。運用効率（拠点設備の運転改善）による削減の定量開示は無い。予測2（Cat11の変動様式は算定アルゴリズムで決まる）について、エクシオのCat11は売上原単位が年々低下（1.25→1.15t/百万円）しつつ当年は売上と同方向で、金額原単位型の変種とみられるが算定法は非開示。 |  |
| V-KAJIMA-ER-004 | H-XE-01 | supports | True | 2015〜2026 | KAJIMA-equipment-W5 (opus/high) | 鹿島グループ内の法人別検定：本体（設計・施工の技術判断）、建物総合管理子会社（運用・保全）、設備工事子会社（施工）のJ-STAGE所属件数と題名の主題を照会（作成者は本体の件数のみ使用、子会社は未使用） | 技術判断を担う本体は空調226件・BEMS34件で予測と整合。運用・保全を担う鹿島建物総合管理は27件（空調21件）で、題名は竣工後の運用実績・保全データ解析・換気量実測など自らの役割（運転・保全）に対応した主題に集中した。施工実体の一部を担うクリマテックは6件と少なく、主題は給水設計原単位など設計寄り。技術知識は役割を担う法人の名義に、役割に対応した主題で現れるという機構はグループ内でも再現した。反証条件（技術者型本体での研究途絶）には当たらない。補足：施工を担う子会社の件数が少ないことは、施工実務の知識が論文化されにくいことを示唆し、M1を『設計・運転の判断』に限定する方が精確である。 |  |
| V-KAJIMA-ER-006 | H-XE-03 | mixed | True | FY2021〜FY2025 | KAJIMA-equipment-W5 (opus/high) | 予測1の検定：グループScope1+2の年5%超変化と同年度の開示事象の照合、Scope1と単体建設現場化石燃料の連動（作成者未使用のScope1・2別系列と単体エネルギー表、RUN-KAJIMA-ER-01）。予測2は単体カテゴリ11で確認 | 年5%超の変化は2回（FY2022 +14.7%、FY2025 −8.8%）。FY2025は調達属性の変更（グリーン電力の初計上、カーボンニュートラル都市ガス）が同年度に開示され整合するが、属性項で説明できるのは一部で、現場化石燃料も−12%であった。FY2022は資産イベント・定義変更・属性変更の開示がなく、現場化石燃料+26%（活動量）と同時に起きた。Scope1の変化は現場燃料とr=0.996で連動し、総合建設のScope1+2は建物設備の運用ではなく施工の活動量が支配する。予測1の『大半』は1/2で成立しない。予測2（竣工コホート×供用年数型のカテゴリ11は売上の5倍以上変動）は単体1 | K-KAJIMA-ER-001 |
| V-MEC-ER-009 | H-XE-03 | mixed | True | FY2019〜FY2025 | MEC-equipment-W5 (opus/high) | 予測1（年5%超のScope1+2変化の大半に資産イベント・定義変更・調達属性変更のいずれかが同年度に対応）と反証条件（同一境界・同一係数での運用効率のみによる年5%超削減の定量開示）を、三菱地所のESGデータ年次系列FY2019〜FY2025（境界注記・延床面積・再エネ量・ガス熱量）で年度ごとに分 | 5%超の変化5回のうち4回（FY2021境界変更＋再エネ、FY2022再エネ、FY2023延床面積−13.2%＋ガス係数低下、FY2025再エネ61.9→100%）は同年度の資産・定義・調達属性で説明でき、予測1は成立。反証条件の定量開示は無く、統合報告書2026は省エネ・運用改善を挙げるが寄与量を示さない（C-MEC-ER-012）。ただしFY2020の−13.3%は電力使用量−17.5%（テナント込み境界）が主因で、再エネは+2ポイントのみ、延床面積は+2.8%であり、4項のどれにも当たらない需要側の活動量（在館）変動である（K-MEC-ER-001）。分解式に需要・活動量項が必要。 | K-MEC-ER-001 |
| V-TAKASAGO-ER-009 | H-XE-01 | supports | True | 2015〜2025 | TAKASAGO-equipment-W5 (opus/high) | 作成者が用いた本体件数（RUN-XE-02）に加え、未使用の子会社名義（日本ピーマック、TMES、旧丸誠）のJ-STAGE所属件数と題名で、技術判断を担う法人の名義に成果が出るかを確認 | 設計・施工を担う本体（211件）、機器の設計・製造を担う日本ピーマック（20件：水熱源ヒートポンプ、潜顕分離、ウォールスルー空調等の機器開発・実証）、運転・保守・設備総合管理を担うTMES（11件：データセンター熱源改修後の性能検証、LCC削減、異常検知）のいずれにも、それぞれの役割に対応する主題の成果が名義として現れた。役割に応じて知識の所在が分かれるという命題と整合する。ただし高砂グループには資本保有のみの本体が無く、予測1・3の対照（資本保有体に成果が出ない）は検定できないため、支持は弱い。 |  |
| V-TAKASAGO-ER-011 | H-XE-03 | inconclusive | False | 2019〜FY2025 | TAKASAGO-equipment-W5 (opus/high) | 高砂の有報でScope1+2の年度系列・変化要因の開示を点検 | 高砂の有報は2019→2024年度の累計△24.4%と施策（HV・EV化、LED化、コーポレートPPA等の再エネ電力、空調の効率的利用、施工プロセス改革）を記すが、年度別系列がなく、年5%超の変化の年度と同年度の事象を対応づけられない。施策に調達属性（PPA）が含まれる点は分解式と矛盾しない。Scope1+2（約8千t）はScope3（約5,402千t）の約0.15%で、建物設備の運用排出がScope3側に置かれるという命題と整合するが、予測1・2は検定できない。 |  |
| V-SANKI-ER-007 | H-XE-01 | supports | True | 2000〜2025 | SANKI-equipment-W5 (opus/high) | pre-registered prediction check（予測2：本体が設計・施工を内製する技術者型では本体名義の成果が子会社以上）：作成者未使用の2000〜2014年と子会社6名義のJ-STAGE所属件数（RUN-SANKI-ER-03）、R&D体制の一次資料 | 三機は本体が設計・施工管理・研究を担う専門工事会社で、R&Dセンター（53名）と三機テクノセンターは本体にある。J-STAGEの所属件数は本体が2000〜2014年360件・2015〜2025年159件に対し、施工を受託する100%子会社（三機テクノサポート2件、三機産業設備は応答なし）や環境系子会社（三機化工建設4件ほか応答なし）はごく少ない。技術判断を担う法人本体に設備知識の名義が現れるという予測と整合し、反証条件（技術者型の本体で研究が途絶し子会社に移る）には当たらない。補足：本体の年あたり件数は約24件→約14件に減ったが、研究開発費は増えており（C-SANKI-ER-012）、名義の |  |
| V-SANKI-ER-009 | H-XE-03 | mixed | True | 2020〜2025年度 | SANKI-equipment-W5 (opus/high) | pre-registered prediction check（予測1：年5%超のScope1+2変化の大半に資産イベント・定義変更・調達属性変更が同年度開示）：W2未使用の2021年度を含む三機のScope1・Scope2系列（ESGデータ2026、RUN-SANKI-ER-02） | 年5%超の変化は3回（2022年度−30.5%、2023年度−14.7%、2025年度−20.2%）。2023年度は自己託送型太陽光PPAの運用開始、2025年度は他拠点の再エネ電力契約という調達属性・資産イベントが同年度に開示され、Scope2の減少（−17.7%、−26.4%）が主因で整合する。2022年度（Scope2−41%）は同年度の開示を確認できず、3回中2回の説明で「大半」は形式上成立する。ただし2023年度・2025年度はエネルギー使用量も−10.5%・−8.7%と大きく、Scope1も−11%・−13%で、運用・活動量の項が年数%以下にとどまるとは言い切れない（効率と活動量の |  |

## 転用（11）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|
| X-TRG-E-002 | H-SOJITZ-E-01 | SOJITZ | TOYOTA_TSUSHO | partially_supported | V-TRG-E-019 | 適用条件は成立（エネ・ビジョン、ユーラス）。差分：設立・出資型で、のれんでは観測できない。 |
| X-TRG-E-007 | H-TOYOTA_TSUSHO-E-03 | TOYOTA_TSUSHO | SOJITZ | refuted | V-TRG-E-024 | 双日が親会社の石狩DC（2011）は冷却・PUEが中心メッセージ。差分：施設運営子会社が自ら設備を運転。運転責任仮説（H-TRG-E-09）で統合。 |
| X-TRG-E-008 | H-TOYOTA_TSUSHO-E-03 | TOYOTA_TSUSHO | SUMITOMO_CORP | refuted | V-TRG-E-025 | SCSKは開設前にPUE目標を公表。差分：DC運営が本業のIT子会社。 |
| X-TRG-E-009 | H-TOYOTA_TSUSHO-E-03 | TOYOTA_TSUSHO | MARUBENI | supported | V-TRG-E-026 | 丸紅は運転主体でなく、公表は電力中心。転用元と同じ条件（開発・電力供給側の役割）で成立。独立証拠ではない。 |
| X-TRG-E-010 | H-TOYOTA_TSUSHO-E-02 | TOYOTA_TSUSHO | ITOCHU | partially_supported | V-TRG-E-027 | 比は同じ桁（約92倍）、総合目標に取扱商品を含む。取扱商品KPIは未点検。 |
| X-TRG-E-011 | H-TOYOTA_TSUSHO-E-02 | TOYOTA_TSUSHO | SUMITOMO_CORP | not_applicable | V-TRG-E-027 | 大型火力の連結で比が1桁小さく、目標からCat1・11を除外しており適用条件を満たさない。 |
| X-TRG-E-014 | H-TOYOTA_TSUSHO-E-04 | TOYOTA_TSUSHO | ITOCHU | partially_supported | V-TRG-E-030 | 設備施工職能の本体外局在は類似。差分：持分50%合弁で規模が大きい。人材の行き来は未確認。 |
| X-XE-018 | H-TRG-E-09 | TRG | RED・PWR | supported | V-XE-018 | 運転法人に性能記録、本体には資本・調達指標。 |
| X-XE-019 | H-TRG-E-10 | TRG | RED（三菱地所）・TRS（兼松） | partially_supported | V-XE-019 | 調達属性項の追加が必要。 |
| X-XE-020 | H-TRG-E-11 | TRG | RED・GCN・EIC | supported | V-XE-020 | 建物設備の運用排出は全クラスタでScope3側に置かれる。 |
| X-SOJITZ-ER-001 | H-SOJITZ-ER-02 | SOJITZ | TOYOTA_TSUSHO | proposed |  | 請負型（設計・施工・保守）と所有・運転型で開示指標が分かれるか。豊田通商のエネ・ビジョン（コージェネ・省エネ設備の設計施工）とユーラス（DC空調設備工事）を請負型として、性能値の有無を確認する。 |

## 反例（11）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-TRG-E-004 | H-SOJITZ-E-03 | SOJITZ（さくらインターネット石狩DC、2011） | SOJITZ,TOYOTA_TSUSHO,MARUBENI | revalidated | SOJITZ-equipment-validation,TOYOTA_TSUSHO-equipment-validation,MARUBENI-equipment-validation | 双日が親会社だった施設運営子会社が、外気冷房・PUE1.11を開所時の事業価値の中心として公表。双日の施設事業で性能指標が開示されないという一般化、および豊田通商・丸紅のDC仮説（熱環境は電力に従属・稼働後まで出ない）に対する反例。 |
| K-TRG-E-005 | H-TOYOTA_TSUSHO-E-03 | SUMITOMO_CORP（SCSK netXDC千葉第2、2014） | TOYOTA_TSUSHO,MARUBENI | revalidated | TOYOTA_TSUSHO-equipment-validation,MARUBENI-equipment-validation | 総合商社の連結子会社が開設前に外気冷却・PUE目標1.3を公表。「熱環境の公表は稼働段階以降」「DC価値は電力・環境属性で代替される」の一般性に反する。 |
| K-TRG-E-008 | H-TOYOTA_TSUSHO-E-02 | クラスタ横断（RUN-TRG-E-01） | TOYOTA_TSUSHO | revalidated | TOYOTA_TSUSHO-equipment-validation | Scope3/Scope1+2比は双日76・丸紅79・伊藤忠92・豊田通商128倍で同じ桁、住友商事は大型火力の連結で約5倍（下限）。比は会計境界の産物で、豊田通商固有の構造の証拠にならず、旧版の反証条件は機構を検定しない。 |
| K-XE-010 | H-TRG-E-10 | 三菱地所FY2019〜2025のScope1・2（RED）、丸紅のScope2（既存C-TRG-E-015） | SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU | revalidated | SOJITZ-equipment-validation,MARUBENI-equipment-validation,TOYOTA_TSUSHO-equipment-validation,SUMITOMO_CORP-equipment-validation,ITOCHU-equipment-validation | Scope1+2の大きな段差（三菱地所FY2025のScope2−79%）が資産イベント・定義変更なしに電力調達属性の切替で生じる。分解式に調達属性項を追加しない限り「前2項が支配的」は成立しない。 |
| K-JPOWER-ER-001 | H-XE-01 | J-STAGE所属：電源開発（本体）と設計・施工・環境設備子会社（S-JPOWER-ER-001） | JPOWER,TEPCO,KEPCO,CHUBU | revalidated | XFER-equipment-CROSS | 電源開発の本体は技術者・運転者型で全1,140件を本体名義で発表するが、空調は15件（建物主題5件）で、発表はダム・ボイラ・ガス化・揚水・石炭灰・脱硫に集中し、子会社名義でも空調0件。『本体の役割』を領域横断で分類すると技術者・運転者型の例外になる。役割を設備領域（プラント・土木／建物・需要側）ごとに定義し直すべき。 |
| K-JPOWER-ER-002 | H-XE-03 | 電源開発 ESGデータ FY2023〜FY2025（S-JPOWER-E-002） | JPOWER,KEPCO,SUMITOMO_CORP | revalidated | XFER-equipment-CROSS | 発電事業者の国内Scope1のFY2024 +6.4%は石炭使用+5.6%・発電+4.2%の活動量（稼働）が主項で、分解式『資産イベント＋定義変更＋調達属性＋運用効率』のいずれにも当たらない。またFY2025はScope1 -5.7%（海外-25.8%）をScope2の定義変更+93万tが相殺し、合計の年変化が5%未満に隠れる。燃焼資産を持つ主体では活動量項を加え、項別に検定すべき。 |
| K-TEPCO-ER-002 | H-XE-01 | TEPCO | TEPCO | revalidated | XFER-equipment-CROSS | 東京電力グループ内で、DCを運用する持分法会社アット東京の名義の文献は0件、設計会社の東電設計は全187件中空調2件。役割『運転者』『設計者』は対象分野（建築設備か否か）と運転の内製・委託を限定しないと名義の所在を予測できない。 |
| K-OBAYASHI-ER-001 | H-XE-03 | OBAYASHI | OBAYASHI | open | equipment-CROSS-validation | 大林組連結のScope1+2は2021→2022年度に−22.6%（83.7千t減）で、再エネ調達（Scope2）の寄与は38.1千tにとどまり、過半はScope1（建設現場の軽油使用量−9%）の減少であった。総合建設の自社排出は施工量（活動量）に比例する燃料燃焼が支配的で、H-XE-03の分解式（資産イベント＋定義変更＋調達属性＋運用効率）には活動量の項がない。施工会社に適用する際は活動量項を加えるか、資産イベントの定義に施工量変動を含めることを明示する必要がある。 |
| K-TAKENAKA-ER-001 | H-XE-03 | TAKENAKA | TAKENAKA,SHIMIZU,KAJIMA,TAISEI,OBAYASHI | revalidated | XFER-equipment-CROSS-revalidation（H-XE-03 発見元） | 竹中グループのScope1+2の前年比5%超の変化4年のうち、資産イベント・定義変更・調達属性の開示を伴うのは2025年（マーケット基準への切替が減少の約51%）と2023年（第三者検証開始、影響不明）のみで、2021年・2024年はグループScope1が単体の施工用軽油使用量（r=0.97）と連動した。元請の自社排出には『施工活動量（工事の燃料・電力投入）』の項が支配的で、H-XE-03の関係式（資産イベント＋定義変更＋調達属性＋運用効率）に欠けている。また竹中のカテゴリ11振幅は売上の4.6倍で予測2の5倍閾値をわずかに下回る。 |
| K-KAJIMA-ER-001 | H-XE-03 | KAJIMA（S-GCN-E-001 pp.5-7、FY2021〜FY2025） | SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA | revalidated | SHIMIZU-equipment-validation,TAISEI-equipment-validation,OBAYASHI-equipment-validation,TAKENAKA-equipment-validation | 鹿島グループのScope1+2のFY2022の+14.7%は、資産イベント・算定定義変更・調達属性変更の開示を伴わず、単体の建設現場化石燃料+26%と同時に起きた（Scope1と現場燃料の対数変化r=0.996）。総合建設のScope1+2は施工の活動量に支配され、H-XE-03の分解式（資産イベント＋定義変更＋調達属性＋運用効率）には活動量の項が欠けている。予測1『年5%超変化の大半に同年度の事象開示』は鹿島で1/2。 |
| K-MEC-ER-001 | H-XE-03 | 三菱地所 ESGデータFY2019〜FY2020（S-MEC-E2-030）・クラウドBEMS論文（S-MEC-ER-002） | MEC | revalidated | XFER-equipment-CROSS | 三菱地所のFY2020のScope1+2 −13.3%は、テナント込み境界の電力使用量−17.5%がScope2 −17.3%とほぼ同率で動いたもので、再エネ比率は+2ポイント、総延床面積は+2.8%であり、分解式『資産イベント＋定義変更＋調達属性＋運用効率』のどれにも当たらない需要側の活動量（在館）変動である（COVID-19下と同時期）。K-JPOWER-ER-002の活動量項を需要側にも加える必要を示す。 |
