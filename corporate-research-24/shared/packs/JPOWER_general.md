# 証拠パック｜JPOWER｜general（正本台帳からの自動生成・引用は各レコードIDで行う）

## 法人同定

```json
{
 "status": "verified",
 "legal_name": "電源開発株式会社",
 "legal_name_en": "Electric Power Development Co., Ltd.",
 "corporate_number": "6010001050764",
 "securities_code": "9513",
 "listed": true,
 "established": "1952-09（電源開発促進法に基づく政府出資の株式会社）",
 "headquarters": "東京都中央区銀座六丁目15番1号",
 "boundaries": [
  {
   "period": "1952-09〜2004-10",
   "entity": "電源開発株式会社（政府出資・特殊会社）",
   "relation": "self",
   "scope_note": "上場前。株式は政府保有→民営化ファンド",
   "source_ids": [
    "S-JPOWER-G-001",
    "S-JPOWER-G-003"
   ]
  },
  {
   "period": "2004-10〜",
   "entity": "電源開発株式会社（上場）",
   "relation": "self",
   "scope_note": "連結（子会社109〜113社・関連会社93〜107社）と単体で数値が大きく異なる",
   "source_ids": [
    "S-JPOWER-G-001",
    "S-JPOWER-G-002",
    "S-JPOWER-G-006"
   ]
  },
  {
   "period": "2019-04〜",
   "entity": "電源開発送変電ネットワーク㈱（J-POWER送変電）",
   "relation": "subsidiary",
   "scope_note": "2019-04に準備会社として設立、2020-04の法的分離後に送変電事業を担う（分割形式は未確認）。提出会社従業員がFY2019→FY2020で2,449→1,722人",
   "source_ids": [
    "S-JPOWER-G-001",
    "S-JPOWER-G-005"
   ]
  },
  {
   "period": "2024-07〜",
   "entity": "GENEX POWER PTY LTD（豪州）ほか",
   "relation": "subsidiary",
   "scope_note": "買収により海外事業セグメントに連結",
   "source_ids": [
    "S-JPOWER-G-001",
    "S-JPOWER-G-002"
   ]
  }
 ],
 "consolidation_notes": "連結と提出会社の従業員数・売上が大きく異なる（FY2024連結7,127人／単体1,899人）。FY2024にセグメント区分を電気事業から発電・送変電に変更。提出会社の従業員数は出向人員を含まない。",
 "single_source_fields": [
  "corporate_number"
 ],
 "verification_issues": [],
 "source_ids": [
  "S-JPOWER-G-001",
  "S-JPOWER-G-002",
  "S-JPOWER-G-003",
  "S-JPOWER-G-005",
  "S-JPOWER-E-001",
  "S-JPOWER-E-017",
  "S-JPOWER-E-018",
  "S-CORE-004"
 ]
}
```

## 資料（22）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-004 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2004-10-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 9513.T (Electric Power Development Co., Ltd.) | https://query1.finance.yahoo.com/v8/finance/chart/9513.T?range=max&interval=1mo&events=div,split |
| S-JPOWER-G-001 | securities_report | EDINET（関東財務局提出） | 2025-06-25 | FY2024 (2024-04〜2025-03) | full |  | 電源開発 有価証券報告書 第73期（2024-04〜2025-03） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100W4NR.pdf |
| S-JPOWER-G-002 | securities_report | EDINET（関東財務局提出） | 2026-06-24 | FY2025 (2025-04〜2026-03) | full |  | 電源開発 有価証券報告書 第74期（2025-04〜2026-03） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YISC.pdf |
| S-JPOWER-G-003 | securities_report | EDINET（関東財務局提出） | 2015-06-26 | FY2014 (2014-04〜2015-03)；5期推移はFY2010-FY2 | full |  | 電源開発 有価証券報告書 第63期（平成26年4月〜平成27年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100522X.pdf |
| S-JPOWER-G-004 | securities_report | EDINET（関東財務局提出） | None | FY2018 (2018-04〜2019-03)；5期推移はFY2014-FY2 | full |  | 電源開発 有価証券報告書 第67期（2018-04〜2019-03） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100GABP.pdf |
| S-JPOWER-G-005 | securities_report | EDINET（関東財務局提出） | None | FY2021 (2021-04〜2022-03)；5期推移はFY2017-FY2 | full |  | 電源開発 有価証券報告書 第70期（2021-04〜2022-03） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100OIW0.pdf |
| S-JPOWER-G-006 | securities_report | EDINET（関東財務局提出） | 2025-11-04 | FY2025上期 (2025-04〜2025-09) | full |  | 電源開発 半期報告書 第74期中（2025-04〜2025-09） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100WY1Y.pdf |
| S-JPOWER-G-007 | diet_record | 国立国会図書館 国会会議録検索システム | 2001-10-30 | 2001年（民営化前） | partial |  | 衆議院 経済産業委員会 2001-10-30 草川昭三・古屋圭司副大臣（電源開発民営化後のあり方） | https://kokkai.ndl.go.jp/txt/115314080X00220011030/74 |
| S-JPOWER-G-008 | diet_record | 国立国会図書館 国会会議録検索システム | 2014-04-17 | 2008-2014 | partial |  | 衆議院 原子力問題調査特別委員会 2014-04-17 櫻田政府参考人（大間原子力発電所の許認可経緯） | https://kokkai.ndl.go.jp/txt/118604194X00320140417/65 |
| S-JPOWER-G-009 | diet_record | 国立国会図書館 国会会議録検索システム | 2021-03-31 | 2014-2021 | partial |  | 衆議院 経済産業委員会 2021-03-31 山田政府参考人（大間原子力発電所の新規制基準申請と想定事故） | https://kokkai.ndl.go.jp/txt/120404080X00420210331/58 |
| S-JPOWER-G-010 | diet_record | 国立国会図書館 国会会議録検索システム | 2023-03-10 | 2023年時点 | partial |  | 衆議院 経済産業委員会 2023-03-10 大島政府参考人（敷地内活断層審査：大間・浜岡・敦賀） | https://kokkai.ndl.go.jp/txt/121104080X00220230310/115 |
| S-JPOWER-G-011 | recruitment | 電気学会（掲載）／電源開発 | 2021-12 | 2022年度新卒採用向け | full |  | 電気学会 学生向け企業紹介「2022 J-POWER」（募集職種・求める人物像） | https://www.iee.jp/wp-content/uploads/2021/12/2022_JPOWER.pdf |
| S-JPOWER-G-012 | academic_paper | CiNii Research（国立情報学研究所） | None | 電源開発史（学術研究） | metadata_only |  | CiNii Research 検索結果：電源開発・電気化学工業の歴史的展開と流域社会の再編成に関する実証的研究 | https://cir.nii.ac.jp/crid/1040000781574296576 |
| S-JPOWER-GR-001 | securities_report | EDINET（関東財務局提出） | 2016-06-23 | FY2015 (2015-04〜2016-03)；5期推移はFY2011-FY2 | full |  | 電源開発 有価証券報告書 第64期（2015-04〜2016-03） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S1007SXK.pdf |
| S-JPOWER-GR-002 | securities_report | EDINET（関東財務局提出） | 2017-06-29 | FY2016 (2016-04〜2017-03)；5期推移はFY2012-FY2 | full |  | 電源開発 有価証券報告書 第65期（2016-04〜2017-03） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100AMEJ.pdf |
| S-JPOWER-GR-003 | securities_report | EDINET（関東財務局提出） | 2018-06-28 | FY2017 (2017-04〜2018-03)；5期推移はFY2013-FY2 | full |  | 電源開発 有価証券報告書 第66期（2017-04〜2018-03） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100DC43.pdf |
| S-JPOWER-GR-004 | securities_report | EDINET（関東財務局提出） | 2023-06-29 | FY2022 (2022-04〜2023-03)；5期推移はFY2018-FY2 | full |  | 電源開発 有価証券報告書 第71期（2022-04〜2023-03） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100R7S6.pdf |
| S-JPOWER-GR-005 | securities_report | EDINET（関東財務局提出） | 2024-06-27 | FY2023 (2023-04〜2024-03)；5期推移はFY2019-FY2 | full |  | 電源開発 有価証券報告書 第72期（2023-04〜2024-03） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100TWUQ.pdf |
| S-PWR-G-006 | statistics | Federal Reserve Bank of St. Louis（原典IMF） | None | 1992-01〜2026-10 | full |  | FRED: Global price of LNG, Asia (PNGASJPUSDM, 月次, USD/MMBtu; IMF Primary Commodi | https://fred.stlouisfed.org/graph/fredgraph.csv?id=PNGASJPUSDM |
| S-PWR-G-007 | statistics | Federal Reserve Bank of St. Louis（原典IMF） | None | 1992-01〜2026-10 | full |  | FRED: Global price of Brent Crude (POILBREUSDM, 月次, USD/bbl) | https://fred.stlouisfed.org/graph/fredgraph.csv?id=POILBREUSDM |
| S-PWR-G-008 | statistics | Federal Reserve Bank of St. Louis（原典IMF） | None | 1992-01〜2026-10 | full |  | FRED: Global price of Coal, Australia (PCOALAUUSDM, 月次, USD/t) | https://fred.stlouisfed.org/graph/fredgraph.csv?id=PCOALAUUSDM |
| S-PWR-G-009 | statistics | Federal Reserve Bank of St. Louis（原典FRB  | None | 1971-01〜2026-11 | full |  | FRED: Japanese Yen to U.S. Dollar Spot Exchange Rate (EXJPUS, 月次) | https://fred.stlouisfed.org/graph/fredgraph.csv?id=EXJPUS |

## 査読記録の範囲と限界（23）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-JPOWER-G-001 | S-JPOWER-G-001 | partial | 158頁中、財務諸表注記・監査報告書・コーポレート・ガバナンス詳細・リスク全項は未精読。pdftotextの表整列は目視確認。 |
| R-JPOWER-G-002 | S-JPOWER-G-002 | partial | 163頁中、財務諸表注記・リスク全項・ガバナンス詳細・純利益減少要因の記述は未精読（純利益が前期比で減少した理由は未確認）。 |
| R-JPOWER-G-003 | S-JPOWER-G-003 | partial | 131頁中、財務諸表注記・リスク・ガバナンス詳細は未精読。年号は和暦表記。 |
| R-JPOWER-G-004 | S-JPOWER-G-004 | excerpt | 本文・沿革等は未精読。純利益行は表整形で欠落（未使用）。 |
| R-JPOWER-G-005 | S-JPOWER-G-005 | excerpt | その他本文は未精読。分割の法的形式（吸収分割等）の詳細は未確認。 |
| R-JPOWER-G-006 | S-JPOWER-G-006 | partial | 中間期のため通期データとして使用しない。MD&A未精読。 |
| R-JPOWER-G-007 | S-JPOWER-G-007 | partial | 答弁の後半および同委員会の他発言は未読。単一議員の質問であり当時の世論全体を代表しない。 |
| R-JPOWER-G-008 | S-JPOWER-G-008 | excerpt | 質疑全体・反対意見は未読。 |
| R-JPOWER-G-009 | S-JPOWER-G-009 | excerpt | 質疑全体は未読。 |
| R-JPOWER-G-010 | S-JPOWER-G-010 | excerpt | 質疑全体は未読。 |
| R-JPOWER-G-011 | S-JPOWER-G-011 | full | 2022年度向けの古い紹介票。現行の募集区分・配属方針は未確認。採用サイト本体は未取得。 |
| R-JPOWER-G-012 | S-JPOWER-G-012 | metadata | 本文・著者・結論は未取得。内容は読んでいない。 |
| R-PWR-G-006 | S-PWR-G-006 | full | 日本の輸入LNG平均価格（JLC）ではなく、IMFのアジアLNG指標。長期契約の油価連動と乖離する期間（2019〜2022）がある。 |
| R-PWR-G-007 | S-PWR-G-007 | full | 日本の原油CIF価格とは異なる。 |
| R-PWR-G-008 | S-PWR-G-008 | full | 一般炭・原料炭の区別、契約価格との差は未調整。 |
| R-PWR-G-009 | S-PWR-G-009 | full | 月平均の掛け合わせであり、各社の実際の為替予約は反映しない。 |
| R-PWR-G-017 | S-JPOWER-G-004 | partial | W1査読と同一資料。今回は上記箇所のみ再読。 |
| R-PWR-G-018 | S-JPOWER-G-005 | partial | W1査読と同一資料。 |
| R-JPOWER-GR-001 | S-JPOWER-GR-001 | partial | 財務諸表注記の大半、事業等のリスク、コーポレート・ガバナンス、役員の状況は未精読。セグメント利益は消去前・経常利益ベース。表の整列はpdftotextに依存（列順は見出しで確認）。 |
| R-JPOWER-GR-002 | S-JPOWER-GR-002 | partial | 財務諸表注記の大半、事業等のリスク、コーポレート・ガバナンス、役員の状況は未精読。セグメント利益は消去前・経常利益ベース。表の整列はpdftotextに依存（列順は見出しで確認）。 |
| R-JPOWER-GR-003 | S-JPOWER-GR-003 | partial | 財務諸表注記の大半、事業等のリスク、コーポレート・ガバナンス、役員の状況は未精読。セグメント利益は消去前・経常利益ベース。表の整列はpdftotextに依存（列順は見出しで確認）。 |
| R-JPOWER-GR-004 | S-JPOWER-GR-004 | partial | 財務諸表注記の大半、事業等のリスク、コーポレート・ガバナンス、役員の状況は未精読。セグメント利益は消去前・経常利益ベース。表の整列はpdftotextに依存（列順は見出しで確認）。 |
| R-JPOWER-GR-005 | S-JPOWER-GR-005 | partial | 財務諸表注記の大半、事業等のリスク、コーポレート・ガバナンス、役員の状況は未精読。セグメント利益は消去前・経常利益ベース。表の整列はpdftotextに依存（列順は見出しで確認）。 |

## 主張（76）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-JPOWER-G-001 | fact | 1952 | history,external | 1952年9月に電源開発促進法（昭和27年法律第283号）に基づく政府出資の株式会社として設立された。 | S-JPOWER-G-001@p.4 【沿革】(support); S-JPOWER-G-003@p.4 【沿革】（昭和27年9月）(support) | 設立時の出資構成・当時の事業計画の詳細は未確認。 |
| C-JPOWER-G-002 | fact | 1956-1972 | history,technology | 1956年に初の大規模水力発電所（佐久間、35万kW）、1965年に東西の周波数を繋ぐ佐久間周波数変換所、1972年に初の100万kW超揚水（新豊根、112.5万kW）が運転を開始した。 | S-JPOWER-G-001@p.4 【沿革】(support) | 建設費・工期・事故等の詳細は未確認。 |
| C-JPOWER-G-003 | fact | 1981-2000 | history,business | 1981年に国内初の海外炭主燃料の石炭火力（松島、50万kW×2）が運転開始し、同年豪州にEPDC(Australia)を設立。1990年に松浦1号機（100万kW）、2000年に橘湾（105万kW×2）が運転を開始した。 | S-JPOWER-G-001@p.4 【沿革】（松島・豪州）(support); S-JPOWER-G-003@p.4 【沿革】（松浦1号・橘湾）(support) | 燃料調達契約や採算は未確認。 |
| C-JPOWER-G-004 | fact | 2003-2004 | history,market | 2003年11月にJ-POWER民営化ファンド㈱が政府保有株を譲り受けて親会社となり、2004年10月に東京証券取引所市場第一部へ上場、同ファンドは全株を売却して親会社に該当しなくなった。 | S-JPOWER-G-001@p.4 【沿革】(support); S-JPOWER-G-003@p.4-5 【沿革】(support) | 売出価格・売出株数・政府の最終売却額は未確認。 |
| C-JPOWER-G-005 | fact | 2002-2004 | history,leaders | 現会長は2002年に企画部長兼企画部民営化準備室長、同年10月に経営企画部長兼民営化準備室長を務め、民営化準備が企画部門の業務として組織化されていた。 | S-JPOWER-G-002@【役員の状況】役員一覧（略歴）(support) | 民営化準備室の人員規模・権限は未確認。 |
| C-JPOWER-G-006 | fact | 2001 | external,history,supplement | 2001年10月の国会（衆議院経産委）で、特殊会社である電源開発の民営化後のあり方、特に外資系企業による株式取得への関心が質問され、政府側は大規模電源開発・広域連系送電網整備を通じた電力の効率的・安定的供給に大きく寄与してきた旨に言及した。 | S-JPOWER-G-007@speech 74（質問）・75（答弁冒頭）(support) | 答弁の後半は未読。一議員の見解を含み、当時の政策判断全体を代表しない。 |
| C-JPOWER-G-007 | fact | 2016 | external,business,history | 2016年4月の電気事業法改正で卸電気事業者規制（事業許可制・料金規制）が撤廃され、当社は発電事業及び送電事業を営む電気事業者となり、発電の料金は原価主義から販売先との協議・市場競争環境下で決まる形になった。 | S-JPOWER-G-005@【経営方針】電気事業制度改革節(support) | 規制撤廃前後の料金水準の差は未確認。 |
| C-JPOWER-G-008 | fact | 2019-2020 | history,business,external | 2019年4月に電源開発送電事業分割準備㈱（現・電源開発送変電ネットワーク㈱）を設立し、2020年4月の送配電部門の法的分離を経て、送変電事業は子会社が担い、沖縄電力を除く一般送配電事業者9社へ託送を行っている。 | S-JPOWER-G-001@p.5 沿革・p.6 事業の内容(support); S-JPOWER-G-005@【経営方針】電気事業制度改革節（2020年4月法的分離）(support) | 分割の法的形式・承継資産規模の詳細は未確認（該当年度の注記を未精読）。 |
| C-JPOWER-G-009 | fact | FY2024 | governance,finance,business | FY2024から報告セグメントを「電気事業」から「発電事業」「送変電事業」へ分け、発電・送変電・電力周辺関連・海外・その他の5区分とした。目的は各事業の自律的運営を促し事業価値を向上させることと記載されている。 | S-JPOWER-G-001@p.117 【セグメント情報】報告セグメントの変更(support) | 旧区分との完全な連続性は注記の再編計算に依存し、長期比較には注意が必要。 |
| C-JPOWER-G-010 | fact | 2025 | governance,business | 連結の範囲は子会社109社・関連会社107社（2025年3月）で、2025年9月には子会社113社・関連会社93社。 | S-JPOWER-G-001@p.6 【事業の内容】(support); S-JPOWER-G-006@【事業の内容】冒頭(support) | 数の増減要因（買収・整理）の内訳は未確認。 |
| C-JPOWER-G-011 | fact | FY2024 | finance,business | FY2024のセグメント経常利益は発電68,547・送変電2,835・電力周辺関連34,088・海外34,503・その他623百万円（合計140,598、調整△502で連結経常利益140,095百万円）。 | S-JPOWER-G-001@p.119 セグメント情報（当連結会計年度）(support) | セグメント利益は経常利益ベース。部門内の電源種別内訳は未確認。 |
| C-JPOWER-G-012 | fact | FY2025 | finance,business | FY2025のセグメント経常利益は発電45,351・送変電1,776・電力周辺関連16,989・海外94,856・その他417百万円（合計159,392、連結経常利益158,532百万円）。海外が合計の約6割を占めた（94,856/159,392＝約59.5%、算出）。 | S-JPOWER-G-002@p.119 セグメント情報（当連結会計年度）(support) | 海外利益の増加要因（持分売却益等の一過性か）は未精読で未確認。 |
| C-JPOWER-G-013 | inference | FY2024-FY2025 | finance,business | FY2024からFY2025にかけて、連結経常利益は増加（140,095→158,532百万円）したが、その増加は発電事業の減少（68,547→45,351）を海外事業の増加（34,503→94,856）が上回った結果であり、利益の重心が国内発電から海外へ動いた。 | S-JPOWER-G-001@p.119(support); S-JPOWER-G-002@p.119(support) | 一過性要因（資産売却益等）の有無を未確認のため、構造変化と断定できない。 |
| C-JPOWER-G-014 | fact | FY2024 | business,finance | FY2024の連結売上高1,316,674百万円のうち電力販売は1,176,049百万円、電力託送は49,494百万円で、収益の大半は電力販売である。 | S-JPOWER-G-001@p.118-119 収益の分解情報(support) | 販売先別（旧一般電気事業者／市場／PPA）の内訳は未取得。 |
| C-JPOWER-G-015 | fact | FY2021 | business | 営業収益の大半は国内の旧一般電気事業者への販売による料金収入であると記載されている。 | S-JPOWER-G-005@【経営方針】電気事業制度改革節(support) | FY2021時点の記述。最新の販売先構成は未確認。 |
| C-JPOWER-G-016 | fact | 1995-2014 | history,external,business | 大間原子力発電所（全炉心MOX、ABWR）は1995年の原子力委員会決定で国・電気事業者の支援の下に当社が取り組むものとされ、1999年に国の電源開発基本計画へ組み入れ、2008年4月に設置許可、2011年3月から工事を休止し2012年10月に再開、2014年12月に新規制基準適合性の申請を行った。着工時点の工事費は4,690億円とされる。 | S-JPOWER-G-002@【事業等のリスク】(3)大間原子力発電所計画について(support); S-JPOWER-G-008@櫻田政府参考人答弁(support) | 現在の見積工事費・運転開始見込みは本節の範囲では未確認。 |
| C-JPOWER-G-017 | fact | 2025 | business,external,finance | 大間計画は全炉心MOX技術開発部分で政府補助金を受け、沖縄電力を除く旧一般電気事業者9社と基本協定を結び適正原価等での全量受電が約されており、2025年度の長期脱炭素電源オークションに応札・落札したと記載されている。 | S-JPOWER-G-002@【事業等のリスク】(3)大間原子力発電所計画について(support) | 補助金額・落札価格・協議状況は未確認。 |
| C-JPOWER-G-018 | fact | 2023-2025 | external,business | 大間は原子力規制委員会の新規制基準適合性審査中で、2024年11月に基準津波、2025年5月に基準地震動が概ね妥当と評価された。2023年の国会答弁では敷地内活断層に係る評価の妥当性確認が大間・浜岡3・4号・敦賀2号で行われている。 | S-JPOWER-G-001@p.15 【経営方針】大間原子力(support); S-JPOWER-G-010@大島政府参考人答弁(support) | 審査完了見込み時期は未確認。 |
| C-JPOWER-G-019 | fact | FY2014 | finance,business | FY2014の電気事業設備投資67,038百万円のうち原子力は22,348百万円（約33%、算出）で、水力7,735・火力14,549を上回る最大項目だった。 | S-JPOWER-G-003@【設備投資等の概要】(support) | 原子力の大半が大間と推定されるが内訳は未確認（推論）。 |
| C-JPOWER-G-020 | fact | 2014 | history,technology,culture | 2014年3月、定期点検中に松浦火力発電所2号機（長崎県）で低圧タービンロータ落下事故が発生し、FY2014の電気事業の減収要因の一つとされた。 | S-JPOWER-G-003@p.16 【経営成績】・【事業等のリスク】(support) | 事故原因・調査結果・復旧費用は未確認。 |
| C-JPOWER-G-021 | fact | FY2014 | finance,business | FY2014の設備投資総額は146,894百万円で、うち海外事業が75,158百万円（約51%、算出）と電気事業計67,038を上回った。 | S-JPOWER-G-003@【設備投資等の概要】(support) | 海外の大半はタイ等の火力案件と記載があるが内訳は未精読。 |
| C-JPOWER-G-022 | fact | FY2024-FY2025 | finance,business | FY2024の設備投資総額は132,475百万円（発電77,995・送変電28,837・海外22,243・周辺4,545）。FY2025は188,576百万円（発電80,784・送変電44,394・海外60,226・周辺4,802）で、送変電は約54%、海外は約2.7倍に増えた（算出）。 | S-JPOWER-G-001@p.44 【設備投資等の概要】(support); S-JPOWER-G-002@【設備投資等の概要】(support) | FY2025の増加案件（GENEX買収・佐久間増強等）の内訳は未精読。 |
| C-JPOWER-G-023 | fact | FY2024-FY2025 | finance | FY2025の営業CFは224,265百万円、投資CFは△193,248百万円、現金同等物残高348,865百万円。FY2024は営業CF250,335・投資CF△122,830。 | S-JPOWER-G-002@p.4 【主要な経営指標等】(support); S-JPOWER-G-001@p.2(support) | 投資CF増の内訳（M&A等）は未精読。 |
| C-JPOWER-G-024 | fact | FY2024-FY2026 | finance,governance | 中期経営計画（2024-2026）は2026年度連結経常利益900億円、ROE5%程度、稼働資産ROIC3.5%程度を目標とし、2030年代にROE8%以上を目指す。実績のFY2025連結経常利益は1,585億円で目標を上回った。 | S-JPOWER-G-001@p.17 【経営上の目標】(support); S-JPOWER-G-002@【経営上の目標】(support) | 目標が保守的に設定されたか、一過性益かは未確認。ROE実績はFY2025 4.3%（指標欄）。 |
| C-JPOWER-G-025 | fact | FY2025 | external,business,culture | 国内発電のCO2排出量の非財務目標は2030年に2013年度比△2,250万t（△46%）、2025年度△920万t。FY2025の速報値は3,577万t（2013年度比△1,300万t）で2025年度目標を達成したと記載されている。 | S-JPOWER-G-001@p.17(support); S-JPOWER-G-002@【経営上の目標】(support) | 速報値で第三者検証の有無は未確認。 |
| C-JPOWER-G-026 | fact | 2025-03 | business,technology | 提出会社の水力は61か所・最大出力8,582,419kW、汽力は7か所・8,412,000kW（2025年3月）で、水力・汽力の最大出力は同程度である。 | S-JPOWER-G-001@【主要な設備の状況】(1)電気事業設備の概況(support) | 汽力の燃料別（石炭・その他）内訳は未確認。 |
| C-JPOWER-G-027 | fact | FY2024 | technology,business,history | 松島火力発電所は2024年度末で稼働停止し、1号機は廃止、2号機はGENESIS松島計画（石炭ガス化＋将来の水素）に向け休止している。 | S-JPOWER-G-001@p.15 【経営方針】CO2フリー水素・アンモニア戦略(support) | 計画の投資額・時期は未確認。 |
| C-JPOWER-G-028 | fact | FY2024 | external,business | 石炭火力は他化石燃料より発電量当たりCO2排出量が相対的に多く、事業リスクとして認識されていると記載されている。 | S-JPOWER-G-001@【事業等のリスク】（CO2排出に関する記述）(support) | リスク記述全体は未精読。 |
| C-JPOWER-G-029 | fact | FY2024-FY2025 | technology,finance | 研究開発費はFY2024が70億円（うち発電60億円）、FY2025が94億円（うち発電93億円）。FY2024は新事業機会の創出・トランジション推進・既存事業強化の3区分で整理されている。 | S-JPOWER-G-001@p.43 【研究開発活動】(support); S-JPOWER-G-002@【研究開発活動】(support) | 売上高比は算出可（FY2025で約0.8%）だが特許・共同研究の一覧は未取得。 |
| C-JPOWER-G-030 | fact | 2015-2025 | market,governance | 2025年3月末の大株主は日本マスタートラスト信託銀行（信託口）12.34%、カストディ銀行（信託口）5.59%、日本生命5.00%、従業員持株会2.82%等で上位10名計37.01%。2015年3月末の最大は信託口4.96%で、政府・特定事業会社が支配株主として現れていない。 | S-JPOWER-G-001@【大株主の状況】(support); S-JPOWER-G-003@【大株主の状況】(support) | 信託口の実質保有者は未確認。外国人持株比率は未取得。 |
| C-JPOWER-G-031 | fact | 2004-2026 | market | 東京証券取引所に上場した2004年10月以降の月次株価（9513.T）は初月終値1,979円から2026年12月4日に4,150円で、配当抜き年率3.4%、2007年1月から2020年10月の最大下落率は△76.5%。 | S-CORE-004@RUN-CORE-MARKET-001/summary.csv 該当行（M-CORE-013〜016）(support) | Yahoo Finance由来で月次・分割配当調整の扱いに限界。 |
| C-JPOWER-G-032 | fact | FY2021-FY2025 | market,finance | 有報記載の株価収益率は2022年3月期4.6倍、2023年3月期3.4倍、2024年3月期5.9倍、2025年3月期5.0倍、2026年3月期13.3倍で、FY2025に大きく上昇した。 | S-JPOWER-G-002@p.4 【主要な経営指標等】(support) | 年度末株価と当期EPSから算出された開示値。EPS低下の影響が大きい（純利益減少）。 |
| C-JPOWER-G-033 | fact | FY2010-FY2025 | finance,market | 提出会社の1株当たり配当は2011年3月期〜2017年3月期に年70円、2018年3月期〜2022年3月期に年75円、2023年3月期90円、2024年3月期以降100円で、2025年3月期（FY2024）の配当性向は19.6%、2026年3月期（FY2025）は32.9%。 | S-JPOWER-G-003@p.3(support); S-JPOWER-G-004@p.3(support); S-JPOWER-G-005@p.3(support); S-JPOWER-G-002@p.4(support) | 配当政策の文言（方針）は未精読。 |
| C-JPOWER-G-034 | fact | FY2025 | finance | FY2025の親会社株主に帰属する当期純利益は58,537百万円で、FY2024の92,469百万円から約37%減少した一方、経常利益は140,095→158,532百万円に増加した。 | S-JPOWER-G-002@p.4 【主要な経営指標等】(support) | 減益要因（特別損失・税金等）は未精読で未確認。 |
| C-JPOWER-G-035 | fact | FY2022 | finance,external | FY2022（2023年3月期）の連結売上高は1,841,922百万円と前後年度（1,084,621／1,257,998）より突出し、経常利益も170,792百万円で最大だった。 | S-JPOWER-G-002@p.4 【主要な経営指標等】(support) | 燃料価格高騰・卸電力価格の影響と推測されるが要因記述は未精読（推論は未確認）。 |
| C-JPOWER-G-036 | fact | FY2010-FY2025 | finance | 連結の自己資本比率はFY2010の20.7%、FY2014の25.9%から、FY2025は37.6%へ上昇した。 | S-JPOWER-G-003@p.2(support); S-JPOWER-G-002@p.4(support) | 増資（2014年）・利益蓄積・評価差額の寄与は分解していない。 |
| C-JPOWER-G-037 | fact | FY2014 | finance,market | 2014年度に発行済株式数が166,569千株から183,051千株へ、資本金が152,449百万円から180,502百万円へ増えた。 | S-JPOWER-G-003@p.3 提出会社の経営指標等(support) | 増資の形態（公募・第三者割当）と使途は未確認。 |
| C-JPOWER-G-038 | fact | FY2014-FY2025 | employment,governance | 提出会社の従業員数は2,366人（FY2014）、2,449人（FY2019）から1,722人（FY2020）へ段差を持って減り、FY2024は1,899人、FY2025は1,994人。連結は7,285人（FY2014）〜7,127人（FY2024）、7,202人（FY2025）で概ね横ばい。 | S-JPOWER-G-003@p.3(support); S-JPOWER-G-005@p.3(support); S-JPOWER-G-001@p.3(support); S-JPOWER-G-002@p.4(support) | 従業員数は就業人員で出向人員（FY2024は1,153人）を含まない。 |
| C-JPOWER-G-039 | inference | FY2019-FY2020 | employment,history,governance | FY2019からFY2020の提出会社従業員の約730人の段差は、2020年4月の送配電部門の法的分離（送変電事業の子会社化）による人員の移動と整合的であるが、人員の移転先・人数を直接確認した記述は読んでいない。 | S-JPOWER-G-005@p.3 提出会社従業員数（2,449→1,722）(support); S-JPOWER-G-001@p.5 沿革(support) | 移転人数の直接の根拠は未確認。 |
| C-JPOWER-G-040 | fact | FY2014-FY2025 | employment,business | 連結従業員の部門別は、FY2014は電気事業2,339・電力周辺関連3,981・海外744・その他221、FY2024は発電4,795・送変電280・電力周辺関連1,266・海外668・その他118、FY2025は発電4,815・送変電299・電力周辺関連1,305・海外668・その他115。 | S-JPOWER-G-003@p.11 連結会社の状況(support); S-JPOWER-G-001@p.11(support); S-JPOWER-G-002@p.80(support) | FY2014とFY2024以降はセグメント区分が異なり直接比較できない（電気事業には現行の発電・送変電と周辺の一部が含まれるか未確認）。 |
| C-JPOWER-G-041 | fact | FY2014-FY2025 | employment,mid,senior | 提出会社の平均年齢・平均勤続・平均年間給与は、FY2014が41.0歳・19.9年・7,708,600円（管理職等は算定対象外）、FY2024が41.4歳・18.6年・11,170,431円、FY2025が41.6歳・18.5年・11,883,541円（前年比+6.4%）。 | S-JPOWER-G-003@p.11(support); S-JPOWER-G-001@p.11(support); S-JPOWER-G-002@p.80(support) | FY2014の給与は管理職等を除外しており、直接比較できない。 |
| C-JPOWER-G-042 | fact | FY2024-FY2025 | employment,young,senior | 提出会社の女性管理職比率はFY2024で1.7%、FY2025で2.2%。2025年4月入社の新卒に占める女性は22%（目標20%以上）。2025年3月末の平均年齢は男性42.0歳、女性34.6歳で、男女の賃金差異（全労働者）は60.1%（FY2024）、61.1%（FY2025）。 | S-JPOWER-G-001@p.12 (4)(support); S-JPOWER-G-002@【従業員の状況等】(4)(support) | 賃金差異は女性賃金の男性比（%表記）。人員構成差が主因と注記されている。 |
| C-JPOWER-G-043 | fact | FY2024 | young,mid,employment,culture | 人材育成はCDP（人財要件・ローテーション・キャリア形成支援制度）で行い、キャリアを「基礎知識・技術習得期」「エキスパート期」「プロフェッショナル期」の3段階とし、勤務箇所のローテーションを通じて能力習得を促進し、事業部門・グループ会社を超えた横断的CDPで機動的な人財配置を目指すと記載されている。 | S-JPOWER-G-001@p.24-25 【人的資本】人財育成(support) | 運用実態（ローテーション頻度・昇進年次）は未確認。公式記述のみ。 |
| C-JPOWER-G-044 | fact | FY2024 | senior,employment | 65歳定年制を目指し段階的に定年年齢を引き上げ、継続雇用・グループ内就労先紹介の人財登録制度と合わせ70歳まで就労可能な仕組みを整備済みと記載されている。 | S-JPOWER-G-001@p.25 【人的資本】高齢者活用(support) | 実際の継続雇用比率・技術継承の実績は未取得。 |
| C-JPOWER-G-045 | fact | FY2014-FY2024 | employment,culture | 電源開発関連労働組合総連合の組合員数は3,974人（2025年3月）、FY2014は3,875人で、労使関係について特に記載すべき事項はないとされている。 | S-JPOWER-G-001@p.11(support); S-JPOWER-G-003@p.11(support) | 組合の連結内加入範囲は未確認。 |
| C-JPOWER-G-046 | fact | 2022 | young,employment,culture | 2022年度向け採用の募集職種は事務系グローバル社員と技術系グローバル社員（電気・通信、機械、化学、原子力、土木、建築、機械（鋼構造））で、求める人物像は「困難に知恵と勇気を持って挑戦し、粘り抜き勝ち抜く人財」。 | S-JPOWER-G-011@1頁全体(support) | 古い紹介票（2022年度）。現行区分・初期配属・研修は未確認。 |
| C-JPOWER-G-047 | fact | 2009-2026 | leaders,governance | 直近の社長は北村雅良（2009-2016、企画部長・取締役企画部長の経験）、渡部肇史（2016-2023、経営企画部長の経験）、菅野等（2023-2026、設備企画部長・開発計画部長・経営企画部長の経験）、加藤英彰（2026年4月就任、経営企画部長の経験）で、4代連続で企画系部門長経験者である。 | S-JPOWER-G-003@【役員の状況】(support); S-JPOWER-G-002@【役員の状況】(support); S-JPOWER-G-001@【役員の状況】(support) | 実在の氏名は法定開示された役員のみ。それ以前の歴代社長は未取得。 |
| C-JPOWER-G-048 | fact | 2015-2026 | leaders,governance,senior | 副社長級には土木建築部長（現副社長）、火力発電部長（FY2014の副社長）、エンジニアリング事業部長（FY2014の会長）等の技術系部門長経験者が含まれ、社長は企画系、副社長は技術系部門出身が併存している。 | S-JPOWER-G-002@【役員の状況】(support); S-JPOWER-G-003@【役員の状況】(support) | 全役員の出身部門の網羅ではなく、読めた範囲の抜粋。 |
| C-JPOWER-G-049 | inference | 2009-2026 | leaders,governance | 4代連続の企画系社長という事実は、経営判断（民営化、制度改革、資本配分）の権限が企画部門に集まる経路を示唆するが、人事決定過程を直接確認する資料は読んでいないため推論に留まる。 | S-JPOWER-G-002@【役員の状況】(support); S-JPOWER-G-003@【役員の状況】(support) | 社長選任の決定手続・指名委員会の議事は未取得。 |
| C-JPOWER-G-050 | fact | 2025-2026 | governance | 当社は監査等委員会設置会社で、2025年6月の役員16名中女性1名（6.3%）、2026年6月は14名中1名（7.1%）。社外取締役には金融機関出身者や外国での勤務経歴を持つ者を含む。 | S-JPOWER-G-001@【コーポレート・ガバナンスの状況等】・【役員の状況】(support); S-JPOWER-G-002@【役員の状況】(support) | 取締役会の構成・諮問委員会の運用は未精読。 |
| C-JPOWER-G-051 | fact | FY2024 | governance,culture | サステナビリティの重要事項は取締役会が決定し、社長執行役員がESG経営推進の責任者を務める体制で、2023年度から役員の業績連動報酬の指標にサステナビリティ関連が組み込まれたと記載されている。 | S-JPOWER-G-001@【サステナビリティに関する考え方及び取組】(1)ガバナンス(support) | 指標の具体的配分は未確認。 |
| C-JPOWER-G-052 | fact | FY2024-FY2025 | business,finance,governance | FY2024は米国ガス火力の持分売却と、豪州再エネ会社（GENEX、2024年7月）の子会社化・インドネシア水力への出資参画を行い、2025年4月に国際事業本部をアジア・米州オセアニア・欧州中東の3部体制に再編した。 | S-JPOWER-G-001@p.14 【経営方針】海外事業(support); S-JPOWER-G-002@p.5 沿革(support) | 売却益・買収額は未確認。 |
| C-JPOWER-G-053 | fact | FY2025 | external | 政策環境として、第7次エネルギー基本計画（2025年2月）、GX推進法改正に伴う2026年度からのGX-ETS義務参加（CO2直接排出10万t/年以上）が事業環境として記載されている。 | S-JPOWER-G-002@【経営方針】(2)(support); S-JPOWER-G-001@p.13(support) | 規制の財務影響額は未確認。 |
| C-JPOWER-G-054 | fact | 1965-2025 | technology,business,history | 佐久間周波数変換所は東西日本をつなぐ設備として1965年に運転開始し、現在は増強計画を推進して電力ネットワーク増強への貢献を事業機会として位置付けている。 | S-JPOWER-G-001@p.4-5, p.15(support) | 増強計画の規模・投資額は未確認。 |
| C-JPOWER-G-055 | fact | 不明 | supplement,history | 電源開発と電気化学工業の歴史的展開と流域社会の再編成に関する学術研究課題が存在することをCiNiiの書誌メタデータで確認した（内容は未読）。 | S-JPOWER-G-012@検索結果メタデータ(context) | 本文未読のため結論は採用しない。社史（電源開発三十年史等）の書誌確認は未完。 |
| C-JPOWER-G-056 | interpretation | FY2024-FY2025 | business,finance,culture | 公式の方針（カーボンニュートラルアセット中心への転換）と実際の行動には、再エネ・海外・送変電への投資増（FY2025設備投資188,576百万円のうち送変電44,394・海外60,226で合計約55.5%、算出）と同時に、石炭火力（汽力8.4GW）を保有し大間原子力に資源を投入し続ける面が併存している。 | S-JPOWER-G-002@【設備投資等の概要】・【経営方針】(support); S-JPOWER-G-001@p.15, p.45(support) | 再エネ向け投資の電源種別内訳が未取得のため、資本配分の「再エネ比率」は算出できない。 |
| C-PWR-G-017 | fact | FY2014〜FY2025 |  | J-POWERの海外事業設備投資は、FY2014 752億円（総額1,469億円の51.2%）、FY2018 47億円（同1,078億円の4.4%）、FY2021 393億円（同1,321億円の29.7%）、FY2024 222億円（16.8%）、FY2025 602億円（31.9%）であった。 | S-JPOWER-G-004@【設備投資等の概要】(support); S-JPOWER-G-005@【設備投資等の概要】(support) | FY2021以前は送変電が電気事業に含まれ、海外＋送変電比率の連続系列は作れない。 |
| C-PWR-G-018 | fact | FY2014〜FY2024 |  | J-POWERのセグメント利益は、電気事業がFY2014 333億円・FY2018 149億円・FY2021 266億円、海外事業がFY2014 159億円・FY2018 292億円・FY2021 220億円であり、海外がFY2018に電気事業を上回った（2016年制度改革直後）一方、FY2024には発電685億円が海外345億円を上回った。 | S-JPOWER-G-003@経営成績（セグメント別）(support); S-JPOWER-G-004@経営成績（セグメント別）(support); S-JPOWER-G-005@経営成績（セグメント別）(support) | FY2024からセグメント区分変更（発電／送変電）。為替・一過性要因は未調整。 |
| C-PWR-G-019 | fact | FY2014〜FY2024 | measurement_regime_change | J-POWER提出会社の平均年間給与は、FY2014・FY2018・FY2021の有報では「管理職等は算定対象に含まれておりません」と注記され（7,708,600円、7,980,312円、7,939,362円）、FY2024有報（11,170,431円）ではこの除外注記がない。分社（2020年4月）を挟むFY2018→FY2021は同一基準で0.5%減少した。 | S-JPOWER-G-003@従業員の状況 注3(support); S-JPOWER-G-004@従業員の状況 注3(support); S-JPOWER-G-005@従業員の状況 注3(support); S-JPOWER-G-001@従業員の状況 注3(support) | 算定基準変更の年度（FY2022またはFY2023）は未確認。FY2019・FY2020の値は未取得。 |
| C-PWR-G-020 | fact | FY2018〜FY2024 |  | J-POWERの連結従業員数はFY2019 7,262人→FY2020 7,156人（△1.5%）で、提出会社の就業人員から除外される出向人員等はFY2018 629人→FY2021 1,241人→FY2024 1,153人に増えた。 | S-JPOWER-G-005@主要な経営指標等の推移・従業員の状況 注1(support); S-JPOWER-G-004@従業員の状況 注1(support); S-JPOWER-G-001@従業員の状況 注1(support) | 出向先の内訳（送変電子会社か否か）は未確認。 |
| C-PWR-G-028 | inference | FY2010〜FY2014 |  | 推論：J-POWERは連結自己資本比率20.7%（FY2010）〜25.9%（FY2014）の低位でも、FY2014に設備投資の51%（752億円）を海外事業へ自社投資しており、低自己資本比率が自社成長投資を抑制するという関係は同業の公的資本の入っていない会社では観察されない。 | S-JPOWER-G-003@【設備投資等の概要】・主要な経営指標等の推移(support) | 海外投資の資金源（プロジェクトファイナンス等）は未確認。業態（卸）がTEPCOと異なる。 |
| C-JPOWER-GR-001 | fact | FY2013〜FY2025 | finance,business | 海外事業のセグメント利益（経常利益ベース・消去前）は、FY2013 52百万円、FY2014 15,990、FY2015 11,483、FY2016 31,229、FY2017 40,528、FY2018 29,284、FY2020 30,883、FY2021 22,017、FY2022 22,692、FY2023 44,305、FY2024 34,503、FY2025 94,856百万円で、報告セグメント合計に占める比率（算出）はFY2013 0.1%、FY2014 27.1%、FY2015 19.6%、FY2016 45.2%、FY2017 38.8%、FY2018 40.6%、FY202 | S-JPOWER-G-003@セグメント情報（セグメント利益）（前連結会計年度・当連結会計年度）(support); S-JPOWER-GR-001@セグメント情報（セグメント利益）(support); S-JPOWER-GR-002@セグメント情報（セグメント利益）(support); S-JPOWER-GR-003@セグメント情報（セグメント利益）(support); S-JPOWER-G-004@セグメント情報（セグメント利益）(support); S-JPOWER-G-005@セグメント情報（セグメント利益）（前連結会計年度・当連結会計年度）(support); S-JPOWER-GR-004@セグメント情報（セグメント利益）(support); S-JPOWER-GR-005@セグメント情報（セグメント利益）(support); S-JPOWER-G-001@p.119 セグメント情報（セグメント利益）(support); S-JPOWER-G-002@p.119 セグメント情報（セグメント利益）(support) | FY2012・FY2019は未取得。FY2024に報告セグメントを変更（電気事業→発電・送変電）。比率は消去前合計に対する算出値。 |
| C-JPOWER-GR-002 | fact | FY2015〜FY2023 | finance,business | 海外事業の設備投資は、FY2015 11,472百万円（総計126,354の9.1%）、FY2016 1,358（同105,837の1.3%）、FY2017 5,018（同98,716の5.1%）、FY2022 12,964（同121,806の10.6%）、FY2023 3,842（同119,808の3.2%）で、FY2014の51.2%は単年の突出だった（比率は算出）。 | S-JPOWER-GR-001@【設備投資等の概要】(support); S-JPOWER-GR-002@【設備投資等の概要】(support); S-JPOWER-GR-003@【設備投資等の概要】(support); S-JPOWER-GR-004@【設備投資等の概要】(support); S-JPOWER-GR-005@【設備投資等の概要】(support) | FY2019〜FY2020は未取得。総計は消去後。案件別内訳は未精読。 |
| C-JPOWER-GR-003 | fact | FY2015〜FY2023 | business,finance,external | 有報の経営成績説明は海外事業利益の変化を次のように説明している：FY2015はノンセンガス火力の通年稼働とウタイガス火力の営業運転開始で販売電力量+60.1%だが為替差損等でセグメント利益28.2%減（114億円）、FY2016はウタイガス火力（2015年6月・12月運開）の通年稼働と為替差損の解消等で172.0%増（312億円）、FY2017は為替差益・円安による換算の影響等で29.8%増（405億円）、FY2022は米国ジャクソン火力の営業運転開始（2022年5月）等で3.1%増（226億円、2022年12月の米国寒波による設備トラブルの減益を含む）、FY2023は持分法投資利益の増加や為 | S-JPOWER-GR-001@【経営成績等の状況】セグメント別（海外事業）(support); S-JPOWER-GR-002@同（海外事業）(support); S-JPOWER-GR-003@同（海外事業）(support); S-JPOWER-GR-004@同（海外事業）(support); S-JPOWER-GR-005@同（海外事業）(support) | 会社自身の要因説明であり、要因別の金額分解はない。FY2024・FY2025の海外利益変化の要因説明は未精読（FY2025の+175%は一過性益の有無を含め未確認）。 |
| C-JPOWER-GR-004 | fact | FY2022〜FY2023 | finance,external,business | FY2022の過去最高の連結経常利益（170,792百万円）は、電気事業のセグメント利益545億円（+104.6%、電力販売価格の上昇による）と、電力周辺関連事業928億円（+259.3%、豪州連結子会社の石炭販売価格上昇による売上増）によるもので、海外事業は226億円にとどまった。FY2023は電力周辺関連533億円（−42.5%、石炭販売価格の低下）、電気事業219億円（−59.7%）へ減少した。 | S-JPOWER-GR-004@【経営成績等の状況】セグメント別（電気事業・電力周辺関連事業・海外事業）、セグメント情報（セグメント利益）(support); S-JPOWER-GR-005@同、セグメント情報（セグメント利益）(support) | 電力周辺関連事業には石炭販売以外（設備の運転保守等）も含まれ、石炭販売分の利益額は分離されていない。 |
| C-JPOWER-GR-005 | fact | FY2016 | finance,external | FY2016の電気事業のセグメント利益は、燃料価格・火力利用率の低下による売上減少に加え退職給付費用の増加等により、前年比31.1%減の222億円となった（2016年4月の卸規制撤廃の初年度）。 | S-JPOWER-GR-002@【経営成績等の状況】セグメント別（電気事業）(support) | 制度改革そのものの減益寄与は記載されていない。 |
| C-JPOWER-GR-006 | fact | FY2015〜FY2023 | employment,measurement_regime_change | 提出会社の平均年間給与は、FY2022（第71期）まで「管理職等は算定対象に含まれておりません」と注記され、FY2015 7,474,772円、FY2016 7,520,905円、FY2017 7,609,496円、FY2022 8,045,816円。FY2023（第72期）有報で「当事業年度より、管理職を含めて算定することといたしました」と注記され10,459,535円となった。算定基準の変更年度はFY2023である。 | S-JPOWER-GR-001@【従業員の状況】(2)提出会社 注3(support); S-JPOWER-GR-002@同 注3(support); S-JPOWER-GR-003@同 注3(support); S-JPOWER-GR-004@同 注3(support); S-JPOWER-GR-005@同 注3(support) | 平均年齢・職種構成の調整はしていない。FY2019〜FY2020の値は未取得。 |
| C-JPOWER-GR-007 | fact | FY2015〜FY2025 | employment,governance | 提出会社の就業人員から除外される出向人員等は、FY2015 726人、FY2016 684人、FY2017 663人、FY2022 1,178人、FY2023 1,198人、FY2025 1,160人。 | S-JPOWER-GR-001@【従業員の状況】(2) 注1(support); S-JPOWER-GR-002@同 注1(support); S-JPOWER-GR-003@同 注1(support); S-JPOWER-GR-004@同 注1(support); S-JPOWER-GR-005@同 注1(support); S-JPOWER-G-002@【従業員の状況】(2) 注1(support) | 出向先の内訳（送変電子会社・海外・その他）は記載がなく未確認。 |
| C-JPOWER-GR-008 | inference | FY2015〜FY2025 | employment,governance,history | 提出会社の就業人員と出向人員等の合計はFY2015〜FY2018に3,070〜3,086人、FY2021〜FY2025に2,994〜3,154人で、送変電の法的分離（2020年4月）を挟むFY2018→FY2021の変化は−1.6%（3,074→3,026人、算出）にとどまる。分離時の提出会社就業人員の段差（2,449→1,722人）は、主として在籍を保ったままの出向への区分移動と整合的である。 | S-JPOWER-G-004@【従業員の状況】(2)・注1(support); S-JPOWER-G-005@【従業員の状況】(2)・注1(support); S-JPOWER-GR-004@【従業員の状況】(2)・注1(support); S-JPOWER-GR-005@同(support); S-JPOWER-G-001@同(support); S-JPOWER-G-002@同(support) | FY2019・FY2020の出向人員等が未取得のため分離年度そのものの内訳は確認していない。出向先が送変電子会社かは未確認（推論）。転籍者の有無も未確認。 |
| C-JPOWER-GR-009 | fact | FY2010〜FY2025 | finance | 連結自己資本比率はFY2010 20.7%、FY2011 20.2%、FY2012 20.9%、FY2013 21.6%、FY2014 25.9%、FY2015 26.2%、FY2016 27.8%、FY2017 29.7%、FY2018 28.8%、FY2019 28.8%、FY2020 28.5%、FY2021 29.9%、FY2022 32.3%、FY2023 35.0%、FY2024 36.4%、FY2025 37.6%で、前年差の最大低下はFY2018の−0.9pt、最大上昇は増資のあったFY2014の+4.3ptだった（差は算出）。 | S-JPOWER-G-003@【主要な経営指標等の推移】連結(support); S-JPOWER-G-004@同(support); S-JPOWER-GR-005@同(support); S-JPOWER-G-002@同(support) | 増資・利益蓄積・その他包括利益の寄与は分解していない。 |
| C-JPOWER-GR-010 | fact | FY2010〜FY2025 | employment | 連結従業員数（就業人員）はFY2010 6,774人、FY2011 6,983人、FY2012 7,156人、FY2013 7,262人と増えた後、FY2013〜FY2025は7,078〜7,285人の範囲にある。提出会社はFY2010 2,299人〜FY2019 2,449人、FY2020 1,722人、FY2021 1,785人、FY2022 1,816人、FY2023 1,862人。 | S-JPOWER-G-003@【主要な経営指標等の推移】(support); S-JPOWER-GR-003@同(support); S-JPOWER-GR-005@同(support); S-JPOWER-G-002@同(support) | 就業人員で出向人員等を含まない（提出会社）。 |
| C-JPOWER-GR-011 | fact | FY2015 | finance,technology | FY2015の設備投資は総計126,354百万円で、電気事業計119,210（うち火力58,421、水力18,344、原子力13,745、新エネルギー等12,859、送変電8,090）、海外事業11,472だった。送変電は総計の6.4%（算出）。 | S-JPOWER-GR-001@【設備投資等の概要】(support) | FY2016以降は電源種別の内訳を開示していない（セグメント別のみ）。 |
| C-JPOWER-GR-012 | interpretation | FY2013〜FY2020 | finance,business,external | 海外利益構成比の2016年前後の段差（改革前FY2013〜FY2015平均15.6%、改革後FY2017〜FY2020平均42.7%）は、分子（タイのガス火力IPPの運開・通年稼働：C-JPOWER-GR-003）と分母（電気事業利益のFY2016・FY2018の減少：C-JPOWER-GR-005）の同時変化の産物であり、制度改革単独の効果とも、案件サイクル単独の効果とも識別できない。 | S-JPOWER-GR-001@経営成績（海外・電気）(support); S-JPOWER-GR-002@経営成績（海外・電気）(support); S-JPOWER-G-004@セグメント情報（セグメント利益）(support) | 時期が制度改革と重なる少標本（各3年）。FY2012・FY2019未取得。RUN-JPOWER-GR-01 B。 |
| C-JPOWER-GR-013 | fact | FY2022 | employment,culture | 提出会社の女性管理職比率はFY2022で1.4%、男女の賃金の差異（全労働者、女性賃金の男性比）は57.6%、電源開発関連労働組合総連合の組合員数は3,910人（2023年3月）。 | S-JPOWER-GR-004@【従業員の状況】(3)(4)(support) | 比率の算定は女活法ベース。 |
| C-JPOWER-GR-014 | fact | 2004-2026 | market | 9513.Tの年末月終値（分割調整済み・配当調整なし）は2006年5,420円が上場後の年末最高、2011年2,024円、2014年4,310円、2021年1,501円が上場後の年末最低、2025年3,284円で、2026年12月4日は4,150円。 | S-CORE-004@evidence/model_runs/RUN-CORE-MARKET-001/annual_close.csv 951(support) | 二次データ。配当込みの総収益は算出していない。 |
| C-JPOWER-GR-015 | fact | FY2023 | finance,governance | FY2023のセグメント利益は、新区分への組替後で発電事業20,374・送変電事業7,306・電力周辺関連事業47,174・海外事業44,305百万円と開示されている（旧区分では電気事業21,988・電力周辺関連53,353）。 | S-JPOWER-GR-005@セグメント情報（報告セグメントの変更等に関する事項）(support) | 組替の詳細（周辺事業からの移動分）は未精読。 |

## 数値（226）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-013 | share_price_first_available_monthly_close | 2004-10-31 | 1979.17 | JPY | listed share (ticker 9513.T) | S-CORE-004@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-014 | share_price_latest_monthly_close | 2026-12-04 | 4150.0 | JPY | listed share (ticker 9513.T) | S-CORE-004@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-015 | share_price_max_drawdown_monthly | 2007-01-31→2020-10-31 | -0.7648 | ratio | listed share (ticker 9513.T) | S-CORE-004@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-016 | share_price_cagr_ex_dividend | 2004-10-31〜2026-12-04 | 0.0341 | ratio/yr | listed share (ticker 9513.T) | S-CORE-004@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-JPOWER-G-001 | consolidated_revenue | FY2010 (2010-04-01〜2011-03-31) | 635975 | 百万円 | 連結 | S-JPOWER-G-003@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-002 | consolidated_ordinary_profit | FY2010 (2010-04-01〜2011-03-31) | 56322 | 百万円 | 連結 | S-JPOWER-G-003@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-003 | consolidated_revenue | FY2011 (2011-04-01〜2012-03-31) | 654600 | 百万円 | 連結 | S-JPOWER-G-003@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-004 | consolidated_ordinary_profit | FY2011 (2011-04-01〜2012-03-31) | 36619 | 百万円 | 連結 | S-JPOWER-G-003@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-005 | consolidated_revenue | FY2012 (2012-04-01〜2013-03-31) | 656056 | 百万円 | 連結 | S-JPOWER-G-003@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-006 | consolidated_ordinary_profit | FY2012 (2012-04-01〜2013-03-31) | 44825 | 百万円 | 連結 | S-JPOWER-G-003@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-007 | consolidated_revenue | FY2013 (2013-04-01〜2014-03-31) | 706835 | 百万円 | 連結 | S-JPOWER-G-003@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-008 | consolidated_ordinary_profit | FY2013 (2013-04-01〜2014-03-31) | 40077 | 百万円 | 連結 | S-JPOWER-G-003@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-009 | consolidated_revenue | FY2014 (2014-04-01〜2015-03-31) | 750627 | 百万円 | 連結 | S-JPOWER-G-003@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-010 | consolidated_ordinary_profit | FY2014 (2014-04-01〜2015-03-31) | 59350 | 百万円 | 連結 | S-JPOWER-G-003@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-011 | consolidated_revenue | FY2015 (2015-04-01〜2016-03-31) | 780072 | 百万円 | 連結 | S-JPOWER-G-004@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-012 | consolidated_ordinary_profit | FY2015 (2015-04-01〜2016-03-31) | 58538 | 百万円 | 連結 | S-JPOWER-G-004@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-013 | consolidated_revenue | FY2016 (2016-04-01〜2017-03-31) | 744402 | 百万円 | 連結 | S-JPOWER-G-004@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-014 | consolidated_ordinary_profit | FY2016 (2016-04-01〜2017-03-31) | 67150 | 百万円 | 連結 | S-JPOWER-G-004@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-015 | consolidated_revenue | FY2017 (2017-04-01〜2018-03-31) | 856252 | 百万円 | 連結 | S-JPOWER-G-004@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-016 | consolidated_ordinary_profit | FY2017 (2017-04-01〜2018-03-31) | 102476 | 百万円 | 連結 | S-JPOWER-G-004@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-017 | consolidated_revenue | FY2018 (2018-04-01〜2019-03-31) | 897366 | 百万円 | 連結 | S-JPOWER-G-004@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-018 | consolidated_ordinary_profit | FY2018 (2018-04-01〜2019-03-31) | 68539 | 百万円 | 連結 | S-JPOWER-G-004@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-019 | consolidated_revenue | FY2019 (2019-04-01〜2020-03-31) | 913775 | 百万円 | 連結 | S-JPOWER-G-005@p.2 連結経営指標等 | J-GAAP・原値・名目（FY2020以降は収益認識基準適用後） |
| M-JPOWER-G-020 | consolidated_ordinary_profit | FY2019 (2019-04-01〜2020-03-31) | 78085 | 百万円 | 連結 | S-JPOWER-G-005@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-021 | consolidated_revenue | FY2020 (2020-04-01〜2021-03-31) | 909144 | 百万円 | 連結 | S-JPOWER-G-005@p.2 連結経営指標等 | J-GAAP・原値・名目・収益認識基準適用後 |
| M-JPOWER-G-022 | consolidated_ordinary_profit | FY2020 (2020-04-01〜2021-03-31) | 60903 | 百万円 | 連結 | S-JPOWER-G-005@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-023 | consolidated_revenue | FY2021 (2021-04-01〜2022-03-31) | 1084621 | 百万円 | 連結 | S-JPOWER-G-002@p.4 連結経営指標等 | J-GAAP・原値・名目・遡及適用後 |
| M-JPOWER-G-024 | consolidated_ordinary_profit | FY2021 (2021-04-01〜2022-03-31) | 72846 | 百万円 | 連結 | S-JPOWER-G-002@p.4 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-025 | consolidated_revenue | FY2022 (2022-04-01〜2023-03-31) | 1841922 | 百万円 | 連結 | S-JPOWER-G-002@p.4 連結経営指標等 | J-GAAP・原値・名目・遡及適用後 |
| M-JPOWER-G-026 | consolidated_ordinary_profit | FY2022 (2022-04-01〜2023-03-31) | 170792 | 百万円 | 連結 | S-JPOWER-G-002@p.4 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-027 | consolidated_revenue | FY2023 (2023-04-01〜2024-03-31) | 1257998 | 百万円 | 連結 | S-JPOWER-G-002@p.4 連結経営指標等 | J-GAAP・原値・名目・遡及適用後 |
| M-JPOWER-G-028 | consolidated_ordinary_profit | FY2023 (2023-04-01〜2024-03-31) | 118535 | 百万円 | 連結 | S-JPOWER-G-002@p.4 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-029 | consolidated_revenue | FY2024 (2024-04-01〜2025-03-31) | 1316674 | 百万円 | 連結 | S-JPOWER-G-002@p.4 連結経営指標等 | J-GAAP・原値・名目・遡及適用後 |
| M-JPOWER-G-030 | consolidated_ordinary_profit | FY2024 (2024-04-01〜2025-03-31) | 140095 | 百万円 | 連結 | S-JPOWER-G-002@p.4 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-031 | consolidated_revenue | FY2025 (2025-04-01〜2026-03-31) | 1182260 | 百万円 | 連結 | S-JPOWER-G-002@p.4 連結経営指標等 | J-GAAP・原値・名目・遡及適用後 |
| M-JPOWER-G-032 | consolidated_ordinary_profit | FY2025 (2025-04-01〜2026-03-31) | 158532 | 百万円 | 連結 | S-JPOWER-G-002@p.4 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-033 | net_income_attributable | FY2010 (2010-04-01〜2011-03-31) | 19583 | 百万円 | 連結 | S-JPOWER-G-003@p.2 連結経営指標等 | J-GAAP・原値・名目（当期純利益） |
| M-JPOWER-G-034 | net_income_attributable | FY2011 (2011-04-01〜2012-03-31) | 16113 | 百万円 | 連結 | S-JPOWER-G-003@p.2 連結経営指標等 | J-GAAP・原値・名目（当期純利益） |
| M-JPOWER-G-035 | net_income_attributable | FY2012 (2012-04-01〜2013-03-31) | 29808 | 百万円 | 連結 | S-JPOWER-G-003@p.2 連結経営指標等 | J-GAAP・原値・名目（当期純利益） |
| M-JPOWER-G-036 | net_income_attributable | FY2013 (2013-04-01〜2014-03-31) | 28694 | 百万円 | 連結 | S-JPOWER-G-003@p.2 連結経営指標等 | J-GAAP・原値・名目（当期純利益） |
| M-JPOWER-G-037 | net_income_attributable | FY2014 (2014-04-01〜2015-03-31) | 43206 | 百万円 | 連結 | S-JPOWER-G-003@p.2 連結経営指標等 | J-GAAP・原値・名目（当期純利益） |
| M-JPOWER-G-038 | net_income_attributable | FY2021 (2021-04-01〜2022-03-31) | 69687 | 百万円 | 連結 | S-JPOWER-G-002@p.4 連結経営指標等 | J-GAAP・原値・名目（親会社株主帰属） |
| M-JPOWER-G-039 | net_income_attributable | FY2022 (2022-04-01〜2023-03-31) | 113689 | 百万円 | 連結 | S-JPOWER-G-002@p.4 連結経営指標等 | J-GAAP・原値・名目（親会社株主帰属） |
| M-JPOWER-G-040 | net_income_attributable | FY2023 (2023-04-01〜2024-03-31) | 77774 | 百万円 | 連結 | S-JPOWER-G-002@p.4 連結経営指標等 | J-GAAP・原値・名目（親会社株主帰属） |
| M-JPOWER-G-041 | net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 92469 | 百万円 | 連結 | S-JPOWER-G-002@p.4 連結経営指標等 | J-GAAP・原値・名目（親会社株主帰属） |
| M-JPOWER-G-042 | net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 58537 | 百万円 | 連結 | S-JPOWER-G-002@p.4 連結経営指標等 | J-GAAP・原値・名目（親会社株主帰属） |
| M-JPOWER-G-043 | total_assets | FY2010 (2010-04-01〜2011-03-31) | 2012386 | 百万円 | 連結 | S-JPOWER-G-003@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-044 | total_assets | FY2014 (2014-04-01〜2015-03-31) | 2659149 | 百万円 | 連結 | S-JPOWER-G-003@p.2 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-045 | total_assets | FY2021 (2021-04-01〜2022-03-31) | 3066233 | 百万円 | 連結 | S-JPOWER-G-002@p.4 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-046 | total_assets | FY2025 (2025-04-01〜2026-03-31) | 3739701 | 百万円 | 連結 | S-JPOWER-G-002@p.4 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-047 | equity_ratio | FY2010 (2010-04-01〜2011-03-31) | 20.7 | % | 連結 | S-JPOWER-G-003@連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-048 | equity_ratio | FY2014 (2014-04-01〜2015-03-31) | 25.9 | % | 連結 | S-JPOWER-G-003@連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-049 | equity_ratio | FY2021 (2021-04-01〜2022-03-31) | 29.9 | % | 連結 | S-JPOWER-G-002@連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-050 | equity_ratio | FY2025 (2025-04-01〜2026-03-31) | 37.6 | % | 連結 | S-JPOWER-G-002@連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-051 | roe | FY2025 (2025-04-01〜2026-03-31) | 4.3 | % | 連結 | S-JPOWER-G-002@p.4 連結経営指標等 | J-GAAP・原値・名目 |
| M-JPOWER-G-052 | employees_consolidated | FY2014 (2014-04-01〜2015-03-31) | 7285 | 人 | 連結 | S-JPOWER-G-003@p.2/p.11 | 就業人員 |
| M-JPOWER-G-053 | employees_consolidated | FY2024 (2024-04-01〜2025-03-31) | 7127 | 人 | 連結 | S-JPOWER-G-001@p.11 | 就業人員 |
| M-JPOWER-G-054 | employees_consolidated | FY2025 (2025-04-01〜2026-03-31) | 7202 | 人 | 連結 | S-JPOWER-G-002@p.80 | 就業人員 |
| M-JPOWER-G-055 | employees_parent | FY2014 (2014-04-01〜2015-03-31) | 2366 | 人 | 単体（提出会社） | S-JPOWER-G-003@従業員の状況/経営指標 | 就業人員・出向人員を含まない |
| M-JPOWER-G-056 | employees_parent | FY2019 (2019-04-01〜2020-03-31) | 2449 | 人 | 単体（提出会社） | S-JPOWER-G-005@従業員の状況/経営指標 | 就業人員・出向人員を含まない |
| M-JPOWER-G-057 | employees_parent | FY2020 (2020-04-01〜2021-03-31) | 1722 | 人 | 単体（提出会社） | S-JPOWER-G-005@従業員の状況/経営指標 | 就業人員・出向人員を含まない |
| M-JPOWER-G-058 | employees_parent | FY2024 (2024-04-01〜2025-03-31) | 1899 | 人 | 単体（提出会社） | S-JPOWER-G-001@従業員の状況/経営指標 | 就業人員・出向人員を含まない |
| M-JPOWER-G-059 | employees_parent | FY2025 (2025-04-01〜2026-03-31) | 1994 | 人 | 単体（提出会社） | S-JPOWER-G-002@従業員の状況/経営指標 | 就業人員・出向人員を含まない |
| M-JPOWER-G-060 | dividend_per_share | FY2014 (2014-04-01〜2015-03-31) | 70 | 円 | 単体（提出会社） | S-JPOWER-G-003@p.3 | 年間（中間35円） |
| M-JPOWER-G-061 | dividend_per_share | FY2022 (2022-04-01〜2023-03-31) | 90 | 円 | 単体（提出会社） | S-JPOWER-G-002@p.4 | 年間（中間含む） |
| M-JPOWER-G-062 | dividend_per_share | FY2025 (2025-04-01〜2026-03-31) | 100 | 円 | 単体（提出会社） | S-JPOWER-G-002@p.4 | 年間（期末50円は総会決議予定） |
| M-JPOWER-G-063 | payout_ratio | FY2025 (2025-04-01〜2026-03-31) | 32.9 | % | 単体（提出会社） | S-JPOWER-G-002@p.4 |  |
| M-JPOWER-G-064 | capex_total | FY2014 (2014-04-01〜2015-03-31) | 146894 | 百万円 | 連結 | S-JPOWER-G-003@【設備投資等の概要】 | 消費税除く |
| M-JPOWER-G-065 | capex_overseas | FY2014 (2014-04-01〜2015-03-31) | 75158 | 百万円 | 海外事業 | S-JPOWER-G-003@【設備投資等の概要】 | 消費税除く |
| M-JPOWER-G-066 | capex_nuclear | FY2014 (2014-04-01〜2015-03-31) | 22348 | 百万円 | 電気事業（原子力） | S-JPOWER-G-003@【設備投資等の概要】 | 消費税除く |
| M-JPOWER-G-067 | capex_total | FY2024 (2024-04-01〜2025-03-31) | 132475 | 百万円 | 連結 | S-JPOWER-G-001@【設備投資等の概要】 |  |
| M-JPOWER-G-068 | capex_generation | FY2024 (2024-04-01〜2025-03-31) | 77995 | 百万円 | 発電事業 | S-JPOWER-G-001@【設備投資等の概要】 |  |
| M-JPOWER-G-069 | capex_transmission | FY2024 (2024-04-01〜2025-03-31) | 28837 | 百万円 | 送変電事業 | S-JPOWER-G-001@【設備投資等の概要】 |  |
| M-JPOWER-G-070 | capex_overseas | FY2024 (2024-04-01〜2025-03-31) | 22243 | 百万円 | 海外事業 | S-JPOWER-G-001@【設備投資等の概要】 |  |
| M-JPOWER-G-071 | capex_total | FY2025 (2025-04-01〜2026-03-31) | 188576 | 百万円 | 連結 | S-JPOWER-G-002@【設備投資等の概要】 |  |
| M-JPOWER-G-072 | capex_generation | FY2025 (2025-04-01〜2026-03-31) | 80784 | 百万円 | 発電事業 | S-JPOWER-G-002@【設備投資等の概要】 |  |
| M-JPOWER-G-073 | capex_transmission | FY2025 (2025-04-01〜2026-03-31) | 44394 | 百万円 | 送変電事業 | S-JPOWER-G-002@【設備投資等の概要】 |  |
| M-JPOWER-G-074 | capex_overseas | FY2025 (2025-04-01〜2026-03-31) | 60226 | 百万円 | 海外事業 | S-JPOWER-G-002@【設備投資等の概要】 |  |
| M-JPOWER-G-075 | segment_ordinary_profit | FY2024 (2024-04-01〜2025-03-31) | 68547 | 百万円 | 発電事業 | S-JPOWER-G-001@p.119 セグメント情報 | 経常利益ベース |
| M-JPOWER-G-076 | segment_ordinary_profit | FY2024 (2024-04-01〜2025-03-31) | 2835 | 百万円 | 送変電事業 | S-JPOWER-G-001@p.119 セグメント情報 | 経常利益ベース |
| M-JPOWER-G-077 | segment_ordinary_profit | FY2024 (2024-04-01〜2025-03-31) | 34088 | 百万円 | 電力周辺関連事業 | S-JPOWER-G-001@p.119 セグメント情報 | 経常利益ベース |
| M-JPOWER-G-078 | segment_ordinary_profit | FY2024 (2024-04-01〜2025-03-31) | 34503 | 百万円 | 海外事業 | S-JPOWER-G-001@p.119 セグメント情報 | 経常利益ベース |
| M-JPOWER-G-079 | segment_ordinary_profit | FY2025 (2025-04-01〜2026-03-31) | 45351 | 百万円 | 発電事業 | S-JPOWER-G-002@p.119 セグメント情報 | 経常利益ベース |
| M-JPOWER-G-080 | segment_ordinary_profit | FY2025 (2025-04-01〜2026-03-31) | 1776 | 百万円 | 送変電事業 | S-JPOWER-G-002@p.119 セグメント情報 | 経常利益ベース |
| M-JPOWER-G-081 | segment_ordinary_profit | FY2025 (2025-04-01〜2026-03-31) | 16989 | 百万円 | 電力周辺関連事業 | S-JPOWER-G-002@p.119 セグメント情報 | 経常利益ベース |
| M-JPOWER-G-082 | segment_ordinary_profit | FY2025 (2025-04-01〜2026-03-31) | 94856 | 百万円 | 海外事業 | S-JPOWER-G-002@p.119 セグメント情報 | 経常利益ベース |
| M-JPOWER-G-083 | operating_cash_flow | FY2025 (2025-04-01〜2026-03-31) | 224265 | 百万円 | 連結 | S-JPOWER-G-002@p.4 |  |
| M-JPOWER-G-084 | investing_cash_flow | FY2025 (2025-04-01〜2026-03-31) | -193248 | 百万円 | 連結 | S-JPOWER-G-002@p.4 |  |
| M-JPOWER-G-085 | rd_expense | FY2024 (2024-04-01〜2025-03-31) | 7000 | 百万円 | 連結 | S-JPOWER-G-001@【研究開発活動】 | 総額70億円（億円単位開示） |
| M-JPOWER-G-086 | rd_expense | FY2025 (2025-04-01〜2026-03-31) | 9400 | 百万円 | 連結 | S-JPOWER-G-002@【研究開発活動】 | 総額94億円（億円単位開示） |
| M-JPOWER-G-087 | average_age_parent | FY2014 (2014-04-01〜2015-03-31) | 41.0 | 歳 | 単体（提出会社） | S-JPOWER-G-003@従業員の状況 |  |
| M-JPOWER-G-088 | average_tenure_parent | FY2014 (2014-04-01〜2015-03-31) | 19.9 | 年 | 単体（提出会社） | S-JPOWER-G-003@従業員の状況 |  |
| M-JPOWER-G-089 | average_annual_salary_parent | FY2014 (2014-04-01〜2015-03-31) | 7708600 | 円 | 単体（提出会社） | S-JPOWER-G-003@従業員の状況 | 基準外賃金・賞与含む；管理職等は算定対象外 |
| M-JPOWER-G-090 | average_age_parent | FY2024 (2024-04-01〜2025-03-31) | 41.4 | 歳 | 単体（提出会社） | S-JPOWER-G-001@従業員の状況 |  |
| M-JPOWER-G-091 | average_tenure_parent | FY2024 (2024-04-01〜2025-03-31) | 18.6 | 年 | 単体（提出会社） | S-JPOWER-G-001@従業員の状況 |  |
| M-JPOWER-G-092 | average_annual_salary_parent | FY2024 (2024-04-01〜2025-03-31) | 11170431 | 円 | 単体（提出会社） | S-JPOWER-G-001@従業員の状況 | 基準外賃金・賞与含む |
| M-JPOWER-G-093 | average_age_parent | FY2025 (2025-04-01〜2026-03-31) | 41.6 | 歳 | 単体（提出会社） | S-JPOWER-G-002@従業員の状況 |  |
| M-JPOWER-G-094 | average_tenure_parent | FY2025 (2025-04-01〜2026-03-31) | 18.5 | 年 | 単体（提出会社） | S-JPOWER-G-002@従業員の状況 |  |
| M-JPOWER-G-095 | average_annual_salary_parent | FY2025 (2025-04-01〜2026-03-31) | 11883541 | 円 | 単体（提出会社） | S-JPOWER-G-002@従業員の状況 | 基準外賃金・賞与含む |
| M-JPOWER-G-096 | female_manager_ratio | FY2024 (2024-04-01〜2025-03-31) | 1.7 | % | 単体（提出会社） | S-JPOWER-G-001@p.12 | 女活法ベース |
| M-JPOWER-G-097 | female_manager_ratio | FY2025 (2025-04-01〜2026-03-31) | 2.2 | % | 単体（提出会社） | S-JPOWER-G-002@人的資本(4) | 女活法ベース |
| M-JPOWER-G-098 | new_graduate_female_ratio | 2025-04入社 | 22 | % | 単体（提出会社） | S-JPOWER-G-001@p.12 注5 | 目標20%以上 |
| M-JPOWER-G-099 | union_members | FY2024 (2024-04-01〜2025-03-31) | 3974 | 人 | グループ | S-JPOWER-G-001@p.11 | 電源開発関連労働組合総連合 |
| M-JPOWER-G-100 | domestic_co2_emissions | FY2025 (2025-04-01〜2026-03-31) | 3577 | 万t-CO2 | 国内発電事業 | S-JPOWER-G-002@【経営上の目標】 | 速報値 |
| M-JPOWER-G-101 | hydro_max_output_parent | 2025-03 | 8582419 | kW | 提出会社 | S-JPOWER-G-001@【主要な設備の状況】 | 61か所 |
| M-JPOWER-G-102 | steam_max_output_parent | 2025-03 | 8412000 | kW | 提出会社 | S-JPOWER-G-001@【主要な設備の状況】 | 汽力7か所 |
| M-PWR-G-084 | employees_consolidated | FY2019 (2019-04〜2020-03) | 7262 | 人 | 連結 | S-JPOWER-G-005@主要な経営指標等の推移 | 就業人員 |
| M-PWR-G-085 | employees_consolidated | FY2020 (2020-04〜2021-03) | 7156 | 人 | 連結 | S-JPOWER-G-005@主要な経営指標等の推移 | 就業人員 |
| M-PWR-G-086 | average_annual_salary_parent | FY2018 (2018-04〜2019-03) | 7980312 | 円 | 提出会社 | S-JPOWER-G-004@従業員の状況 注3 | 管理職等は算定対象外 |
| M-PWR-G-087 | average_annual_salary_parent | FY2021 (2021-04〜2022-03) | 7939362 | 円 | 提出会社 | S-JPOWER-G-005@従業員の状況 注3 | 管理職等は算定対象外 |
| M-PWR-G-088 | seconded_staff_excluded_parent | FY2018 (2018-04〜2019-03) | 629 | 人 | 提出会社 | S-JPOWER-G-004@従業員の状況 注1 | 出向人員等（就業人員から除外） |
| M-PWR-G-089 | seconded_staff_excluded_parent | FY2021 (2021-04〜2022-03) | 1241 | 人 | 提出会社 | S-JPOWER-G-005@従業員の状況 注1 | 出向人員等 |
| M-PWR-G-090 | seconded_staff_excluded_parent | FY2024 (2024-04〜2025-03) | 1153 | 人 | 提出会社 | S-JPOWER-G-001@従業員の状況 注1 | 出向人員等 |
| M-PWR-G-091 | capex_total | FY2018 (2018-04〜2019-03) | 107780 | 百万円 | 連結 | S-JPOWER-G-004@【設備投資等の概要】 | 有報記載値 |
| M-PWR-G-092 | capex_overseas | FY2018 (2018-04〜2019-03) | 4711 | 百万円 | 海外事業 | S-JPOWER-G-004@【設備投資等の概要】 | 有報記載値 |
| M-PWR-G-093 | capex_total | FY2021 (2021-04〜2022-03) | 132116 | 百万円 | 連結 | S-JPOWER-G-005@【設備投資等の概要】 | 有報記載値 |
| M-PWR-G-094 | capex_overseas | FY2021 (2021-04〜2022-03) | 39301 | 百万円 | 海外事業 | S-JPOWER-G-005@【設備投資等の概要】 | 有報記載値 |
| M-PWR-G-095 | segment_profit | FY2018 (2018-04〜2019-03) | 14900 | 百万円 | 電気事業 | S-JPOWER-G-004@経営成績（セグメント別） | 億円表記を百万円換算 |
| M-PWR-G-096 | segment_profit | FY2018 (2018-04〜2019-03) | 29200 | 百万円 | 海外事業 | S-JPOWER-G-004@経営成績（セグメント別） | 億円表記を百万円換算 |
| M-PWR-G-097 | segment_profit | FY2021 (2021-04〜2022-03) | 26600 | 百万円 | 電気事業 | S-JPOWER-G-005@経営成績（セグメント別） | 億円表記を百万円換算 |
| M-PWR-G-098 | segment_profit | FY2021 (2021-04〜2022-03) | 22000 | 百万円 | 海外事業 | S-JPOWER-G-005@経営成績（セグメント別） | 億円表記を百万円換算 |
| M-PWR-G-099 | segment_profit | FY2014 (2014-04〜2015-03) | 33300 | 百万円 | 電気事業 | S-JPOWER-G-003@経営成績（セグメント別） | 億円表記を百万円換算 |
| M-PWR-G-100 | segment_profit | FY2014 (2014-04〜2015-03) | 15900 | 百万円 | 海外事業 | S-JPOWER-G-003@経営成績（セグメント別） | 億円表記を百万円換算 |
| M-JPOWER-GR-001 | segment_ordinary_profit | FY2013 (2013-04〜2014-03) | 29088 | 百万円 | 電気事業 | S-JPOWER-G-003@セグメント情報（前連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-002 | segment_ordinary_profit | FY2013 (2013-04〜2014-03) | 9626 | 百万円 | 電力周辺関連事業 | S-JPOWER-G-003@セグメント情報（前連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-003 | segment_ordinary_profit | FY2013 (2013-04〜2014-03) | 52 | 百万円 | 海外事業 | S-JPOWER-G-003@セグメント情報（前連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-004 | segment_ordinary_profit | FY2013 (2013-04〜2014-03) | 39723 | 百万円 | 報告セグメント計（消去前） | S-JPOWER-G-003@セグメント情報（前連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-005 | segment_ordinary_profit | FY2014 (2014-04〜2015-03) | 33386 | 百万円 | 電気事業 | S-JPOWER-G-003@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-006 | segment_ordinary_profit | FY2014 (2014-04〜2015-03) | 8970 | 百万円 | 電力周辺関連事業 | S-JPOWER-G-003@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-007 | segment_ordinary_profit | FY2014 (2014-04〜2015-03) | 15990 | 百万円 | 海外事業 | S-JPOWER-G-003@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-008 | segment_ordinary_profit | FY2014 (2014-04〜2015-03) | 58958 | 百万円 | 報告セグメント計（消去前） | S-JPOWER-G-003@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-009 | segment_ordinary_profit | FY2015 (2015-04〜2016-03) | 31734 | 百万円 | 電気事業 | S-JPOWER-GR-001@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-010 | segment_ordinary_profit | FY2015 (2015-04〜2016-03) | 14462 | 百万円 | 電力周辺関連事業 | S-JPOWER-GR-001@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-011 | segment_ordinary_profit | FY2015 (2015-04〜2016-03) | 11483 | 百万円 | 海外事業 | S-JPOWER-GR-001@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-012 | segment_ordinary_profit | FY2015 (2015-04〜2016-03) | 58490 | 百万円 | 報告セグメント計（消去前） | S-JPOWER-GR-001@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-013 | segment_ordinary_profit | FY2016 (2016-04〜2017-03) | 22212 | 百万円 | 電気事業 | S-JPOWER-GR-002@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-014 | segment_ordinary_profit | FY2016 (2016-04〜2017-03) | 14244 | 百万円 | 電力周辺関連事業 | S-JPOWER-GR-002@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-015 | segment_ordinary_profit | FY2016 (2016-04〜2017-03) | 31229 | 百万円 | 海外事業 | S-JPOWER-GR-002@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-016 | segment_ordinary_profit | FY2016 (2016-04〜2017-03) | 69063 | 百万円 | 報告セグメント計（消去前） | S-JPOWER-GR-002@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-017 | segment_ordinary_profit | FY2017 (2017-04〜2018-03) | 39561 | 百万円 | 電気事業 | S-JPOWER-GR-003@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-018 | segment_ordinary_profit | FY2017 (2017-04〜2018-03) | 23098 | 百万円 | 電力周辺関連事業 | S-JPOWER-GR-003@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-019 | segment_ordinary_profit | FY2017 (2017-04〜2018-03) | 40528 | 百万円 | 海外事業 | S-JPOWER-GR-003@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-020 | segment_ordinary_profit | FY2017 (2017-04〜2018-03) | 104446 | 百万円 | 報告セグメント計（消去前） | S-JPOWER-GR-003@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-021 | segment_ordinary_profit | FY2018 (2018-04〜2019-03) | 14995 | 百万円 | 電気事業 | S-JPOWER-G-004@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-022 | segment_ordinary_profit | FY2018 (2018-04〜2019-03) | 26468 | 百万円 | 電力周辺関連事業 | S-JPOWER-G-004@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-023 | segment_ordinary_profit | FY2018 (2018-04〜2019-03) | 29284 | 百万円 | 海外事業 | S-JPOWER-G-004@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-024 | segment_ordinary_profit | FY2018 (2018-04〜2019-03) | 72136 | 百万円 | 報告セグメント計（消去前） | S-JPOWER-G-004@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-025 | segment_ordinary_profit | FY2020 (2020-04〜2021-03) | 19082 | 百万円 | 電気事業 | S-JPOWER-G-005@セグメント情報（前連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-026 | segment_ordinary_profit | FY2020 (2020-04〜2021-03) | 12292 | 百万円 | 電力周辺関連事業 | S-JPOWER-G-005@セグメント情報（前連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-027 | segment_ordinary_profit | FY2020 (2020-04〜2021-03) | 30883 | 百万円 | 海外事業 | S-JPOWER-G-005@セグメント情報（前連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-028 | segment_ordinary_profit | FY2020 (2020-04〜2021-03) | 63308 | 百万円 | 報告セグメント計（消去前） | S-JPOWER-G-005@セグメント情報（前連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-029 | segment_ordinary_profit | FY2022 (2022-04〜2023-03) | 54591 | 百万円 | 電気事業 | S-JPOWER-GR-004@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-030 | segment_ordinary_profit | FY2022 (2022-04〜2023-03) | 92831 | 百万円 | 電力周辺関連事業 | S-JPOWER-GR-004@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-031 | segment_ordinary_profit | FY2022 (2022-04〜2023-03) | 22692 | 百万円 | 海外事業 | S-JPOWER-GR-004@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-032 | segment_ordinary_profit | FY2022 (2022-04〜2023-03) | 171921 | 百万円 | 報告セグメント計（消去前） | S-JPOWER-GR-004@セグメント情報（当連結会計年度） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-033 | segment_ordinary_profit | FY2023 (2023-04〜2024-03) | 21988 | 百万円 | 電気事業 | S-JPOWER-GR-005@セグメント情報（当連結会計年度・旧区分） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-034 | segment_ordinary_profit | FY2023 (2023-04〜2024-03) | 53353 | 百万円 | 電力周辺関連事業 | S-JPOWER-GR-005@セグメント情報（当連結会計年度・旧区分） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-035 | segment_ordinary_profit | FY2023 (2023-04〜2024-03) | 44305 | 百万円 | 海外事業 | S-JPOWER-GR-005@セグメント情報（当連結会計年度・旧区分） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-036 | segment_ordinary_profit | FY2023 (2023-04〜2024-03) | 119808 | 百万円 | 報告セグメント計（消去前） | S-JPOWER-GR-005@セグメント情報（当連結会計年度・旧区分） | 経常利益ベース・消去前・旧区分（電気事業） |
| M-JPOWER-GR-037 | segment_ordinary_profit | FY2023 (2023-04〜2024-03) | 20374 | 百万円 | 発電事業（新区分組替） | S-JPOWER-GR-005@セグメント情報（報告セグメントの変更等に関する事項：変更後区分による当連結会計年度） | 新区分で組替 |
| M-JPOWER-GR-038 | segment_ordinary_profit | FY2023 (2023-04〜2024-03) | 7306 | 百万円 | 送変電事業（新区分組替） | S-JPOWER-GR-005@同上 | 新区分で組替 |
| M-JPOWER-GR-039 | capex_total | FY2015 (2015-04〜2016-03) | 126354 | 百万円 | 連結 | S-JPOWER-GR-001@【設備投資等の概要】総計 | 消費税等除く |
| M-JPOWER-GR-040 | capex_overseas | FY2015 (2015-04〜2016-03) | 11472 | 百万円 | 海外事業 | S-JPOWER-GR-001@【設備投資等の概要】 | 消費税等除く |
| M-JPOWER-GR-041 | capex_total | FY2016 (2016-04〜2017-03) | 105837 | 百万円 | 連結 | S-JPOWER-GR-002@【設備投資等の概要】総計 | 消費税等除く |
| M-JPOWER-GR-042 | capex_overseas | FY2016 (2016-04〜2017-03) | 1358 | 百万円 | 海外事業 | S-JPOWER-GR-002@【設備投資等の概要】 | 消費税等除く |
| M-JPOWER-GR-043 | capex_total | FY2017 (2017-04〜2018-03) | 98716 | 百万円 | 連結 | S-JPOWER-GR-003@【設備投資等の概要】総計 | 消費税等除く |
| M-JPOWER-GR-044 | capex_overseas | FY2017 (2017-04〜2018-03) | 5018 | 百万円 | 海外事業 | S-JPOWER-GR-003@【設備投資等の概要】 | 消費税等除く |
| M-JPOWER-GR-045 | capex_total | FY2022 (2022-04〜2023-03) | 121806 | 百万円 | 連結 | S-JPOWER-GR-004@【設備投資等の概要】総計 | 消費税等除く |
| M-JPOWER-GR-046 | capex_overseas | FY2022 (2022-04〜2023-03) | 12964 | 百万円 | 海外事業 | S-JPOWER-GR-004@【設備投資等の概要】 | 消費税等除く |
| M-JPOWER-GR-047 | capex_total | FY2023 (2023-04〜2024-03) | 119808 | 百万円 | 連結 | S-JPOWER-GR-005@【設備投資等の概要】総計 | 消費税等除く |
| M-JPOWER-GR-048 | capex_overseas | FY2023 (2023-04〜2024-03) | 3842 | 百万円 | 海外事業 | S-JPOWER-GR-005@【設備投資等の概要】 | 消費税等除く |
| M-JPOWER-GR-049 | capex_transmission | FY2015 (2015-04〜2016-03) | 8090 | 百万円 | 電気事業のうち送変電 | S-JPOWER-GR-001@【設備投資等の概要】 | 分社前・電気事業内訳 |
| M-JPOWER-GR-050 | capex_nuclear | FY2015 (2015-04〜2016-03) | 13745 | 百万円 | 電気事業のうち原子力 | S-JPOWER-GR-001@【設備投資等の概要】 | 消費税等除く |
| M-JPOWER-GR-051 | equity_ratio | FY2011 (2011-04〜2012-03) | 20.2 | % | 連結 | S-JPOWER-G-003@【主要な経営指標等の推移】連結 | 有報記載値 |
| M-JPOWER-GR-052 | equity_ratio | FY2012 (2012-04〜2013-03) | 20.9 | % | 連結 | S-JPOWER-G-003@【主要な経営指標等の推移】連結 | 有報記載値 |
| M-JPOWER-GR-053 | equity_ratio | FY2013 (2013-04〜2014-03) | 21.6 | % | 連結 | S-JPOWER-G-003@【主要な経営指標等の推移】連結 | 有報記載値 |
| M-JPOWER-GR-054 | equity_ratio | FY2015 (2015-04〜2016-03) | 26.2 | % | 連結 | S-JPOWER-GR-001@【主要な経営指標等の推移】連結 | 有報記載値 |
| M-JPOWER-GR-055 | equity_ratio | FY2016 (2016-04〜2017-03) | 27.8 | % | 連結 | S-JPOWER-GR-002@【主要な経営指標等の推移】連結 | 有報記載値 |
| M-JPOWER-GR-056 | equity_ratio | FY2017 (2017-04〜2018-03) | 29.7 | % | 連結 | S-JPOWER-GR-003@【主要な経営指標等の推移】連結 | 有報記載値 |
| M-JPOWER-GR-057 | equity_ratio | FY2018 (2018-04〜2019-03) | 28.8 | % | 連結 | S-JPOWER-G-004@【主要な経営指標等の推移】連結 | 有報記載値 |
| M-JPOWER-GR-058 | equity_ratio | FY2019 (2019-04〜2020-03) | 28.8 | % | 連結 | S-JPOWER-GR-005@【主要な経営指標等の推移】連結 | 有報記載値 |
| M-JPOWER-GR-059 | equity_ratio | FY2020 (2020-04〜2021-03) | 28.5 | % | 連結 | S-JPOWER-GR-005@【主要な経営指標等の推移】連結 | 有報記載値 |
| M-JPOWER-GR-060 | equity_ratio | FY2022 (2022-04〜2023-03) | 32.3 | % | 連結 | S-JPOWER-GR-004@【主要な経営指標等の推移】連結 | 有報記載値 |
| M-JPOWER-GR-061 | equity_ratio | FY2023 (2023-04〜2024-03) | 35.0 | % | 連結 | S-JPOWER-GR-005@【主要な経営指標等の推移】連結 | 有報記載値 |
| M-JPOWER-GR-062 | equity_ratio | FY2024 (2024-04〜2025-03) | 36.4 | % | 連結 | S-JPOWER-G-002@【主要な経営指標等の推移】連結 | 有報記載値 |
| M-JPOWER-GR-063 | employees_consolidated | FY2010 (2010-04〜2011-03) | 6774 | 人 | 連結 | S-JPOWER-G-003@【主要な経営指標等の推移】 | 就業人員 |
| M-JPOWER-GR-064 | employees_parent | FY2010 (2010-04〜2011-03) | 2299 | 人 | 単体（提出会社） | S-JPOWER-G-003@【主要な経営指標等の推移】提出会社 | 就業人員・出向人員等を含まない |
| M-JPOWER-GR-065 | employees_consolidated | FY2011 (2011-04〜2012-03) | 6983 | 人 | 連結 | S-JPOWER-G-003@【主要な経営指標等の推移】 | 就業人員 |
| M-JPOWER-GR-066 | employees_parent | FY2011 (2011-04〜2012-03) | 2321 | 人 | 単体（提出会社） | S-JPOWER-G-003@【主要な経営指標等の推移】提出会社 | 就業人員・出向人員等を含まない |
| M-JPOWER-GR-067 | employees_consolidated | FY2012 (2012-04〜2013-03) | 7156 | 人 | 連結 | S-JPOWER-G-003@【主要な経営指標等の推移】 | 就業人員 |
| M-JPOWER-GR-068 | employees_parent | FY2012 (2012-04〜2013-03) | 2373 | 人 | 単体（提出会社） | S-JPOWER-G-003@【主要な経営指標等の推移】提出会社 | 就業人員・出向人員等を含まない |
| M-JPOWER-GR-069 | employees_consolidated | FY2013 (2013-04〜2014-03) | 7262 | 人 | 連結 | S-JPOWER-G-003@【主要な経営指標等の推移】 | 就業人員 |
| M-JPOWER-GR-070 | employees_parent | FY2013 (2013-04〜2014-03) | 2352 | 人 | 単体（提出会社） | S-JPOWER-G-003@【主要な経営指標等の推移】提出会社 | 就業人員・出向人員等を含まない |
| M-JPOWER-GR-071 | employees_consolidated | FY2015 (2015-04〜2016-03) | 7225 | 人 | 連結 | S-JPOWER-GR-001@【主要な経営指標等の推移】 | 就業人員 |
| M-JPOWER-GR-072 | employees_parent | FY2015 (2015-04〜2016-03) | 2360 | 人 | 単体（提出会社） | S-JPOWER-GR-001@【主要な経営指標等の推移】提出会社 | 就業人員・出向人員等を含まない |
| M-JPOWER-GR-073 | employees_consolidated | FY2016 (2016-04〜2017-03) | 7231 | 人 | 連結 | S-JPOWER-GR-002@【主要な経営指標等の推移】 | 就業人員 |
| M-JPOWER-GR-074 | employees_parent | FY2016 (2016-04〜2017-03) | 2398 | 人 | 単体（提出会社） | S-JPOWER-GR-002@【主要な経営指標等の推移】提出会社 | 就業人員・出向人員等を含まない |
| M-JPOWER-GR-075 | employees_consolidated | FY2017 (2017-04〜2018-03) | 7204 | 人 | 連結 | S-JPOWER-GR-003@【主要な経営指標等の推移】 | 就業人員 |
| M-JPOWER-GR-076 | employees_parent | FY2017 (2017-04〜2018-03) | 2407 | 人 | 単体（提出会社） | S-JPOWER-GR-003@【主要な経営指標等の推移】提出会社 | 就業人員・出向人員等を含まない |
| M-JPOWER-GR-077 | employees_consolidated | FY2018 (2018-04〜2019-03) | 7190 | 人 | 連結 | S-JPOWER-G-004@【主要な経営指標等の推移】 | 就業人員 |
| M-JPOWER-GR-078 | employees_parent | FY2018 (2018-04〜2019-03) | 2445 | 人 | 単体（提出会社） | S-JPOWER-G-004@【主要な経営指標等の推移】提出会社 | 就業人員・出向人員等を含まない |
| M-JPOWER-GR-079 | employees_consolidated | FY2021 (2021-04〜2022-03) | 7146 | 人 | 連結 | S-JPOWER-GR-004@【主要な経営指標等の推移】 | 就業人員 |
| M-JPOWER-GR-080 | employees_parent | FY2021 (2021-04〜2022-03) | 1785 | 人 | 単体（提出会社） | S-JPOWER-GR-004@【主要な経営指標等の推移】提出会社 | 就業人員・出向人員等を含まない |
| M-JPOWER-GR-081 | employees_consolidated | FY2022 (2022-04〜2023-03) | 7078 | 人 | 連結 | S-JPOWER-GR-004@【主要な経営指標等の推移】 | 就業人員 |
| M-JPOWER-GR-082 | employees_parent | FY2022 (2022-04〜2023-03) | 1816 | 人 | 単体（提出会社） | S-JPOWER-GR-004@【主要な経営指標等の推移】提出会社 | 就業人員・出向人員等を含まない |
| M-JPOWER-GR-083 | employees_consolidated | FY2023 (2023-04〜2024-03) | 7083 | 人 | 連結 | S-JPOWER-GR-005@【主要な経営指標等の推移】 | 就業人員 |
| M-JPOWER-GR-084 | employees_parent | FY2023 (2023-04〜2024-03) | 1862 | 人 | 単体（提出会社） | S-JPOWER-GR-005@【主要な経営指標等の推移】提出会社 | 就業人員・出向人員等を含まない |
| M-JPOWER-GR-085 | seconded_staff_excluded_parent | FY2015 (2015-04〜2016-03) | 726 | 人 | 提出会社 | S-JPOWER-GR-001@【従業員の状況】(2)提出会社 注1 | 出向人員等（就業人員から除外） |
| M-JPOWER-GR-086 | seconded_staff_excluded_parent | FY2016 (2016-04〜2017-03) | 684 | 人 | 提出会社 | S-JPOWER-GR-002@【従業員の状況】(2)提出会社 注1 | 出向人員等（就業人員から除外） |
| M-JPOWER-GR-087 | seconded_staff_excluded_parent | FY2017 (2017-04〜2018-03) | 663 | 人 | 提出会社 | S-JPOWER-GR-003@【従業員の状況】(2)提出会社 注1 | 出向人員等（就業人員から除外） |
| M-JPOWER-GR-088 | seconded_staff_excluded_parent | FY2022 (2022-04〜2023-03) | 1178 | 人 | 提出会社 | S-JPOWER-GR-004@【従業員の状況】(2)提出会社 注1 | 出向人員等（就業人員から除外） |
| M-JPOWER-GR-089 | seconded_staff_excluded_parent | FY2023 (2023-04〜2024-03) | 1198 | 人 | 提出会社 | S-JPOWER-GR-005@【従業員の状況】(2)提出会社 注1 | 出向人員等（就業人員から除外） |
| M-JPOWER-GR-090 | seconded_staff_excluded_parent | FY2025 (2025-04〜2026-03) | 1160 | 人 | 提出会社 | S-JPOWER-G-002@【従業員の状況】(2)提出会社 注1 | 出向人員等（就業人員から除外） |
| M-JPOWER-GR-091 | average_annual_salary_parent | FY2015 (2015-04〜2016-03) | 7474772 | 円 | 単体（提出会社） | S-JPOWER-GR-001@【従業員の状況】(2)提出会社 注3 | 基準外賃金・賞与含む；管理職等は算定対象外 |
| M-JPOWER-GR-092 | average_annual_salary_parent | FY2016 (2016-04〜2017-03) | 7520905 | 円 | 単体（提出会社） | S-JPOWER-GR-002@【従業員の状況】(2)提出会社 注3 | 基準外賃金・賞与含む；管理職等は算定対象外 |
| M-JPOWER-GR-093 | average_annual_salary_parent | FY2017 (2017-04〜2018-03) | 7609496 | 円 | 単体（提出会社） | S-JPOWER-GR-003@【従業員の状況】(2)提出会社 注3 | 基準外賃金・賞与含む；管理職等は算定対象外 |
| M-JPOWER-GR-094 | average_annual_salary_parent | FY2022 (2022-04〜2023-03) | 8045816 | 円 | 単体（提出会社） | S-JPOWER-GR-004@【従業員の状況】(2)提出会社 注3 | 基準外賃金・賞与含む；管理職等は算定対象外 |
| M-JPOWER-GR-095 | average_annual_salary_parent | FY2023 (2023-04〜2024-03) | 10459535 | 円 | 単体（提出会社） | S-JPOWER-GR-005@【従業員の状況】(2)提出会社 注3 | 基準外賃金・賞与含む；当事業年度より管理職を含めて算定 |
| M-JPOWER-GR-096 | female_manager_ratio | FY2022 (2022-04〜2023-03) | 1.4 | % | 単体（提出会社） | S-JPOWER-GR-004@【従業員の状況】(4) | 女活法ベース |
| M-JPOWER-GR-097 | gender_pay_gap_all_workers | FY2022 (2022-04〜2023-03) | 57.6 | % | 単体（提出会社） | S-JPOWER-GR-004@【従業員の状況】(4) | 女性賃金の男性比（全労働者） |
| M-JPOWER-GR-098 | union_members | FY2022 (2022-04〜2023-03) | 3910 | 人 | グループ | S-JPOWER-GR-004@【従業員の状況】(3) | 電源開発関連労働組合総連合 |
| M-JPOWER-GR-099 | share_price_year_end_close | 2006-12 | 5420.0 | JPY | listed share (ticker 9513.T) | S-CORE-004@evidence/model_runs/RUN-CORE-MARKET-001/annual_clo | 分割調整済み年末月終値（配当調整なし）。二次データ、取引所公式値と未照合 |
| M-JPOWER-GR-100 | share_price_year_end_close | 2011-12 | 2024.0 | JPY | listed share (ticker 9513.T) | S-CORE-004@evidence/model_runs/RUN-CORE-MARKET-001/annual_clo | 分割調整済み年末月終値（配当調整なし）。二次データ、取引所公式値と未照合 |
| M-JPOWER-GR-101 | share_price_year_end_close | 2014-12 | 4310.0 | JPY | listed share (ticker 9513.T) | S-CORE-004@evidence/model_runs/RUN-CORE-MARKET-001/annual_clo | 分割調整済み年末月終値（配当調整なし）。二次データ、取引所公式値と未照合 |
| M-JPOWER-GR-102 | share_price_year_end_close | 2021-12 | 1501.0 | JPY | listed share (ticker 9513.T) | S-CORE-004@evidence/model_runs/RUN-CORE-MARKET-001/annual_clo | 分割調整済み年末月終値（配当調整なし）。二次データ、取引所公式値と未照合 |
| M-JPOWER-GR-103 | share_price_year_end_close | 2025-12 | 3284.0 | JPY | listed share (ticker 9513.T) | S-CORE-004@evidence/model_runs/RUN-CORE-MARKET-001/annual_clo | 分割調整済み年末月終値（配当調整なし）。二次データ、取引所公式値と未照合 |

## 仮説（全版・全状態 12）

- **H-JPOWER-G-01** v1 状態=candidate 置換元=- 作成=JPOWER-general-W1 企業=JPOWER
  - 主張：利益と投資の重心は、原価主義に支えられた国内発電から、海外・送変電・再エネ等の市場連動／規制型の別事業へ、制度改革（2016年卸規制撤廃・2020年法的分離）以後に段階的に移動している。
  - 予測：海外＋送変電の設備投資比率はFY2014の約51%（海外のみ）から上昇し、FY2025以降も5割超を維持する; 発電事業の経常利益構成比は一時的変動を除き低下傾向; 海外利益は為替・資産売却益の影響で年度間分散が大きい ／ 反証条件：海外事業のセグメント利益が一過性要因を除いて発電事業を下回り、かつ設備投資比率が低下に転じれば棄却
- **H-JPOWER-G-02** v1 状態=candidate 置換元=- 作成=JPOWER-general-W1 企業=JPOWER
  - 主張：長期・大規模でコミットメントが先行する事業（大間原子力、石炭火力から水素・IGCCへの転換、周波数変換所増強）は、制度支援（補助金・基本協定・オークション）と企画系部門長経験者の社長が結び付いて維持され、時間遅れ（10年超）と規制審査が主要抵抗となる。
  - 予測：大間の運転開始見通しは審査の節目（津波・地震動・活断層）ごとに更新され、2030年代以降へ繰り延べ傾向; 次代社長も企画系部門長経験者である確率が高い; 資本配分の中での大間の投資は低水準で維持される ／ 反証条件：制度支援の縮小下でも大間投資が拡大し続ける、または社長が企画系以外の出身に変わる場合は棄却（権限集中の部分）
- **H-JPOWER-G-03** v1 状態=candidate 置換元=- 作成=JPOWER-general-W1 企業=JPOWER
  - 主張：制度改革による事業境界の変更（送変電の分社化）は提出会社の従業員構成と給与水準に段差を生むが、連結従業員数はほぼ一定に保たれ、グループ内で人員を再配置する構造がある。
  - 予測：分社時点で提出会社人員が段差で減少し、連結人員は±3%以内; 提出会社の平均年間給与は分社後に上昇（管理職比率・職種構成の変化）; 送変電セグメントの従業員は約300人規模で推移 ／ 反証条件：分社時点で連結人員が大きく変動する、または提出会社の平均給与が分社後に低下すれば棄却
- **H-PWR-G-07** v2 状態=registered 置換元=H-CHUBU-G-03 作成=XFER-general-PWR-W2 企業=CHUBU,TEPCO,KEPCO,JPOWER
  - 主張：旧一電の連結設備投資に占める規制事業（送配電）の比率は、戦略の宣言よりも、発電（火力）を連結外JV（JERA）へ移管したか否かという事業境界で主に決まる。JERA親会社（中部・東電）は送配電比率が過半、発電を保持する関電は3割程度、送変電が小さいJ-POWERは2割前後となる。
  - 予測：中部電力の送配電比率は、JERAへの既存火力承継（2019年4月）以前のFY2016〜FY2018の実績で、承継後（FY2020以降）より低い; 関電がFY2026〜FY2028に送配電比率50%を超えることはない（発電保持のため）; 東電のPG比率（消去前セグメント合計比）は2016年のHD化以降、過半近傍を維持する ／ 反証条件：中部電力の送配電比率がJERA承継前から既に過半で変化していない、または関電の送配電比率が発電保持のまま過半を超える場合。
  - 改訂理由：V-PWR-G-009：中部の送配電比率約7割（FY2025）は、宣言と行動の乖離ではなく火力のJERA移管による境界効果で大部分説明されうる（関電FY2025の送配電比率約30%との差）。FY2024のトーエネック一部売却（C-PWR-G-015）は「選択と集中」と整合する行動であり、宣言と行動の不一致という元仮説の中心は支持されない。境界効果の仮説として改訂。
- **H-PWR-G-08** v1 状態=registered 置換元=- 作成=XFER-general-PWR-W2 企業=JPOWER
  - 主張：J-POWERの利益と設備投資の構成変化は、2016年・2020年の制度改革時点の段差ではなく、海外大型案件の建設・運開・売却サイクルと為替によって生じる。海外の設備投資比率と利益比率は制度改革前から高く、年度間で大きく振れる。
  - 予測：FY2026〜FY2028の海外設備投資比率は、制度改革と無関係に、案件の着工・取得年度に20%pt以上跳ね、完工後に低下する; 海外セグメント利益の前年比変動の符号は円ドル相場の変化方向と過半で一致する; 制度改革前後（FY2012〜FY2015対FY2017〜FY2020）で海外利益比率の平均に統計的に区別できる段差はない ／ 反証条件：制度改革年度を境に海外比率が持続的に上昇・定着し、その後の年度間変動が小さくなる（段差型）ことが示される場合。
  - 改訂理由：新規（H-JPOWER-G-01の棄却記録 H-PWR-G-12 を受けた代替仮説）。V-PWR-G-010：海外設備投資比率はFY2014 51.2%（制度改革前）→FY2018 4.4%→FY2021 29.7%→FY2024 16.8%→FY2025 31.9%と非単調で、予測1（上昇し5割超維持）が不成立（K-PWR-G-006）。海外利益はFY2018に既に電気事業を上回っていた。制度改革による段階的移動を棄却し、案件サイクル・為替仮説として改訂。
- **H-PWR-G-09** v2 状態=registered 置換元=H-JPOWER-G-02 作成=XFER-general-PWR-W2 企業=JPOWER
  - 主張：大間原子力のような10年超のコミットメント事業は、国の制度支援（基本協定・補助金・長期脱炭素電源オークション）が維持される限り継続し、運転開始見通しは規制審査の節目ごとに繰り延べられる。社長の出身部門（企画系）はこの継続の説明変数ではない。
  - 予測：大間の運転開始見通しは、審査の残り主要項目（敷地内断層・火山等）の評価確定ごとに更新され、2030年代以降に繰り延べられる; 長期脱炭素電源オークションの落札（C-JPOWER-G-017）後、建設工事費の見直し公表があっても計画中止は公表されない ／ 反証条件：制度支援（オークション落札・基本協定）が維持されたまま計画の中止・凍結が公表される、または制度支援が失われても投資が拡大する場合。
  - 改訂理由：V-PWR-G-011：J-POWERの社長は4代連続で企画系（C-JPOWER-G-047）で社内変動がなく検定不能。同業では販売系社長（中部：C-PWR-G-026、東電：C-TEPCO-G-036）の下でも長期原子力コミットメント（浜岡審査、柏崎刈羽再稼働）が維持されており、人事要素は必要条件でない（K-PWR-G-009）。人事要素を削除して改訂。
- **H-PWR-G-10** v2 状態=registered 置換元=H-JPOWER-G-03 作成=XFER-general-PWR-W2 企業=JPOWER,KEPCO,CHUBU,TEPCO
  - 主張：電力会社の法的分離・HD化など「グループ内」の事業境界変更では、連結従業員数は±3%以内に保たれ、提出会社の人員は段差で減少する（出向・転籍によるグループ内再配置）。一方、事業をグループ外（JV・持分法会社）へ移す境界変更では連結人員が段差で減少する。提出会社の平均給与の変化は構成変化と算定基準に依存し、分社だけでは方向が定まらない。
  - 予測：今後のグループ内再編（例：関電・東電・中部の追加分社）では連結従業員数の変化が±3%以内; グループ外移管・連結除外（例：持分売却）では連結従業員数が移管先の人員規模に近い段差で減少する; 提出会社平均給与は、同一算定基準・同一年齢構成で比較すると分社前後で±5%以内の変化にとどまる ／ 反証条件：グループ内再編で連結従業員数が3%超変化する、またはグループ外移管で連結人員が段差減少しない場合。
  - 改訂理由：V-PWR-G-012、V-PWR-G-016：連結±3%は4社のグループ内境界変更すべてで成立（−1.9%〜+0.3%）。一方、J-POWERの提出会社平均給与は同一基準でFY2018→FY2021に−0.5%（K-PWR-G-007）で予測2が不成立、FY2024の大幅上昇は管理職を算定に含めた基準変更による。中部のJERA承継（−6.2%）・トーエネック連結除外（−20.5%）はグループ外移管で別挙動。条件付きに改訂し4社へ拡張。
- **H-PWR-G-12** v2 状態=rejected 置換元=H-JPOWER-G-01 作成=XFER-general-PWR-W2 企業=JPOWER
  - 主張：（棄却記録）利益と投資の重心は、制度改革（2016年卸規制撤廃・2020年法的分離）以後に、国内発電から海外・送変電へ段階的に移動している。
  - 予測：（元仮説の予測：海外＋送変電の設備投資比率はFY2014の約51%から上昇し5割超を維持） ／ 反証条件：海外比率が非単調で、制度改革前に既に最高水準（FY2014 51.2%）、改革後にFY2018 4.4%まで低下（該当）
  - 改訂理由：V-PWR-G-010：時点段差型の予測が不成立。後継の改訂版はH-PWR-G-08。
- **H-XG-02** v1 状態=registered 置換元=- 作成=XFER-general-CROSS-W4 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SANKI,KANDENKO,EXEO,MEC,KEPCO,CHUBU,JPOWER,TEPCO
  - 主張：本体（提出会社）人員の連結人員に対する弾性は業種ではなく成長経路で決まる：グループ外からの取り込み（M&A）による連結増加には本体がほぼ反応せず（弾性≈0）、本体が施工・運営を担う内部成長には0.4〜1.2で反応する。グループ内の分社では連結が保存され本体が段差で減る。総合商社・エクシオの非弾性（<0.2）は、成長の大半が子会社層・M&Aで起きることの帰結である。
  - 予測：FY2026〜FY2028に連結+10%以上のM&Aがあった年は、業種を問わず本体人員の変化が±5%以内; 総合建設・空調設備・関電工の長期弾性（境界変更を除く5年以上の窓）は0.3以上を維持; グループ内分社では連結人員の変化が±3%以内（電力・不動産以外の業種を含む） ／ 反証条件：M&A年に本体人員が+10%以上増える例が2件以上出る、または内部成長が主の企業（総合建設・関電工）で長期弾性が0.2未満となる場合。
- **H-XG-04** v1 状態=registered 置換元=- 作成=XFER-general-CROSS-W4 企業=TEPCO,CHUBU,KEPCO,JPOWER,SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU
  - 主張：自己資本比率がショック後に戻る時定数は業種に固有ではなく、ショック後の利益率（内部留保の速度）と外部資本の注入で決まる。利益が数期続けて負の規制業種では、1〜3年での回復は公的資本の注入なしには起きず、注入後の回復は利益の回復と規制上の料金改定に依存する。
  - 予測：次に電力会社で自己資本比率が3pt以上低下した場合、増資なしで3年以内に戻るのは低下後に経常利益が黒字の社に限られる; 総合商社で回復が3年を超える例は、損失が2期以上続いた場合に限られる ／ 反証条件：損失が2期以上続いたのに増資なしで3年以内に自己資本比率が戻る例、または黒字が続いたのに4年以上戻らない例が出る場合。
- **H-KEPCO-GR-02** v2 状態=registered 置換元=H-XG-04 作成=KEPCO-general-W5 企業=TEPCO,CHUBU,KEPCO,JPOWER,SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU
  - 主張：自己資本比率のショック後の回復時間は、業種ではなく『低下幅 ÷ 黒字期の内部留保による年間上昇速度』でおおむね決まり、外部資本の注入は分母を一時的に跳ね上げる。総資産が大きく利益率の低い規制業種では、黒字が続いても低下幅が大きいと回復（低下前水準への復帰）に4年以上を要する。
  - 予測：増資・公的資本のない回復事例では、底から低下前水準に戻るまでの年数は、低下幅を底から3年間の平均上昇速度で割った値の0.5〜2倍に入る; 低下幅が年間上昇速度の4倍を超える会社では、黒字が続いても回復に4年超を要する; 外部資本注入があった年の上昇幅は、その前後の年平均上昇速度の2倍を超える ／ 反証条件：増資のない回復事例2件以上で、実回復年数が予測値（低下幅÷初期上昇速度）の0.5〜2倍の範囲を外れる場合。
  - 改訂理由：V-KEPCO-GR-007：関電は震災後11.4pt低下し、FY2015〜FY2021に7期連続の経常黒字・FY2015〜FY2019は増資なしでも、低下前水準への復帰に底から9年（FY2023）を要した。v1の反証条件『黒字が続いたのに4年以上戻らない例』に該当（K-KEPCO-GR-001）。回復の時定数を黒字の符号ではなく低下幅と上昇速度の比で表す版へ改訂。関電の値（11.4pt÷FY2014→FY2017の平均約2.5pt/年≒4.6年、実際9年）は本改訂の適合に使っておらず、予測1の範囲内（0.5〜2倍）に入るのは境界付近である点を明記する。
- **H-JPOWER-GR-01** v2 状態=registered 置換元=H-PWR-G-08 作成=JPOWER-general-W5 企業=JPOWER
  - 主張：J-POWERの連結利益に占める海外の比率は、(a)海外案件の運開・取得・売却という離散イベントで段差的に動く海外利益額（分子）と、(b)2016年の卸規制撤廃以後に電力販売価格・燃料価格（豪州炭販売を含む）へ連動して変動幅が拡大した国内利益（発電・電力周辺関連、分母）の比で決まる。円ドル相場の方向は海外利益の符号を決める主変数ではない。制度改革は海外利益を直接増やしたのではなく、国内利益の変動幅を拡大させた。
  - 予測：FY2026〜FY2028に海外セグメント利益が前年比±30%以上動いた年は、有報の経営成績説明で運開・取得・売却・持分法投資利益等の案件要因が挙げられ、為替のみが要因とされる年は3年中1年以下; 国内（発電＋電力周辺関連）セグメント利益合計の変動係数はFY2024〜FY2028で0.25以上となり、改革前FY2013〜FY2015の電気事業利益の変動係数（約0.06）を大きく上回る; 電力周辺関連事業のセグメント利益の前年比の符号は、豪州炭価格（S-PWR-G-008の年度平均）の変化方向とFY2026〜FY2028の3年中2年以上で一致する ／ 反証条件：FY2026〜FY2028に、海外利益の±30%以上の変化が案件要因なしに為替のみで説明される年が2年以上ある、または国内（発電＋電力周辺関連）利益合計の変動係数が0.15未満に収まる場合。
  - 改訂理由：V-JPOWER-GR-004：H-PWR-G-08の予測2（海外利益の前年比符号と円ドル方向の過半一致）は4/10で不成立、予測3（改革前後で海外利益比率に段差なし）はFY2013〜15平均15.6%に対しFY2017〜20平均42.7%で不成立。ただし有報の要因説明は運開・通年稼働・持分法投資利益を挙げ（C-JPOWER-GR-003）、FY2016の段差は国内電気事業利益の減少（C-JPOWER-GR-005）と同時に生じた。為替を主変数から外し、分母（国内利益の市場連動化と豪州炭）を加えて改訂。

## 検証（42）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|
| V-PWR-G-001 | H-TEPCO-G-01 | contradicts | True | FY2007〜FY2025（formationはFY2025 | XFER-general-PWR-W2 (opus/high) | 事前登録予測1〜3の個別検定：(1)沿革の譲渡・承継を年度別に計数し自己資本比率<25%年度との対応を表化（RUN-PWR-G-02 A）、(2)セグメント別設備投資の増加分解（同B）、(3)同業の低自己資本比率企業を対照に比較。 | 予測1：比率<25%の12年度中、関係会社株式売却の記録は5年度（42%）、売却＋JV承継で7年度（58%）にとどまり「年1件以上継続」は不成立。比率25.1%のFY2024にも売却、事故前FY2007にも全数譲渡2件。予測2：FY2016→FY2025の設備投資増加3,362億円のうちPGが約78%、HD原子力が約9%で「廃炉・送配電更新で過半」は成立するが、競合仮説（更新需要）も同じ予測をするため判別力がない。予測3：機構議決権は50.08%（FY2025）で条件未到来、検定不能。対照：J-POWERは自己資本比率20.7〜25.9%で海外へ自社投資（FY2014に設備投資の51%）、関電 | K-PWR-G-003 |
| V-PWR-G-010 | H-JPOWER-G-01 | contradicts | True | FY2014〜FY2025（5時点） | XFER-general-PWR-W2 (opus/high) | 未使用年度（FY2018、FY2021）の有報から設備投資内訳・セグメント利益を取得し、FY2014・FY2024・FY2025と合わせた5時点で比率の推移を検定（RUN-PWR-G-02 E）。 | 海外設備投資比率はFY2014 51.2%→FY2018 4.4%→FY2021 29.7%→FY2024 16.8%→FY2025 31.9%（海外＋送変電はFY2024 38.6%、FY2025 55.5%）。予測1「上昇しFY2025以降も5割超を維持」はFY2024（38.6%）で不成立、制度改革前のFY2014が最高。予測2（発電利益構成比の低下傾向）は57%→21%→36%→49%→29%と非単調で不成立。予測3（海外利益の分散大）は27%→41%→30%→25%→60%で支持。→ 制度改革時点の段階的移動は支持されず棄却（H-PWR-G-12）。代替としてH-PWR-G-08（案 | K-PWR-G-006 |
| V-PWR-G-011 | H-JPOWER-G-02 | mixed | True | 1995〜2026 | XFER-general-PWR-W2 (opus/high) | 人事要素について、同業他社の社長出身部門と長期原子力コミットメントの継続を比較（競合仮説「一般傾向」の検定）。大間要素は審査経緯の記録で予測1の方向を確認。 | J-POWER内では社長4代すべて企画系で説明変数に変動がなく、社内比較では検定不能。同業では中部（林社長：販売カンパニー社長・東京支社長）、東電（社長：法人営業・小売系、C-TEPCO-G-036）と企画系以外の社長の下でも、浜岡の審査継続や柏崎刈羽の再稼働といった長期原子力コミットメントが維持されており、企画系社長は長期コミットメント維持の必要条件ではない（K-PWR-G-009）。大間は2014年申請から2025年基準地震動の概ね妥当評価まで約11年で、審査節目ごとの見通し更新という予測1の方向とは整合。人事要素を削除し改訂版H-PWR-G-09へ。 | K-PWR-G-009 |
| V-PWR-G-012 | H-JPOWER-G-03 | mixed | True | FY2014〜FY2025 | XFER-general-PWR-W2 (opus/high) | 未使用年度（FY2018・FY2019・FY2021）の連結・提出会社人員、出向人員、平均給与と算定基準注記を取得し予測を検定（RUN-PWR-G-02 D）。 | 予測1：提出会社2,449→1,722人（−30%）、連結7,262→7,156人（−1.5%）で成立。出向人員等は629人（FY2018）→1,241人（FY2021）と増え、グループ内再配置の機構と整合。予測2（提出会社平均給与の分社後上昇）：同一算定基準（管理職等除外）でFY2018 7,980,312円→FY2021 7,939,362円（−0.5%）で不成立（反証条件に該当、K-PWR-G-007）。FY2024の11,170,431円は管理職を含む算定基準への変更後の値で、分社効果と識別できない。予測3（送変電約300人）は今回未検定。改訂版H-PWR-G-10へ。 | K-PWR-G-007 |
| V-PWR-G-016 | H-JPOWER-G-03 | mixed | True | FY2015〜FY2024 | XFER-general-PWR-W2 (opus/high) | 転用検証（JPOWER→KEPCO・CHUBU・TEPCO）：法的分離・HD化年度の連結・提出会社人員と給与の変化を比較（RUN-PWR-G-02 D）。 | 連結変化：東電HD化−1.9%、関電送配電分離+0.3%、中部分社−0.7%で、3社とも±3%以内（予測1は転用先でも成立）。提出会社は−76%・−52%・−78%の段差。提出会社給与は中部で+8.9%（同一基準、平均年齢42.4→43.6歳）と上昇したが、J-POWERでは−0.5%で、給与の方向は一般化できない。グループ外移管（中部：2019年JERA承継−6.2%、2024年トーエネック連結除外−20.5%）では連結が段差減少し、適用条件は「グループ内の境界変更」に限られる。 | K-PWR-G-007 |
| V-PWR-G-018 | H-TEPCO-G-01 | contradicts | True | FY2010〜FY2019 | XFER-general-PWR-W2 (opus/high) | 転用検証（TEPCO→KEPCO・JPOWER：機構の入っていない低自己資本比率企業を対照） | J-POWERは自己資本比率20.7%（FY2010）・25.9%（FY2014）の低位でも海外事業へ設備投資の51%（FY2014）を自社投資しており、低自己資本比率が自社成長投資を抑制し売却中心の資本循環を生むという関係は、機構の入っていない同業では観察されない。関電（自己資本比率は連結13.4%〜21.0%、FY2014〜FY2019）については売却・取得の年次系列を作成していないため判定を保留した。→ 自己資本比率を介した転用はJ-POWERで不成立。TEPCOの資本循環の特徴は機構・認定計画という制度条件に固有である可能性が高い。 |  |
| V-PWR-G-020 | H-JPOWER-G-02 | contradicts | True | 2020〜2026 | XFER-general-PWR-W2 (opus/high) | 転用検証（JPOWER→CHUBU・TEPCO）：社長の出身部門と長期コミットメントの関係。 | 中部・東電の現社長は販売・法人営業系で、両社とも原子力の長期コミットメント（浜岡審査、柏崎刈羽再稼働）を維持。人事—コミットメントの結び付きは転用先で成立しない。 | K-PWR-G-009 |
| V-XG-003 | H-PWR-G-10 | supports | True | FY2000〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：グループ内分社（三菱地所2001年の三菱地所設計分社）とグループ外取り込み（エクシオ2018年株式交換、高砂FY2025の連結化）で、連結と本体の人員変化を比較（RUN-XG-01 [C]）。 | グループ内分社の三菱地所FY2001は連結−0.5%・本体−33%で、電力の分社（連結±2%以内、本体段差）と同型。グループ外取り込みは連結の段差（エクシオ+58%、高砂+24%）に対し本体はほぼ不変。予測「グループ内では連結±3%以内、グループ外では連結が段差」は電力以外でも成立。 |  |
| V-XG-021 | H-PWR-G-09 | supports | True | 2005〜2026 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：「経営者の出身部門は長期コミットメント・資本配分の説明変数ではない」を、三菱地所（海外拡大期の社長経歴、RED-W2）と総合建設（内部昇進・支店長経験型で均質）で点検。 | 三菱地所は海外子会社経験のない社長の下で海外資産比率を7.5%→23.8%に広げ、危機時に海外を先に絞る配分の仕組みが持続した（K-RED-G-002）。総合建設5社は社長経歴が均質で、資本配分（不動産・開発重心）の企業差を経歴で説明できない。配分の仕組み・制度が経歴より持続的という点で電力と整合。 |  |
| V-TOYOTA_TSUSHO-GR-007 | H-XG-02 | supports | False | FY2010-FY2025 | TOYOTA_TSUSHO-general-W5 (opus/high) | 事前登録予測の当社データでの点検：豊田通商FY2010〜FY2025の境界変更年（M&A）と内部成長年（連結+1〜5%の年）の本体反応を比較（RUN-TRG-G-01入力パネル）。 | M&A年（FY2012 CFAO：連結+42.8%・本体+0.5%、FY2019：+12.8%・+0.3%）の本体変化は±5%以内で予測と整合。Radius取得年FY2025（+8.4%）も本体−0.04%。連結が内部成長で+1〜4%増えたFY2021〜FY2023は本体が−0.7〜−1.6%で、成長が子会社層で起きる商社型の帰結という主張と整合する。グループ内分社の予測は当社に該当事例がない。 |  |
| V-TOYOTA_TSUSHO-GR-008 | H-XG-04 | mixed | True | FY2010-FY2017 | TOYOTA_TSUSHO-general-W5 (opus/high) | 事前登録予測の当社データでの点検：豊田通商の持分比率ショック（日本基準FY2011〜FY2012、IFRS FY2015）について、ショック後の利益の符号、外部資本の有無、回復年数、持分増減の分解を、新規取得のIFRS移行日・組替値を加えて確認。 | 予測『総合商社で回復が3年を超える例は損失が2期以上続いた場合に限られる』に反する例はない（FY2015の損失は1期のみ、回復2期以内、増資なし。FY2011の低下は黒字下で3期後に回復、境界例）。ただし回復の速度は利益率だけでなくOCI（為替換算・有価証券評価）に大きく依存し（FY2012→FY2014の自己資本増加の大半がOCI）、FY2015のショックもOCI主導だった。仮説の変数（利益の符号・外部資本）にOCIと分母（資産）の経路が欠けており、時定数の予測は支持、機構の記述は不完全。反例候補K-TOYOTA_TSUSHO-GR-01として作成元へ返却する。 |  |
| V-KEPCO-GR-006 | H-PWR-G-07 | supports | True | FY2013〜FY2026計画 | KEPCO-general-W5 (opus/high) | 関電に関する事前登録予測（FY2026〜FY2028に送配電比率50%を超えない）の事前検定と、作成者が未使用の分社前年度（FY2013・FY2014・FY2019）の送配電比率の算出。 | 発電を自社保持する関電の送配電比率は、分社前FY2013 22.7%・FY2014 24.4%・FY2019 20.6%、分社後FY2025 30.5%、FY2026計画26.9%で、境界（火力の連結外移管の有無）で比率がおおむね決まるという主張と整合し、50%超の兆候はない。ただし同じ発電保持の境界のままFY2019→FY2025に約10pt上昇しており、境界以外（原子力投資の一巡、送配電の更新・レベニューキャップ）も±10pt程度の二次的変動を作る。 |  |
| V-KEPCO-GR-007 | H-XG-04 | contradicts | True | FY2009〜FY2025 | KEPCO-general-W5 (opus/high) | 事前登録の反証条件（黒字が続いたのに4年以上戻らない例）を、作成者（XFER-general-CROSS-W4）が未使用の関電の連結自己資本比率FY2009〜FY2019（FY2013・FY2014・FY2019有報）と経常損益系列で検定。 | 関電は震災後に24.8%→13.4%（−11.4pt）と低下し、FY2015〜FY2021は7期連続の経常黒字、FY2015〜FY2019は資本金不変（増資なし）であったが、震災前水準への復帰はFY2023で、底から9年、黒字転換から8年を要した。v1の反証条件『黒字が続いたのに4年以上戻らない例』に該当する。損失が続いた間（FY2011〜FY2014）に3年以内の回復が無かった点は予測と整合するが、黒字の符号だけでは回復時間を説明できない。低下幅（11.4pt）と年間上昇速度（FY2014→FY2019で約1.5pt/年）の比が回復時間を規定するとみる改訂版H-KEPCO-GR-02を登録し |  |
| V-KEPCO-GR-008 | H-XG-02 | inconclusive | True | FY2010〜FY2025 | KEPCO-general-W5 (opus/high) | 関電の連結・提出会社人員の長期系列（FY2010〜FY2025）で、境界変更年（2020年送配電分社）と非境界期間の弾性（Δln提出会社／Δln連結）を算出し、事前登録予測の適用可能性を点検。 | 関電の分社年（FY2019→FY2020）は連結+0.3%・提出会社−52%で予測3と整合（既使用データ）。非境界期間の弾性はFY2010→FY2014 0.50（連結+3.5%、提出会社+1.7%）、FY2015→FY2019 2.44（連結-3.7%、提出会社-8.9%）、FY2020→FY2025 -2.98（連結+1.7%、提出会社-4.9%）で、窓によって符号・大きさが大きく変わる。人員の変化幅が小さく（±5%前後）、比が不安定である。関電の連結人員の増分は情報通信・不動産など子会社層で生じており（C-KEPCO-G-045）、『成長が子会社層で起きる場合は本体の弾性が小さい』という |  |
| V-CHUBU-GR-005 | H-JPOWER-G-03 | mixed | True | FY2015〜FY2025 | CHUBU-general-W5 (opus/high) | origin re-validation after counterexample K-PWR-G-007（中部の証拠による再検証）：中部の3つの境界変更（2019年JERA承継、2020年分社、2024年トーエネック連結除外）で、連結人員・提出会社人員・平均給与の動きを元仮説の予測と照合。 | 2020年の分社（グループ内）では、連結は−0.7%、提出会社は14,363人から3,092人（−78%）で、元仮説の予測1と一致する。提出会社の平均給与は+8.9%で予測2の方向と一致するが、平均年齢が42.4歳から43.6歳に上がっており構成変化の影響を含む。一方、2019年のJERA承継（連結−6.2%）と2024年のトーエネック連結除外（−5,808人、−20.5%）はグループ外への移管で、連結人員が段差で減った。境界の種類を区別しない元仮説の『連結はほぼ一定』は一般には成立しない。J-POWERの同一基準での給与微減（K-PWR-G-007）と中部の上昇は方向が逆で、給与の方向は境界 | K-PWR-G-007 |
| V-CHUBU-GR-010 | H-PWR-G-07 | mixed | True | FY2018〜FY2026計画 | CHUBU-general-W5 (opus/high) | 事前登録予測1（中部の送配電比率はJERA既存火力承継前のFY2016〜FY2018で承継後より低い）を、作成者未使用のFY2018有報（第95期）とFY2026上期の計画で検定し、比率変化を境界成分と絶対額成分に分解。 | 予測1は成立した。FY2018の電力ネットワーク比率は約35%で、承継後のFY2019計画約46%、FY2025実績約69%より低い。しかし分解すると、境界変更直後の段差は約11pt（FY2018→FY2019計画）にとどまる。残りの約23ptは、送配電投資の絶対額が約1,147億円から約2,264億円へほぼ倍増したことによる（C-CHUBU-GR-011）。したがって『比率は主に境界で決まる』は、中部の現水準については不成立である。戦略宣言との乖離ではないという点（H-CHUBU-G-03の棄却部分）は維持される。改訂版H-CHUBU-GR-03（二成分）を登録した。 | K-CHUBU-GR-002 |
| V-ITOCHU-GR-008 | H-XG-02 | supports | False | FY2004〜FY2025 | ITOCHU-general-W5 (opus/high) | 伊藤忠について、連結人員の増加年をM&A型（子会社化の注記がある年）とそれ以外に分け、本体人員の反応を点検。予測（FY2026〜FY2028のM&A年に本体±5%以内）は未到来のため、過去のM&A年での整合を確認。 | 子会社化が注記・沿革で確認できる年（FY2011：Kwik-Fit等、連結+12.8%・本体−1.1%、FY2018：ユニー・ファミリーマートHD株式取得、連結+17.3%・本体0.0%）では本体人員はほぼ動かず、H-XG-02の『グループ外取込みには本体が反応しない』と整合する。伊藤忠の長期弾性0.03は、成長の大半が子会社層・M&Aで起きたことと矛盾しない。ただし伊藤忠には本体主導の内部成長年を識別できる系列がなく、仮説の対照部分（内部成長には0.4〜1.2で反応）は伊藤忠では検定できない。 |  |
| V-ITOCHU-GR-009 | H-XG-04 | supports | True | FY2005〜FY2025 | ITOCHU-general-W5 (opus/high) | 総合商社部分の予測（回復が3年を超える例は損失が2期以上続いた場合に限られる）と反証条件（黒字が続いたのに4年以上戻らない例）を、伊藤忠の持分比率系列（2015年版AR10カ年の2005〜2014年度と有報のFY2015〜FY2025）で点検。 | 伊藤忠のFY2005〜FY2025の持分比率ショックはFY2008、FY2015、FY2018〜FY2019で、いずれも黒字が続く中で1〜3年で回復し、4年以上戻らない例はない。反証条件は成立しない。ただし伊藤忠には同期間に2期以上の連続損失がなく、仮説の判別部分（連続損失時に3年超となる）を検定する事象は存在しない。FY2018ショックからFY2021の回復までの3年は時定数の上限に当たる。 |  |
| V-JPOWER-GR-001 | H-JPOWER-G-01 | contradicts | True | FY2013〜FY2025 | JPOWER-general-W5 (opus/high) | origin re-validation after counterexample K-PWR-G-006：V-PWR-G-010が用いなかった年度（FY2013、FY2015〜FY2017、FY2020、FY2022〜FY2023）の有報からセグメント利益・設備投資を取得し、FY2013〜FY20 | 反例は維持される。海外設備投資比率はFY2014 51.2%のあとFY2015 9.1%、FY2016 1.3%、FY2017 5.1%、FY2018 4.4%、FY2021 29.7%、FY2022 10.6%、FY2023 3.2%、FY2024 16.8%、FY2025 31.9%で、制度改革後に「上昇し5割超を維持」した年はない（予測1不成立）。電気（発電）事業の利益構成比はFY2013 73.2%→FY2016 32.2%→FY2018 20.8%→FY2022 31.8%→FY2024 48.8%→FY2025 28.5%と非単調（予測2不成立）。海外利益の年度間分散が大きい点（予 | K-PWR-G-006 |
| V-JPOWER-GR-002 | H-JPOWER-G-02 | mixed | True | 1995〜2026 | JPOWER-general-W5 (opus/high) | origin re-validation after counterexample K-PWR-G-009：元仮説の3予測を、反例（他社の非企画系社長下の長期原子力コミットメント）と自社の追加資料（FY2015の電源種別設備投資、2026年の社長交代、大間審査経緯）で再点検。 | 予測1（大間の見通しは審査節目ごとに更新され繰り延べ）：2014年12月申請から2024年11月基準津波・2025年5月基準地震動の概ね妥当評価まで約11年で方向は整合（C-JPOWER-G-018）。予測2（次代社長も企画系）：2026年4月就任の社長も経営企画部長経験者で成立（C-JPOWER-G-047）。ただし社内で説明変数が変動しないため、予測の成立は企画系権限と長期コミットメントの結び付きを示さない。反例K-PWR-G-009（中部・東電の販売・法人営業系社長の下でも原子力の長期コミットメントが維持）により、企画系社長は必要条件でないことは覆らない。予測3（大間投資は低水準で維持） | K-PWR-G-009 |
| V-JPOWER-GR-003 | H-JPOWER-G-03 | mixed | True | FY2014〜FY2025 | JPOWER-general-W5 (opus/high) | origin re-validation after counterexample K-PWR-G-007：給与算定基準の変更年度を特定し（FY2015〜FY2017・FY2022・FY2023の有報）、同一基準の給与系列と、就業人員＋出向人員等の在籍系列で分社前後を再比較（RUN-JPOWER-G | 予測1（提出会社人員の段差・連結±3%）：成立（提出会社2,449→1,722人、連結−1.5%）。さらに就業＋出向人員等の在籍合計はFY2018 3,074人→FY2021 3,026人（−1.6%）で、段差は主に出向への区分移動と整合（C-JPOWER-GR-008、推論）。予測2（分社後に平均給与上昇）：算定基準の変更はFY2023（第72期）と確定し（C-JPOWER-GR-006）、同一基準（管理職等除外）ではFY2018 7,980,312円→FY2021 7,939,362円（−0.5%）→FY2022 8,045,816円（FY2018比+0.8%）でほぼ横ばい。反証条件「分社 | K-PWR-G-007 |
| V-JPOWER-GR-004 | H-PWR-G-08 | contradicts | True | FY2013〜FY2025 | JPOWER-general-W5 (opus/high) | 事前登録予測の検定。作成タスク（XFER-general-PWR-W2）が用いなかったFY2013・FY2015〜FY2017・FY2020・FY2022〜FY2023のセグメント利益・設備投資・経営成績説明を追加し、海外利益の前年比符号と円/ドル年度平均（S-PWR-G-009）の変化方向の一致（ | 予測2：海外利益の前年比符号と円/ドル年度平均の変化方向の一致は10区間中4（FY2014→15は円安下で為替差損等により減益、FY2015→16は円高下でウタイ通年稼働により増益、FY2024→25は小幅円高下で+60,353百万円）で、過半一致は不成立。予測3：改革前FY2013〜FY2015（平均15.6%、範囲0.1〜27.1%）と改革後FY2017〜FY2020（平均42.7%、範囲38.8〜48.8%）は全値が分離し（順位の正確確率は片側0.05）、「段差なし」は不成立。ただし反証条件（改革後に持続的に定着し変動が小さくなる）は、FY2016〜FY2020の標準偏差3.9ptと一時 |  |
| V-JPOWER-GR-005 | H-PWR-G-07 | mixed | True | FY2015〜FY2025 | JPOWER-general-W5 (opus/high) | 事前登録された命題のうちJ-POWER成分（送変電比率2割前後）を、FY2015とFY2024〜FY2025の設備投資内訳で点検。中部・関電・東電に関する予測1〜3は本タスクの範囲（JPOWERのみ）外で未検定。 | J-POWERの送変電設備投資比率はFY2024 21.8%、FY2025 23.5%（算出）で「2割前後」と整合。ただしFY2015は送変電8,090百万円で総計の6.4%にすぎず、発電を連結外へ移す境界変更なし（法的分離後も送変電子会社は連結）に約3.7倍へ上昇した。上昇は佐久間周波数変換所増強等の系統増強案件（C-JPOWER-G-054）と整合し、規制事業比率の企業内の時間変化は境界ではなく案件で動きうる。企業間の水準差を境界で説明する命題とは矛盾しないが、「主に境界で決まる」の適用は企業間比較に限られる。 |  |
| V-JPOWER-GR-006 | H-XG-02 | inconclusive | True | FY2010〜FY2025 | JPOWER-general-W5 (opus/high) | J-POWERへの適用検定：境界変更を含まない窓・分社後の窓・GENEX取得年（FY2024）の連結と提出会社人員の変化を比較し、提出会社の就業＋出向人員等も確認（RUN-JPOWER-GR-01 D）。 | GENEX取得年（FY2023→FY2024）は連結+0.6%で「連結+10%以上のM&A年」の条件に該当せず予測1は検定不能。J-POWERは連結人員がFY2013〜FY2025に7,078〜7,285人とほぼ一定で内部成長がなく、弾性（本体/連結）は分母がほぼゼロで定義できない。境界変更を含まないFY2014→FY2019は連結−0.3%・提出会社+3.5%、分社後FY2020→FY2025は連結+0.6%・提出会社+15.8%で、提出会社の変化は連結の成長ではなく出向との区分移動（在籍合計2,994〜3,154人）で生じている。反証条件には該当しないが、H-XG-02の変数（内部成長／M |  |
| V-JPOWER-GR-007 | H-XG-04 | inconclusive | True | FY2010〜FY2025 | JPOWER-general-W5 (opus/high) | J-POWERへの適用検定：FY2010〜FY2025の連結自己資本比率の前年差を全年度で確認し、予測1の条件（3pt以上の低下）の有無を判定（RUN-JPOWER-GR-01 F）。 | J-POWERの連結自己資本比率は16年間で最大低下が−0.9pt（FY2018）で、3pt以上の低下は一度もなく予測1の条件が発生していない。経常利益は全年度黒字（FY2011の36,619百万円が最小）で、比率は利益蓄積とFY2014の増資（+4.3pt）で上昇した。仮説と矛盾する観測はないが、検定に必要なショックがないため判定不能。 |  |
| V-JPOWER-GR-008 | H-PWR-G-10 | supports | True | FY2015〜FY2025 | JPOWER-general-W5 (opus/high) | J-POWERの追加データ（作成時・V-XG-003で未使用の出向人員等FY2015〜17・FY2022〜23・FY2025と、同一基準のFY2022給与）で予測3と機構を点検（RUN-JPOWER-GR-01 D・E）。 | 予測3（同一算定基準で分社前後の提出会社平均給与の変化は±5%以内）：FY2018→FY2021 −0.5%、FY2018→FY2022 +0.8%で成立。機構（出向・転籍によるグループ内再配置）：就業＋出向人員等の在籍合計がFY2018→FY2021で−1.6%と保存され、分離が主に出向形式で行われたことと整合。今後の再編を対象とする予測1・2は未到来。 |  |
| V-MARUBENI-GR-006 | H-XG-02 | mixed | True | FY2005〜FY2025 | MARUBENI-general-W5 (opus/high) | pending validation（作成者XFER-general-CROSS-W4以外による独立検証）：丸紅の作成者未使用データ（FY2005→FY2010の局面、FY2015、M&A年FY2013）で「本体人員の弾性は成長経路で決まり、総合商社の非弾性はM&A・子会社層成長の帰結」を点検（RU | 予測1に対応するM&A年（FY2013、Gavilon取得期、連結+17.4%）の本体変化は+3.0%で±5%以内（ただしこの点は作成者も使用）。一方、FY2005→FY2010には総合商社の丸紅で本体と連結がほぼ同率で拡大（ε≈1.08）しており、商社の非弾性は全期間の性質ではない。この局面の連結増の内訳（M&Aか内部成長か）は未取得のため、成長経路による説明が成り立つかは判定できず、人事方針（採用拡大）による説明（H-TRG-G-10の水準ドリフト）とも区別できない。 |  |
| V-MARUBENI-GR-007 | H-XG-04 | supports | True | FY2001〜FY2025 | MARUBENI-general-W5 (opus/high) | pending validation（作成者XFER-general-CROSS-W4以外による独立検証）：丸紅の持分比率ショック（FY2015、FY2019）と2000年代初頭の再建を、ショック後の利益の符号と外部資本の有無で点検（作成者未使用の2016年永久劣後ローン、2003年優先株、FY20 | FY2019（損失1期）後は利益が正に戻り、外部資本なしに3年で回復した。FY2015（損失なし・包括損益マイナス）は1年で回復し、資本性調達（劣後ローン）が持分増加の過半を占めたが、それを除いても回復は達成されている。FY2001（損失）後の再建は優先株・転換社債の転換を伴い、純資産増加の約34%を占めた。予測「総合商社で回復が3年を超えるのは損失が2期以上続いた場合に限る」への反例はなく、反証条件（損失2期以上で増資なし3年以内回復、黒字で4年以上未回復）にも該当しない。時定数が利益の符号と外部資本で決まるという主張と整合する。 |  |
| V-SUMITOMO_CORP-GR-007 | H-XG-02 | supports | True | FY2003-FY2025 | SUMITOMO_CORP-general-W5 (opus/high) | 未検証仮説の検証（住友商事データ）：作成者（XFER-general-CROSS-W4）のRUN-XG-01で未使用のFY2003〜FY2007（連結が約2倍化）とFY2015・FY2018（連結−10%超）の本体反応を確認（RUN-SUMITOMO_CORP-GR-01 [B]）。 | 子会社層での成長・縮小に本体はほぼ反応しない：連結+10%超の5年（FY2004〜FY2007、FY2019）の本体変化は−0.9〜+1.7%、連結−10%超の2年（FY2015・FY2018）は−0.1%と+0.7%。長期弾性は0.03〜0.16。仮説の「グループ外からの取り込み（M&A）には本体が反応しない」側は住友商事で支持。ただし住友商事の連結増加がM&Aか子会社の内部成長かは分解できておらず、「本体が施工・運営を担う内部成長には0.4〜1.2」の側は住友商事では検定対象がない。 |  |
| V-SUMITOMO_CORP-GR-008 | H-XG-04 | supports | True | FY2003-FY2025 | SUMITOMO_CORP-general-W5 (opus/high) | 未検証仮説の検証（住友商事データ）：住友商事の持分比率・持分額ショック5件で、ショック後の利益の符号、損失の連続期数、外部資本の有無と回復年数を照合（RUN-SUMITOMO_CORP-GR-01 [A]）。 | 回復済み5件（比率2件・持分額3件）はすべて増資なしで1〜3年以内に回復し、当期損失が2期以上続いた例はない（最長はFY2020の1期）。「回復が3年を超えるのは損失が2期以上続いた場合に限る」に反する例はなく、FY2019ショックでは回復が黒字転換後に進んだ点も仮説の機構と整合。ただし住友商事には損失2期連続の例がなく、仮説の条件側（2期連続損失なら3年超）は検定できないため、支持は弱い。 |  |
| V-TEPCO-GR-009 | H-PWR-G-07 | mixed | True | FY2016〜FY2025（4時点） | TEPCO-general-W5 (opus/high) | 東電に関する予測3（PG比率はHD化以降、過半近傍を維持）を、FY2016・FY2020・FY2023・FY2025の連結設備投資とPG・HDのセグメント設備投資で検定し、JERA承継（2019年4月）前後の変化と、境界変更のない期間（FY2020→FY2025）の変化を分離（RUN-TEPCO-G | PG/連結は38.1%（FY2016）→46.6%（FY2020）→48.5%（FY2023）→53.0%（FY2025）、PG/(PG+HD)は44.3%→49.8%→52.2%→57.4%。FY2016はJERAへの既存火力承継前で過半近傍とは言えず、予測3の「HD化以降維持」は不成立。FY2016→FY2020の上昇は、火力のグループ外移管（2019年4月）という境界効果の方向と整合する（中部の予測1と同型）。しかしFY2020→FY2025の上昇（PG設備投資2,839億円→4,795億円）は境界変更のない期間に起きており、境界ではなく送配電設備投資そのものの増加（更新・需要対応：競合 |  |
| V-TEPCO-GR-011 | H-XG-02 | supports | True | FY2018〜FY2020 | TEPCO-general-W5 (opus/high) | 東電に該当する予測3（グループ内分社では連結人員の変化が±3%以内、本体は段差）を、作成者が使っていない2020年4月のリニューアブルパワー承継（グループ内）で検定し、対照として2019年4月のJERA既存火力承継（グループ外）を比較（RUN-TEPCO-GR-01 [E]）。 | グループ内分社（2020年4月）：連結37,892人→37,891人（±0.0%）、提出会社8,291人→7,180人（−13.4%、RPの2020年度末1,348人と同程度の規模）で、連結保存・本体段差の予測どおり。グループ外移管（2019年4月）：連結41,086人→37,892人（−7.8%）、提出会社−0.2%で、外部移管では連結が段差で減るという対照の挙動とも一致。→ 東電に該当する予測は支持。M&A年の予測1は東電に該当事例がなく未検定。 |  |
| V-TEPCO-GR-012 | H-XG-04 | inconclusive | True | FY2020〜FY2026上期 | TEPCO-general-W5 (opus/high) | 東電の自己資本比率の低下局面（FY2020 25.8%→FY2022 22.8%、FY2024 25.1%→FY2025 21.8%）を、ショック後の経常損益の符号と増資の有無で点検。 | FY2020→FY2022の低下（2年で−3.0pt、FY2022は経常損失）の後、FY2023に経常が4,255億円の黒字へ戻り、増資なしでFY2024に25.1%まで回復した（2年で+2.3pt、元の25.8%には未達）。FY2024→FY2025の−3.3pt（災害特別損失による純損失、経常は黒字）の後、FY2026上期は22.2%（+0.4pt）。いずれも「黒字の社のみ増資なしで回復しうる」と矛盾しないが、前者は単年の低下幅が3pt未満（FY2022単年−2.0pt）で予測の閾値に満たず、後者は3年の期限（FY2028）が未到来。反証条件（黒字が続いたのに4年以上戻らない）の判定はFY |  |
| V-TEPCO-GR-014 | H-PWR-G-10 | supports | True | FY2018〜FY2020 | TEPCO-general-W5 (opus/high) | 予測1（グループ内再編で連結±3%）・予測2（グループ外移管で連結が段差減少）を、作成者が使っていない東電の2019年（JERA既存火力承継）と2020年（リニューアブルパワー承継）で検定。 | グループ内（2020年）：連結±0.0%で予測1成立。グループ外（2019年）：連結−7.8%の段差で予測2の方向に成立（移管人数そのものは未確認で「移管先の人員規模に近い段差」の数量比較は未実施）。予測3（給与±5%）は、提出会社平均給与がFY2020 8,192,027円→FY2025 8,828,772円（+7.8%、平均年齢45.3→45.1歳）で分社年の比較ではないため検定対象外。 |  |
| V-SOJITZ-GR-010 | H-XG-02 | mixed | False | FY2010〜FY2025 | SOJITZ-general-W5 (opus/high) | 事前登録予測の照合（双日）：M&A年（連結+10%以上）の本体反応と、M&A年以外の本体の動きを双日パネルで分解（RUN-SOJITZ-GR-01）。 | M&A年3件の本体変化は+0.3〜+0.7%で予測（±5%以内）と整合。M&A年以外の年次傾きも0.061と小さく、双日の本体人員の長期変化は連結の成長経路（M&Aか内部成長か）ではなく、2年の段差（人事方針・定義）で生じている。「非弾性は成長がM&A・子会社層で起きることの帰結」という説明は双日では必要条件にとどまり、本体側の方針という別の変数が残る。 |  |
| V-SOJITZ-GR-011 | H-XG-04 | supports | True | FY2002〜FY2006 | SOJITZ-general-W5 (opus/high) | 事前登録予測の照合（総合商社側）：双日2004年3月期〜2007年3月期（日本基準、作成者未使用）の連続損失と資本取引で「回復が3年を超える例は損失2期以上に限られる」「損失が続く中で増資なしの回復は起きない」を点検。 | 双日は2期連続損失の下で、比率の維持を優先株による外部資本（計6,260億円）と資産圧縮で達成し、増資なしの回復例ではない（反証条件不該当）。黒字転換後（2006年3月期〜）は利益と転換による資本増加で比率が上昇した。予測と整合するが、統合前のショック規模が二次資料のみで、回復年数は定義できない。 |  |
| V-OBAYASHI-GR-009 | H-XG-02 | supports | True | FY2015–FY2025 | OBAYASHI-general-W5 (opus/high) | 事前登録予測（M&A年は本体人員±5%以内、総合建設の長期弾性≥0.3）を、作成者が用いていないFY2024末の人員（FY2024有報）とGCON社取得年度（FY2025）で点検。 | FY2015→FY2025の長期弾性（対数差の比）は単体+12.7%/連結+31.7%で約0.43（≥0.3、予測と整合）。GCON社を取得したFY2025は連結+4.2%・単体+0.9%で、M&A年の閾値（連結+10%以上）に達しないため予測1は適用外だが、本体がほぼ動かない点は仮説の方向と一致。連結増加の主因は海外子会社（海外土木350→1,601人等）で、成長経路説と整合。Multiplex社（2026-10取得）の連結はFY2026に入り、M&A年の検定対象となる。 |  |
| V-TAISEI-GR-009 | H-XG-02 | mixed | True | FY2021–FY2025 | TAISEI-general-W5 (opus/high) | 作成者（RUN-XG-01）が大成について使ったのはFY2015とFY2025の端点の長期弾性のみで、M&A年の年次変化（[C]境界変更イベント）には大成が含まれていない。大成のM&A年2件（FY2023 PS三菱、FY2025 東洋建設）の連結・提出会社の人員変化で予測1（連結+10%以上のM&A | 一部成立。FY2023は連結+12.6%に対し提出会社+1.2%で予測帯内。FY2025は連結+12.9%に対し提出会社+5.8%で、±5%の帯をわずかに外れた（C-TAISEI-GR-013）。反証条件（M&A年に本体+10%以上が2件以上）には当たらない。FY2025の提出会社増はM&Aと無関係の内部成長（採用増）がM&A年に重なったものとみられ、「M&A年の本体変化±5%」という予測は、内部成長が同年に起きる施工主体の企業では帯が狭すぎる。M&Aによる連結増に本体が反応しないという中核（弾性≈0）は、FY2023・FY2025とも本体増が連結増の半分未満である点で整合する。 |  |
| V-KANDENKO-GR-011 | H-XG-02 | supports | True | FY2004–FY2008 | KANDENKO-general-W5 (opus/high) | 作成者（RUN-XG-01、FY2008–FY2025）が使っていない第95期有報の連結・提出会社人員FY2004–FY2008で、内部成長期の弾性とM&A年の本体反応を点検（RUN-KANDENKO-GR-01 [B]）。 | 関電工について予測と整合。内部成長期FY2004→FY2007の弾性は0.93（連結+4.5%、提出会社+4.2%）で「内部成長が主の企業で0.3以上」を満たす。川崎設備工業を連結したFY2008は連結+7.9%（条件の+10%未満）・提出会社+2.6%で、増分620人のうち462人が提出会社外であり、M&Aに本体がほぼ反応しないという方向とも整合する。 |  |
| V-TAKENAKA-GR-008 | H-XG-02 | supports | True | FY2008〜FY2025 | TAKENAKA-general-W5 (opus/high) | 未検証仮説の検証（竹中データ）：提出会社人員の連結人員に対する弾性（Δln提出会社/Δln連結）を、竹中の2008・2012・2015・2020・2025年の就業人員で窓ごとに算出し、予測2（総合建設の長期弾性≥0.3）を判定（RUN-TAKENAKA-GR-01 [D]）。 | 弾性は2008→2025で0.37、2012→2025で0.66、2015→2025で0.74、2015→2020で1.11、縮小期2008→2012で1.18（提出会社−6.9%、連結−5.8%）と、5年以上の窓はすべて0.3以上で予測2に合う。2020→2025は0.35と下限に近く、同期間に子会社が54→59社（FY2019→FY2025）に増えており、グループ外の取り込み・子会社層での増加が弾性を下げる方向に働いた可能性がある（M&A分の識別は未実施）。竹中の成長は本体が施工を担う内部成長型で、仮説の分類と整合する。 |  |
| V-KAJIMA-GR-010 | H-XG-02 | supports | True | FY2016–FY2025 | KAJIMA-general-W5 (opus/high) | 長期弾性（本体人員/連結人員）の予測（総合建設は境界変更を除く5年以上の窓で0.3以上）を、作成者が使用した端点（FY2016・FY2025、RUN-XG-01）に加え、未使用の中間点FY2021・FY2023で窓を分けて点検。 | 対数変化での弾性はFY2016→FY2025で0.64（作成者と同値）、FY2016→FY2021で0.37（本体7,611→8,080、連結16,422→19,295）、FY2021→FY2025で1.11（本体→8,959、連結→21,170）。5年窓でも0.3以上を維持し予測と整合。連結増加の内訳は海外関係会社4,369→5,955→6,158→6,599人（C-KAJIMA-G-049、C-KAJIMA-GR-011）で、前半の窓で弾性が低いのは海外子会社層の増加が大きいことと整合する（M&Aの有無は未確認）。 |  |
| V-EXEO-GR-010 | H-XG-02 | supports | False | FY2009〜FY2025 | EXEO-general-W5 (opus/high) | EXEO固有の年次点検：本体人員と連結人員の年次対数変化（FY2010〜FY2025）を、M&A年・企業結合の重要性（FY2022・FY2025の注記）と照合。 | 連結+10%以上の年はFY2018（連結+45.7%対数、本体+1.5%）のみで、予測（M&A年の本体±5%以内）と整合。長期でも本体の弾性は小さい（RUN-XG-01でε=0.07）。例外はFY2022で、連結+5.7%・本体▲8.5%（対数）と本体が段差で減ったが、グループ内分社の記載はなく（C-EXEO-GR-009）、H-XG-02の三類型（M&A・内部成長・グループ内分社）のどれに当たるか未確認。仮説の反証条件には触れない。 |  |

## 転用（13）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|
| X-PWR-G-003 | H-KEPCO-G-01 | KEPCO | JPOWER | not_applicable | V-PWR-G-004 | J-POWERは運転中の原子力を持たない（大間建設中）。 |
| X-PWR-G-006 | H-JPOWER-G-03 | JPOWER | KEPCO | partially_supported | V-PWR-G-016 | 連結+0.3%で連結安定は成立。提出会社給与のFY2020値未取得。 |
| X-PWR-G-007 | H-JPOWER-G-03 | JPOWER | CHUBU | partially_supported | V-PWR-G-016 | 2020年分社で連結−0.7%、提出会社給与+8.9%（J-POWERと逆方向）。グループ外移管（JERA承継・トーエネック連結除外）では連結が段差減少し、条件付き。 |
| X-PWR-G-008 | H-JPOWER-G-03 | JPOWER | TEPCO | partially_supported | V-PWR-G-016 | 2016年HD化で連結−1.9%。提出会社給与のFY2015値未取得。 |
| X-PWR-G-011 | H-CHUBU-G-04 | CHUBU | JPOWER | not_applicable | V-PWR-G-017 | J-POWERは小売供給区域を持たない卸電気事業者。 |
| X-PWR-G-013 | H-TEPCO-G-01 | TEPCO | JPOWER | refuted | V-PWR-G-018 | 自己資本比率20〜26%で海外へ大規模自社投資。 |
| X-PWR-G-016 | H-TEPCO-G-02 | TEPCO | JPOWER | refuted | V-PWR-G-019 | 順位相関+0.19。卸・海外炭事業を持つため燃料上昇が増益に働く年がある（FY2022最高益）。 |
| X-PWR-G-017 | H-JPOWER-G-02 | JPOWER | CHUBU | refuted | V-PWR-G-020 | 販売系社長の下で浜岡の長期コミットメントを維持。 |
| X-PWR-G-018 | H-JPOWER-G-02 | JPOWER | TEPCO | refuted | V-PWR-G-020 | 法人営業・小売系社長の下で柏崎刈羽再稼働を実現。 |
| X-XG-006 | H-PWR-G-10 | PWR | RED | supported | V-XG-003 | 三菱地所設計の分社（2001）で連結−0.5%、本体−33%。 |
| X-XG-007 | H-PWR-G-10 | PWR | EIC | supported | V-XG-003 | エクシオ2018年の株式交換：連結Δln+0.457、本体+0.015（グループ外取り込みの段差）。 |
| X-XG-008 | H-PWR-G-10 | PWR | HVC | supported | V-XG-003 | 高砂FY2025の連結化：連結+24%、本体+4%。 |
| X-XG-039 | H-PWR-G-09 | PWR | RED | supported | V-XG-021 | 配分の仕組みが経歴より持続。 |

## 反例（6）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-PWR-G-006 | H-JPOWER-G-01 | JPOWER | JPOWER | revalidated | JPOWER-general-validation | 海外設備投資比率は制度改革前のFY2014が51.2%で最高、改革後のFY2018は4.4%。海外利益はFY2018に既に電気事業を上回っていた。 |
| K-PWR-G-007 | H-JPOWER-G-03 | JPOWER | JPOWER,CHUBU | revalidated | JPOWER-general-validation | J-POWER提出会社の平均年間給与は同一算定基準（管理職等除外）でFY2018→FY2021に−0.5%。FY2024の大幅上昇は管理職を含む算定への基準変更後。中部は分社で+8.9%と逆方向。 |
| K-PWR-G-009 | H-JPOWER-G-02 | CHUBU; TEPCO | JPOWER | revalidated | JPOWER-general-validation | 販売・法人営業系の社長（中部・東電）の下でも長期原子力コミットメントが維持されており、企画系社長は必要条件でない。 |
| K-TOYOTA_TSUSHO-GR-01 | H-XG-04 | TOYOTA_TSUSHO FY2011〜FY2017（S-TOYOTA_TSUSHO-G-006、S-TOYOTA_TSUSHO-GR-001） | SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,TEPCO,CHUBU,KEPCO,JPOWER | open | XFER-general-CROSS | 豊田通商ではFY2012→FY2014の自己資本増加約3,656億円のうち当期純利益は1,406億円で、大半がその他の包括利益（為替換算・有価証券評価、約3,343億円）だった。FY2015のショックも当期損失（△193億円）ではなくOCI（約△1,623億円）が主導し、資産合計−11.7%が比率低下を緩和した。H-XG-04の変数（ショック後の利益の符号・外部資本）だけでは回復速度とショックの大きさを説明できず、OCIと分母（資産）の経路を加える必要がある。 |
| K-KEPCO-GR-001 | H-XG-04 | 関西電力 FY2010〜FY2023の連結自己資本比率（C-KEPCO-GR-007） | TEPCO,CHUBU,KEPCO,JPOWER,SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU | open | XFER-general-CROSS-W4 | 関電は震災後に自己資本比率が11.4pt低下し、FY2015〜FY2021の7期連続経常黒字・FY2015〜FY2019は増資なしでも、震災前水準（24.8%）への復帰に底から9年（FY2023）を要した。H-XG-04 v1の反証条件『黒字が続いたのに4年以上戻らない例』に該当。回復時間は黒字の符号ではなく低下幅と上昇速度の比に依存する可能性（改訂版H-KEPCO-GR-02）。中部（2年で回復）との差は低下幅の差で説明できるかを発見元で再検証すること。 |
| K-CHUBU-GR-002 | H-PWR-G-07 | CHUBU | CHUBU,KEPCO,TEPCO,JPOWER | revalidated | KEPCO-general-validation,TEPCO-general-validation,JPOWER-general-validation | 中部の送配電投資比率の上昇（FY2018約35%→FY2025約69%）のうち、火力のJERA移管による境界の段差は約11ptにとどまり、約23ptは送配電投資の絶対額の倍増（約1,147→約2,264億円）による。『比率は主に境界で決まる』は中部の現水準に当てはまらない。関電・東電でも送配電投資の絶対額の推移で再確認が必要。 |
