# 証拠パック｜OBAYASHI｜equipment（正本台帳からの自動生成・引用は各レコードIDで行う）

## 法人同定

```json
{
 "status": "verified",
 "legal_name": "株式会社大林組",
 "legal_name_en": "OBAYASHI CORPORATION",
 "corporate_number": "7010401088742",
 "securities_code": "1802",
 "listed": true,
 "established": "1936-12（起源1892-01 大林芳五郎が大阪で創業、1918-12 株式会社化）",
 "headquarters": "東京都港区港南2丁目15番2号",
 "boundaries": [
  {
   "period": "FY2025",
   "entity": "株式会社大林組",
   "relation": "self",
   "scope_note": "連結（子会社130社・関連会社26社）。単体は提出会社の経営指標欄",
   "source_ids": [
    "S-OBAYASHI-G-001"
   ]
  },
  {
   "period": "FY2015",
   "entity": "株式会社大林組",
   "relation": "self",
   "scope_note": "連結と単体の別表示。大林道路は当時上場子会社（2017年に完全子会社化）",
   "source_ids": [
    "S-OBAYASHI-G-003",
    "S-OBAYASHI-G-001"
   ]
  },
  {
   "period": "FY2003-FY2007",
   "entity": "株式会社大林組",
   "relation": "self",
   "scope_note": "アニュアルレポートの連結推移",
   "source_ids": [
    "S-OBAYASHI-G-005"
   ]
  }
 ],
 "consolidation_notes": "法人番号は本調査では未確認（国税庁法人番号公表サイトを未参照）。創業家は有報上の明記を確認しておらず、会長が創業者と同姓で個人大株主であることのみ確認。再エネ（大林クリーンエナジー）や技術研究所は当社内組織・連結子会社であり別法人の株価で代替しない。",
 "single_source_fields": [
  "corporate_number"
 ],
 "verification_issues": [],
 "source_ids": [
  "S-OBAYASHI-G-001",
  "S-OBAYASHI-G-003",
  "S-OBAYASHI-G-005",
  "S-OBAYASHI-E-001",
  "S-OBAYASHI-E-002",
  "S-OBAYASHI-E-024",
  "S-OBAYASHI-E-023",
  "S-OBAYASHI-G2-009",
  "S-OBAYASHI-G2-001"
 ]
}
```

## 資料（33）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-015 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 1802.T (Obayashi Corporation) | https://query1.finance.yahoo.com/v8/finance/chart/1802.T?range=max&interval=1mo&events=div,split |
| S-GCN-E-013 | company_technical_report_index | 株式会社大林組 | None | 1990〜2016（号により異なる） | partial |  | 大林組技術研究所報 バックナンバー No.41〜No.50（論文目次） | https://www.obayashi.co.jp/technology/shoho/backnumber/backnumber41-50.html |
| S-GCN-E-014 | company_technical_report_index | 株式会社大林組 | None | 1990〜2016（号により異なる） | partial |  | 大林組技術研究所報 バックナンバー No.51〜No.60（論文目次） | https://www.obayashi.co.jp/technology/shoho/backnumber/backnumber51-60.html |
| S-GCN-E-015 | company_technical_report_index | 株式会社大林組 | None | 1990〜2016（号により異なる） | partial |  | 大林組技術研究所報 バックナンバー No.61〜No.70（論文目次） | https://www.obayashi.co.jp/technology/shoho/backnumber/backnumber61-70.html |
| S-GCN-E-016 | company_technical_report_index | 株式会社大林組 | None | 1990〜2016（号により異なる） | partial |  | 大林組技術研究所報 バックナンバー No.71〜No.80（論文目次） | https://www.obayashi.co.jp/technology/shoho/backnumber/backnumber71-80.html |
| S-OBAYASHI-E-001 | securities_report | EDINET（関東財務局提出） | 2026-06-24 | FY2025 (2025-04-01〜2026-03-31) | partial |  | 株式会社大林組 有価証券報告書 第122期（2025-04〜2026-03） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YITC.pdf |
| S-OBAYASHI-E-002 | securities_report | EDINET（関東財務局提出） | 2025-06-19 | FY2024 (2024-04-01〜2025-03-31) | partial |  | 株式会社大林組 有価証券報告書 第121期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100W0FJ.pdf |
| S-OBAYASHI-E-003 | securities_report | EDINET（関東財務局提出） | 2024-06-28 | FY2023 (2023-04-01〜2024-03-31) | partial |  | 株式会社大林組 有価証券報告書 第120期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100TXH2.pdf |
| S-OBAYASHI-E-004 | securities_report | EDINET（関東財務局提出） | 2022-06-24 | FY2021 (2021-04-01〜2022-03-31) | partial |  | 株式会社大林組 有価証券報告書 第118期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100OE64.pdf |
| S-OBAYASHI-E-005 | securities_report | EDINET（関東財務局提出） | 2019-06-26 | FY2018 (2018-04-01〜2019-03-31) | partial |  | 株式会社大林組 有価証券報告書 第115期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100G8TS.pdf |
| S-OBAYASHI-E-006 | securities_report | EDINET（関東財務局提出） | 2020-06-25 | FY2019 (2019-04-01〜2020-03-31) | partial |  | 株式会社大林組 有価証券報告書 第116期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100IYP5.pdf |
| S-OBAYASHI-E-007 | securities_report | EDINET（関東財務局提出） | 2021-06-25 | FY2020 (2020-04-01〜2021-03-31) | partial |  | 株式会社大林組 有価証券報告書 第117期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100LORK.pdf |
| S-OBAYASHI-E-008 | securities_report | EDINET（関東財務局提出） | 2017-06-30 | FY2016 (2016-04-01〜2017-03-31) | partial |  | 株式会社大林組 有価証券報告書 第113期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100ALJP.pdf |
| S-OBAYASHI-E-009 | securities_report | EDINET（関東財務局提出） | 2016-06-30 | FY2015 (2015-04-01〜2016-03-31) | partial |  | 株式会社大林組 有価証券報告書 第112期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S1007ZDM.pdf |
| S-OBAYASHI-E-010 | company_web | 大林組 | 2026 | FY2021〜FY2025（FY2025は第三者保証前の速報値） | partial |  | 大林組 ESGデータブック（環境・社会・ガバナンスデータ） | https://www.obayashi.co.jp/sustainability/esg_data.html |
| S-OBAYASHI-E-011 | company_web | 大林組 | 2026 | FY2025までのZEB目標・実績、関連ニュース一覧 | partial |  | 大林組 サステナビリティ 脱炭素社会（carbon） | https://www.obayashi.co.jp/sustainability/environment/carbon.html |
| S-OBAYASHI-E-012 | company_web | 大林組 | 2026 | FY2025 | partial |  | 大林組 気候関連の情報開示（TCFD提言に基づく開示） | https://www.obayashi.co.jp/sustainability/environment/tcfd.html |
| S-OBAYASHI-E-013 | company_web | 大林組 | 2025-12-04 | FY2024実績 | partial |  | 国内使用電力の再生可能エネルギー導入を実質100%達成（ニュースリリース） | https://www.obayashi.co.jp/news/detail/news20251204_2.html |
| S-OBAYASHI-E-014 | government | 環境省 | 2022 | FY2021（Scope3算定方法） | full |  | グリーン・バリューチェーンプラットフォーム 取組事例 2022年度 株式会社大林組（環境省） | https://www.env.go.jp/earth/ondanka/supply_chain/gvc/files/jp2022/C2022_001_obayashi_jp.pdf |
| S-OBAYASHI-E-015 | company_web | 大林組 | 2025-07-11 | 2025年7月 | full |  | 建設現場の熱中症対策に、施工済みダクトを活用した仮設空調システムを構築（ニュースリリース） | https://www.obayashi.co.jp/news/detail/news20250711_1.html |
| S-OBAYASHI-E-016 | company_web | 大林組 | 2023-04-04 | 2023年 | full |  | 大風量かつ吹出し口の結露抑制が可能な空調用誘引ユニット「in-DUCT」を開発（ニュースリリース） | https://www.obayashi.co.jp/news/detail/news20230314_2.html |
| S-OBAYASHI-E-017 | company_web | 大林組 | 2018-02-26 | 2018年 | full |  | 世界最高レベルの省エネルギー性能と高いフレキシビリティを実現するデータセンター設計技術を開発（ニュースリリース） | https://www.obayashi.co.jp/news/detail/news20180226_1.html |
| S-OBAYASHI-E-018 | company_web | 大林組 | 2026-03-09 | 2026年 | full |  | GXスチール「NSCarbolex Neutral」の空調ダクトおよび配管を国内初適用（ニュースリリース） | https://www.obayashi.co.jp/news/detail/news20260309_1.html |
| S-OBAYASHI-E-019 | corporate_history | 大林組 | None | 1960年代（技術研究所開設期） | partial |  | 大林組百年史 第3章 2 技術研究所の新設と技術開発（大林組Web掲載版） | https://www.obayashi.co.jp/chronicle/100yrs/t2c3s2.html |
| S-OBAYASHI-E-020 | recruitment | 大林組 | None | 入社〜入社5年目 | full |  | 新卒採用情報 社員インタビュー 設備【生産・設計】（設備設計職、2020年入社） | https://www.obayashi.co.jp/recruit/graduate/people/niwa.html |
| S-OBAYASHI-E-021 | recruitment | 大林組 | None | 中途入社後 | full |  | 経験者採用情報 社員インタビュー 設備設計（2018年入社・中途） | https://www.obayashi.co.jp/recruit/mid-career/people/moriyama.html |
| S-OBAYASHI-E-022 | technical_report | 大林組技術研究所 | 2026 | 2017〜2026年刊（No.81〜90） | partial |  | 大林組技術研究所報 バックナンバー No.81〜No.90（論文目次） | https://www.obayashi.co.jp/technology/shoho/backnumber/backnumber81-90.html |
| S-OBAYASHI-E-023 | company_web | 大林組 | 2021-11-02 | 2021年 | full |  | 大林組およびオーク設備工業による富士防災の株式取得に関するお知らせ | https://www.obayashi.co.jp/news/detail/news20211102_1.html |
| S-OBAYASHI-E-024 | government | 国税庁 | 2026-12-06 | 現時点 | partial |  | 国税庁 法人番号公表サイト 株式会社大林組（変更履歴情報） | https://www.houjin-bangou.nta.go.jp/henkorireki-johoto.html?selHouzinNo=7010401088742 |
| S-OBAYASHI-E-025 | company_web | 大林組 | 2026 | 2025〜2026年の更新情報 | partial |  | 大林組 エンジニアリング事業（事業紹介ページ） | https://www.obayashi.co.jp/business/engineering.html |
| S-OBAYASHI-ER-001 | company_web | オーク設備工業株式会社 | 2026 | 2026-03-31時点 | full |  | オーク設備工業株式会社 会社概要 | https://www.oaksetsubi.co.jp/company/info.html |
| S-OBAYASHI-ER-002 | company_web | オーク設備工業株式会社 | 2026 | 1963-11〜2023-11 | full |  | オーク設備工業株式会社 沿革 | https://www.oaksetsubi.co.jp/company/history.html |
| S-OBAYASHI-ER-003 | company_web | オーク設備工業株式会社 | 2026 | 竣工2000〜2024 | full |  | オーク設備工業株式会社 実績紹介（竣工事例一覧） | https://www.oaksetsubi.co.jp/result/index.html |

## 査読記録の範囲と限界（35）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-OBAYASHI-E-001 | S-OBAYASHI-E-001 | partial | 197頁中の約3割程度。リスク事項、財務諸表注記、ガバナンス詳細、設備の状況の事業所別表、報酬詳細は大半未読。設備職の人数は有報から分離不能。自社開示であり独立性は低い。 |
| R-OBAYASHI-E-002 | S-OBAYASHI-E-002 | excerpt | それ以外は未読。第122期で遡及修正された値（第121期売上）と元の値が異なる点に注意。 |
| R-OBAYASHI-E-003 | S-OBAYASHI-E-003 | excerpt | 成果の個別内容は未読。 |
| R-OBAYASHI-E-004 | S-OBAYASHI-E-004 | excerpt | 個別研究成果・ガバナンスは未読。 |
| R-OBAYASHI-E-005 | S-OBAYASHI-E-005 | excerpt | 個別研究成果は未読。 |
| R-OBAYASHI-E-006 | S-OBAYASHI-E-006 | excerpt | 他は未読。 |
| R-OBAYASHI-E-007 | S-OBAYASHI-E-007 | excerpt | 他は未読。 |
| R-OBAYASHI-E-008 | S-OBAYASHI-E-008 | excerpt | 他は未読。 |
| R-OBAYASHI-E-009 | S-OBAYASHI-E-009 | partial | それ以外の節は未読。 |
| R-OBAYASHI-E-010 | S-OBAYASHI-E-010 | partial | 社会・ガバナンス系データ、大半の環境項目は未読。FY2025は速報値で保証前。エネルギー使用量表の連結/単体範囲は表上で明示が不十分。ページはHTML（3000行程度のテキスト化）で約半分を確認。 |
| R-OBAYASHI-E-011 | S-OBAYASHI-E-011 | partial | リンク先の詳細は未読。 |
| R-OBAYASHI-E-012 | S-OBAYASHI-E-012 | partial | シナリオ分析詳細表は未読。 |
| R-OBAYASHI-E-013 | S-OBAYASHI-E-013 | partial | 数値表の詳細は未読。 |
| R-OBAYASHI-E-014 | S-OBAYASHI-E-014 | full | FY2021時点の算定方法であり現行方法は未確認。 |
| R-OBAYASHI-E-015 | S-OBAYASHI-E-015 | full | 効果の実測値は同ニュース内にない（28℃は目標値）。 |
| R-OBAYASHI-E-016 | S-OBAYASHI-E-016 | full | 実運用の省エネ実測は未記載。 |
| R-OBAYASHI-E-017 | S-OBAYASHI-E-017 | full | 「世界最高レベル」等は自社主張で第三者検証なし。PUE等の実数値は本文に見当たらず。 |
| R-OBAYASHI-E-018 | S-OBAYASHI-E-018 | full | 削減量の数値（t-CO2e）は未記載。 |
| R-OBAYASHI-E-019 | S-OBAYASHI-E-019 | partial | 百年史の他の章（設計・設備部門の新展開等）は目次のみで本文未読。 |
| R-OBAYASHI-E-020 | S-OBAYASHI-E-020 | full | 1名の紹介であり一般化不可。 |
| R-OBAYASHI-E-021 | S-OBAYASHI-E-021 | partial | 1名の紹介であり一般化不可。 |
| R-OBAYASHI-E-022 | S-OBAYASHI-E-022 | partial | 論文本文は未読（題名のみ）。著者名は記録しない。 |
| R-OBAYASHI-E-023 | S-OBAYASHI-E-023 | full | 取得金額等は未確認。 |
| R-OBAYASHI-E-024 | S-OBAYASHI-E-024 | partial | 履歴の詳細は未確認。 |
| R-OBAYASHI-E-025 | S-OBAYASHI-E-025 | partial | 個別案件詳細は未読。 |
| R-GCN-E-003 | S-GCN-E-014 | partial | 題名のみで本文未読。副題行・著者行の混入可能性。題名の語は研究内容の粗い代理。 |
| R-XE-015 | S-GCN-E-013 | partial | 引用のない資料。 |
| R-XE-016 | S-GCN-E-015 | partial | 題名のみ。号の年表記はページの見出しに従う。 |
| R-XE-017 | S-GCN-E-016 | partial | 題名のみ。 |
| R-OBAYASHI-ER-001 | S-OBAYASHI-ER-001 | full | 売上高・受注高・親会社向け比率・職種別人数は掲載なし。代表者氏名は記録しない。 |
| R-OBAYASHI-ER-002 | S-OBAYASHI-ER-002 | full | 取得価格・取得後の業績推移は記載なし。自社沿革であり選択的。 |
| R-OBAYASHI-ER-003 | S-OBAYASHI-ER-003 | full | 掲載は会社が選んだ事例で、受注構成比を代表しない。各案件の担当範囲（空調・衛生の別、元請）は一覧からは不明。 |
| R-OBAYASHI-ER-004 | S-OBAYASHI-E-010 | partial | カテゴリ11の算定方法・範囲・供用年数の注記はページ上にない。FY2025は第三者保証前の速報値。削減率の基準（総量か原単位か）の注記がない。 |
| R-OBAYASHI-ER-005 | S-OBAYASHI-E-011 | partial | カテゴリ11の算定方法は本ページにも記載なし。ZEB目標表は冒頭のみ読了。 |
| R-OBAYASHI-ER-006 | S-OBAYASHI-E-018 | full | 建築主の名称、建築主の要請の有無、追加費用の負担者、削減量の絶対値は記載なし。 |

## 主張（71）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-OBAYASHI-E-001 | fact | 1892〜2026 | connections | 株式会社大林組（法人番号7010401088742、本店 東京都港区港南2-15-2）は1892年に大林芳五郎が個人企業として創業し、現法人は1936年12月設立である。 | S-OBAYASHI-E-001@p.4 【沿革】(support); S-OBAYASHI-E-024@法人基本情報(support) | 法人番号はNTAページで確認。他の関連法人（子会社）は別法人である点に注意。 |
| C-OBAYASHI-E-002 | fact | FY2025（2026-03期） | connections | 大林組グループは当社及び子会社130社・関連会社26社で構成され、報告セグメントは国内建築・海外建築・国内土木・海外土木・不動産、その他（PFI・再生可能エネルギー・ICT・金融）である。 | S-OBAYASHI-E-001@p.5 【事業の内容】(support) | 子会社数は期末時点。 |
| C-OBAYASHI-E-003 | fact | FY2025（2026-03期）、沿革は2003〜2005 | connections | 設備工事は子会社オーク設備工業（2003年に東芝空調の全株式を取得）が受注・施工し、その一部は当社が発注している。建物総合管理は大林ファシリティーズが担い、一部は当社及び大林新星和不動産が発注している。 | S-OBAYASHI-E-001@p.4-5 【沿革】【事業の内容】、p.7 【関係会社の状況】(support); S-OBAYASHI-E-023@株式取得の理由（創業1963年、2003年連結子会社化、大林グループ唯一の設備工事会社）(support) | 受注に占める当社発注比率や設備工事売上高は未確認。 |
| C-OBAYASHI-E-004 | fact | FY2025（2026-03期） | connections | 設計業務の一部は子会社の株式会社アトリエ・ジーアンドビー及び大林デザインパートナーズが当社から受注している。 | S-OBAYASHI-E-001@p.7 【関係会社の状況】営業上の取引(support) | 設備設計の担い手がこれらか当社設計本部内かは有報から分離できない。 |
| C-OBAYASHI-E-005 | fact | 2021-11 | connections | 2021年11月、大林組とオーク設備工業は消火設備工事会社の富士防災の株式を取得し、オーク設備工業の子会社とした。目的は設備工事事業領域の深化・業容拡大とサプライチェーン強化と説明されている。 | S-OBAYASHI-E-023@本文（株式取得の理由）(support) | 取得額・富士防災の売上は未確認。 |
| C-OBAYASHI-E-006 | fact | 2026-03 | connections | 宇都宮市の工場（当社設計施工）の空調ダクト・配管は、空調ダクトを新富士空調が製造、配管を日本製鉄が製造し、いずれも三機工業が設置施工しており、設置施工は大林グループ設備会社ではない外部サブコンが担っている。 | S-OBAYASHI-E-018@本文 ※1 注記(support) | この1案件のみ。グループ設備会社との分担比率は不明。 |
| C-OBAYASHI-E-007 | fact | 2012〜FY2025 | connections | 再生可能エネルギー事業は株式会社大林クリーンエナジー（2012年7月設立、当社が事業資金を貸付）等が担い、太陽光に加え風力・バイオマス・地熱の発電に取り組む。 | S-OBAYASHI-E-001@p.4-7 【沿革】【事業の内容】【関係会社の状況】(support); S-OBAYASHI-E-009@【事業の内容】(support) | 発電設備の所有形態（SPC等）の全体像は未確認。 |
| C-OBAYASHI-E-008 | fact | FY2024〜FY2030目標 | connections | 再生可能エネルギー事業の安定供給年間発電量は2024年度663,759MWh、2025年度1,013,467MWhで、2030年度目標は1,300,000MWhである。 | S-OBAYASHI-E-001@pp.19-20 KPI表(support); S-OBAYASHI-E-010@KPI一覧(support) | FY2025値は有報では実績値と表示。第三者保証の有無は未確認。 |
| C-OBAYASHI-E-009 | fact | FY2025（2026-03末） | connections | 当社は子会社の借入金及び関連会社の発電事業に関する債務等について保証を行っており、2026年3月末の大林クリーンエナジー向け保証は1,152百万円である。 | S-OBAYASHI-E-001@偶発債務注記（債務保証）(support) | 再エネ事業全体のオフバランス債務は未確認。 |
| C-OBAYASHI-E-010 | fact | FY2025 | connections | 不動産事業はFY2025に売上1,067億円・営業利益199億円で、設備投資額は賃貸事業用不動産の取得等で801億円であり、建設事業の設備投資額300億円を上回る。 | S-OBAYASHI-E-001@p.33 セグメント情報、p.44 【設備投資等の概要】(support) | 投資額は有形・無形固定資産。賃貸物件の空調設備更新費は分離不能。 |
| C-OBAYASHI-E-011 | inference | FY2025 | connections | 資本配分上、FY2025の設備投資は不動産賃貸資産が建設事業の機械・情報設備の約2.7倍（801億円/300億円）であり、建築設備の「所有・運用」に関わる投資は主に不動産事業側に現れていると解釈できる。 | S-OBAYASHI-E-001@p.44 【設備投資等の概要】(support) | 賃貸物件の建築設備更新・省エネ投資額は未開示。推論である。 |
| C-OBAYASHI-E-012 | fact | FY2025 | connections | 国内建築事業はFY2025に売上1兆1,387億円・営業利益1,040億円、海外建築は売上5,079億円・営業利益119億円で、国内建築が建設事業営業利益1,717億円の約6割を占める。 | S-OBAYASHI-E-001@p.33 セグメント情報(support) | 約6割は1,040/1,717の計算。 |
| C-OBAYASHI-E-013 | fact | 2025-12 | connections | 2025年12月、当社は米国グループ会社ウェブコー経由でGCON, LLC等3社の全株式を取得した。GCON社は米国10州で半導体製造施設の改修やコロケーター向けデータセンター建設を行い、設備工事の専門人材を多数擁するとされる。 | S-OBAYASHI-E-001@p.15 基本戦略③(support) | 取得額・GCON社の財務は未確認。 |
| C-OBAYASHI-E-014 | fact | 2018-02 | connections | データセンター向けに、直接外気冷房と煙突効果による無動力排気を組み合わせる設計技術「エコふわっとスキン」と、電源供給専用フロアを設ける「パワーインターハブ」を2018年に発表した。 | S-OBAYASHI-E-017@本文(support) | 適用実績・運用PUEは未確認。「世界最高レベル」は自社主張。 |
| C-OBAYASHI-E-015 | fact | 2025〜2026 | connections | エンジニアリング事業のページは技術分野として生産施設（プラント）、エネルギー見える化・最適化、建物デジタル化・スマートビル、環境技術を掲げ、実績に製薬・半導体製造装置メーカー・食品工場等を挙げる。 | S-OBAYASHI-E-025@事業メニュー・実績紹介(support) | 売上・利益は未分離。 |
| C-OBAYASHI-E-016 | fact | FY2025時点 | connections | 地域冷暖房（熱供給事業）を行う子会社・事業は、有報の事業の内容・関係会社の状況および検索した公開資料には確認できなかった（未確認）。 | S-OBAYASHI-E-001@p.5-7 【事業の内容】【関係会社の状況】(context) | 検索で他社DHC資料のみヒット。「記載なし」であり「事業なし」の証明ではない。関連の接続度は未確認。 |
| C-OBAYASHI-E-017 | fact | FY2015〜FY2025 | connections | 研究開発費総額は約100億円（FY2015）から177億円（FY2025）へ推移し、研究開発は国内建築等のセグメントに区分されておらず、空調・設備専用の研究費は非開示である。 | S-OBAYASHI-E-009@【研究開発活動】冒頭(support); S-OBAYASHI-E-001@p.42 【研究開発活動】、研究開発費注記(support) | 設備関連の研究費配分は未確認。 |
| C-OBAYASHI-E-018 | fact | 2023 | hvac_air | 2023年に空調用誘引ユニット「in-DUCT」を発表した。空調機送風量の約50%の周囲空気を誘引して約1.5倍（最大18,000m3/h）の混合空気とし、空調機処理風量を吹出し必要風量の約3分の2に抑え、動力不要でES CON FIELD HOKKAIDOに導入された。 | S-OBAYASHI-E-016@本文(support) | 実運用での省エネ・結露抑制の実測値は未確認。 |
| C-OBAYASHI-E-019 | fact | 2025-07 | hvac_air | 2025年7月、当社は施工済みの空調用ダクトに高圧ファン型モービルクーラー（日本橋のオフィスビル新築で4台）を接続し、電動ダンパーで階ごとに冷風を切替える仮設全館空調「涼人」を適用した。目標は猛暑日でも作業エリア室温28℃程度である。 | S-OBAYASHI-E-015@本文（プロジェクトの概要・特長）(support); S-OBAYASHI-E-001@p.43 【研究開発活動】⑤(support) | 効果実測・追加エネルギー費用・誰が費用を負担するかは未確認。 |
| C-OBAYASHI-E-020 | fact | 2025 | hvac_air | 当社はWBGT値25以上または気温31℃以上の現場で連続作業を最大50分、休憩10分とするルールを設け、2025年6月施行の改正労働安全衛生規則による熱中症対策の義務化（体制整備・手順作成・周知）を背景に仮設空調を試行した。 | S-OBAYASHI-E-015@本文（背景・WBGT運用）(support) | 規制の一般的遵守水準との比較は未確認。 |
| C-OBAYASHI-E-021 | fact | 1965〜1966 | hvac_air | 技術研究所は1965年12月に東京都清瀬市で開設され、第1期に音響・空調実験棟を含み、回転式空調実験室を有した。研究所報は1966年（昭和41年）に創刊された。 | S-OBAYASHI-E-001@p.4 【沿革】(support); S-OBAYASHI-E-019@技術研究所の新設と技術開発(support) | 現在の施設構成は未確認。 |
| C-OBAYASHI-E-022 | fact | 2018〜2025 | hvac_air | 技術研究所報No.81〜90（2017〜2026年）の題名には、居室内除菌カートの性能評価（No.82）、壁面沈着を考慮した室内ガス濃度場予測（No.83）、窓開け換気による現場詰所の感染リスク低減・換気回路網を用いたエアフロースクリーンモデル（No.86）、室内漏洩水素ガスの挙動（No.89）など換気・室内空気質系の研究が含まれる。 | S-OBAYASHI-E-022@No.82/83/86/89 目次(support) | 題名のみで内容・成果は未確認。号の割当は目次区切りからの判断。 |
| C-OBAYASHI-E-023 | fact | 収集範囲 | hvac_air | 今回開いた資料（有報、技術研究所報No.81〜90の題名、ニュースリリース、採用ページ）には、大林組自社の電気集塵（静電式集塵）技術や、クリーンルーム空調の自社要素技術に関する記述は確認できなかった。 | S-OBAYASHI-E-022@題名を「集じん」「集塵」で検索し該当なし(context); S-OBAYASHI-E-025@事業紹介ページ本文（クリーンルームの語なし）(context) | 特許・J-STAGE・過去号は未調査（W2以降）。未確認であり「無い」とは言えない。 |
| C-OBAYASHI-E-024 | fact | 2020年代 | hvac_air | エンジニアリング事業の実績見出しに無菌製剤棟（製薬）、mRNA原薬製造工場、半導体製造装置メーカー事業所、食品工場が挙がり、設備設計職の採用インタビューでは半導体工場プロジェクトの設備設計への参加が語られている。 | S-OBAYASHI-E-025@実績紹介(support); S-OBAYASHI-E-020@成長の実感（入社5年目の半導体工場PJ）(support) | 空調・清浄度の具体仕様は未確認。 |
| C-OBAYASHI-E-025 | fact | FY2015 | thermal | 建設現場の暑さ指数を複数点で連続測定・一括管理する「暑さ指数ウォッチャー」を開発していた（第112期、FY2015）。 | S-OBAYASHI-E-009@【研究開発活動】(1)①(support) | 普及実績は未確認。 |
| C-OBAYASHI-E-026 | fact | 2020〜2021 | thermal | 技術研究所報には暑熱環境下の建設作業員の心拍数に関する研究がNo.84（2020）とNo.85（2021）に見られる。 | S-OBAYASHI-E-022@No.84, No.85 目次(support) | 内容は未確認。 |
| C-OBAYASHI-E-027 | fact | FY2025 | thermal | 多機能舗装「ハイドロペイブ」の神戸市での公道実証で、歩道部の路面温度が従来舗装より約6℃低下した。 | S-OBAYASHI-E-001@p.42 【研究開発活動】③(support) | 実証期間・気象条件は未確認。都市熱環境（屋外）側の接続。 |
| C-OBAYASHI-E-028 | fact | 2019〜2025 | thermal | 研究所報には分岐管方式地中熱交換器の性能評価手法（No.88、2024年）、薄肉型下水熱利用システム（No.83、2019年）、放射空調標準解法による熱性能評価（No.89、2025年）が見られる。 | S-OBAYASHI-E-022@No.83/88/89 目次(support) | 事業化・案件適用は未確認。 |
| C-OBAYASHI-E-029 | fact | FY2015 | thermal | スマートシティのエネルギーシステム設計支援ツール「エコナビ（シティ版）」（FY2015）は、エリア内複数建物の電気・熱融通や分散型電源導入を評価対象とする。 | S-OBAYASHI-E-009@【研究開発活動】(1)⑧(support) | 地域冷暖房の事業そのものではなく設計支援ツール。適用実績は未確認。 |
| C-OBAYASHI-E-030 | fact | FY2024〜FY2030目標 | energy | 設計施工案件のZEB化率は2024年度55%、2025年度69%（目標50%以上）で、2030年度に100%を目標とする。ZEB化率にはZEB認証を取得していないZEB水準の案件も含まれる。 | S-OBAYASHI-E-001@p.20 KPI表(support); S-OBAYASHI-E-010@ZEB関連KPI表 ※3(support) | ZEB化の定義はZEBプランナー基準（要確認）。実運用エネルギーでの達成は未確認。 |
| C-OBAYASHI-E-031 | fact | FY2022〜FY2025 | energy | 設計施工案件のZEB認証件数は2024年度9件、2025年度15件（目標7件）で、ZEB相当受注実績は2022〜2025年度に9・10・12・32件と推移している。 | S-OBAYASHI-E-010@ZEB関連KPI表(support) | ZEB相当は認証外を含む。FY2025は300m2未満14件・同〜2,000m2未満8件・2,000m2以上10件。 |
| C-OBAYASHI-E-032 | fact | FY2021〜FY2025 | energy | ESGデータブックの設計延べ面積は2021〜2025年度に1,127・1,065・733・601・503千m2と推移する。 | S-OBAYASHI-E-010@ZEB関連KPI表（設計延べ面積）(support) | 指標の定義（ZEBプランナー対象設計か等）は未確認。解釈に注意。 |
| C-OBAYASHI-E-033 | fact | FY2021〜FY2025 | energy | 当社施工段階のエネルギー使用量は2021年度3,223TJから2025年度2,845TJに減少し、その約96%は建設現場である。電力使用量は2025年度115,313MWhで、再エネ使用量も同値と表示されている。 | S-OBAYASHI-E-010@環境データ（エネルギー・電力・再エネ使用量）(support) | FY2025は第三者保証前。範囲の連結/単体は要確認。 |
| C-OBAYASHI-E-034 | fact | FY2024、2025-12発表 | energy | 国内使用電力の再エネ導入は2024年度に実質100%を達成したと発表され、手段はFIT非化石証書の購入等で、今後はインターナルカーボンプライシングによる評価とオフサイトPPAによる中長期確保を進め、2030年度までにグループ全体で完了を目指す。 | S-OBAYASHI-E-013@本文(support) | 証書調達量・費用は未確認。 |
| C-OBAYASHI-E-035 | inference | FY2021〜FY2025 | energy | Scope2は単体で2021年度50.8千t-CO2から2025年度0.0千t-CO2へ低下する一方、電力使用量は2021年度108,079MWhから2025年度115,313MWhへ増えており、Scope2の低下は需要削減ではなく環境価値（証書・再エネ電力）の調達によると解釈できる。 | S-OBAYASHI-E-010@Scope別CO2排出量（単体）、電力使用量表(support); S-OBAYASHI-E-013@FIT非化石証書の購入(support) | ロケーション基準Scope2は未開示。電力使用量範囲が単体か否かは未確認。推論。 |
| C-OBAYASHI-E-036 | fact | FY2024〜FY2030目標 | energy | SBTの認定を2022年10月に取得し、2030年度までに2019年度比でScope1+2を46.2%、Scope3を27.5%削減する目標を掲げる。2025年度実績はScope1+2が▲25.8%（速報）で、Scope3は有報では「算定中」、ESGデータブック速報では▲28.1%と記載されている。 | S-OBAYASHI-E-001@p.20 KPI表(support); S-OBAYASHI-E-010@KPI一覧(support) | 有報（算定中）とデータブック（▲28.1%）の記載時点の差。保証前速報。 |
| C-OBAYASHI-E-037 | fact | FY2024〜FY2026目標 | energy | 当社グループ保有の国内賃貸オフィスビルへの再エネ電力導入率は2024年度90%・2025年度97%（全賃貸物件の導入率も同値）で、賃貸オフィスは2026年度に100%を目標とする。 | S-OBAYASHI-E-001@p.20 KPI表(support) | 電力調達方式（証書/PPA等）は未確認。 |
| C-OBAYASHI-E-038 | fact | FY2025 | energy | 技術研究所屋上でアイシンと共同し、取り外し式工法によるペロブスカイト太陽電池の実証を開始した。 | S-OBAYASHI-E-001@p.42 【研究開発活動】④(support) | 発電量実績は未確認。 |
| C-OBAYASHI-E-039 | fact | FY2025 | energy | 取締役の中長期業績連動株式報酬の業績指標にCO2排出削減量を含むESG指標が採用されている。 | S-OBAYASHI-E-012@ガバナンス（報酬）の記述(support) | 配分比率・達成水準は未確認。 |
| C-OBAYASHI-E-040 | fact | FY2025（保証前） | wlc | 連結のCO2排出量は2025年度に総排出量5,148.2千t-CO2のうちScope3が4,867.9千t-CO2、さらにカテゴリ11（販売した製品の使用）が3,306.9千t-CO2で、Scope1は258.4、Scope2は21.9千t-CO2である（速報値）。 | S-OBAYASHI-E-010@Scope別CO2排出量（連結）表(support) | 第三者保証前。算定範囲はグループ全社。 |
| C-OBAYASHI-E-041 | inference | FY2025 | wlc | FY2025の連結Scope3のうちカテゴリ11は約68%（3,306.9/4,867.9）を占め、大林組の排出構造の大半は引き渡した建物の運用時エネルギー（空調・換気・照明等）に由来する推計であり、空調等の設備性能が最大の排出変数と位置づく。 | S-OBAYASHI-E-010@Scope別CO2排出量（連結）表(support) | カテゴリ11は原単位に基づく推計で、個別建物の実測ではない。推論。 |
| C-OBAYASHI-E-042 | fact | FY2021〜FY2025 | wlc | 連結Scope3カテゴリ11は2021〜2025年度に1,345.2・973.4・1,996.9・3,374.4・3,306.9千t-CO2と大きく変動し、カテゴリ1（購入した製品・サービス）は1,724.8・2,809.8・1,751.8・1,144.3・1,121.5千t-CO2と推移する。当社は設計施工案件の受注量や竣工案件数により排出量が変動すると説明している。 | S-OBAYASHI-E-010@Scope別CO2排出量（連結）表(support); S-OBAYASHI-E-011@脱炭素の方針・実績文章（竣工案件が多い年度は排出量が多い）(support) | FY2025は速報。カテゴリ1とカテゴリ11の変動が逆位相で動く要因（算定基礎の違い）は未確認。 |
| C-OBAYASHI-E-043 | fact | FY2021算定 | wlc | Scope3カテゴリ11の算定方法（FY2021時点）は、自社設計施工物件の建物用途別施工面積×用途別単位面積当たりエネルギー使用量原単位×供用年数35年である。カテゴリ1は主要資材調達重量×物量原単位である。 | S-OBAYASHI-E-014@算定表（カテゴリ1・11）(support) | 現行（2025年度）の算定方法は未確認。 |
| C-OBAYASHI-E-044 | inference | FY2021算定方法に基づく推論 | wlc | カテゴリ11が用途別の面積原単位と固定の供用年数35年で算定されるなら、個別建物のZEB化や空調設備の実効率改善は排出量に反映されにくく、排出量は竣工面積に主に追随する可能性がある。 | S-OBAYASHI-E-014@算定表（カテゴリ11）(support); S-OBAYASHI-E-011@竣工案件が多い年度は排出量が多くなる(support) | 現行の算定で用途別原単位にZEB化が反映されるかは未確認。推論であり反証可能。 |
| C-OBAYASHI-E-045 | fact | 2026-03 | wlc | 2026年3月、日本製鉄のGXスチール「NSCarbolex Neutral」を用いた空調ダクト・配管を、当社設計施工の宇都宮市の工場に国内初適用し、鋼材製造に起因するGHG排出を約7割削減するとした。削減量は日本鉄鋼連盟のガイドライン等に基づく第三者認証の削減量を製品に配分する方式である。 | S-OBAYASHI-E-018@本文（取り組みと効果、NSCarbolex Neutralについて）(support) | 絶対量（t-CO2e）、建物全体のWLCに占める割合、追加コストの負担者は未確認。 |
| C-OBAYASHI-E-046 | fact | FY2025 | wlc | 低炭素型材料として、セメントの75%を高炉スラグ微粉末に置換して製造時CO2を67%削減する「クリーンクリートPC床版」、およびセメント使用の一部に高炉スラグ微粉末を用い製造時CO2を約50%削減する「ユニバーサルクリートGX」を開発した。 | S-OBAYASHI-E-001@p.42-43 【研究開発活動】①⑦(support) | 削減率は従来材料比で、LCA境界は材料製造時。適用量は未確認。 |
| C-OBAYASHI-E-047 | fact | 2025〜2030 | wlc | 建物計画の初期段階でCO2排出削減効果とコストを比較検証できる「カーボンデザイナー E-CO BUILDER」等のシステム開発を進め、2030年度に設計施工案件の100%ZEB化を目指すとしている。 | S-OBAYASHI-E-011@ZEB・ZEH-Mの推進・拡大(support) | ツールの算定境界（運用のみか、資材含むWLCか）は未確認。 |
| C-OBAYASHI-E-048 | fact | 2026-03時点 | people_roles | 執行役員の職名には、設計本部長（常務執行役員）、エンジニアリング本部長、技術本部技術研究所長（兼技術本部副本部長）、大阪本店建築事業部副事業部長（建築設備担当）兼営業総本部副本部長、ロボティクス生産本部長が含まれる。 | S-OBAYASHI-E-001@【役員の状況】執行役員一覧（職名のみ）(support) | 氏名は記録しない（役員は公開情報だが職名のみで十分）。設備担当役員の権限範囲は未確認。 |
| C-OBAYASHI-E-049 | fact | 入社2020〜2025年頃 | people_roles | 設備設計職の2020年入社者（機械系専攻・医工学修了）は設計本部設備設計第一部で衛生・消火・空調・電気設備の設計に従事し、入社5年目に半導体工場プロジェクトへ全国から集まった設計メンバーの一員として参加し、設計と現場が一体となるジョブローテーションを強みとして挙げている。 | S-OBAYASHI-E-020@現在の仕事・成長の実感・大林組の強み(support) | 1名の語りで代表性なし。採用広報で選択的。 |
| C-OBAYASHI-E-050 | fact | 2018〜現在 | people_roles | 設備設計職の中途入社者（2018年入社）は前職でサブコンの実施設計と設計事務所を経験し、入社以来設備設計部で衛生・空調の設計・設計監理に従事、プール施設を経て東京都心の超高層複合ビルの設備設計チームを率いるとされる。 | S-OBAYASHI-E-021@前職での経験・現在の仕事(support) | 1名の語りで代表性なし。 |
| C-OBAYASHI-E-051 | fact | FY2025 | people_roles | 当社（提出会社）の従業員は2026年3月末で9,472人、平均年齢42.0歳、平均勤続15.9年、平均年間給与12,393,648円（前年度比8.7%増）で、連結従業員は18,031人である。設備職・設計職の人数は有報で分離開示されていない。 | S-OBAYASHI-E-001@【従業員の状況】(support) | 設備関連職種の人数・年齢構成は未確認。 |
| C-OBAYASHI-E-052 | fact | 収集範囲 | people_roles | 今回開いた採用ページ（設備設計職2名のインタビュー）には、建築設備士・管工事施工管理技士・エネルギー管理士等の資格名の記載は確認できなかった。 | S-OBAYASHI-E-020@本文（資格の語の検索で該当なし）(context); S-OBAYASHI-E-021@本文（同上）(context) | 求人サイト（未開示取得）には資格を歓迎条件とする記載が検索結果にあるが、本タスクでは未開封のため根拠にしない。資格の位置づけは未確認。 |
| C-OBAYASHI-E-053 | fact | 2026-03時点 | people_roles | 取締役会長（創業者と同姓の大林剛郎）が取締役会議長を務め、社長（CEO）と議長を分離している。同氏は大株主上位5位で2.46%（16,944千株）を保有する。社内取締役4名・社外取締役5名で、取締役会は社外取締役が過半数である。 | S-OBAYASHI-E-001@【コーポレート・ガバナンスの状況】、p.49 【大株主の状況】(support) | 創業家との血縁関係は有報の文面だけでは断定できない（未確認）。議長の技術判断への関与は未確認。 |
| C-OBAYASHI-E-054 | fact | 2026-03時点 | people_roles | 大株主上位は信託銀行・海外カストディアンが占め（日本マスタートラスト信託銀行15.51%、日本カストディ銀行7.26%等）、上位10名の合計は39.44%で、特定の親会社・支配株主は示されていない。 | S-OBAYASHI-E-001@p.49 【大株主の状況】(support) | 信託口の実質保有者は不明。 |
| C-OBAYASHI-E-055 | fact | 1958〜2022 | people_roles | 当社は東証プライム上場で、1958年に大阪証券取引所、1960年に東京証券取引所に上場した。 | S-OBAYASHI-E-001@p.4 【沿革】(support) | 証券コードは本タスクで有報本文から未確認（identity.jsonではnull）。 |
| C-GCN-E-006 | fact | FY2021〜FY2025 | wlc,energy | 大林組ESGデータブックによれば、単体の設計施工建物の設計延べ面積はFY2021〜FY2025に1,127・1,065・733・601・503千m2と減少し、同期間の連結Scope3カテゴリ11は1,345.2・973.4・1,996.9・3,374.4・3,306.9千t-CO2と増加した。設計施工案件の運用時CO2排出削減量は22・16・12・6.7・14千t-CO2/年、削減率は32.3・26.0・32.7・41.0・44.0%。Scope別表の算定範囲は「国内外のすべてのグループ会社」である。 | S-OBAYASHI-E-010@設計施工建物（単体）表、Scope別CO2排出量（連結）表と注記※2(support) | カテゴリ11の現行算定方法（範囲・供用年数）はFY2021の35年以外未確認。 |
| C-GCN-E-007 | inference | FY2021〜FY2025 | wlc,model | 大林組の連結カテゴリ11は単体設計施工の設計延べ面積と強い負相関（r=−0.94、n=5）、連結売上高と強い正相関（r=0.97）を示し、設計延べ面積当たりでは1.19t/m2（FY2021）から6.57t/m2（FY2025）へ5.5倍となる。FY2023以降のカテゴリ11は単体設計施工建物の竣工規模ではなく、グループ（海外含む）規模または算定範囲・方法の変更に追随していると推定される。 | S-OBAYASHI-E-010@同上（RUN-GCN-E-01の入力）(support); S-OBAYASHI-E-014@カテゴリ11算定方法（FY2021：自社設計施工物件の用途別施工面積×原単位×35年）(contradict) | n=5。竣工面積ではなく設計延べ面積を代理に使用。海外子会社の竣工面積は未取得。 |
| C-GCN-E-015 | fact | FY2021 | connections | 大林組FY2021（第118期）の有報は、国内建築事業の大規模工事複数件の工事損失引当金計上で国内建築が営業損失89億円となったとし、監査上の主要な検討事項は鉄骨等の建設資材価格上昇・労務単価を見積りの不確実性として挙げ、設備工事価格への言及は抽出範囲では見られない。 | S-OBAYASHI-E-004@【経営成績等の状況の概要】（国内建築事業）、監査報告書「監査上の主要な検討事項」(support) | pdftotextの段組で文が分断され、語の不在は完全には保証できない。 |
| C-GCN-E-016 | estimate | 1990〜2025 | hvac_air,model | 大林組技術研究所報No.41〜90（1990〜2025年）の題名では、土壌VOC汚染浄化の研究が2000〜2002年に4件（土壌汚染対策法2003年施行の前）、2004〜2006年に3件現れ、室内のシックハウス・空気質を主題とする題名は2003年前後（2000〜2006年）に見られず2018年以降に現れる。除菌・感染関連は2015年（マルチミスト）から、暑熱下の作業員心拍研究は2020・2021年に現れ、ZEBを題名に含む論文は確認されない。 | S-GCN-E-014@No.51〜60題名(support); S-GCN-E-015@No.61〜70題名(support); S-GCN-E-016@No.71〜80題名(support); S-OBAYASHI-E-022@No.81〜90題名(support) | 題名の語に依存し、本文・社外発表（学会）を含まない。件数が0〜4と極少。 |
| C-OBAYASHI-ER-001 | fact | FY2021〜FY2025 | wlc,model | 大林組単体のScope3カテゴリ11（販売した製品の使用）は2021〜2025年度に1,212.3・855.1・1,758.8・2,924.6・2,866.1千t-CO2で、連結カテゴリ11（1,345.2・973.4・1,996.9・3,374.4・3,306.9千t-CO2）に占める割合は90.1・87.8・88.1・86.7・86.7%である。 | S-OBAYASHI-E-010@Scope別CO2排出量（単体）表 Scope3カテゴリ11行、Scope別CO2排出量（連結）表 同行(support) | FY2025は第三者保証前の速報値。単体の算定範囲（設計施工のみか施工全体か）は注記なし。 |
| C-OBAYASHI-ER-002 | inference | FY2021〜FY2025 | wlc,model | 連結と単体の差（単体以外のグループ会社分）のカテゴリ11は132.9→440.8千t-CO2と増えたが、2021→2025年度の連結カテゴリ11の増加1,961.7千tのうち84%（1,653.8千t）は単体で生じた。単体カテゴリ11÷単体設計延べ面積は1.08・0.80・2.40・4.87・5.70t/m2で、両者の相関はr=−0.94（n=5）である。したがってカテゴリ11の急増は海外子会社を含むグループ規模の拡大ではなく、単体の算定対象・方法または単体の竣工コホート（設計延べ面積では代理できない）で生じている。 | S-OBAYASHI-E-010@Scope別CO2排出量（単体）表・（連結）表、設計施工建物（単体）表 設計延べ面積(support); S-OBAYASHI-E-014@算定表（カテゴリ11：自社設計施工物件の用途別施工面積×原単位×35年、FY2021）(context) | n=5。設計延べ面積は当年の設計量で竣工面積ではなく、時間遅れ（設計→竣工2〜4年）を含む。現行の算定方法は未確認。 |
| C-OBAYASHI-ER-003 | fact | FY2021〜FY2025 | energy | 単体のScope2は2021〜2025年度に50.8・12.7・3.3・0.7・0.0千t-CO2（うち建設現場は41.7・10.9・0.0・0.0・0.0）で、単体の再生可能エネルギー使用量は822・63,084・111,864・117,667・115,313MWhと2023年度以降は電力使用量（111,864・117,667・115,313MWh）と同値である。電力使用量は2021年度108,079MWhから増加した。 | S-OBAYASHI-E-010@Scope別CO2排出量（単体）表 Scope2行、エネルギー表 電力使用量・再生可能エネルギー使用量行(support) | エネルギー表の範囲（単体）は表題からの判断。再エネの内訳（証書/PPA/自家発）は表にない。FY2025は速報。 |
| C-OBAYASHI-ER-004 | fact | FY2021〜FY2025 | energy | 連結Scope1は2021〜2025年度に280.4・234.8・246.7・271.1・258.4千t-CO2、連結Scope2は89.5・51.4・24.5・20.1・21.9千t-CO2、単体Scope1は150.7・132.9・137.3・129.8・119.4千t-CO2（うち建設現場149.0・131.7・136.4・129.5・119.1）である。単体の軽油使用量は55・50・52・49・48千klである。オフィス（単体）のCO2排出量は5.5・4.6・4.2・1.0・0.3千t-CO2である。 | S-OBAYASHI-E-010@Scope別CO2排出量（連結）表・（単体）表 Scope1・2行、エネルギー表 軽油使用量行、オフィス（単体）表(support) | FY2025は速報。連結の範囲は国内外の全グループ会社（注記※2）。 |
| C-OBAYASHI-ER-005 | inference | FY2021〜FY2025 | energy,model | Scope1+2の前年度比は連結で−22.6・−5.2・+7.4・−3.7%、単体で−27.7・−3.4・−7.2・−8.5%である。連結2021→2022年度の減少83.7千tのうち38.1千tはScope2（単体の再エネ使用量が822→63,084MWhへ増えた年度）、残りはScope1の減少である。連結2023→2024年度の+7.4%は単体以外のグループ会社のScope1が109.4→141.3千t（+29%）増えたことによるが、同年度の資産取得・算定範囲変更の開示は今回読んだ範囲では確認できない（未確認）。単体2024→2025年度の−8.5%は軽油使用量の−2%を上回り、同年度に軽 | S-OBAYASHI-E-010@Scope別表（連結・単体）、エネルギー表(support); S-OBAYASHI-E-011@Scope1削減策（2025年度は利用実績が前年度から増加）(support) | 差分は表記値の丸めを含む。グループ会社側の増加要因は未確認。軽油使用量に代替燃料が含まれるかは不明。 |
| C-OBAYASHI-ER-006 | fact | FY2021〜FY2025 | energy | 建設現場（単体）のCO2排出量は2021〜2025年度に191・143・136・130・119千t-CO2、単位施工高当たり排出量は14・11・9・8・8t-CO2/億円、2019年度比削減率は−1.4・24.2・27.0・36.5・25.2%と記載されている。建設段階の排出源比率は軽油が約73〜76%、電力が約22〜27%（2021〜2024年度）である。 | S-OBAYASHI-E-010@建設現場（単体）表(support) | 削減率が総量基準か原単位基準かの注記はない。FY2025の排出源比率は空欄。 |
| C-OBAYASHI-ER-007 | inference | FY2021〜FY2025 | energy,wlc | 建設現場（単体）の2025年度削減率25.2%は排出量の減少（130→119千t）と逆方向に縮小している。削減率から逆算した2019年度基準値は2021〜2023年度の記載で約186〜189千tだが、2024年度は約205千t、2025年度は約159千tとなり、基準値・算定基準の変更または速報値の不整合が示唆される。原因は未確認である。 | S-OBAYASHI-E-010@建設現場（単体）表(support) | 表記値の丸めで±数千tの誤差がある。削減率が原単位基準なら逆算は成立しない（その場合も2024→2025の方向不整合は残る）。 |
| C-OBAYASHI-ER-008 | fact | FY2021〜FY2025 | wlc,energy | 設計施工建物（単体）のCASBEE Aランク以上の件数は2021〜2025年度に10・19・13・11・15件、LEED認証取得件数は0・1・1・0・1件である。運用時CO2排出削減量・削減率は「CASBEEにより算出された運用時CO2排出量の平均削減量および平均削減率」と注記され、ZEB相当受注実績は令和7年度ZEBプランナー（フェーズ2）実績報告の手引きに基づく。 | S-OBAYASHI-E-010@設計施工建物（単体）表、注記※3〜※7(support) | CASBEEは設計段階の評価で運用実測ではない。 |
| C-OBAYASHI-ER-009 | fact | 2025〜2026 | wlc,energy,connections | 大林組は温室効果ガス削減目標のうちScope3の対象をカテゴリ1および11とし、「設計施工案件の受注量や建物の環境性能を自社でコントロールできない部分もあり、竣工案件が多い年度は排出量が多くなっています」と説明している。低炭素資材の利用促進と研究開発投資の促進のためインターナルカーボンプライシング（設定単価10,000円/t-CO2）を導入し、クリーンクリートの累積打設量は2025年度末で47.9万m3、新築工事の電炉鉄骨使用率30%を目標とする。再エネ電力導入率は国内単体で2024・2025年度100%、国内グループ会社と海外の実績欄は空欄である。 | S-OBAYASHI-E-011@温室効果ガス排出削減目標 注記※2、現状分析および課題（Scope3）、Scope3削減策（カテゴリー1、ICP設定単価(support) | ICPの適用対象・社内取引額は未開示。空欄が未算定か0かは不明（欠測としてゼロ扱いしない）。 |
| C-OBAYASHI-ER-010 | fact | 2026-03 | wlc,connections | GXスチール空調ダクト・配管の適用について、大林組は「建築設備におけるGHG排出量削減の検討を進める中で、GX資材への代替が可能であり、一定の削減効果が見込める空調ダクトおよび配管の採用を決定しました」と自社を主語に説明し、本件を「第一弾」、効果を自社Scope3（カテゴリ1）の削減への寄与と位置づけている。NSCarbolex Neutralは日本製鉄が自らコストを負担して創出した削減量を任意の製品に配分する方式である。建築主の名称・要請の有無・追加費用の負担者は記載がない。 | S-OBAYASHI-E-018@取り組みと効果、NSCarbolex Neutralについて、注記※1(support) | 1案件のみ。建築主側の資料は未確認。 |
| C-OBAYASHI-ER-011 | fact | 1963〜2026 | connections,people_roles,hvac_air | オーク設備工業は1963年11月に東芝商事の関係会社として設立され、1980年に地域会社を統合して全国規模の空調工事会社「東芝空調」となり、2003年7月に大林グループの傘下に入って商号を変更した。2004年に一級建築士事務所を登録し、2021年11月に大林組と共同出資で富士防災を子会社化した。資本金3億円、従業員284名（2026年3月31日）で、管工事業・建築工事業・電気工事業（特定）の大臣許可を持ち、営業種目に空気調和・恒温恒湿・冷凍冷蔵、クリーンルーム・各種プラント、給排水衛生・消火の設計・監理・工事請負を掲げる。 | S-OBAYASHI-ER-001@会社概要表(support); S-OBAYASHI-ER-002@沿革表(support) | 売上高・受注高・大林組向け比率は掲載なし。 |
| C-OBAYASHI-ER-012 | estimate | 2000〜2024 | connections,hvac_air | オーク設備工業の実績紹介に掲載された75件（竣工2000〜2024年）は事務所・商業・物流・教育・医療が中心で、生産・研究施設は14件、そのうち半導体製造関連は東芝系譜の顧客の3件（加賀東芝エレクトロニクス新製造棟2007年、キオクシア四日市工場第5製造棟2011年・第6製造棟2018年）であり、コロケーション型データセンターの掲載はない。2021年以降竣工の掲載は7件である。 | S-OBAYASHI-ER-003@実績紹介一覧（用途・竣工年）(support) | 掲載は選択的で受注構成を代表しない。担当範囲は不明。 |

## 数値（58）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-057 | share_price_first_available_monthly_close | 2000-01-31 | 312.0 | JPY | listed share (ticker 1802.T) | S-CORE-015@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-058 | share_price_latest_monthly_close | 2026-12-04 | 3459.0 | JPY | listed share (ticker 1802.T) | S-CORE-015@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-059 | share_price_max_drawdown_monthly | 2006-02-28→2009-10-31 | -0.6994 | ratio | listed share (ticker 1802.T) | S-CORE-015@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-060 | share_price_cagr_ex_dividend | 2000-01-31〜2026-12-04 | 0.0938 | ratio/yr | listed share (ticker 1802.T) | S-CORE-015@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-OBAYASHI-E-001 | net_sales | FY2025 (2025-04-01〜2026-03-31) | 2586258 | 百万円 | 連結 | S-OBAYASHI-E-001@p.2 主要な経営指標等 | J-GAAP、原値 |
| M-OBAYASHI-E-002 | operating_income | FY2025 (2025-04-01〜2026-03-31) | 1946 | 億円 | 連結 | S-OBAYASHI-E-001@p.33 経営成績（本文） | 日本基準、原値（億円未満四捨五入） |
| M-OBAYASHI-E-003 | rd_expense | FY2015 (2015-04-01〜2016-03-31) | 100 | 億円 | 連結 | S-OBAYASHI-E-009@【研究開発活動】冒頭 | 「約100億円」の概数 |
| M-OBAYASHI-E-004 | rd_expense | FY2016 (2016-04-01〜2017-03-31) | 105 | 億円 | 連結 | S-OBAYASHI-E-008@【研究開発活動】冒頭 | 「約105億円」の概数 |
| M-OBAYASHI-E-005 | rd_expense | FY2018 (2018-04-01〜2019-03-31) | 123 | 億円 | 連結 | S-OBAYASHI-E-005@【研究開発活動】冒頭 | 「約123億円」の概数 |
| M-OBAYASHI-E-006 | rd_expense | FY2019 (2019-04-01〜2020-03-31) | 137 | 億円 | 連結 | S-OBAYASHI-E-006@【研究開発活動】冒頭 | 「約137億円」の概数 |
| M-OBAYASHI-E-007 | rd_expense | FY2020 (2020-04-01〜2021-03-31) | 136 | 億円 | 連結 | S-OBAYASHI-E-007@【研究開発活動】冒頭 | 「約136億円」の概数 |
| M-OBAYASHI-E-008 | rd_expense | FY2021 (2021-04-01〜2022-03-31) | 158 | 億円 | 連結 | S-OBAYASHI-E-004@【研究開発活動】冒頭 | 億円単位 |
| M-OBAYASHI-E-009 | rd_expense | FY2023 (2023-04-01〜2024-03-31) | 165 | 億円 | 連結 | S-OBAYASHI-E-003@【研究開発活動】冒頭 | 億円単位 |
| M-OBAYASHI-E-010 | rd_expense | FY2024 (2024-04-01〜2025-03-31) | 163 | 億円 | 連結 | S-OBAYASHI-E-002@【研究開発活動】冒頭 | 億円単位 |
| M-OBAYASHI-E-011 | rd_expense | FY2025 (2025-04-01〜2026-03-31) | 17790 | 百万円 | 連結 | S-OBAYASHI-E-001@研究開発費注記（販管費中の研究開発費総額） | 日本基準、原値。FY2024は16,393百万円 |
| M-OBAYASHI-E-012 | capex_construction | FY2025 (2025-04-01〜2026-03-31) | 300 | 億円 | セグメント建設事業 | S-OBAYASHI-E-001@p.44 【設備投資等の概要】 | 有形・無形固定資産、消費税抜き |
| M-OBAYASHI-E-013 | capex_real_estate | FY2025 (2025-04-01〜2026-03-31) | 801 | 億円 | セグメント不動産事業 | S-OBAYASHI-E-001@p.44 【設備投資等の概要】 | 賃貸事業用不動産の取得等、消費税抜き |
| M-OBAYASHI-E-014 | employees_consolidated | FY2025 (2026-03-31現在) | 18031 | 人 | 連結 | S-OBAYASHI-E-001@【従業員の状況】 | 臨時従業員3,598人は外数 |
| M-OBAYASHI-E-015 | employees_company | FY2025 (2026-03-31現在) | 9472 | 人 | 単体（提出会社） | S-OBAYASHI-E-001@【従業員の状況】 | 臨時従業員1,133人は外数 |
| M-OBAYASHI-E-016 | average_age_company | FY2025 (2026-03-31現在) | 42.0 | 歳 | 単体（提出会社） | S-OBAYASHI-E-001@【従業員の状況】 | 原値 |
| M-OBAYASHI-E-017 | average_annual_salary_company | FY2025 (2025-04-01〜2026-03-31) | 12393.648 | 千円 | 単体（提出会社） | S-OBAYASHI-E-001@【従業員の状況】 | 12,393,648円を千円換算 |
| M-OBAYASHI-E-018 | average_annual_salary_company | FY2015 (2015-04-01〜2016-03-31) | 9150.379 | 千円 | 単体（提出会社） | S-OBAYASHI-E-009@【従業員の状況】 | 9,150,379円を千円換算。名目 |
| M-OBAYASHI-E-019 | zeb_rate_design_build | FY2025 (2025-04-01〜2026-03-31) | 69 | % | 設計施工案件 | S-OBAYASHI-E-001@p.20 KPI表 | ZEB認証外のZEB水準を含む。2024年度は55% |
| M-OBAYASHI-E-020 | zeb_certified_count | FY2025 (2025-04-01〜2026-03-31) | 15 | 件 | 設計施工案件 | S-OBAYASHI-E-001@p.20 KPI表 | ZEB認証件数（目標7件） |
| M-OBAYASHI-E-021 | zeb_equivalent_orders | FY2025 (2025-04-01〜2026-03-31) | 32 | 件 | ZEBプランナー実績 | S-OBAYASHI-E-010@ZEB関連KPI表 | 認証外を含む。規模別14/8/10件の合計と一致 |
| M-OBAYASHI-E-022 | renewable_generation_annual | FY2025 (2025-04-01〜2026-03-31) | 1013467 | MWh | 再エネ事業 | S-OBAYASHI-E-001@p.20 KPI表 | 安定供給年間発電量。2030年度目標1,300,000MWh |
| M-OBAYASHI-E-023 | co2_total_consolidated | FY2025 (2025-04-01〜2026-03-31) | 5148200 | t-CO2e | 連結 | S-OBAYASHI-E-010@Scope別CO2排出量（連結） | 千t-CO2表記5,148.2×1000。速報値（第三者保証前） |
| M-OBAYASHI-E-024 | co2_scope3_consolidated | FY2025 (2025-04-01〜2026-03-31) | 4867900 | t-CO2e | 連結 | S-OBAYASHI-E-010@Scope別CO2排出量（連結） | 千t換算。速報値 |
| M-OBAYASHI-E-025 | co2_scope3_cat11_consolidated | FY2021 (2021-04-01〜2022-03-31) | 1345200 | t-CO2e | 連結 | S-OBAYASHI-E-010@Scope3カテゴリ11 | 千t換算。確定値扱い |
| M-OBAYASHI-E-026 | co2_scope3_cat11_consolidated | FY2022 (2022-04-01〜2023-03-31) | 973400 | t-CO2e | 連結 | S-OBAYASHI-E-010@Scope3カテゴリ11 | 千t換算 |
| M-OBAYASHI-E-027 | co2_scope3_cat11_consolidated | FY2023 (2023-04-01〜2024-03-31) | 1996900 | t-CO2e | 連結 | S-OBAYASHI-E-010@Scope3カテゴリ11 | 千t換算 |
| M-OBAYASHI-E-028 | co2_scope3_cat11_consolidated | FY2024 (2024-04-01〜2025-03-31) | 3374400 | t-CO2e | 連結 | S-OBAYASHI-E-010@Scope3カテゴリ11 | 千t換算 |
| M-OBAYASHI-E-029 | co2_scope3_cat11_consolidated | FY2025 (2025-04-01〜2026-03-31) | 3306900 | t-CO2e | 連結 | S-OBAYASHI-E-010@Scope3カテゴリ11 | 千t換算。速報値 |
| M-OBAYASHI-E-030 | co2_scope3_cat1_consolidated | FY2022 (2022-04-01〜2023-03-31) | 2809800 | t-CO2e | 連結 | S-OBAYASHI-E-010@Scope3カテゴリ1 | 千t換算 |
| M-OBAYASHI-E-031 | co2_scope3_cat1_consolidated | FY2025 (2025-04-01〜2026-03-31) | 1121500 | t-CO2e | 連結 | S-OBAYASHI-E-010@Scope3カテゴリ1 | 千t換算。速報値 |
| M-OBAYASHI-E-032 | co2_scope2_company | FY2021 (2021-04-01〜2022-03-31) | 50800 | t-CO2e | 単体 | S-OBAYASHI-E-010@Scope別CO2排出量（単体） | 千t換算50.8 |
| M-OBAYASHI-E-033 | co2_scope2_company | FY2025 (2025-04-01〜2026-03-31) | 0 | t-CO2e | 単体 | S-OBAYASHI-E-010@Scope別CO2排出量（単体） | 表記0.0千t-CO2（環境価値調達後と推定、速報値）。未開示ではなく表記値 |
| M-OBAYASHI-E-034 | energy_use_construction_office | FY2025 (2025-04-01〜2026-03-31) | 2845 | TJ | ESGデータブック記載範囲（単体/連結の別は表上不明） | S-OBAYASHI-E-010@環境データ・エネルギー使用量 | 速報値。FY2021は3,223TJ |
| M-OBAYASHI-E-035 | electricity_use | FY2025 (2025-04-01〜2026-03-31) | 115313 | MWh | ESGデータブック記載範囲（単体/連結の別は表上不明） | S-OBAYASHI-E-010@環境データ・電力使用量 | 速報値。FY2021は108,079MWh |
| M-OBAYASHI-E-036 | scope3_cat11_lifetime_assumption | FY2021 (2021-04-01〜2022-03-31) | 35 | 年 | 連結 | S-OBAYASHI-E-014@算定表（カテゴリ11） | 供用年数の仮定値 |
| M-OBAYASHI-E-037 | design_gross_floor_area | FY2025 (2025-04-01〜2026-03-31) | 503 | 千m2 | ESGデータブックZEB表記載範囲 | S-OBAYASHI-E-010@ZEB関連KPI表 | 定義未確認。FY2021は1,127千m2 |
| M-GCN-E-016 | design_gross_floor_area | FY2021 | 1127 | 千m2 | 単体 設計施工建物 | S-OBAYASHI-E-010@設計施工建物（単体）表 | 自社データ |
| M-GCN-E-017 | design_gross_floor_area | FY2022 | 1065 | 千m2 | 単体 設計施工建物 | S-OBAYASHI-E-010@設計施工建物（単体）表 | 自社データ |
| M-GCN-E-018 | design_gross_floor_area | FY2023 | 733 | 千m2 | 単体 設計施工建物 | S-OBAYASHI-E-010@設計施工建物（単体）表 | 自社データ |
| M-GCN-E-019 | design_gross_floor_area | FY2024 | 601 | 千m2 | 単体 設計施工建物 | S-OBAYASHI-E-010@設計施工建物（単体）表 | 自社データ |
| M-OBAYASHI-ER-001 | co2_scope3_cat11_company | FY2021 (2021-04-01〜2022-03-31) | 1212300 | t-CO2e | 単体 | S-OBAYASHI-E-010@Scope別CO2排出量（単体）表 カテゴリ11 | 千t表記×1000 |
| M-OBAYASHI-ER-002 | co2_scope3_cat11_company | FY2022 (2022-04-01〜2023-03-31) | 855100 | t-CO2e | 単体 | S-OBAYASHI-E-010@Scope別CO2排出量（単体）表 カテゴリ11 | 千t表記×1000 |
| M-OBAYASHI-ER-003 | co2_scope3_cat11_company | FY2023 (2023-04-01〜2024-03-31) | 1758800 | t-CO2e | 単体 | S-OBAYASHI-E-010@Scope別CO2排出量（単体）表 カテゴリ11 | 千t表記×1000 |
| M-OBAYASHI-ER-004 | co2_scope3_cat11_company | FY2024 (2024-04-01〜2025-03-31) | 2924600 | t-CO2e | 単体 | S-OBAYASHI-E-010@Scope別CO2排出量（単体）表 カテゴリ11 | 千t表記×1000 |
| M-OBAYASHI-ER-005 | co2_scope3_cat11_company | FY2025 (2025-04-01〜2026-03-31) | 2866100 | t-CO2e | 単体 | S-OBAYASHI-E-010@Scope別CO2排出量（単体）表 カテゴリ11 | 千t表記×1000。速報値（第三者保証前） |
| M-OBAYASHI-ER-006 | renewable_electricity_use | FY2021 (2021-04-01〜2022-03-31) | 822 | MWh | 単体（エネルギー表） | S-OBAYASHI-E-010@エネルギー表 再生可能エネルギー使用量 | 表記値 |
| M-OBAYASHI-ER-007 | renewable_electricity_use | FY2022 (2022-04-01〜2023-03-31) | 63084 | MWh | 単体（エネルギー表） | S-OBAYASHI-E-010@エネルギー表 再生可能エネルギー使用量 | 表記値 |
| M-OBAYASHI-ER-008 | co2_scope1_consolidated | FY2025 (2025-04-01〜2026-03-31) | 258400 | t-CO2e | 連結 | S-OBAYASHI-E-010@Scope別CO2排出量（連結）表 Scope1 | 千t表記×1000。速報値 |
| M-OBAYASHI-ER-009 | co2_scope1_company | FY2025 (2025-04-01〜2026-03-31) | 119400 | t-CO2e | 単体 | S-OBAYASHI-E-010@Scope別CO2排出量（単体）表 Scope1 | 千t表記×1000。速報値 |
| M-OBAYASHI-ER-010 | site_co2_per_construction_output | FY2025 (2025-04-01〜2026-03-31) | 8 | t-CO2/億円 | 単体 建設現場 | S-OBAYASHI-E-010@建設現場（単体）表 | 表記値（整数丸め）。速報値 |
| M-OBAYASHI-ER-011 | internal_carbon_price | 2026時点 | 10000 | 円/t-CO2 | 全社（低炭素資材の利用促進） | S-OBAYASHI-E-011@Scope3削減策（カテゴリー1）ICP設定単価 | 会社設定値 |
| M-OBAYASHI-ER-012 | employees_subsidiary_oak | 2026-03-31現在 | 284 | 人 | オーク設備工業（連結子会社）単体 | S-OBAYASHI-ER-001@会社概要表 従業員数 | 原値 |
| M-OBAYASHI-ER-013 | casbee_a_or_above_count | FY2025 (2025-04-01〜2026-03-31) | 15 | 件 | 単体 設計施工建物 | S-OBAYASHI-E-010@設計施工建物（単体）表 | 設計段階評価。FY2021は10件 |

## 仮説（全版・全状態 18）

- **H-OBAYASHI-E-01** v1 状態=candidate 置換元=- 作成=OBAYASHI-equipment-W1 企業=OBAYASHI
  - 主張：大林組の設備関連の価値と責任は、設計施工案件の仕様決定権（ZEB化率等）に集約される一方、設備の施工・保守は子会社や外部サブコンに分離され、Scope3カテゴリ11は個別設備性能ではなく竣工面積に主に追随する。
  - 予測：カテゴリ11の年次変動と竣工延べ面積の相関が正（r>0.8）; ZEB化率の上昇年にカテゴリ11の面積あたり排出は低下しない（変化がゼロ近傍）; 設備施工の一部が外部サブコンに発注される案件が複数確認される ／ 反証条件：カテゴリ11の現行算定式で用途別原単位が個別建物の設備性能（ZEB認証値等）に連動し、面積あたり排出がZEB化率と負相関を示すこと
- **H-OBAYASHI-E-02** v1 状態=candidate 置換元=- 作成=OBAYASHI-equipment-W1 企業=OBAYASHI
  - 主張：設備・環境系の研究テーマと製品化は、規制や環境事象の発生に1〜2年遅れて追随して現れる（感染症、熱中症義務化、水素等）。
  - 予測：2020年感染症後の換気・感染研究題名が2021〜2022年号に集中する; 2025年6月の熱中症対策義務化に先立つ暑熱研究が2020〜2021年号にあり、製品化（涼人）は2025年に現れる; 事象前の年次に同種題名が少ない ／ 反証条件：事象発生前の年次号に同数以上の同種研究題名があり、事象後に増加しないこと
- **H-OBAYASHI-E-03** v1 状態=candidate 置換元=- 作成=OBAYASHI-equipment-W1 企業=OBAYASHI
  - 主張：低炭素資材の採用は構造材（コンクリート等）から設備資材（空調ダクト・配管）へ拡張されており、顧客費用負担ではなく自社設計施工案件を起点に自社排出目標で駆動される。
  - 予測：GXスチール等の設備資材採用は設計施工案件で先行し、顧客指定案件では遅れる; カテゴリ1は2022年度のピーク後に低下する; 設備資材の削減量が建物WLCに占める比率は小さい（構造材が支配的） ／ 反証条件：顧客指定・顧客費用負担の案件で設備資材の低炭素化が先行して確認されること
- **H-OBAYASHI-E-04** v1 状態=candidate 置換元=- 作成=OBAYASHI-equipment-W1 企業=OBAYASHI
  - 主張：設備子会社の取得と海外M&A（オーク設備工業2003、富士防災2021、GCON2025）は、設備専門人材と実施能力の確保を通じて、データセンター・半導体等の高度環境管理施設需要へ資本配分する連続的行動である。
  - 予測：取得後に設備工事分野の売上・人員が増加する; 取得先の案件にDC・半導体が占める; 設備設計の採用が半導体・製薬案件に結びつく言及が継続する ／ 反証条件：取得会社の案件構成にDC・半導体がなく、設備専門人材も増えないこと
- **H-GCN-E-01** v1 状態=registered 置換元=- 作成=XFER-equipment-GCN-W2 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA
  - 主張：総合建設のScope3カテゴリ11は「当該年度に竣工（引渡し）した建物の設計段階の運用時CO2×想定供用年数」の一括計上であるため、(i) 年次変動は竣工コホートの大小・用途構成と算定範囲変更に支配されて売上高変動の数倍に達し、(ii) 社間の水準差は供用年数（鹿島60年、大林組35年〔FY2021〕等）と範囲（単体/グループ、自社設計/施工全体）に支配され、(iii) 設備性能（ZEB化・高効率化）の効果は複数年の面積当たり原単位のトレンドにのみ現れ、単年のカテゴリ11増減には現れない。
  - 予測：清水建設・大成建設がカテゴリ11の年次系列（4年以上）を公表した場合、年次対数変化の標準偏差は連結売上高の3倍以上となる。; いずれの社でも、単年のカテゴリ11増減とZEB化率（または件数）の増減の符号一致率は偶然水準（約50%）を有意に超えない。; 5社のカテゴリ11÷連結売上高の比は2倍以上ばらつき、その順位は供用年数・範囲の設定で大半が説明される（同一年数・範囲に換算すると差が縮小する）。; 算定方法が固定された期間の面積当たり原単位は年率で低下傾向を示す（竹中では年−13.5%、C-GCN-E-002）。 ／ 反証条件：算定方法が固定された4年以上の系列で、カテゴリ11の年次変動が売上高変動の1.5倍以下に収まる社が2社以上ある、または竣工面積・用途構成を固定してもカテゴリ11の単年増減がZEB指標の増減と有意に連動する場合は棄却。
- **H-GCN-E-02** v2 状態=registered 置換元=H-OBAYASHI-E-01 作成=XFER-equipment-GCN-W2 企業=OBAYASHI
  - 主張：大林組の連結Scope3カテゴリ11は、単体設計施工建物の竣工規模ではなく、グループ全体（海外子会社を含む）の竣工規模または算定範囲・方法の変更（FY2023前後）に追随しており、単体設計施工案件のZEB化率上昇の効果は総量にはほぼ現れない。設計段階の仕様決定（ZEB化率）と施工・保守の外部化という責任分担の部分は原仮説を維持する。
  - 予測：大林組がカテゴリ11の算定方法・範囲を開示した場合、FY2023前後で範囲拡大（施工のみ案件・海外グループ会社の追加）または原単位・供用年数の変更が確認される。; FY2026以降もカテゴリ11は単体設計延べ面積より連結（特に海外建築）売上高と強く連動する（r>0.7）。; カテゴリ11÷単体設計延べ面積は1t/m2台（FY2021〜22）に戻らない。 ／ 反証条件：カテゴリ11の算定範囲がFY2021〜FY2025を通じて単体設計施工物件のみで方法も不変と開示され、かつ面積当たりの急増（5.5倍）が原単位の実際の悪化で説明される場合は棄却（その場合は別の仮説が必要）。
  - 改訂理由：V-GCN-E-011で、事前登録予測「カテゴリ11と竣工延べ面積の相関r>0.8」に対し単体設計延べ面積との相関がr=−0.94（n=5）と逆符号になり、面積当たり排出が5.5倍に増えた（K-GCN-E-001）。カテゴリ11の駆動要因を範囲・グループ規模へ修正し、責任分担部分は維持。
- **H-GCN-E-05** v2 状態=registered 置換元=H-SHIMIZU-E-03 作成=XFER-equipment-GCN-W2 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA
  - 主張：Scope3（特にカテゴリ11）の基準年・算定範囲の再定義と遡及修正は総合建設5社に共通して頻発しており、清水建設の再定義頻度は同社固有のWLC管理未成熟の指標ではなく、業界横断の算定ルール未確立（WLC制度化・SSBJ開示の移行期）を反映する。
  - 予測：2026〜2028年度に5社のうち3社以上がカテゴリ11の範囲・年数・基準値を変更または遡及修正する。; 清水建設の変更頻度は5社の中央値から大きく外れない（±1回）。; 建築物ライフサイクルカーボン算定の制度化後、各社の供用年数・範囲が収斂し、社間の換算差が縮小する。 ／ 反証条件：同期間に清水建設のみが再定義を繰り返し、他4社の基準・範囲が固定される場合は棄却（原仮説の社固有解釈に戻る）。
  - 改訂理由：V-GCN-E-003で、鹿島（カテゴリ13・15の遡及修正・追加、2021年度値の訂正）、竹中（遡及修正・2022年の目標再設定）、大林組（面積当たりの不連続から推定される範囲変更）にも同種の再定義が見られ（K-GCN-E-009）、清水固有の指標とは言えないため。
- **H-GCN-E-07** v1 状態=registered 置換元=- 作成=XFER-equipment-GCN-W2 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA
  - 主張：総合建設の研究開発費の2019〜2025年の増勢は、所有構造による緩衝ではなく、上場各社の中期経営計画・SBT・資本市場向けコミットメントに結びついた水準目標として維持されており、利益急減年にも削減されにくい。非上場の竹中工務店はこのコミットメント経路が弱く、研究開発費が利益と同方向に調整される。
  - 予測：上場4社は今後の利益減少年度にも研究開発費を前年比で減らさない（4社×年のうち減少は2割以下）。; 竹中工務店の研究開発費売上高比は2025〜2027年も上場4社の中央値（約0.8〜1.0%）を下回る。; 中期経営計画2030（2026年〜）で竹中が研究開発投資の数値目標を掲げた場合、その後の利益感応度は低下する。 ／ 反証条件：上場4社が利益減少年に研究開発費を一斉に削減する、または竹中が利益減少下でも研究開発費を上場社並みに増やす（数値目標の有無と無関係に）場合は棄却。
- **H-GCN-E-08** v2 状態=registered 置換元=H-OBAYASHI-E-02 作成=XFER-equipment-GCN-W2 企業=OBAYASHI
  - 主張：大林組の設備・環境系の研究は社会問題化・技術的関心に同期または先行して行われ（規制施行の数年前）、規制施行に1年以内で同期するのは研究ではなく製品化・現場適用（例：熱中症対策義務化と仮設空調「涼人」）である。規制主題でも研究所報の題名に現れない分野（シックハウス等の室内空気質）がある。
  - 予測：今後の規制（建築物LCA制度化、換気・IAQ基準改定等）について、研究所報の関連題名は施行の2年以上前に初出する。; 製品化・現場適用のニュースリリースは施行年±1年に集中する。; 他社（鹿島・清水・大成・竹中）の技報でも同様の「研究先行・製品同期」の時間構造が見られる。 ／ 反証条件：規制施行の後1〜2年に関連研究題名が初めて現れ、施行前には存在しない事例が2件以上確認される場合は棄却（原仮説の研究追随型に戻る）。
  - 改訂理由：V-GCN-E-012（RUN-GCN-E-03、未使用のNo.41〜80）で、土壌汚染対策法（2003）前の2000〜2002年に関連研究4件、熱中症義務化（2025）の4〜5年前に暑熱研究があり、研究は規制に先行していた（K-GCN-E-006）。研究と製品化を分離して時間構造を再定義した。
- **H-GCN-E-09** v2 状態=registered 置換元=H-TAISEI-E-04 作成=XFER-equipment-GCN-W2 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA
  - 主張：2022〜2024年度の総合建設の大型建築工事損失は、見積・契約から資材調達までの期間が長い固定価格請負と投入物価（資材・労務・設備工事価格）の上昇の組合せで生じたものであり、設備工事価格は損失要因の一部として監査人の記載に現れるが、会社開示の粒度では構造・資材と設備の寄与を分離できない。
  - 予測：損失を計上した社（清水FY2023、大成FY2022〜23、大林FY2021）の会社開示は設備工事を独立の損失要因として数値化しない。; 監査上の主要な検討事項または決算説明資料のいずれかで設備工事価格・設備業者の逼迫に言及する社が損失計上社の過半に達する（今後の追加取得で検証）。; 同時期に大型損失を計上しなかった社（鹿島・竹中）は契約時の価格転嫁条項や工事構成で差がある。 ／ 反証条件：損失計上社の開示で設備工事が主要因として数値付きで特定され、構造・資材より大きい寄与が示される場合は「分離できない」部分を棄却。
  - 改訂理由：V-GCN-E-009で、大成自身の開示には設備要因の記載がない一方、同時期の清水建設FY2023の監査上の主要な検討事項が「資材・設備工事価格の高騰」を明記しており（K-GCN-E-005）、原仮説の「設備固有ではない」は開示粒度の産物である可能性が高い。また原予測2（工事損失引当金と建築損益の同方向）は会計上の同義反復で検定力がないため除外。
- **H-GCN-E-10** v2 状態=registered 置換元=H-SHIMIZU-E-04 作成=XFER-equipment-GCN-W2 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA
  - 主張：総合建設5社では、設備の技術判断（設計・積算・仕様決定・施工管理）は本体に置かれ、設備工事の施工実体の大半はグループ外の専門設備工事業者が担い、グループ設備子会社（第一設備工業、クリマテック、大成設備、オーク設備工業、TAKイーヴァック）の売上は本体の国内建築売上の1〜4%規模の補完的存在にとどまる。
  - 予測：オーク設備工業の売上が判明した場合も大林組国内建築売上の5%未満である。; 5社いずれも、設備子会社の売上に占める親会社向け比率は100%未満（他ゼネコン・官公庁向けを含む）。; 5社の公開施工事例で設備施工者が判明する案件の過半はグループ外の設備工事業者である。 ／ 反証条件：いずれかの社でグループ設備子会社の売上が本体国内建築売上の10%以上、または公開事例の過半でグループ子会社が設備施工者である場合は棄却。
  - 改訂理由：V-GCN-E-004で、第一設備工業の売上（約147億円）は清水建設の国内建築売上の約1.4%で、原予測「施工は第一設備工業の関与となる」は過大（K-GCN-E-007）。鹿島・大成・竹中でも子会社比率は1.2〜3.9%で共通構造と判断し、クラスタ仮説として再定義。技術判断の本体帰属は原仮説を維持。
- **H-XE-01** v1 状態=registered 置換元=- 作成=XFER-equipment-CROSS-W4 企業=TEPCO,KEPCO,CHUBU,JPOWER,SOJITZ,MARUBENI,KANEMATSU,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,MISI,TOBU_REAL_ESTATE,MEC,MJD,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SHINRYO,SANKI,KANDENKO,EXEO
  - 主張：【層横断・知識所在】設備（空調・熱）の技術知識が法人本体の名義に現れるかは、業種や需要側事業の有無ではなく、その法人本体が設計・施工・運転（技術判断）の役割を担うかで決まる。資本保有体（総合商社本体、デベロッパー本体、持株会社）では技術成果は設計・施工・運転子会社の名義に現れる。
  - 予測：クラスタ外の資本保有型デベロッパー・商社の本体所属の空調論文は、同グループの設計・熱供給・設備子会社より少ない; 本体が設計・運転を内製するデベロッパー（森ビル型）では本体所属の論文・特許が専門子会社と同等以上; 需要側事業を新設しても本体の役割が資本保有にとどまる場合、本体所属の設備研究は増えない ／ 反証条件：資本保有型の本体が設計・運転子会社を持ちながら自ら設備研究を継続的に発表する例が複数、または技術者・運転者型の本体（電力・ガス・総合建設）で設備研究が途絶し子会社のみに移る例が複数見つかる場合。
- **H-XE-02** v1 状態=registered 置換元=- 作成=XFER-equipment-CROSS-W4 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SHINRYO,SANKI,KANDENKO,EXEO
  - 主張：【層横断・採算の分担】投入物価・需要の同時変動の下で、採算の変化は契約上の価格再設定の時点で分かれる：長期の固定価格請負を抱える元請（総合建設）は投入物価上昇を損失として吸収し、受注時に価格を再設定できる専門工事会社（空調・電気）は1〜2期遅れで採算を改善する。利益率の先行指標は業種により繰越比（空調）または受注伸び（電気）として現れ、共通の駆動差は「受注時点の需給逼迫×価格転嫁可能性」である。
  - 予測：次の投入物価上昇局面で、総合建設の利益率低下が専門工事会社より先行し大きい; 専門工事会社の採算改善は受注時点の逼迫から1〜2期遅れる; 未使用の空調・電気同業（ダイダン、新日本空調、きんでん等）でもFY2023〜2025の採算上昇は同期する ／ 反証条件：総合建設と専門工事会社の利益率が同一局面で同方向・同程度に動く局面が2回以上、または専門工事会社の採算改善が受注逼迫より先行する場合。
- **H-XE-03** v1 状態=registered 置換元=- 作成=XFER-equipment-CROSS-W4 企業=TEPCO,KEPCO,CHUBU,JPOWER,SOJITZ,MARUBENI,KANEMATSU,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,MISI,TOBU_REAL_ESTATE,MEC,MJD,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SHINRYO,SANKI,KANDENKO,EXEO
  - 主張：【層横断・運用炭素の会計回路】建物設備の運用排出は算定境界で所在が決まり（自社Scope1+2／Scope3カテゴリ11・13・14）、自社Scope1+2の変化は ΔE ≒ 資産イベント＋算定定義変更＋電力調達属性＋運用効率 で、運用効率項は年数%以下にとどまる。カテゴリ11の変動様式は業種ではなく算定アルゴリズム（竣工コホート×供用年数／金額原単位／自社原単位連動）で決まる。
  - 予測：どのクラスタでも年5%超のScope1+2変化の大半に、資産イベント・定義変更・調達属性変更のいずれかが同年度に開示される; 竣工コホート型のカテゴリ11は売上の5倍以上変動し、金額原単位型は売上並み以下; 建築物LCA制度化後、カテゴリ11の算定アルゴリズムが収斂すると社間の変動様式差が縮小する ／ 反証条件：同一境界・同一係数で運用効率のみによる年5%超の削減が複数社で定量開示される、または同じアルゴリズムのカテゴリ11で変動様式が大きく異なる場合。
- **H-OBAYASHI-ER-01** v2 状態=registered 置換元=H-OBAYASHI-E-03 作成=OBAYASHI-equipment-W5 企業=OBAYASHI
  - 主張：大林組の低炭素資材の採用は構造材（コンクリート・鉄骨）から設備資材（空調ダクト・配管）へ拡張されつつあり、その起点は顧客の費用負担や認証要請ではなく、自社のScope3カテゴリ1目標とインターナルカーボンプライシングに結びついた自社設計施工案件での採用決定である。設備資材の低炭素化の効果はカテゴリ1の総量では識別できず（同業共通のピーク後低下と交絡）、案件単位の採用記録でのみ検定できる。
  - 予測：2028年3月末までに大林組が公表する低炭素設備資材（GXスチール等のダクト・配管・設備機器素材）の適用事例の3分の2以上は大林組の設計施工案件である。; それらの公表文の採用理由は自社のScope3・WLC削減または社内制度（ICP等）で説明され、建築主の認証取得要請を主因とする記載は少数（3分の1未満）にとどまる。; カテゴリ1の年次増減は採用件数と連動しない（相関の符号が不安定）。 ／ 反証条件：建築主が指定・費用負担した案件で設備資材の低炭素化が先行し（公表事例の過半）、大林組の自社設計施工案件での採用が後追いになる場合は棄却。
  - 改訂理由：V-OBAYASHI-ER-003（反例K-GCN-E-010の発見元再検証）で、予測2（カテゴリ1の2022年度ピーク後低下）は鹿島・竹中にも共通で識別力がないことを確認し削除。GXスチール採用の決定主語・理由とICP（C-OBAYASHI-ER-010、C-OBAYASHI-ER-009）を加え、案件単位の検定可能な予測へ置換した。
- **H-OBAYASHI-ER-02** v3 状態=registered 置換元=H-GCN-E-02 作成=OBAYASHI-equipment-W5 企業=OBAYASHI
  - 主張：大林組の連結Scope3カテゴリ11の2023年度以降の急増は、海外を含むグループ会社の規模拡大ではなく、単体（大林組本体）分の増加で生じており（増加の約84%）、その要因は単体の算定対象の拡大（設計施工以外の施工案件の算入等）、原単位・供用年数の変更、または高エネルギー用途（工場・データセンター等）を含む単体の竣工コホートの大型化のいずれかである。単体設計施工案件のZEB化率の上昇は総量に現れない。設計段階の仕様決定と施工・保守の外部化という責任分担は原仮説（H-OBAYASHI-E-01）を維持する。
  - 予測：大林組がカテゴリ11の算定方法を開示した場合、FY2023前後で単体の算定対象の拡大または原単位・供用年数の変更が確認され、海外グループ会社の追加は増加の主因として示されない。; FY2026以降も単体カテゴリ11は連結カテゴリ11の80%以上を占める。; 単体カテゴリ11÷単体設計延べ面積は1t/m2台に戻らない。 ／ 反証条件：算定対象がFY2021〜FY2025を通じて単体の設計施工物件のみ・方法不変と開示され、かつ単体の竣工延べ面積（用途別）の増加で単体カテゴリ11の約2.4倍化が説明される場合は「算定要因」を棄却（竣工コホート要因のみが残る）。連結−単体の分が増加の過半を占めるように再表示された場合は全体を棄却。
  - 改訂理由：V-OBAYASHI-ER-004で、H-GCN-E-02の作成時に使われていない単体Scope別表から、単体カテゴリ11が連結の87〜90%を占め増加の84%を担うこと（C-OBAYASHI-ER-001、C-OBAYASHI-ER-002）を確認した。H-GCN-E-02の「グループ全体（海外子会社を含む）の竣工規模に追随」という機構は不成立のため、要因を単体内（算定対象・方法・竣工コホート）に限定した。
- **H-OBAYASHI-ER-03** v3 状態=registered 置換元=H-GCN-E-08 作成=OBAYASHI-equipment-W5 企業=OBAYASHI
  - 主張：大林組の設備・環境系の研究は規制施行や社会問題化に数年先行して現れる（研究先行）。一方、製品化・現場適用は二つの経路をもつ：規制や安全義務の施行と同期する経路（熱中症対策義務化と仮設空調「涼人」）と、規制とは独立に自社の設計施工・自社目標・発注者需要から生じる経路（暑さ指数ウォッチャー2015、in-DUCT2023、GXスチール設備資材2026）である。規制は製品化の時期を揃える要因の一つにすぎず、十分条件でも必要条件でもない。
  - 予測：2026〜2028年に公表される設備・環境系の製品化・現場適用のうち、規制施行年±1年に該当するものは半数未満である。; 建築物のライフサイクルカーボン評価の制度化について、関連する研究所報題名・ツール開発（E-CO BUILDER等）は施行の2年以上前に現れる。; 規制同期型の製品化は作業者安全・法定義務の領域に偏り、省エネ・WLC領域では自社目標起点の経路が多い。 ／ 反証条件：規制施行の後1〜2年に関連研究題名が初めて現れ、施行前には存在しない事例が2件以上確認される場合は研究先行部分を棄却。2026〜2028年の製品化・現場適用の過半が規制施行年±1年に集中する場合は二経路部分を棄却し、H-GCN-E-08の同期仮説に戻す。
  - 改訂理由：V-OBAYASHI-ER-005で、H-GCN-E-08の「製品化・現場適用は規制施行に1年以内で同期」が涼人1件に依拠し、作成時に使われていない暑さ指数ウォッチャー（FY2015、義務化の約10年前、C-OBAYASHI-E-025）や規制と無関係なin-DUCT（2023、C-OBAYASHI-E-018）・GXスチール（2026、C-OBAYASHI-ER-010）と整合しないため、製品化を二経路に分けた。研究先行部分は維持。
- **H-OBAYASHI-ER-04** v2 状態=registered 置換元=H-OBAYASHI-E-04 作成=OBAYASHI-equipment-W5 企業=OBAYASHI
  - 主張：大林組の設備工事能力の取得は二段階である。国内（2003年オーク設備工業、2021年富士防災）は東芝系譜の顧客基盤を含む汎用の空調・衛生・消火の施工能力とサプライチェーンの確保で、データセンター・半導体への特化ではない。2025年の米国GCON等の取得は半導体製造施設改修・データセンター建設の設備専門人材の確保で、需要先を特定した取得である。国内の設備施工の大半は引き続きグループ外の専門工事業者が担う。
  - 予測：オーク設備工業の従業員数は2028年3月末まで300名未満で推移し、大林組の国内建築の設備施工の主体にはならない。; GCON等の取得後、ウェブコー側の半導体・データセンター関連の開示案件が増える。; 国内の公開事例で設備施工者が判明する案件の過半はグループ外の専門工事業者である（H-GCN-E-10と整合）。 ／ 反証条件：オーク設備工業の案件構成でデータセンター・半導体が過半を占める、または国内の公開事例の過半でグループ設備子会社が施工者である場合は棄却。
  - 改訂理由：V-OBAYASHI-ER-008で、オーク設備工業の沿革・実績（C-OBAYASHI-ER-011、C-OBAYASHI-ER-012）が東芝系譜の汎用空調工事会社で、データセンター・半導体の比重は小さいことを確認。富士防災の取得目的（V-GCN-E-015）とも合わせ、「連続的なDC・半導体志向の資本配分」という原陳述を国内汎用能力の確保と米国の需要特定型取得の二段階に分解した。

## 検証（71）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|
| V-GCN-E-001 | H-SHIMIZU-E-01 | inconclusive | True | FY2024〜FY2025 | XFER-equipment-GCN-W2 (opus/high) | 反証条件の照合（清水FY2024有報のセグメント区分）と同業転用：鹿島・大林・大成・竹中で建物熱・エネルギーサービス収益の独立開示の有無を確認（定性的プロセストレーシング）。 | 5社とも建物の熱供給・設備運転収益を独立セグメントで開示していない（反証条件は不成立）。ただし鹿島はES（熱源設備を自ら所有し15年定額で運転）を提供しており、所有・運転主体と技術開発主体の分離はクラスタ普遍ではない（K-GCN-E-011）。規模はどの社も非開示で、「限定的」かどうかは量的に判定できない。判定：register（原文のまま登録）。 |  |
| V-GCN-E-002 | H-SHIMIZU-E-02 | mixed | True | FY2014〜FY2025（竹中）、FY2022〜FY202 | XFER-equipment-GCN-W2 (opus/high) | 説明変数の変動確認（5社のカテゴリ11目標の有無）、竹中への転用、清水の有報【研究開発活動】主題比率の算出（RUN-GCN-E-04）。 | カテゴリ11を目標に含む点は5社共通で説明変数に変動がない。竹中は2022年12月以降Scope3（カテゴリ11含む）目標を持つが研究開発費は2019〜2024年に横ばい（K-GCN-E-008）。一方、清水の研究開発記述に占める空調エネルギー系語の比率は0.136→0.204→0.213と上昇し、予測1の「脱炭素関連テーマ比率上昇」とは整合。総額との連結は検証不能、主題配分は弱い支持。判定：revise→H-GCN-E-11。 |  |
| V-GCN-E-008 | H-TAISEI-E-01 | inconclusive | True | FY2019〜FY2025 | XFER-equipment-GCN-W2 (opus/high) | 同業比較：ZEB化率の定義（面積比/件数比、ZEB相当の算入）と自社実証建物の有無を大林組・竹中と比較し、実証建物が識別変数になり得るかを点検。 | 大成（81%、面積比・単体）と大林組（69%、ZEB認証なしのZEB水準を含む）はZEB化率の定義が異なり直接比較できない。竹中はZEB件数（計画値、Oriented含む）が2025年に31→21件へ減少した。自社実証建物は5社とも保有しており、実証建物の有無は社間の識別変数にならない。反証条件（実証技術の採用実績が非公表で規制標準のみ）を判定する案件別データは未取得。判定：register（原文のまま登録、ただし競合仮説「規制追随」との識別には案件別の技術採用データが必須）。 |  |
| V-GCN-E-011 | H-OBAYASHI-E-01 | contradicts | True | FY2021〜FY2025 | XFER-equipment-GCN-W2 (opus/high) | RUN-GCN-E-01：大林組カテゴリ11（FY2021〜FY2025）と単体設計施工の設計延べ面積（ESGデータブック、仮説形成に未使用の表）・連結売上の相関、面積当たり排出の推移。 | 事前登録予測1（カテゴリ11と竣工面積の相関r>0.8）に対し、代理の設計延べ面積との相関はr=−0.94と逆符号で、面積当たり排出は1.19→6.57t/m2と5.5倍（K-GCN-E-001）。連結売上とはr=0.97。予測2（ZEB化率上昇年に面積当たり排出が低下しない）は形式的には成立するが範囲不一致による。カテゴリ11部分は不成立。判定：revise→H-GCN-E-02。 |  |
| V-GCN-E-012 | H-OBAYASHI-E-02 | contradicts | True | 1990〜2025 | XFER-equipment-GCN-W2 (opus/high) | RUN-GCN-E-03：研究所報No.41〜80（1990〜2016、仮説形成に未使用）とNo.81〜90の題名をキーワード計数し、規制施行年の前後3年で比較。 | 未使用事象の土壌汚染対策法（2003年施行）では関連研究が施行前3年に4件、後3年に3件で、反証条件（事象前に同数以上・事象後に増加なし）が成立。熱中症対策義務化（2025）に対し暑熱研究は2020〜2021年で4〜5年先行。シックハウス規制（2003）前後には室内空気質の題名がない。COVID後の感染関連は前1件・後2件と微増。研究の「1〜2年遅れ追随」は支持されず、製品化（涼人2025）のみ施行年に同期（K-GCN-E-006）。判定：revise→H-GCN-E-08。 |  |
| V-GCN-E-013 | H-TAISEI-E-03 | inconclusive | True | FY2021〜FY2025 | XFER-equipment-GCN-W2 (opus/high) | 同業転用：大林組・竹中の「実質ゼロ／削減」が環境価値（証書・再エネ電力調達）に依存する度合いを確認（建物LCAではなく企業Scope2での類推）。 | 大林組のScope2は電力使用量が増える中で証書調達により0となり、竹中もマーケット基準がロケーション基準より約42%小さい。会計上のゼロ・削減が物理的削減と乖離する構造は同業にも存在する。ただし大成のZCB（建物単位）の相殺内訳そのものは未取得で、反証条件は判定できない。判定：register（原文のまま登録）。 |  |
| V-GCN-E-014 | H-OBAYASHI-E-03 | mixed | True | FY2021〜FY2025 | XFER-equipment-GCN-W2 (opus/high) | 同業転用（大成の設備資材低炭素化の初適用案件の発注区分）と、予測2（カテゴリ1の2022年ピーク後低下）の交絡点検（鹿島・竹中のカテゴリ1）。 | 大成でも設備機器・資材の低炭素調達（配電盤低炭素鋼板、再エネ地金ケーブル等）は自社研究施設（幸手）で先行しており「自社案件起点」と整合。一方、カテゴリ1は鹿島（FY2022 921.6万t）・竹中（2021年1,992,981t）でも2021〜22年にピークを迎えその後低下しており、大林組のカテゴリ1低下を自社の低炭素資材採用に帰属させる予測2は識別力がない（K-GCN-E-010）。判定：register（原文のまま登録、予測2は非診断的として扱う）。 |  |
| V-GCN-E-015 | H-OBAYASHI-E-04 | inconclusive | True | 2003〜2025 | XFER-equipment-GCN-W2 (opus/high) | 同業比較（他4社の設備子会社の規模とM&Aの有無）と、富士防災取得目的の照合。 | 2021年の富士防災取得目的は「設備工事事業領域の深化・業容拡大とサプライチェーン強化」で、DC・半導体特化の記載はない（予測2に部分的反する）。GCON取得（2025）は半導体・DC。他4社の設備子会社は親の国内建築売上の1〜4%で、取得による拡大の記録は今回の取得範囲にない。取得後の売上・人員増（予測1）はデータ未取得。判定：register（原文のまま登録）。 |  |
| V-XE-009 | H-GCN-E-09 | supports | True | FY2019〜FY2025 | XFER-equipment-CROSS-W4 (opus/high) | 固定価格請負×投入物価の損失構造を、同時期の専門工事会社の採算と対照（RUN-XE-01） | 2019→2023年度の連結経常利益率は総合建設4社すべてで低下（−1.7〜−7.7pt）、専門工事会社は−0.1〜+4.0ptで、2024〜25年に専門工事会社の率が大きく上昇（高砂+11.3pt等）。ダイダンはFY2022に資機材高騰で率が下がった後、改善した受注価格で回復。投入物価の上昇局面で、長期の固定価格を抱える元請が損失を負い、受注時に価格を再設定できる専門工事会社が採算を取り戻すという分担と整合。 |  |
| V-XE-010 | H-GCN-E-07 | mixed | True | FY2019〜FY2022 | XFER-equipment-CROSS-W4 (opus/high) | 研究開発費の下方硬直を電気・通信工事の上場2社の利益減少年に転用 | 関電工FY2020（経常利益−12.7%）に研究開発費+6.6%、エクシオFY2022（セグメント利益−23%）に−2.0%。前者は予測どおり、後者は小幅な削減で「減少しない」に反するが削減幅は利益より遥かに小さい。 |  |
| V-XE-012 | H-GCN-E-01 | mixed | True | FY2019〜FY2025 | XFER-equipment-CROSS-W4 (opus/high) | カテゴリ11の竣工コホート構造を空調設備・通信工事・不動産に転用（RUN-XE-03） | 鹿島14.6・大林組6.6に対し、三機2.1、エクシオ0.8でいずれも単調減少、三菱地所は自社運用原単位×50年の算定で調達属性に連動。(i)「売上の数倍の変動」は竣工コホート×供用年数型のアルゴリズムでのみ成立し、(iii)「性能は単年に現れない」は三菱地所型では成立しない。総合建設内の主張は棄却されないが、適用範囲は算定アルゴリズムで限定される。 |  |
| V-XE-014 | H-GCN-E-05 | supports | True | FY2020〜FY2025 | XFER-equipment-CROSS-W4 (opus/high) | 基準年・範囲の再定義の業界横断性を、通信工事・総合商社の版間再表示に転用 | エクシオはカテゴリ11の基準年値を版ごとに再表示（1,389,872→1,418,400t）、双日は2024年度値の改訂の約95%が算定定義の変更。再定義は総合建設固有でもなく、建設業固有でもない移行期の共通現象として成立。 |  |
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
| V-SOJITZ-ER-006 | H-XE-01 | supports | True | FY2014〜FY2025 | SOJITZ-equipment-W5 (opus/high) | 予測3（需要側事業を新設しても本体の役割が資本保有にとどまる場合、本体所属の設備研究は増えない）を、作成者が用いたJ-STAGE所属件数ではなく、双日の有報研究開発欄（FY2020を補完）と、空調事業会社取得（2021・2023・2025年）後の本体の役割記述で判定。 | 双日は2021年以降、空調・機械設備の事業会社を相次いで取得した（需要側事業の新設）が、研究開発欄はFY2014・FY2020・FY2023〜FY2025で特記事項なしのままで、本体は「資金面の支援」「自律経営を目指し主導権を握らない」と役割を資本・経営支援に限定している。設計、NEBB調整、BIM・予知保全などの技術は事業会社の名義で示される。予測3と整合。 |  |
| V-SOJITZ-ER-007 | H-XE-03 | supports | True | FY2019〜FY2025 | SOJITZ-equipment-W5 (opus/high) | 予測（年5%超のScope1+2変化に資産・定義・属性のいずれかが同年度に開示される、Cat11の変動様式は算定アルゴリズムで決まる）を、双日のFY2019〜FY2025系列（版の違いを明記）と環境データサマリのScope3算定方法で判定（RUN-SOJITZ-ER-01）。 | ±5%超の年度変化は2回（2019→2020年度−18.8%、2022→2023年度−18.1%）で、いずれも資産事象と同年。他の4回は±3.4%以内。属性項は0.4〜2.8%。運用効率の定量開示はない。建物設備の排出の所在については、冷凍空調機器の冷媒HFC漏洩が2024年度から連結Scope1の内側に計上された（約0.5%）ことが新たに確認され、建物・施設設備の排出が算定定義の変更で境界内へ入る経路があることを示す。Cat11は「使用時に直接排出する物品（自動車・機械等）」「販売重量×原単位」の数量型だが、単年度しかなく変動様式の予測は検定できない。 |  |
| V-KEPCO-ER-010 | H-XE-01 | supports | True | 2015〜2025 | KEPCO-equipment-W5 (opus/high) | 関西電力グループ10名義の役割（技術者・運転者／設計／資本保有・通信）と空調文献件数の対応を検定 | 技術者・運転者型の本体（126件）と熱源の所有・運転法人Kenes（18件、比率75%）、設計法人ニュージェック（16件）に空調文献があり、不動産保有の関電不動産開発（3件）、施設管理受託の関電ファシリティーズ（0件）、通信のオプテージ（0件）、送配電（0件）で少ない。本体の研究は途絶していない。予測の向きと整合し反証条件は不成立。ただし施設の運転管理を担う関電ファシリティーズと、DCを運営するオプテージに空調文献が無い点は、『運転者なら成果が出る』の単純形に対する緊張として残る。 |  |
| V-KEPCO-ER-011 | H-XE-03 | supports | True | FY2021〜FY2024 | KEPCO-equipment-W5 (opus/high) | 関西電力のScope1+2・Scope3の年次変化（FY2021〜FY2024、図版から取得）と資産イベント・定義変更の同時性を検定 | Scope1+2の年5%超の変化は2023年度（−13.8%）のみで、同年度に高浜1・2号機の再稼働による火力発電電力量−13.6%という資産イベントがある。火力1MWh当たりの原単位変化は年4%以内。Scope3の大変化（カテゴリ3の2022年度+131%、カテゴリ13の2023年度の急増）は算定対象の拡大・計上区分の再整理と同年度。カテゴリ11（ガス・不動産・通信販売、売却量×原単位型）は+6〜9%・0%で緩やか。予測1と整合し、反証条件（運用効率のみで年5%超の削減）は不成立。 |  |
| V-OBAYASHI-ER-001 | H-OBAYASHI-E-01 | contradicts | True | FY2021〜FY2025 | OBAYASHI-equipment-W5 (opus/high) | origin re-validation after counterexample K-GCN-E-001（反例の数値を原資料で再計算し、原仮説の三つの構成要素〔仕様決定権・施工外部化・カテゴリ11の面積追随〕を別々に判定） | 反例K-GCN-E-001は原資料の再計算でも成立する（連結カテゴリ11と単体設計延べ面積r=−0.94、単体カテゴリ11でもr=−0.94、面積当たり1.08→5.70t/m2）。原仮説の予測1（竣工面積とr>0.8）は不成立で、カテゴリ11部分は棄却。予測3（設備施工の外部サブコン発注）は宇都宮工場の三機工業施工（C-OBAYASHI-E-006、C-OBAYASHI-ER-010）とV-XE-025の受注側事例で成立し、責任分担部分は維持。後継版H-GCN-E-02は反例を吸収したが、本タスクの単体データでその機構（グループ・海外規模）も不成立となったため（V-OBAYASHI-ER-0 | K-GCN-E-001 |
| V-OBAYASHI-ER-002 | H-OBAYASHI-E-02 | contradicts | True | 1990〜2025 | OBAYASHI-equipment-W5 (opus/high) | origin re-validation after counterexample K-GCN-E-006（反例の根拠〔研究所報題名の時系列〕を再確認し、原仮説の作成時・反例作成時に使われていない製品化・現場適用の事例〔暑さ指数ウォッチャー〕を追加） | 反例K-GCN-E-006は成立する。土壌VOC研究は土壌汚染対策法の施行前に4件、暑熱作業員研究は熱中症対策義務化の4〜5年前（No.84・85、2020〜2021）にあり、研究が規制に1〜2年遅れて追随するという原陳述は棄却。さらに現場向けの暑さ指数連続測定ツール（FY2015、C-OBAYASHI-E-025）は義務化の約10年前に開発されており、現場適用の面でも追随型ではない。後継H-GCN-E-08の研究先行部分は支持されるが、製品同期部分は別途再検証が必要（V-OBAYASHI-ER-005）。 | K-GCN-E-006 |
| V-OBAYASHI-ER-003 | H-OBAYASHI-E-03 | mixed | True | FY2021〜2026-03 | OBAYASHI-equipment-W5 (opus/high) | origin re-validation after counterexample K-GCN-E-010（反例が指摘する予測2の非診断性を確認し、反証条件〔顧客指定・顧客負担案件の先行〕を本タスクで再読したGXスチール発表とICP開示で照合） | 反例K-GCN-E-010は成立する。大林組の連結カテゴリ1（1,724.8→2,809.8→1,751.8→1,144.3→1,121.5千t）と単体カテゴリ1（1,330.3→1,737.3→1,251.0→756.6→741.4千t）は2022年度にピークを迎えるが、同時期の鹿島・竹中も同形で、予測2は自社の低炭素資材採用を識別しない。一方、原仮説の中核（自社案件起点・自社目標駆動）について、GXスチール採用は大林組を主語に「建築設備のGHG削減検討の中で採用を決定」と説明され、効果は自社Scope3カテゴリ1への寄与と位置づけられ（C-OBAYASHI-ER-010）、低炭素資材にはI | K-GCN-E-010 |
| V-OBAYASHI-ER-004 | H-GCN-E-02 | contradicts | True | FY2021〜FY2025 | OBAYASHI-equipment-W5 (opus/high) | 事前登録予測と反証条件の照合。作成者（XFER-equipment-GCN-W2）が使っていない単体Scope別表（S-OBAYASHI-E-010）を用い、連結カテゴリ11の増加を単体と単体以外に分解。 | 単体カテゴリ11は連結の86.7〜90.1%を占め、2021→2025年度の増加1,961.7千tの84%（1,653.8千t）が単体で生じた。単体以外の分も132.9→440.8千tと増えたが寄与は16%にとどまる。主張の機構「グループ全体（海外子会社を含む）の竣工規模に追随」は支持されない。予測1の選択肢のうち「海外グループ会社の追加」は主因になり得ず、「施工のみ案件の追加・原単位・供用年数の変更」は未確認のまま残る。予測3（面積当たりが1t/m2台に戻らない）はFY2025の単体で5.70t/m2と成立。予測2（FY2026以降）は時期未到来で未検証。判定：contradicts（機構部 |  |
| V-OBAYASHI-ER-005 | H-GCN-E-08 | mixed | True | 2015〜2026 | OBAYASHI-equipment-W5 (opus/high) | 事前登録予測の照合。作成者が使っていない製品化・現場適用の事例（FY2015有報の暑さ指数ウォッチャー、2023年in-DUCT、2026年GXスチール設備資材）の時期を規制施行年と対照。 | 研究先行の部分は反する新証拠がなく維持される。製品化・現場適用について、規制施行年に同期する事例は涼人（2025）1件で、暑さ指数ウォッチャー（FY2015）は熱中症対策義務化の約10年前、in-DUCT（2023）は特定の規制施行と結びつかず、GXスチール設備資材（2026）は自社Scope3目標と結びつけて説明されている。「製品化は施行年±1年に集中」という予測は過去事例では4件中1件のみで、一般化は支持されない。判定：mixed。製品化を規制同期型と自律型の二経路に分けた版3（H-OBAYASHI-ER-03）を登録。予測1（建築物LCA制度化の2年以上前の研究題名）は制度施行時期が未確 |  |
| V-OBAYASHI-ER-006 | H-XE-03 | mixed | True | FY2021〜FY2025 | OBAYASHI-equipment-W5 (opus/high) | 事前登録予測1の照合。大林組の連結・単体Scope1+2の年次系列（FY2021〜FY2025）で年5%超の変化を抽出し、同年度の再エネ調達・燃料属性・資産・定義の記載と対照（作成者が使っていない単体エネルギー表を使用）。 | 年5%超の変化は連結3件（−22.6・−5.2・+7.4%）、単体3件（−27.7・−7.2・−8.5%）。連結2021→22・2022→23と単体2021→22は再エネ調達（単体再エネ822→63,084→111,864MWh）と同年度、単体2024→25は軽油代替燃料の拡大と同年度で、調達属性の項が大きいことは支持される。ただし（a）連結2023→24の+7.4%（単体以外のScope1+29%）は同年度の資産・定義事象を確認できず、（b）2021→22の連結減少の過半（45.6千t）はScope1（建設現場の軽油使用量−9%）で、属性・資産・定義・運用効率のいずれでもない「施工量（活動量 |  |
| V-OBAYASHI-ER-007 | H-XE-01 | supports | True | 1966〜2026 | OBAYASHI-equipment-W5 (opus/high) | 反証条件の照合（技術者・施工者型の本体で設備研究が途絶し子会社のみに移るか）。大林組本体名義の技術研究所報（1966創刊〜2026）と、設備子会社オーク設備工業の公開情報を対照。 | 大林組本体は設計・施工の技術判断を担い（設計本部設備設計部、技術研究所、C-OBAYASHI-E-048、C-OBAYASHI-E-049）、本体名義の研究所報は1966年創刊から2025年号まで空調・換気・熱環境の題名を継続して含む（C-GCN-E-016、C-OBAYASHI-E-022）。設備子会社オーク設備工業は一級建築士事務所と設計・監理を営業種目に持つが（C-OBAYASHI-ER-011）、研究刊行物は今回の取得範囲にない。反証条件（本体の研究途絶・子会社への移転）は成立しない。判定：supports（弱）。総合建設本体は「技術判断を担う本体」の典型であり、識別力は資本保有型の本 |  |
| V-OBAYASHI-ER-008 | H-OBAYASHI-E-04 | mixed | True | 2003〜2026 | OBAYASHI-equipment-W5 (opus/high) | 予測2（取得先の案件にDC・半導体が占める）と予測1（取得後の人員増）を、作成者・前検証者が使っていないオーク設備工業の会社概要・沿革・実績一覧で照合。 | オーク設備工業は東芝系の全国空調工事会社として発足し2003年に大林グループ入りした汎用の空調・衛生工事会社で、掲載75件のうち半導体製造関連は東芝系譜の顧客3件（約4%）、データセンターは掲載なし。従業員は284名（2026-03）で、X-GCN-E-006の記載（277名、2024-03）からの増加は小さい。富士防災の取得目的もDC・半導体特化ではない（V-GCN-E-015）。一方、2025年のGCON等の取得は半導体・DC向けの設備専門人材の確保と明記される（C-OBAYASHI-E-013）。「連続的なDC・半導体志向の資本配分」という原陳述は国内取得には当てはまらない。判定：mix |  |
| V-SHIMIZU-ER-007 | H-GCN-E-09 | mixed | True | FY2021〜FY2024 | SHIMIZU-equipment-W5 (opus/high) | 清水の作成者未使用年（FY2021・FY2022・FY2024）のKAMと事業等のリスクの価格変動条項記載で予測1・予測3を照合 | 予測1（損失計上社は設備工事を独立の損失要因として数値化しない）は清水で4年とも成立。予測3（大型損失を出さなかった社は価格転嫁条項等で差がある）に対しては、清水自身がFY2021時点で「原則として」物価変動に基づく請負代金変更条項を盛り込むとしながら損失を計上しており（C-SHIMIZU-ER-008）、条項の有無ではなく適用の実効性（契約・着工から調達までの期間、交渉力）が差を生む可能性を示す。条項の存在で損失社と非損失社を分ける説明には清水が弱い反例となる。 |  |
| V-SHIMIZU-ER-008 | H-XE-02 | mixed | True | FY2017〜FY2024 | SHIMIZU-equipment-W5 (opus/high) | 清水の連結経常利益率FY2017〜FY2024（作成者未使用のFY2017〜FY2020・FY2024を含む）を、V-XE-009の専門工事会社の同時期の率変化と対照 | 方向と大きさは支持：清水の経常利益率はFY2019 8.12%→FY2023 −0.99%（−9.1pt）で、V-XE-009の総合建設4社（−1.7〜−7.7pt）より大きく、専門工事会社（−0.1〜+4.0pt）と対照的。FY2024に+4.7pt回復し、損失を引当金で吸収した後の回復局面にある。ただし時期は機構だけでは説明できない：率の低下はFY2020（7.24%）・FY2021（3.40%）と投入物価上昇が本格化する前に始まっており、受注時の価格競争（低採算受注）という別の変数が必要。予測1・2（次の局面）は将来値で未検証。 |  |
| V-SHIMIZU-ER-009 | H-XE-03 | supports | True | FY2017〜FY2025 | SHIMIZU-equipment-W5 (opus/high) | 清水のScope1+2の版間変化（有報FY2022・FY2024、公式サイト）を予測1（年5%超の変化には資産イベント・定義変更・調達属性変更が同年度に開示される）に照合 | 2022年度実績214,709t（2017年度基準275,575t比−22%）から2023年度基準325,340tへの+51.5%の跳ねは、基準年の再設定と目標体系の変更（定義変更）と同時に開示されており、運用効率では説明できない規模で予測1と整合。2023年度基準→2025年度実績の−5.6%（2年、年率約−2.8%）は年5%未満で、同時期に新規着工現場の電力100%再エネ化（調達属性、C-SHIMIZU-E-025）が開示されている。運用効率のみによる年5%超の削減の開示はなく、反証条件は不成立。 |  |
| V-SHIMIZU-ER-010 | H-XE-01 | supports | True | FY2017〜FY2024 | SHIMIZU-equipment-W5 (opus/high) | 清水の研究開発費の本体（単体）比率8年系列と、技術成果の名義・流通経路（FY2019有報）を予測（技術者・運転者型の本体では本体名義の設備研究が継続）に照合 | 設計・施工の技術判断を担う本体型の清水では、研究開発費の94.9〜98.6%が当社（単体）に計上され（FY2017〜FY2024）、技術研究所（252人）を本体が保有し（C-SHIMIZU-E-015）、空調・熱の成果は本体名義で8年連続記載される（C-SHIMIZU-ER-005）。子会社（テクネット）は技術商品の流通を担うが研究名義は本体に残る。研究の子会社への移転は観測されず、予測と整合。 |  |
| V-SHIMIZU-ER-011 | H-GCN-E-07 | supports | True | FY2017〜FY2024 | SHIMIZU-equipment-W5 (opus/high) | 清水の作成者未使用年（FY2017〜FY2020）を含む研究開発費と経常利益の前年比で、利益減少年の研究開発費の方向を照合 | 清水の経常利益減少年はFY2020（−23.6%）、FY2021（−52.2%）、FY2023（損失転落）で、研究開発費はそれぞれ+12.1%、+9.5%、+11.8%と増加。予測1（上場社は利益減少年にも研究開発費を減らさない）と整合し、作成者未使用のFY2020でも成立。 |  |
| V-TAKENAKA-ER-005 | H-XE-01 | supports | True | 全期間（2026-12-06時点） | TAKENAKA-equipment-W5 (opus/high) | 竹中グループ内の法人別検定：著者が用いたC-XE-006（2015〜2025年・本文語『空調』の法人横断件数）とは別に、グループ内の役割の異なる法人（設計施工本体、土木子会社、建物管理子会社、設備工事子会社、持株会社）のJ-STAGE所属件数を取得（S-TAKENAKA-ER-002）。反証条件の後 | 設計・施工・研究を担う本体（竹中工務店）は全誌3,867件・空調学会大会1,019件で、索引上の年代別件数も1990年代138件→2020〜2026年330件と途絶していない（C-TAKENAKA-E2-024。年代別内訳はmetadata_onlyの索引応答のみに依拠し未確認、総数は本タスクで再確認）。資本保有体の持株会社TAKプロパティは該当なし、設備工事子会社TAKイーヴァックも該当なし、建物の運転・管理を担うアサヒファシリティズは8件（2024年のスマートビル研究を含む）と少数ながら存在した。空調特許の出願人も本体である（C-TAKENAKA-E2-025）。予測（資本保有体の本体は少 |  |
| V-TAKENAKA-ER-006 | H-XE-02 | mixed | True | FY2014〜FY2025 | TAKENAKA-equipment-W5 (opus/high) | 著者のRUN-XE-01（竹中は2014〜2024年の連結経常利益率）に、未使用のFY2025決算概要（S-TAKENAKA-E-003）を加え、投入物価上昇局面での元請の利益率低下と回復の時期を確認。 | 竹中の連結経常利益率は2019年6.62%から2022年2.86%へ3.8ポイント低下し（RUN-XE-01入力）、同期間に専門工事会社の率は横ばい〜上昇であった（V-XE-009）。元請の利益率低下が先行し大きいという予測1の過去局面版と整合する。2023年3.68%、2024年4.43%と回復し、FY2025は営業利益929億円（+75.0%、売上比約5.8%）で『建設事業の採算性改善』が主因とされた（C-TAKENAKA-E-037）。固定価格の旧契約の消化と再価格設定済み案件への入替えという解釈と矛盾しないが、FY2025の単体営業利益には退職給付会計の見直し等131億円の一時的利益が |  |
| V-TAKENAKA-ER-007 | H-XE-03 | mixed | True | 2019〜2025 | TAKENAKA-equipment-W5 (opus/high) | 竹中グループのScope1+2の年次変化（2019〜2025年）を、同年度に開示された資産イベント・定義変更・調達属性の変更と照合し、単体の建設活動量（延べ床面積・軽油・電力）との連動を確認（RUN-TAKENAKA-ER-01 §1・§2、著者未使用の単体マテリアルフロー系列）。予測2は既存の竹中 | 前年比5%超の変化は4年（2021年−8.6%、2023年+47.5%、2024年−33.2%、2025年−27.9%）。2025年は合計の算定基準がロケーション基準からマーケット基準に切り替わり（減少の約51%）、GHG化の注記もあり、予測1の『調達属性・定義変更』に該当する。2023年は第三者検証開始の注記があるが数値への影響は不明。2021年・2024年は開示された定義・資産イベントがなく、グループScope1は単体の軽油使用量とr=0.97で連動しており、主因は施工活動の燃料使用量（工事の進捗・工種構成）である。運用効率のみで年5%超の削減を同一境界で定量開示した例はなく、反証条件は成 | K-TAKENAKA-ER-001 |
| V-TAISEI-ER-002 | H-GCN-E-09 | mixed | True | FY2022〜FY2025 | TAISEI-equipment-W5 (opus/high) | 大成建設のFY2022〜FY2025のKAM・全文語検索（著者が用いた損失期の経営成績記述とは別の節）で予測1・2を点検 | 予測1（損失計上社の会社開示は設備工事を独立の損失要因として数値化しない）は大成で成立。予測2（KAMまたは決算説明資料で設備工事価格に言及する社が損失計上社の過半）は、KAMに限れば清水のみ（大成・大林組は言及なし）で3社中1社にとどまり、決算説明資料が未確認のため判定保留。「分離できない」という中核主張には反しない。 |  |
| V-TAISEI-ER-003 | H-XE-02 | supports | True | FY2022〜FY2025 | TAISEI-equipment-W5 (opus/high) | 元請側の予測を、著者が用いていない大成建設の経営成績の説明文（価格転嫁・不採算工事減少）、受注・繰越表、工事損失引当金の推移で点検 | 大成はFY2022〜23に見積提出後の長期化した固定価格の大型工事で損失を吸収し（C-TAISEI-E-013）、工事損失引当金はFY2024末1,027億円をピークにFY2025末764億円へ減少（C-TAISEI-E-015）、FY2025に「価格転嫁が着実に進展」し建築は不採算工事の減少で利益率が好転した（C-TAISEI-ER-003）。建築の繰越/売上はFY2025で約2.2年分（C-TAISEI-ER-004）で、損失の底（FY2023）から回復（FY2025）まで2期の遅れは契約期間の長さと整合する。元請側の機構（固定価格の吸収→再価格設定後の回復）は支持。ただし専門工事会社の1 |  |
| V-TAISEI-ER-004 | H-XE-03 | inconclusive | True | FY2022〜FY2024 | TAISEI-equipment-W5 (opus/high) | 大成建設のScope1+2・Scope3（カテゴリ1+11）の基準年更新と変化幅で会計回路の各項を点検 | Scope1+2は2022年度318千t→2024年度305千t（−4%、2年で年5%未満）で、基準年値は対象会社追加により更新されており「定義・範囲変更」項の存在は確認できる。ただし年5%超の変化がなく予測1の検定対象にならない。カテゴリ1+11は7,458千t→5,393千t（−28%）でScope1+2の約18倍の規模にあり、建物設備の運用排出がScope3側に置かれる構図とは整合するが、カテゴリ11単独の系列・算定方法は未取得で、変動様式の判定はできない。 |  |
| V-TAISEI-ER-005 | H-XE-01 | supports | True | 2015〜2025 | TAISEI-equipment-W5 (opus/high) | 大成グループ内の本体（設計施工・技術判断）と設備施工子会社（大成設備）のJ-STAGE所属件数を比較（著者のRUN-XE-02とは別に検索を再実行） | 所属「大成建設」×「空調」（2015〜2025年）は253件で著者の集計（C-XE-006）を再現し、所属「大成設備」は3件（実測解析1件、取扱説明書指針2件）にとどまった。大成設備は空調・衛生・電気の施工を担う専門工事会社だが技術判断（設計・仕様決定）は本体にあり、知識の名義は施工の担い手ではなく技術判断の担い手に現れるという予測と整合する。同時に「設計・施工・専門工事の本体」を一括りにすると、グループ内で技術判断を持たない施工子会社は例外となるため、役割の判定は「施工」ではなく「技術判断」で行う必要がある。 |  |
| V-TAISEI-ER-008 | H-GCN-E-10 | supports | True | FY2021〜FY2025 | TAISEI-equipment-W5 (opus/high) | 大成単体の完成工事原価の外注費構成（著者未使用）と大成設備の売上規模を対比するモデルB（S/外注費）の点検 | 外注費は単体完成工事原価の61〜68%（FY2025 7,564億円）で、大成設備の売上486億円は外注費の約6.4%に相当する。大成設備の売上が全額親会社向けでも外注の9割超はグループ外に向かうため、「施工実体の大半はグループ外の専門工事業者」はより保守的でない前提（設備比率φの仮定不要）でも成立する。ユアテックの主要完成工事に大成建設発注案件がある（C-XE-003）こととも整合。子会社の親会社向け比率（予測2）と公開事例の設備施工者（予測3）は大成では未取得。 |  |
| V-TAISEI-ER-009 | H-GCN-E-05 | supports | True | FY2022〜FY2025 | TAISEI-equipment-W5 (opus/high) | 大成建設の排出目標の基準年更新（著者未使用のC-TAISEI-E-041）で再定義の業界共通性を点検 | 大成もScope1+2の基準年値・目標値を対象会社追加（ピーエス三菱・東洋建設の連結化等）により更新しており、総合建設5社に算定範囲の再定義が共通するという主張と整合する。予測1（2026〜2028年に3社以上の変更）は将来であり未判定。 |  |
| V-EXEO-ER-009 | H-XE-02 | mixed | True | FY2021〜2026中間 | EXEO-equipment-W5 (opus/high) | 予測の検定（エクシオ旧都市インフラ・社会インフラ系列とCFO説明） | 予測2（専門工事会社の採算改善は受注時点の逼迫から1〜2期遅れる）：エクシオ都市インフラは受注急増（FY2023 +29.7%）の2期後のFY2025に利益率+0.70pt、2026年度中間にさらに上昇し、CFOは低利益案件の工期長期化による残存を要因に挙げる（C-EXEO-ER-012）。契約時点の価格設定が遅れて採算に出るという機構は支持。ただし仮説の付随命題『先行指標は電気では受注伸び』はエクシオ（電気・通信）では成立せず、繰越代理の方が利益率変化と同方向（C-EXEO-ER-017）。予測1（総合建設の利益率低下が先行）・予測3（未使用同業の同期）はエクシオ単独では検定不能。 |  |
| V-EXEO-ER-014 | H-XE-03 | supports | True | FY2020〜FY2025 | EXEO-equipment-W5 (opus/high) | 予測の検定（エクシオFY2024→FY2025のScope1+2変化） | FY2025のScope1+2変化は−7.5%（5%超）で、同年度に電力調達属性の変更（自社管理拠点の再エネ由来電力100%達成）と車両の電動化（EV等100%）が開示されており、予測1（5%超の変化の大半に資産・定義・調達属性の変化が同年開示される）と整合。運用効率（拠点設備の運転改善）による削減の定量開示は無い。予測2（Cat11の変動様式は算定アルゴリズムで決まる）について、エクシオのCat11は売上原単位が年々低下（1.25→1.15t/百万円）しつつ当年は売上と同方向で、金額原単位型の変種とみられるが算定法は非開示。 |  |
| V-KAJIMA-ER-004 | H-XE-01 | supports | True | 2015〜2026 | KAJIMA-equipment-W5 (opus/high) | 鹿島グループ内の法人別検定：本体（設計・施工の技術判断）、建物総合管理子会社（運用・保全）、設備工事子会社（施工）のJ-STAGE所属件数と題名の主題を照会（作成者は本体の件数のみ使用、子会社は未使用） | 技術判断を担う本体は空調226件・BEMS34件で予測と整合。運用・保全を担う鹿島建物総合管理は27件（空調21件）で、題名は竣工後の運用実績・保全データ解析・換気量実測など自らの役割（運転・保全）に対応した主題に集中した。施工実体の一部を担うクリマテックは6件と少なく、主題は給水設計原単位など設計寄り。技術知識は役割を担う法人の名義に、役割に対応した主題で現れるという機構はグループ内でも再現した。反証条件（技術者型本体での研究途絶）には当たらない。補足：施工を担う子会社の件数が少ないことは、施工実務の知識が論文化されにくいことを示唆し、M1を『設計・運転の判断』に限定する方が精確である。 |  |
| V-KAJIMA-ER-005 | H-XE-02 | mixed | True | FY2019〜FY2025 | KAJIMA-equipment-W5 (opus/high) | 作成者未使用の単体経常利益率（FY2021〜FY2025）と建築受注の特命比率で、元請の採算回復の時点を確認（連結はRUN-XE-01の既存系列） | 連結経常利益率は2019→2023年に−1.7pt（総合建設4社で最小）、FY2024も5.5%と低位で、FY2025に7.8%へ回復した。単体経常利益率は7.2〜7.4%（FY2021〜FY2023）→8.1%（FY2024）→11.1%（FY2025）。元請側の採算回復が投入物価上昇局面の後に遅れて現れ、同時期に建築受注の特命比率が45.0%→52.7%へ上昇したことは、『採算は価格再設定の時点で分かれる』という駆動差の記述と整合する。会社自身も建築事業の売上総利益率上昇（9.6%→11.8%）を『受注時利益率の向上』に帰しており（C-KAJIMA-ER-017）、価格再設定が受注時点で起 |  |
| V-KAJIMA-ER-006 | H-XE-03 | mixed | True | FY2021〜FY2025 | KAJIMA-equipment-W5 (opus/high) | 予測1の検定：グループScope1+2の年5%超変化と同年度の開示事象の照合、Scope1と単体建設現場化石燃料の連動（作成者未使用のScope1・2別系列と単体エネルギー表、RUN-KAJIMA-ER-01）。予測2は単体カテゴリ11で確認 | 年5%超の変化は2回（FY2022 +14.7%、FY2025 −8.8%）。FY2025は調達属性の変更（グリーン電力の初計上、カーボンニュートラル都市ガス）が同年度に開示され整合するが、属性項で説明できるのは一部で、現場化石燃料も−12%であった。FY2022は資産イベント・定義変更・属性変更の開示がなく、現場化石燃料+26%（活動量）と同時に起きた。Scope1の変化は現場燃料とr=0.996で連動し、総合建設のScope1+2は建物設備の運用ではなく施工の活動量が支配する。予測1の『大半』は1/2で成立しない。予測2（竣工コホート×供用年数型のカテゴリ11は売上の5倍以上変動）は単体1 | K-KAJIMA-ER-001 |
| V-KANDENKO-ER-009 | H-XE-02 | mixed | True | FY2014〜FY2025 | KANDENKO-equipment-W5 (opus/high) | 関電工への適用検証：予測2（専門工事会社の採算改善は受注時点の逼迫から1〜2期遅れる）と反証条件（採算改善が受注逼迫より先行）を、作成者未使用の提出会社完成工事総利益率系列（RUN-KANDENKO-ER-01）で検定し、予測1をRUN-XE-01の総合建設との比較で確認 | 総利益率の年差分は繰越比変化の1期遅れと−0.02、2期遅れと−0.55で、『1〜2期遅れの採算改善』は関電工では観察されず、採算は受注伸び(t)と同時に動く（+0.65）。仮説は先行指標が電気では受注伸びとして現れることを許容しているため主張の型とは整合するが、予測2の時間遅れ構造は関電工に当てはまらない。予測1（総合建設の利益率低下が先行し大きい）は、2019→2023年に総合建設4社の経常利益率が全て低下した期間に関電工の提出会社総利益率は+2.29pt上昇しており（C-KANDENKO-ER-014、RUN-XE-01）方向は一致。判定：mixed。 |  |
| V-MEC-ER-009 | H-XE-03 | mixed | True | FY2019〜FY2025 | MEC-equipment-W5 (opus/high) | 予測1（年5%超のScope1+2変化の大半に資産イベント・定義変更・調達属性変更のいずれかが同年度に対応）と反証条件（同一境界・同一係数での運用効率のみによる年5%超削減の定量開示）を、三菱地所のESGデータ年次系列FY2019〜FY2025（境界注記・延床面積・再エネ量・ガス熱量）で年度ごとに分 | 5%超の変化5回のうち4回（FY2021境界変更＋再エネ、FY2022再エネ、FY2023延床面積−13.2%＋ガス係数低下、FY2025再エネ61.9→100%）は同年度の資産・定義・調達属性で説明でき、予測1は成立。反証条件の定量開示は無く、統合報告書2026は省エネ・運用改善を挙げるが寄与量を示さない（C-MEC-ER-012）。ただしFY2020の−13.3%は電力使用量−17.5%（テナント込み境界）が主因で、再エネは+2ポイントのみ、延床面積は+2.8%であり、4項のどれにも当たらない需要側の活動量（在館）変動である（K-MEC-ER-001）。分解式に需要・活動量項が必要。 | K-MEC-ER-001 |
| V-TAKASAGO-ER-009 | H-XE-01 | supports | True | 2015〜2025 | TAKASAGO-equipment-W5 (opus/high) | 作成者が用いた本体件数（RUN-XE-02）に加え、未使用の子会社名義（日本ピーマック、TMES、旧丸誠）のJ-STAGE所属件数と題名で、技術判断を担う法人の名義に成果が出るかを確認 | 設計・施工を担う本体（211件）、機器の設計・製造を担う日本ピーマック（20件：水熱源ヒートポンプ、潜顕分離、ウォールスルー空調等の機器開発・実証）、運転・保守・設備総合管理を担うTMES（11件：データセンター熱源改修後の性能検証、LCC削減、異常検知）のいずれにも、それぞれの役割に対応する主題の成果が名義として現れた。役割に応じて知識の所在が分かれるという命題と整合する。ただし高砂グループには資本保有のみの本体が無く、予測1・3の対照（資本保有体に成果が出ない）は検定できないため、支持は弱い。 |  |
| V-TAKASAGO-ER-010 | H-XE-02 | mixed | True | FY2020〜FY2026上期 | TAKASAGO-equipment-W5 (opus/high) | 高砂の単体系列（投入物価上昇局面FY2021〜FY2022とその後）と、作成者が使っていないFY2026上期の同業比較で予測2・3を点検 | 高砂の完成工事総利益率はFY2020 12.9%→FY2021 14.1%→FY2022 13.9%と資機材高騰期に小幅に下がり、FY2023 17.0%から上昇した。受注伸び（FY2022 +9.2%、FY2023 +14.0%）の後に採算が改善した順序は「受注時に価格を再設定できる専門工事会社は1〜2期遅れて採算化する」と整合する。他方、仮説が空調の先行指標とする繰越比はFY2023の採算改善に先行しておらず（C-TAKASAGO-ER-009）、FY2026上期には受注+35.8%の下で高砂だけが同業の採算上昇から外れた。機構の向きは整合するが、先行指標と個社の時期は一致しない。 |  |
| V-TAKASAGO-ER-011 | H-XE-03 | inconclusive | False | 2019〜FY2025 | TAKASAGO-equipment-W5 (opus/high) | 高砂の有報でScope1+2の年度系列・変化要因の開示を点検 | 高砂の有報は2019→2024年度の累計△24.4%と施策（HV・EV化、LED化、コーポレートPPA等の再エネ電力、空調の効率的利用、施工プロセス改革）を記すが、年度別系列がなく、年5%超の変化の年度と同年度の事象を対応づけられない。施策に調達属性（PPA）が含まれる点は分解式と矛盾しない。Scope1+2（約8千t）はScope3（約5,402千t）の約0.15%で、建物設備の運用排出がScope3側に置かれるという命題と整合するが、予測1・2は検定できない。 |  |
| V-SANKI-ER-007 | H-XE-01 | supports | True | 2000〜2025 | SANKI-equipment-W5 (opus/high) | pre-registered prediction check（予測2：本体が設計・施工を内製する技術者型では本体名義の成果が子会社以上）：作成者未使用の2000〜2014年と子会社6名義のJ-STAGE所属件数（RUN-SANKI-ER-03）、R&D体制の一次資料 | 三機は本体が設計・施工管理・研究を担う専門工事会社で、R&Dセンター（53名）と三機テクノセンターは本体にある。J-STAGEの所属件数は本体が2000〜2014年360件・2015〜2025年159件に対し、施工を受託する100%子会社（三機テクノサポート2件、三機産業設備は応答なし）や環境系子会社（三機化工建設4件ほか応答なし）はごく少ない。技術判断を担う法人本体に設備知識の名義が現れるという予測と整合し、反証条件（技術者型の本体で研究が途絶し子会社に移る）には当たらない。補足：本体の年あたり件数は約24件→約14件に減ったが、研究開発費は増えており（C-SANKI-ER-012）、名義の |  |
| V-SANKI-ER-008 | H-XE-02 | mixed | True | FY2011〜FY2026 H1 | SANKI-equipment-W5 (opus/high) | pre-registered prediction check（予測2：専門工事会社の採算改善は受注時点の逼迫から1〜2期遅れる／反証：採算改善が逼迫に先行）：三機のFY2011〜FY2026中間期の受注伸び・繰越比と粗利率（RUN-SANKI-ER-01、作成者未使用の受注伸び遅れ相関とFY202 | 三機では粗利率変化と受注伸び(t−1)の相関0.38が同時(t)0.19を上回り、FY2022・FY2024の受注増（+18%、+16%）の後にFY2023〜FY2025の粗利率上昇、FY2026中間期は受注減でも粗利率上昇と、1期程度の遅れは予測と整合する。一方、FY2015には繰越比低下・受注微増の直後に粗利率が+3.0pt上がっており（C-SANKI-ER-020）、採算改善が逼迫に先行した事例が1回ある。総合建設との比較（予測1）は本タスクで新データを加えていない。 |  |
| V-SANKI-ER-009 | H-XE-03 | mixed | True | 2020〜2025年度 | SANKI-equipment-W5 (opus/high) | pre-registered prediction check（予測1：年5%超のScope1+2変化の大半に資産イベント・定義変更・調達属性変更が同年度開示）：W2未使用の2021年度を含む三機のScope1・Scope2系列（ESGデータ2026、RUN-SANKI-ER-02） | 年5%超の変化は3回（2022年度−30.5%、2023年度−14.7%、2025年度−20.2%）。2023年度は自己託送型太陽光PPAの運用開始、2025年度は他拠点の再エネ電力契約という調達属性・資産イベントが同年度に開示され、Scope2の減少（−17.7%、−26.4%）が主因で整合する。2022年度（Scope2−41%）は同年度の開示を確認できず、3回中2回の説明で「大半」は形式上成立する。ただし2023年度・2025年度はエネルギー使用量も−10.5%・−8.7%と大きく、Scope1も−11%・−13%で、運用・活動量の項が年数%以下にとどまるとは言い切れない（効率と活動量の |  |

## 転用（14）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|
| X-GCN-E-002 | H-TAISEI-E-04 | TAISEI | OBAYASHI | partially_supported | V-GCN-E-009 | 大林組FY2021の損失説明・KAMは資材・労務価格のみで設備への言及なし。ただし開示粒度の問題で設備寄与の否定にはならない。 |
| X-GCN-E-006 | H-SHIMIZU-E-04 | SHIMIZU | OBAYASHI | partially_supported | V-GCN-E-004 | オーク設備工業の売上は未取得（従業員277名、2024年3月）。外部サブコン（三機工業）施工の公開事例あり（C-OBAYASHI-E-006）。M&Aで設備子会社を拡充している点は他社と異なる（H-OBAYASHI-E-04）。 |
| X-GCN-E-008 | H-TAKENAKA-E-02 | TAKENAKA | OBAYASHI | partially_supported | V-GCN-E-016,V-GCN-E-011 | 大林組では性能以外（範囲・グループ規模）の要因が支配的という点は成立するが、要因は面積ではなく算定範囲。 |
| X-GCN-E-009 | H-OBAYASHI-E-01 | OBAYASHI | TAKENAKA | partially_supported | V-GCN-E-011,V-GCN-E-016 | 竹中ではカテゴリ11と施工延べ床面積の相関r=0.59（n=7）で正だが予測閾値0.8未満。面積当たりは低下トレンドがあり「ZEB化の効果が現れない」は竹中では不成立。 |
| X-GCN-E-010 | H-OBAYASHI-E-01 | OBAYASHI | KAJIMA | testing | V-GCN-E-006 | 鹿島は竣工面積を非開示。カテゴリ11は売上と無相関。面積データ取得後に検証。 |
| X-GCN-E-013 | H-SHIMIZU-E-03 | SHIMIZU | OBAYASHI | partially_supported | V-GCN-E-003,V-GCN-E-011 | 範囲・方法変更は面積当たりの不連続からの推定で、注記による確認は未了。 |
| X-GCN-E-017 | H-TAISEI-E-02 | TAISEI | OBAYASHI | supported | V-GCN-E-010 | 運用時CO2削減量・削減率は設計施工案件の評価値。 |
| X-GCN-E-019 | H-TAISEI-E-03 | TAISEI | OBAYASHI | partially_supported | V-GCN-E-013 | Scope2実質ゼロは証書調達（電力使用量は増加）。建物LCAではなく企業排出での類推。 |
| X-GCN-E-021 | H-OBAYASHI-E-03 | OBAYASHI | TAISEI | partially_supported | V-GCN-E-014 | 設備資材の低炭素調達は自社研究施設（幸手）で先行。顧客負担案件の比較データはない。 |
| X-XE-009 | H-GCN-E-09 | GCN | HVC・EIC（専門工事会社の同時期採算） | supported | V-XE-009 | 投入物価上昇局面で元請（固定価格）が損失、専門工事会社（受注時再価格設定）が採算改善という分担の対照。 |
| X-XE-010 | H-GCN-E-07 | GCN | EIC（関電工・エクシオ） | partially_supported | V-XE-010 | 利益減少年に関電工は増額、エクシオは−2%（小幅）。 |
| X-XE-012 | H-GCN-E-01 | GCN | HVC（三機）・EIC（エクシオ）・RED（三菱地所） | partially_supported | V-XE-012 | 竣工コホート×供用年数型の算定でのみ高変動。算定アルゴリズムが適用条件。 |
| X-XE-014 | H-GCN-E-05 | GCN | EIC（エクシオ）・TRG（双日） | supported | V-XE-014 | 算定再定義は業種横断の移行期現象。 |
| X-XE-025 | H-GCN-E-10 | GCN | クラスタ外の設備工事会社（受注側） | supported | V-XE-025 | 受注側の主要工事一覧でゼネコン発注の設備施工を確認。 |

## 反例（13）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-GCN-E-001 | H-OBAYASHI-E-01 | OBAYASHI | OBAYASHI | revalidated | OBAYASHI-equipment-validation | 大林組のカテゴリ11は単体設計施工の設計延べ面積と負相関（r=−0.94）で、面積当たりは1.19→6.57t/m2と5.5倍。予測「竣工面積とr>0.8」に反する。 |
| K-GCN-E-006 | H-OBAYASHI-E-02 | OBAYASHI | OBAYASHI | revalidated | OBAYASHI-equipment-validation | 土壌汚染対策法（2003）前の2000〜2002年に土壌VOC研究4件、熱中症義務化（2025）の4〜5年前に暑熱研究。研究は規制に追随せず先行。 |
| K-GCN-E-010 | H-OBAYASHI-E-03 | KAJIMA | OBAYASHI | revalidated | OBAYASHI-equipment-validation | カテゴリ1は鹿島（FY2022）・竹中（2021）でも同時期にピーク後低下しており、大林組のカテゴリ1低下を自社の低炭素資材採用に帰属させる予測は識別力がない。 |
| K-JPOWER-ER-001 | H-XE-01 | J-STAGE所属：電源開発（本体）と設計・施工・環境設備子会社（S-JPOWER-ER-001） | JPOWER,TEPCO,KEPCO,CHUBU | revalidated | XFER-equipment-CROSS | 電源開発の本体は技術者・運転者型で全1,140件を本体名義で発表するが、空調は15件（建物主題5件）で、発表はダム・ボイラ・ガス化・揚水・石炭灰・脱硫に集中し、子会社名義でも空調0件。『本体の役割』を領域横断で分類すると技術者・運転者型の例外になる。役割を設備領域（プラント・土木／建物・需要側）ごとに定義し直すべき。 |
| K-JPOWER-ER-002 | H-XE-03 | 電源開発 ESGデータ FY2023〜FY2025（S-JPOWER-E-002） | JPOWER,KEPCO,SUMITOMO_CORP | revalidated | XFER-equipment-CROSS | 発電事業者の国内Scope1のFY2024 +6.4%は石炭使用+5.6%・発電+4.2%の活動量（稼働）が主項で、分解式『資産イベント＋定義変更＋調達属性＋運用効率』のいずれにも当たらない。またFY2025はScope1 -5.7%（海外-25.8%）をScope2の定義変更+93万tが相殺し、合計の年変化が5%未満に隠れる。燃焼資産を持つ主体では活動量項を加え、項別に検定すべき。 |
| K-TEPCO-ER-002 | H-XE-01 | TEPCO | TEPCO | revalidated | XFER-equipment-CROSS | 東京電力グループ内で、DCを運用する持分法会社アット東京の名義の文献は0件、設計会社の東電設計は全187件中空調2件。役割『運転者』『設計者』は対象分野（建築設備か否か）と運転の内製・委託を限定しないと名義の所在を予測できない。 |
| K-OBAYASHI-ER-001 | H-XE-03 | OBAYASHI | OBAYASHI | open | equipment-CROSS-validation | 大林組連結のScope1+2は2021→2022年度に−22.6%（83.7千t減）で、再エネ調達（Scope2）の寄与は38.1千tにとどまり、過半はScope1（建設現場の軽油使用量−9%）の減少であった。総合建設の自社排出は施工量（活動量）に比例する燃料燃焼が支配的で、H-XE-03の分解式（資産イベント＋定義変更＋調達属性＋運用効率）には活動量の項がない。施工会社に適用する際は活動量項を加えるか、資産イベントの定義に施工量変動を含めることを明示する必要がある。 |
| K-OBAYASHI-ER-002 | H-GCN-E-02 | OBAYASHI | OBAYASHI | open | equipment-GCN-validation | 大林組単体のカテゴリ11は連結の86.7〜90.1%を占め、2021→2025年度の連結増加の84%が単体で生じた。H-GCN-E-02の「グループ全体（海外子会社を含む）の竣工規模に追随」という機構に反する。改訂版H-OBAYASHI-ER-02で吸収済み。 |
| K-TAKENAKA-ER-001 | H-XE-03 | TAKENAKA | TAKENAKA,SHIMIZU,KAJIMA,TAISEI,OBAYASHI | revalidated | XFER-equipment-CROSS-revalidation（H-XE-03 発見元） | 竹中グループのScope1+2の前年比5%超の変化4年のうち、資産イベント・定義変更・調達属性の開示を伴うのは2025年（マーケット基準への切替が減少の約51%）と2023年（第三者検証開始、影響不明）のみで、2021年・2024年はグループScope1が単体の施工用軽油使用量（r=0.97）と連動した。元請の自社排出には『施工活動量（工事の燃料・電力投入）』の項が支配的で、H-XE-03の関係式（資産イベント＋定義変更＋調達属性＋運用効率）に欠けている。また竹中のカテゴリ11振幅は売上の4.6倍で予測2の5倍閾値をわずかに下回る。 |
| K-TAISEI-ER-001 | H-TAISEI-E-02 | TAISEI | TAISEI,TAKENAKA,OBAYASHI,KAJIMA | open | TAKENAKA-equipment-validation,OBAYASHI-equipment-validation,KAJIMA-equipment-validation | 大成建設所属の学会講演論文で、顧客建物（公共研究施設FY2019の太陽光抜き実績/計画0.74、大規模生産施設の運用1〜3年目で3年目は計画比+11%）の複数年の計画対実績が公表されている。H-TAISEI-E-02の反証条件が成立し、V-GCN-E-010・X-GCN-E-016〜018の「顧客建物の複数年実測対設計値の公表は見られない（クラスタ共通）」は有報・事業化資料に限った不在確認であり、学会経路（J-STAGE）で竹中・大林組・鹿島についても再確認が必要。 |
| K-EXEO-ER-002 | H-XE-02 | EXEO（旧都市インフラFY2022〜2025、2026年度中間期、統合報告書2026 CFOメッセージ） | KANDENKO,EXEO | open | KANDENKO-equipment-validation | H-XE-02の付随命題『利益率の先行指標は電気では受注伸び』に対し、電気・通信系のエクシオでは受注伸びと利益率変化が負相関（−0.51）、繰越代理と正相関（+0.44）で、空調型（繰越比）の挙動を示した（n=3）。会社は過去低利益案件の工期長期化による残存を要因に挙げる。業種別の先行指標の割当ては業種ではなく契約・繰越構成で決まる可能性。 |
| K-KAJIMA-ER-001 | H-XE-03 | KAJIMA（S-GCN-E-001 pp.5-7、FY2021〜FY2025） | SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA | revalidated | SHIMIZU-equipment-validation,TAISEI-equipment-validation,OBAYASHI-equipment-validation,TAKENAKA-equipment-validation | 鹿島グループのScope1+2のFY2022の+14.7%は、資産イベント・算定定義変更・調達属性変更の開示を伴わず、単体の建設現場化石燃料+26%と同時に起きた（Scope1と現場燃料の対数変化r=0.996）。総合建設のScope1+2は施工の活動量に支配され、H-XE-03の分解式（資産イベント＋定義変更＋調達属性＋運用効率）には活動量の項が欠けている。予測1『年5%超変化の大半に同年度の事象開示』は鹿島で1/2。 |
| K-MEC-ER-001 | H-XE-03 | 三菱地所 ESGデータFY2019〜FY2020（S-MEC-E2-030）・クラウドBEMS論文（S-MEC-ER-002） | MEC | revalidated | XFER-equipment-CROSS | 三菱地所のFY2020のScope1+2 −13.3%は、テナント込み境界の電力使用量−17.5%がScope2 −17.3%とほぼ同率で動いたもので、再エネ比率は+2ポイント、総延床面積は+2.8%であり、分解式『資産イベント＋定義変更＋調達属性＋運用効率』のどれにも当たらない需要側の活動量（在館）変動である（COVID-19下と同時期）。K-JPOWER-ER-002の活動量項を需要側にも加える必要を示す。 |
