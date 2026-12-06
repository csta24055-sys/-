# 証拠パック｜OBAYASHI｜general（正本台帳からの自動生成・引用は各レコードIDで行う）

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

## 資料（32）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-015 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 1802.T (Obayashi Corporation) | https://query1.finance.yahoo.com/v8/finance/chart/1802.T?range=max&interval=1mo&events=div,split |
| S-GCN-G-015 | securities_report | 大林組（EDINET提出） | 2018-06 | FY2017 (2017-04-01〜2018-03-31) | partial |  | 大林組 有価証券報告書 第114期（EDINET S100DD1L） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100DD1L.pdf |
| S-GCN-G-016 | securities_report | 大林組（EDINET提出） | 2020-06 | FY2019 (2019-04-01〜2020-03-31) | partial | S-OBAYASHI-E-006 | 大林組 有価証券報告書 第116期（EDINET S100IYP5） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100IYP5.pdf |
| S-GCN-G-017 | securities_report | 大林組（EDINET提出） | 2023-06 | FY2022 (2022-04-01〜2023-03-31) | partial |  | 大林組 有価証券報告書 第119期（EDINET S100R95O） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100R95O.pdf |
| S-GCN-G-018 | securities_report | 大林組（EDINET提出） | 2025-06 | FY2024 (2024-04-01〜2025-03-31) | partial | S-OBAYASHI-E-002 | 大林組 有価証券報告書 第121期（EDINET S100W0FJ） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100W0FJ.pdf |
| S-GCN-G-022 | secondary_index | IRBANK（第三者集約サイト） | None | 2009〜2026年の有報提出一覧 | partial |  | IRBANK 決算まとめ（1803清水建設・1812鹿島建設・1801大成建設・1802大林組・E00169竹中工務店）書類ID一覧 | https://irbank.net/1801/results |
| S-OBAYASHI-G-001 | securities_report | 株式会社大林組（関東財務局提出） | 2026-06-24 | FY2025 (2025-04〜2026-03) | partial |  | 株式会社大林組 有価証券報告書 第122期（2025年4月1日〜2026年3月31日） | https://data.swcms.net/file/obayashi-ir/dam/jcr:f180e467-5834-4ba0-ab54-c456f6181cc6/S100YITC.pdf（大林組IR掲載、EDINET書類番号S100 |
| S-OBAYASHI-G-002 | securities_report | 株式会社大林組（関東財務局提出） | 2026-11-13 | FY2026上期 (2026-04〜2026-09) | metadata_only |  | 株式会社大林組 半期報告書 第123期中（2026年4月1日〜9月30日） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100ZGCH.pdf |
| S-OBAYASHI-G-003 | securities_report | 株式会社大林組（関東財務局提出） | 2016-06 | FY2015 (2015-04〜2016-03) | partial |  | 株式会社大林組 有価証券報告書 第112期（平成27年4月1日〜平成28年3月31日） | https://ir.obayashi.co.jp/ja/ir/data/fsa/main/08/teaserItems3/0/linkList/0/link/112_20160331.pdf |
| S-OBAYASHI-G-004 | securities_report | 株式会社大林組（関東財務局提出） | 2019-06 | FY2018 (2018-04〜2019-03) | partial |  | 株式会社大林組 有価証券報告書 第115期（2018年4月1日〜2019年3月31日） | https://ir.obayashi.co.jp/ja/ir/data/fsa/main/06/teaserItems3/0/linkList/0/link/115_20190331.pdf |
| S-OBAYASHI-G-005 | integrated_report | 株式会社大林組 | 2008 | FY2007 (2007-04〜2008-03) および平成15〜19年度推移 | partial |  | 大林組 アニュアルレポート2008（和文） | https://ir.obayashi.co.jp/ja/ir/data/report/main/00/teaserItems3/0/linkList/0111/link/ar08_J.pdf |
| S-OBAYASHI-G-006 | integrated_report | 株式会社大林組 | 2026 | FY2025 (2025-04〜2026-03) | partial |  | OBAYASHI CORPORATE REPORT 2026（統合報告書） | https://ir.obayashi.co.jp/ja/ir/data/report/main/011112/teaserItems2/02/linkList/0/link/CR2026_all.pdf |
| S-OBAYASHI-G-007 | diet_record | 国立国会図書館 国会会議録検索システム | 2018-02-08 | 2018-02-08 | partial | S-SHIMIZU-G-006 | 第196回国会 衆議院予算委員会 会議録（2018-02-08、リニア中央新幹線関連工事の入札談合疑惑に関する質疑） | https://kokkai.ndl.go.jp/txt/119605261X00820180208/398 |
| S-OBAYASHI-G-008 | recruitment | 株式会社大林組 | 2026 | 2026時点の公開ページ | full |  | 大林組 新卒採用情報（トップページ・職種案内） | https://www.obayashi.co.jp/recruit/graduate/ |
| S-OBAYASHI-G-009 | recruitment | 株式会社大林組 | 2026 | 2026時点の公開ページ | full |  | 大林組 新卒採用情報 福利厚生 | https://www.obayashi.co.jp/recruit/graduate/welfare/ |
| S-OBAYASHI-G2-001 | securities_report | 株式会社大林組（EDINET提出） | 2026-06-24 | FY2025 | full | S-OBAYASHI-E-001 | 有価証券報告書 第122期（2025年4月1日〜2026年3月31日） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YITC.pdf |
| S-OBAYASHI-G2-002 | securities_report | 株式会社大林組（EDINET提出） | 2016-06-30 | FY2015 | full | S-OBAYASHI-E-009 | 有価証券報告書 第112期（2015年4月1日〜2016年3月31日） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S1007ZDM.pdf |
| S-OBAYASHI-G2-003 | securities_report | 株式会社大林組（EDINET提出） | 2014-06-30 | FY2013 | full |  | 有価証券報告書 第110期（2013年4月1日〜2014年3月31日） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100251J.pdf |
| S-OBAYASHI-G2-004 | securities_report | 株式会社大林組（EDINET提出） | 2013-06-28 | FY2012 | full |  | 有価証券報告書 第109期（2012年4月1日〜2013年3月31日） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S000DRN9.pdf |
| S-OBAYASHI-G2-005 | securities_report | 株式会社大林組（EDINET提出） | 2021-06-25 | FY2020 | partial | S-OBAYASHI-E-007 | 有価証券報告書 第117期（2020年4月1日〜2021年3月31日） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100LORK.pdf |
| S-OBAYASHI-G2-006 | securities_report | 株式会社大林組（EDINET提出） | 2026-11-13 | FY2026上期 | full | S-OBAYASHI-G-002 | 半期報告書 第123期中（2026年4月1日〜2026年9月30日） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100ZGCH.pdf |
| S-OBAYASHI-G2-007 | company_web | 株式会社大林組 | 2026 | FY2021〜FY2025 | full | S-OBAYASHI-E-010 | ESGデータブック（人材・社会） | https://www.obayashi.co.jp/sustainability/esg_data.html |
| S-OBAYASHI-G2-008 | recruitment | 株式会社大林組 | None | 2023〜2025年採用 | full |  | 募集要項｜新卒採用情報（採用人数実績） | https://www.obayashi.co.jp/recruit/graduate/recruit/guideline.html |
| S-OBAYASHI-G2-009 | government | 国税庁 | None | 2026-12時点 | full | S-OBAYASHI-E-024 | 法人番号公表サイト 株式会社大林組の情報 | https://www.houjin-bangou.nta.go.jp/henkorireki-johoto.html?selHouzinNo=7010401088742 |
| S-OBAYASHI-G2-010 | government | 国土交通省 | 2026-07-24 | 2024-10〜2026-07 | full |  | 国土交通省ネガティブ情報等検索サイト 株式会社大林組（2026年7月24日処分） | https://www.mlit.go.jp/nega-inf/cgi-bin/search.cgi?EID=search&jigyoubunya=kensetugyousya&no=1949 |
| S-OBAYASHI-G2-011 | government | 国土交通省 | 2018-03-29 | 2018 | full | S-SHIMIZU-E-004 | JR東海が発注する中央新幹線建設工事の受注調整に係る刑事告発に対する指名停止措置等について | https://www.mlit.go.jp/common/001228567.pdf |
| S-OBAYASHI-G2-012 | company_web | 株式会社大林組 | 2019-01-29 | 2019 | full |  | 建設業に基づく営業停止処分のお知らせ | https://ir.obayashi.co.jp/ja/ir/ir-news/news20190129103072.html |
| S-OBAYASHI-G2-013 | news | 日本経済新聞 | 2018-10-22 | 2014〜2018 | full |  | リニア談合で罰金判決　大林2億円、清水1.8億円 | https://www.nikkei.com/article/DGXMZO36759630S8A021C1CC1000/ |
| S-OBAYASHI-G2-014 | company_web | 株式会社大林組 | 2020-12-22 | 2015〜2017 | full |  | 公正取引委員会からの排除措置命令及び課徴金納付命令について | https://ir.obayashi.co.jp/ja/ir/ir-news/news20201222103024/main/0/link/File70907560.pdf |
| S-OBAYASHI-G2-015 | government | 公正取引委員会 | 2020-12-22 | 2015〜2017 | not_retrieved | S-SHIMIZU-E-017 | リニア中央新幹線に係る品川駅及び名古屋駅新設工事の指名競争見積の参加業者に対する排除措置命令及び課徴金納付命令について | https://www.jftc.go.jp/houdou/pressrelease/2020/dec/201222.html |
| S-OBAYASHI-G2-016 | diet_record | 国会（国立国会図書館 国会会議録検索システム） | 2021-06-08 | 2021 | full |  | 第204回国会 衆議院 総務委員会（2021-06-08）本村伸子委員発言 | https://kokkai.ndl.go.jp/txt/120404601X01920210608/188 |
| S-OBAYASHI-G2-017 | diet_record | 国会（国立国会図書館 国会会議録検索システム） | 2026-11-05 | 2026 | full |  | 参議院 内閣委員会（2026-11-05）小西洋之委員発言 | https://kokkai.ndl.go.jp/txt/122214889X00320261105/5 |

## 査読記録の範囲と限界（31）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-OBAYASHI-G-001 | S-OBAYASHI-G-001 | partial | 全197頁のうちサステナビリティ詳細、事業等のリスク、財務諸表注記、コーポレートガバナンス詳細（社外取締役の独立性・報酬）は未精読。人事・賃金は単体の平均値のみで職種別分布は不明。会社自身の開示で自己評価の偏りがある。 |
| R-OBAYASHI-G-002 | S-OBAYASHI-G-002 | metadata | 本文（40頁）は今回は読んでいない。半期の損益・受注は未抽出。 |
| R-OBAYASHI-G-003 | S-OBAYASHI-G-003 | partial | 全文は未読。2016年時点の社外役員・報酬詳細、事業等のリスク全文は未確認。 |
| R-OBAYASHI-G-004 | S-OBAYASHI-G-004 | excerpt | 該当箇所のみ。課徴金の最終額・再発防止策の全項目は未精読。 |
| R-OBAYASHI-G-005 | S-OBAYASHI-G-005 | partial | 全文は未読。FY2007の個別要因（原価悪化等）の詳細説明は未精読。 |
| R-OBAYASHI-G-006 | S-OBAYASHI-G-006 | partial | 約6,000行のうち抜粋。レイアウト由来で段組が崩れた箇所は数値の対応を推定した（発電量KPI表）。 |
| R-OBAYASHI-G-007 | S-OBAYASHI-G-007 | excerpt | 質疑は議員の発言であり、疑惑の事実認定ではない。政府側答弁は今回精読していない。 |
| R-OBAYASHI-G-008 | S-OBAYASHI-G-008 | full | 初期配属、研修内容、離職・採用人数の記載は当該ページになく未確認。採用広報であり選択的。 |
| R-OBAYASHI-G-009 | S-OBAYASHI-G-009 | full | 制度の利用率・実際の転勤頻度は不明。採用広報で利用者の声は選択的。 |
| R-OBAYASHI-G2-001 | S-OBAYASHI-G2-001 | partial | 全197頁の全文読了ではない。関係会社一覧表（p.7以降）、財務諸表、役員一覧の後半（社外取締役・監査役の全員）、リスク各項の本文は未精読。表の列ずれの可能性はpdftotextによる。 |
| R-OBAYASHI-G2-002 | S-OBAYASHI-G2-002 | partial | 沿革・役員・リスク各項は未精読。FY2015の事業等のリスク全文は未読。 |
| R-OBAYASHI-G2-003 | S-OBAYASHI-G2-003 | excerpt | 他の章は未読。 |
| R-OBAYASHI-G2-004 | S-OBAYASHI-G2-004 | excerpt | 他の章は未読。 |
| R-OBAYASHI-G2-005 | S-OBAYASHI-G2-005 | metadata | 本文は未精読。訂正報告書S100LWQ7（2021-07-05）の有無はyuhodbの一覧で知るのみ未確認。 |
| R-OBAYASHI-G2-006 | S-OBAYASHI-G2-006 | partial | 全40頁中、冒頭2頁のみ精読。表紙のみとした前回記録（W1）より範囲拡大。受注・繰越工事高・リスクは未読。 |
| R-OBAYASHI-G2-007 | S-OBAYASHI-G2-007 | partial | 環境・ガバナンス等の他表は未精読。FY2025の環境データは第三者保証前の速報値と明記されている。離職率の定義（※14は自己都合以外を含む）に留意。 |
| R-OBAYASHI-G2-008 | S-OBAYASHI-G2-008 | excerpt | 学校別・職種別の詳細は未読。 |
| R-OBAYASHI-G2-009 | S-OBAYASHI-G2-009 | full | 法人番号公表サイトはHTMLを取得した。 |
| R-OBAYASHI-G2-010 | S-OBAYASHI-G2-010 | full | 処分が「指示」かどうかなど処分類型名の表記は本文の「処分の内容」に基づく。事案の詳細は国交省記載に限る。 |
| R-OBAYASHI-G2-011 | S-OBAYASHI-G2-011 | full | PDF全文を取得したがpdftotext出力の冒頭と要点のみ精読。 |
| R-OBAYASHI-G2-012 | S-OBAYASHI-G2-012 | full | 会社自身の告知であり独立性は低い。国交省原本は未取得。 |
| R-OBAYASHI-G2-013 | S-OBAYASHI-G2-013 | full | 報道記事であり判決文原本は未取得。HTMLは取得できたが会員向け部分の有無は未確認。 |
| R-OBAYASHI-G2-014 | S-OBAYASHI-G2-014 | full | 会社発表であり公取委原本（S-OBAYASHI-G2-015）は取得不能のため二次的。 |
| R-OBAYASHI-G2-015 | S-OBAYASHI-G2-015 | metadata | 迂回せず取得不能として記録。本資料から主張・数値は作成していない。 |
| R-OBAYASHI-G2-016 | S-OBAYASHI-G2-016 | excerpt | 1発言のみで、議員の質問であり事実認定ではない。答弁は未読。 |
| R-OBAYASHI-G2-017 | S-OBAYASHI-G2-017 | excerpt | 議員による疑惑の提起であり、裁判・行政による事実認定ではない。大林組の見解・答弁は未読。大林組に関する事実としては扱わない。 |
| R-GCN-G-015 | S-GCN-G-015 | partial | pdftotextの機械抽出をスクリプトで解析し、一部を目視照合。全文通読ではない。表の改ページ・様式差で取りこぼしがあり得る。 |
| R-GCN-G-016 | S-GCN-G-016 | partial | pdftotextの機械抽出をスクリプトで解析し、一部を目視照合。全文通読ではない。表の改ページ・様式差で取りこぼしがあり得る。 |
| R-GCN-G-017 | S-GCN-G-017 | partial | pdftotextの機械抽出をスクリプトで解析し、一部を目視照合。全文通読ではない。表の改ページ・様式差で取りこぼしがあり得る。 |
| R-GCN-G-018 | S-GCN-G-018 | partial | pdftotextの機械抽出をスクリプトで解析し、一部を目視照合。全文通読ではない。表の改ページ・様式差で取りこぼしがあり得る。 |
| R-GCN-G-022 | S-GCN-G-022 | partial | 二次サイト。書類IDはEDINET原本ダウンロードで正しい会社・期であることを表紙・回次で確認済み。 |

## 主張（84）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-OBAYASHI-G-001 | fact | 1892-1936 | history | 大林芳五郎が1892年1月に大阪市で個人企業として創業し土木建築請負に従事したのが起源であり、1909年に合資会社、1918年12月に株式会社となり、1936年12月設立（第二大林組が旧大林組を吸収し商号変更）として現在の法人が続く。 | S-OBAYASHI-G-001@p.4 【沿革】(support) | 法人の連続性は会社の記述による。1936年再編の経緯の理由は未確認。 |
| C-OBAYASHI-G-002 | fact | 1965-2025 | history,business | 沿革上、1965年に技術研究所（東京都清瀬市）開設、2003年にオーク設備工業（旧東芝空調）全株取得、2012年7月に大林クリーンエナジー設立、2017年9月に大林道路を公開買付け等で完全子会社化、2022年4月にプライム市場へ移行、2023年にサイプレス・スナダヤ取得、2025年12月に米国GCON社を取得した（後者は課題欄に記載）。 | S-OBAYASHI-G-001@p.4 【沿革】、p.15 基本戦略③(support) | 沿革は会社が選択した事項のみ。失敗・撤退事例は沿革からは読み取れない。 |
| C-OBAYASHI-G-003 | fact | FY2025 | business | FY2025の連結範囲は当社と子会社130社・関連会社26社で、報告セグメントは国内建築・海外建築・国内土木・海外土木・不動産事業で、その他にPFI事業、再生可能エネルギー事業、ICT、金融等を持つ。 | S-OBAYASHI-G-001@p.5 【事業の内容】(support) | 各社の損益内訳は未取得。 |
| C-OBAYASHI-G-004 | fact | FY2025 | finance,business | FY2025の連結売上高は2兆5,863億円で前期比0.2%減、営業利益は1,946億円で同36.6%増、親会社株主帰属純利益は1,737億円（同19.5%増）で、受注減・売上横ばいでも利益が増えた。 | S-OBAYASHI-G-001@p.33 経営成績(support) | 利益増の要因は会社説明（追加変更工事・採算案件寄与）。外部検証は未実施。 |
| C-OBAYASHI-G-005 | inference | FY2025 | finance,business | FY2025のセグメント営業利益は国内建築1,040億円（前期比+413億円、+65.8%）、海外建築119億円、国内土木409億円、海外土木147億円、不動産199億円であり、国内建築と国内土木で連結営業利益1,946億円の約74.5%を占める（推計、セグメント間調整前の単純比）。 | S-OBAYASHI-G-001@p.33 セグメント情報(support) | セグメント営業利益は内部取引非相殺・全社費用配賦の扱いにより単純比は近似。 |
| C-OBAYASHI-G-006 | inference | FY2015 | finance,business | FY2015のセグメント営業利益は国内建築516億円、海外建築26億円、国内土木368億円、海外土木26億円、不動産104億円、その他20億円で、国内建築＋国内土木の連結営業利益(1,063億円)に対する比は約83.2%（推計）。 | S-OBAYASHI-G-003@p.15 セグメント情報(support) | 同上。セグメント区分はFY2025と同一名称だが集計基準の変更有無は未確認。 |
| C-OBAYASHI-G-007 | fact | FY2015-2017 | finance,business,history | 中期経営計画2015（Evolution 2015）は、営業利益を安定的に450億円程度、ROEを中長期で8%程度、連結営業利益に占める国内建設事業以外の割合を約45%に高める目標を掲げ、建築・土木・開発に「新領域事業」を第4の柱に加える方針だった。 | S-OBAYASHI-G-003@【対処すべき課題】Evolution 2015(support) | 目標年度の達成度は後続年度の開示で別途確認要。 |
| C-OBAYASHI-G-008 | fact | FY2022-2026 | business,finance | 現行の中期経営計画2022（2022年3月公表、2024年5月に追補）は「建設事業の基盤の強化と深化」「技術とビジネスのイノベーション」「持続的成長のための事業ポートフォリオの拡充」の3戦略を掲げ、持続的成長の方向を「国内建設事業を中核とし、それ以外の事業が国内建設と同等以上の業績を創出する」と定める。 | S-OBAYASHI-G-001@p.11-15 ウ 中期経営計画2022(support) | 「同等以上」の達成時期・数値は本文では未確認。 |
| C-OBAYASHI-G-009 | inference | FY2015-FY2025 | finance,business,supplement | 公式目標（Evolution 2015が掲げた非国内建設利益比率約45%、中計2022の『国内建設と同等以上』）に対し、セグメント営業利益の単純比では非国内建設比率はFY2015約16.8%、FY2025約25.5%に留まり、収益は国内建築・土木に依存し続けている（推計）。 | S-OBAYASHI-G-003@p.15(support); S-OBAYASHI-G-001@p.33(support); S-OBAYASHI-G-003@【対処すべき課題】(support) | 推計は単純なセグメント比。『国内建設事業以外』の定義が会社内部で異なる可能性があり、定義差は未確認。 |
| C-OBAYASHI-G-010 | fact | FY2025 | business,finance | FY2025の受注は国内建築1兆2,009億円（前期比-22.7%）、海外建築7,881億円（+65.2%）、国内土木4,442億円（-16.7%）、海外土木4,165億円（-30.2%）で、建設事業計2兆8,498億円（-9.9%）、全体3兆91億円（-9.3%）と減少したが、営業利益は増加した。 | S-OBAYASHI-G-001@p.35 受注実績(support) | 受注の期ずれ・大型案件の有無は未分解。 |
| C-OBAYASHI-G-011 | fact | 2025-12 | business,finance,technology | 2025年12月に米国の建設会社GCON社（3社）の全株式をウェブコー経由で取得し連結子会社とした。AI拡大を背景に、半導体製造施設改修やデータセンターなど高度な環境管理を要する施設の建設市場に参入するための、設備工事の専門人材を擁する会社の取得と会社は説明している。 | S-OBAYASHI-G-001@p.15 基本戦略③(support) | 買収額・のれん・PMIの成否は未確認。 |
| C-OBAYASHI-G-012 | fact | FY2025 | finance | FY2025の設備投資は建設事業300億円、不動産事業801億円、その他9億円で、不動産事業（賃貸事業用不動産の取得）が建設事業の約2.7倍であった。 | S-OBAYASHI-G-001@【設備投資等の概要】(support) | 投資額は有形・無形含む。研究開発費は別（費用）。 |
| C-OBAYASHI-G-013 | fact | FY2015 | finance | FY2015の設備投資は建設事業約126億円、不動産事業約383億円、再生可能エネルギー事業用設備を中心とする約52億円で、当時も不動産事業が最大であった。 | S-OBAYASHI-G-003@【設備投資等の概要】(support) | 『約』の概数。セグメント区分が現行と異なる。 |
| C-OBAYASHI-G-014 | fact | FY2015-FY2025 | technology,finance | 研究開発費は約100億円（FY2015）から177億円（FY2025）へ増え、成果にはユニバーサルクリートGX、WAAM金属3Dプリンタ、ハイドロペイブ、ペロブスカイト太陽電池の実証等があり、研究開発はセグメント別に区分されていない。 | S-OBAYASHI-G-003@【研究開発活動】(support); S-OBAYASHI-G-001@【研究開発活動】(support) | 研究テーマ別予算・人員は未開示。 |
| C-OBAYASHI-G-015 | fact | FY2025 | technology,business | 会社はロボティクスコンストラクション（作業の機械化・機械操作の省人化・建設プロセスのデジタル化）を技能労働者不足への対応と位置づけ、リアルハプティクス、ORCISM、GEN-VIR（トヨタ自動車未来創生センターとの共同開発）等を事例として挙げる。 | S-OBAYASHI-G-001@p.14 基本戦略②(support) | 適用現場数・省人化効果の定量値は未確認。 |
| C-OBAYASHI-G-016 | fact | 1965-2025 | technology,history | 技術研究所は1965年12月に東京都清瀬市で開設され、2025年に開所60周年を迎えた。2017年に米国シリコンバレーのSVVL、2024年にシンガポールのOCLSを研究開発・オープンイノベーション拠点として設けた。 | S-OBAYASHI-G-001@p.4 【沿革】(support); S-OBAYASHI-G-006@中計特集3 技術のイノベーション(support) | 研究所の人員・予算は未確認。 |
| C-OBAYASHI-G-017 | fact | 2012-2025 | business,technology,finance | 再生可能エネルギー事業は2012年7月設立の大林クリーンエナジーが担い、太陽光・風力・バイオマス・地熱等に取り組む。中計2022期間の投資計画600億円に対し2022〜2025年度の実績は346億円で、再エネ発電量は2022年度540,279MWh、2023年度698,373MWh、2024年度663,759MWhである。 | S-OBAYASHI-G-001@p.5 【事業の内容】(support); S-OBAYASHI-G-006@グリーンエネルギー事業（投資計画・KPI表）(support) | 2025年度以降の列（目標1,053,000/実績1,013,467MWh、2030年目標1,300,000MWh）の割り当ては位置からの推定で未確定。事業の損益は未取得。 |
| C-OBAYASHI-G-018 | fact | FY2025 | finance,market | 配当方針は『自己資本配当率（DOE）5%程度』を目安とする普通配当に、特別配当や自己株式取得を機動的に加える方式であり、事業ごとの投下資本・自己資本必要額を設定して株主還元を行うと記載する。統合報告書では必要自己資本を1兆円と設定しROE10%以上を中計最終年度（2026年度）の目標とする。 | S-OBAYASHI-G-001@p.55 【配当政策】(support); S-OBAYASHI-G-006@中計特集（資本政策）(support) | 『必要自己資本1兆円』の算定根拠は未確認。 |
| C-OBAYASHI-G-019 | fact | FY2015-FY2025 | finance,market | 1株当たり配当額は単体で32円（FY2021）、42円（FY2022）、75円（FY2023）、81円（FY2024）、88円（FY2025、うち期末47円は2026年6月株主総会決議予定）と推移し、FY2015の18円から約4.9倍、配当性向はFY2015の25.5%からFY2025の37.6%となった。 | S-OBAYASHI-G-001@p.3 単体経営指標(support); S-OBAYASHI-G-003@p.3 単体経営指標(support) | 分割・併合の有無は各年の記載のまま比較（発行済株式総数は721,509千株→691,811千株で大規模な併合・分割はない）。 |
| C-OBAYASHI-G-020 | fact | FY2025 | finance,market | 取締役会決議により2025年2月決議分（上限2,000万株・300億円）でFY2025に8,670,200株・約180.5億円を取得し、2025年8月には上限2,500万株・400億円の取得を決議した。発行済株式総数は721,509千株（FY2024）から691,811千株（FY2025）に減少した。 | S-OBAYASHI-G-001@【自己株式の取得等の状況】、p.3(support) | 2025年8月決議分の実際の取得額は未確認。消却時期は未確認。 |
| C-OBAYASHI-G-021 | fact | 2026-03-31 | market,governance | 2026年3月31日の大株主上位10名の持株比率は合計39.44%で、日本マスタートラスト信託銀行（信託口）15.51%、日本カストディ銀行（信託口）7.26%、大林剛郎氏2.46%（16,944千株）、日本生命2.13%、大林グループ従業員持株会1.83%等であった。 | S-OBAYASHI-G-001@p.49 【大株主の状況】(support) | 信託口の実質株主は不明。 |
| C-OBAYASHI-G-022 | fact | 2016-03-31 | market | 2016年3月31日の大株主は日本トラスティ・サービス信託銀行8.55%、日本マスタートラスト信託銀行6.46%、日本生命2.90%、大林剛郎氏2.34%（16,894千株）、住友不動産1.27%等であり、2026年の上位10名には住友不動産が現れない。 | S-OBAYASHI-G-003@【大株主の状況】(support) | 住友不動産の持株の増減理由は未確認（政策保有株式の縮減が一因とする統合報告書の記述と整合的だが因果は未確認）。 |
| C-OBAYASHI-G-023 | fact | FY2025 | market,finance | FY2025のキャッシュ・フロー説明で、投資活動は政策保有株式の売却収入があった一方で事業用不動産・GCON社株式の取得で843億円のマイナスと記載され、統合報告書は政策保有株式の縮減の進捗と売却益計上に言及する。 | S-OBAYASHI-G-001@p.34 キャッシュ・フロー(support); S-OBAYASHI-G-006@中計特集3 財務・資本政策(support) | 縮減額・銘柄は本調査で未取得。 |
| C-OBAYASHI-G-024 | fact | FY2025 | finance | FY2025末の現金及び現金同等物は4,160億円、有利子負債は3,440億円（前期末比186億円減）、自己資本比率は40.0%（前期比+1.9pt）で、営業CFは2,529億円、財務CFは自己株式取得・配当等により1,414億円のマイナスであった。 | S-OBAYASHI-G-001@p.34 財政状態・CF(support) | 連結。のれん・不動産の含み益等は未評価。 |
| C-OBAYASHI-G-025 | fact | FY2015-FY2025 | finance,market | 連結ROEはFY2015の12.4%、FY2022の4.1%、FY2023の8.0%、FY2024の12.6%、FY2025の14.4%と推移し、中計2022の目標（2026年度にROE10%以上）をFY2024以降上回っている。 | S-OBAYASHI-G-001@p.2 連結経営指標(support); S-OBAYASHI-G-003@p.2 連結経営指標(support); S-OBAYASHI-G-006@中計特集3（ROE目標）(support) | FY2016〜FY2021は本調査で未取得。ROEの期ごとの会計方針変更の影響は未確認。 |
| C-OBAYASHI-G-026 | fact | FY2003-FY2025 | finance,history | 連結売上高はFY2003（平成15年度）1.35兆円、FY2007 1.69兆円、FY2015 1.78兆円、FY2025 2.59兆円と推移し、営業利益はFY2003の380億円、FY2006の475億円からFY2007に287億円へ低下、FY2015は1,063億円、FY2025は1,946億円となった。 | S-OBAYASHI-G-005@フィナンシャルハイライト 平成15〜19年度(support); S-OBAYASHI-G-003@p.2(support); S-OBAYASHI-G-001@p.2-3(support) | FY2007の悪化要因（原価・採算）の詳細は未精読。FY2008〜FY2014の営業利益は未取得。 |
| C-OBAYASHI-G-027 | fact | FY2007-FY2008 | history,finance,technology | FY2007（平成19年度）は連結売上高が1兆6,916億円と前期比7.9%増だったが営業利益は286億円（前期比39.7%減）に落ち込み、会社は「本業の収益力の回復が喫緊の課題」として平成20年度を初年度とする『中期経営計画'08―技術を核として利益成長企業へ―』を策定した。 | S-OBAYASHI-G-005@トップメッセージ・業績の概要(support) | 悪化の個別原因は未精読。 |
| C-OBAYASHI-G-028 | fact | FY2015 | finance,business | FY2015は国内建築の営業利益が前期比約427億円増の約516億円となり、連結営業利益が前期比119.8%増の約1,063億円へ急増したが、同年度の売上高は前期比0.2%増の約1兆7,778億円とほぼ横ばいで、会社は工事利益率の改善によると説明している。 | S-OBAYASHI-G-003@p.15 経営成績(support) | 工事利益率改善の原因（案件選別・原価・価格転嫁）の内訳は未確認。 |
| C-OBAYASHI-G-029 | inference | FY2015, FY2025 | finance,business | FY2025の利益急増（営業利益+36.6%）はFY2025受注の減少と同時に生じており、受注と利益の間に時間遅れ（手持ち工事の進捗・追加変更工事の獲得）が存在することを示唆する（推論）。 | S-OBAYASHI-G-001@p.33, p.35(support); S-OBAYASHI-G-003@p.15(context) | 受注残高（期末手持工事高）は本調査で未取得。因果は未検証。 |
| C-OBAYASHI-G-030 | fact | 2018-2019 | external,culture,history,governance | 当社は、リニア中央新幹線工事の入札に係る独占禁止法違反により2018年10月22日に有罪判決（罰金2億円）を受け、2019年1月18日付で民間土木工事を対象とする120日間の営業停止処分（2019年2月2日〜6月1日）を受けた。当社は2006年に独占禁止法遵守プログラムを策定していたと記載している。 | S-OBAYASHI-G-004@【対処すべき課題】①、事業等のリスク(11)(support) | 課徴金等の最終額は同資料時点で調査継続中。個別担当者の関与は記載なし。 |
| C-OBAYASHI-G-031 | fact | 2018-02-08 | external,supplement | 2018年2月8日の衆議院予算委員会で議員が、リニア中央新幹線関連工事の入札談合疑惑について、大林組4件・清水建設4件・大成建設4件・鹿島建設3件の受注の分かれ方を指摘し、大林組が談合を認めたとの報道と社長辞任報道に言及して国交大臣に見解を求めた。 | S-OBAYASHI-G-007@発言404・406(support) | 議員の主張・報道への言及であり、当時時点の疑惑段階。事実認定は裁判・処分の別資料（claim lin_conv）による。 |
| C-OBAYASHI-G-032 | fact | 2024-10〜2026-03 | external,culture,governance | 当社が代表者のJVが施工する中央新幹線第四南巨摩トンネル新設（東工区）ほかで2024年10月4日に発生した労働災害に関し、当社社員が労働基準監督署に事実と異なる説明をしていたとして、当社と社員2名が2026年3月24日付で鰍沢簡易裁判所から労働安全衛生法違反の略式命令（各罰金20万円）を受けた。 | S-OBAYASHI-G-001@p.11 対処すべき課題 ア(support) | 社内調査の詳細・動機は本文で限定的。簡易裁判所の判決文は未取得。 |
| C-OBAYASHI-G-033 | fact | 2026-06 | governance,leaders | 2026年6月時点で役員（取締役）14名（男性12名・女性2名、女性比率14.3%）で、取締役会長兼議長は大林剛郎氏（1954年生）、代表取締役社長兼CEOは佐藤俊美氏（1960年生、2025年4月就任）、代表取締役副社長執行役員は佐々木嘉仁氏（土木本部長）、副会長は笹川淳氏である。 | S-OBAYASHI-G-001@p.63 【役員の状況】(support) | 社外取締役の人数・独立性・報酬は未精読。 |
| C-OBAYASHI-G-034 | fact | 1985-2025 | leaders,governance | 佐藤俊美社長は1985年入社で、2011年に海外支店北米統括事務所副所長、2013年に本社財務部長、2015年に経営企画室長、2017年に執行役員と、財務・経営企画・海外を経て、2024年に代表取締役、2025年4月に社長兼CEOに就任した。 | S-OBAYASHI-G-001@p.63 略歴(support) | 個人の内心・判断は推定しない。公開略歴のみ。 |
| C-OBAYASHI-G-035 | fact | 2026-06 | leaders,governance | 現職の代表取締役副社長執行役員・佐々木嘉仁氏は1984年入社で大阪本店土木事業部長・四国支店長・土木本部長を歴任した土木系、副会長・笹川淳氏は1980年入社で大阪本店建築事業部長・営業総本部長・東京本店長を歴任した建築・営業系であり、社長（財務・企画系）と合わせ、トップ3が建築営業・土木・財務企画と異なる出自を持つ。 | S-OBAYASHI-G-001@p.63-64 略歴(support) | 経営層全員の出身分類は未集計（執行役員を含めた分布は未確認）。 |
| C-OBAYASHI-G-036 | fact | 1977-2026 | leaders,governance,market | 大林剛郎氏は1977年入社、1983年取締役、1989年代表取締役副社長、2003年代表取締役会長、2007年取締役、2009年代表取締役会長、2023年4月から取締役会長兼取締役会議長で、2016年3月も2026年3月も約1,689万〜1,694万株（約2.3〜2.5%）を保有する個人大株主である。 | S-OBAYASHI-G-001@p.63、p.49(support); S-OBAYASHI-G-003@【役員の状況】、【大株主の状況】(support) | 創業者・大林芳五郎との親族関係は有報の当該箇所に明記されておらず、姓の一致のみ。『創業家』の定義・持株の実質的な意味は未確認。 |
| C-OBAYASHI-G-037 | fact | 2016-03 | governance | 2016年有報の役員一覧では女性比率が0%（記載は『－％』）で、会長大林剛郎氏が代表取締役会長、社外役員にはNTT西日本元社長の大竹伸一氏がいた。 | S-OBAYASHI-G-003@【役員の状況】冒頭(support) | 社外取締役の員数・割合は未精読。 |
| C-OBAYASHI-G-038 | fact | FY2015-FY2025 | employment,senior,mid | 連結従業員数は13,688人（FY2015）から18,031人（FY2025）へ約31.7%増、単体は8,402人から9,472人へ約12.7%増で、単体の平均年齢は42.3歳→42.0歳、平均勤続年数は17.2年→15.9年、平均年間給与は9,150,379円→12,393,648円（約35.4%増）となった。 | S-OBAYASHI-G-001@p.100 従業員の状況(support); S-OBAYASHI-G-003@【従業員の状況】(support) | 平均値のみで年齢・職種分布は不明。比率は本調査の計算。 |
| C-OBAYASHI-G-039 | fact | FY2025 | employment,business | FY2025の連結従業員のうち海外建築は3,662人・海外土木1,601人であるのに対し、単体の海外建築は152人・海外土木は91人で、海外人員の大半は現地子会社に所属する。 | S-OBAYASHI-G-001@p.100 従業員の状況(support) | 単体・連結の定義に注意（執行役員等を含まない）。 |
| C-OBAYASHI-G-040 | fact | 2022-2026 | employment,mid,senior,governance | 2022年12月に『大林グループ人材マネジメント方針』を策定し、約20年ぶりに人事制度を再構築して2025年度から一部、2026年度から全面運用している。管理職はマネジメント人材とエキスパート人材の役割を明確化し職務主体の評価・処遇に移行、抜擢人事と経験者採用で管理職を強化し、管理職に株式報酬制度を導入した。 | S-OBAYASHI-G-001@p.99 人材戦略(support) | 運用実態（抜擢の人数・エキスパート職の人数）は未確認。 |
| C-OBAYASHI-G-041 | fact | FY2025-2026 | employment,young,mid | 当社の給与は非管理職が職能資格制度で固定給と変動給の比がおおよそ9:1、管理職は2026年度から4:6とし、2026年4月に6%のベースアップを実施して2022年4月以降5年連続・累計19.3%、現場勤務や転勤へのインセンティブを追加支給している。 | S-OBAYASHI-G-001@p.99 給与の決定方針(support); S-OBAYASHI-G-009@住まい・転勤(support) | 支給実績・分布は未確認。 |
| C-OBAYASHI-G-042 | fact | FY2025 | employment,culture | 提出会社の女性管理職比率は6.9%（FY2025、2024年度6.0%、2026年度目標7.5%、2030年度目標10%）、男性育児休職・育児目的休暇取得率は116.7%、男女の賃金差異（男性=100%）は全労働者69.3%・正規雇用69.9%で、職員に限ると74.4%（全国型73.4%、拠点型83.2%）であり、会社は主因を管理的地位に占める女性比率の低さとする。 | S-OBAYASHI-G-001@p.100-101 女性活躍推進法に基づく開示、KPI表(support) | 非役員個人の情報は含まない。要因の完全な分解は会社説明に依存。 |
| C-OBAYASHI-G-043 | fact | FY2025 | young,employment | 新卒採用の社員は入社後数週間は職種を問わずビジネススキルの集合研修を受け、その後職種別の専門教育を受け、実務職層には職場内で『指導員』を選任して実務の基礎を指導する。キャリア採用者にも人事諸制度・情報セキュリティ・人権研修等を行う。 | S-OBAYASHI-G-001@p.101 人材教育(support) | 研修時間・初期配属先の分布は未確認。 |
| C-OBAYASHI-G-044 | fact | 2026 | young,employment | 新卒採用ページは職種を建築（生産・開発・研究・原子力）、建築（建築設計・構造設計）、土木、設備（生産・設計）、機電、エンジニアリング、情報、事務の区分で案内しており、職種別採用が前提になっている。 | S-OBAYASHI-G-008@JOBS 業務紹介INDEX(support) | 職種別の採用人数・配属先比率は未確認。 |
| C-OBAYASHI-G-045 | fact | 2026 | mid,young,employment | 福利厚生ページでは、45歳以下の職員は年1回、配属・進路の希望を人事部に直接申告できる自己申告制度があり、国内外留学支援、資格取得支援（一級建築士等の合格祝い金10万円・月3,000円の資格手当）を設けると記載している。 | S-OBAYASHI-G-009@キャリア形成(support) | 運用実績・希望の実現率は未確認。 |
| C-OBAYASHI-G-046 | fact | FY2025 | business,senior,culture | 会社は技能労働者不足に対し、協力会社団体『大林組林友会』（1906年発足、約1,200社加盟）と共同で職業体験や、2014年開校の教育訓練校を運営し、認定基幹職長（累計5,157人）と認定優良クレーンオペレーター（340人）に手当を支給し、2026年4月以降の新規契約で協力会社への支払いを現金払いに統一する。 | S-OBAYASHI-G-001@p.13 基本戦略①(support) | 協力会社側の実態（賃金・契約）は独立資料で未検証。 |
| C-OBAYASHI-G-047 | fact | FY2025 | senior,technology | 熟練オペレーターの操作をデータ化して操縦支援・自動化に活用し技能伝承と多様な人材の参画を促すことを会社は掲げ、人材戦略ではシニア人材の活躍促進に向けた多様な働き方の整備を挙げる。 | S-OBAYASHI-G-001@p.14 基本戦略②、p.99 人材戦略(support) | 60歳以上の人数・再雇用条件は未取得。 |
| C-OBAYASHI-G-048 | fact | 2026 | culture | 統合報告書は、創業以来の価値観として『誠実なものづくり』を挙げ、三箴『良く、廉く、速い』を受け継ぐ精神として説明し、失敗を恐れず挑戦できる企業文化の定着を打ち出す。 | S-OBAYASHI-G-006@創業以来受け継がれてきた精神、トップメッセージ(support) | 文化の実態は事件・離職・現場データなど別資料で検証要。 |
| C-OBAYASHI-G-049 | fact | FY2025 | culture,technology,business | 会社は熱中症対策として、施工済みダクトを活用した仮設空調システム『建設現場「涼人」プロジェクト』による本設空調稼働前の屋内作業環境改善や、酷暑期間の作業コアタイム変更の取組みを開始した。 | S-OBAYASHI-G-001@p.13 基本戦略①(support) | 適用現場数・熱中症件数は未確認。 |
| C-OBAYASHI-G-050 | fact | FY2025 | external,business | 大林組の主力市場である国内建設は、会社の見立てでは建設物価の高騰・為替で設備投資意欲の減退懸念があるものの民間・公共の発注は堅調で当面底堅いとされ、中東情勢による資材価格・調達環境の変化が需要・供給の両面でリスクとされている。 | S-OBAYASHI-G-001@p.11, p.33(support) | 外部統計（建設投資・受注統計）での独立確認は未実施。 |
| C-OBAYASHI-G-051 | fact | 2000-2026 | market | 1802.T（大林組）の月次株価（分割・配当調整後）は2000年1月の312円から2026年12月4日の3,459円へ、配当を除く年率換算約9.38%で上昇し、2006年2月から2009年10月までに最大約-69.9%の下落を経験した。 | S-CORE-015@evidence/model_runs/RUN-CORE-MARKET-001/summary.csv(support) | 二次集約データ。取引高・配当込み総収益は別。 |
| C-OBAYASHI-G-052 | fact | FY2025 | market | FY2025の株主総利回り（単体指標欄）は401.4%（比較指標の配当込みTOPIX 202.2%）、最高株価4,439円・最低株価1,742.5円、株価収益率16.1倍（連結15.1倍）であった。 | S-OBAYASHI-G-001@p.3 単体経営指標(support) | 5年累計の定義は有報注記に従う。 |
| C-OBAYASHI-G-053 | inference | FY2025 | finance,business | FY2025の海外建築の営業利益は119億円（前期比-6.3%）で売上高5,079億円に対し営業利益率約2.3%、国内建築の営業利益率（1,040億円/1兆1,387億円）は約9.1%であり、収益性は国内建築が大きく上回る（推計）。 | S-OBAYASHI-G-001@p.33 セグメント情報(support) | セグメント間内部取引・費用配賦の影響を排除していない。 |
| C-OBAYASHI-G-054 | fact | FY2025 | external,business | FY2025の課題として、当社グループは地政学的情勢（特に中東）の不安定化による資材価格上昇・調達環境の変化・建設需要の減退リスクに対し、早期購買、複数サプライヤー、価格転嫁協議、リスクコミュニケーション強化で対応すると記載する。 | S-OBAYASHI-G-001@p.11 対処すべき課題 イ(support) | 実際の価格転嫁率・契約条項は未確認。 |
| C-OBAYASHI-G-055 | inference | FY2025 | finance,business | 会社は『国内建設事業を中核とし、それ以外の事業が国内建設と同等以上の業績を創出する』という方向を維持しつつ、FY2025には事業用不動産の取得（801億円）とGCON社の取得を進め、同時に自己株式取得・配当で財務CFがマイナス1,414億円となっており、成長投資と株主還元を並行している。 | S-OBAYASHI-G-001@p.15, p.34, 設備投資(support); S-OBAYASHI-G-006@中計特集（資本政策）(support) | 成長投資額の全体像（M&A額）は未取得。優先順位は開示から直接断定できない。 |
| C-OBAYASHI-G-056 | interpretation | 2006-2026 | culture,governance,external,supplement | 2006年に独占禁止法遵守プログラムを策定していた（2018年有罪判決時の記述）にもかかわらず、2018年のリニア事件が起こり、さらに2026年に労働安全衛生法違反の略式命令があったことは、制度整備（プログラム・企業倫理委員会）と個別の現場・案件での行動に不一致が生じうる例と解釈される。 | S-OBAYASHI-G-004@【対処すべき課題】①(support); S-OBAYASHI-G-001@p.11 ア(support); S-OBAYASHI-G-003@独占禁止法遵守プログラム記述(context) | 二件は事案の性質（談合と労災報告）が異なり、同一原因とは言えない。反証・他社比較は未実施。 |
| C-OBAYASHI-G2-001 | fact | 2026-12時点 | supplement | 株式会社大林組の法人番号は7010401088742で、本店所在地は東京都港区港南2丁目15番2号であり、法人番号指定年月日は2015年10月5日である。 | S-OBAYASHI-G2-009@基本3情報・変更履歴(support); S-OBAYASHI-G2-010@商号欄(support) | 法人番号公表サイトは最終更新が2018年7月26日。 |
| C-OBAYASHI-G2-002 | fact | FY2025 | finance | FY2025（第122期）の連結は売上高2兆5,863億円（前期比0.2%減）、営業利益1,946億円（同36.6%増）、親会社株主純利益1,737億円、自己資本利益率14.4%、自己資本比率40.0%である。 | S-OBAYASHI-G2-001@p.2-3, p.33(support) | 有報の自己資本比率は連結の値。営業利益は有報本文の記述で、経営指標表には営業利益の行がない。 |
| C-OBAYASHI-G2-003 | fact | FY2008〜FY2010 | finance,history | 連結業績は2009年3月期（FY2008）の売上高1兆6,825億円から、2010年3月期に1兆3,415億円、2011年3月期に1兆1,319億円へ減少し、2010年3月期（第106期）は経常損失596億円・当期純損失534億円を計上した。 | S-OBAYASHI-G2-004@p.2 連結経営指標(support); S-OBAYASHI-G2-003@p.2(support) | 従業員の範囲は第108期から変更されており従業員数の系列は単純比較できない。FY2008以前は有報原本未取得。 |
| C-OBAYASHI-G2-004 | fact | FY2011〜FY2025 | finance | 連結自己資本比率は2012年3月期の21.0%から2016年3月期の26.4%、2026年3月期の40.0%へ上昇した。 | S-OBAYASHI-G2-002@p.2(support); S-OBAYASHI-G2-001@p.2(support); S-OBAYASHI-G2-004@p.2(support) | 比率は各期の有報記載の値で、会計基準・算出方法の変更の影響は検証していない。 |
| C-OBAYASHI-G2-005 | fact | FY2015〜FY2025 | business,finance | 提出会社の建設事業の繰越工事高は2026年3月末で2兆9,102億円、2016年3月末の1兆6,516億円から約76%増加し、海外比率は5.5%から6.2%、土木の海外比率は14.8%から18.7%になった。 | S-OBAYASHI-G2-001@p.38 繰越工事高(support); S-OBAYASHI-G2-002@p.15 繰越工事高(support) | 提出会社（単体）の値で連結ではない。増加率は計算値。不動産事業等の繰越高（FY2025は7.7億円）を含めない。 |
| C-OBAYASHI-G2-006 | fact | FY2025 | business,market | FY2025は連結の受注高が前期比9.3%減（3兆3,167億円から3兆91億円）だが、提出会社の受注高は2兆444億円から1兆6,416億円へ約19.7%減で、建築は23.2%減・土木は12.7%減であり、連結より単体の減少幅が大きい。 | S-OBAYASHI-G2-001@p.35 セグメント別受注、p.36 受注高表(support) | 連結は海外建築が65.2%増など海外子会社の受注増で単体の減少が緩和される構図。減少率は計算値。 |
| C-OBAYASHI-G2-007 | fact | FY2025 | business,finance | FY2025の国内建築事業は売上高が14.8%減の1兆1,387億円となる一方、営業利益は65.8%増の1,040億円となり、売上の減少と利益の増加が同時に起きた。 | S-OBAYASHI-G2-001@p.33(support) | 有報は追加・変更工事の獲得と採算性の良い案件の寄与を要因とする（会社説明）。外部の独立検証はない。 |
| C-OBAYASHI-G2-008 | fact | FY2015〜FY2025 | employment,business | 連結従業員数は2016年3月末の13,688人から2026年3月末の18,031人へ約32%増え、増加の主因は海外で、海外土木は350人から1,601人、海外建築は2,625人から3,662人となった。 | S-OBAYASHI-G2-002@p.10(support); S-OBAYASHI-G2-001@p.100(support) | セグメント区分・配分基準が両期で同一かは未検証。増加率は計算値。 |
| C-OBAYASHI-G2-009 | fact | FY2015〜FY2025 | employment,mid | 提出会社の平均年間給与は2016年3月期の915万円から2026年3月期の1,239万円へ約35%上昇し、平均勤続年数は17.2年から15.9年に短縮、平均年齢は42.3歳から42.0歳でほぼ横ばいである。 | S-OBAYASHI-G2-002@p.10(support); S-OBAYASHI-G2-001@p.100(support) | 平均年間給与は賞与・基準外賃金を含む。年齢層構成の変化による影響は分離していない。 |
| C-OBAYASHI-G2-010 | fact | FY2021〜FY2025 | young,employment | 提出会社の定時採用は2022年度の313人から2025年度の413人へ増え、キャリア採用は2025年度に73人（前年度98人）、離職率は1.4%、3年以内離職率は4.3%である。 | S-OBAYASHI-G2-007@人材（基本情報）(support); S-OBAYASHI-G2-008@採用人数実績(support) | 離職者数には自己都合以外の離職も含む（脚注）。3年以内離職率の定義は脚注の記述が簡略。会社公表値で独立検証はない。 |
| C-OBAYASHI-G2-011 | fact | FY2021〜FY2025 | young,mid,senior | 提出会社の世代別従業員数（FY2025）は20代以下1,937人、30代2,401人、40代1,831人、50代3,191人、60代以上112人で、50代が約33.7%と最大で、20代以下が2021年度の1,610人から増えた。 | S-OBAYASHI-G2-007@世代別従業員数（単体）(support) | 会社集計値。 |
| C-OBAYASHI-G2-012 | fact | FY2025〜FY2026 | employment,culture,mid | 提出会社の人事制度は約20年ぶりに再構築され2026年度から全面運用で、非管理職の固定給:変動給は約9:1、管理職は約4:6とされ、2026年4月に6%のベースアップを実施し2022年4月以降5年連続の累計は19.3%である。 | S-OBAYASHI-G2-001@p.99(support) | 会社の自己記述。実際の運用・評価の実態を示す独立資料は未取得。 |
| C-OBAYASHI-G2-013 | fact | FY2015, FY2025 | business,finance,technology | FY2025の設備投資は建設事業300億円、不動産事業801億円、その他9億円で不動産が最大であり、FY2015は建設約126億円、不動産約383億円、その他約52億円（再生可能エネルギー設備を含む）であった。 | S-OBAYASHI-G2-001@p.44(support); S-OBAYASHI-G2-002@p.21(support) | セグメント区分と「その他」の内訳が両期で同じかは未検証。FY2015のその他に再エネ設備が含まれると明記されるが、FY2025のその他の内訳は記載がない。 |
| C-OBAYASHI-G2-014 | fact | FY2015〜FY2026H1 | business,governance | 連結子会社数は2016年3月の88社（関連会社27社）から2026年3月の130社（同26社）に増え、2026年9月末には子会社136社・関連会社24社となった。 | S-OBAYASHI-G2-002@事業の内容 p.4-5(support); S-OBAYASHI-G2-001@p.5(support); S-OBAYASHI-G2-006@p.2(support) | 「子会社」は連結子会社数と記載される範囲に依存。 |
| C-OBAYASHI-G2-015 | fact | 2013〜2026 | leaders | 有報の表紙で確認できる代表者は、2013年・2014年・2016年提出の有報で取締役社長の白石達、2021年提出で取締役社長の蓮輪賢治、2026年提出で代表取締役社長兼CEOの佐藤俊美であり、佐藤は2025年4月から社長兼CEOである。 | S-OBAYASHI-G2-004@表紙(support); S-OBAYASHI-G2-002@表紙(support); S-OBAYASHI-G2-005@表紙(support); S-OBAYASHI-G2-001@表紙・p.63(support) | 表紙は提出時点の代表者で在任期間の始期・終期を示さない。2009年以前の社長・白石と蓮輪の就任年は未確認。 |
| C-OBAYASHI-G2-016 | fact | 2025〜2026 | leaders | 佐藤俊美社長（1960年生）は1985年入社で、本社財務部長（2013年）、経営企画室長（2015年）を経て2025年4月に社長に就き、副社長の佐々木嘉仁は土木本部長（土木全般担当）である。 | S-OBAYASHI-G2-001@p.63 役員一覧(support) | 役員一覧の前半のみ精読。出身部門の分類は略歴の職名に基づく解釈。 |
| C-OBAYASHI-G2-017 | fact | 2026 | governance,leaders | 取締役会長兼取締役会議長の大林剛郎（1954年生）は1977年入社で、2003年と2009年に代表取締役会長に就き、2026年3月末に16,944千株（2.46%）を保有する第5位の株主であり、有報にはこの人物と創業者・大林芳五郎の親族関係の記載はない。 | S-OBAYASHI-G2-001@p.63 役員一覧、p.49 大株主(support); S-OBAYASHI-G2-001@p.4 沿革(context) | 姓が創業者と同じだが親族関係は有報に記載がなく、本記録でも未確認。第1位以降の筆頭は信託銀行（15.51%、7.26%）で、上位10名計39.44%。 |
| C-OBAYASHI-G2-018 | fact | 2024-10〜2026-07 | governance,culture,external | 大林組の2026年3月提出の有報は、2024年10月の労働災害に関し当社員が労働基準監督署に事実と異なる説明をしたとして、当社と社員2名が2026年3月24日に鰍沢簡易裁判所から労働安全衛生法違反で罰金各20万円の略式命令を受けたと記載し、国土交通省関東地方整備局は2026年7月24日付で建設業法第28条第1項第3号に基づく処分を行ったと公表している。 | S-OBAYASHI-G2-001@p.11 対処すべき課題(support); S-OBAYASHI-G2-010@処分の原因となった事実(support) | 有報提出日（2026-06-24）より後の処分（2026-07-24）は国交省情報で初めて確認でき、有報だけでは把握できない。国交省の「処分の内容」は再発防止措置の指示と報告であり、営業停止の記載は確認していない。 |
| C-OBAYASHI-G2-019 | fact | 2014〜2018 | external,governance | 2018年10月22日、リニア中央新幹線の駅工事をめぐる入札談合で東京地裁は大林組に罰金2億円を言い渡し、判決は名古屋市発注の地下鉄工事の談合で両社が過去に罰金刑を受けていた点に触れて「談合体質は根深い」と指摘したと報じられた。 | S-OBAYASHI-G2-013@記事本文(support); S-OBAYASHI-G2-014@記載(support) | 報道を介した判決内容。判決文は未取得。 |
| C-OBAYASHI-G2-020 | fact | 2018〜2020 | external,governance | リニア談合に関し、国土交通省は2018年3月29日に大林組らへ4か月の指名停止と建設業法41条の勧告を行い、2019年2月2日〜6月1日の120日間は民間の土木工事の営業停止処分を受け、2020年12月22日の公正取引委員会の排除措置命令・課徴金納付命令では大林組の課徴金は31億1,839万円（減免30%）で、大林組は2017年12月に減免を申請したとしている。 | S-OBAYASHI-G2-011@本文(support); S-OBAYASHI-G2-012@本文(support); S-OBAYASHI-G2-014@本文(support) | 公取委の原本（S-OBAYASHI-G2-015）はAccess Deniedで未取得、課徴金は会社適時開示による。営業停止の国交省原本は未取得。 |
| C-OBAYASHI-G2-021 | fact | 2021 | external | 国会会議録では、2021年6月8日の衆議院総務委員会で委員が、リニア品川駅の工事を受注しているのは「談合事件で罪が確定している大林組のJV」と述べ、工事費の増額について事実関係の調査を求めた。 | S-OBAYASHI-G2-016@発言ID ..._188(context) | 発言は1件の質問で、答弁は未読。 |
| C-OBAYASHI-G2-022 | interpretation | 2026 | external | 2026年10月〜11月の参議院内閣委員会では、委員が元市議の告発文を引いて、枚方市の清掃工場をめぐる談合・収賄に大林組側の金銭授受があったとする疑惑を閣僚に質問しているが、これは疑惑の提起であり、裁判・行政による大林組についての事実認定は本記録では確認していない。 | S-OBAYASHI-G2-017@発言ID ..._005(context) | 大林組の見解・答弁・当時の事件の判決は未取得。大林組の事実としては扱わない。 |
| C-OBAYASHI-G2-023 | fact | FY2026H1 | finance,business | FY2026上期（2026年4〜9月）の連結売上高は1兆3,364億円（前年同期比15.1%増）、経常利益は1,024億円（同21.1%増）、中間純利益は958億円、自己資本比率は41.4%で、インドネシアの高速道路コンセッション事業の株式取得のため新規設立した子会社を連結に含めた。 | S-OBAYASHI-G2-006@p.2(support) | 増減率は計算値。半期の受注・繰越工事高・リスクは未読。 |
| C-OBAYASHI-G2-024 | fact | FY2015, FY2025 | finance | 連結の営業活動によるキャッシュ・フローはFY2025に2,529億円、現金同等物期末残高は4,160億円で、FY2015の1,250億円・1,648億円から増加した。 | S-OBAYASHI-G2-001@p.2(support); S-OBAYASHI-G2-002@p.2(support) | 年度による運転資本の変動が大きい（FY2022は697億円、FY2024は504億円）。 |
| C-OBAYASHI-G2-025 | fact | FY2008〜FY2025 | finance,governance | 提出会社の1株当たり配当額は2009〜2013年3月期の8円から2026年3月期の88円（中間41円）に増え、2026年3月期の配当性向は37.6%、発行済株式総数は721,509千株から691,811千株に減少した。 | S-OBAYASHI-G2-004@p.3(support); S-OBAYASHI-G2-001@p.3(support) | FY2013〜FY2015の配当（FY2014は10円、FY2015は18円）はS-OBAYASHI-G2-002 p.3の表で確認したが主張には含めない。株式分割の有無は未検証。 |
| C-OBAYASHI-G2-026 | fact | FY2025 | governance,culture | FY2025有報の事業等のリスクは13項目で、法的規制、建設市場の動向、品質不具合・事故、労務単価・資材価格、海外事業、サイバー、気候変動のほか、従業員の長時間労働（項目12）とサプライチェーンの人権問題（項目13）を含む。 | S-OBAYASHI-G2-001@p.30-32(support) | 各リスクの本文・影響度の評価は未精読。FY2015有報のリスク構成との比較は未実施。 |
| C-GCN-G-004 | estimate | FY2011–FY2025 | margin,panel,out_of_sample | 連結経常利益率（経常利益/売上高、算出値）は FY2011 2.8%、FY2012 3.1%、FY2013 2.5%、FY2014 3.4%、FY2015 6.3%、FY2016 7.5%、FY2017 7.6%、FY2018 8.0%、FY2019 7.7%、FY2020 7.3%、FY2021 2.6%、FY2022 5.1%、FY2023 3.9%、FY2024 5.9%、FY2025 7.9% と推移した。 | S-OBAYASHI-G2-002@主要な経営指標等の推移（連結）(support); S-OBAYASHI-G2-005@主要な経営指標等の推移（連結）(support); S-OBAYASHI-G2-001@主要な経営指標等の推移（連結）(support) | 有報5期表の経常利益と売上高からの算出値。会計方針変更（収益認識基準FY2021〜）・連結範囲の変化を調整していない。竹中は12月決算。 |
| C-GCN-G-014 | inference | FY2020–FY2021 | margin,orders,counterexample | 大林のFY2021の連結経常利益率は2.6%（FY2020 7.3%）で5社年平均（4.9%）を2.3pt下回ったが、単体建築受注高はFY2020 1,164,086→FY2021 1,187,879百万円（+2.0%）で、直前期に受注の急変はなかった。 | S-GCN-G-017@受注高表（建築）・主要な経営指標等の推移(support); S-OBAYASHI-G2-001@主要な経営指標等の推移（連結）(support) | 利益率低下の要因（大型工事の損失計上等）の本文は本タスクでは精読していない。 |

## 数値（240）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-057 | share_price_first_available_monthly_close | 2000-01-31 | 312.0 | JPY | listed share (ticker 1802.T) | S-CORE-015@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-058 | share_price_latest_monthly_close | 2026-12-04 | 3459.0 | JPY | listed share (ticker 1802.T) | S-CORE-015@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-059 | share_price_max_drawdown_monthly | 2006-02-28→2009-10-31 | -0.6994 | ratio | listed share (ticker 1802.T) | S-CORE-015@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-060 | share_price_cagr_ex_dividend | 2000-01-31〜2026-12-04 | 0.0938 | ratio/yr | listed share (ticker 1802.T) | S-CORE-015@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-OBAYASHI-G-001 | net_sales | FY2025 (2025-04-01〜2026-03-31) | 2586258 | 百万円 | 連結 | S-OBAYASHI-G-001@p.2 主要な経営指標等 | J-GAAP、原値 |
| M-OBAYASHI-G-002 | operating_income | FY2025 (2025-04-01〜2026-03-31) | 194600 | 百万円 | 連結 | S-OBAYASHI-G-001@p.33 経営成績 | J-GAAP、本文は億円単位(1,946億円)を百万円換算 |
| M-OBAYASHI-G-003 | net_income_parent | FY2025 (2025-04-01〜2026-03-31) | 173759 | 百万円 | 連結 | S-OBAYASHI-G-001@p.2 | J-GAAP、原値 |
| M-OBAYASHI-G-004 | net_sales | FY2015 (2015-04-01〜2016-03-31) | 1777834 | 百万円 | 連結 | S-OBAYASHI-G-003@p.2 | J-GAAP(日本基準)、原値 |
| M-OBAYASHI-G-005 | operating_income | FY2015 (2015-04-01〜2016-03-31) | 106300 | 百万円 | 連結 | S-OBAYASHI-G-003@p.15 経営成績 | 本文『約1,063億円』の概数を百万円換算 |
| M-OBAYASHI-G-006 | net_sales | FY2007 (2007-04-01〜2008-03-31) | 1691635 | 百万円 | 連結 | S-OBAYASHI-G-005@フィナンシャルハイライト | J-GAAP、原値 |
| M-OBAYASHI-G-007 | operating_income | FY2007 (2007-04-01〜2008-03-31) | 28667 | 百万円 | 連結 | S-OBAYASHI-G-005@フィナンシャルハイライト | J-GAAP、原値 |
| M-OBAYASHI-G-008 | operating_income | FY2003 (2003-04-01〜2004-03-31) | 37974 | 百万円 | 連結 | S-OBAYASHI-G-005@フィナンシャルハイライト 平成15年度 | J-GAAP、原値 |
| M-OBAYASHI-G-009 | operating_income | FY2006 (2006-04-01〜2007-03-31) | 47538 | 百万円 | 連結 | S-OBAYASHI-G-005@フィナンシャルハイライト 平成18年度 | J-GAAP、原値 |
| M-OBAYASHI-G-010 | roe | FY2025 (2025-04-01〜2026-03-31) | 14.4 | % | 連結 | S-OBAYASHI-G-001@p.2 | J-GAAP |
| M-OBAYASHI-G-011 | roe | FY2015 (2015-04-01〜2016-03-31) | 12.4 | % | 連結 | S-OBAYASHI-G-003@p.2 | J-GAAP |
| M-OBAYASHI-G-012 | equity_ratio | FY2025 (2025-04-01〜2026-03-31) | 40.0 | % | 連結 | S-OBAYASHI-G-001@p.2 | J-GAAP |
| M-OBAYASHI-G-013 | equity_ratio | FY2015 (2015-04-01〜2016-03-31) | 26.4 | % | 連結 | S-OBAYASHI-G-003@p.2 | J-GAAP |
| M-OBAYASHI-G-014 | interest_bearing_debt | FY2025末 (2026-03-31) | 344000 | 百万円 | 連結 | S-OBAYASHI-G-001@p.34 財政状態 | 本文は億円(3,440億円)を百万円換算 |
| M-OBAYASHI-G-015 | cash_and_equivalents | FY2025末 (2026-03-31) | 416028 | 百万円 | 連結 | S-OBAYASHI-G-001@p.2 | J-GAAP、原値 |
| M-OBAYASHI-G-016 | operating_cash_flow | FY2025 (2025-04-01〜2026-03-31) | 252920 | 百万円 | 連結 | S-OBAYASHI-G-001@p.2 | J-GAAP、原値 |
| M-OBAYASHI-G-017 | dividend_per_share | FY2025 (2025-04-01〜2026-03-31) | 88 | 円 | 単体 | S-OBAYASHI-G-001@p.3 | 期末47円は総会決議予定 |
| M-OBAYASHI-G-018 | dividend_per_share | FY2015 (2015-04-01〜2016-03-31) | 18 | 円 | 単体 | S-OBAYASHI-G-003@p.3 |  |
| M-OBAYASHI-G-019 | payout_ratio | FY2025 (2025-04-01〜2026-03-31) | 37.6 | % | 単体 | S-OBAYASHI-G-001@p.3 |  |
| M-OBAYASHI-G-020 | payout_ratio | FY2015 (2015-04-01〜2016-03-31) | 25.5 | % | 単体 | S-OBAYASHI-G-003@p.3 |  |
| M-OBAYASHI-G-021 | segment_operating_income_domestic_building | FY2025 (2025-04-01〜2026-03-31) | 104000 | 百万円 | セグメント:国内建築 | S-OBAYASHI-G-001@p.33 | 本文億円(1,040億円)を換算 |
| M-OBAYASHI-G-022 | segment_operating_income_domestic_civil | FY2025 (2025-04-01〜2026-03-31) | 40900 | 百万円 | セグメント:国内土木 | S-OBAYASHI-G-001@p.33 | 本文億円(409億円)を換算 |
| M-OBAYASHI-G-023 | segment_operating_income_overseas_building | FY2025 (2025-04-01〜2026-03-31) | 11900 | 百万円 | セグメント:海外建築 | S-OBAYASHI-G-001@p.33 | 本文億円(119億円)を換算 |
| M-OBAYASHI-G-024 | segment_operating_income_real_estate | FY2025 (2025-04-01〜2026-03-31) | 19900 | 百万円 | セグメント:不動産事業 | S-OBAYASHI-G-001@p.33 | 本文億円(199億円)を換算 |
| M-OBAYASHI-G-025 | segment_operating_income_domestic_building | FY2015 (2015-04-01〜2016-03-31) | 51600 | 百万円 | セグメント:国内建築 | S-OBAYASHI-G-003@p.15 | 本文『約516億円』の概数 |
| M-OBAYASHI-G-026 | segment_operating_income_domestic_civil | FY2015 (2015-04-01〜2016-03-31) | 36800 | 百万円 | セグメント:国内土木 | S-OBAYASHI-G-003@p.15 | 本文『約368億円』の概数 |
| M-OBAYASHI-G-027 | orders_total | FY2025 (2025-04-01〜2026-03-31) | 3009078 | 百万円 | 連結 | S-OBAYASHI-G-001@p.35 受注実績 | セグメント間相殺後 |
| M-OBAYASHI-G-028 | capex_construction | FY2025 (2025-04-01〜2026-03-31) | 30000 | 百万円 | セグメント:建設事業 | S-OBAYASHI-G-001@【設備投資等の概要】 | 本文億円(300億円)、無形固定資産含む |
| M-OBAYASHI-G-029 | capex_real_estate | FY2025 (2025-04-01〜2026-03-31) | 80100 | 百万円 | セグメント:不動産事業 | S-OBAYASHI-G-001@【設備投資等の概要】 | 本文億円(801億円)、無形固定資産含む |
| M-OBAYASHI-G-030 | rd_expense | FY2025 (2025-04-01〜2026-03-31) | 17700 | 百万円 | 連結 | S-OBAYASHI-G-001@【研究開発活動】冒頭 | 本文億円(177億円)を換算 |
| M-OBAYASHI-G-031 | rd_expense | FY2015 (2015-04-01〜2016-03-31) | 10000 | 百万円 | 連結 | S-OBAYASHI-G-003@【研究開発活動】冒頭 | 本文『約100億円』の概数 |
| M-OBAYASHI-G-032 | employees | FY2025末 (2026-03-31) | 18031 | 人 | 連結 | S-OBAYASHI-G-001@p.2、p.100 | 執行役員等を除く |
| M-OBAYASHI-G-033 | employees | FY2015末 (2016-03-31) | 13688 | 人 | 連結 | S-OBAYASHI-G-003@p.2 | 執行役員・顧問を除く |
| M-OBAYASHI-G-034 | employees | FY2025末 (2026-03-31) | 9472 | 人 | 単体 | S-OBAYASHI-G-001@p.100 | 臨時1,133人を除く |
| M-OBAYASHI-G-035 | average_age | FY2025末 (2026-03-31) | 42.0 | 歳 | 単体 | S-OBAYASHI-G-001@p.100 |  |
| M-OBAYASHI-G-036 | average_tenure | FY2025末 (2026-03-31) | 15.9 | 年 | 単体 | S-OBAYASHI-G-001@p.100 |  |
| M-OBAYASHI-G-037 | average_annual_salary | FY2025末 (2026-03-31) | 12393648 | 円 | 単体 | S-OBAYASHI-G-001@p.100 | 賞与・基準外賃金を含む |
| M-OBAYASHI-G-038 | average_annual_salary | FY2015末 (2016-03-31) | 9150379 | 円 | 単体 | S-OBAYASHI-G-003@【従業員の状況】 | 賞与・基準外賃金を含む |
| M-OBAYASHI-G-039 | average_tenure | FY2015末 (2016-03-31) | 17.2 | 年 | 単体 | S-OBAYASHI-G-003@【従業員の状況】 |  |
| M-OBAYASHI-G-040 | female_manager_ratio | FY2025 (2025-04-01〜2026-03-31) | 6.9 | % | 単体 | S-OBAYASHI-G-001@p.100-101 | 女性活躍推進法基準 |
| M-OBAYASHI-G-041 | gender_pay_ratio_all_workers | FY2025 (2025-04-01〜2026-03-31) | 69.3 | % | 単体 | S-OBAYASHI-G-001@p.100-101 | 男性=100 |
| M-OBAYASHI-G-042 | base_pay_increase_2026 | 2026-04 | 6.0 | % | 単体 | S-OBAYASHI-G-001@p.99 | ベースアップ率、累計19.3%(2022年4月以降) |
| M-OBAYASHI-G-043 | top10_shareholders_ratio | 2026-03-31 | 39.44 | % | 連結 | S-OBAYASHI-G-001@p.49 |  |
| M-OBAYASHI-G-044 | founder_family_chair_shareholding_ratio | 2026-03-31 | 2.46 | % | 個人大株主:大林剛郎氏 | S-OBAYASHI-G-001@p.49 | 発行済株式(自己株式除く)に対する割合 |
| M-OBAYASHI-G-045 | renewable_generation | FY2024 | 663759 | MWh | グループ | S-OBAYASHI-G-006@グリーンエネルギー事業KPI表 | 段組崩れ、列対応は位置から推定 |
| M-OBAYASHI-G-046 | green_energy_investment_actual | FY2022-FY2025 | 34600 | 百万円 | グループ | S-OBAYASHI-G-006@グリーンエネルギー事業 投資計画600億円に対する実績346億円 | 中計2022期間累計、本文億円 |
| M-OBAYASHI-G2-001 | net_sales_consolidated | FY2025 (2025-04-01〜2026-03-31) | 2586258 | 百万円 | 連結 | S-OBAYASHI-G2-001@p.2 連結経営指標 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-002 | ordinary_income_consolidated | FY2025 (2025-04-01〜2026-03-31) | 204195 | 百万円 | 連結 | S-OBAYASHI-G2-001@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-003 | net_income_attributable_consolidated | FY2025 (2025-04-01〜2026-03-31) | 173759 | 百万円 | 連結 | S-OBAYASHI-G2-001@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-004 | total_assets_consolidated | FY2025 (2025-04-01〜2026-03-31) | 3143449 | 百万円 | 連結 | S-OBAYASHI-G2-001@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-005 | equity_ratio_consolidated | FY2025 (2025-04-01〜2026-03-31) | 40.0 | % | 連結 | S-OBAYASHI-G2-001@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-006 | roe_consolidated | FY2025 (2025-04-01〜2026-03-31) | 14.4 | % | 連結 | S-OBAYASHI-G2-001@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-007 | employees_consolidated | FY2025 (2025-04-01〜2026-03-31) | 18031 | 人 | 連結 | S-OBAYASHI-G2-001@p.2 | 有報記載値（日本基準・原値）（臨時雇用人員は外数） |
| M-OBAYASHI-G2-008 | operating_cash_flow_consolidated | FY2025 (2025-04-01〜2026-03-31) | 252920 | 百万円 | 連結 | S-OBAYASHI-G2-001@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-009 | cash_and_equivalents_end_consolidated | FY2025 (2025-04-01〜2026-03-31) | 416028 | 百万円 | 連結 | S-OBAYASHI-G2-001@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-010 | operating_income_consolidated | FY2025 (2025-04-01〜2026-03-31) | 194600 | 百万円 | 連結 | S-OBAYASHI-G2-001@p.33 | 本文の「1,946億円」を百万円換算した概数。 |
| M-OBAYASHI-G2-011 | operating_income_consolidated | FY2015 (2015-04-01〜2016-03-31) | 106300 | 百万円 | 連結 | S-OBAYASHI-G2-002@MD&A（連結営業利益） | 本文の「約1,063億円」を百万円換算した概数。 |
| M-OBAYASHI-G2-012 | net_sales_consolidated | FY2015 (2015-04-01〜2016-03-31) | 1777834 | 百万円 | 連結 | S-OBAYASHI-G2-002@p.2 連結経営指標 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-013 | ordinary_income_consolidated | FY2015 (2015-04-01〜2016-03-31) | 111208 | 百万円 | 連結 | S-OBAYASHI-G2-002@p.2 連結経営指標 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-014 | net_income_attributable_consolidated | FY2015 (2015-04-01〜2016-03-31) | 63437 | 百万円 | 連結 | S-OBAYASHI-G2-002@p.2 連結経営指標 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-015 | total_assets_consolidated | FY2015 (2015-04-01〜2016-03-31) | 1951907 | 百万円 | 連結 | S-OBAYASHI-G2-002@p.2 連結経営指標 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-016 | equity_ratio_consolidated | FY2015 (2015-04-01〜2016-03-31) | 26.4 | % | 連結 | S-OBAYASHI-G2-002@p.2 連結経営指標 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-017 | roe_consolidated | FY2015 (2015-04-01〜2016-03-31) | 12.4 | % | 連結 | S-OBAYASHI-G2-002@p.2 連結経営指標 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-018 | employees_consolidated | FY2015 (2015-04-01〜2016-03-31) | 13688 | 人 | 連結 | S-OBAYASHI-G2-002@p.2 連結経営指標 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-019 | operating_cash_flow_consolidated | FY2015 (2015-04-01〜2016-03-31) | 124980 | 百万円 | 連結 | S-OBAYASHI-G2-002@p.2 連結経営指標 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-020 | cash_and_equivalents_end_consolidated | FY2015 (2015-04-01〜2016-03-31) | 164802 | 百万円 | 連結 | S-OBAYASHI-G2-002@p.2 連結経営指標 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-021 | net_sales_consolidated | FY2008 (2008-04-01〜2009-03-31) | 1682462 | 百万円 | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-022 | ordinary_income_consolidated | FY2008 (2008-04-01〜2009-03-31) | 31829 | 百万円 | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値）（赤字は負値） |
| M-OBAYASHI-G2-023 | net_income_attributable_consolidated | FY2008 (2008-04-01〜2009-03-31) | 10966 | 百万円 | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値）（当期純利益。FY2015から親会社株主帰属に名称変更） |
| M-OBAYASHI-G2-024 | equity_ratio_consolidated | FY2008 (2008-04-01〜2009-03-31) | 21.5 | % | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-025 | employees_consolidated | FY2008 (2008-04-01〜2009-03-31) | 15150 | 人 | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値）。第108期から従業員の範囲を変更（FY2010以前と単純比較不可） |
| M-OBAYASHI-G2-026 | net_sales_consolidated | FY2009 (2009-04-01〜2010-03-31) | 1341456 | 百万円 | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-027 | ordinary_income_consolidated | FY2009 (2009-04-01〜2010-03-31) | -59608 | 百万円 | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値）（赤字は負値） |
| M-OBAYASHI-G2-028 | net_income_attributable_consolidated | FY2009 (2009-04-01〜2010-03-31) | -53354 | 百万円 | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値）（当期純利益。FY2015から親会社株主帰属に名称変更） |
| M-OBAYASHI-G2-029 | equity_ratio_consolidated | FY2009 (2009-04-01〜2010-03-31) | 21.5 | % | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-030 | employees_consolidated | FY2009 (2009-04-01〜2010-03-31) | 14476 | 人 | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値）。第108期から従業員の範囲を変更（FY2010以前と単純比較不可） |
| M-OBAYASHI-G2-031 | net_sales_consolidated | FY2010 (2010-04-01〜2011-03-31) | 1131864 | 百万円 | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-032 | ordinary_income_consolidated | FY2010 (2010-04-01〜2011-03-31) | 22207 | 百万円 | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値）（赤字は負値） |
| M-OBAYASHI-G2-033 | net_income_attributable_consolidated | FY2010 (2010-04-01〜2011-03-31) | 15423 | 百万円 | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値）（当期純利益。FY2015から親会社株主帰属に名称変更） |
| M-OBAYASHI-G2-034 | equity_ratio_consolidated | FY2010 (2010-04-01〜2011-03-31) | 21.6 | % | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-035 | employees_consolidated | FY2010 (2010-04-01〜2011-03-31) | 14639 | 人 | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値）。第108期から従業員の範囲を変更（FY2010以前と単純比較不可） |
| M-OBAYASHI-G2-036 | net_sales_consolidated | FY2011 (2011-04-01〜2012-03-31) | 1245772 | 百万円 | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-037 | ordinary_income_consolidated | FY2011 (2011-04-01〜2012-03-31) | 35241 | 百万円 | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値）（赤字は負値） |
| M-OBAYASHI-G2-038 | net_income_attributable_consolidated | FY2011 (2011-04-01〜2012-03-31) | 5142 | 百万円 | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値）（当期純利益。FY2015から親会社株主帰属に名称変更） |
| M-OBAYASHI-G2-039 | equity_ratio_consolidated | FY2011 (2011-04-01〜2012-03-31) | 21.0 | % | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-040 | employees_consolidated | FY2011 (2011-04-01〜2012-03-31) | 12870 | 人 | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値）。第108期から従業員の範囲を変更（FY2010以前と単純比較不可） |
| M-OBAYASHI-G2-041 | net_sales_consolidated | FY2012 (2012-04-01〜2013-03-31) | 1448305 | 百万円 | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-042 | ordinary_income_consolidated | FY2012 (2012-04-01〜2013-03-31) | 44690 | 百万円 | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値）（赤字は負値） |
| M-OBAYASHI-G2-043 | net_income_attributable_consolidated | FY2012 (2012-04-01〜2013-03-31) | 13195 | 百万円 | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値）（当期純利益。FY2015から親会社株主帰属に名称変更） |
| M-OBAYASHI-G2-044 | equity_ratio_consolidated | FY2012 (2012-04-01〜2013-03-31) | 23.2 | % | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-045 | employees_consolidated | FY2012 (2012-04-01〜2013-03-31) | 12838 | 人 | 連結 | S-OBAYASHI-G2-004@p.2 | 有報記載値（日本基準・原値）。第108期から従業員の範囲を変更（FY2010以前と単純比較不可） |
| M-OBAYASHI-G2-046 | net_sales_consolidated | FY2013 (2013-04-01〜2014-03-31) | 1612756 | 百万円 | 連結 | S-OBAYASHI-G2-003@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-047 | ordinary_income_consolidated | FY2013 (2013-04-01〜2014-03-31) | 40135 | 百万円 | 連結 | S-OBAYASHI-G2-003@p.2 | 有報記載値（日本基準・原値）（赤字は負値） |
| M-OBAYASHI-G2-048 | net_income_attributable_consolidated | FY2013 (2013-04-01〜2014-03-31) | 21627 | 百万円 | 連結 | S-OBAYASHI-G2-003@p.2 | 有報記載値（日本基準・原値）（当期純利益。FY2015から親会社株主帰属に名称変更） |
| M-OBAYASHI-G2-049 | equity_ratio_consolidated | FY2013 (2013-04-01〜2014-03-31) | 22.7 | % | 連結 | S-OBAYASHI-G2-003@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-050 | employees_consolidated | FY2013 (2013-04-01〜2014-03-31) | 12856 | 人 | 連結 | S-OBAYASHI-G2-003@p.2 | 有報記載値（日本基準・原値）。第108期から従業員の範囲を変更（FY2010以前と単純比較不可） |
| M-OBAYASHI-G2-051 | net_sales_consolidated | FY2014 (2014-04-01〜2015-03-31) | 1773981 | 百万円 | 連結 | S-OBAYASHI-G2-002@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-052 | ordinary_income_consolidated | FY2014 (2014-04-01〜2015-03-31) | 59913 | 百万円 | 連結 | S-OBAYASHI-G2-002@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-053 | equity_ratio_consolidated | FY2014 (2014-04-01〜2015-03-31) | 25.4 | % | 連結 | S-OBAYASHI-G2-002@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-054 | net_sales_consolidated | FY2026上期 (2026-04-01〜2026-09-30) | 1336441 | 百万円 | 連結（中間） | S-OBAYASHI-G2-006@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-055 | ordinary_income_consolidated | FY2026上期 (2026-04-01〜2026-09-30) | 102379 | 百万円 | 連結（中間） | S-OBAYASHI-G2-006@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-056 | net_income_attributable_consolidated | FY2026上期 (2026-04-01〜2026-09-30) | 95757 | 百万円 | 連結（中間） | S-OBAYASHI-G2-006@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-057 | equity_ratio_consolidated | FY2026上期末 (2026-09-30) | 41.4 | % | 連結 | S-OBAYASHI-G2-006@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-058 | net_sales_consolidated | FY2025上期 (2025-04-01〜2025-09-30) | 1161287 | 百万円 | 連結（中間） | S-OBAYASHI-G2-006@p.2 | 有報記載値（日本基準・原値） |
| M-OBAYASHI-G2-059 | subsidiaries_count | FY2026上期末 (2026-09-30) | 136 | 社 | 連結 | S-OBAYASHI-G2-006@p.2 事業の内容 | 子会社数（関連会社24社） |
| M-OBAYASHI-G2-060 | subsidiaries_count | FY2025末 (2026-03-31) | 130 | 社 | 連結 | S-OBAYASHI-G2-001@p.5 事業の内容 | 関連会社26社 |
| M-OBAYASHI-G2-061 | subsidiaries_count | FY2015末 (2016-03-31) | 88 | 社 | 連結 | S-OBAYASHI-G2-002@事業の内容 | 関連会社27社 |
| M-OBAYASHI-G2-062 | backlog_construction_total_standalone | FY2025末 (2026-03-31) | 2910232 | 百万円 | 単体 | S-OBAYASHI-G2-001@p.38 繰越工事高 | 建設事業合計。うち海外181,529（6.2%） |
| M-OBAYASHI-G2-063 | backlog_construction_total_standalone | FY2015末 (2016-03-31) | 1651576 | 百万円 | 単体 | S-OBAYASHI-G2-002@p.15 繰越工事高 | 建設事業合計。うち海外90,306（5.5%） |
| M-OBAYASHI-G2-064 | backlog_building_standalone | FY2025末 (2026-03-31) | 1985978 | 百万円 | 単体 | S-OBAYASHI-G2-001@p.38 | 建築 |
| M-OBAYASHI-G2-065 | backlog_civil_standalone | FY2025末 (2026-03-31) | 924254 | 百万円 | 単体 | S-OBAYASHI-G2-001@p.38 | 土木 |
| M-OBAYASHI-G2-066 | orders_total_standalone | FY2025 (2025-04-01〜2026-03-31) | 1641646 | 百万円 | 単体 | S-OBAYASHI-G2-001@p.36 受注高 | 建設+不動産事業等 |
| M-OBAYASHI-G2-067 | orders_total_standalone | FY2024 (2024-04-01〜2025-03-31) | 2044406 | 百万円 | 単体 | S-OBAYASHI-G2-001@p.36 受注高 | 建設+不動産事業等 |
| M-OBAYASHI-G2-068 | orders_segments_consolidated | FY2025 (2025-04-01〜2026-03-31) | 3009078 | 百万円 | 連結 | S-OBAYASHI-G2-001@p.35 | セグメント別受注の合計。前期3,316,662（-9.3%） |
| M-OBAYASHI-G2-069 | orders_segments_consolidated | FY2024 (2024-04-01〜2025-03-31) | 3316662 | 百万円 | 連結 | S-OBAYASHI-G2-001@p.35 | セグメント別受注の合計 |
| M-OBAYASHI-G2-070 | capex_construction | FY2025 (2025-04-01〜2026-03-31) | 30000 | 百万円 | 連結 | S-OBAYASHI-G2-001@p.44 | 本文「300億円」換算。有形・無形含む |
| M-OBAYASHI-G2-071 | capex_real_estate | FY2025 (2025-04-01〜2026-03-31) | 80100 | 百万円 | 連結 | S-OBAYASHI-G2-001@p.44 | 本文「801億円」換算 |
| M-OBAYASHI-G2-072 | capex_other | FY2025 (2025-04-01〜2026-03-31) | 900 | 百万円 | 連結 | S-OBAYASHI-G2-001@p.44 | 本文「9億円」換算 |
| M-OBAYASHI-G2-073 | capex_construction | FY2015 (2015-04-01〜2016-03-31) | 12600 | 百万円 | 連結 | S-OBAYASHI-G2-002@p.21 | 本文「約126億円」換算 |
| M-OBAYASHI-G2-074 | capex_real_estate | FY2015 (2015-04-01〜2016-03-31) | 38300 | 百万円 | 連結 | S-OBAYASHI-G2-002@p.21 | 本文「約383億円」換算 |
| M-OBAYASHI-G2-075 | capex_other | FY2015 (2015-04-01〜2016-03-31) | 5200 | 百万円 | 連結 | S-OBAYASHI-G2-002@p.21 | 本文「約52億円」換算。再生可能エネルギー設備を含む |
| M-OBAYASHI-G2-076 | employees_standalone | FY2025末 (2026-03-31) | 9472 | 人 | 単体 | S-OBAYASHI-G2-001@p.100 | 臨時雇用1,133人は外数 |
| M-OBAYASHI-G2-077 | employees_standalone | FY2015末 (2016-03-31) | 8402 | 人 | 単体 | S-OBAYASHI-G2-002@p.10 | 臨時雇用1,086人は外数 |
| M-OBAYASHI-G2-078 | average_age_standalone | FY2025末 (2026-03-31) | 42.0 | 歳 | 単体 | S-OBAYASHI-G2-001@p.100 |  |
| M-OBAYASHI-G2-079 | average_age_standalone | FY2015末 (2016-03-31) | 42.3 | 歳 | 単体 | S-OBAYASHI-G2-002@p.10 |  |
| M-OBAYASHI-G2-080 | average_tenure_standalone | FY2025末 (2026-03-31) | 15.9 | 年 | 単体 | S-OBAYASHI-G2-001@p.100 |  |
| M-OBAYASHI-G2-081 | average_tenure_standalone | FY2015末 (2016-03-31) | 17.2 | 年 | 単体 | S-OBAYASHI-G2-002@p.10 |  |
| M-OBAYASHI-G2-082 | average_annual_salary_standalone | FY2025 (2025-04-01〜2026-03-31) | 12393648 | 円 | 単体 | S-OBAYASHI-G2-001@p.100 | 賞与・基準外賃金を含む。前期比+8.7% |
| M-OBAYASHI-G2-083 | average_annual_salary_standalone | FY2015 (2015-04-01〜2016-03-31) | 9150379 | 円 | 単体 | S-OBAYASHI-G2-002@p.10 | 賞与・基準外賃金を含む |
| M-OBAYASHI-G2-084 | employees_overseas_building_consolidated | FY2025末 (2026-03-31) | 3662 | 人 | 連結 | S-OBAYASHI-G2-001@p.100 | 海外建築事業 |
| M-OBAYASHI-G2-085 | employees_overseas_building_consolidated | FY2015末 (2016-03-31) | 2625 | 人 | 連結 | S-OBAYASHI-G2-002@p.10 | 海外建築事業 |
| M-OBAYASHI-G2-086 | employees_overseas_civil_consolidated | FY2025末 (2026-03-31) | 1601 | 人 | 連結 | S-OBAYASHI-G2-001@p.100 | 海外土木事業 |
| M-OBAYASHI-G2-087 | employees_overseas_civil_consolidated | FY2015末 (2016-03-31) | 350 | 人 | 連結 | S-OBAYASHI-G2-002@p.10 | 海外土木事業 |
| M-OBAYASHI-G2-088 | female_manager_ratio_standalone | FY2025 (2025-04-01〜2026-03-31) | 6.9 | % | 単体 | S-OBAYASHI-G2-001@p.100-101 | 管理的地位にある労働者に占める女性の割合 |
| M-OBAYASHI-G2-089 | wage_ratio_female_to_male_standalone | FY2025 (2025-04-01〜2026-03-31) | 69.3 | % | 単体 | S-OBAYASHI-G2-001@p.101 | 全労働者。男性=100 |
| M-OBAYASHI-G2-090 | base_pay_increase_cumulative | 2022-04〜2026-04 | 19.3 | % | 単体 | S-OBAYASHI-G2-001@p.99 | 2026年4月6%を含む5年連続の累計 |
| M-OBAYASHI-G2-091 | dividend_per_share_standalone | FY2008 | 8 | 円 | 単体 | S-OBAYASHI-G2-004@p.3 | 有報記載値 |
| M-OBAYASHI-G2-092 | dividend_per_share_standalone | FY2009 | 8 | 円 | 単体 | S-OBAYASHI-G2-004@p.3 | 有報記載値 |
| M-OBAYASHI-G2-093 | dividend_per_share_standalone | FY2010 | 8 | 円 | 単体 | S-OBAYASHI-G2-004@p.3 | 有報記載値 |
| M-OBAYASHI-G2-094 | dividend_per_share_standalone | FY2011 | 8 | 円 | 単体 | S-OBAYASHI-G2-004@p.3 | 有報記載値 |
| M-OBAYASHI-G2-095 | dividend_per_share_standalone | FY2012 | 8 | 円 | 単体 | S-OBAYASHI-G2-004@p.3 | 有報記載値 |
| M-OBAYASHI-G2-096 | dividend_per_share_standalone | FY2025 (2025-04-01〜2026-03-31) | 88 | 円 | 単体 | S-OBAYASHI-G2-001@p.3 | うち中間41円。期末47円は株主総会決議予定 |
| M-OBAYASHI-G2-097 | payout_ratio_standalone | FY2025 (2025-04-01〜2026-03-31) | 37.6 | % | 単体 | S-OBAYASHI-G2-001@p.3 |  |
| M-OBAYASHI-G2-098 | shares_issued | FY2025末 (2026-03-31) | 691811 | 千株 | 提出会社 | S-OBAYASHI-G2-001@p.3 |  |
| M-OBAYASHI-G2-099 | largest_holder_chairman_ratio | 2026-03-31 | 2.46 | % | 提出会社 | S-OBAYASHI-G2-001@p.49 大株主 | 大林剛郎（取締役会長）16,944千株。上位10名計39.44% |
| M-OBAYASHI-G2-100 | top10_holders_ratio | 2026-03-31 | 39.44 | % | 提出会社 | S-OBAYASHI-G2-001@p.49 大株主 | 自己株式を除く発行済株式総数に対する割合 |
| M-OBAYASHI-G2-101 | new_graduate_hires_standalone | FY2021 | 304 | 人 | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | 年度始まり（4月1日付）採用人数 |
| M-OBAYASHI-G2-102 | mid_career_hires_standalone | FY2021 | 76 | 人 | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | キャリア採用人数 |
| M-OBAYASHI-G2-103 | separations_standalone | FY2021 | 108 | 人 | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | 自己都合以外の離職も含む |
| M-OBAYASHI-G2-104 | turnover_rate_standalone | FY2021 | 1.2 | % | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | 会社公表値 |
| M-OBAYASHI-G2-105 | turnover_within_3years_standalone | FY2021 | 6.9 | % | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | 3年前の新入社員のうち3年以内に退職した割合（脚注に基づく） |
| M-OBAYASHI-G2-106 | new_graduate_hires_standalone | FY2022 | 313 | 人 | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | 年度始まり（4月1日付）採用人数 |
| M-OBAYASHI-G2-107 | mid_career_hires_standalone | FY2022 | 102 | 人 | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | キャリア採用人数 |
| M-OBAYASHI-G2-108 | separations_standalone | FY2022 | 160 | 人 | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | 自己都合以外の離職も含む |
| M-OBAYASHI-G2-109 | turnover_rate_standalone | FY2022 | 1.7 | % | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | 会社公表値 |
| M-OBAYASHI-G2-110 | turnover_within_3years_standalone | FY2022 | 5.0 | % | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | 3年前の新入社員のうち3年以内に退職した割合（脚注に基づく） |
| M-OBAYASHI-G2-111 | new_graduate_hires_standalone | FY2023 | 352 | 人 | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | 年度始まり（4月1日付）採用人数 |
| M-OBAYASHI-G2-112 | mid_career_hires_standalone | FY2023 | 101 | 人 | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | キャリア採用人数 |
| M-OBAYASHI-G2-113 | separations_standalone | FY2023 | 156 | 人 | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | 自己都合以外の離職も含む |
| M-OBAYASHI-G2-114 | turnover_rate_standalone | FY2023 | 1.6 | % | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | 会社公表値 |
| M-OBAYASHI-G2-115 | turnover_within_3years_standalone | FY2023 | 6.9 | % | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | 3年前の新入社員のうち3年以内に退職した割合（脚注に基づく） |
| M-OBAYASHI-G2-116 | new_graduate_hires_standalone | FY2024 | 359 | 人 | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | 年度始まり（4月1日付）採用人数 |
| M-OBAYASHI-G2-117 | mid_career_hires_standalone | FY2024 | 98 | 人 | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | キャリア採用人数 |
| M-OBAYASHI-G2-118 | separations_standalone | FY2024 | 141 | 人 | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | 自己都合以外の離職も含む |
| M-OBAYASHI-G2-119 | turnover_rate_standalone | FY2024 | 1.5 | % | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | 会社公表値 |
| M-OBAYASHI-G2-120 | turnover_within_3years_standalone | FY2024 | 5.4 | % | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | 3年前の新入社員のうち3年以内に退職した割合（脚注に基づく） |
| M-OBAYASHI-G2-121 | new_graduate_hires_standalone | FY2025 | 413 | 人 | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | 年度始まり（4月1日付）採用人数 |
| M-OBAYASHI-G2-122 | mid_career_hires_standalone | FY2025 | 73 | 人 | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | キャリア採用人数 |
| M-OBAYASHI-G2-123 | separations_standalone | FY2025 | 133 | 人 | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | 自己都合以外の離職も含む |
| M-OBAYASHI-G2-124 | turnover_rate_standalone | FY2025 | 1.4 | % | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | 会社公表値 |
| M-OBAYASHI-G2-125 | turnover_within_3years_standalone | FY2025 | 4.3 | % | 単体 | S-OBAYASHI-G2-007@人材（基本情報） | 3年前の新入社員のうち3年以内に退職した割合（脚注に基づく） |
| M-OBAYASHI-G2-126 | employees_by_age_standalone_u20s | FY2025末 | 1937 | 人 | 単体 | S-OBAYASHI-G2-007@世代別従業員数 | 年度末現在 |
| M-OBAYASHI-G2-127 | employees_by_age_standalone_30s | FY2025末 | 2401 | 人 | 単体 | S-OBAYASHI-G2-007@世代別従業員数 | 年度末現在 |
| M-OBAYASHI-G2-128 | employees_by_age_standalone_40s | FY2025末 | 1831 | 人 | 単体 | S-OBAYASHI-G2-007@世代別従業員数 | 年度末現在 |
| M-OBAYASHI-G2-129 | employees_by_age_standalone_50s | FY2025末 | 3191 | 人 | 単体 | S-OBAYASHI-G2-007@世代別従業員数 | 年度末現在 |
| M-OBAYASHI-G2-130 | employees_by_age_standalone_60plus | FY2025末 | 112 | 人 | 単体 | S-OBAYASHI-G2-007@世代別従業員数 | 年度末現在 |
| M-OBAYASHI-G2-131 | employees_by_age_standalone_u20s | FY2021末 | 1610 | 人 | 単体 | S-OBAYASHI-G2-007@世代別従業員数 | 年度末現在 |
| M-OBAYASHI-G2-132 | employees_by_age_standalone_50s | FY2021末 | 3334 | 人 | 単体 | S-OBAYASHI-G2-007@世代別従業員数 | 年度末現在 |
| M-GCN-G-067 | ordinary_margin_consolidated_calc | FY2011 | 2.83 | % | 連結 | S-OBAYASHI-G2-002@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益35241.0百万円/売上高1245772.0百万円から算出 |
| M-GCN-G-068 | ordinary_margin_standalone_calc | FY2011 | 2.78 | % | 単体(提出会社) | S-OBAYASHI-G2-002@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益26744.0百万円/売上高963633.0百万円から算出 |
| M-GCN-G-069 | ordinary_margin_consolidated_calc | FY2012 | 3.09 | % | 連結 | S-OBAYASHI-G2-002@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益44690.0百万円/売上高1448305.0百万円から算出 |
| M-GCN-G-070 | ordinary_margin_standalone_calc | FY2012 | 2.26 | % | 単体(提出会社) | S-OBAYASHI-G2-002@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益24563.0百万円/売上高1085125.0百万円から算出 |
| M-GCN-G-071 | tokumei_ratio_building | FY2012 | 35.3 | % | 単体(提出会社)・建築工事 | S-OBAYASHI-G2-003@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-072 | orders_received_building_standalone | FY2012 | 853216.0 | 百万円 | 単体(提出会社)・建築 | S-OBAYASHI-G2-003@建築の受注高（国内官公庁・民間・海外の計） | 契約変更増減を含む当期受注高 |
| M-GCN-G-073 | ordinary_margin_consolidated_calc | FY2013 | 2.49 | % | 連結 | S-GCN-G-015@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益40135.0百万円/売上高1612756.0百万円から算出 |
| M-GCN-G-074 | ordinary_margin_standalone_calc | FY2013 | 0.94 | % | 単体(提出会社) | S-GCN-G-015@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益11331.0百万円/売上高1208677.0百万円から算出 |
| M-GCN-G-075 | tokumei_ratio_building | FY2013 | 44.5 | % | 単体(提出会社)・建築工事 | S-OBAYASHI-G2-003@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-076 | orders_received_building_standalone | FY2013 | 935034.0 | 百万円 | 単体(提出会社)・建築 | S-OBAYASHI-G2-003@建築の受注高（国内官公庁・民間・海外の計） | 契約変更増減を含む当期受注高 |
| M-GCN-G-077 | ordinary_margin_consolidated_calc | FY2014 | 3.38 | % | 連結 | S-GCN-G-015@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益59913.0百万円/売上高1773981.0百万円から算出 |
| M-GCN-G-078 | ordinary_margin_standalone_calc | FY2014 | 2.47 | % | 単体(提出会社) | S-GCN-G-015@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益31148.0百万円/売上高1259806.0百万円から算出 |
| M-GCN-G-079 | tokumei_ratio_building | FY2014 | 40.4 | % | 単体(提出会社)・建築工事 | S-OBAYASHI-G2-002@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-080 | orders_received_building_standalone | FY2014 | 956030.0 | 百万円 | 単体(提出会社)・建築 | S-OBAYASHI-G2-002@建築の受注高（国内官公庁・民間・海外の計） | 契約変更増減を含む当期受注高 |
| M-GCN-G-081 | ordinary_margin_consolidated_calc | FY2015 | 6.26 | % | 連結 | S-GCN-G-016@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益111208.0百万円/売上高1777834.0百万円から算出 |
| M-GCN-G-082 | ordinary_margin_standalone_calc | FY2015 | 6.71 | % | 単体(提出会社) | S-GCN-G-016@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益82816.0百万円/売上高1235098.0百万円から算出 |
| M-GCN-G-083 | tokumei_ratio_building | FY2015 | 45.0 | % | 単体(提出会社)・建築工事 | S-OBAYASHI-G2-002@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-084 | orders_received_building_standalone | FY2015 | 1069697.0 | 百万円 | 単体(提出会社)・建築 | S-OBAYASHI-G2-002@建築の受注高（国内官公庁・民間・海外の計） | 契約変更増減を含む当期受注高 |
| M-GCN-G-085 | ordinary_margin_consolidated_calc | FY2016 | 7.48 | % | 連結 | S-OBAYASHI-G2-005@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益140106.0百万円/売上高1872721.0百万円から算出 |
| M-GCN-G-086 | ordinary_margin_standalone_calc | FY2016 | 8.94 | % | 単体(提出会社) | S-OBAYASHI-G2-005@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益116530.0百万円/売上高1304065.0百万円から算出 |
| M-GCN-G-087 | tokumei_ratio_building | FY2016 | 50.1 | % | 単体(提出会社)・建築工事 | S-GCN-G-015@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-088 | orders_received_building_standalone | FY2016 | 1052677.0 | 百万円 | 単体(提出会社)・建築 | S-GCN-G-015@建築の受注高（国内官公庁・民間・海外の計） | 契約変更増減を含む当期受注高 |
| M-GCN-G-089 | ordinary_margin_consolidated_calc | FY2017 | 7.57 | % | 連結 | S-OBAYASHI-G2-005@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益143951.0百万円/売上高1900655.0百万円から算出 |
| M-GCN-G-090 | ordinary_margin_standalone_calc | FY2017 | 9.11 | % | 単体(提出会社) | S-OBAYASHI-G2-005@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益117850.0百万円/売上高1294062.0百万円から算出 |
| M-GCN-G-091 | tokumei_ratio_building | FY2017 | 48.3 | % | 単体(提出会社)・建築工事 | S-GCN-G-015@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-092 | orders_received_building_standalone | FY2017 | 995425.0 | 百万円 | 単体(提出会社)・建築 | S-GCN-G-015@建築の受注高（国内官公庁・民間・海外の計） | 契約変更増減を含む当期受注高 |
| M-GCN-G-093 | ordinary_margin_consolidated_calc | FY2018 | 7.99 | % | 連結 | S-GCN-G-017@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益163054.0百万円/売上高2039685.0百万円から算出 |
| M-GCN-G-094 | ordinary_margin_standalone_calc | FY2018 | 9.71 | % | 単体(提出会社) | S-GCN-G-017@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益135714.0百万円/売上高1398286.0百万円から算出 |
| M-GCN-G-095 | tokumei_ratio_building | FY2018 | 42.0 | % | 単体(提出会社)・建築工事 | S-GCN-G-016@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-096 | orders_received_building_standalone | FY2018 | 1044333.0 | 百万円 | 単体(提出会社)・建築 | S-GCN-G-016@建築の受注高（国内官公庁・民間・海外の計） | 契約変更増減を含む当期受注高 |
| M-GCN-G-097 | ordinary_margin_consolidated_calc | FY2019 | 7.67 | % | 連結 | S-GCN-G-017@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益159005.0百万円/売上高2073043.0百万円から算出 |
| M-GCN-G-098 | ordinary_margin_standalone_calc | FY2019 | 8.59 | % | 単体(提出会社) | S-GCN-G-017@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益121614.0百万円/売上高1416361.0百万円から算出 |
| M-GCN-G-099 | tokumei_ratio_building | FY2019 | 38.6 | % | 単体(提出会社)・建築工事 | S-OBAYASHI-G2-005@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-100 | orders_received_building_standalone | FY2019 | 1205607.0 | 百万円 | 単体(提出会社)・建築 | S-OBAYASHI-G2-005@建築の受注高（国内官公庁・民間・海外の計） | 契約変更増減を含む当期受注高 |
| M-GCN-G-101 | ordinary_margin_consolidated_calc | FY2020 | 7.29 | % | 連結 | S-GCN-G-018@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益128784.0百万円/売上高1766893.0百万円から算出 |
| M-GCN-G-102 | ordinary_margin_standalone_calc | FY2020 | 8.44 | % | 単体(提出会社) | S-GCN-G-018@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益103894.0百万円/売上高1230418.0百万円から算出 |
| M-GCN-G-103 | tokumei_ratio_building | FY2020 | 51.6 | % | 単体(提出会社)・建築工事 | S-OBAYASHI-G2-005@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-104 | orders_received_building_standalone | FY2020 | 1164086.0 | 百万円 | 単体(提出会社)・建築 | S-OBAYASHI-G2-005@建築の受注高（国内官公庁・民間・海外の計） | 契約変更増減を含む当期受注高 |
| M-GCN-G-105 | ordinary_margin_consolidated_calc | FY2021 | 2.59 | % | 連結 | S-OBAYASHI-G2-001@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益49844.0百万円/売上高1922884.0百万円から算出 |
| M-GCN-G-106 | ordinary_margin_standalone_calc | FY2021 | 1.42 | % | 単体(提出会社) | S-OBAYASHI-G2-001@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益19563.0百万円/売上高1374132.0百万円から算出 |
| M-GCN-G-107 | tokumei_ratio_building | FY2021 | 42.4 | % | 単体(提出会社)・建築工事 | S-GCN-G-017@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-108 | orders_received_building_standalone | FY2021 | 1187879.0 | 百万円 | 単体(提出会社)・建築 | S-GCN-G-017@建築の受注高（国内官公庁・民間・海外の計） | 契約変更増減を含む当期受注高 |
| M-GCN-G-109 | ordinary_margin_consolidated_calc | FY2022 | 5.08 | % | 連結 | S-OBAYASHI-G2-001@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益100802.0百万円/売上高1983888.0百万円から算出 |
| M-GCN-G-110 | ordinary_margin_standalone_calc | FY2022 | 5.13 | % | 単体(提出会社) | S-OBAYASHI-G2-001@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益71178.0百万円/売上高1387028.0百万円から算出 |
| M-GCN-G-111 | tokumei_ratio_building | FY2022 | 42.2 | % | 単体(提出会社)・建築工事 | S-GCN-G-017@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-112 | orders_received_building_standalone | FY2022 | 1112012.0 | 百万円 | 単体(提出会社)・建築 | S-GCN-G-017@建築の受注高（国内官公庁・民間・海外の計） | 契約変更増減を含む当期受注高 |
| M-GCN-G-113 | ordinary_margin_consolidated_calc | FY2023 | 3.94 | % | 連結 | S-OBAYASHI-G2-001@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益91515.0百万円/売上高2325162.0百万円から算出 |
| M-GCN-G-114 | ordinary_margin_standalone_calc | FY2023 | 3.5 | % | 単体(提出会社) | S-OBAYASHI-G2-001@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益55400.0百万円/売上高1582199.0百万円から算出 |
| M-GCN-G-115 | tokumei_ratio_building | FY2023 | 45.7 | % | 単体(提出会社)・建築工事 | S-GCN-G-018@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-116 | orders_received_building_standalone | FY2023 | 1198572.0 | 百万円 | 単体(提出会社)・建築 | S-GCN-G-018@建築の受注高（国内官公庁・民間・海外の計） | 契約変更増減を含む当期受注高 |
| M-GCN-G-117 | ordinary_margin_consolidated_calc | FY2024 | 5.88 | % | 連結 | S-OBAYASHI-G2-001@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益152236.0百万円/売上高2590765.0百万円から算出 |
| M-GCN-G-118 | ordinary_margin_standalone_calc | FY2024 | 5.94 | % | 単体(提出会社) | S-OBAYASHI-G2-001@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益98673.0百万円/売上高1660662.0百万円から算出 |
| M-GCN-G-119 | tokumei_ratio_building | FY2024 | 60.6 | % | 単体(提出会社)・建築工事 | S-OBAYASHI-G2-001@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-120 | orders_received_building_standalone | FY2024 | 1516284.0 | 百万円 | 単体(提出会社)・建築 | S-OBAYASHI-G2-001@建築の受注高（国内官公庁・民間・海外の計） | 契約変更増減を含む当期受注高 |
| M-GCN-G-121 | ordinary_margin_consolidated_calc | FY2025 | 7.9 | % | 連結 | S-OBAYASHI-G2-001@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益204195.0百万円/売上高2586258.0百万円から算出 |
| M-GCN-G-122 | ordinary_margin_standalone_calc | FY2025 | 11.56 | % | 単体(提出会社) | S-OBAYASHI-G2-001@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益174607.0百万円/売上高1509991.0百万円から算出 |
| M-GCN-G-123 | tokumei_ratio_building | FY2025 | 63.7 | % | 単体(提出会社)・建築工事 | S-OBAYASHI-G2-001@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-124 | orders_received_building_standalone | FY2025 | 1164959.0 | 百万円 | 単体(提出会社)・建築 | S-OBAYASHI-G2-001@建築の受注高（国内官公庁・民間・海外の計） | 契約変更増減を含む当期受注高 |

## 仮説（全版・全状態 14）

- **H-OBAYASHI-G-01** v1 状態=candidate 置換元=- 作成=OBAYASHI-general-W1 企業=OBAYASHI
  - 主張：大林組の営業利益は、国内建築の採算（追加変更工事・案件ミックス）と手持ち工事の進捗に対する時間遅れを持つ関数であり、受注額の変化は1〜2期遅れて利益に反映され、同期の受注減少は同期の利益減を意味しない。
  - 予測：国内建築の受注がt期に前期比-20%超でも、t期の営業利益率は低下せずt+1期売上が減少する; FY2015とFY2025のように売上横ばいで営業利益が30%以上伸びる期は、直前2期の国内建築受注が高水準である ／ 反証条件：国内建築受注の大幅減少期に、次の1〜2期とも営業利益率が悪化せず手持ち工事残高も減っていない（受注と利益が無関係）場合、または利益増が追加変更・案件選別ではなく一過性の売却益で説明できる場合。
- **H-OBAYASHI-G-02** v1 状態=candidate 置換元=- 作成=OBAYASHI-general-W1 企業=OBAYASHI
  - 主張：大林組の多角化・非国内建設拡大の公式目標（Evolution 2015の約45%、中計2022の『国内建設と同等以上』）は実際の利益構造に十分反映されておらず、国内建築・土木が利益の7〜8割超を占め続けるため、資本配分も国内建設の生産性・人材と不動産（賃貸）に偏る。
  - 予測：非国内建設営業利益比率はFY2026以降も30%未満に留まる; グリーンエネルギー投資は計画600億円に対し実績346億円と未達に留まる; 設備投資は不動産が建設事業を上回り続ける ／ 反証条件：FY2026〜FY2028に非国内建設営業利益（海外・不動産・再エネ・その他）の比率が連続して35%以上となる、またはグリーンエネルギー投資が計画を上回る。
- **H-OBAYASHI-G-03** v1 状態=candidate 置換元=- 作成=OBAYASHI-general-W1 企業=OBAYASHI
  - 主張：制度整備（遵守プログラム・企業倫理委員会）は存在しても、官公庁大型案件や重大事故下の現場・JV組織で生じる利益・工期・評価圧力が、法令違反や虚偽説明のような行動逸脱を生む閾値を決める。逸脱の発生は制度の有無よりも案件構造（共同企業体、官公庁受注、事故後の報告）に依存する。
  - 予測：同業のJV大型案件でも類似の処分事例が観察される; 2006年プログラム策定後も2018年事件、2026年に労安法関連の事案が生じた; 処分後の再発防止策の導入後、一定期間は同種事案が観察されない ／ 反証条件：同業他社・同種JVで同様の逸脱がほとんど観察されない、または違反事案が現場圧力と無関係な個人要因のみで説明できることが示された場合。
- **H-GCN-G-004** v2 状態=registered 置換元=H-KAJIMA-G-01 作成=XFER-general-GCN-W2 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA
  - 主張：総合建設5社の利益率は業界共通の需給・コスト局面で大半（分散の約8割）が決まり、企業固有成分は大型工事の損失計上（工事損失引当の急増）が集中する年に限られる。鹿島のFY2014→FY2016の利益急増は共通局面とFY2014損失計上の反動の合成である。
  - 予測：FY2026–FY2028を加えた5社パネルでも年次共通成分は分散の60%以上; 残差が−1.5pt以下となる企業×年では、当該年度の有報に工事損失引当金の大幅増または大型工事の採算悪化の記載がある; FY2000–FY2010（未使用期間）でも年次共通成分は50%以上 ／ 反証条件：未使用期間（FY2000–FY2010またはFY2026–FY2030）で年次共通成分が分散の50%未満となる、または残差−1.5pt以下の年の過半で損失計上の記載がない。
  - 改訂理由：原版の鹿島固有の「受注採算の構造改善」は、同期の同業4社の同幅上昇と年次共通成分79%により識別できず、起点FY2014は損失計上年だったため、クラスタ共通因子＋企業固有の損失年に再定式化。
- **H-GCN-G-006** v2 状態=registered 置換元=H-KAJIMA-G-03 作成=XFER-general-GCN-W2 企業=KAJIMA,TAISEI,OBAYASHI,SHIMIZU
  - 主張：リニア中央新幹線事件では、処分の内容（民間土木の営業停止120日等）は4社でほぼ同じで、処分までの時間遅れは事件の性質でなく事後対応（減免申請・有罪受入れ vs 無罪主張・係争）で決まり、係争企業は約8年遅れて同じ処分を受ける。民間土木の営業停止は連結利益率に可視の影響を残さない。
  - 予測：鹿島・大成のFY2026–FY2027の連結経常利益率の5社平均からの残差は、営業停止を理由として−1.5pt以下に落ちない; 両社の土木セグメント利益の減少が会社説明で営業停止に帰属される年は生じない（あっても前年比−10%以内） ／ 反証条件：鹿島または大成で、営業停止期間を含む年度に土木セグメント利益が前年比−20%以上減少し、会社が主因を営業停止と説明する。
  - 改訂理由：同じ事件で大林・清水が約1年で処分を終えたため、時間遅れを係争選択に帰属し4社比較の形に再定式化。
- **H-GCN-G-007** v2 状態=registered 置換元=H-KAJIMA-G-04 作成=XFER-general-GCN-W2 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA
  - 主張：総合建設5社の研究開発費は売上高の0.5〜1.5%に収まり、年次の不動産・開発投資額を下回る。技術重視の公式発信は研究開発費の絶対額の増加とは一致するが、年次資本配分の比重は不動産・開発に置かれる。
  - 予測：FY2026–FY2027の各社の研究開発費/売上高は0.5〜1.5%; 同期間の各社で年次の不動産・開発の設備投資額（または開発投資実績）が研究開発費を上回る ／ 反証条件：いずれかの社で研究開発費が年次の不動産・開発投資を上回る、または研究開発費/売上高が2%を超える。
  - 改訂理由：費用（R&D）と3年投資計画の比較という定義上の問題を年次フロー比較に修正し、同業4社でも同じ構造が観察されたためクラスタ仮説化。
- **H-GCN-G-009** v1 状態=registered 置換元=- 作成=XFER-general-GCN-W2 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA
  - 主張：建築採算の急落（2021〜2024年の5社のトラフ）は、資材・労務費の急騰局面で、固定価格の手持ち工事残高（とくに競争受注で取った大型建築）が厚い企業ほど深く、手持ち工事の消化に応じて1〜3年の時期差で現れる。受注量の増減そのものは原因ではない。
  - 予測：FY2020末の建築繰越高/建築完成工事高が大きい社ほど、FY2020–25のトラフの深さが大きい（5社で順位相関>0）; FY2019–FY2021の建築競争受注比率（100−特命）が高い社ほどトラフが深い; トラフ後の回復期（FY2024–25）は5社同時に起こる ／ 反証条件：手持ち工事残高比率・競争受注比率のいずれもトラフの深さと負または無相関（順位相関≤0）、またはトラフの時期が手持ち工事の消化と無関係（残高の薄い社が先に深い損失を出す）。
  - 改訂理由：H-TAISEI-G-01（受注量急増説）の棄却後の代替説。受注急増を伴わない大成の採算崩落と、トラフの時期・深さが社ごとに異なる事実（C-GCN-G-026）を説明する候補として新規登録。本タスクでは検証しない。
- **H-GCN-G-011** v2 状態=registered 置換元=H-OBAYASHI-G-01 作成=XFER-general-GCN-W2 企業=OBAYASHI,SHIMIZU,KAJIMA,TAISEI,TAKENAKA
  - 主張：総合建設の単体利益率の変化は、同期および1〜3期前の建築受注量の変化ではほとんど予測できず（業界共通成分を除いた相関／r／<0.25）、受注の急減年にも同期の利益率は低下しない。利益率は手持ち工事の採算と業界共通局面で決まる。
  - 予測：FY2026–FY2028を加えた5社パネルで、受注伸び率と共通成分除去後の利益率変化の相関はk=0〜3のすべてで／r／<0.25; 次に単体建築受注が−20%超減少する事例の過半で、同期の単体経常利益率は前年以上 ／ 反証条件：延長パネルで受注伸び率と1〜2期後の利益率変化の相関が／r／≥0.4（同符号で安定）となる、または受注急減年の過半で同期の利益率が1pt以上低下する。
  - 改訂理由：原版のうち「受注は1〜2期遅れて利益に反映」は分布ラグ相関で支持されず、大林FY2021の急落は受注変化を伴わなかったため、受注と利益率の切り離しのみを残して再定式化。
- **H-GCN-G-012** v2 状態=registered 置換元=H-OBAYASHI-G-03 作成=XFER-general-GCN-W2 企業=OBAYASHI,SHIMIZU,KAJIMA,TAISEI,TAKENAKA
  - 主張：総合建設5社で公表される法令違反（談合・虚偽報告・安全関係）の事案は、官公庁・準公共発注の大型土木（JV代表を含む）に偏って発生する。
  - 予測：2027–2030年に5社で新たに公表される法令違反・行政処分の過半が、官公庁・準公共発注の土木案件に関するもの ／ 反証条件：2027–2030年の新規事案の過半が民間建築案件（単独施工を含む）に関するもの。
  - 改訂理由：原版の「圧力が閾値を決める」は観測量を持たず、リニア事件の4社同時発生は業界慣行説とも同等に整合して識別できない。竹中の民間建築での労災隠し（K-GCN-G-007）もあり、案件類型別の発生頻度を予測する形に変更。
- **H-GCN-G-016** v1 状態=registered 置換元=- 作成=XFER-general-GCN-W2 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA
  - 主張：建築の特命比率は企業固有の採算先行指標ではなく、需給逼迫局面に5社で同時に上昇する共通指標である（2020–23年の38〜41%から2025年55%へ）。
  - 予測：FY2026–FY2027の5社平均建築特命比率は45%以上を維持; 5社平均特命比率の年次変化と5社平均利益率の年次変化は同符号の年が多い（同期） ／ 反証条件：需給逼迫が続く（5社平均利益率が上昇する）年に5社平均特命比率が5pt以上低下する、または企業固有の特命比率変化が企業固有の利益率変化を1〜2期先行する（年次効果除去後r≥0.4）。
  - 改訂理由：H-TAKENAKA-G-01の棄却（H-GCN-G-013）に伴い、観察された特命比率の5社同時上昇を説明する代替の最小仮説として新規登録。本タスクでは検証しない。
- **H-XG-01** v1 状態=registered 置換元=- 作成=XFER-general-CROSS-W4 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SANKI,SHINRYO,KANDENKO,EXEO
  - 主張：建設サプライチェーンでは、投入コストの急騰局面に、長い固定価格の手持ち工事を抱える元請（総合建設）が採算の圧縮を負担し、施工能力が逼迫する専門工事層（空調設備・電気通信工事の上場大手）は約2年で価格を改定して採算を上げる。利益率の年次変化には層をまたぐ共通成分（約5割）があるが、コスト急騰期には層ごとに位相がずれる（リスク配分の層構造）。
  - 予測：次に建築工事費デフレーターが2年連続で年+5%以上上昇する局面では、総合建設5社の利益率中央値が2年累計で1pt以上低下し、空調設備・電気通信工事の上場大手（高砂・三機・関電工）の利益率は同期間に低下しない（−1pt以内）; HVC・EICの利益率変化とデフレーター上昇率の相関は2年遅れ（k=2）で正、総合建設では同年（k=0）で負となる関係がFY2026〜FY2030を加えても維持される; コストが落ち着いた局面（デフレーター上昇率が年2%未満）では、層間の位相差が消え、3クラスタの利益率変化は同方向に動く ／ 反証条件：FY2026〜FY2030のコスト上昇局面で、専門工事層（高砂・三機・関電工の2社以上）の利益率が総合建設と同時に1pt以上低下する、または総合建設の利益率がコスト上昇年に専門工事層より大きく上昇する場合。HVC・EICのk=2相関が負に転じる場合。
- **H-XG-02** v1 状態=registered 置換元=- 作成=XFER-general-CROSS-W4 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SANKI,KANDENKO,EXEO,MEC,KEPCO,CHUBU,JPOWER,TEPCO
  - 主張：本体（提出会社）人員の連結人員に対する弾性は業種ではなく成長経路で決まる：グループ外からの取り込み（M&A）による連結増加には本体がほぼ反応せず（弾性≈0）、本体が施工・運営を担う内部成長には0.4〜1.2で反応する。グループ内の分社では連結が保存され本体が段差で減る。総合商社・エクシオの非弾性（<0.2）は、成長の大半が子会社層・M&Aで起きることの帰結である。
  - 予測：FY2026〜FY2028に連結+10%以上のM&Aがあった年は、業種を問わず本体人員の変化が±5%以内; 総合建設・空調設備・関電工の長期弾性（境界変更を除く5年以上の窓）は0.3以上を維持; グループ内分社では連結人員の変化が±3%以内（電力・不動産以外の業種を含む） ／ 反証条件：M&A年に本体人員が+10%以上増える例が2件以上出る、または内部成長が主の企業（総合建設・関電工）で長期弾性が0.2未満となる場合。
- **H-XG-03** v1 状態=registered 置換元=- 作成=XFER-general-CROSS-W4 企業=TAKASAGO,SANKI,SHIMIZU,OBAYASHI,KANEMATSU
  - 主張：中期経営計画の成長投資の実行率は、投資の受け皿（不動産開発・再エネ等の資産パイプライン）を持つか否かで分かれる。受け皿を持つ総合建設は計画を経過按分でおおむね実行し（0.7〜1.0）、資産軽量の専門工事・専門商社は計画の3〜5割にとどまり、資金を配当・自己株式・負債返済に回す。
  - 予測：清水の中計2024-2026は期間終了時に成長投資計画の80%以上を実行する; 高砂・三機・兼松の現中計は期間終了時に成長投資計画の60%未満; 次期中計でも受け皿のない資産軽量企業の経過按分実行率は0.6未満 ／ 反証条件：資産軽量企業（高砂・三機・兼松）のいずれかが計画期間終了時に成長投資計画の70%以上を実行する、または清水・大林が経過按分0.5未満にとどまる場合。
- **H-XG-05** v1 状態=registered 置換元=- 作成=XFER-general-CROSS-W4 企業=KAJIMA,TAISEI,OBAYASHI,SHIMIZU,CHUBU,KEPCO
  - 主張：違反事件の処分時期が企業の事後対応（係争か受入れか）で分岐するのは、処分が刑事判決の確定を要件とする経路（建設業法の営業停止など）に限られ、公取委の行政処分が先行する経路では係争企業も他社と同日に命令を受け、係争は命令後の取消訴訟として進む。
  - 予測：今後の独禁法事件で、刑事告発を伴わない行政処分では、係争を表明した企業の命令日は受入れ企業と同日になる; 刑事告発を伴う建設談合で無罪を主張した企業の建設業法上の処分は、刑事確定まで行われない ／ 反証条件：行政処分先行の事件で、係争を表明した企業だけ命令が1年以上遅れる例が出る、または刑事事件の係争企業が確定前に建設業法上の営業停止を受ける例が出る場合。

## 検証（10）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|
| V-GCN-G-007 | H-KAJIMA-G-03 | mixed | True | 2017-12〜2026-11 | XFER-general-GCN-W2 (opus/high) | 同一事件の他3社の処分経路を過程追跡（process tracing）。大成が同日に同種の営業停止を受けたか（S-KAJIMA-G-008）、大林・清水の処分時期、2019年営業停止期の大林の利益率残差（RUN-GCN-G-01）を確認。 | 予測3（他社＝大成で同様の処分）は成立（2026-10-23に大成も同一処分）。予測2（約9年）は鹿島・大成で成立。しかし大林・清水は同じ事件で約1年で処分を終えており、時間遅れは事件の性質でなく係争選択で決まる（K-GCN-G-006）。業績影響については、大林の2019年営業停止期（FY2018–19）の利益率残差は±1.5pt未満で可視の影響がなく、「業績影響は限定的」の方向を支持（鹿島・大成のFY2026–27は未観測）。処分遅れの決定因を事後対応に置く改訂（H-GCN-G-006）。 | K-GCN-G-006 |
| V-GCN-G-012 | H-OBAYASHI-G-01 | mixed | True | FY2012–FY2025 | XFER-general-GCN-W2 (opus/high) | 形成に使っていないFY2012–FY2024の5社の単体建築受注と利益率で、受注減少年の同期利益率・翌期売上（予測1）と、受注変化→1〜2期後の利益率の時間遅れを検定（RUN-GCN-G-03）。大林FY2021の急落を受注で説明できるか点検。 | 「同期の受注減は同期の利益減を意味しない」は清水2019・2024で成立、鹿島2019は−1.1pt（平均−0.5）で弱い反例。翌期売上減は2/3。しかし「受注額の変化が1〜2期遅れて利益に反映」は分布ラグ相関／r／≤0.18で支持されず、大林FY2021の利益急落は受注の変化を伴わない（K-GCN-G-013）。受注と利益率の切り離しのみ残す改訂（H-GCN-G-011）。 | K-GCN-G-013 |
| V-GCN-G-013 | H-OBAYASHI-G-02 | inconclusive | False | FY2025 | XFER-general-GCN-W2 (opus/high) | FY2026以降の予測は未到来。同業のセグメント構成で「非国内建設比率」の定義差を点検（清水・大成）。 | FY2025の非建設（非当社建設）セグメント比率は清水（投資開発・道路・その他）で約39%、大成（開発）で約12%と、定義により大きく異なる。大林の予測（30%未満）は観測可能で反証条件も明確だが、比較には定義の統一が必要。仮説は原文のまま登録し、FY2026有報で判定。 |  |
| V-GCN-G-014 | H-OBAYASHI-G-03 | mixed | True | 2007–2026 | XFER-general-GCN-W2 (opus/high) | 同業4社（リニア事件の他3社、竹中）の逸脱事案の案件構造を過程追跡し、案件構造説と業界慣行説・個人要因説を識別できるか点検。 | 予測1（同業のJV大型案件で類似処分）は成立（リニア事件は4社同時）。しかし同時発生は業界共通慣行説とも同等に整合し識別力がない。リニアに参加しない竹中で民間建築現場の労災隠し（2007）があり、逸脱は官公庁大型JVに限らない（K-GCN-G-007）。「閾値を決める」は観測可能な量を持たない。案件類型別の将来発生を予測する形に改訂（H-GCN-G-012）。 | K-GCN-G-007 |
| V-XG-005 | H-GCN-G-009 | contradicts | True | FY2011〜FY2025（局面比較はFY2020〜FY20 | XFER-general-CROSS-W4 (opus/high) | 異業種（層）転用：国交省の建築工事費デフレーター（S-XG-001、各クラスタ検証が未使用）を局面変数として、空調設備2社・電気通信工事2社の利益率をFY2020→FY2023のコスト急騰局面で比較（RUN-XG-02 [1][2]）。 | 総合建設5社はコスト+14.1%の局面で−0.1〜−8.2pt低下（仮説と整合）。しかし受注残が売上の0.7〜1.6年分ある空調設備2社は+0.5・+4.1pt、関電工+1.4pt、エクシオ−0.8ptで、固定価格の手持ち工事という条件だけでは採算崩落は再現しない。総合建設のプールでは同年の相関がr=−0.21（傾き−0.20pt/1%）と弱く、専門工事層では2年後に正（r=+0.43〜+0.46）。元請という位置と専門工事層の価格改定力が必要条件とみられる（H-XG-01）。 | K-XG-001 |
| V-XG-006 | H-GCN-G-004 | mixed | True | 2014〜2025 | XFER-general-CROSS-W4 (opus/high) | 異業種（層）転用：9社（GCN5・HVC2・EIC2）の利益率変化を企業ごとに標準化し、全社共通の年次成分・クラスタ×年成分・企業残差に分解（2014〜2025年の共通10年、RUN-XG-02 [3]）。 | 全社共通の年次成分53.5%、クラスタ×年17.6%、企業残差28.9%。共通局面は層をまたいで存在する（クラスタ平均の相関GCN–HVC 0.53、GCN–EIC 0.58、HVC–EIC 0.81）が、総合建設内部の79.2%より小さく、2021〜2023年は層で位相がずれる。「局面支配」は同一層内では強く、層をまたぐと約半分に下がる。 |  |
| V-XG-008 | H-GCN-G-011 | supports | True | FY2013〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：空調設備の受注残カバレッジ・受注成長と粗利率の関係（HVC-W2の記録、GCN-W2は未使用）で、受注量と利益率の切り離しを検定。 | 高砂FY2013〜FY2020でカバレッジと粗利率の相関r=0.45（n=7）と弱く、FY2021〜FY2025の+11ptはカバレッジ変化（0.90→1.05年）に不釣り合い。三機はカバレッジ0.72〜0.85年でほぼ一定のまま+6.4pt。受注量・残高は利益率を決めないという切り離しは空調設備でも成立。 |  |
| V-XG-010 | H-HVC-G-009 | mixed | True | FY2019〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：総合建設（清水・大林）と専門商社（兼松）の中計投資実行率を経過按分で比較（RUN-XG-03 [C]）。 | 空調設備の経過按分実行率0.29〜0.40に対し、清水0.98、大林0.72と総合建設は計画に近いペースで実行。兼松は3年配分計画約930億円に対し2年で約321億円（経過按分約0.52）で中間。低実行は資産軽量・受け皿のない企業の条件付き現象とみられる（H-XG-03）。 | K-XG-006 |
| V-XG-015 | H-GCN-G-006 | mixed | True | 2021〜2023 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：電力カルテル（公取委の行政処分、2023年）で、係争企業と受入れ企業の処分時期を比較（S-XG-003、新規取得）。 | 係争を選んだ中部電力・同ミライズも命令は2023年3月30日で、他の違反事業者と同日。係争は命令後の取消訴訟として進み、処分時期は分岐しなかった。「事後対応で遅れが決まる」は刑事確定を処分要件とする経路に固有（H-XG-05）。 | K-XG-007 |
| V-XG-019 | H-GCN-G-007 | mixed | True | FY2004〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：研究開発費/売上高の帯（0.5〜1.5%）と「研究開発<不動産・開発投資」を電気通信工事・空調設備で点検。 | 電気通信工事は関電工0.18〜0.45%、エクシオ0.02〜0.16%（定義変更前）と帯の下限を下回る。空調設備の高砂は研究開発1,133〜2,971百万円で単体売上比0.5〜1.1%と帯内、設備投資が研究開発を上回る（FY2021〜FY2024）。帯は総合建設と空調設備に共通だが電気通信工事には当てはまらない。 |  |

## 転用（16）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|
| X-GCN-G-004 | H-TAKENAKA-G-01 | TAKENAKA | OBAYASHI | refuted | V-GCN-G-015 | 大林FY2020特命51.6%の翌期に利益率急落（K-GCN-G-002）。単独r=+0.15と弱い。 |
| X-GCN-G-008 | H-OBAYASHI-G-01 | OBAYASHI | SHIMIZU | partially_supported | V-GCN-G-012 | 清水2019（受注−32%）は同期利益率横ばい・翌期売上−11.8%で合致、2024（−24%）は同期利益率上昇だが翌期売上+5.9%で売上側は不一致。 |
| X-GCN-G-009 | H-OBAYASHI-G-01 | OBAYASHI | KAJIMA | partially_supported | V-GCN-G-012 | 鹿島2019（受注−26%）は翌期売上−8.8%で合致、同期利益率は−1.1pt（5社平均−0.5）と弱く低下。 |
| X-GCN-G-012 | H-KAJIMA-G-03 | KAJIMA | OBAYASHI | refuted | V-GCN-G-007 | 大林は減免申請・有罪受入れで2019年に営業停止を終え、8〜9年の遅れは生じなかった（K-GCN-G-006）。営業停止期の利益率残差は小さく、業績影響が限定的という部分は整合。 |
| X-GCN-G-016 | H-OBAYASHI-G-03 | OBAYASHI | TAKENAKA | refuted | V-GCN-G-014 | 竹中はリニアJVに不参加だが、2007年に民間マンション現場で労災隠しが発生（K-GCN-G-007）。JV・官公庁構造は逸脱の必要条件でない。 |
| X-GCN-G-017 | H-OBAYASHI-G-03 | OBAYASHI | SHIMIZU | supported | V-GCN-G-014 | 清水もリニア事件（JR東海発注、JV大型土木）で同時に処分を受けた。ただし同時発生は業界慣行説とも整合。 |
| X-GCN-G-018 | H-KAJIMA-G-04 | KAJIMA | OBAYASHI | supported | V-GCN-G-008 | 大林FY2025の研究開発費/売上0.68%、不動産設備投資801億円が研究開発費177億円を大きく上回る。 |
| X-GCN-G-024 | H-KAJIMA-G-01 | KAJIMA | OBAYASHI | supported | V-GCN-G-005 | 大林もFY2015に国内建築の工事利益率改善で営業利益+119.8%（C-OBAYASHI-G-028）。共通局面。 |
| X-XG-013 | H-GCN-G-009 | GCN | HVC | refuted | V-XG-005 | 受注残0.7〜1.6年でもFY2020→FY2023に粗利率は低下せず。 |
| X-XG-014 | H-GCN-G-009 | GCN | EIC | refuted | V-XG-005 | 関電工+1.4pt、エクシオ−0.8pt（FY2022の一時低下はFY2021の高水準からの反落）。 |
| X-XG-015 | H-GCN-G-004 | GCN | HVC | partially_supported | V-XG-006 | 共通成分はあるが2021〜2023年は逆位相。 |
| X-XG-016 | H-GCN-G-004 | GCN | EIC | partially_supported | V-XG-006 | GCN–EICのクラスタ平均相関0.58。 |
| X-XG-019 | H-GCN-G-011 | GCN | HVC | supported | V-XG-008 | 受注残の厚さは粗利率上昇を説明しない。 |
| X-XG-030 | H-GCN-G-006 | GCN | PWR | not_applicable | V-XG-015 | 行政処分先行の経路では処分日が分岐しない。 |
| X-XG-036 | H-GCN-G-007 | GCN | EIC | refuted | V-XG-019 | 0.5%未満。 |
| X-XG-037 | H-GCN-G-007 | GCN | HVC | partially_supported | V-XG-019 | 高砂は帯内。不動産開発投資は無く比較対象は設備投資。 |

## 反例（4）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-GCN-G-007 | H-OBAYASHI-G-03 | TAKENAKA（2007） | OBAYASHI | returned | OBAYASHI-general-validation | リニアJVに参加していない竹中では、2007年に民間の高層マンション現場で労災隠し（作業所長が虚偽報告を指示、略式起訴、近畿地整が指名停止）が生じた。逸脱は官公庁大型JVに限らず民間建築の単独現場でも生じる。 |
| K-GCN-G-013 | H-OBAYASHI-G-01 | OBAYASHI（FY2021） | OBAYASHI | returned | OBAYASHI-general-validation | 大林FY2021は単体建築受注+2.0%と直前に受注の急変がない中で連結経常利益率が7.3%→2.6%へ急落した。利益の大変動が受注変化の時間遅れで生じたのではない事例。 |
| K-XG-001 | H-GCN-G-009 | 空調設備（高砂・三機）・電気通信工事（関電工・エクシオ）FY2020→FY2023（RUN-XG-02） | SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA | returned | SHIMIZU-general-validation,KAJIMA-general-validation,TAISEI-general-validation,OBAYASHI-general-validation,TAKENAKA-general-validation | 手持ち工事残高が売上の0.7〜1.6年分ある空調設備工事会社でも、建築工事費+14.1%（FY2020→FY2023）の局面で粗利率は低下せず（三機+0.5pt、高砂単体+4.1pt）、関電工も営業利益率+1.4pt。固定価格の手持ち工事の厚さだけでは採算急落は生じず、元請という契約上の位置（コスト上昇の最終負担者）と専門工事層の価格決定力が条件として必要。H-GCN-G-009の機構（残高の厚さ→トラフの深さ）を検定する際は、層の位置と残高の価格改定条項を統制すること。 |
| K-XG-007 | H-GCN-G-006 | 電力カルテル（中部電力・中部電力ミライズ、2023-03-30） | KAJIMA,TAISEI,OBAYASHI,SHIMIZU | returned | KAJIMA-general-validation,TAISEI-general-validation,OBAYASHI-general-validation,SHIMIZU-general-validation | 係争（取消訴訟）を選んだ中部電力・同ミライズも、命令は減免を受けなかった他社と同じ2023年3月30日に受けた。処分時期が事後対応で分岐するという機構は、処分が刑事確定を要件とする経路（建設業法の営業停止）に固有である。H-GCN-G-006の時間遅れの説明に、法的経路（刑事確定要件）を条件として加えること。 |
