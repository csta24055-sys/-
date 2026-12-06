# 証拠パック｜TOYOTA_TSUSHO｜general（正本台帳からの自動生成・引用は各レコードIDで行う）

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

## 資料（18）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-008 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 8015.T (Toyota Tsusho Corporation) | https://query1.finance.yahoo.com/v8/finance/chart/8015.T?range=max&interval=1mo&events=div,split |
| S-TOYOTA_TSUSHO-G-001 | securities_report | 豊田通商株式会社 (EDINET) | 2026-06-18 | FY2025 (2025-04〜2026-03) | partial | S-TOYOTA_TSUSHO-E-001 | 豊田通商 有価証券報告書 第105期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YD8J.pdf |
| S-TOYOTA_TSUSHO-G-002 | securities_report | 豊田通商株式会社 (EDINET) | 2025-06 | FY2024 (2024-04〜2025-03) | partial |  | 豊田通商 有価証券報告書 第104期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100VZM9.pdf |
| S-TOYOTA_TSUSHO-G-003 | securities_report | 豊田通商株式会社 (EDINET) | 2024-06 | FY2023 (2023-04〜2024-03) | partial |  | 豊田通商 有価証券報告書 第103期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100TO14.pdf |
| S-TOYOTA_TSUSHO-G-004 | securities_report | 豊田通商株式会社 (EDINET) | 2023-06 | FY2022 (2022-04〜2023-03) | partial |  | 豊田通商 有価証券報告書 第102期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100R1J4.pdf |
| S-TOYOTA_TSUSHO-G-005 | securities_report | 豊田通商株式会社 (EDINET) | 2020-06 | FY2019 (2019-04〜2020-03); 主要指標はFY2015〜FY | partial |  | 豊田通商 有価証券報告書 第99期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100IVAP.pdf |
| S-TOYOTA_TSUSHO-G-006 | securities_report | 豊田通商株式会社 (EDINET) | 2015-06 | FY2014 (2014-04〜2015-03); 主要指標はFY2010〜FY | partial |  | 豊田通商 有価証券報告書 第94期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S1004ZK6.pdf |
| S-TOYOTA_TSUSHO-G-007 | recruitment | 株式会社マイナビ | 2026-02-12 | 2027年度卒採用／データは2024年度・2025年3月末 | partial |  | 豊田通商(株)の新卒採用・会社概要（マイナビ2027） | https://job.mynavi.jp/27/pc/search/corp39235/outline.html |
| S-TOYOTA_TSUSHO-G-008 | diet_record | 国立国会図書館 国会会議録検索システム | 2025-04-02 | 2025-04-02 | partial |  | 第217回国会 衆議院 外務委員会 2025-04-02 岩屋毅外務大臣答弁（ナミベ港） | https://kokkai.ndl.go.jp/txt/121703968X00520250402/123 |
| S-TOYOTA_TSUSHO-G-009 | diet_record | 国立国会図書館 国会会議録検索システム | 2023-05-12 | 2023-05-12 | partial |  | 衆議院 経済産業委員会 2023-05-12 政府参考人答弁（リチウム） | https://kokkai.ndl.go.jp/txt/121104080X01420230512/136 |
| S-TOYOTA_TSUSHO-G-010 | diet_record | 国立国会図書館 国会会議録検索システム | 2017-06-07 | 2017-06-07 | partial |  | 衆議院 国土交通委員会 2017-06-07 清水忠史議員質疑（運転日報等） | https://kokkai.ndl.go.jp/txt/119304319X02320170607/93 |
| S-TOYOTA_TSUSHO-G-011 | diet_record | 国立国会図書館 国会会議録検索システム | 2026-07-16 | 2026-07-16 | partial |  | 参議院 外交防衛委員会 2026-07-16 答弁（母子手帳・西アフリカ） | https://kokkai.ndl.go.jp/txt/122113950X01620260716/43 |
| S-TOYOTA_TSUSHO-G-012 | news | the-shashi.com（個人運営と思われる二次集約） | None | 2000〜2006 | metadata_only | S-TOYOTA_TSUSHO-E-009 | トーメンとの統合（合併）に関する二次整理ページ（the-shashi.com） | https://the-shashi.com/tse/8015/decisions/tomen-merger-2006/ |
| S-TOYOTA_TSUSHO-G-013 | government | houjin.jp（二次集約） | None | 2020-07時点掲載 | metadata_only |  | 豊田通商株式会社 法人番号情報（houjin.jp） | https://houjin.jp/c/6180001031731 |
| S-TOYOTA_TSUSHO-GR-001 | earnings_release | 豊田通商株式会社 | 2017-06-23 | FY2015〜FY2016（2015-04-01移行日〜2017-03-31） | partial |  | 豊田通商 平成29年3月期 決算短信〔IFRS〕（連結）（2017年6月23日、前連結会計年度＝2016年3月期のIFRS組替値を含む） | https://www.toyota-tsusho.com/ir/earnings-presentations/upload_files/Kessan%20Tanshi%20IFRS0623.pdf |
| S-TOYOTA_TSUSHO-GR-002 | earnings_release | 豊田通商株式会社 | 2017-06-23 | FY2015〜FY2016 | full |  | 豊田通商 2017年3月期連結決算概要（国際会計基準）（2017年6月23日） | https://www.toyota-tsusho.com/ir/earnings-presentations/upload_files/Kessan%20Gaiyo%20IFRS.pdf |
| S-TOYOTA_TSUSHO-GR-003 | news | アイティメディア MONOist（報道） | 2026-05-21 | 2025年度（2025-04〜2026-03） | partial |  | MONOist「2025年度通期でもスズキがホンダを抜いて2位に、明暗分かれた日系自動車生産」2/5ページ（自動車メーカー生産動向） | https://monoist.itmedia.co.jp/mn/articles/2605/21/news020_2.html |
| S-TRG-G-010 | news | アイティメディア MONOist（報道） | 2025-05-29 | 2024年度（2024年4月〜2025年3月） | partial |  | MONOist「2024年度の新車生産はスズキのみ増加、グローバル生産体制に転機 自動車メーカー生産動向」2/5ページ | https://monoist.itmedia.co.jp/mn/articles/2505/29/news071_2.html |

## 査読記録の範囲と限界（17）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-TOYOTA_TSUSHO-G-001 | S-TOYOTA_TSUSHO-G-001 | partial | 全文は未読（連結財務諸表注記の大部分、関係会社一覧の詳細、報酬、リスク項目の大半は未精読）。自社開示で独立性が低く、記載は経営側の叙述。 |
| R-TOYOTA_TSUSHO-G-002 | S-TOYOTA_TSUSHO-G-002 | excerpt | 他の章は未読。 |
| R-TOYOTA_TSUSHO-G-003 | S-TOYOTA_TSUSHO-G-003 | excerpt | 他の章は未読。 |
| R-TOYOTA_TSUSHO-G-004 | S-TOYOTA_TSUSHO-G-004 | excerpt | 他の章は未読。 |
| R-TOYOTA_TSUSHO-G-005 | S-TOYOTA_TSUSHO-G-005 | partial | 沿革・役員・事業内容・リスク等は未読。FY2015赤字の原因記述は未確認。 |
| R-TOYOTA_TSUSHO-G-006 | S-TOYOTA_TSUSHO-G-006 | partial | 役員表は上位のみ・氏名欄の抽出に欠落があり、氏名は記録していない。財務諸表本体は未読。 |
| R-TOYOTA_TSUSHO-G-007 | S-TOYOTA_TSUSHO-G-007 | partial | マイナビ側の掲載データで会社自己申告。単体従業員数3,292名は有報2,466名と定義が異なる（出向者含む）。初期配属・職種別人数は未取得。個人の口コミ・社員紹介は読んでいない。 |
| R-TOYOTA_TSUSHO-G-008 | S-TOYOTA_TSUSHO-G-008 | excerpt | 会議録の該当箇所のみ。 |
| R-TOYOTA_TSUSHO-G-009 | S-TOYOTA_TSUSHO-G-009 | excerpt | 該当箇所のみ。 |
| R-TOYOTA_TSUSHO-G-010 | S-TOYOTA_TSUSHO-G-010 | excerpt | 議員の主張であり、事実確認・当局対応・会社側反論は未取得。対象は枚方の事業所とされるが、豊田通商本体か子会社かは会議録から確定できない。 |
| R-TOYOTA_TSUSHO-G-011 | S-TOYOTA_TSUSHO-G-011 | excerpt | 該当箇所のみ。 |
| R-TOYOTA_TSUSHO-G-012 | S-TOYOTA_TSUSHO-G-012 | metadata | ページ本体を開いていない。二次集約で信頼性は低い。一次資料（合併契約書・適時開示）で要確認。 |
| R-TOYOTA_TSUSHO-G-013 | S-TOYOTA_TSUSHO-G-013 | metadata | ページ本体を開いていない。国税庁法人番号公表サイトでの照合が必要。 |
| R-TRG-G-010 | S-TRG-G-010 | excerpt | 報道によるトヨタ公表値の引用。ブランド範囲未確認。 |
| R-TOYOTA_TSUSHO-GR-001 | S-TOYOTA_TSUSHO-GR-001 | partial | 会社自己開示（監査対象外の決算短信）。IFRS移行調整表と1株当たり情報の細部、日本基準との差異説明は精読していない。減損対象資産の個別名称は本資料に記載がなく未確認。 |
| R-TOYOTA_TSUSHO-GR-002 | S-TOYOTA_TSUSHO-GR-002 | full | 1枚の概要資料で、要因説明は会社の分類による。億円単位の丸め。 |
| R-TOYOTA_TSUSHO-GR-003 | S-TOYOTA_TSUSHO-GR-003 | excerpt | 報道によるトヨタ公表値の引用でトヨタ公式資料とは未照合。ブランド範囲（レクサス・ダイハツ・日野の扱い）は本ページに明記がない（ダイハツは別記）。トヨタグループ12社等の取引全体を表さない。 |

## 主張（57）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-TOYOTA_TSUSHO-G-001 | fact | 1936-1956 | history,boundary | 豊田通商は1936年10月にトヨタ自動車工業の自動車販売金融を目的とするトヨタ金融として発足し、1942年に豊田産業へ改称、1947年に持株会社指定を受け、1948年7月にその商事部門を継承して日新通商として設立された（1956年に豐田通商へ商号変更）。 | S-TOYOTA_TSUSHO-G-001@p.4 【沿革】(support); S-TOYOTA_TSUSHO-G-006@p.4 【沿革】(support) | 沿革は自社叙述。創業をトヨタ金融発足(1936)とするか日新通商設立(1948)とするかで企業の同一性解釈が分かれる。 |
| C-TOYOTA_TSUSHO-G-002 | fact | 1960-1985 | history,governance | 1960年にToyota Tsusho America設立、1961年名古屋証券取引所上場、1977年東京証券取引所上場、1985年に東京支店を東京本社へ昇格し名古屋と合わせ二本社制となった。 | S-TOYOTA_TSUSHO-G-001@p.4 【沿革】(support) | 組織実態（意思決定の所在）は未確認。 |
| C-TOYOTA_TSUSHO-G-003 | fact | 2000-2006 | history,business | 2000年4月に加商と合併、2000年11月にトーメン子会社の鉄鋼部門等の営業の一部を譲受、2006年4月にトーメンと合併した。 | S-TOYOTA_TSUSHO-G-001@p.4 【沿革】(support); S-TOYOTA_TSUSHO-G-006@p.4 【沿革】(support) | 合併の経緯・条件・失敗要因は有報沿革からは読めない。 |
| C-TOYOTA_TSUSHO-G-004 | fact | 2012-2016 | history,business,external | CFAOについて、有報は2012年12月にCFAO SAS株式を買収、2016年12月に追加取得して完全子会社化（Euronext Paris上場廃止）と記し、マイナビ掲載の沿革は2012年6月に資本参画と記す。時期表記が異なる。 | S-TOYOTA_TSUSHO-G-001@p.4 【沿革】(support); S-TOYOTA_TSUSHO-G-007@会社データ 沿革(contradict) | 日付差の原因は未確認。有報側を採用する場合でも、公開買付の開始・成立時点との整合は別資料で確認が必要。 |
| C-TOYOTA_TSUSHO-G-005 | fact | 2014-2025 | history,finance,business | 近年の再編は、2014年12月トーメンエレクトロニクス完全子会社化、2017年4月ネクスティ エレクトロニクス発足、2022年8月ユーラスエナジーHD完全子会社化、2025年1月エレマテック完全子会社化（上場廃止）、2025年4月ユーラスがテラスエナジーを吸収合併、2025年7月Radius Recycling全株取得と続いた。 | S-TOYOTA_TSUSHO-G-001@p.4 【沿革】(support) | 取得価額は沿革には記載がない（Radiusのみ別途）。 |
| C-TOYOTA_TSUSHO-G-006 | fact | FY2025 | finance,business,history | 2025年7月にRadius Recycling（米NASDAQ上場、金属スクラップ回収・電炉）の全株を取得し完全子会社化した。支払対価の公正価値は135,833百万円、取得資産の公正価値合計は256,703百万円。取得理由として再資源化機能とクローズドサプライチェーンの結合・カーボンニュートラル加速を挙げている。 | S-TOYOTA_TSUSHO-G-001@p.106 企業結合注記(support); S-TOYOTA_TSUSHO-G-001@p.7 事業の概況 サーキュラーエコノミー(context) | のれん額・取得後業績への寄与は未抽出。取得判断の社内過程は不明。 |
| C-TOYOTA_TSUSHO-G-007 | fact | FY2014-FY2016 | history,finance | FY2015〜FY2019の連結指標はIFRSで表示され、FY2015（2016年3月期）は親会社所有者帰属当期損失19,280百万円（収益6.25兆円）、翌FY2016は107,903百万円の利益に戻った。FY2014まではJ-GAAPで売上高8.66兆円・当期純利益67,571百万円。 | S-TOYOTA_TSUSHO-G-005@【主要な経営指標等の推移】IFRS表(support); S-TOYOTA_TSUSHO-G-006@p.2 【主要な経営指標等の推移】J-GAAP表(support) | FY2015赤字の原因（減損等）を本資料では確認していない。J-GAAPとIFRSで収益定義が異なり、FY2014とFY2015の売上高/収益は直接比較不可。 |
| C-TOYOTA_TSUSHO-G-008 | fact | FY2021-FY2025 | finance,history | IFRS連結収益はFY2021の8.03兆円からFY2025の11.56兆円へ、親会社所有者帰属当期利益は2,222億円から3,705億円へ増加した。 | S-TOYOTA_TSUSHO-G-001@p.2 【主要な経営指標等の推移】(support) | 市況・為替・Radius等の取得寄与の分解は未実施。 |
| C-TOYOTA_TSUSHO-G-009 | fact | FY2022-FY2025 | finance,market | FY2025の親会社所有者帰属持分当期利益率（ROE）は12.82%で、FY2022の15.57%、FY2023の15.13%、FY2024の14.24%から低下した。ROE目標値は13%以上を目線としている旨の記載がある。 | S-TOYOTA_TSUSHO-G-001@p.2 指標; 経営戦略（リスクコスト率注記）(support) | 目標の正式な数値区分（中計ROE目標）は別資料で要確認。 |
| C-TOYOTA_TSUSHO-G-010 | fact | FY2022-FY2025 | business,finance,boundary | トヨタ自動車グループ向け収益が連結収益に占める比率は、FY2022 15.0%、FY2023 17.4%、FY2024 18.6%、FY2025 20.0%と上昇した。有報はこれを「特定の販売先への依存」リスクとして記載している。 | S-TOYOTA_TSUSHO-G-001@【事業等のリスク】④特定の販売先への依存(support); S-TOYOTA_TSUSHO-G-002@同(support); S-TOYOTA_TSUSHO-G-003@同(support); S-TOYOTA_TSUSHO-G-004@同(support) | 4期とも同一企業の有報（独立証拠ではなく同一系統）。FY2014は別定義（提出会社売上高に対しトヨタグループ12社11.3%、うちトヨタ自動車5.7%）で連続しない。 |
| C-TOYOTA_TSUSHO-G-011 | fact | FY2014 | business,boundary | FY2014（2015年3月期）は、提出会社売上高に占めるトヨタグループ（トヨタ自動車、豊田自動織機、デンソー等12社）向け比率が11.3%、うちトヨタ自動車向けが5.7%と記載されている。 | S-TOYOTA_TSUSHO-G-006@【事業等のリスク】(1)①特定の販売先への依存(support) | 分母（単体売上高）と範囲（12社）が後年の「トヨタ自動車グループ向け連結収益比率」と異なる。 |
| C-TOYOTA_TSUSHO-G-012 | fact | FY2014, FY2025 | market,governance,boundary | 筆頭株主はトヨタ自動車で、FY2025末の所有割合は21.69%（FY2014末21.57%）、豊田自動織機は11.18%（FY2014末11.12%）。トヨタ自動車は「その他の関係会社」として被所有21.8%（間接0.1%）と記載され、親会社・連結子会社関係ではない。 | S-TOYOTA_TSUSHO-G-001@【大株主の状況】; 関係会社の状況（その他の関係会社）(support); S-TOYOTA_TSUSHO-G-006@【大株主の状況】(support) | 議決権・意思決定への実際の関与度は開示から読めない。 |
| C-TOYOTA_TSUSHO-G-013 | fact | 2026-04〜2026-06 | market,finance,governance,boundary | 豊田通商は2026年4月30日の取締役会で自己株式の公開買付け（買付数118,095,432株、1株5,620円、期間2026-05-01〜06-02、決済開始2026-06-24）を決議し、豊田自動織機が保有全株の118,095千株を応募、118,081千株を取得することとなった。決済後、豊田自動織機は大株主に該当しなくなる。 | S-TOYOTA_TSUSHO-G-001@【大株主の状況】注記; 【自己株式の取得等】注記(support) | 決議後の決済・取得総額は有報提出時点の記載。決済後の実際の株主構成は未確認（W2で別資料による確認が必要）。 |
| C-TOYOTA_TSUSHO-G-014 | fact | FY2024-FY2025 | finance,market | 豊田通商は政策保有株式縮減の方針と豊田自動織機に対する公開買付けの内容を検討し、保有する豊田自動織機株式を同公開買付けに応募して売却した（FY2025中に売却完了）。FY2024末の主な投資有価証券は豊田自動織機194,310百万円、トヨタ自動車131,792百万円、トヨタ不動産55,361百万円。 | S-TOYOTA_TSUSHO-G-001@連結注記 売却目的で保有する資産; 投資注記(support) | 売却価額・損益は未抽出。 |
| C-TOYOTA_TSUSHO-G-015 | fact | FY2014 | business,governance | FY2014の営業本部は金属、グローバル部品・ロジスティクス、自動車、機械・エネルギー・プラントプロジェクト、化学品・エレクトロニクス、食料、生活産業の7本部で、連結従業員は自動車本部が20,550人と最大（総計53,241人）。 | S-TOYOTA_TSUSHO-G-006@【事業の内容】; 【従業員の状況】(support) | 単位組織の権限配分は未確認。 |
| C-TOYOTA_TSUSHO-G-016 | fact | FY2025 | business,governance,employment | FY2025の営業本部はメタル＋(Plus)、サーキュラーエコノミー、サプライチェーン、モビリティ、グリーンインフラ、デジタルソリューション、ライフスタイル、アフリカの8本部で、連結従業員はアフリカ20,879人、サプライチェーン13,961人、モビリティ12,264人の順に多い（総計74,927人、臨時雇用5,430人別）。 | S-TOYOTA_TSUSHO-G-001@【事業の内容】; 【従業員の状況】(support) | 組織再編の時期・理由は有報からは不明。 |
| C-TOYOTA_TSUSHO-G-017 | fact | FY2025 | finance,business | FY2025のセグメント別親会社帰属当期利益は、アフリカ94,018、モビリティ63,983、サプライチェーン52,830、サーキュラーエコノミー44,838、メタル＋43,169、デジタルソリューション33,969、ライフスタイル20,702、グリーンインフラ17,928百万円。グリーンインフラは前期36,597から減少し、固定資産減損12,425百万円を計上した。 | S-TOYOTA_TSUSHO-G-001@pp.103-104 報告セグメント情報(support) | 為替・一過性損益の要因分解は未実施。 |
| C-TOYOTA_TSUSHO-G-018 | fact | FY2025 | business,finance,employment | アフリカ本部は連結従業員の約28%（20,879/74,927）を占め、FY2025の売上総利益は3,739億円、親会社帰属当期利益は940億円（前期795億円）。説明は西アフリカを中心とした自動車販売台数増加による。 | S-TOYOTA_TSUSHO-G-001@pp.103-104; 【経営成績】アフリカ; 【従業員の状況】(support) | 比率は算術（20,879÷74,927≒27.9%）。アフリカの利益が単一事業（自動車）にどれほど依存するかは未確認。 |
| C-TOYOTA_TSUSHO-G-019 | fact | FY2014-FY2025 | employment,governance,business | 連結従業員は53,241人（FY2014）から74,927人（FY2025）へ増加した一方、提出会社（単体）従業員は2,853人（FY2014）、2,751人（FY2019）、2,466人（FY2025）と減少した。単体は連結の約3.3%（2,466÷74,927）。 | S-TOYOTA_TSUSHO-G-001@【従業員の状況】(support); S-TOYOTA_TSUSHO-G-005@【従業員の状況】(support); S-TOYOTA_TSUSHO-G-006@【従業員の状況】(support) | 単体従業員は海外現地社員を一部含まない注記あり。マイナビ掲載の単体3,292名（出向者含む）とは定義が異なる。 |
| C-TOYOTA_TSUSHO-G-020 | fact | FY2014-FY2025 | employment,mid,senior,young | 提出会社の平均年齢・平均勤続・平均年間給与は、FY2014が40.8歳・15.4年・9,945,812円、FY2019が42.1歳・16.5年・11,004,749円、FY2025が43.0歳・16.7年・14,213,845円（前期比+7.7%）。給与には賞与・基準外賃金を含む。 | S-TOYOTA_TSUSHO-G-001@【従業員の状況】②提出会社(support); S-TOYOTA_TSUSHO-G-005@同(support); S-TOYOTA_TSUSHO-G-006@同(support) | 中央値・年次分布・職種別の給与は未取得。 |
| C-TOYOTA_TSUSHO-G-021 | fact | FY2025 | employment,culture,senior | FY2025の女性マネジメント職比率は9.5%（前年8.4%、2031年3月期目標20%超）、男性育児休業取得率は91.9%（目標2031年3月期90%）、男女賃金差は全労働者61.9%・正規60.5%・有期43.8%。差の主因は管理職およびグローバル職（女性比率14.7%）の女性比率の低さと説明されている。 | S-TOYOTA_TSUSHO-G-001@【人的資本】KPI表; 【男女の賃金の差異】(support) | 賃金差の算定定義は法令準拠。海外子会社を含む連結値は未開示。 |
| C-TOYOTA_TSUSHO-G-022 | fact | FY2025 | young,mid,senior,employment,culture | 人材育成は「志す(WILL)・任される(NEED)・自ら挑む(CAN)・タグをつくる(GROW)」の4過程で定義され、海外トップビジネススクールと提携したGALP、国内外連結子会社（約800社）の次世代経営者育成CEO Essential Program、若手の早期海外実務経験、チャレンジポスト／チャレンジローテーション制度、他企業出向、全社横断の新規事業プロジェクトTIVPが挙げられている。 | S-TOYOTA_TSUSHO-G-001@【人的資本】人財育成(support) | 運用規模（対象人数・選抜率）は未開示。 |
| C-TOYOTA_TSUSHO-G-023 | fact | FY2024-2026 | young,employment,mid | マイナビ2027掲載情報によると、研修制度として海外語学研修（スペイン・フランス・ロシア・ブラジル・中国他）、社外語学スクール／ビジネススクール通学補助、実務知識研修（貿易・財務・法務他）、グローバル・リーダー育成研修、海外赴任前研修、新入社員フォローアップ研修が挙げられ、2024年度の平均勤続17.1年、月平均所定外労働22.1時間、平均有給取得12.9日が掲載されている。 | S-TOYOTA_TSUSHO-G-007@会社データ／働き方データ／社内制度(support) | 初期配属・職種コース別の人数、新卒採用人数は未取得。 |
| C-TOYOTA_TSUSHO-G-024 | fact | FY2023-FY2024 | employment,senior | マイナビ掲載では役員・管理的地位にある者に占める女性割合は8.4%（1,434名中120名、2024年度）、2023年度の育児休業取得は男性84.3%・女性100%と記載されている。 | S-TOYOTA_TSUSHO-G-007@働き方データ(support) | 「管理的地位」の範囲が有報の「マネジメント職」と同一かは未確認。 |
| C-TOYOTA_TSUSHO-G-025 | fact | 2026-06 | governance,leaders | 提出日（2026年6月18日）現在、取締役は9名（うち社外4名）、監査役設置会社で執行役員制度を併用し、役員は男性11名・女性3名（女性比率21.4%）。執行体制はCEO・CFO・CSO・CHRO・CDTO等のC職と、営業本部のCEO、海外地域の極CEOで構成される。 | S-TOYOTA_TSUSHO-G-001@p.51 【役員の状況】; 【コーポレート・ガバナンスの概要】(support) | 実際の意思決定権限・稟議基準・決裁権限表は未確認。 |
| C-TOYOTA_TSUSHO-G-026 | fact | 2026-06 | leaders,governance,senior | 2026年6月時点の役員経歴：取締役会長はトヨタ自動車出身（SUBARU役員を経て2022年に当社入社・会長）、取締役副会長は1983年入社で2018〜2025年社長、取締役社長は1988年入社（CFAO副社長、トヨタ自動車出向、CDTO等を経て2025年4月社長）、取締役副社長CFOは1985年トーメン入社で経営企画部長経験、副社長本部CEOは1990年入社で人事部長経験。 | S-TOYOTA_TSUSHO-G-001@p.51 【役員の状況】(support) | 役員の氏名は有報掲載の公開役員。「出身部門」の定量分析はW2以降で別途実施。 |
| C-TOYOTA_TSUSHO-G-027 | fact | 2015-06 | leaders,governance | 2015年6月時点では取締役会長はトヨタ自動車販売入社（1974年）でトヨタ自動車取締役副社長を経て2015年に会長就任、取締役副社長の一人はトヨタ自動車海外企画部門・常務役員を経て2009年に当社専務取締役、別の一人は旧トーメン経営企画部長・取締役を経て副社長となり、社長は1976年入社で2011年6月に就任していた。 | S-TOYOTA_TSUSHO-G-006@【役員の状況】上位(support) | 抽出の欠落があり、全役員の経歴は未精査。氏名は記録しない（上位のみ。他は未確認）。 |
| C-TOYOTA_TSUSHO-G-028 | fact | FY2025 | governance,culture,external | サステナビリティ推進は取締役会の監督の下、社長が委員長を務めるサステナビリティ推進委員会（年1回、社外取締役4名がアドバイザー）で決め、気候変動は社長が議長の月次カーボンニュートラル推進会議で議論し、サステナビリティ指標は社外を除く取締役の報酬の一要素とされている。 | S-TOYOTA_TSUSHO-G-001@p.10-11 【サステナビリティ】(support) | 報酬連動の比率・算定は未抽出。 |
| C-TOYOTA_TSUSHO-G-029 | fact | FY2025-FY2027 | finance,business,market | 2025年4月発表の中期経営計画（2026年3月期〜2028年3月期）はPBRを重視し、ROEとPERの両面から改善する方針で、成長・財務資本・人財組織・サステナビリティの4つの「次元上昇」を掲げる。課題として、モビリティ基盤ビジネスに加えサーキュラーエコノミーとアフリカへの積極投資を明記している。 | S-TOYOTA_TSUSHO-G-001@p.9 【経営方針、経営環境及び対処すべき課題等】(support) | 中計の数値目標（投資額・利益）の詳細は別資料（中計資料）で未確認。 |
| C-TOYOTA_TSUSHO-G-030 | fact | FY2025 | finance,governance | リスク管理はリスクアセット（RA）をリスクバッファー（RB）の範囲内に収める財務基本方針（RA÷RB<1.0）で、FY2025末は0.6。投資案件審議ではROICをKPIとし、資本管理上のネット有利子負債倍率の目標は1.0倍以内で、FY2024 0.4倍・FY2025 0.3倍。 | S-TOYOTA_TSUSHO-G-001@【事業等のリスク】(1)①; 注記9 資本管理(support) | RA/RB算定の詳細・案件別上限は非開示。 |
| C-TOYOTA_TSUSHO-G-031 | fact | FY2024-FY2025 | finance | FY2025の営業CFは4,612億円、投資CFは△281億円、財務CFは△333億円、期末現金同等物は1兆4,038億円。FY2024は営業5,119億円、投資△1,238億円、財務△3,090億円。 | S-TOYOTA_TSUSHO-G-001@p.2 指標(support) | FY2025の投資CFの小ささは、資産売却等の流入が設備投資・Radius取得を相殺した結果と推測されるが、内訳は未確認。 |
| C-TOYOTA_TSUSHO-G-032 | fact | FY2014, FY2025 | finance,business,technology | FY2025の設備投資は224,934百万円で主に風力発電関連施設（使用権資産含む）、FY2014は119,105百万円で主に太陽光発電施設であった。FY2025のセグメント別資本的支出はグリーンインフラ46,855、アフリカ45,951、サプライチェーン29,001百万円等。 | S-TOYOTA_TSUSHO-G-001@【設備投資等の概要】; セグメント注記(support); S-TOYOTA_TSUSHO-G-006@【設備投資等の概要】(support) | 「設備投資額」と「資本的支出」は定義・範囲が異なり合算比較不可。 |
| C-TOYOTA_TSUSHO-G-033 | fact | FY2024-FY2025 | finance,market | 1株当たり配当はFY2025が120円（中間58円、期末62円予定）、FY2024が105円（3分割後ベース）で、提出会社の配当性向はFY2025 27.33%、FY2024 40.57%。2024年7月1日付で1株を3株に分割した。提出会社のFY2025当期純利益は463,767百万円で連結親会社帰属当期利益370,516百万円を上回る。 | S-TOYOTA_TSUSHO-G-001@p.2-3 指標(support) | 提出会社純利益が連結を上回る要因（売却益・子会社配当等）は未確認。 |
| C-TOYOTA_TSUSHO-G-034 | fact | 2000-2026 | market | 株価（Yahoo Finance月次終値、二次集約）は2000年1月107円から2026年12月4日6,300円（配当除く年率16.4%）。最大下落は2006年9月〜2009年1月の−76.6%。有報では株主総利回りFY2025は412.6%（TOPIX 202.2%）、株価収益率はFY2024 7.26倍→FY2025 16.95倍。 | S-CORE-008@M-CORE-029〜032(support); S-TOYOTA_TSUSHO-G-001@p.3 指標(support) | 株価データは二次集約でありW0で整備された共通データ。最大下落期間の要因（合併・金融危機等）は本資料では確認していない。 |
| C-TOYOTA_TSUSHO-G-035 | fact | FY2025 | finance,external,culture | FY2025末までに、グリーンインフラ本部帰属のフィリピンの石炭火力発電会社への投資の売却を「化石燃料案件からの早期撤退方針」に基づき完了し、ライフスタイル本部は賃貸マンション9棟を資産圧縮目的で売却した。 | S-TOYOTA_TSUSHO-G-001@連結注記 売却目的保有資産(support) | 売却額・損益は未抽出。方針の対象範囲（既存の化石燃料関連取引の扱い）は未確認。 |
| C-TOYOTA_TSUSHO-G-036 | interpretation | FY2025 | finance,business,culture | 公式発信（課題認識）で「サーキュラーエコノミーとアフリカへ積極投資」と述べ、実際にFY2025にRadius取得（対価約1,358億円）、アフリカ本部の資本的支出459億円（グリーンインフラ469億円に次ぎ2番目）、アフリカ従業員20,879人を計上しており、主要項目では発信と配分が一致する。ただしグリーンインフラに減損124億円が生じ、同本部利益は半減した。 | S-TOYOTA_TSUSHO-G-001@p.9; p.106; pp.103-104(support) | 意図と結果の因果は未確認。設備投資配分を示す中計の投資枠は未入手。 |
| C-TOYOTA_TSUSHO-G-037 | fact | FY2014-FY2025 | culture,history,business | FY2014の課題認識は「GLOBAL 2020 VISION」の下、モビリティ・ライフ＆コミュニティ・アース＆リソースの3分野で、CFAO資本参画によるアフリカ自動車・医薬・飲料の拡大やROE・ネットDER・CF重視を述べていた。FY2025はMVV（Mission：未来の子供たちにより良い地球を届ける、Vision：Be the Right ONE）を根幹に置く表現に変わっている。 | S-TOYOTA_TSUSHO-G-006@【対処すべき課題】(support); S-TOYOTA_TSUSHO-G-001@p.9 【経営方針】(support) | MVV制定の経緯・時期は別資料が必要。 |
| C-TOYOTA_TSUSHO-G-038 | fact | 2022-2023 | external,technology,business,supplement | 2023年5月の衆議院経済産業委員会で、政府側は豊田通商がアルゼンチンで行うリチウム原料採掘事業にJOGMECが債務保証したこと、その原料を水酸化リチウムに加工する工程を福島県楢葉町に建設し2022年11月に稼働したこと、国内必要量の約3割を鉱山から加工まで確保できる見通しを答弁した。 | S-TOYOTA_TSUSHO-G-009@会議録 発言(support) | 答弁は事業全体の評価ではなく、政策支援（債務保証・補助金）の文脈の説明。 |
| C-TOYOTA_TSUSHO-G-039 | fact | 2025 | external,business,supplement | 2025年4月の衆議院外務委員会で外務大臣は、アンゴラのナミベ港開発を非ODAでJBICが関与し、豊田通商及び東亜建設工業が中心に進めるプロジェクトと答弁し、2025年秋の竣工式を予定していると述べた。 | S-TOYOTA_TSUSHO-G-008@会議録 発言(support) | 竣工・運営実績は未確認。 |
| C-TOYOTA_TSUSHO-G-040 | fact | 2017 | external,culture,employment,supplement | 2017年6月の衆議院国土交通委員会で、議員が大阪府枚方市の「豊田通商株式会社」の事業所で運転日報の鉛筆書き指導や有給取得時の固定残業代控除が行われていると指摘した。これは議員の主張であり、事実認定・会社側の反論・当局対応は会議録の当該箇所では確認できない。 | S-TOYOTA_TSUSHO-G-010@会議録 発言（/93, /95）(support) | 運行管理の対象事業所が本体か子会社かは不明。反証・追跡調査は未実施（W2以降）。 |
| C-TOYOTA_TSUSHO-G-041 | fact | 2022-2026 | external,culture,supplement | 2026年7月の参議院外交防衛委員会で政府は、点字版母子手帳の印刷を豊田通商の現地グループ会社が支援したことを官民連携の好事例として挙げ、2022年の参議院特別委員会では参考人が同社のWHO認可冷凍車両によるCOVID-19ワクチン配送に言及した。 | S-TOYOTA_TSUSHO-G-011@会議録 発言(support) | 事業としての収益性は不明。2022年の言及は同委員会の検索結果であり本文の詳細は未確認。 |
| C-TOYOTA_TSUSHO-G-042 | fact | 2000-2006 | history,market,supplement | 二次整理ページによれば、トーメンとの合併は2000年3月の資本・業務提携を起点に、2005年10月に基本合意、2006年4月1日に豊田通商を存続会社として実施され、トーメン普通株1株に豊田通商株0.069株が割り当てられ合併交付金はないとされる（一次資料未確認、信頼性低）。 | S-TOYOTA_TSUSHO-G-012@検索結果要約(support) | 一次資料（合併契約書・適時開示）での確認が必要。 |
| C-TOYOTA_TSUSHO-G-043 | fact | 2026 | history,leaders,governance | 旧トーメンの出身者・事業は現在も残存している：FY2025の取締役副社長CFOは1985年トーメン入社、常勤監査役2名はトーメン入社（1986年、1990年）で、デジタルソリューション本部の主な関係会社にトーメンデバイスが挙がる。 | S-TOYOTA_TSUSHO-G-001@p.5 事業の内容; p.51-54 役員の状況(support) | トーメン出身者が役員全体に占める割合は未集計。 |
| C-TOYOTA_TSUSHO-G-044 | fact | FY2014 | finance,governance,external | FY2014の有報は、リスクとして特定販売先依存、取引先信用、商品相場、事業投資、金利、為替、カントリー、輸出入競合等を列記し、投資活動では「適切な経営資源の配分、確実な投資リターンの確保」を実現する経営システムの構築を課題としていた。 | S-TOYOTA_TSUSHO-G-006@【事業等のリスク】; 【対処すべき課題】(support) | リスクの実現（損失実績）は別資料が必要。 |
| C-TOYOTA_TSUSHO-G-045 | fact | FY2025 | business,culture,employment | FY2025の有報は、世界130ヵ国以上に約7万人の社員、連結子会社815社・持分法適用会社227社、海外収益比率70%以上と記載している。 | S-TOYOTA_TSUSHO-G-001@p.5 事業の内容; 【人的資本】DE&I(support) | 海外収益比率の算定は未確認。 |
| C-TOYOTA_TSUSHO-G-046 | fact | FY2010-FY2014 | history,finance,employment | FY2010〜FY2014のJ-GAAP連結売上高は5.74兆円から8.66兆円へ、連結従業員は31,081人から53,241人へ拡大した。 | S-TOYOTA_TSUSHO-G-006@p.2 【主要な経営指標等の推移】(support) | FY2012のCFAO取得等の連結範囲変更の寄与は未分解。 |
| C-TOYOTA_TSUSHO-G-047 | fact | FY2025 | employment,young,mid | FY2025提出会社の本部別従業員は、メタル＋222人、サーキュラーエコノミー353人、サプライチェーン291人、モビリティ207人等と記載されている（抽出できた範囲）。 | S-TOYOTA_TSUSHO-G-001@【従業員の状況】②提出会社 セグメント別(support) | グリーンインフラ以降の本部別人数は未抽出。 |
| C-TOYOTA_TSUSHO-G-048 | fact | FY2025 | business,finance,governance | 本社は名古屋市中村区名駅（センチュリー豊田ビル）と東京都港区港南（品川フロントビル）の二本社制で、FY2025の主要設備は賃借オフィスで、名古屋本社1,090人、東京本社889人、シンフォニー豊田ビル205人と記載され、本体の事業用設備は小さく、設備は子会社に集中する（風力発電設備等）。 | S-TOYOTA_TSUSHO-G-001@【主要な設備の状況】(support); S-TOYOTA_TSUSHO-G-007@会社データ(context) | 従業員数は事業所別の配属員数で全従業員との差額は支店等に配置。 |
| C-TRG-G-016 | fact | FY2011-FY2013 |  | CFAO買収（2012年12月）を含む2013年3月期に連結従業員は33,845人→48,336人（+42.8%）となったが、提出会社従業員は2,850人→2,863人（+0.5%）にとどまり、自己資本比率は22.57%→21.16%に低下（投資CF△3,234億円）し、翌期23.88%に回復した。提出会社従業員数は就業人員数（社外への出向者を除く）で表示されている。 | S-TOYOTA_TSUSHO-G-006@p.2-3 主要な経営指標等の推移; p.13 【従業員の状況】注1(support) | 日本基準。IFRS移行後と比率を直接比較しない。 |
| C-TRG-G-017 | inference | FY2023-FY2024 |  | トヨタ自動車グループ向け収益比率は2024年3月期17.4%から2025年3月期18.6%へ上昇したが、同期間（2024年度）のトヨタのグローバル生産台数は前年度比2.9%減の967万9,470台で4年ぶりに減少した。 | S-TOYOTA_TSUSHO-G-002@p.30 【事業等のリスク】特定の販売先への依存(support); S-TRG-G-010@2/5ページ トヨタ自動車段落(support) | 台数はトヨタブランド中心で、比率分母のトヨタグループ（12社等）の取引全体を表さない。価格・為替・取引範囲の変化は未分解。 |
| C-TOYOTA_TSUSHO-GR-001 | fact | FY2015-FY2016 |  | 2016年3月期（FY2015、IFRS組替値）の親会社帰属当期損失△19,280百万円は、固定資産減損損失71,993百万円（うち機械・エネルギー・プラントプロジェクト本部59,868百万円、同本部の当期損失△48,252百万円）と、税引前利益76,769百万円を上回る法人所得税費用77,552百万円（その他区分の当期損失△30,991百万円は主に繰延税金資産の回収可能性の見直し）によって生じた。売上総利益は612,539百万円で、黒字に戻った翌期（570,872百万円）より大きかった。 | S-TOYOTA_TSUSHO-GR-001@p.4 連結損益計算書; p.10 セグメント情報（前連結会計年度）および注記1(support) | 減損対象資産の個別名称・地域・取得時期は本資料に記載がなく未確認。日本基準での当初発表値とは異なる（日本基準値は未取得）。 |
| C-TOYOTA_TSUSHO-GR-002 | fact | FY2015-FY2016 |  | 2017年3月期（FY2016）の親会社帰属当期利益は107,903百万円（前期△19,280）へ回復したが、売上総利益は前期比417億円減（円高による為替影響等）で、改善は主に減損損失の減少（その他の収益・費用+652億円）と法人所得税費用の減少（77,552→12,560百万円）による。 | S-TOYOTA_TSUSHO-GR-002@1ページ 連結経営成績 主な増減要因(support); S-TOYOTA_TSUSHO-GR-001@p.4 連結損益計算書(support) | 要因分類は会社の説明による。実態損益と一過性損益の会社定義系列は未取得。 |
| C-TOYOTA_TSUSHO-GR-003 | inference | FY2015-FY2016 |  | IFRS移行日（2015年4月1日）の親会社所有者帰属持分1,150,169百万円・資産合計4,589,526百万円（比率25.06%）は、2016年3月期末に946,658百万円・4,053,391百万円（23.35%、−1.71pt）、2017年3月期末に1,050,619百万円・4,212,064百万円（24.94%）となった。2016年3月期の持分減少203,511百万円のうち当期損失は19,280百万円で、親会社帰属包括利益は△181,581百万円（その他の包括利益は約△162,301百万円）であり、資産合計は11.7%縮小した。 | S-TOYOTA_TSUSHO-GR-001@p.2-3 連結財政状態計算書; p.5 連結包括利益計算書(support) | 比率は親会社所有者帰属持分÷資産合計で本タスクが計算。OCIの内訳（在外営業活動体の換算差額・有価証券評価）は未抽出。 |
| C-TOYOTA_TSUSHO-GR-004 | fact | FY2025 |  | トヨタ自動車の2025年度（2025年4月〜2026年3月）の世界生産台数は前年度比2.2%増の989万2,822台で2年ぶりに増加し、国内生産は0.2%増の324万2,125台であった（報道によるトヨタ公表値の引用）。 | S-TOYOTA_TSUSHO-GR-003@2/5ページ トヨタ自動車段落(support) | トヨタ公式資料とは未照合。ブランド範囲は未確認。豊田通商のトヨタグループ向け比率の分母・分子の範囲（グループ12社等）と一致しない。 |
| C-TOYOTA_TSUSHO-GR-005 | inference | FY2023-FY2025 |  | 推論：トヨタ自動車グループ向け収益（比率×連結収益）はFY2024約1兆9,176億円からFY2025約2兆3,124億円へ約+20.6%増えた（非トヨタ収益は約+10.2%）のに対し、同期間のトヨタ世界生産は+2.2%で、比率は18.6%→20.0%（+1.4pt）と生産と同方向に動いたが、増加幅は台数では説明できない。FY2024は生産−2.9%の下でグループ向け収益が約+8.2%であった。 | S-TOYOTA_TSUSHO-G-001@【事業等のリスク】④特定の販売先への依存; p.2 主要な経営指標等の推移（収益）(support); S-TOYOTA_TSUSHO-G-002@【事業等のリスク】特定の販売先への依存(support); S-TOYOTA_TSUSHO-GR-003@2/5ページ トヨタ自動車段落(support) | 比率は丸めた百分率（小数1桁）のため算出額に±0.3%程度の誤差。Radius（2025年7月取得）等の連結範囲変化、為替、価格の寄与は未分解。トヨタ台数はブランド範囲がグループ取引と一致しない。 |
| C-TOYOTA_TSUSHO-GR-006 | inference | FY2010-FY2014 |  | 推論：日本基準期の自己資本（自己資本比率×総資産で近似）はFY2012末約7,601億円からFY2014末約1兆1,257億円へ約3,656億円増えたが、この2期の当期純利益の合計は1,406億円、包括利益の合計は4,749億円で、増加の大半はその他の包括利益（為替換算・有価証券評価等、約3,343億円）であった。持分比率は21.16%→23.88%→24.83%と回復し、FY2010水準（24.44%）を3期後のFY2014に上回った。 | S-TOYOTA_TSUSHO-G-006@p.2-3 【主要な経営指標等の推移】（自己資本比率・総資産・当期純利益・包括利益）(support) | 自己資本は比率×総資産の近似で、配当・自己株式・非支配持分取引の控除を分離していない。包括利益は少数株主分を含む可能性があり、定義は未確認。 |
| C-TOYOTA_TSUSHO-GR-007 | fact | 2026 |  | トヨタ自動車は2026年3月から中東向け車両の生産を停止し、2026年5月8日の決算会見で経理本部長は、中東へ年間50万〜60万台を輸出しており2026年度はその半分弱が影響を受ける前提で考えていると説明した（報道）。 | S-TOYOTA_TSUSHO-GR-003@2/5ページ トヨタ自動車段落（中東情勢）(support) | 会見発言の報道引用で、トヨタ公式資料とは未照合。前提であり実績ではない。豊田通商の取引への影響は不明。 |

## 数値（85）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-029 | share_price_first_available_monthly_close | 2000-01-31 | 107.0 | JPY | listed share (ticker 8015.T) | S-CORE-008@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-030 | share_price_latest_monthly_close | 2026-12-04 | 6300.0 | JPY | listed share (ticker 8015.T) | S-CORE-008@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-031 | share_price_max_drawdown_monthly | 2006-09-30→2009-01-31 | -0.766 | ratio | listed share (ticker 8015.T) | S-CORE-008@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-032 | share_price_cagr_ex_dividend | 2000-01-31〜2026-12-04 | 0.164 | ratio/yr | listed share (ticker 8015.T) | S-CORE-008@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-TOYOTA_TSUSHO-G-001 | revenue | FY2021 (2021-04-01〜2022-03-31) | 8028000 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-002 | net_income_attributable_to_owners | FY2021 (2021-04-01〜2022-03-31) | 222235 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-003 | total_assets | FY2021 (2021-04-01〜2022-03-31) | 6143125 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-004 | revenue | FY2022 (2022-04-01〜2023-03-31) | 9848560 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-005 | net_income_attributable_to_owners | FY2022 (2022-04-01〜2023-03-31) | 284155 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-006 | total_assets | FY2022 (2022-04-01〜2023-03-31) | 6377064 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-007 | revenue | FY2023 (2023-04-01〜2024-03-31) | 10188980 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-008 | net_income_attributable_to_owners | FY2023 (2023-04-01〜2024-03-31) | 331444 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-009 | total_assets | FY2023 (2023-04-01〜2024-03-31) | 7059994 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-010 | revenue | FY2024 (2024-04-01〜2025-03-31) | 10309550 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-011 | net_income_attributable_to_owners | FY2024 (2024-04-01〜2025-03-31) | 362506 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-012 | total_assets | FY2024 (2024-04-01〜2025-03-31) | 7057462 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-013 | revenue | FY2025 (2025-04-01〜2026-03-31) | 11561935 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-014 | net_income_attributable_to_owners | FY2025 (2025-04-01〜2026-03-31) | 370516 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-015 | total_assets | FY2025 (2025-04-01〜2026-03-31) | 8523667 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-016 | roe_owners | FY2025 (2025-04-01〜2026-03-31) | 12.82 | % | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-017 | equity_ratio_owners | FY2025 (2025-04-01〜2026-03-31) | 37.04 | % | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-018 | operating_cash_flow | FY2025 (2025-04-01〜2026-03-31) | 461168 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-019 | investing_cash_flow | FY2025 (2025-04-01〜2026-03-31) | -28108 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | IFRS、原値、名目（流出は負） |
| M-TOYOTA_TSUSHO-G-020 | financing_cash_flow | FY2025 (2025-04-01〜2026-03-31) | -33262 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | IFRS、原値、名目（流出は負） |
| M-TOYOTA_TSUSHO-G-021 | cash_and_equivalents_end | FY2025 (2025-04-01〜2026-03-31) | 1403763 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-022 | employees_consolidated | FY2025 (2025-04-01〜2026-03-31) | 74927 | 人 | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 / 従業員の状況 | 就業人員。臨時雇用5,430人を除く |
| M-TOYOTA_TSUSHO-G-023 | employees_consolidated | FY2024 (2024-04-01〜2025-03-31) | 69111 | 人 | 連結 | S-TOYOTA_TSUSHO-G-001@p.2 指標 | 就業人員 |
| M-TOYOTA_TSUSHO-G-024 | employees_consolidated | FY2014 (2014-04-01〜2015-03-31) | 53241 | 人 | 連結 | S-TOYOTA_TSUSHO-G-006@p.2 指標 | 就業人員。J-GAAP期 |
| M-TOYOTA_TSUSHO-G-025 | revenue_net_sales | FY2014 (2014-04-01〜2015-03-31) | 8663460 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-006@p.2 指標 | J-GAAP売上高（IFRS収益と非連続） |
| M-TOYOTA_TSUSHO-G-026 | net_income | FY2014 (2014-04-01〜2015-03-31) | 67571 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-006@p.2 指標 | J-GAAP当期純利益 |
| M-TOYOTA_TSUSHO-G-027 | net_income_attributable_to_owners | FY2015 (2015-04-01〜2016-03-31) | -19280 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-005@【主要な経営指標等の推移】 | IFRS、損失 |
| M-TOYOTA_TSUSHO-G-028 | net_income_attributable_to_owners | FY2019 (2019-04-01〜2020-03-31) | 135551 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-005@【主要な経営指標等の推移】 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-029 | revenue | FY2019 (2019-04-01〜2020-03-31) | 6694071 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-005@【主要な経営指標等の推移】 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-030 | employees_standalone | FY2025 (2025-04-01〜2026-03-31) | 2466 | 人 | 単体 | S-TOYOTA_TSUSHO-G-001@【従業員の状況】 | 提出会社、海外現地社員92人を除く（年齢等） |
| M-TOYOTA_TSUSHO-G-031 | employees_standalone | FY2019 (2019-04-01〜2020-03-31) | 2751 | 人 | 単体 | S-TOYOTA_TSUSHO-G-005@【従業員の状況】 | 提出会社 |
| M-TOYOTA_TSUSHO-G-032 | employees_standalone | FY2014 (2014-04-01〜2015-03-31) | 2853 | 人 | 単体 | S-TOYOTA_TSUSHO-G-006@【従業員の状況】 | 提出会社 |
| M-TOYOTA_TSUSHO-G-033 | average_age | FY2025 (2025-04-01〜2026-03-31) | 43.0 | 歳 | 単体 | S-TOYOTA_TSUSHO-G-001@【従業員の状況】 | 提出会社 |
| M-TOYOTA_TSUSHO-G-034 | average_age | FY2014 (2014-04-01〜2015-03-31) | 40.8 | 歳 | 単体 | S-TOYOTA_TSUSHO-G-006@【従業員の状況】 | 提出会社 |
| M-TOYOTA_TSUSHO-G-035 | average_tenure | FY2025 (2025-04-01〜2026-03-31) | 16.7 | 年 | 単体 | S-TOYOTA_TSUSHO-G-001@【従業員の状況】 | 提出会社 |
| M-TOYOTA_TSUSHO-G-036 | average_tenure | FY2014 (2014-04-01〜2015-03-31) | 15.4 | 年 | 単体 | S-TOYOTA_TSUSHO-G-006@【従業員の状況】 | 提出会社 |
| M-TOYOTA_TSUSHO-G-037 | average_annual_salary | FY2025 (2025-04-01〜2026-03-31) | 14213.845 | 千円 | 単体 | S-TOYOTA_TSUSHO-G-001@【従業員の状況】 | 賞与・基準外賃金を含む |
| M-TOYOTA_TSUSHO-G-038 | average_annual_salary | FY2019 (2019-04-01〜2020-03-31) | 11004.749 | 千円 | 単体 | S-TOYOTA_TSUSHO-G-005@【従業員の状況】 | 賞与・基準外賃金を含む |
| M-TOYOTA_TSUSHO-G-039 | average_annual_salary | FY2014 (2014-04-01〜2015-03-31) | 9945.812 | 千円 | 単体 | S-TOYOTA_TSUSHO-G-006@【従業員の状況】 | 賞与・基準外賃金を含む |
| M-TOYOTA_TSUSHO-G-040 | female_management_ratio | FY2025 (2025-04-01〜2026-03-31) | 9.5 | % | 単体 | S-TOYOTA_TSUSHO-G-001@【人的資本】KPI | 管理職に占める女性労働者の割合 |
| M-TOYOTA_TSUSHO-G-041 | female_management_ratio | FY2024 (2024-04-01〜2025-03-31) | 8.4 | % | 単体 | S-TOYOTA_TSUSHO-G-001@【人的資本】KPI |  |
| M-TOYOTA_TSUSHO-G-042 | male_childcare_leave_rate | FY2025 (2025-04-01〜2026-03-31) | 91.9 | % | 単体 | S-TOYOTA_TSUSHO-G-001@【人的資本】KPI |  |
| M-TOYOTA_TSUSHO-G-043 | toyota_group_revenue_share | FY2022 (2022-04-01〜2023-03-31) | 15.0 | % | 連結 | S-TOYOTA_TSUSHO-G-004@【事業等のリスク】 | トヨタ自動車グループ向け収益/連結収益 |
| M-TOYOTA_TSUSHO-G-044 | toyota_group_revenue_share | FY2023 (2023-04-01〜2024-03-31) | 17.4 | % | 連結 | S-TOYOTA_TSUSHO-G-003@【事業等のリスク】 | 同上 |
| M-TOYOTA_TSUSHO-G-045 | toyota_group_revenue_share | FY2024 (2024-04-01〜2025-03-31) | 18.6 | % | 連結 | S-TOYOTA_TSUSHO-G-002@【事業等のリスク】 | 同上 |
| M-TOYOTA_TSUSHO-G-046 | toyota_group_revenue_share | FY2025 (2025-04-01〜2026-03-31) | 20.0 | % | 連結 | S-TOYOTA_TSUSHO-G-001@【事業等のリスク】 | 同上 |
| M-TOYOTA_TSUSHO-G-047 | toyota_group_sales_share_standalone | FY2014 (2014-04-01〜2015-03-31) | 11.3 | % | 単体 | S-TOYOTA_TSUSHO-G-006@【事業等のリスク】 | 提出会社売上高に対するトヨタグループ12社の比率。連結比率と非連続 |
| M-TOYOTA_TSUSHO-G-048 | toyota_motor_shareholding | FY2025 (2025-04-01〜2026-03-31) | 21.69 | % | 大株主 | S-TOYOTA_TSUSHO-G-001@【大株主の状況】 | 発行済株式（自己株式除く）に対する割合 |
| M-TOYOTA_TSUSHO-G-049 | toyota_motor_shareholding | FY2014 (2014-04-01〜2015-03-31) | 21.57 | % | 大株主 | S-TOYOTA_TSUSHO-G-006@【大株主の状況】 | 発行済株式総数に対する割合 |
| M-TOYOTA_TSUSHO-G-050 | toyota_industries_shareholding | FY2025 (2025-04-01〜2026-03-31) | 11.18 | % | 大株主 | S-TOYOTA_TSUSHO-G-001@【大株主の状況】 |  |
| M-TOYOTA_TSUSHO-G-051 | capital_expenditure_group | FY2025 (2025-04-01〜2026-03-31) | 224934 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-001@【設備投資等の概要】 | 使用権資産を含む設備投資総額 |
| M-TOYOTA_TSUSHO-G-052 | capital_expenditure_group | FY2014 (2014-04-01〜2015-03-31) | 119105 | 百万円 | 連結 | S-TOYOTA_TSUSHO-G-006@【設備投資等の概要】 | 設備投資総額 |
| M-TOYOTA_TSUSHO-G-053 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 43169 | 百万円 | メタル＋(Plus) | S-TOYOTA_TSUSHO-G-001@pp.103-104 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-054 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 44838 | 百万円 | サーキュラーエコノミー | S-TOYOTA_TSUSHO-G-001@pp.103-104 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-055 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 52830 | 百万円 | サプライチェーン | S-TOYOTA_TSUSHO-G-001@pp.103-104 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-056 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 63983 | 百万円 | モビリティ | S-TOYOTA_TSUSHO-G-001@pp.103-104 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-057 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 17928 | 百万円 | グリーンインフラ | S-TOYOTA_TSUSHO-G-001@pp.103-104 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-058 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 33969 | 百万円 | デジタルソリューション | S-TOYOTA_TSUSHO-G-001@pp.103-104 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-059 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 20702 | 百万円 | ライフスタイル | S-TOYOTA_TSUSHO-G-001@pp.103-104 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-060 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 94018 | 百万円 | アフリカ | S-TOYOTA_TSUSHO-G-001@pp.103-104 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-061 | segment_net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 36597 | 百万円 | グリーンインフラ | S-TOYOTA_TSUSHO-G-001@pp.103-104 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-062 | impairment_loss | FY2025 (2025-04-01〜2026-03-31) | 12425 | 百万円 | グリーンインフラ | S-TOYOTA_TSUSHO-G-001@pp.103-104 | IFRS、原値、名目 |
| M-TOYOTA_TSUSHO-G-063 | employees_segment | FY2025 (2025-04-01〜2026-03-31) | 20879 | 人 | アフリカ | S-TOYOTA_TSUSHO-G-001@【従業員の状況】 | 連結 |
| M-TOYOTA_TSUSHO-G-064 | acquisition_consideration_fair_value | FY2025 (2025-04-01〜2026-03-31) | 135833 | 百万円 | Radius Recycling | S-TOYOTA_TSUSHO-G-001@p.106 | IFRS3、支払対価公正価値 |
| M-TOYOTA_TSUSHO-G-065 | self_tender_price_per_share | 2026-05〜06 | 5620 | 円 | 自己株式公開買付け | S-TOYOTA_TSUSHO-G-001@【自己株式の取得等】注記 | 買付数118,095,432株 |
| M-TOYOTA_TSUSHO-G-066 | dividend_per_share | FY2025 (2025-04-01〜2026-03-31) | 120 | 円 | 単体 | S-TOYOTA_TSUSHO-G-001@p.3 指標 | 3分割後 |
| M-TOYOTA_TSUSHO-G-067 | payout_ratio | FY2025 (2025-04-01〜2026-03-31) | 27.33 | % | 単体 | S-TOYOTA_TSUSHO-G-001@p.3 指標 | 提出会社 |
| M-TOYOTA_TSUSHO-G-068 | ra_over_rb | FY2025 (2025-04-01〜2026-03-31) | 0.6 | 倍 | 連結 | S-TOYOTA_TSUSHO-G-001@【事業等のリスク】 | リスクアセット/リスクバッファー |
| M-TOYOTA_TSUSHO-G-069 | net_debt_equity_ratio | FY2025 (2025-04-01〜2026-03-31) | 0.3 | 倍 | 連結 | S-TOYOTA_TSUSHO-G-001@注記9 資本管理 | 目標1.0倍以内 |
| M-TOYOTA_TSUSHO-G-070 | tsr_ratio_to_topix | FY2025 (2025-04-01〜2026-03-31) | 412.6 | % | 株主総利回り | S-TOYOTA_TSUSHO-G-001@p.3 指標 | TOPIX比較値202.2% |
| M-TRG-G-017 | toyota_global_production_yoy | 2024年度 (2024-04〜2025-03) | -2.9 | % | トヨタ自動車グローバル生産（報道引用） | S-TRG-G-010@2/5ページ | 報道記載値 |
| M-TOYOTA_TSUSHO-GR-001 | impairment_loss | FY2015 (2015-04-01〜2016-03-31) | 71993 | 百万円 | 連結 | S-TOYOTA_TSUSHO-GR-001@p.4 連結損益計算書 | IFRS組替値、固定資産減損損失 |
| M-TOYOTA_TSUSHO-GR-002 | impairment_loss_segment | FY2015 (2015-04-01〜2016-03-31) | 59868 | 百万円 | 機械・エネルギー・プラントプロジェクト | S-TOYOTA_TSUSHO-GR-001@p.10 セグメント情報 | IFRS組替値 |
| M-TOYOTA_TSUSHO-GR-003 | income_tax_expense | FY2015 (2015-04-01〜2016-03-31) | 77552 | 百万円 | 連結 | S-TOYOTA_TSUSHO-GR-001@p.4 連結損益計算書 | 税引前利益76,769に対する法人所得税費用 |
| M-TOYOTA_TSUSHO-GR-004 | comprehensive_income_attributable_to_owners | FY2015 (2015-04-01〜2016-03-31) | -181581 | 百万円 | 連結 | S-TOYOTA_TSUSHO-GR-001@p.5 連結包括利益計算書 | IFRS組替値 |
| M-TOYOTA_TSUSHO-GR-005 | equity_attributable_to_owners | 2015-04-01（IFRS移行日） | 1150169 | 百万円 | 連結 | S-TOYOTA_TSUSHO-GR-001@p.3 連結財政状態計算書 | IFRS |
| M-TOYOTA_TSUSHO-GR-006 | equity_attributable_to_owners | FY2015 (2016-03-31) | 946658 | 百万円 | 連結 | S-TOYOTA_TSUSHO-GR-001@p.3 連結財政状態計算書 | IFRS組替値 |
| M-TOYOTA_TSUSHO-GR-007 | equity_ratio_owners | 2015-04-01（IFRS移行日） | 25.06 | % | 連結 | S-TOYOTA_TSUSHO-GR-001@p.2-3 連結財政状態計算書 | 親会社所有者帰属持分÷資産合計4,589,526（本タスク計算） |
| M-TOYOTA_TSUSHO-GR-008 | gross_profit | FY2015 (2015-04-01〜2016-03-31) | 612539 | 百万円 | 連結 | S-TOYOTA_TSUSHO-GR-001@p.4 連結損益計算書 | IFRS組替値（FY2016は570,872） |
| M-TOYOTA_TSUSHO-GR-009 | toyota_global_production | 2025年度 (2025-04〜2026-03) | 9892822 | 台 | トヨタ自動車世界生産（報道引用） | S-TOYOTA_TSUSHO-GR-003@2/5ページ | 報道記載値 |
| M-TOYOTA_TSUSHO-GR-010 | toyota_global_production_yoy | 2025年度 (2025-04〜2026-03) | 2.2 | % | トヨタ自動車世界生産（報道引用） | S-TOYOTA_TSUSHO-GR-003@2/5ページ | 報道記載値 |

## 仮説（全版・全状態 22）

- **H-TOYOTA_TSUSHO-G-01** v1 状態=candidate 置換元=- 作成=TOYOTA_TSUSHO-general-W1 企業=TOYOTA_TSUSHO
  - 主張：トヨタグループ向け収益比率は、分散化の発信にもかかわらず2022年度以降上昇しており、その上昇はトヨタグループ生産量とトヨタ系M&A・資産入替で説明され、非自動車の成長では相殺されない（自動車系アンカー依存の再強化）。
  - 予測：FY2026〜FY2027でトヨタグループ向け比率が20%±2ptの範囲に留まり、台数が減る年には比率が低下する（同方向、遅れ0〜1年）; 自動車系以外のセグメント収益の増加率が連結を上回る年にも比率は低下しない場合は仮説を支持 ／ 反証条件：トヨタグループ生産が増加または横ばいの年に、同比率が2期連続で3pt以上低下する場合
- **H-TOYOTA_TSUSHO-G-02** v1 状態=candidate 置換元=- 作成=TOYOTA_TSUSHO-general-W1 企業=TOYOTA_TSUSHO
  - 主張：資本配分は「軽い仲介」から現場資産・事業会社（発電設備、リサイクル、アフリカの販売網）へ傾斜しており、その結果、連結従業員の増加が単体従業員の減少と並行し、利益が少数の重い資産に集中するとともに、減損が収益を乱す頻度が上がる。
  - 予測：連結従業員が増える年に単体従業員は横ばいまたは減少する; 資産集約セグメント（グリーンインフラ等）で単年の減損が利益のぶれを拡大する; RA÷RBは1.0未満を維持しつつ、大型取得の翌期に上昇する ／ 反証条件：単体従業員が大型取得の年に5%以上増加する、または資産集約本部の利益変動が非資産集約本部と同程度になる場合
- **H-TOYOTA_TSUSHO-G-03** v1 状態=candidate 置換元=- 作成=TOYOTA_TSUSHO-general-W1 企業=TOYOTA_TSUSHO
  - 主張：トップ人事は「トヨタ出身会長（監督・関係維持）」「自社叩き上げ社長・副会長」「旧トーメン系CFO・監査役」の三系統の分担で動き、社長はC職（CDTO・CFO等）またはトヨタ出向・海外子会社（CFAO）経験を経由して昇格する。
  - 予測：次期社長候補は、海外子会社社長・トヨタ出向またはC職の経験者である; 会長ポストはトヨタ自動車出身者に維持される; 旧トーメン出身者はCFO・監査・企画系の職位に偏る ／ 反証条件：次の2回の社長交代で、海外子会社・C職・トヨタ出向いずれの経験もない者が社長となる、または会長が非トヨタ出身となる場合
- **H-TOYOTA_TSUSHO-G-04** v1 状態=candidate 置換元=- 作成=TOYOTA_TSUSHO-general-W1 企業=TOYOTA_TSUSHO
  - 主張：大型の統合・取得（2000加商、2006トーメン、2012 CFAO、2025 Radius）は事業範囲を階段状に拡大するが、統合後のポートフォリオ再編と株価・利益の下落局面を伴い、公式の「次の柱」発信は取得先に追随して更新される。
  - 予測：取得から1〜3年で連結従業員・収益が構造的に上昇し、同期間にビジョン文言が更新される; 取得後の株価ドローダウンは外部環境（金融危機等）と分離して評価する必要がある ／ 反証条件：大型取得後に収益・従業員が構造的に増加せず、またビジョン文言も更新されない事例が複数ある場合
- **H-TRG-G-03** v2 状態=registered 置換元=H-MARUBENI-G-01 作成=XFER-general-TRG-W2 企業=MARUBENI,ITOCHU,SUMITOMO_CORP,TOYOTA_TSUSHO,SOJITZ
  - 主張：総合商社の利益変動は非対称である：損失・大幅減益（前年比−30%以下）年は減損等の一過性損益が主導し、増益年は実態（市況・事業）損益が主導することが多い。
  - 予測：5社のFY2026以降で前年比−30%以下の減益年が生じた場合、その年の一過性損益の悪化額は実態損益の悪化額を上回る; 増益年では一過性の寄与が実態を上回る年は半数未満 ／ 反証条件：減益・損失年の過半で実態損益の悪化が一過性の悪化を上回る場合、または増益年の過半で一過性が主導する場合。
  - 改訂理由：原仮説「年変動は少数の大型案件の一過性損益が主導」は伊藤忠への転用で10年中4年のみ一過性主導（C-TRG-G-020）となり一般形としては不成立。ただし伊藤忠の減益2年（FY2020・FY2022）はともに一過性主導、丸紅の損失・大幅減益年（FY2014、FY2019）も減損主導で、非対称形に限定して再登録。原仮説後半（GC2027の資本配分規律）は別仮説として未検証のまま分離。
- **H-TRG-G-04** v2 状態=registered 置換元=H-SUMITOMO_CORP-G-01 作成=XFER-general-TRG-W2 企業=SUMITOMO_CORP,ITOCHU,MARUBENI,TOYOTA_TSUSHO,SOJITZ
  - 主張：総合商社の持分比率は、損失・包括損益マイナス・資産膨張・大型取得のいずれかによる1〜6ptのショックを受けても、主に利益蓄積によって1〜3年で回復する（自己修復的な資本の時定数）。大型投資は主因の一つにすぎず、回復に資産入替が必須ではない。
  - 予測：住友商事の2026年3月期ショック（40.0→33.9%）は2029年3月期末までに40%前後へ戻る（会社計画と同方向）が、その主因は利益蓄積で、資産入替益の寄与は持分増加額の半分未満; 次に5社のいずれかで−1pt以上のショックが起きた場合、3年以内に回復する ／ 反証条件：−1pt以上のショックのうち回復に4年以上を要する例が出る、または回復が利益蓄積ではなく増資・資産大幅圧縮でしか達成されない例が出る場合。
  - 改訂理由：原仮説の「大型投資で低下→資産入替で回復（2〜3年）」は、回復年数（1〜3年、中央値2年）は5社10件のイベントで支持されたが、低下原因は投資関与3/10にとどまり（C-TRG-G-019）、住友商事自身の過去の低下（2020年3月期）は包括損益マイナス、2026年3月期の低下も資産膨張（貴金属リース時価評価・円安・現金）とSCSK資本取引が主で投資CFは小さい（C-TRG-G-015）。原因と回復機構を一般化して再登録。
- **H-TRG-G-05** v2 状態=registered 置換元=H-SUMITOMO_CORP-G-02 作成=XFER-general-TRG-W2 企業=SUMITOMO_CORP,MARUBENI,ITOCHU,TOYOTA_TSUSHO,SOJITZ
  - 主張：総合商社の大型出資の減損は、取得が市況ピーク期に集中し、顕在化が商品価格下落・外部需要ショック期に複数社で同期して起きる。取得から顕在化までの5〜10年の遅れは独立の変数ではなく、この二つの時期の時間差として現れる。
  - 予測：次の商品価格急落年または外部需要ショック年には5社中2社以上が同年に損失または前年比−30%以下の減益を計上する; 市況が安定した年に単独で大型減損（純利益の30%超）を計上する例は少数（観測期間の半数未満の年）にとどまる ／ 反証条件：大型減損の過半が、他社に同期せず市況下落もない年に単独で発生する場合、または減損までの年数が取得時期の市況と無関係に一定である場合。
  - 改訂理由：原仮説の「大型出資後5〜10年で減損」は丸紅FY2019の減損（2010年代の大型投資）にも転用可能だが、損失年が5社で資源価格下落期とコロナ期に集中した（C-TRG-G-021）ため、遅れは市況サイクルと交絡しており独立の構造とは言えない。1996年の不正事案は別系統として本仮説から分離。
- **H-TRG-G-08** v2 状態=registered 置換元=H-TOYOTA_TSUSHO-G-01 作成=XFER-general-TRG-W2 企業=TOYOTA_TSUSHO
  - 主張：豊田通商のトヨタグループ向け収益比率はFY2022〜FY2025に上昇したが、その上昇はトヨタの生産台数と同方向に連動しない（価格・取引範囲・連結範囲の変化が主因）。
  - 予測：FY2026〜FY2027に比率が前年差で動く方向と、トヨタのグローバル生産台数の前年度比の符号は一致しない年を含む; 比率が前年から2pt以上動く年には、取引範囲・価格・連結範囲の変更の説明が開示に現れる ／ 反証条件：比率の年次変化の符号がFY2026・FY2027の両年でトヨタの生産台数前年度比の符号と一致し、かつ価格・範囲要因の開示がない場合（生産連動説が復活）。
  - 改訂理由：原予測「台数が減る年には比率が低下する」はトヨタ生産−2.9%の2024年度に比率が17.4→18.6%へ上昇した（C-TRG-G-017）ことで反証された。依存の再強化という記述的部分は維持し、機構を台数連動から切り離した。
- **H-TRG-G-09** v2 状態=rejected 置換元=H-TOYOTA_TSUSHO-G-04 作成=XFER-general-TRG-W2 企業=TOYOTA_TSUSHO
  - 主張：（棄却）大型統合・取得が事業範囲を階段状に拡大し、統合後の再編と株価・利益の下落局面を伴い、公式ビジョンが取得先に追随して更新される、という原仮説は検証可能な形で成立しない。
  - 予測：（棄却記録のため予測なし） ／ 反証条件：（棄却記録）
  - 改訂理由：(1)取得による連結従業員・収益の増加は連結範囲の機械的帰結で反証不能（CFAO年に連結従業員+42.8%、C-TRG-G-016）。(2)トーメン合併後の株価下落（2005→2008年−70%）はクラスタ共通（−45〜−79%、C-TRG-G-023）で取得固有とは言えない。CFAO取得後2012→2015年は+32%で5社中位。(3)ビジョン更新の時期は任意に解釈でき反証条件にならない。
- **H-TRG-G-10** v1 状態=registered 置換元=- 作成=XFER-general-TRG-W2 企業=SOJITZ,MARUBENI,SUMITOMO_CORP,TOYOTA_TSUSHO,ITOCHU
  - 主張：総合商社5社では、提出会社（本体）人員は連結人員の変化とM&Aに対して非弾性（年次対数変化の弾性値<0.2）であり、本体人員の長期変化は連結規模ではなく各社固有の人事方針（採用・出向定義・再雇用）で決まる。
  - 予測：FY2026〜FY2028に5社いずれかで連結が前年比+10%以上増える年、提出会社人員の変化は±3%以内; 5社の弾性値はFY2026以降を加えても0.2未満にとどまる ／ 反証条件：連結+10%以上の年に提出会社人員が±5%を超えて変化する例が2件以上出る、または弾性値が0.2以上となる社が出る場合。
- **H-TRG-G-11** v2 状態=registered 置換元=H-MARUBENI-G-03 作成=XFER-general-TRG-W2 企業=MARUBENI,SOJITZ,TOYOTA_TSUSHO
  - 主張：総合商社の社長は、単一商品部門の長としての経歴だけでなく、全社横断機能（経営企画・財務/CFO・デジタル/次世代事業・海外地域統括・海外事業会社トップ）の経験を就任前に経る。
  - 予測：丸紅・双日・豊田通商の次の社長交代で、新社長の略歴に上記の全社横断機能のいずれかが含まれる; 同一商品部門出身の社長が2代連続する例は3社とも生じない ／ 反証条件：次の社長交代のうち2社以上で、全社横断機能の経験を持たない単一部門長が社長となる場合。
  - 改訂理由：原仮説の「社長出身部門はその時点の経営課題に対応して移る」は課題の事後的な割当で任意に解釈でき反証不能。反証可能な部分（全社横断機能経由）を抽出し、双日の過去社長（2007・2012年就任、C-TRG-G-003）と豊田通商（CFAO・CDTO経由）へ広げた。丸紅2019年就任社長は電力・プラント部門長経験が中心で北中米統括を兼ねた点で境界例。
- **H-XG-02** v1 状態=registered 置換元=- 作成=XFER-general-CROSS-W4 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SANKI,KANDENKO,EXEO,MEC,KEPCO,CHUBU,JPOWER,TEPCO
  - 主張：本体（提出会社）人員の連結人員に対する弾性は業種ではなく成長経路で決まる：グループ外からの取り込み（M&A）による連結増加には本体がほぼ反応せず（弾性≈0）、本体が施工・運営を担う内部成長には0.4〜1.2で反応する。グループ内の分社では連結が保存され本体が段差で減る。総合商社・エクシオの非弾性（<0.2）は、成長の大半が子会社層・M&Aで起きることの帰結である。
  - 予測：FY2026〜FY2028に連結+10%以上のM&Aがあった年は、業種を問わず本体人員の変化が±5%以内; 総合建設・空調設備・関電工の長期弾性（境界変更を除く5年以上の窓）は0.3以上を維持; グループ内分社では連結人員の変化が±3%以内（電力・不動産以外の業種を含む） ／ 反証条件：M&A年に本体人員が+10%以上増える例が2件以上出る、または内部成長が主の企業（総合建設・関電工）で長期弾性が0.2未満となる場合。
- **H-XG-04** v1 状態=registered 置換元=- 作成=XFER-general-CROSS-W4 企業=TEPCO,CHUBU,KEPCO,JPOWER,SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU
  - 主張：自己資本比率がショック後に戻る時定数は業種に固有ではなく、ショック後の利益率（内部留保の速度）と外部資本の注入で決まる。利益が数期続けて負の規制業種では、1〜3年での回復は公的資本の注入なしには起きず、注入後の回復は利益の回復と規制上の料金改定に依存する。
  - 予測：次に電力会社で自己資本比率が3pt以上低下した場合、増資なしで3年以内に戻るのは低下後に経常利益が黒字の社に限られる; 総合商社で回復が3年を超える例は、損失が2期以上続いた場合に限られる ／ 反証条件：損失が2期以上続いたのに増資なしで3年以内に自己資本比率が戻る例、または黒字が続いたのに4年以上戻らない例が出る場合。
- **H-TOYOTA_TSUSHO-GR-01** v3 状態=registered 置換元=H-TRG-G-04 作成=TOYOTA_TSUSHO-general-W5 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU
  - 主張：総合商社の持分比率は、損失・包括損益マイナス・資産膨張・大型取得による1〜6ptのショックの後、回復期の当期利益が正（g>0）である限り1〜3年で回復する。ただし回復の経路は①利益蓄積、②その他の包括利益（為替換算・有価証券評価）、③分母（資産）の縮小の三つに分かれ、為替が円安・株価が上昇する局面ではOCIが利益蓄積を上回りうる。したがって『主に利益蓄積で回復する』は一般形ではなく、円高・株安局面の回復に限られる。
  - 予測：5社のいずれかで−1pt以上のショックが起き、その後の親会社帰属当期利益が正である場合、3年以内にショック前水準へ戻る; 回復期の持分増加を分解すると、円安局面（期中に対ドル円が10%以上円安）の回復ではOCIの寄与が利益蓄積（配当控除後）を上回り、円高局面の回復では利益蓄積が主となる; 比率の回復が持分額の回復より先行する例（資産縮小による見かけの回復）が、損失年の翌期に生じる ／ 反証条件：当期利益が正の回復期に4年以上ショック前水準へ戻らない例が出る場合、または円安局面の回復の過半でOCIの寄与が持分増加の30%未満にとどまる場合。
  - 改訂理由：K-XG-004（東京電力の回復は損失下の公的出資による）を受けた豊田通商での原点再検証（V-TOYOTA_TSUSHO-GR-004）で、時定数1〜3年は2事象（FY2011〜FY2014、FY2015〜FY2017）とも成立したが、FY2012→FY2014の自己資本増加約3,656億円のうち当期純利益は1,406億円で大半がOCIであり（C-TOYOTA_TSUSHO-GR-006）、FY2015のショック自体もOCI（約△1,623億円）主導で比率低下は資産縮小（−11.7%）で緩和された（C-TOYOTA_TSUSHO-GR-003）。回復機構を『主に利益蓄積』から三経路に分解し、g
- **H-TOYOTA_TSUSHO-GR-02** v2 状態=registered 置換元=H-TRG-G-10 作成=TOYOTA_TSUSHO-general-W5 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU
  - 主張：総合商社5社の提出会社人員は、グループ外からの取り込み（M&A・連結範囲の拡大）による連結人員の増加に対して非弾性である。判定は推定法を固定して行う：(a)連結が前年比+10%以上増えた年（境界変更年）の本体人員変化、(b)境界変更年を除いたFY2010以降の年次対数差の回帰傾き、の二つで判定し、窓端点の長期差分は人事方針のドリフト（採用・出向定義・再雇用）を含むため弾性の判定に用いない。
  - 予測：FY2026〜FY2028に5社いずれかで連結が前年比+10%以上増える年、提出会社人員の変化は±3%以内; 境界変更年を除くFY2010以降の年次対数差回帰の傾きは5社とも0.2未満にとどまる; 本体人員の±5%を超える年次変化は、連結の変化ではなく人員定義・出向・再雇用制度の変更の開示と同時に現れる ／ 反証条件：連結+10%以上の年に提出会社人員が±5%を超えて変化する例が2件以上出る場合、または境界変更年を除く年次回帰傾きが0.2以上となる社が出る場合。
  - 改訂理由：K-XG-003（長期差分では丸紅0.26・双日0.39で、反証条件の判定が推定法に依存）を受けた原点再検証（V-TOYOTA_TSUSHO-GR-003）。豊田通商は年次傾き+0.09・長期差分−0.12でどちらの推定法でも0.2未満だが、長期差分は本体のドリフト（FY2016 −4.9%、FY2024 −5.4%のように連結とほぼ無関係な段差）を弾性に混入させる。推定法を年次（境界変更年の別判定つき）に固定し、長期のドリフトは弾性と分けて扱う。
- **H-KEPCO-GR-02** v2 状態=registered 置換元=H-XG-04 作成=KEPCO-general-W5 企業=TEPCO,CHUBU,KEPCO,JPOWER,SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU
  - 主張：自己資本比率のショック後の回復時間は、業種ではなく『低下幅 ÷ 黒字期の内部留保による年間上昇速度』でおおむね決まり、外部資本の注入は分母を一時的に跳ね上げる。総資産が大きく利益率の低い規制業種では、黒字が続いても低下幅が大きいと回復（低下前水準への復帰）に4年以上を要する。
  - 予測：増資・公的資本のない回復事例では、底から低下前水準に戻るまでの年数は、低下幅を底から3年間の平均上昇速度で割った値の0.5〜2倍に入る; 低下幅が年間上昇速度の4倍を超える会社では、黒字が続いても回復に4年超を要する; 外部資本注入があった年の上昇幅は、その前後の年平均上昇速度の2倍を超える ／ 反証条件：増資のない回復事例2件以上で、実回復年数が予測値（低下幅÷初期上昇速度）の0.5〜2倍の範囲を外れる場合。
  - 改訂理由：V-KEPCO-GR-007：関電は震災後11.4pt低下し、FY2015〜FY2021に7期連続の経常黒字・FY2015〜FY2019は増資なしでも、低下前水準への復帰に底から9年（FY2023）を要した。v1の反証条件『黒字が続いたのに4年以上戻らない例』に該当（K-KEPCO-GR-001）。回復の時定数を黒字の符号ではなく低下幅と上昇速度の比で表す版へ改訂。関電の値（11.4pt÷FY2014→FY2017の平均約2.5pt/年≒4.6年、実際9年）は本改訂の適合に使っておらず、予測1の範囲内（0.5〜2倍）に入るのは境界付近である点を明記する。
- **H-MARUBENI-GR-02** v3 状態=registered 置換元=H-TRG-G-03 作成=MARUBENI-general-W5 企業=MARUBENI,ITOCHU,SUMITOMO_CORP,TOYOTA_TSUSHO,SOJITZ
  - 主張：出資の評価損益が損益変動の主経路である総合商社では、損失・大幅減益（前年比−30%以下）の初年は減損等の一過性損益の悪化が前年差を主導するが、市況低迷が2年以上続く場合の2年目以降の減益は、一過性損益が高水準のまま横ばい（前年差では中立）となり、売上総利益等の実態損益の悪化が前年差を主導しうる。損失翌年の増益は一過性の反動が主導する。燃料費等の経常費用が損益変動の主経路である業態（電力）には適用しない。
  - 予測：次に総合商社5社のいずれかで2年連続の大幅減益（各年−30%以下または損失）が起きた場合、初年は一過性の悪化額が実態の悪化額を上回り、2年目は実態の悪化額が一過性の悪化額を上回る; 損失年の翌年の増益では一過性の前年差（反動）が実態の前年差を上回る ／ 反証条件：単年の損失・大幅減益の初年において、実態損益の悪化が一過性の悪化を上回る例が過半となる場合、または2年連続減益の2年目に一過性の悪化が実態を上回る例が過半となる場合。
  - 改訂理由：K-XG-005（電力の損失は経常費用主導）を受け、適用条件（出資評価損が主経路の業態）を明記。さらに本タスクの再検証（V-MARUBENI-GR-005）で、丸紅FY2015（前年比−41%）の減益は前年差では一過性が改善（+332〜+913億円）し実態が悪化（約−672億円）していたことが判明し、v2の「損失・大幅減益年は一過性が主導」は2年連続減益の2年目に当てはまらない。水準と前年差を区別し、初年と2年目を分けて再定式化した。総合商社の他4社のW5での改訂と統括で統合すること。
- **H-MARUBENI-GR-03** v3 状態=registered 置換元=H-TRG-G-04 作成=MARUBENI-general-W5 企業=MARUBENI,ITOCHU,SUMITOMO_CORP,TOYOTA_TSUSHO,SOJITZ
  - 主張：総合商社の持分比率は、損失・包括損益マイナス・資産膨張・大型取得による1〜6ptのショックの後、ショック後の利益（包括利益）が正であれば1〜3年で回復する。回復の構成は、利益・包括利益、資本性調達（永久劣後ローン・優先株・転換社債の転換）、資産圧縮の三経路に分解して扱い、利益が正でも資本性調達が持分増加の過半を占める回復がありうる（丸紅FY2016）。損失が2期以上続く場合は、資本性調達なしの3年以内回復は起きにくい。
  - 予測：次に5社のいずれかで−1pt以上のショックが起き、翌年以降の包括利益が正であれば3年以内にショック前水準へ戻る; その回復の持分増加分解では包括利益の寄与が正で、資本性調達がある場合はその額が開示から特定できる ／ 反証条件：ショック後の包括利益が正であるのに4年以上回復しない例が出る場合、または損失が2期以上続いたのに資本性調達なしで3年以内に回復する例が出る場合。
  - 改訂理由：K-XG-004（東京電力の回復は公的出資）を受け、回復の条件をショック後の利益の符号とし（H-XG-04と整合）、さらに本タスクの再検証（V-MARUBENI-GR-004）で丸紅FY2016の回復の持分増加の約66%が永久劣後ローンの資本計上であったこと、2003年の優先株発行が2000年代初頭の再建に寄与したことが判明したため、v2の「主に利益蓄積によって」を三経路の分解へ改めた。総合商社の他4社のW5での改訂と統括で統合すること。
- **H-MARUBENI-GR-04** v2 状態=registered 置換元=H-TRG-G-10 作成=MARUBENI-general-W5 企業=MARUBENI,ITOCHU,SUMITOMO_CORP,TOYOTA_TSUSHO,SOJITZ
  - 主張：総合商社5社の提出会社（本体）人員は、年次の対数変化（境界変更年を除く連続年の対の回帰）で連結人員に非弾性（傾き<0.2）であり、連結+10%以上の年でも本体は±3%以内にとどまる。長期差分の弾性は窓に含まれる人事方針の局面（採用拡大期・抑制期）に依存するため反証判定には用いず、長期の本体水準は人事方針の局面ドリフトとして別に記述する。
  - 予測：FY2026以降を加えても5社の年次回帰の傾きは0.2未満にとどまる; FY2026〜FY2028に連結+10%以上の年があれば本体の変化は±3%以内 ／ 反証条件：10対以上の年次系列で傾きが0.2以上となる社が出る場合、または連結+10%以上の年に本体が±5%超変化する例が2件以上出る場合。
  - 改訂理由：K-XG-003（長期差分で丸紅0.26・双日0.39）を受けて推定法を年次回帰に固定した。本タスクの再検証（V-MARUBENI-GR-003）で、丸紅の長期差分0.26はFY2005〜FY2010の本体・連結同時拡大局面（ε≈1.08）を窓に含むことで生じ、FY2010→FY2025では0.09、FY2015を含む年次回帰は0.12であることを確認した。総合商社の他4社のW5での改訂と統括で統合すること。
- **H-SOJITZ-GR-01** v2 状態=registered 置換元=H-TRG-G-10 作成=SOJITZ-general-W5 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU
  - 主張：総合商社5社の提出会社（本体）人員は連結人員の年次変化に非弾性である。検定量は「境界変更（グループ内合併・分社・人員定義の変更）の年を除く年次対数変化のOLS傾き（10年以上の窓）」に固定し、連結+10%以上の年（主にM&A）は別に判定する。長期差分の弾性は、連結の趨勢的拡大と本体側の少数の段差（採用・再雇用・出向定義など人事方針）が同じ窓に重なった見かけの値として扱い、検定量としない。
  - 予測：FY2026〜FY2028を加えた各社の年次OLS傾き（境界変更年除外、10年以上の窓）は0.2未満にとどまる; 連結+10%以上の年の本体人員の変化は±3%以内; 本体人員の±5%以上の段差は連結+10%未満の年に生じる（双日ではFY2011→FY2025の本体対数増加の89%がFY2016・FY2020に集中） ／ 反証条件：固定した推定法で年次OLS傾きが0.2以上となる社が出る、連結+10%以上の年に本体が±5%を超えて変化する例が2件以上出る、または本体の5%以上の段差の過半が連結+10%以上の年に重なる場合。
  - 改訂理由：反例K-XG-003（長期差分では丸紅0.26・双日0.39で反証条件の判定が推定法に依存）への対応。双日の分解（C-SOJITZ-GR-014）で、長期差分0.39は本体の2年の段差と連結の拡大が同じ窓に重なった見かけの値で、年次の応答（−0.023、M&A年+0.3〜+0.7%）はないことを確認したため、推定法を年次OLSに固定し、段差の位置を新たな予測として追加した。他業種の弾性0.43〜1.16（H-XG-02）は本仮説の適用範囲外（総合商社5社）とする。
- **H-SOJITZ-GR-02** v3 状態=registered 置換元=H-TRG-G-04 作成=SOJITZ-general-W5 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU
  - 主張：総合商社の持分比率は、ショック後の親会社帰属利益が黒字（g>0）である限り、損失・包括損益マイナス・資産膨張・大型取得による1〜6ptのショックから主に利益蓄積により1〜3年で回復する。連続損失（g≤0）の局面では利益蓄積による回復は起きず、比率の維持・回復は優先株等の外部資本の注入と資産圧縮による（双日2003〜2005年）。
  - 予測：双日の2026年3月期の低下（31.4→29.9%）は、ショック後の親会社帰属当期利益が黒字を続ける限り、増資なしで2029年3月期末までに31%以上へ戻る; 5社で次に−1pt以上のショックが起きた場合、ショック後が黒字なら3年以内に回復し、連続損失なら外部資本の注入または資産の大幅圧縮を伴う ／ 反証条件：ショック後の利益が黒字を続けたのに4年以上回復しない例、または連続損失の下で外部資本も資産圧縮もなく3年以内に回復した例が出る場合。
  - 改訂理由：反例K-XG-004（東京電力の回復は公的出資による）に加え、双日自身の2003〜2005年（2期連続損失、2,660億円・3,600億円の優先株と資産圧縮で比率を維持、C-SOJITZ-GR-001〜003・016）が無条件形の反証条件（回復が増資・資産圧縮でしか達成されない例）に当たるため、利益の符号を条件として明示した。H-XG-04（異業種共通形）の総合商社版として位置づける。
- **H-SOJITZ-GR-03** v3 状態=registered 置換元=H-TRG-G-03 作成=SOJITZ-general-W5 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU
  - 主張：総合商社の損失・大幅減益（前年比−30%以下）年の主導経路は一様ではない。出資（持分法・FVTOCI）や権益の評価損が損益変動の主経路となる企業・年では一過性損益が主導するが、炭鉱・自動車販売等の操業資産・販売事業を連結子会社で保有し売上総利益の市況・数量感応度が高い企業・年では実態損益（売上総利益）が主導しうる（双日2021年3月期）。増益年は実態主導が多い。
  - 予測：5社の次の−30%以下の減益局面で、主導経路は社によって分かれ、5社すべてが一過性主導とはならない; 双日の次の−30%以下の減益年では、売上総利益＋販管費の悪化が明示的な一過性項目の悪化を上回る; 増益年では一過性の寄与が実態を上回る年は半数未満 ／ 反証条件：次の減益局面で双日を含む5社すべてが一過性主導となる場合、または双日の次の大幅減益年が明示的一過性項目の悪化で主導される場合。
  - 改訂理由：反例K-XG-005（電力の損失は経常費用主導）で業態の適用条件の明記を求められた。双日の2021年3月期（−56%）を連結純損益計算書で分解すると、明示的一過性項目の悪化△111億円に対し実態（売上総利益＋販管費）△202億円で、総合商社内でも一過性主導は成立しない年がある（C-SOJITZ-GR-009）。非対称性を「出資評価損が主経路の企業・年」に限定し、保有形態を説明変数として追加した。

## 検証（54）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|
| V-TRG-G-007 | H-MARUBENI-G-03 | inconclusive | False | 2008-2025 | XFER-general-TRG-W2 (opus/high) | 原仮説の反証可能性を点検し、双日・豊田通商の社長経歴と比較。 | 「経営課題に対応して出身部門が移る」は課題を事後に割り当てられるため反証不能。反証条件（4代中3代が同一部門）は満たされず「特定部門の定着なし」は記述として成立するが、n=4で偶然と区別できない。 |  |
| V-TRG-G-009 | H-TOYOTA_TSUSHO-G-01 | contradicts | True | FY2022-FY2025 | XFER-general-TRG-W2 (opus/high) | 未使用データ（トヨタの2024年度生産実績、独立報道）と豊田通商のFY2023→FY2024比率変化を照合。 | トヨタのグローバル生産は2024年度に−2.9%（4年ぶり減少）だったが、比率は17.4%→18.6%に上昇し、予測「台数が減る年には比率が低下」に反する。FY2025はトヨタグループ向け収益が約+21%（比率×連結収益）で非トヨタ収益（+10%）を上回った。 | K-TRG-G-02 |
| V-TRG-G-010 | H-TOYOTA_TSUSHO-G-02 | mixed | True | FY2010-FY2025 | XFER-general-TRG-W2 (opus/high) | FY2010〜FY2025の単体・連結従業員（学習期以前を含む）を年次で照合し、取得年の単体変化と人員定義を確認（RUN-TRG-G-01）。 | 連結+10%以上の年（FY2012 CFAO、FY2019）の単体変化は+0.5%・+0.3%で反証条件（取得年に単体+5%以上）は不成立。単体は2,745→2,466人（−10.2%）。ただし単体は社外出向者を除く就業人員であり、減少が出向増による定義上のものか判別できない。連結が増えたFY2011に単体は+3.8%で「横ばい」の境界。減損頻度・RA/RBの予測は未検証。 |  |
| V-TRG-G-011 | H-TOYOTA_TSUSHO-G-03 | inconclusive | False | 2015-2026 | XFER-general-TRG-W2 (opus/high) | 2015年と2026年の役員構成の2時点比較（既存主張）を点検。 | 会長のトヨタ出身、旧トーメン出身者の企画・CFO・監査への偏り、社長のC職・海外子会社経由は2時点で整合。ただし形成に用いた資料と同一で、前向き予測（次の2回の社長交代）は未到来。 |  |
| V-TRG-G-012 | H-TOYOTA_TSUSHO-G-04 | contradicts | True | 2005-2026 | XFER-general-TRG-W2 (opus/high) | 取得イベント（2006年トーメン、2012年CFAO、2025年Radius）前後の連結人員・持分比率と、株価の他社比較（RUN-CORE-MARKET-001の年末値）で競合仮説を点検。 | 連結人員の階段状増加（CFAO年+42.8%）は連結範囲の機械的帰結。トーメン合併後の2005→2008年株価−70%は5社共通の下落（−45〜−79%）で取得固有の下落とは言えない。CFAO後2012→2015年は+32%で5社中位。ビジョン更新の時期は任意解釈が可能で反証条件にならない。 | K-TRG-G-10 |
| V-XG-001 | H-TRG-G-10 | mixed | False | FY2004〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 推定法の感度：RUN-TRG-G-01と同じ5社パネルで、年次回帰の弾性に加え、境界変更を含まない最長窓の長期差分弾性を計算（RUN-XG-01 [A][B]）。 | 年次回帰の傾きは−0.02〜+0.12で登録版の予測（<0.2）と一致し、連結+10%超の年の本体変化は±3%以内。一方、長期差分では丸紅0.26、双日0.39と0.2を超え、伊藤忠0.03、住友商事0.16、豊田通商−0.12。本体人員の長期の伸び（双日+21%）は連結の伸びと一部同方向で、反証条件の判定が推定法に依存する。 | K-XG-003 |
| V-XG-002 | H-TRG-G-10 | contradicts | True | FY2007〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：総合建設5社・空調設備2社・電気通信工事2社・三菱地所・MISIの有報人員（他クラスタの入力と台帳の数値）で、境界変更を含まない窓の長期弾性とM&A年の反応を計算（RUN-XG-01）。 | 非弾性（<0.2）が成り立ったのはエクシオ（0.07、年次0.11）のみ。総合建設0.43〜0.74、空調設備0.56・0.58、関電工1.03（年次0.68）、三菱地所1.16、MISI（2022→2026年4月）約1.8。ただしM&A年（エクシオFY2018、高砂FY2025）は本体の反応がほぼゼロ（0.03・0.20）で、非弾性は業種ではなく成長経路（M&A・子会社層）の性質とみられる（H-XG-02）。 | K-XG-003 |
| V-XG-011 | H-TRG-G-04 | mixed | True | FY2010〜FY2015 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：電力の自己資本比率ショック（東京電力FY2011、中部電力FY2013）と回復を、新規取得の東京電力第91期有報（S-XG-002）と台帳値で検定（RUN-XG-03 [B]）。 | 中部電力は−2.6ptのショックから2年で利益により回復し、時定数1〜3年と整合。東京電力は5.1%から2年でFY2010水準（10.5%）に戻ったが、FY2012の回復は当期純損失△6,853億円の下での機構の1兆円出資によるもので、仮説の反証条件（回復が増資でしか達成されない例）に当たる型。時定数は業種でなく利益の符号と外部資本で決まる（H-XG-04）。 | K-XG-004 |
| V-XG-012 | H-TRG-G-03 | contradicts | True | FY2011〜FY2022 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：電力の損失・大幅減益年（FY2011〜FY2014、FY2021〜FY2022）と回復年（FY2015）の主因を、PWR-W2の記録とRUN-PWR-G-01で点検。 | 電力の損失・回復は燃料費・期ずれ・調整力費用という経常費用の変化で生じ（関電FY2015の回復は経常費用−5,131億円、順位相関−0.56〜−0.65）、一過性損益が主導していない。損失年の一過性主導という非対称性は電力に転用できない。 | K-XG-005 |
| V-XG-013 | H-TRG-G-05 | mixed | True | FY2011〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：外部ショック期の損失の同期性を、電力（燃料・原子力停止）と総合建設（資材・労務費）で点検。 | 電力ではFY2011〜FY2012に東電・関電・中部が同時に経常損失（外部ショックへの同期）で同期性は成立。総合建設のトラフはFY2021〜FY2024に分散（大林FY2021、竹中FY2022、清水・大成FY2023、鹿島FY2024）し、同じコスト局面でも時期は社で1〜3年ずれた。同期性は外部ショックの種類（価格の即時転嫁か固定価格の消化か）で変わる。 |  |
| V-XG-017 | H-EIC-G-010 | inconclusive | True | 2015〜2026 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：顧客・取引先出身の経営人材の有無と持分関係を、空調設備（三機の三井物産出身社長）、総合商社（豊田通商のトヨタ出身会長）、不動産・設計（三菱地所設計）で点検。 | 三機の社長は三井物産出身だが、三井物産は大株主上位になく（旧三井生命は2019年に大樹生命へ商号変更、C-XG-011）、三井物産が三機の主要顧客かは未確認で、「取引依存」を判定できない。豊田通商はトヨタとの持分と取引の両方があり識別できない。三菱地所設計は親会社の完全子会社で持分経路。いずれも持分と取引を分離できず判定不能。 |  |
| V-XG-022 | H-TRG-G-11 | supports | True | 2005〜2026 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：社長が就任前に全社横断機能（経営企画・財務・デジタル・海外統括）を経るかを、三菱地所（RED）と三機（HVC）の社長経歴で点検。 | 三菱地所の歴代社長は海外事業部門担当（木村）、経理・総務・経営企画（杉山）、ロックフェラーグループ社（中島）と全社横断・海外統括の経歴を持つ。三機の2026年社長は三井物産出身で当社のデジタル改革推進副本部長を経た。少数事例で予測と整合。 |  |
| V-XG-024 | H-TRS-G-07 | mixed | True | FY2014〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：低レバレッジ化（ネットDERの過去水準・目標未満への低下）が総合商社にも生じたかを、伊藤忠のネットDER・株主資本系列（台帳値、TRS-W2は未使用）で点検。 | 伊藤忠のネットDERはFY2020 0.78→FY2021 0.54→FY2025 0.46と低下し、豊田通商もFY2025 0.3で、低レバレッジ化は専門・中堅商社に固有ではない。ただし伊藤忠の低下は株主資本の倍増（FY2020→FY2025）による分母側が主で、運転資本の放出と投資の抑制という兼松・MISIの機構は本タスクのデータでは確認できない（伊藤忠の投資実行の系列は未作成）。 |  |
| V-TOYOTA_TSUSHO-GR-001 | H-TOYOTA_TSUSHO-G-01 | contradicts | True | FY2023-FY2025 | TOYOTA_TSUSHO-general-W5 (opus/high) | origin re-validation after counterexample K-TRG-G-02：原仮説の台数連動の予測を、FY2024（反例年）とFY2025（反例登録後の新規年、トヨタ世界生産+2.2%）で再点検し、グループ向け収益の伸びと台数の伸びの大きさを比較。 | 反例K-TRG-G-02（FY2024：生産−2.9%で比率+1.2pt）は原資料で確認でき、原予測『台数が減る年には比率が低下』は反証されたまま。FY2025は生産+2.2%・比率+1.4ptで符号は一致したが、グループ向け収益は約+20.6%で台数の伸びの約9倍であり、台数で上昇を説明する原仮説の機構は支持されない。『依存の再強化』という記述部分は2年続けて成立。改訂版H-TRG-G-08（台数非連動）で足り、追加の改訂は不要。 | K-TRG-G-02 |
| V-TOYOTA_TSUSHO-GR-002 | H-TOYOTA_TSUSHO-G-04 | contradicts | True | 2005-2017 | TOYOTA_TSUSHO-general-W5 (opus/high) | origin re-validation after counterexample K-TRG-G-10：株価下落の他社共通性（C-TRG-G-023）を確認し、加えて損失年（FY2015）の損失がどの本部で生じたかを新規取得の決算短信（IFRS組替値）で点検し、大型取得（トーメン・CFAO）との対 | 2005→2008年の株価下落−70%は5社共通（−45〜−79%）で反例は維持される。FY2015の損失は機械・エネルギー・プラントプロジェクト本部の減損（59,868百万円）と繰延税金資産の見直しで生じ、CFAOを含む自動車本部は同年も黒字（23,747百万円）であり、『大型取得の後に利益の下落局面が来る』という対応は観測されない。棄却（H-TRG-G-09）を維持する。 | K-TRG-G-10 |
| V-TOYOTA_TSUSHO-GR-003 | H-TRG-G-10 | mixed | False | FY2010-FY2025 | TOYOTA_TSUSHO-general-W5 (opus/high) | origin re-validation after counterexample K-XG-003：豊田通商のFY2010〜FY2025パネル（RUN-TRG-G-01入力）で、年次対数差の回帰（境界変更年を含む／除く）、境界変更年の本体反応、長期差分を並べ、推定法による判定の違いと本体の非M&A | 豊田通商では年次傾き+0.09、長期差分−0.12で、どちらの推定法でも0.2未満。境界変更年（FY2012連結+42.8%・本体+0.5%、FY2019 +12.8%・+0.3%）の本体反応は±1%未満で、Radius取得のFY2025（連結+8.4%）も本体−0.04%。一方、本体の±5%前後の段差は非M&A年（FY2016 −4.9%、FY2024 −5.4%、いずれも連結−1%未満）に生じ、長期差分はこのドリフトを弾性に混入させる。豊田通商単独では支持だが、クラスタの反証条件が推定法に依存する問題（K-XG-003）は解消していないため、推定法を固定した改訂版H-TOYOTA_TSUS | K-XG-003 |
| V-TOYOTA_TSUSHO-GR-004 | H-TRG-G-04 | mixed | True | FY2010-FY2017 | TOYOTA_TSUSHO-general-W5 (opus/high) | origin re-validation after counterexample K-XG-004：豊田通商の二つのショック（日本基準FY2011〜FY2012、IFRS FY2015）について、回復年数と持分増減の分解（当期利益・OCI・資産合計）を、作成者が使っていないIFRS移行日・組替値（ | 時定数：FY2011〜FY2012の低下（24.44→21.16%）はFY2014に24.83%で回復（3期）、IFRSのFY2015ショック（移行日25.06→23.35%、−1.71pt）はFY2016に24.94%、FY2017に27.26%で2期以内に回復し、いずれも回復期の当期利益は正（K-XG-004の条件g>0を満たす）。機構：FY2012→FY2014の自己資本増加約3,656億円に対し当期純利益は1,406億円で、増加の大半はOCI（約3,343億円）だった。FY2015はショック自体がOCI（約△1,623億円）主導で、資産合計−11.7%が比率低下を緩和し、FY2016の | K-XG-004 |
| V-TOYOTA_TSUSHO-GR-005 | H-TRG-G-03 | supports | True | FY2014-FY2016 | TOYOTA_TSUSHO-general-W5 (opus/high) | origin re-validation after counterexample K-XG-005：豊田通商の唯一の損失年FY2015（IFRS組替値）と回復年FY2016の損益を、売上総利益（実態側）と減損・税金（一過性側）に分けて点検（新規取得の決算短信・決算概要）。適用条件（出資・資産の評価 | FY2015の損失は固定資産減損71,993百万円と税引前利益を上回る法人所得税費用77,552百万円（繰延税金資産の見直しを含む）で生じ、売上総利益（612,539百万円）は翌期より大きかった。損失年は一過性主導で、豊田通商は電力型（経常費用主導）ではなく仮説の適用範囲内にある。回復年FY2016は売上総利益が417億円減る中で減損・税金の正常化により増益しており、損失年の直後の反動増益も一過性主導となる点は、『増益年は実態主導』の集計で反動年を別扱いにする必要を示す（n=1のため改訂はしない）。仮説は総合商社に範囲を限定しており、K-XG-005の適用条件は既に満たされている。 | K-XG-005 |
| V-TOYOTA_TSUSHO-GR-006 | H-TRG-G-08 | supports | True | FY2023-FY2025 | TOYOTA_TSUSHO-general-W5 (opus/high) | 事前登録予測の部分検証：予測期間（FY2026〜FY2027）は未到来のため、作成者が使っていないFY2025（2025年度トヨタ世界生産+2.2%、独立報道）で、比率の変化の符号と、グループ向け収益の伸びの大きさを点検。 | FY2025は生産+2.2%・比率+1.4ptで符号は一致したが、グループ向け収益の伸び（約+20.6%）は台数の約9倍、FY2024も生産−2.9%の下でグループ向け収益+8.2%で、2年続けて台数では説明できない伸びとなった。主張（台数に連動しない）と整合する。比率の変化は2pt未満のため第2予測（2pt以上の年の開示）は発動しない。前向き予測（FY2026・FY2027の符号）は未検証のまま。 |  |
| V-TOYOTA_TSUSHO-GR-007 | H-XG-02 | supports | False | FY2010-FY2025 | TOYOTA_TSUSHO-general-W5 (opus/high) | 事前登録予測の当社データでの点検：豊田通商FY2010〜FY2025の境界変更年（M&A）と内部成長年（連結+1〜5%の年）の本体反応を比較（RUN-TRG-G-01入力パネル）。 | M&A年（FY2012 CFAO：連結+42.8%・本体+0.5%、FY2019：+12.8%・+0.3%）の本体変化は±5%以内で予測と整合。Radius取得年FY2025（+8.4%）も本体−0.04%。連結が内部成長で+1〜4%増えたFY2021〜FY2023は本体が−0.7〜−1.6%で、成長が子会社層で起きる商社型の帰結という主張と整合する。グループ内分社の予測は当社に該当事例がない。 |  |
| V-TOYOTA_TSUSHO-GR-008 | H-XG-04 | mixed | True | FY2010-FY2017 | TOYOTA_TSUSHO-general-W5 (opus/high) | 事前登録予測の当社データでの点検：豊田通商の持分比率ショック（日本基準FY2011〜FY2012、IFRS FY2015）について、ショック後の利益の符号、外部資本の有無、回復年数、持分増減の分解を、新規取得のIFRS移行日・組替値を加えて確認。 | 予測『総合商社で回復が3年を超える例は損失が2期以上続いた場合に限られる』に反する例はない（FY2015の損失は1期のみ、回復2期以内、増資なし。FY2011の低下は黒字下で3期後に回復、境界例）。ただし回復の速度は利益率だけでなくOCI（為替換算・有価証券評価）に大きく依存し（FY2012→FY2014の自己資本増加の大半がOCI）、FY2015のショックもOCI主導だった。仮説の変数（利益の符号・外部資本）にOCIと分母（資産）の経路が欠けており、時定数の予測は支持、機構の記述は不完全。反例候補K-TOYOTA_TSUSHO-GR-01として作成元へ返却する。 |  |
| V-TOYOTA_TSUSHO-GR-009 | H-TOYOTA_TSUSHO-G-02 | mixed | True | FY2015-FY2025 | TOYOTA_TSUSHO-general-W5 (opus/high) | 第2予測（資産集約本部の単年減損が利益のぶれを拡大）を、作成者が使っていないFY2015・FY2016のセグメント別減損と当期損益（新規取得の決算短信）とFY2025のグリーンインフラで点検。 | FY2015は機械・エネルギー・プラントプロジェクト本部の減損59,868百万円で同本部が△48,252百万円となり、翌期+15,939百万円へ約642億円振れた。FY2025はグリーンインフラの減損12,425百万円で同本部利益が36,597→17,928百万円に半減した。一方FY2016は食料・生活産業（減損15,932百万円、当期△7,726百万円）でも振れが生じ、資産集約本部だけに減損が集中するわけではない。第2予測は部分的に支持、RA/RBの取得翌期上昇（第3予測）は系列未取得で未検証。 |  |
| V-KEPCO-GR-007 | H-XG-04 | contradicts | True | FY2009〜FY2025 | KEPCO-general-W5 (opus/high) | 事前登録の反証条件（黒字が続いたのに4年以上戻らない例）を、作成者（XFER-general-CROSS-W4）が未使用の関電の連結自己資本比率FY2009〜FY2019（FY2013・FY2014・FY2019有報）と経常損益系列で検定。 | 関電は震災後に24.8%→13.4%（−11.4pt）と低下し、FY2015〜FY2021は7期連続の経常黒字、FY2015〜FY2019は資本金不変（増資なし）であったが、震災前水準への復帰はFY2023で、底から9年、黒字転換から8年を要した。v1の反証条件『黒字が続いたのに4年以上戻らない例』に該当する。損失が続いた間（FY2011〜FY2014）に3年以内の回復が無かった点は予測と整合するが、黒字の符号だけでは回復時間を説明できない。低下幅（11.4pt）と年間上昇速度（FY2014→FY2019で約1.5pt/年）の比が回復時間を規定するとみる改訂版H-KEPCO-GR-02を登録し |  |
| V-KEPCO-GR-008 | H-XG-02 | inconclusive | True | FY2010〜FY2025 | KEPCO-general-W5 (opus/high) | 関電の連結・提出会社人員の長期系列（FY2010〜FY2025）で、境界変更年（2020年送配電分社）と非境界期間の弾性（Δln提出会社／Δln連結）を算出し、事前登録予測の適用可能性を点検。 | 関電の分社年（FY2019→FY2020）は連結+0.3%・提出会社−52%で予測3と整合（既使用データ）。非境界期間の弾性はFY2010→FY2014 0.50（連結+3.5%、提出会社+1.7%）、FY2015→FY2019 2.44（連結-3.7%、提出会社-8.9%）、FY2020→FY2025 -2.98（連結+1.7%、提出会社-4.9%）で、窓によって符号・大きさが大きく変わる。人員の変化幅が小さく（±5%前後）、比が不安定である。関電の連結人員の増分は情報通信・不動産など子会社層で生じており（C-KEPCO-G-045）、『成長が子会社層で起きる場合は本体の弾性が小さい』という |  |
| V-ITOCHU-GR-003 | H-TRG-G-10 | mixed | False | FY2004〜FY2025 | ITOCHU-general-W5 (opus/high) | origin re-validation after counterexample K-XG-003：伊藤忠について、年次回帰と長期差分の両推定法で本体人員の弾性を確認し、M&A年と内部成長年を分けて点検（RUN-TRG-G-01・RUN-XG-01の出力と、FY2011有報の人員増加理由の注記）。 | 伊藤忠は年次回帰の傾き0.03、長期差分（FY2004→FY2025）0.03で、推定法によらず0.2未満である。連結+10%超の6年（FY2008・2009・2011・2012・2013・2018）の本体変化は−1.1〜+2.0%で、FY2011（Kwik-Fit子会社化等で連結人員が増加）、FY2018（ファミリーマートの連結子会社化）もM&A型の増加であった。K-XG-003が指摘した推定法依存は丸紅・双日の長期差分で生じるもので、伊藤忠の成分は頑健。5社一般形としての反証条件の推定法固定はクラスタ側の課題として残り、伊藤忠の記述にはH-XG-02（成長経路による説明）を併記する。伊藤忠 | K-XG-003 |
| V-ITOCHU-GR-004 | H-TRG-G-04 | supports | False | FY2007〜FY2021 | ITOCHU-general-W5 (opus/high) | origin re-validation after counterexample K-XG-004：伊藤忠の持分比率ショック（同一会計基準内−1pt以上）について、回復期の利益の符号と資本取引の有無を、RUN-TRG-G-02の出力と2015年版AR10カ年データ（包括損益）で分解。 | 伊藤忠のショック4件（FY2008：18.46→16.36%、FY2015：28.42→27.30%、FY2018：30.81→29.08%、FY2019：29.08→27.44%）はいずれも当期純利益が黒字の年に生じ、回復期（FY2009、FY2016、FY2020〜FY2021）も純利益は1,289億〜8,203億円の黒字で、FY2009は包括損益が2,706億円のプラスに転じた。回復年数は1〜3年で仮説の時定数と整合する。東京電力型（損失継続下の公的資本注入）の条件は伊藤忠の観測期間には現れない。K-XG-004の求める条件（ショック後の利益の符号g>0）は伊藤忠の全事例で満たされており | K-XG-004 |
| V-ITOCHU-GR-005 | H-TRG-G-03 | inconclusive | True | FY2005〜FY2025 | ITOCHU-general-W5 (opus/high) | origin re-validation after counterexample K-XG-005：伊藤忠の減益年（前年比−20%前後以上）について、一過性損益（会社定義）または会社定義の実態利益との差で、損益変動の主経路が出資・資産の評価損益か経常的な損益かを点検。 | 伊藤忠ではFY2005〜FY2025に前年比−30%以下の減益年がなく、仮説の対象事象は観測されない（最大はFY2008の−23.9%、FY2009の−22.1%、FY2015の−20.0%、FY2020の−19.9%）。方向としては、FY2008は実態利益が3,337→3,393億円と増える中で純利益が減っており非経常要因主導、FY2020・FY2022は一過性損益主導（C-TRG-G-020）であった一方、FY2009は実態利益が3,393→1,956億円と減る経常要因主導の減益で、減益の経路は混在する。電力型（経常費用主導）の反例は伊藤忠でもFY2009に弱い形で現れる。仮説の適用条件（ | K-XG-005 |
| V-ITOCHU-GR-008 | H-XG-02 | supports | False | FY2004〜FY2025 | ITOCHU-general-W5 (opus/high) | 伊藤忠について、連結人員の増加年をM&A型（子会社化の注記がある年）とそれ以外に分け、本体人員の反応を点検。予測（FY2026〜FY2028のM&A年に本体±5%以内）は未到来のため、過去のM&A年での整合を確認。 | 子会社化が注記・沿革で確認できる年（FY2011：Kwik-Fit等、連結+12.8%・本体−1.1%、FY2018：ユニー・ファミリーマートHD株式取得、連結+17.3%・本体0.0%）では本体人員はほぼ動かず、H-XG-02の『グループ外取込みには本体が反応しない』と整合する。伊藤忠の長期弾性0.03は、成長の大半が子会社層・M&Aで起きたことと矛盾しない。ただし伊藤忠には本体主導の内部成長年を識別できる系列がなく、仮説の対照部分（内部成長には0.4〜1.2で反応）は伊藤忠では検定できない。 |  |
| V-ITOCHU-GR-009 | H-XG-04 | supports | True | FY2005〜FY2025 | ITOCHU-general-W5 (opus/high) | 総合商社部分の予測（回復が3年を超える例は損失が2期以上続いた場合に限られる）と反証条件（黒字が続いたのに4年以上戻らない例）を、伊藤忠の持分比率系列（2015年版AR10カ年の2005〜2014年度と有報のFY2015〜FY2025）で点検。 | 伊藤忠のFY2005〜FY2025の持分比率ショックはFY2008、FY2015、FY2018〜FY2019で、いずれも黒字が続く中で1〜3年で回復し、4年以上戻らない例はない。反証条件は成立しない。ただし伊藤忠には同期間に2期以上の連続損失がなく、仮説の判別部分（連続損失時に3年超となる）を検定する事象は存在しない。FY2018ショックからFY2021の回復までの3年は時定数の上限に当たる。 |  |
| V-JPOWER-GR-006 | H-XG-02 | inconclusive | True | FY2010〜FY2025 | JPOWER-general-W5 (opus/high) | J-POWERへの適用検定：境界変更を含まない窓・分社後の窓・GENEX取得年（FY2024）の連結と提出会社人員の変化を比較し、提出会社の就業＋出向人員等も確認（RUN-JPOWER-GR-01 D）。 | GENEX取得年（FY2023→FY2024）は連結+0.6%で「連結+10%以上のM&A年」の条件に該当せず予測1は検定不能。J-POWERは連結人員がFY2013〜FY2025に7,078〜7,285人とほぼ一定で内部成長がなく、弾性（本体/連結）は分母がほぼゼロで定義できない。境界変更を含まないFY2014→FY2019は連結−0.3%・提出会社+3.5%、分社後FY2020→FY2025は連結+0.6%・提出会社+15.8%で、提出会社の変化は連結の成長ではなく出向との区分移動（在籍合計2,994〜3,154人）で生じている。反証条件には該当しないが、H-XG-02の変数（内部成長／M |  |
| V-JPOWER-GR-007 | H-XG-04 | inconclusive | True | FY2010〜FY2025 | JPOWER-general-W5 (opus/high) | J-POWERへの適用検定：FY2010〜FY2025の連結自己資本比率の前年差を全年度で確認し、予測1の条件（3pt以上の低下）の有無を判定（RUN-JPOWER-GR-01 F）。 | J-POWERの連結自己資本比率は16年間で最大低下が−0.9pt（FY2018）で、3pt以上の低下は一度もなく予測1の条件が発生していない。経常利益は全年度黒字（FY2011の36,619百万円が最小）で、比率は利益蓄積とFY2014の増資（+4.3pt）で上昇した。仮説と矛盾する観測はないが、検定に必要なショックがないため判定不能。 |  |
| V-MARUBENI-GR-003 | H-TRG-G-10 | mixed | True | FY2005〜FY2025 | MARUBENI-general-W5 (opus/high) | origin re-validation after counterexample K-XG-003：長期差分で丸紅0.26となった点を、FY2015の追加（W2未使用）と局面別の長期差分で再計算（RUN-MARUBENI-GR-01 [A][B]）。 | 丸紅の長期差分0.26はFY2005→FY2010（ε=1.08）の同時拡大局面を窓に含むことで生じ、FY2010→FY2025は0.09、FY2015→FY2025は−0.18。年次回帰はFY2015を含めて0.12（除外時0.14）で登録版予測（<0.2）と整合。反証条件の判定が推定法・窓に依存するというK-XG-003の指摘は丸紅で再現され、推定法を年次回帰に固定する改訂（H-MARUBENI-GR-04、v2）を登録した。 | K-XG-003 |
| V-MARUBENI-GR-004 | H-TRG-G-04 | mixed | True | FY2001〜FY2025 | MARUBENI-general-W5 (opus/high) | origin re-validation after counterexample K-XG-004：東京電力の公的出資による回復の反例を受け、丸紅の持分比率ショック2件（FY2015、FY2019）と2000年代初頭の再建を、持分増加の構成（包括利益・資本性調達・資産圧縮）で分解（RUN-MARU | 回復年数はFY2015ショックが1年、FY2019ショックが3年で予測（1〜3年）と整合。FY2019後の回復は包括利益によるもので外部資本の注入はない（劣後ローンはむしろ負債へ置換）。一方、FY2016の回復では持分増加366,671百万円の約66%が2016年8月の永久劣後ローン（その他資本性金融商品243,589百万円）で、「主に利益蓄積によって回復」は成立しない（ただし劣後ローンを除いても比率は20.9〜21.6%でショック前を上回る）。2003年の優先株755億円も再建期の資本の約34%を占めた。回復の条件は利益の符号、構成は三経路の分解として扱う改訂（H-MARUBENI-GR-0 | K-XG-004 |
| V-MARUBENI-GR-005 | H-TRG-G-03 | mixed | True | FY2013〜FY2020 | MARUBENI-general-W5 (opus/high) | origin re-validation after counterexample K-XG-005：電力で損失が経常費用主導だった反例を受け、適用条件（出資評価損が主経路の業態）を確認するとともに、丸紅の損失・大幅減益年3件（FY2014、FY2015、FY2019）を前年差で再分類（RUN-MA | 電力（K-XG-005）は仮説の適用範囲外として扱うのが妥当（H-TRG-G-03は総合商社に限定済み）。丸紅内ではFY2014（減損・のれん減損）とFY2019（エネルギー・穀物等の減損）は一過性主導で整合するが、FY2015（−41%）は前年差で一過性が改善し実態が悪化しており、v2の予測「−30%以下の年は一過性の悪化が実態を上回る」に反する。3件中1件の反例で反証条件（過半）には達しないが、2年連続減益の2年目という系統的な型と解される。初年と2年目、水準と前年差を区別する改訂（H-MARUBENI-GR-02、v3）を登録し、反例 K-MARUBENI-GR-01 を他の総合商社へ返 | K-XG-005 |
| V-MARUBENI-GR-006 | H-XG-02 | mixed | True | FY2005〜FY2025 | MARUBENI-general-W5 (opus/high) | pending validation（作成者XFER-general-CROSS-W4以外による独立検証）：丸紅の作成者未使用データ（FY2005→FY2010の局面、FY2015、M&A年FY2013）で「本体人員の弾性は成長経路で決まり、総合商社の非弾性はM&A・子会社層成長の帰結」を点検（RU | 予測1に対応するM&A年（FY2013、Gavilon取得期、連結+17.4%）の本体変化は+3.0%で±5%以内（ただしこの点は作成者も使用）。一方、FY2005→FY2010には総合商社の丸紅で本体と連結がほぼ同率で拡大（ε≈1.08）しており、商社の非弾性は全期間の性質ではない。この局面の連結増の内訳（M&Aか内部成長か）は未取得のため、成長経路による説明が成り立つかは判定できず、人事方針（採用拡大）による説明（H-TRG-G-10の水準ドリフト）とも区別できない。 |  |
| V-MARUBENI-GR-007 | H-XG-04 | supports | True | FY2001〜FY2025 | MARUBENI-general-W5 (opus/high) | pending validation（作成者XFER-general-CROSS-W4以外による独立検証）：丸紅の持分比率ショック（FY2015、FY2019）と2000年代初頭の再建を、ショック後の利益の符号と外部資本の有無で点検（作成者未使用の2016年永久劣後ローン、2003年優先株、FY20 | FY2019（損失1期）後は利益が正に戻り、外部資本なしに3年で回復した。FY2015（損失なし・包括損益マイナス）は1年で回復し、資本性調達（劣後ローン）が持分増加の過半を占めたが、それを除いても回復は達成されている。FY2001（損失）後の再建は優先株・転換社債の転換を伴い、純資産増加の約34%を占めた。予測「総合商社で回復が3年を超えるのは損失が2期以上続いた場合に限る」への反例はなく、反証条件（損失2期以上で増資なし3年以内回復、黒字で4年以上未回復）にも該当しない。時定数が利益の符号と外部資本で決まるという主張と整合する。 |  |
| V-SUMITOMO_CORP-GR-003 | H-TRG-G-10 | supports | True | FY2003-FY2025 | SUMITOMO_CORP-general-W5 (opus/high) | origin re-validation after counterexample K-XG-003：推定法（年次回帰・長期差分）と窓を変え、RUN-XG-01で未使用のFY2003〜FY2007（連結が約2倍化した期間）とFY2011〜FY2013を加えて住友商事の本体弾性を再計算（RUN-SUM | 住友商事では推定法に依存せず非弾性が成立：年次回帰の傾き+0.014（20組）、長期差分0.03（FY2003→FY2007）、0.06（FY2003→FY2025）、0.16（FY2007→FY2025）で、いずれも0.2未満。連結+10%超の5年の本体変化は−0.9〜+1.7%、連結−10%超の2年も±1%以内。K-XG-003が指摘した推定法による揺れは丸紅・双日の問題で、住友商事には当たらない。ただし短い窓（FY2011→FY2025）では連結の変化が小さく弾性は−0.36と不安定になるため、反証条件の判定は連結の対数変化が0.1以上の窓に限るべきである。非弾性が商社の成長経路（子会社 | K-XG-003 |
| V-SUMITOMO_CORP-GR-004 | H-TRG-G-04 | mixed | True | FY2003-FY2025 | SUMITOMO_CORP-general-W5 (opus/high) | origin re-validation after counterexample K-XG-004：住友商事の比率ショック3件・持分額ショック3件（FY2006・FY2008・FY2015・FY2019・FY2025）について、ショック後の当期利益の符号、外部資本の有無、回復の経路（持分額か総資産 | 時定数は支持：回復済みの比率ショック2件は1年（FY2006）と3年（FY2019）、持分額ショック3件は1年（FY2008）、2年（FY2015）、2年（FY2019）で、いずれも増資なし。FY2019ショックの回復はFY2020の当期損失（△1,531億円）の後、黒字転換したFY2021から進み、g>0を条件とするK-XG-004の読み替えと整合。一方、機構「主に利益蓄積で回復」は比率については不成立の回がある：FY2006→FY2007の比率回復の91%は総資産の縮小、FY2015の比率上昇は持分額が9.2%減る中での総資産の縮小によるもので、FY2021〜FY2022の持分額の回復も包 | K-XG-004 |
| V-SUMITOMO_CORP-GR-005 | H-TRG-G-03 | mixed | True | FY2013-FY2023 | SUMITOMO_CORP-general-W5 (opus/high) | origin re-validation after counterexample K-XG-005：住友商事の大幅減益・損失年（FY2014、FY2020、FY2023）について、有報の減損記述・セグメント注記と報道を使い、判明分の一過性悪化額が減益額に占める割合を計算（RUN-SUMITOMO_ | FY2014（資源価格下落期）は判明分の一過性が減益額の約102%、FY2023（アンバトビー等の一過性約1,500億円）は約84%で、非対称性は成立。FY2020（コロナ期）は注記記載分で約49%にとどまり、会社自身がEPC案件の追加コスト・豪州石炭の価格下落・コロナ影響を併記しており、判明分だけでは一過性主導と判定できない（基礎収益も△2,182億円だが持分法の減損を含む会社定義）。K-XG-005の「出資の評価損が主経路の業態に限る」という適用条件は住友商事では成立するが、外乱の型（資源価格下落・個別案件 vs 需要ショック）で一過性の支配度が変わる。FY2019（−47%）の内訳は未取 | K-XG-005 |
| V-SUMITOMO_CORP-GR-007 | H-XG-02 | supports | True | FY2003-FY2025 | SUMITOMO_CORP-general-W5 (opus/high) | 未検証仮説の検証（住友商事データ）：作成者（XFER-general-CROSS-W4）のRUN-XG-01で未使用のFY2003〜FY2007（連結が約2倍化）とFY2015・FY2018（連結−10%超）の本体反応を確認（RUN-SUMITOMO_CORP-GR-01 [B]）。 | 子会社層での成長・縮小に本体はほぼ反応しない：連結+10%超の5年（FY2004〜FY2007、FY2019）の本体変化は−0.9〜+1.7%、連結−10%超の2年（FY2015・FY2018）は−0.1%と+0.7%。長期弾性は0.03〜0.16。仮説の「グループ外からの取り込み（M&A）には本体が反応しない」側は住友商事で支持。ただし住友商事の連結増加がM&Aか子会社の内部成長かは分解できておらず、「本体が施工・運営を担う内部成長には0.4〜1.2」の側は住友商事では検定対象がない。 |  |
| V-SUMITOMO_CORP-GR-008 | H-XG-04 | supports | True | FY2003-FY2025 | SUMITOMO_CORP-general-W5 (opus/high) | 未検証仮説の検証（住友商事データ）：住友商事の持分比率・持分額ショック5件で、ショック後の利益の符号、損失の連続期数、外部資本の有無と回復年数を照合（RUN-SUMITOMO_CORP-GR-01 [A]）。 | 回復済み5件（比率2件・持分額3件）はすべて増資なしで1〜3年以内に回復し、当期損失が2期以上続いた例はない（最長はFY2020の1期）。「回復が3年を超えるのは損失が2期以上続いた場合に限る」に反する例はなく、FY2019ショックでは回復が黒字転換後に進んだ点も仮説の機構と整合。ただし住友商事には損失2期連続の例がなく、仮説の条件側（2期連続損失なら3年超）は検定できないため、支持は弱い。 |  |
| V-TEPCO-GR-011 | H-XG-02 | supports | True | FY2018〜FY2020 | TEPCO-general-W5 (opus/high) | 東電に該当する予測3（グループ内分社では連結人員の変化が±3%以内、本体は段差）を、作成者が使っていない2020年4月のリニューアブルパワー承継（グループ内）で検定し、対照として2019年4月のJERA既存火力承継（グループ外）を比較（RUN-TEPCO-GR-01 [E]）。 | グループ内分社（2020年4月）：連結37,892人→37,891人（±0.0%）、提出会社8,291人→7,180人（−13.4%、RPの2020年度末1,348人と同程度の規模）で、連結保存・本体段差の予測どおり。グループ外移管（2019年4月）：連結41,086人→37,892人（−7.8%）、提出会社−0.2%で、外部移管では連結が段差で減るという対照の挙動とも一致。→ 東電に該当する予測は支持。M&A年の予測1は東電に該当事例がなく未検定。 |  |
| V-TEPCO-GR-012 | H-XG-04 | inconclusive | True | FY2020〜FY2026上期 | TEPCO-general-W5 (opus/high) | 東電の自己資本比率の低下局面（FY2020 25.8%→FY2022 22.8%、FY2024 25.1%→FY2025 21.8%）を、ショック後の経常損益の符号と増資の有無で点検。 | FY2020→FY2022の低下（2年で−3.0pt、FY2022は経常損失）の後、FY2023に経常が4,255億円の黒字へ戻り、増資なしでFY2024に25.1%まで回復した（2年で+2.3pt、元の25.8%には未達）。FY2024→FY2025の−3.3pt（災害特別損失による純損失、経常は黒字）の後、FY2026上期は22.2%（+0.4pt）。いずれも「黒字の社のみ増資なしで回復しうる」と矛盾しないが、前者は単年の低下幅が3pt未満（FY2022単年−2.0pt）で予測の閾値に満たず、後者は3年の期限（FY2028）が未到来。反証条件（黒字が続いたのに4年以上戻らない）の判定はFY |  |
| V-SOJITZ-GR-004 | H-TRG-G-10 | mixed | False | FY2010〜FY2025 | SOJITZ-general-W5 (opus/high) | origin re-validation after counterexample K-XG-003：双日パネルで年次OLS・M&A年除外OLS・長期差分を同じデータで計算し、長期差分の内訳を年別に分解（RUN-SOJITZ-GR-01）。 | 年次OLS傾き−0.023、M&A年除外0.061、M&A年（FY2017・FY2023・FY2024）の本体変化+0.3〜+0.7%で予測と整合。一方、長期差分0.397は0.2を超えるが、本体の対数増加の89%がFY2016とFY2020（連結はほぼ横ばい）の段差に集中し、連結への応答ではない。登録版の反証条件は推定法を固定していないため判定が揺れる。推定法を年次OLSに固定し、段差の位置の予測を加えた改訂版H-SOJITZ-GR-01を登録する。 | K-XG-003 |
| V-SOJITZ-GR-005 | H-TRG-G-04 | contradicts | True | FY2003〜FY2025 | SOJITZ-general-W5 (opus/high) | origin re-validation after counterexample K-XG-004：双日の未使用期間（2004年3月期〜2007年3月期、日本基準）の持分比率・損益・資本取引を2007年有報で確認し、2026年3月期の低下を分子・分母に分解。 | 2004年3月期・2005年3月期は連続損失（△336億円、△4,125億円）で、比率は10.28→11.45%と維持されたが、それは2,660億円（2003年5月）・3,600億円（2004年10月）の優先株と総資産の約20%圧縮による。無条件形の反証条件「回復が利益蓄積ではなく増資・資産圧縮でしか達成されない例」に当たる。2006年3月期以降は黒字で比率は16.93→18.66%へ上昇。2026年3月期の低下は黒字下の資産膨張で、回復は未到来（前向き）。利益の符号を条件とする改訂版H-SOJITZ-GR-02を登録する。 | K-XG-004 |
| V-SOJITZ-GR-006 | H-TRG-G-03 | contradicts | True | FY2019〜FY2020 | SOJITZ-general-W5 (opus/high) | origin re-validation after counterexample K-XG-005：双日の未使用年（2021年3月期、−56%）を連結純損益計算書の項目で、実態（売上総利益・販管費）と明示的一過性項目（固定資産除売却損益・減損・関係会社整理損益）と持分法に分解。 | 税引前△381億円のうち実態△202億円、明示的一過性△111億円、持分法△101億円（内訳未確認）。持分法の全額を一過性とみなしても212億円で実態と同程度にとどまり、明示項目では実態主導。総合商社でも大幅減益年が一過性主導とならない例で、電力の反例（K-XG-005）と合わせ、非対称性は出資評価損が主経路の企業・年に限られる。保有形態を説明変数とした改訂版H-SOJITZ-GR-03を登録し、新たな反例K-SOJITZ-GR-01を発見元へ返す。 | K-XG-005 |
| V-SOJITZ-GR-010 | H-XG-02 | mixed | False | FY2010〜FY2025 | SOJITZ-general-W5 (opus/high) | 事前登録予測の照合（双日）：M&A年（連結+10%以上）の本体反応と、M&A年以外の本体の動きを双日パネルで分解（RUN-SOJITZ-GR-01）。 | M&A年3件の本体変化は+0.3〜+0.7%で予測（±5%以内）と整合。M&A年以外の年次傾きも0.061と小さく、双日の本体人員の長期変化は連結の成長経路（M&Aか内部成長か）ではなく、2年の段差（人事方針・定義）で生じている。「非弾性は成長がM&A・子会社層で起きることの帰結」という説明は双日では必要条件にとどまり、本体側の方針という別の変数が残る。 |  |
| V-SOJITZ-GR-011 | H-XG-04 | supports | True | FY2002〜FY2006 | SOJITZ-general-W5 (opus/high) | 事前登録予測の照合（総合商社側）：双日2004年3月期〜2007年3月期（日本基準、作成者未使用）の連続損失と資本取引で「回復が3年を超える例は損失2期以上に限られる」「損失が続く中で増資なしの回復は起きない」を点検。 | 双日は2期連続損失の下で、比率の維持を優先株による外部資本（計6,260億円）と資産圧縮で達成し、増資なしの回復例ではない（反証条件不該当）。黒字転換後（2006年3月期〜）は利益と転換による資本増加で比率が上昇した。予測と整合するが、統合前のショック規模が二次資料のみで、回復年数は定義できない。 |  |
| V-OBAYASHI-GR-009 | H-XG-02 | supports | True | FY2015–FY2025 | OBAYASHI-general-W5 (opus/high) | 事前登録予測（M&A年は本体人員±5%以内、総合建設の長期弾性≥0.3）を、作成者が用いていないFY2024末の人員（FY2024有報）とGCON社取得年度（FY2025）で点検。 | FY2015→FY2025の長期弾性（対数差の比）は単体+12.7%/連結+31.7%で約0.43（≥0.3、予測と整合）。GCON社を取得したFY2025は連結+4.2%・単体+0.9%で、M&A年の閾値（連結+10%以上）に達しないため予測1は適用外だが、本体がほぼ動かない点は仮説の方向と一致。連結増加の主因は海外子会社（海外土木350→1,601人等）で、成長経路説と整合。Multiplex社（2026-10取得）の連結はFY2026に入り、M&A年の検定対象となる。 |  |
| V-TAISEI-GR-009 | H-XG-02 | mixed | True | FY2021–FY2025 | TAISEI-general-W5 (opus/high) | 作成者（RUN-XG-01）が大成について使ったのはFY2015とFY2025の端点の長期弾性のみで、M&A年の年次変化（[C]境界変更イベント）には大成が含まれていない。大成のM&A年2件（FY2023 PS三菱、FY2025 東洋建設）の連結・提出会社の人員変化で予測1（連結+10%以上のM&A | 一部成立。FY2023は連結+12.6%に対し提出会社+1.2%で予測帯内。FY2025は連結+12.9%に対し提出会社+5.8%で、±5%の帯をわずかに外れた（C-TAISEI-GR-013）。反証条件（M&A年に本体+10%以上が2件以上）には当たらない。FY2025の提出会社増はM&Aと無関係の内部成長（採用増）がM&A年に重なったものとみられ、「M&A年の本体変化±5%」という予測は、内部成長が同年に起きる施工主体の企業では帯が狭すぎる。M&Aによる連結増に本体が反応しないという中核（弾性≈0）は、FY2023・FY2025とも本体増が連結増の半分未満である点で整合する。 |  |
| V-KANDENKO-GR-011 | H-XG-02 | supports | True | FY2004–FY2008 | KANDENKO-general-W5 (opus/high) | 作成者（RUN-XG-01、FY2008–FY2025）が使っていない第95期有報の連結・提出会社人員FY2004–FY2008で、内部成長期の弾性とM&A年の本体反応を点検（RUN-KANDENKO-GR-01 [B]）。 | 関電工について予測と整合。内部成長期FY2004→FY2007の弾性は0.93（連結+4.5%、提出会社+4.2%）で「内部成長が主の企業で0.3以上」を満たす。川崎設備工業を連結したFY2008は連結+7.9%（条件の+10%未満）・提出会社+2.6%で、増分620人のうち462人が提出会社外であり、M&Aに本体がほぼ反応しないという方向とも整合する。 |  |
| V-TAKENAKA-GR-008 | H-XG-02 | supports | True | FY2008〜FY2025 | TAKENAKA-general-W5 (opus/high) | 未検証仮説の検証（竹中データ）：提出会社人員の連結人員に対する弾性（Δln提出会社/Δln連結）を、竹中の2008・2012・2015・2020・2025年の就業人員で窓ごとに算出し、予測2（総合建設の長期弾性≥0.3）を判定（RUN-TAKENAKA-GR-01 [D]）。 | 弾性は2008→2025で0.37、2012→2025で0.66、2015→2025で0.74、2015→2020で1.11、縮小期2008→2012で1.18（提出会社−6.9%、連結−5.8%）と、5年以上の窓はすべて0.3以上で予測2に合う。2020→2025は0.35と下限に近く、同期間に子会社が54→59社（FY2019→FY2025）に増えており、グループ外の取り込み・子会社層での増加が弾性を下げる方向に働いた可能性がある（M&A分の識別は未実施）。竹中の成長は本体が施工を担う内部成長型で、仮説の分類と整合する。 |  |
| V-KAJIMA-GR-010 | H-XG-02 | supports | True | FY2016–FY2025 | KAJIMA-general-W5 (opus/high) | 長期弾性（本体人員/連結人員）の予測（総合建設は境界変更を除く5年以上の窓で0.3以上）を、作成者が使用した端点（FY2016・FY2025、RUN-XG-01）に加え、未使用の中間点FY2021・FY2023で窓を分けて点検。 | 対数変化での弾性はFY2016→FY2025で0.64（作成者と同値）、FY2016→FY2021で0.37（本体7,611→8,080、連結16,422→19,295）、FY2021→FY2025で1.11（本体→8,959、連結→21,170）。5年窓でも0.3以上を維持し予測と整合。連結増加の内訳は海外関係会社4,369→5,955→6,158→6,599人（C-KAJIMA-G-049、C-KAJIMA-GR-011）で、前半の窓で弾性が低いのは海外子会社層の増加が大きいことと整合する（M&Aの有無は未確認）。 |  |
| V-EXEO-GR-010 | H-XG-02 | supports | False | FY2009〜FY2025 | EXEO-general-W5 (opus/high) | EXEO固有の年次点検：本体人員と連結人員の年次対数変化（FY2010〜FY2025）を、M&A年・企業結合の重要性（FY2022・FY2025の注記）と照合。 | 連結+10%以上の年はFY2018（連結+45.7%対数、本体+1.5%）のみで、予測（M&A年の本体±5%以内）と整合。長期でも本体の弾性は小さい（RUN-XG-01でε=0.07）。例外はFY2022で、連結+5.7%・本体▲8.5%（対数）と本体が段差で減ったが、グループ内分社の記載はなく（C-EXEO-GR-009）、H-XG-02の三類型（M&A・内部成長・グループ内分社）のどれに当たるか未確認。仮説の反証条件には触れない。 |  |

## 転用（14）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|
| X-TRG-G-004 | H-SUMITOMO_CORP-G-01 | SUMITOMO_CORP | TOYOTA_TSUSHO | supported | V-TRG-G-013 | CFAO取得年（FY2012）は投資CF/前期総資産−11.4%で低下−1.4pt、翌年回復。原仮説の投資起因の形に最も近い唯一の例（日本基準期）。 |
| X-TRG-G-008 | H-MARUBENI-G-02 | MARUBENI | TOYOTA_TSUSHO | partially_supported | V-TRG-G-019 | 非弾性は成立。本体は−10.2%で「固定」より減少寄り。人員が出向者除く就業人員で定義が異なる。 |
| X-TRG-G-014 | H-SOJITZ-G-03 | SOJITZ | TOYOTA_TSUSHO | partially_supported | V-TRG-G-011 | 豊田通商の現社長はCFAO副社長・トヨタ出向・CDTO経由で、海外事業会社・全社横断機能の経路は共通。会長はトヨタ出身で系列固有。 |
| X-XG-001 | H-TRG-G-10 | TRG | GCN | refuted | V-XG-002 | 総合建設5社の長期弾性0.43〜0.74。本体が施工主体で、内部成長に本体人員が追随する。 |
| X-XG-002 | H-TRG-G-10 | TRG | HVC | refuted | V-XG-002 | 三機0.56、高砂0.58。ただし高砂のM&A年（FY2025）は0.20で、M&A分には非弾性。 |
| X-XG-003 | H-TRG-G-10 | TRG | EIC | partially_supported | V-XG-002 | エクシオ0.07（M&A・子会社層成長）は成立、関電工1.03（本体主導の内部成長）は不成立。 |
| X-XG-004 | H-TRG-G-10 | TRG | RED | refuted | V-XG-002 | 三菱地所FY2007→FY2025で1.16（本体就業人員の伸びが連結を上回る）。 |
| X-XG-005 | H-TRG-G-10 | TRG | TRS | refuted | V-XG-002 | MISIは2022→2026年4月で連結+7.5%、単体+13.6%（約1.8）。兼松は連結がほぼ横ばいで判定不能。 |
| X-XG-024 | H-TRG-G-04 | TRG | PWR | partially_supported | V-XG-011 | 中部は成立、東京電力は公的資本注入による回復。 |
| X-XG-025 | H-TRG-G-03 | TRG | PWR | refuted | V-XG-012 | 損失は経常費用（燃料）主導。 |
| X-XG-026 | H-TRG-G-05 | TRG | PWR | partially_supported | V-XG-013 | 同期性は成立、減損主導ではない。 |
| X-XG-027 | H-TRG-G-05 | TRG | GCN | partially_supported | V-XG-013 | 同一局面だが時期は1〜3年分散。 |
| X-XG-040 | H-TRG-G-11 | TRG | RED | supported | V-XG-022 | 三菱地所の社長は全社横断機能を経る。 |
| X-XG-041 | H-TRG-G-11 | TRG | HVC | supported | V-XG-022 | 三機の現社長はデジタル改革推進を経由。 |

## 反例（12）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-TRG-G-02 | H-TOYOTA_TSUSHO-G-01 | TOYOTA_TSUSHO | TOYOTA_TSUSHO | revalidated | TOYOTA_TSUSHO-general-validation | トヨタのグローバル生産が2024年度に−2.9%減少した年に、トヨタグループ向け収益比率は17.4%→18.6%へ上昇した。 |
| K-TRG-G-10 | H-TOYOTA_TSUSHO-G-04 | RUN-CORE-MARKET-001 | TOYOTA_TSUSHO | revalidated | TOYOTA_TSUSHO-general-validation | トーメン合併後の2005→2008年の株価下落（−70%）は5社共通（−45〜−79%）で、取得固有の下落局面とは言えない。 |
| K-XG-003 | H-TRG-G-10 | 丸紅・双日の長期差分（RUN-XG-01）と他クラスタ | SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU | revalidated | SOJITZ-general-validation,MARUBENI-general-validation,TOYOTA_TSUSHO-general-validation,SUMITOMO_CORP-general-validation,ITOCHU-general-validation | 年次回帰の弾性は5社とも0.2未満だが、長期差分（FY2005→FY2025、FY2010→FY2025）では丸紅0.26、双日0.39と0.2を超える。登録版の反証条件「弾性値が0.2以上となる社が出る」は推定法（年次か長期か）で結論が変わる。加えて、総合建設・空調設備・関電工・三菱地所では弾性0.43〜1.16で、非弾性は商社に固有の成長経路（M&A・子会社層）の帰結である。反証条件の推定法を固定し、M&A年と内部成長年を分けて再検定すること。 |
| K-XG-004 | H-TRG-G-04 | 東京電力FY2010〜FY2013（S-XG-002） | SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU | revalidated | SOJITZ-general-validation,MARUBENI-general-validation,TOYOTA_TSUSHO-general-validation,SUMITOMO_CORP-general-validation,ITOCHU-general-validation | 東京電力の連結自己資本比率は10.5%→5.1%（FY2011）から2年でFY2010水準に戻ったが、FY2012の純資産増加は当期純損失△6,853億円の下で機構の1兆円出資（増資）により生じた。「回復は主に利益蓄積」という機構は、損失が続く規制業種では成り立たず、回復の時定数は業種固有ではなく利益の符号と外部資本で決まる（H-XG-04）。商社の回復事例でも、回復期の市況（利益率）を条件として明示すること。 |
| K-XG-005 | H-TRG-G-03 | 旧一電の損失・回復年（FY2011〜FY2015、FY2021〜FY2022） | SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU | revalidated | SOJITZ-general-validation,MARUBENI-general-validation,TOYOTA_TSUSHO-general-validation,SUMITOMO_CORP-general-validation,ITOCHU-general-validation | 電力の大幅減益・損失年は燃料費・期ずれ・調整力費用という経常費用の変化で生じ、一過性損益が主導していない（関電FY2015の回復は経常費用−5,131億円）。損失の一過性主導という非対称性は、資産（出資）の評価損が損益変動の主経路である業態に限られる適用条件付きの仮説であることを明示すること。 |
| K-TOYOTA_TSUSHO-GR-01 | H-XG-04 | TOYOTA_TSUSHO FY2011〜FY2017（S-TOYOTA_TSUSHO-G-006、S-TOYOTA_TSUSHO-GR-001） | SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,TEPCO,CHUBU,KEPCO,JPOWER | open | XFER-general-CROSS | 豊田通商ではFY2012→FY2014の自己資本増加約3,656億円のうち当期純利益は1,406億円で、大半がその他の包括利益（為替換算・有価証券評価、約3,343億円）だった。FY2015のショックも当期損失（△193億円）ではなくOCI（約△1,623億円）が主導し、資産合計−11.7%が比率低下を緩和した。H-XG-04の変数（ショック後の利益の符号・外部資本）だけでは回復速度とショックの大きさを説明できず、OCIと分母（資産）の経路を加える必要がある。 |
| K-KEPCO-GR-001 | H-XG-04 | 関西電力 FY2010〜FY2023の連結自己資本比率（C-KEPCO-GR-007） | TEPCO,CHUBU,KEPCO,JPOWER,SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU | open | XFER-general-CROSS-W4 | 関電は震災後に自己資本比率が11.4pt低下し、FY2015〜FY2021の7期連続経常黒字・FY2015〜FY2019は増資なしでも、震災前水準（24.8%）への復帰に底から9年（FY2023）を要した。H-XG-04 v1の反証条件『黒字が続いたのに4年以上戻らない例』に該当。回復時間は黒字の符号ではなく低下幅と上昇速度の比に依存する可能性（改訂版H-KEPCO-GR-02）。中部（2年で回復）との差は低下幅の差で説明できるかを発見元で再検証すること。 |
| K-MARUBENI-GR-01 | H-TRG-G-03 | 丸紅FY2015（2016年3月期、前年比−41%）の損益項目の前年差（S-MARUBENI-G2-001 p.27、RUN-MARUBENI-GR-01 [H]） | MARUBENI,ITOCHU,SUMITOMO_CORP,TOYOTA_TSUSHO,SOJITZ | open | ITOCHU-general-validation,SUMITOMO_CORP-general-validation,TOYOTA_TSUSHO-general-validation,SOJITZ-general-validation | 丸紅FY2015の大幅減益（−41%）は、会社説明では「減損損失が主因」だが、前年差では一過性と識別できる項目が+332〜+913億円の改善、経常的項目が約−672億円の悪化で、実態の悪化が主導した。v2の予測（−30%以下の年は一過性の悪化が実態を上回る）は、2年連続減益の2年目に当てはまらない可能性がある。各社で2年連続減益局面（FY2014〜FY2015、FY2019〜FY2020）を初年と2年目に分け、会社定義の一過性系列で再分類すること（H-MARUBENI-GR-02）。 |
| K-MARUBENI-GR-02 | H-TRG-G-04 | 丸紅FY2015→FY2016の持分増加（S-TRG-G-001 p.2・p.156注記14、RUN-MARUBENI-GR-01 [E]） | MARUBENI,ITOCHU,SUMITOMO_CORP,TOYOTA_TSUSHO,SOJITZ | open | ITOCHU-general-validation,SUMITOMO_CORP-general-validation,TOYOTA_TSUSHO-general-validation,SOJITZ-general-validation | 丸紅の持分比率はFY2015の−1.29ptのショックから1年で回復したが、持分増加366,671百万円の約66%は2016年8月の永久劣後特約付ローン（IFRS上その他資本性金融商品243,589百万円）で、包括利益は約42%にとどまった。「回復は主に利益蓄積による」は総合商社でも成立しない例がある。各社の回復年について、持分変動計算書から利益・OCI・資本性金融商品・配当・自己株式に分解すること（H-MARUBENI-GR-03）。 |
| K-SUMITOMO_CORP-GR-001 | H-TRG-G-04 | 住友商事FY2006→FY2007（米国会計基準）とFY2014→FY2015（IFRS）の持分比率の変化（RUN-SUMITOMO_CORP-GR-01） | SUMITOMO_CORP,SOJITZ,MARUBENI,TOYOTA_TSUSHO,ITOCHU | open | SOJITZ-general-validation,MARUBENI-general-validation,TOYOTA_TSUSHO-general-validation,ITOCHU-general-validation | 住友商事のFY2006比率ショック（19.4→17.5%）からの1年での回復は、その91%が総資産の縮小（8.43→7.57兆円）によるもので、株主資本はほぼ横ばい（+1.3%）だった。FY2015には持分額が9.2%減ったのに総資産の縮小で比率が上昇した。H-TRG-G-04の「主に利益蓄積で回復」は持分額については成り立つが、比率の回復には総資産側の経路がある。各社の回復事例で、比率の対数変化を持分額と総資産に分解し、総資産縮小の要因（資産入替・為替・運転資本）を確認すること。 |
| K-SOJITZ-GR-01 | H-TRG-G-03 | SOJITZ | SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU | open | MARUBENI-general-validation,ITOCHU-general-validation,SUMITOMO_CORP-general-validation,TOYOTA_TSUSHO-general-validation | 双日2021年3月期（親会社帰属当期純利益−56%）は、連結純損益計算書の分解で実態（売上総利益＋販管費）△202億円が明示的一過性項目△111億円を上回り、持分法△101億円を全額一過性とみなしても同程度にとどまる。「損失・大幅減益年は一過性主導」は総合商社内でも成立しない年がある（炭鉱・自動車販売を連結子会社で保有する保有形態）。改訂版H-SOJITZ-GR-03で適用条件を限定した。 |
| K-SOJITZ-GR-02 | H-TRG-G-04 | SOJITZ | SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU | open | SUMITOMO_CORP-general-validation,MARUBENI-general-validation,ITOCHU-general-validation,TOYOTA_TSUSHO-general-validation | 双日2004年3月期〜2005年3月期は2期連続損失（△336億円、△4,125億円）で、自己資本比率の維持（10.28→11.45%）は2,660億円・3,600億円の優先株と総資産約20%の圧縮によるもので、利益蓄積による回復ではない。無条件形の「主に利益蓄積で1〜3年で回復」は連続損失期に成り立たない（改訂版H-SOJITZ-GR-02でg>0を条件化）。 |
