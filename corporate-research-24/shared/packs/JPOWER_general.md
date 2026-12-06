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

## 資料（17）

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
| S-PWR-G-006 | statistics | Federal Reserve Bank of St. Louis（原典IMF） | None | 1992-01〜2026-10 | full |  | FRED: Global price of LNG, Asia (PNGASJPUSDM, 月次, USD/MMBtu; IMF Primary Commodi | https://fred.stlouisfed.org/graph/fredgraph.csv?id=PNGASJPUSDM |
| S-PWR-G-007 | statistics | Federal Reserve Bank of St. Louis（原典IMF） | None | 1992-01〜2026-10 | full |  | FRED: Global price of Brent Crude (POILBREUSDM, 月次, USD/bbl) | https://fred.stlouisfed.org/graph/fredgraph.csv?id=POILBREUSDM |
| S-PWR-G-008 | statistics | Federal Reserve Bank of St. Louis（原典IMF） | None | 1992-01〜2026-10 | full |  | FRED: Global price of Coal, Australia (PCOALAUUSDM, 月次, USD/t) | https://fred.stlouisfed.org/graph/fredgraph.csv?id=PCOALAUUSDM |
| S-PWR-G-009 | statistics | Federal Reserve Bank of St. Louis（原典FRB  | None | 1971-01〜2026-11 | full |  | FRED: Japanese Yen to U.S. Dollar Spot Exchange Rate (EXJPUS, 月次) | https://fred.stlouisfed.org/graph/fredgraph.csv?id=EXJPUS |

## 査読記録の範囲と限界（18）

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

## 主張（61）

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

## 数値（123）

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

## 仮説（全版・全状態 10）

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

## 検証（9）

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

## 反例（3）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-PWR-G-006 | H-JPOWER-G-01 | JPOWER | JPOWER | returned | JPOWER-general-validation | 海外設備投資比率は制度改革前のFY2014が51.2%で最高、改革後のFY2018は4.4%。海外利益はFY2018に既に電気事業を上回っていた。 |
| K-PWR-G-007 | H-JPOWER-G-03 | JPOWER | JPOWER,CHUBU | returned | JPOWER-general-validation | J-POWER提出会社の平均年間給与は同一算定基準（管理職等除外）でFY2018→FY2021に−0.5%。FY2024の大幅上昇は管理職を含む算定への基準変更後。中部は分社で+8.9%と逆方向。 |
| K-PWR-G-009 | H-JPOWER-G-02 | CHUBU; TEPCO | JPOWER | returned | JPOWER-general-validation | 販売・法人営業系の社長（中部・東電）の下でも長期原子力コミットメントが維持されており、企画系社長は必要条件でない。 |
