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

## 資料（16）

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
| S-TRG-E-002 | company_esg_data | 双日株式会社 | None | 2021年度〜2025年度 | full |  | 双日 環境データサマリ2025年度（esg-data.pdf、Scope1・2・3、第三者保証★付） | https://www.sojitz.com/pdf/jp/sustainability/sojitz_esg/e/data/esg-data.pdf |
| S-TRG-E-003 | company_press_release | 豊田通商株式会社 | 2026-01-14 | 2026〜2027（計画） | full |  | 豊田通商 プレスリリース「国内初の風力発電所直結型グリーンデータセンター事業開始」（2026-01-14） | https://www.toyota-tsusho.com/press/detail/260114_006755.html |
| S-TRG-E-004 | company_presentation | 豊田通商株式会社／株式会社ユーラスエナジーホールディングス | 2026-01-14 | 2025〜2027（計画） | full |  | 宗谷グリーンデータセンターⅠ（仮称）概要（豊田通商・ユーラスエナジーHD、2026-01-14、PDF 11頁） | https://www.toyota-tsusho.com/press/upload_files/202601141400_03.pdf |

## 査読記録の範囲と限界（18）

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

## 主張（42）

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

## 数値（30）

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

## 仮説（全版・全状態 10）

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

## 検証（13）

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

## 転用（10）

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

## 反例（4）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-TRG-E-004 | H-SOJITZ-E-03 | SOJITZ（さくらインターネット石狩DC、2011） | SOJITZ,TOYOTA_TSUSHO,MARUBENI | returned | SOJITZ-equipment-validation,TOYOTA_TSUSHO-equipment-validation,MARUBENI-equipment-validation | 双日が親会社だった施設運営子会社が、外気冷房・PUE1.11を開所時の事業価値の中心として公表。双日の施設事業で性能指標が開示されないという一般化、および豊田通商・丸紅のDC仮説（熱環境は電力に従属・稼働後まで出ない）に対する反例。 |
| K-TRG-E-005 | H-TOYOTA_TSUSHO-E-03 | SUMITOMO_CORP（SCSK netXDC千葉第2、2014） | TOYOTA_TSUSHO,MARUBENI | returned | TOYOTA_TSUSHO-equipment-validation,MARUBENI-equipment-validation | 総合商社の連結子会社が開設前に外気冷却・PUE目標1.3を公表。「熱環境の公表は稼働段階以降」「DC価値は電力・環境属性で代替される」の一般性に反する。 |
| K-TRG-E-008 | H-TOYOTA_TSUSHO-E-02 | クラスタ横断（RUN-TRG-E-01） | TOYOTA_TSUSHO | returned | TOYOTA_TSUSHO-equipment-validation | Scope3/Scope1+2比は双日76・丸紅79・伊藤忠92・豊田通商128倍で同じ桁、住友商事は大型火力の連結で約5倍（下限）。比は会計境界の産物で、豊田通商固有の構造の証拠にならず、旧版の反証条件は機構を検定しない。 |
| K-XE-010 | H-TRG-E-10 | 三菱地所FY2019〜2025のScope1・2（RED）、丸紅のScope2（既存C-TRG-E-015） | SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU | returned | SOJITZ-equipment-validation,MARUBENI-equipment-validation,TOYOTA_TSUSHO-equipment-validation,SUMITOMO_CORP-equipment-validation,ITOCHU-equipment-validation | Scope1+2の大きな段差（三菱地所FY2025のScope2−79%）が資産イベント・定義変更なしに電力調達属性の切替で生じる。分解式に調達属性項を追加しない限り「前2項が支配的」は成立しない。 |
