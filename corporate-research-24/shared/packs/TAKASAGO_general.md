# 証拠パック｜TAKASAGO｜general（正本台帳からの自動生成・引用は各レコードIDで行う）

## 法人同定

```json
{
 "status": "verified",
 "legal_name": "高砂熱学工業株式会社",
 "legal_name_en": "Takasago Thermal Engineering Co., Ltd.",
 "corporate_number": "3010001008749",
 "securities_code": "1969",
 "listed": true,
 "established": "1923-11（高砂煖房工事株式会社として設立、1943-07に現商号へ改称）",
 "headquarters": "東京都新宿区新宿六丁目27番30号",
 "boundaries": [
  {
   "period": "1923〜現在",
   "entity": "高砂熱学工業株式会社",
   "relation": "self",
   "scope_note": "提出会社（単体）。EDINETコードE00149。法人番号は本W1では未確認",
   "source_ids": [
    "S-TAKASAGO-G-001"
   ]
  },
  {
   "period": "FY2014〜FY2025",
   "entity": "高砂熱学工業グループ（連結）",
   "relation": "self",
   "scope_note": "連結子会社15社（FY2025）、持分法適用関連会社2社。FY2025にTHS・プロンプト・テクノ・サービスを連結化し連結従業員が増加",
   "source_ids": [
    "S-TAKASAGO-G-001",
    "S-TAKASAGO-G-007"
   ]
  },
  {
   "period": "2012〜現在",
   "entity": "TMES株式会社（旧株式会社丸誠）",
   "relation": "subsidiary",
   "scope_note": "保守・設備総合管理。2014年に完全子会社化・統合",
   "source_ids": [
    "S-TAKASAGO-G-001"
   ]
  },
  {
   "period": "1972〜現在",
   "entity": "日本ピーマック株式会社",
   "relation": "subsidiary",
   "scope_note": "空調機器等の設計・製造・販売",
   "source_ids": [
    "S-TAKASAGO-G-001"
   ]
  }
 ],
 "consolidation_notes": "提出会社は設備工事事業のみ。売上高・完成工事高は連結/単体で別系列。FY2025の連結範囲拡大（THS等）で連結従業員・海外売上に不連続がある。FY表記は事業年度開始年（FY2025=2025-04〜2026-03、第146期）。",
 "single_source_fields": [
  "corporate_number"
 ],
 "verification_issues": [],
 "source_ids": [
  "S-TAKASAGO-G-001",
  "S-TAKASAGO-G-007",
  "S-CORE-016",
  "S-TAKASAGO-E-001",
  "S-TAKASAGO-E-002",
  "S-TAKASAGO-E-006",
  "S-TAKASAGO-E-010"
 ]
}
```

## 資料（23）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-016 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-12-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 1969.T (Takasago Thermal Engineering Co., Ltd.) | https://query1.finance.yahoo.com/v8/finance/chart/1969.T?range=max&interval=1mo&events=div,split |
| S-HVC-G-001 | securities_report | 高砂熱学工業株式会社（EDINET提出） | 2017-06 | FY2016 (2016-04-01〜2017-03-31) | partial |  | 高砂熱学工業 有価証券報告書 第137期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100AIV7.pdf |
| S-HVC-G-002 | securities_report | 高砂熱学工業株式会社（EDINET提出） | 2021-06 | FY2020 (2020-04-01〜2021-03-31) | partial |  | 高砂熱学工業 有価証券報告書 第141期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100LL2N.pdf |
| S-HVC-G-003 | earnings_release | 高砂熱学工業株式会社（TDnet） | 2026-11-13 | H1 FY2026 (2026-04-01〜2026-09-30) | full |  | 高砂熱学工業 2027年3月期 第2四半期（中間期）決算短信〔日本基準〕（連結） | https://www.release.tdnet.info/inbs/140120261112576087.pdf |
| S-HVC-G-004 | ir_presentation | 高砂熱学工業株式会社（TDnet） | 2026-11-13 | H1 FY2026 | partial |  | 高砂熱学工業 2026年度 第2四半期決算説明資料 | https://www.release.tdnet.info/inbs/140120261112577469.pdf |
| S-HVC-G-012 | earnings_release | 株式会社大気社（TDnet） | 2026-11-10 | H1 FY2026 (2026-04-01〜2026-09-30) | partial |  | 大気社 2027年3月期第2四半期（中間期）決算短信〔日本基準〕(連結) | https://www.release.tdnet.info/inbs/140120261110570464.pdf |
| S-HVC-G-013 | earnings_release | 新日本空調株式会社（TDnet） | 2026-11-12 | H1 FY2026 | partial |  | 新日本空調 2027年3月期 第2四半期（中間期）決算短信〔日本基準〕（連結） | https://www.release.tdnet.info/inbs/140120261111573175.pdf |
| S-HVC-G-014 | earnings_release | ダイダン株式会社（TDnet） | 2026-11-11 | H1 FY2026 | partial |  | ダイダン 2027年３月期 第２四半期（中間期）決算短信［日本基準］（連結） | https://www.release.tdnet.info/inbs/140120261110572215.pdf |
| S-HVC-G-015 | timely_disclosure | 高砂熱学工業株式会社（TDnet） | 2026-11-13 | FY2026通期予想 | full |  | 高砂熱学工業 業績予想の修正に関するお知らせ（2026-11-13） | https://www.release.tdnet.info/inbs/140120261111574002.pdf |
| S-HVC-G-018 | timely_disclosure | 株式会社朝日工業社（TDnet） | 2026-11-10 | 2026-11 | full |  | 朝日工業社 2027年３月期第２四半期決算発表の延期および半期報告書の提出期限延長申請の検討に関するお知らせ | https://www.release.tdnet.info/inbs/140120261110571428.pdf |
| S-TAKASAGO-G-001 | securities_report | 高砂熱学工業株式会社（EDINET提出） | 2026-06-18 | FY2025 (2025-04-01〜2026-03-31) | full | S-TAKASAGO-E-001 | 高砂熱学工業 有価証券報告書 第146期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YDOU.pdf |
| S-TAKASAGO-G-002 | securities_report | 高砂熱学工業株式会社（EDINET提出） | 2025-06-17 | FY2024 (2024-04-01〜2025-03-31) | partial |  | 高砂熱学工業 有価証券報告書 第145期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100VYJS.pdf |
| S-TAKASAGO-G-003 | securities_report | 高砂熱学工業株式会社（EDINET提出） | 2024-06-19 | FY2023 (2023-04-01〜2024-03-31) | partial |  | 高砂熱学工業 有価証券報告書 第144期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100TNK2.pdf |
| S-TAKASAGO-G-004 | securities_report | 高砂熱学工業株式会社（EDINET提出） | 2023-06-23 | FY2022 (2022-04-01〜2023-03-31) | partial |  | 高砂熱学工業 有価証券報告書 第143期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100R30N.pdf |
| S-TAKASAGO-G-005 | securities_report | 高砂熱学工業株式会社（EDINET提出） | 2022-06-21 | FY2021 (2021-04-01〜2022-03-31) | partial |  | 高砂熱学工業 有価証券報告書 第142期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100OAYB.pdf |
| S-TAKASAGO-G-006 | securities_report | 高砂熱学工業株式会社（EDINET提出） | 2020-07-27 | FY2019 (2019-04-01〜2020-03-31) | partial | S-TAKASAGO-E-003 | 高砂熱学工業 有価証券報告書 第140期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100JAKV.pdf |
| S-TAKASAGO-G-007 | securities_report | 高砂熱学工業株式会社（EDINET提出） | 2016-06-28 | FY2015 (2015-04-01〜2016-03-31) | full |  | 高砂熱学工業 有価証券報告書 第136期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S1007UR7.pdf |
| S-TAKASAGO-G-008 | securities_report | 高砂熱学工業株式会社（EDINET提出） | 2015-06-26 | FY2014 (2014-04-01〜2015-03-31) | partial | S-TAKASAGO-E-002 | 高砂熱学工業 有価証券報告書 第135期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S1005790.pdf |
| S-TAKASAGO-G-009 | diet_record | 国立国会図書館 国会会議録検索システム | 1982-04-14 | 1982 | partial |  | 第96回国会 衆議院法務委員会 1982-04-14 発言（前田宏政府委員） | https://kokkai.ndl.go.jp/txt/109605206X01419820414/50 |
| S-TAKASAGO-G-010 | diet_record | 国立国会図書館 国会会議録検索システム | 2002-04-08 | 2002 | partial |  | 第154回国会 衆議院予算委員会 2002-04-08 発言（細川律夫委員） | https://kokkai.ndl.go.jp/txt/115405261X02420020408/282 |
| S-TAKASAGO-G-011 | diet_record | 国立国会図書館 国会会議録検索システム | 1986-05-16 | 1986 | partial |  | 第104回国会 決算委員会 1986-05-16 発言（川上格説明員） | https://kokkai.ndl.go.jp/txt/110414103X01019860516/44 |
| S-TAKASAGO-G-012 | corporate_history | 国立情報学研究所 CiNii Research | 2024 | 1923〜2024 | metadata_only |  | CiNii Research 検索結果：高砂熱学工業の社史（高砂熱学百年史 2024／高砂熱学工業70年の歩み 1994） | https://cir.nii.ac.jp/crid/1970023484924643328 |
| S-TAKASAGO-G-013 | recruitment | 高砂熱学工業株式会社（EDINET提出） | None | 不明 | not_retrieved |  | 高砂熱学工業 公式採用ページ（取得不能） | https://www.takasago.co.jp/recruit/ |

## 査読記録の範囲と限界（27）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-TAKASAGO-G-001 | S-TAKASAGO-G-001 | partial | 165頁のうち財務諸表注記・監査報告・コーポレートガバナンス詳細・サステナビリティ詳細の多くは未精読。中計の数値目標表は画像で本文抽出不能。図表は未確認。 |
| R-TAKASAGO-G-002 | S-TAKASAGO-G-002 | excerpt | それ以外は未読。 |
| R-TAKASAGO-G-003 | S-TAKASAGO-G-003 | excerpt | それ以外は未読。 |
| R-TAKASAGO-G-004 | S-TAKASAGO-G-004 | excerpt | 他は未読。 |
| R-TAKASAGO-G-005 | S-TAKASAGO-G-005 | excerpt | 詳細は未読。 |
| R-TAKASAGO-G-006 | S-TAKASAGO-G-006 | partial | 沿革・役員・経営方針は未読。 |
| R-TAKASAGO-G-007 | S-TAKASAGO-G-007 | partial | 全139頁中、財務諸表・ガバナンス詳細は未読。 |
| R-TAKASAGO-G-008 | S-TAKASAGO-G-008 | partial | 他は未読。 |
| R-TAKASAGO-G-009 | S-TAKASAGO-G-009 | excerpt | 発言全文・事件詳細・時期の経緯は未確認。 |
| R-TAKASAGO-G-010 | S-TAKASAGO-G-010 | excerpt | 議員発言であり、司法判断や高砂熱学側の見解ではない。以降の質疑・事件経緯は未確認。 |
| R-TAKASAGO-G-011 | S-TAKASAGO-G-011 | excerpt | 対象施設・発注機関・金額は発言冒頭では不明。 |
| R-TAKASAGO-G-012 | S-TAKASAGO-G-012 | metadata | 本文は未入手。 |
| R-TAKASAGO-G-013 | S-TAKASAGO-G-013 | metadata | 採用職種・初期配属・研修・ローテーションの一次情報は欠測。再試行・迂回はしていない。 |
| R-HVC-G-001 | S-HVC-G-001 | partial | pdftotext抽出。図表画像内の数値は未確認。数値は表の行を目視照合したもののみ使用 |
| R-HVC-G-002 | S-HVC-G-002 | partial | pdftotext抽出。図表画像内の数値は未確認。数値は表の行を目視照合したもののみ使用 |
| R-HVC-G-003 | S-HVC-G-003 | partial | pdftotext抽出。図表画像内の数値は未確認。数値は表の行を目視照合したもののみ使用 |
| R-HVC-G-004 | S-HVC-G-004 | partial | pdftotext抽出。図表画像内の数値は未確認。数値は表の行を目視照合したもののみ使用 |
| R-HVC-G-012 | S-HVC-G-012 | partial | pdftotext抽出。図表画像内の数値は未確認。数値は表の行を目視照合したもののみ使用 |
| R-HVC-G-013 | S-HVC-G-013 | partial | pdftotext抽出。図表画像内の数値は未確認。数値は表の行を目視照合したもののみ使用 |
| R-HVC-G-014 | S-HVC-G-014 | partial | pdftotext抽出。図表画像内の数値は未確認。数値は表の行を目視照合したもののみ使用 |
| R-HVC-G-015 | S-HVC-G-015 | full | pdftotext抽出。図表画像内の数値は未確認。数値は表の行を目視照合したもののみ使用 |
| R-HVC-G-016 | S-HVC-G-018 | full | pdftotext抽出。図表画像内の数値は未確認。数値は表の行を目視照合したもののみ使用 |
| R-TAKASAGO-GR-001 | S-HVC-G-004 | partial | グラフ内の数値（配当総額・総還元性向の棒グラフ、国際事業人員推移、35歳以下技術社員数）は配置が崩れ確定できず不採用。会社の管理区分でありCF科目と一致しない。 |
| R-TAKASAGO-GR-002 | S-HVC-G-003 | partial | 注記・セグメント詳細は未精読。個別中間財務諸表は法定レビュー対象外。 |
| R-TAKASAGO-GR-003 | S-TAKASAGO-G-001 | partial | p.18は「中期経営計画（2023‒2026年度）において900億円以上」、p.20は「３年間で900億円超」と期間表記が異なり、会社側の表記揺れか計画改定かは未確認。財務諸表注記は未精読。 |
| R-TAKASAGO-GR-004 | S-TAKASAGO-G-004 | excerpt | キャピタルアロケーションの内訳表は本文に無く、他頁は未読。 |
| R-TAKASAGO-ER-007 | S-HVC-G-014 | partial | 決算短信（非監査）。部門別粗利は未読。 |

## 主張（78）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-TAKASAGO-G-001 | fact | 1923〜1943 | history | 1923年11月に旧高砂工業株式会社煖房工事部の権利義務を継承して高砂煖房工事株式会社として設立され、1943年7月に高砂熱学工業株式会社へ改称した。 | S-TAKASAGO-G-001@p.4 【沿革】(support) |  |
| C-TAKASAGO-G-002 | fact | 1969〜2022 | history,market | 1969年11月に東証二部上場、1973年8月に東証・大証の一部へ指定替、2010年3月に大証上場廃止、2022年4月に東証プライムへ移行した。 | S-TAKASAGO-G-001@p.4-5 【沿革】(support) |  |
| C-TAKASAGO-G-003 | fact | 1980〜1984 | history,technology | 1980年4月に海外事業本部を開設し、1984年12月に総合研究所を新設した（現・高砂熱学イノベーションセンター）。 | S-TAKASAGO-G-001@p.4 【沿革】(support) | 研究所の組織・人員規模は未確認。 |
| C-TAKASAGO-G-004 | fact | 2012〜2020 | history,business | 2012年に丸誠を連結子会社化し、2014年10月に株式交換で完全子会社化のうえ高砂エンジニアリングサービスを吸収合併させ、2020年4月にTMES株式会社へ社名変更した。保守・運用事業の統合が進んだ。 | S-TAKASAGO-G-001@p.4-5 【沿革】(support) |  |
| C-TAKASAGO-G-005 | fact | 2023 | history,governance | 2023年6月に監査等委員会設置会社へ移行した。 | S-TAKASAGO-G-001@p.5 【沿革】(support) |  |
| C-TAKASAGO-G-006 | fact | 2014〜2022 | history,technology | 2014年7月に本社を千代田区から新宿区へ移転し、2020年4月に高砂熱学イノベーションセンターを開設、2022年5月にT-Base®を開設した。 | S-TAKASAGO-G-001@p.5 【沿革】(support) |  |
| C-TAKASAGO-G-007 | fact | 1994,2024 | history,supplement | 社史として『高砂熱学工業70年の歩み』（1994）と『高砂熱学百年史』（2024）の書誌が存在する。 | S-TAKASAGO-G-012@CiNii検索結果(support) | 本文未入手のため社史に基づく歴史叙述は未実施。 |
| C-TAKASAGO-G-008 | fact | 1982 | history,supplement,culture | 1982年の国会法務委員会で政府委員は、ナミレイ社元代表ら5名が高砂熱学工業役員らに対する強要・同未遂で起訴された旨を答弁している（同社側が被害者の位置づけ）。 | S-TAKASAGO-G-009@発言冒頭(support) | 事件の詳細・会社側の対応は未確認。 |
| C-TAKASAGO-G-009 | fact | 1990年代末〜2002 | supplement,governance,history | 2002年4月8日の衆院予算委員会で、業際研事件に関連し役員逮捕や捜索を受けた会社群の一つとして高砂熱学工業の名が議員により挙げられた。 | S-TAKASAGO-G-010@発言冒頭(context) | 高砂熱学工業の関与内容・法的結論は未確認。企業の違法性を示すものと解釈してはならない。 |
| C-TAKASAGO-G-010 | fact | 1986 | supplement,external,business | 1986年5月の国会決算委員会で、第四回空気調和設備工事の契約相手が高砂熱学工業であり随意契約であった旨が説明員により述べられている。 | S-TAKASAGO-G-011@発言冒頭(support) | 発注者・施設・金額は未確認。 |
| C-TAKASAGO-G-011 | fact | 2026-03-31現在 | business | 当社グループは当社、連結子会社15社、持分法適用関連会社2社などで構成され、設備工事事業と設備機器の製造・販売事業を主な事業とする。当社は空調設備技術を核とする設計・施工を主とし、設備機器はTMES（保守）・日本ピーマック（空調機器製造）等が担う。 | S-TAKASAGO-G-001@p.6 【事業の内容】(support) |  |
| C-TAKASAGO-G-012 | fact | FY2025 | business,finance | FY2025の連結セグメント実績は、設備工事事業が売上415,429百万円・営業利益46,766百万円、設備機器の製造・販売が売上9,350百万円・営業利益907百万円、その他が売上125百万円・営業利益80百万円（セグメント間含む）。利益の大半は設備工事事業に依存する。 | S-TAKASAGO-G-001@p.31 経営成績(support) | セグメント間取引含む値。 |
| C-TAKASAGO-G-013 | fact | FY2025 | business,finance | FY2025の連結受注高は460,057百万円（前期比+10.6%）で、うち海外74,166百万円、保守・メンテナンス33,975百万円。売上高は423,923百万円で、うち海外90,756百万円（+26.8%）、保守・メンテナンス33,299百万円。 | S-TAKASAGO-G-001@p.32 生産、受注及び販売の実績(support) |  |
| C-TAKASAGO-G-014 | fact | FY2024-FY2025 | business,finance | 単体の受注工事高はFY2025に一般設備211,819百万円・産業設備130,815百万円（前期は157,627・150,347）で、次期繰越は一般設備252,009百万円（前期176,557）に増え、産業設備は104,802百万円（前期132,116）に減少した。 | S-TAKASAGO-G-001@p.33 受注工事高・完成工事高・繰越工事高(support) | 「産業設備」「一般設備」の定義・内訳（データセンター・半導体等）は本文で未確認。 |
| C-TAKASAGO-G-015 | fact | 2025-06 | business,history,finance | 2025年6月30日に現金対価でタイのTHSイノベーションズ（エネルギーマネジメント事業）の議決権60%を取得して連結子会社とし、プロンプト・テクノ・サービス（設備保守）も連結子会社化、THSデベロップメントを持分法適用関連会社とした。連結従業員増1,287名がこれによる。 | S-TAKASAGO-G-001@p.5, p.85, p.122 企業結合(support) |  |
| C-TAKASAGO-G-016 | inference | FY2025 | business,finance | FY2025の海外売上は90,756百万円で前期71,579百万円から26.8%増加し、連結売上423,923百万円に占める割合は約21.4%（算定）となった。THS子会社化の寄与は開示から分離できない。 | S-TAKASAGO-G-001@p.32(support) | 寄与度の内訳は未確認。 |
| C-TAKASAGO-G-017 | inference | FY2025 | business | 保守・メンテナンスの売上は連結売上の約7.9%（33,299/423,923、算定）で、受注では33,975百万円（+10.5%）。 | S-TAKASAGO-G-001@p.32(support) | TMES以外の保守・単体保守の範囲区分は未確認。 |
| C-TAKASAGO-G-018 | inference | FY2021〜FY2025 | finance,business | 単体の完成工事総利益率は、FY2021 14.1%、FY2022 13.9%、FY2023 17.0%、FY2024 20.6%、FY2025 25.2%と上昇した（完成工事総利益31,075/33,865/45,703/56,509/74,216百万円を完成工事高で除して算定）。 | S-TAKASAGO-G-004@p.122 損益計算書(support); S-TAKASAGO-G-003@p.131 損益計算書(support); S-TAKASAGO-G-001@p.2-3, 損益計算書(support) | 売上総利益率の定義は工事原価基準。会計上の工事進行基準の影響・案件構成の変化は未分離。 |
| C-TAKASAGO-G-019 | fact | FY2025 | finance,business | FY2025有報は、利益改善の理由として効率的な施工体制、順調な工事進捗、受注および施工段階での採算改善の取り組みを挙げている。 | S-TAKASAGO-G-001@p.31 経営成績の分析(support) |  |
| C-TAKASAGO-G-020 | inference | FY2010〜FY2025 | finance | 連結売上高は2011年3月期213,175百万円→2026年3月期423,923百万円と約2倍、連結経常利益は5,910百万円→50,642百万円と約8.6倍で、経常利益率は2.8%から11.9%に上昇した（算定）。 | S-TAKASAGO-G-008@p.2 連結経営指標等(support); S-TAKASAGO-G-001@p.2 連結経営指標等(support) | 途中の会計基準・連結範囲変更（丸誠・THS等）の影響は未調整。 |
| C-TAKASAGO-G-021 | fact | FY2010〜FY2025 | finance | 連結ROEはFY2010の3.7%からFY2015の6.4%、FY2019の10.8%、FY2025の19.2%へ上昇し、自己資本比率はFY2025に55.0%となった。 | S-TAKASAGO-G-008@p.2(support); S-TAKASAGO-G-007@p.2(support); S-TAKASAGO-G-006@p.2(support); S-TAKASAGO-G-001@p.2(support) |  |
| C-TAKASAGO-G-022 | inference | FY2015〜FY2025 | finance,business | 連結営業キャッシュ・フローは年度変動が大きく、FY2015 -1,272、FY2019 -6,369、FY2021 1,186、FY2023 -13,100、FY2025 29,725（百万円）。工事の入出金タイミングに左右される構造が示唆される。 | S-TAKASAGO-G-007@p.2(support); S-TAKASAGO-G-006@p.2(support); S-TAKASAGO-G-001@p.2(support) | 運転資本の内訳（未成工事支出金等）は未確認。 |
| C-TAKASAGO-G-023 | fact | FY2025 | finance | FY2025の資金実績は設備投資5,030百万円、研究開発費3,931百万円、株主還元20,636百万円（配当12,634、自己株式取得8,002）で、株主還元が設備投資・研究開発費の合計8,961百万円を上回った。 | S-TAKASAGO-G-001@p.35 資本の財源及び資金の流動性(support) | M&A対価（THS等）や貸付の額はここでは含まない。 |
| C-TAKASAGO-G-024 | fact | FY2025 | finance,technology | FY2025の設備投資総額は5,030百万円で、設備工事事業4,887百万円は主に当社のBIM関連ソフトウエア開発である。 | S-TAKASAGO-G-001@p.39 設備投資等の概要(support) |  |
| C-TAKASAGO-G-025 | fact | FY2015 | finance,technology | FY2015の設備投資総額は2,324百万円、研究開発費は917百万円であった。 | S-TAKASAGO-G-007@p.20,設備投資等の概要(support) |  |
| C-TAKASAGO-G-026 | fact | FY2025 | finance,market | 株主還元は配当を基本とし、配当性向40%を目途に利益成長に応じて増配する累進配当とし、自己株式取得は健全性と資本効率を踏まえ機動的に実施する方針である。 | S-TAKASAGO-G-001@p.49 【配当政策】(support) |  |
| C-TAKASAGO-G-027 | fact | FY2011〜FY2025 | finance,market | 配当性向（単体）はFY2011 80.6%、FY2012 115.2%、FY2014 38.5%、FY2019 32.5%、FY2025 44.4%と推移した。 | S-TAKASAGO-G-007@p.3(support); S-TAKASAGO-G-006@p.3(support); S-TAKASAGO-G-001@p.3(support) | FY2011-12の高配当性向は当期純利益低迷による。 |
| C-TAKASAGO-G-028 | fact | 2025-10 | market,finance | 2025年10月1日に普通株式1株を2株に分割した。 | S-TAKASAGO-G-001@p.3 注記(support) |  |
| C-TAKASAGO-G-029 | fact | FY2025 | finance,governance,market | 政策保有株式は、2026年度を最終年度とする中期経営計画期間中に純資産比率15%以下まで縮減する目標で、2025年度は株価上昇で比率が一時的に上昇した。売却を妨げる行為はしない方針である。 | S-TAKASAGO-G-001@p.72 政策保有株式(support) |  |
| C-TAKASAGO-G-030 | fact | 2023〜2026 | finance | 中期経営計画2026（2023〜2026年度）は900億円以上の成長投資枠を設定している。 | S-TAKASAGO-G-001@p.18 サステナビリティ（財務基盤）(support) | 成長投資枠の累計消化額は未確認。 |
| C-TAKASAGO-G-031 | fact | 2026-03-31 | market,governance | 2026年3月31日現在の大株主は、日本マスタートラスト信託銀行（信託口）10.64%、日本生命保険6.83%、STATE STREET BANK AND TRUST 505001 5.47%、高砂熱学従業員持株会4.71%、高砂共栄会4.03%の順。 | S-TAKASAGO-G-001@p.43 大株主の状況(support) | 信託口の実質株主は不明。 |
| C-TAKASAGO-G-032 | fact | FY2019,FY2025 | market | 株主総利回りはFY2025で535.4%（TOPIX配当込み202.2%）、FY2019で125.5%（TOPIX 101.8%）。 | S-TAKASAGO-G-001@p.3(support); S-TAKASAGO-G-006@p.3(support) |  |
| C-TAKASAGO-G-033 | fact | FY2012〜FY2025 | market | 株価収益率（連結）はFY2021 10.2倍、FY2023 16.5倍、FY2025 15.0倍で、FY2012の26.1倍からは低下した。 | S-TAKASAGO-G-001@p.2(support); S-TAKASAGO-G-008@p.2(support) |  |
| C-TAKASAGO-G-034 | fact | 2000〜2026 | market | 株価（1969.T、分割調整済み月末終値、配当調整なし）は2000-12-31の348.5円から2026-12-04の4,526円、月次最大ドローダウン-57.1%（2007-08→2009-01）で、年率約10.4%の価格リターン（二次データ）。 | S-CORE-016@M-CORE-061..064(support) | 二次データ。配当込みリターンではない。 |
| C-TAKASAGO-G-035 | fact | 1984〜2026 | leaders,governance | 現社長・小島和人氏は1984年入社、横浜支店長（2015）、大阪支店長（2018）、経営戦略本部長（2019）、取締役（2019-06）を経て2020年4月に社長、2023年6月に社長執行役員（現）。支店長職と経営企画系を経由した。 | S-TAKASAGO-G-001@p.57 役員の状況(support) |  |
| C-TAKASAGO-G-036 | fact | 1975〜2016 | leaders | FY2015有報時点の社長・大内厚氏は1975年入社、東京本店技術部長、大阪支店長を経て2010年4月に社長、2016年4月に会長（社長執行役員兼務）となった。技術・支店長経験を持つ。 | S-TAKASAGO-G-007@p.44 役員の状況(support) |  |
| C-TAKASAGO-G-037 | fact | 1985〜2026 | leaders,governance | FY2025有報の代表取締役副社長（2026年4月就任）は1985年入社で、東京本店副本店長、国内事業統括本部営業統括部長、営業本部長（2020・2023）を経ており、営業系幹部である。 | S-TAKASAGO-G-001@p.57-58 役員の状況(support) |  |
| C-TAKASAGO-G-038 | fact | 1986〜2026 | leaders,governance | 専務執行役員は1986年入社で、事業統括本部長兼品質・環境・安全担当を経て2023年4月に技術本部長兼関係会社担当となった。 | S-TAKASAGO-G-001@p.58 役員の状況(support) |  |
| C-TAKASAGO-G-039 | fact | 2021〜2026 | leaders,governance | 財務・IR統括部長の取締役（2026年4月以降は取締役）は2021年4月入社で、2022年に財務・IR統括部長、2023年に執行役員、2024年に取締役となった。中途入社の財務担当が取締役に就いている。 | S-TAKASAGO-G-001@p.58 役員の状況(support) | 前職は本資料で未確認。 |
| C-TAKASAGO-G-040 | fact | 2026-06 | governance | 2026年6月18日現在の役員は男性11名・女性1名（女性比率8%）で、取締役会議長は元三菱商事の社外取締役が務め（2023年6月から）、ガバナンス・指名・報酬委員会の委員長も社外取締役が務める。 | S-TAKASAGO-G-001@p.57-59 役員の状況(support) |  |
| C-TAKASAGO-G-041 | fact | FY2025 | governance,culture | 全社リスク管理委員会（社長が最高責任者、リスク管理担当役員が委員長）はFY2025に6回開催され、「危機」発生時は社長を委員長とする危機管理会議を立ち上げる体制が定められている。 | S-TAKASAGO-G-001@p.25 事業等のリスク(support) |  |
| C-TAKASAGO-G-042 | fact | FY2025 | governance,external | 業績連動株式報酬の非財務指標としてスコープ1・2のCO2排出削減率（2026年度に2022年度比-16.8%）を設定し、株式報酬の10%部分を連動させている。 | S-TAKASAGO-G-001@p.21 気候関連指標(support) |  |
| C-TAKASAGO-G-043 | fact | 2024年度実績 | external,culture,supplement | スコープ1・2の削減実績は、中期経営計画KGI（2022年度比-16.8%目標）に対し2024年度-15.8%、SBTi目標（2019年度比-46.2%）に対し-24.4%、スコープ3は-3.6%（KGI目標-10.0%）、-15.0%（SBTi短期目標-27.5%）。 | S-TAKASAGO-G-001@p.21 気候関連の目標及び実績(support) | 2025年度実績は本文で未確認。 |
| C-TAKASAGO-G-044 | fact | 2026 | external,governance,leaders | 現社長は日本空調衛生工事業協会の会長を兼務している。 | S-TAKASAGO-G-001@p.57 役員の状況（重要な兼職）(support) |  |
| C-TAKASAGO-G-045 | fact | FY2025 | external,business | FY2025有報は、資機材価格の高止まりや労務費高騰が引き続き事業運営に影響する一方、生成AI普及やデータセンター・半導体需要増が見込まれる事業環境であると記述している。 | S-TAKASAGO-G-001@p.10, p.31 事業環境(support) |  |
| C-TAKASAGO-G-046 | fact | FY2014〜FY2025 | technology,finance | 連結研究開発費は、FY2014 790百万円、FY2015 917、FY2019 1,356、FY2022 2,621、FY2024 2,971、FY2025 3,931百万円と約5倍に増加した。 | S-TAKASAGO-G-008@p.20(support); S-TAKASAGO-G-007@p.20(support); S-TAKASAGO-G-006@p.23(support); S-TAKASAGO-G-004@p.27(support); S-TAKASAGO-G-002@p.34(support); S-TAKASAGO-G-001@p.35(support) |  |
| C-TAKASAGO-G-047 | fact | FY2025 | technology,external | 水素エネルギー技術は20年以上の建築設備向け開発を基に小型水電解装置を上市し、北海道石狩市厚田地区のマイクログリッドを運用、またJAXAの月面用ヒートポンプ研究に採択され、秋田県由利本荘市の公共施設で未利用排熱の蓄熱活用を完成させた。 | S-TAKASAGO-G-001@p.35-36 研究開発活動(support) | 事業貢献額は未確認。 |
| C-TAKASAGO-G-048 | fact | 2022〜2026 | technology,finance,young | BIM関連ソフト開発への投資（FY2025 4,887百万円）、Autodeskとの業務連携（2022年2月）、T-Base®開設（2022年5月）など、施工プロセスのデジタル化投資が進められている。 | S-TAKASAGO-G-001@p.5, p.39(support) |  |
| C-TAKASAGO-G-049 | fact | 2026-03-31 | employment,mid,senior,young | 単体の従業員は2,469名、平均年齢41.5歳、平均勤続14.7年、平均年間給与12,457千円（対前年+10.3%）（FY2025）。 | S-TAKASAGO-G-001@p.85 従業員の状況(support) |  |
| C-TAKASAGO-G-050 | fact | FY2014〜FY2025 | employment,senior,mid,young | 単体の平均年間給与はFY2014 8,043千円→FY2019 8,789→FY2022 9,448→FY2024 11,291→FY2025 12,457千円と上昇し、平均勤続年数はFY2014 18.1年→FY2025 14.7年に短縮、平均年齢は42.2→41.5歳でほぼ横ばい。 | S-TAKASAGO-G-008@p.8(support); S-TAKASAGO-G-006@p.9(support); S-TAKASAGO-G-004@p.9(support); S-TAKASAGO-G-002@p.10(support); S-TAKASAGO-G-001@p.85(support) | 賞与・基準外賃金を含む。年齢構成の詳細は未確認。 |
| C-TAKASAGO-G-051 | inference | FY2014〜FY2025 | employment,young,mid | 平均勤続年数の短縮（18.1→14.7年）と平均年齢の横ばいは、新卒・中途採用の増加による若年・中途層の厚みの増加、または中堅の入れ替わりを示唆するが、年齢階層別人数の開示がなく断定できない。 | S-TAKASAGO-G-008@p.8(support); S-TAKASAGO-G-001@p.85(support) | 年齢別分布・採用数・離職数は未取得。 |
| C-TAKASAGO-G-052 | fact | FY2025 | employment,culture | 提出会社の女性管理職比率は3.5%（2026年4月1日基準）で、2030年までに10%へ引き上げる目標。男性育休取得率101.7%、男女賃金差は全労働者62.9%。 | S-TAKASAGO-G-001@p.86 従業員の状況（多様性）(support) |  |
| C-TAKASAGO-G-053 | fact | 2026-03 | employment,culture | 提出会社の労働組合「高砂熱学職員組合」は1947年6月結成、2026年3月末の組合員1,746名、上部団体なし。 | S-TAKASAGO-G-001@p.86 労働組合の状況(support) |  |
| C-TAKASAGO-G-054 | fact | FY2025 | employment,young,mid,senior,culture | 人材戦略として、新卒採用への注力、定期的な1on1による離職低減、2025年度から新人事制度、タカサゴ・シン・アカデミーによるスキル可視化と教育、健康経営優良法人2026（大規模法人）認定、ダイバーシティ各WT（女性、キャリア採用、障がい者、外国籍、LGBTQ+、シニア）が記載されている。 | S-TAKASAGO-G-001@p.22-23 人的資本(support) | 離職率等の数値は本文で未確認。 |
| C-TAKASAGO-G-055 | fact | FY2024-FY2025 | employment,business | 連結従業員はFY2024 5,858名からFY2025 7,287名へ1,429名増加し、うち1,287名はTHS・プロンプト・テクノ・サービスの連結子会社化による。単体は2,365→2,469名で+104名。 | S-TAKASAGO-G-001@p.2, p.85(support); S-TAKASAGO-G-002@p.10(support) |  |
| C-TAKASAGO-G-056 | inference | FY2014〜FY2025 | employment,business,finance | 単体の完成工事高/従業員は、FY2014 97.1百万円（180,473/1,858）から、FY2025 119.3百万円（294,497/2,469）へ約23%上昇した（算定、名目）。 | S-TAKASAGO-G-007@p.3(support); S-TAKASAGO-G-001@p.3(support) | 名目値でインフレ・外注比率・工事構成を調整していない。 |
| C-TAKASAGO-G-057 | fact | FY2015 | business,history,culture | FY2015有報は、労務需給のひっ迫等で工事利益確保が課題と指摘し、国際事業や環境ソリューション事業への経営資源投入、現場力強化、BIM活用、リニューアル工事の顕在化を課題として挙げていた。 | S-TAKASAGO-G-007@p.16 対処すべき課題(support) |  |
| C-TAKASAGO-G-058 | fact | FY2025 | culture,employment | FY2025有報は、「空調設備を提供する会社」から「お客様の価値を空調で最大化する会社」へ進化する志向を掲げ、役職員を「環境クリエイター®」と位置づけている。 | S-TAKASAGO-G-001@p.10, p.85 経営方針・人材戦略(support) |  |
| C-TAKASAGO-G-059 | fact | 2026-12-06 | young,supplement | 公式サイト（www.takasago.co.jp）の採用ページは取得時にHTTP 503を返し、本研究では採用職種・初期配属・研修内容を一次資料で確認できていない。 | S-TAKASAGO-G-013@WebFetch結果(context) | 再試行・迂回なし。 |
| C-TAKASAGO-G-060 | fact | 1923〜2009 | history,supplement | 本研究で確認した有報は2015〜2026年提出分が中心で、2010年代以前（1923〜2009年）の長期財務系列は未取得であり、危機・失敗の時系列（例：バブル崩壊後、2008年金融危機）は有報からは追えていない。 | S-TAKASAGO-G-001@全体(context) |  |
| C-HVC-G-001 | fact | H1 FY2026 | margin,out_of_sample | 2026年4〜9月期の単体は完成工事高126,268百万円（前年同期比−12.4%）、売上総利益30,376百万円、売上総利益率24.1%（前年同期25.9%、−1.8pt）、繰越高411,677百万円（+24.8%、過去最高）。連結の売上総利益率は22.8%→22.1%。減収の理由は大型工事の進捗が序盤にあること等と説明されている。 | S-HVC-G-004@p.3 ハイライト、p.26 内訳、p.27 単体業績サマリー(support); S-HVC-G-003@中間連結損益計算書(support) | 中間期は下期偏重の季節性があり通期と直接比較できない |
| C-HVC-G-002 | fact | FY2026予想 | margin,capacity | 2026-11-13に通期予想を上方修正（連結売上470,000、営業利益60,000百万円、受注620,000百万円）。理由として手持工事の順調な進捗、海外子会社の増収、個別の工事採算改善を挙げ、受注は「施工体制を勘案した受注活動」を進めるとした。説明資料は通期連結売上総利益率23.1%を見込む。 | S-HVC-G-015@1/2〜2/2 修正理由(support); S-HVC-G-004@業績予想ページ（売上総利益率21.8→23.1%）(support) | 予想であり実績ではない |
| C-HVC-G-003 | inference | FY2013〜FY2025 | margin,model_run | 高砂単体の完成工事総利益率は、形成に使われていないFY2013〜FY2020に10.1%→13.0%へ上昇したが期首繰越/売上（0.78〜1.01年）との相関はr=0.45（n=7）と弱く、FY2021〜FY2025の+11ptの上昇はカバレッジの変化（0.90→1.05年）に比べ不釣り合いに大きい。受注残の厚さ単独では上昇幅を説明できない（RUN-HVC-G-01）。 | S-TAKASAGO-G-008@受注工事高等の表・損益計算書(support); S-TAKASAGO-G-007@同(support); S-HVC-G-001@同(support); S-TAKASAGO-G-006@p.111-112(support); S-HVC-G-002@同(support); S-TAKASAGO-G-001@p.33(support) | 年次・小標本。FY2017欠測。FY2021に収益認識基準適用で繰越修正 |
| C-HVC-G-007 | fact | H1 FY2026 | margin,counterexample,peer | 同業の新日本空調は2026年4〜9月期に繰越工事高191,149百万円（+14.7%）、受注+6.5%と受注残が積み上がり「採算性や施工体制を考慮した受注活動」を掲げながら、売上総利益率は16.7%→15.2%に低下し完成工事総利益は−2.2%だった。受注残の厚さと需給逼迫は粗利率上昇の十分条件ではない。 | S-HVC-G-013@経営成績概況・受注工事高等の概況(support) | 原子力施設設備・海外を含む連結。1期分の観察 |
| C-HVC-G-015 | fact | FY2021〜FY2024 | capital_allocation,out_of_sample | 高砂の資金実績は、FY2021 設備投資2,552・研究開発1,133・株主還元9,985（自己株式5,999を含む）、FY2022 5,430・2,621・4,102、FY2023 3,494・2,746・4,774、FY2024 4,347・2,971・10,508百万円で、FY2022〜FY2023は設備投資+研究開発費が株主還元を上回った。 | S-TAKASAGO-G-005@資本の財源及び資金の流動性(support); S-TAKASAGO-G-004@同(support); S-TAKASAGO-G-003@同(support); S-TAKASAGO-G-002@同(support) | M&A・投資有価証券取得を含まない |
| C-HVC-G-016 | inference | FY2022〜FY2025 | capital_allocation,roe,model_run | 高砂の連結ROEはFY2022 8.9%→FY2025 19.2%で、逆算した平均自己資本は約1.42倍、親会社株主純利益は3.06倍。FY2025の株主還元20,636百万円が無かった場合（期中平均で半額効果）のROEは約18.2%で、ROE上昇10.3ptのうち還元の寄与は約1pt（約9%）にとどまる（RUN-HVC-G-04）。 | S-TAKASAGO-G-001@主要な経営指標等・p.35(support); S-TAKASAGO-G-004@主要な経営指標等(support) | 平均自己資本は純利益/ROEの近似。自己株式取得の時期を期中平均で近似 |
| C-HVC-G-017 | fact | FY2025 | capital_allocation | 高砂のFY2025連結CFでは、連結範囲の変更を伴う子会社株式の取得による支出2,295百万円、投資有価証券の取得8,508百万円、投資CF△11,840百万円で、M&A等を加えても株主還元20,636百万円を下回る。 | S-TAKASAGO-G-001@連結キャッシュ・フロー計算書、MD&A（投資活動によるCF）(support) |  |
| C-HVC-G-018 | fact | H1 FY2026 | capital_allocation,out_of_sample | 高砂の2026年4〜9月期の連結CFは、有形・無形固定資産取得2,428、配当9,602、自己株式取得0、短期借入金純減24,149、社債償還5,000百万円で、連結範囲変更を伴う子会社取得はない。 | S-HVC-G-003@中間連結キャッシュ・フロー計算書(support) | 中間期 |
| C-HVC-G-019 | inference | FY2013〜FY2025 | capacity,counterexample,model_run | 高砂単体ではFY2019（完成工事高−0.9%、従業員+0.6%）とFY2020（−12.9%、+2.5%）の2期連続で従業員増加率が完成工事高増加率を上回り、完成工事高/従業員は119.5→100.1百万円に低下した。FY2024も同条件（+2.1%、+6.1%）。人員増加率は平均2.4%（標準偏差1.7pt）で売上より平滑（RUN-HVC-G-03）。 | S-TAKASAGO-G-006@p.111-112(support); S-HVC-G-002@提出会社の経営指標等・損益計算書(support); S-TAKASAGO-G-001@提出会社の経営指標等(support) | FY2020はCOVID-19による需要減。外注人員を含まない |
| C-HVC-G-024 | fact | 2026-11 | capacity,overseas,risk | 同業の朝日工業社は2026-11-10、マレーシアの海外連結子会社（売上高の0.4%）における不適切な会計処理（架空発注、原価の付け替え）等の疑義で中間決算発表を延期し、社内調査委員会を設置した。海外子会社を通じた施工容量の外部調達には管理リスクが伴う一例である。 | S-HVC-G-018@1. 決算発表の延期の理由(support) | 疑義段階で事実は未確定。高砂・三機・新菱の子会社とは無関係 |
| C-TAKASAGO-GR-001 | fact | FY2023〜FY2025（中計2026の3年間累計）、20 | finance,capital_allocation,governance | 2026年度第2四半期決算説明資料の「中期経営計画2026 キャピタルアロケーション」は、FY2023〜2025の3年間累計を、キャッシュイン：事業による創出1,110億円、政策保有株式の売却115億円、キャッシュアウト：成長投資のうち事業投資370億円（BIM・T-Base・研究開発200億円、事業投資（CN他）95億円、M&A75億円）と人的投資210億円（3年間累計で社員数400名純増、報酬体系改訂で一人当たり報酬額はFY2022比約1.2倍）、株主還元のうち配当350億円・自己株式取得80億円と示す。中計期間（FY2023〜2026）の見通しは事業による創出1,630億円、政策保有株式 | S-HVC-G-004@スライド24（PDF p.25）中期経営計画2026 キャピタルアロケーション(support) | 会社の管理会計上の区分で、キャッシュ・フロー計算書の科目とは一致しない（人的投資は人件費増加分等とみられるが算定方法は未開示）。株主還元の集計基準（支払基準か決議基準か）は未確認。 |
| C-TAKASAGO-GR-002 | inference | FY2023〜FY2025 | finance,capital_allocation,model_run | 算定：会社定義の成長投資（事業投資370億円＋人的投資210億円＝580億円）は中計枠900億円の64.4%で、期間経過率75%に対する経過按分比は約0.86となる。これに対し、キャッシュ・フロー基準の設備投資＋研究開発費＋連結範囲変更を伴う子会社株式取得の累計248億円（27.6%、経過按分約0.37、RUN-HVC-G-04）とは約332億円の差があり、その内訳は人的投資210億円、事業投資（CN他）95億円、M&Aの計上差約52億円（75億円対CF上23億円）、BIM・T-Base・研究開発の計上差約−25億円（200億円対設備投資＋研究開発費225億円）と整合する。会社定義では同期間の | S-HVC-G-004@スライド24（PDF p.25）(support); S-TAKASAGO-G-001@p.35 資本の財源及び資金の流動性・連結CF計算書(support) | 分子と分母の定義を会社定義に揃えた算定。会社の内訳の算定方法は未開示で、差の内訳は整合性の確認にとどまる。FY2026通期で確定。 |
| C-TAKASAGO-GR-003 | fact | FY2024〜FY2026（予想） | finance,market,capital_allocation | 2026年度（2027年3月期）の配当予想は1株123円（中間61円・期末62円、2026年5月12日公表から修正なし）で、1株当たり当期純利益予想305.60円に対し配当性向40.2%。株式分割後換算で2024年度83.5円（配当性向40.1%）、2025年度115円（40.2%）。通期の連結業績予想は売上高470,000百万円、営業利益60,000百万円、経常利益63,000百万円（+24.4%）、親会社株主に帰属する当期純利益40,000百万円（+6.7%）。 | S-HVC-G-003@p.1 配当の状況・2027年3月期の連結業績予想(support); S-HVC-G-004@スライド18（PDF p.19）株主還元(support) | 予想であり実績ではない。 |
| C-TAKASAGO-GR-004 | fact | 2023-05（中計策定）〜2026-11 | governance,finance,history | FY2022有報は長期ビジョン2040を3フェーズ（第1フェーズ2023-2026「中期経営計画2026」、第2フェーズ2027-2030、第3フェーズ2031-2040）で進め、2026年度に経常利益200億円、2040年度に400億円以上を創出する企業グループへ変革するとしていた。2026年度第2四半期決算説明資料では、FY2025期初業績計画の連結経常利益380億円に対し実績507億円、FY2026のKGI（2025時点）400億円を520億円に置き換えて示している。 | S-TAKASAGO-G-004@p.11 経営方針（長期ビジョン2040・中期経営計画2026）(support); S-HVC-G-004@スライド24（PDF p.25）キャッシュイン注記(support) | 計画値の改定経緯（公表日・理由）の原文は未取得。 |
| C-TAKASAGO-GR-005 | fact | FY2021〜FY2025 | employment,young,mid,senior | 単体（提出会社）の従業員数はFY2021 2,131名、FY2022 2,166名、FY2023 2,230名、FY2024 2,365名、FY2025 2,469名、連結は6,018名、5,885名、5,606名、5,858名、7,287名。FY2021〜FY2023に連結が412名減少する一方で単体は99名増加した。 | S-TAKASAGO-G-001@p.2 連結経営指標等・p.3 提出会社の経営指標等(support) | 連結減少の内訳（子会社の人員減か連結範囲変更か）は未確認。 |
| C-TAKASAGO-GR-006 | fact | FY2025 | employment,young,senior,external | FY2025有報の事業等のリスクは「人財確保に関するリスク」（影響度：大、発生可能性：中、中〜長期）として、定年退職者の増加による国内従業員数の減少リスクと、若手・専門性を有する人財の採用リスクを挙げ、定年延長・再雇用制度の充実、IoT・デジタル化による省人化、大学での就職セミナー・インターンシップ、通年採用・リージョナル採用等を対応策としている。 | S-TAKASAGO-G-001@p.27 事業等のリスク ７．人財確保に関するリスク(support) | 年齢階層別人数・退職者数の数値は本箇所に無い。 |
| C-TAKASAGO-GR-007 | fact | 2026-04〜09 | employment,young,technology,culture | 2026年度第2四半期決算説明資料の中計KPIは、人的資本について採用強化・処遇と手当の見直し・働きやすい職場環境により「35歳以下の技術社員層が拡大」、ROIC研究会を全支店で開始し管理職層からROICを意識した部門運営へ、労務推進部を創設し2026年度から健康推進室を移管と記す。生産性KPIとしてT-Base®の関与現場数（2026年度計画150、通期見通し151）、現場労務削減時間（計画140,000時間、見通し160,000時間）、ユニット生産台数（計画10,000台、見通し10,869台）、BIM施工管理システムPLANETSの導入現場数（計画36件、実績53件）を示す。 | S-HVC-G-004@スライド20・21・23（PDF p.21・22・24）中期経営計画KPI(support) | 35歳以下技術社員の人数・比率は図表で本文抽出できず未確認。KPIは会社の自己評価。 |
| C-TAKASAGO-GR-008 | fact | 2026-03-31→2026-09-30 | finance,business | 2026年9月末の単体中間貸借対照表では、受取手形・完成工事未収入金及び契約資産が158,668百万円（3月末）から108,795百万円へ減少し、現金預金は17,205百万円から32,273百万円へ増加した。連結の重要な後発事象は「該当事項なし」。 | S-HVC-G-003@PDF p.15 中間貸借対照表（個別）、PDF p.14 重要な後発事象(support) | 法定レビュー対象外の参考情報。季節性（期末に完成・請求が集中）を含む。 |

## 数値（176）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-061 | share_price_first_available_monthly_close | 2000-12-31 | 348.5 | JPY | listed share (ticker 1969.T) | S-CORE-016@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-062 | share_price_latest_monthly_close | 2026-12-04 | 4526.0 | JPY | listed share (ticker 1969.T) | S-CORE-016@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-063 | share_price_max_drawdown_monthly | 2007-08-31→2009-01-31 | -0.5709 | ratio | listed share (ticker 1969.T) | S-CORE-016@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-064 | share_price_cagr_ex_dividend | 2000-12-31〜2026-12-04 | 0.104 | ratio/yr | listed share (ticker 1969.T) | S-CORE-016@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-TAKASAGO-G-001 | net_sales | FY2010 (2010-04-01〜2011-03-31) | 213175 | 百万円 | 連結 | S-TAKASAGO-G-008@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-002 | ordinary_income | FY2010 (2010-04-01〜2011-03-31) | 5910 | 百万円 | 連結 | S-TAKASAGO-G-008@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-003 | net_income_attributable | FY2010 (2010-04-01〜2011-03-31) | 3003 | 百万円 | 連結 | S-TAKASAGO-G-008@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-004 | roe | FY2010 (2010-04-01〜2011-03-31) | 3.7 | % | 連結 | S-TAKASAGO-G-008@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-005 | net_sales | FY2011 (2011-04-01〜2012-03-31) | 215464 | 百万円 | 連結 | S-TAKASAGO-G-008@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-006 | ordinary_income | FY2011 (2011-04-01〜2012-03-31) | 6695 | 百万円 | 連結 | S-TAKASAGO-G-008@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-007 | net_income_attributable | FY2011 (2011-04-01〜2012-03-31) | 4269 | 百万円 | 連結 | S-TAKASAGO-G-008@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-008 | roe | FY2011 (2011-04-01〜2012-03-31) | 5.2 | % | 連結 | S-TAKASAGO-G-008@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-009 | net_sales | FY2012 (2012-04-01〜2013-03-31) | 248430 | 百万円 | 連結 | S-TAKASAGO-G-008@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-010 | ordinary_income | FY2012 (2012-04-01〜2013-03-31) | 4760 | 百万円 | 連結 | S-TAKASAGO-G-008@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-011 | net_income_attributable | FY2012 (2012-04-01〜2013-03-31) | 2186 | 百万円 | 連結 | S-TAKASAGO-G-008@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-012 | roe | FY2012 (2012-04-01〜2013-03-31) | 2.5 | % | 連結 | S-TAKASAGO-G-008@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-013 | net_sales | FY2013 (2013-04-01〜2014-03-31) | 237389 | 百万円 | 連結 | S-TAKASAGO-G-008@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-014 | ordinary_income | FY2013 (2013-04-01〜2014-03-31) | 9109 | 百万円 | 連結 | S-TAKASAGO-G-008@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-015 | net_income_attributable | FY2013 (2013-04-01〜2014-03-31) | 4011 | 百万円 | 連結 | S-TAKASAGO-G-008@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-016 | roe | FY2013 (2013-04-01〜2014-03-31) | 4.4 | % | 連結 | S-TAKASAGO-G-008@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-017 | net_sales | FY2014 (2014-04-01〜2015-03-31) | 243582 | 百万円 | 連結 | S-TAKASAGO-G-008@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-018 | ordinary_income | FY2014 (2014-04-01〜2015-03-31) | 8582 | 百万円 | 連結 | S-TAKASAGO-G-008@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-019 | net_income_attributable | FY2014 (2014-04-01〜2015-03-31) | 5196 | 百万円 | 連結 | S-TAKASAGO-G-008@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-020 | roe | FY2014 (2014-04-01〜2015-03-31) | 5.2 | % | 連結 | S-TAKASAGO-G-008@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-021 | net_sales | FY2015 (2015-04-01〜2016-03-31) | 251291 | 百万円 | 連結 | S-TAKASAGO-G-007@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-022 | ordinary_income | FY2015 (2015-04-01〜2016-03-31) | 10602 | 百万円 | 連結 | S-TAKASAGO-G-007@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-023 | net_income_attributable | FY2015 (2015-04-01〜2016-03-31) | 6650 | 百万円 | 連結 | S-TAKASAGO-G-007@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-024 | roe | FY2015 (2015-04-01〜2016-03-31) | 6.4 | % | 連結 | S-TAKASAGO-G-007@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-025 | net_sales | FY2016 (2016-04-01〜2017-03-31) | 260204 | 百万円 | 連結 | S-TAKASAGO-G-006@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-026 | ordinary_income | FY2016 (2016-04-01〜2017-03-31) | 13427 | 百万円 | 連結 | S-TAKASAGO-G-006@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-027 | net_income_attributable | FY2016 (2016-04-01〜2017-03-31) | 8665 | 百万円 | 連結 | S-TAKASAGO-G-006@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-028 | roe | FY2016 (2016-04-01〜2017-03-31) | 8.2 | % | 連結 | S-TAKASAGO-G-006@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-029 | net_sales | FY2017 (2017-04-01〜2018-03-31) | 289933 | 百万円 | 連結 | S-TAKASAGO-G-006@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-030 | ordinary_income | FY2017 (2017-04-01〜2018-03-31) | 17461 | 百万円 | 連結 | S-TAKASAGO-G-006@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-031 | net_income_attributable | FY2017 (2017-04-01〜2018-03-31) | 11804 | 百万円 | 連結 | S-TAKASAGO-G-006@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-032 | roe | FY2017 (2017-04-01〜2018-03-31) | 10.3 | % | 連結 | S-TAKASAGO-G-006@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-033 | net_sales | FY2018 (2018-04-01〜2019-03-31) | 319834 | 百万円 | 連結 | S-TAKASAGO-G-006@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-034 | ordinary_income | FY2018 (2018-04-01〜2019-03-31) | 18359 | 百万円 | 連結 | S-TAKASAGO-G-006@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-035 | net_income_attributable | FY2018 (2018-04-01〜2019-03-31) | 12609 | 百万円 | 連結 | S-TAKASAGO-G-006@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-036 | roe | FY2018 (2018-04-01〜2019-03-31) | 10.4 | % | 連結 | S-TAKASAGO-G-006@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-037 | net_sales | FY2019 (2019-04-01〜2020-03-31) | 320893 | 百万円 | 連結 | S-TAKASAGO-G-006@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-038 | ordinary_income | FY2019 (2019-04-01〜2020-03-31) | 19286 | 百万円 | 連結 | S-TAKASAGO-G-006@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-039 | net_income_attributable | FY2019 (2019-04-01〜2020-03-31) | 13231 | 百万円 | 連結 | S-TAKASAGO-G-006@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-040 | roe | FY2019 (2019-04-01〜2020-03-31) | 10.8 | % | 連結 | S-TAKASAGO-G-006@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-041 | net_sales | FY2021 (2021-04-01〜2022-03-31) | 302746 | 百万円 | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-042 | ordinary_income | FY2021 (2021-04-01〜2022-03-31) | 15639 | 百万円 | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-043 | net_income_attributable | FY2021 (2021-04-01〜2022-03-31) | 11535 | 百万円 | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-044 | roe | FY2021 (2021-04-01〜2022-03-31) | 8.7 | % | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-045 | net_sales | FY2022 (2022-04-01〜2023-03-31) | 338831 | 百万円 | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-046 | ordinary_income | FY2022 (2022-04-01〜2023-03-31) | 16685 | 百万円 | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-047 | net_income_attributable | FY2022 (2022-04-01〜2023-03-31) | 12227 | 百万円 | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-048 | roe | FY2022 (2022-04-01〜2023-03-31) | 8.9 | % | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-049 | net_sales | FY2023 (2023-04-01〜2024-03-31) | 363366 | 百万円 | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-050 | ordinary_income | FY2023 (2023-04-01〜2024-03-31) | 26150 | 百万円 | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-051 | net_income_attributable | FY2023 (2023-04-01〜2024-03-31) | 19612 | 百万円 | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-052 | roe | FY2023 (2023-04-01〜2024-03-31) | 12.8 | % | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-053 | net_sales | FY2024 (2024-04-01〜2025-03-31) | 381661 | 百万円 | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-054 | ordinary_income | FY2024 (2024-04-01〜2025-03-31) | 34970 | 百万円 | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-055 | net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 27631 | 百万円 | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-056 | roe | FY2024 (2024-04-01〜2025-03-31) | 16.0 | % | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-057 | net_sales | FY2025 (2025-04-01〜2026-03-31) | 423923 | 百万円 | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-058 | ordinary_income | FY2025 (2025-04-01〜2026-03-31) | 50642 | 百万円 | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-059 | net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 37470 | 百万円 | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-060 | roe | FY2025 (2025-04-01〜2026-03-31) | 19.2 | % | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-061 | operating_cf | FY2021 (2021-04-01〜2022-03-31) | 1186 | 百万円 | 連結 | S-TAKASAGO-G-001@p.2 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-062 | operating_cf | FY2022 (2022-04-01〜2023-03-31) | 25826 | 百万円 | 連結 | S-TAKASAGO-G-001@p.2 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-063 | operating_cf | FY2023 (2023-04-01〜2024-03-31) | -13100 | 百万円 | 連結 | S-TAKASAGO-G-001@p.2 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-064 | operating_cf | FY2024 (2024-04-01〜2025-03-31) | 5885 | 百万円 | 連結 | S-TAKASAGO-G-001@p.2 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-065 | operating_cf | FY2025 (2025-04-01〜2026-03-31) | 29725 | 百万円 | 連結 | S-TAKASAGO-G-001@p.2 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-066 | operating_cf | FY2015 (2015-04-01〜2016-03-31) | -1272 | 百万円 | 連結 | S-TAKASAGO-G-007@p.2 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-067 | operating_cf | FY2019 (2019-04-01〜2020-03-31) | -6369 | 百万円 | 連結 | S-TAKASAGO-G-006@p.2 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-068 | employees_consolidated | FY2024 (2024-04-01〜2025-03-31) | 5858 | 人 | 連結 | S-TAKASAGO-G-001@p.2 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-069 | employees_consolidated | FY2025 (2025-04-01〜2026-03-31) | 7287 | 人 | 連結 | S-TAKASAGO-G-001@p.2 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-070 | employees_consolidated | FY2014 (2014-04-01〜2015-03-31) | 4471 | 人 | 連結 | S-TAKASAGO-G-007@p.2 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-071 | employees_standalone | FY2014 (2014-04-01〜2015-03-31) | 1858 | 人 | 単体 | S-TAKASAGO-G-008@p.8 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-072 | employees_standalone | FY2025 (2025-04-01〜2026-03-31) | 2469 | 人 | 単体 | S-TAKASAGO-G-001@p.85 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-073 | avg_age | FY2014 (2014-04-01〜2015-03-31) | 42.2 | 歳 | 単体 | S-TAKASAGO-G-008@p.8 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-074 | avg_age | FY2025 (2025-04-01〜2026-03-31) | 41.5 | 歳 | 単体 | S-TAKASAGO-G-001@p.85 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-075 | avg_tenure | FY2014 (2014-04-01〜2015-03-31) | 18.1 | 年 | 単体 | S-TAKASAGO-G-008@p.8 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-076 | avg_tenure | FY2025 (2025-04-01〜2026-03-31) | 14.7 | 年 | 単体 | S-TAKASAGO-G-001@p.85 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-077 | avg_annual_salary | FY2014 (2014-04-01〜2015-03-31) | 8043 | 千円 | 単体 | S-TAKASAGO-G-008@従業員の状況 | J-GAAP、賞与・基準外賃金含む |
| M-TAKASAGO-G-078 | avg_annual_salary | FY2015 (2015-04-01〜2016-03-31) | 8289 | 千円 | 単体 | S-TAKASAGO-G-007@従業員の状況 | J-GAAP、賞与・基準外賃金含む |
| M-TAKASAGO-G-079 | avg_annual_salary | FY2019 (2019-04-01〜2020-03-31) | 8789 | 千円 | 単体 | S-TAKASAGO-G-006@従業員の状況 | J-GAAP、賞与・基準外賃金含む |
| M-TAKASAGO-G-080 | avg_annual_salary | FY2022 (2022-04-01〜2023-03-31) | 9448 | 千円 | 単体 | S-TAKASAGO-G-004@従業員の状況 | J-GAAP、賞与・基準外賃金含む |
| M-TAKASAGO-G-081 | avg_annual_salary | FY2024 (2024-04-01〜2025-03-31) | 11291 | 千円 | 単体 | S-TAKASAGO-G-002@従業員の状況 | J-GAAP、賞与・基準外賃金含む |
| M-TAKASAGO-G-082 | avg_annual_salary | FY2025 (2025-04-01〜2026-03-31) | 12457 | 千円 | 単体 | S-TAKASAGO-G-001@従業員の状況 | J-GAAP、賞与・基準外賃金含む |
| M-TAKASAGO-G-083 | rd_expense | FY2014 (2014-04-01〜2015-03-31) | 790 | 百万円 | 連結 | S-TAKASAGO-G-008@研究開発活動 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-084 | rd_expense | FY2015 (2015-04-01〜2016-03-31) | 917 | 百万円 | 連結 | S-TAKASAGO-G-007@研究開発活動 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-085 | rd_expense | FY2019 (2019-04-01〜2020-03-31) | 1356 | 百万円 | 連結 | S-TAKASAGO-G-006@研究開発活動 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-086 | rd_expense | FY2022 (2022-04-01〜2023-03-31) | 2621 | 百万円 | 連結 | S-TAKASAGO-G-004@研究開発活動 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-087 | rd_expense | FY2024 (2024-04-01〜2025-03-31) | 2971 | 百万円 | 連結 | S-TAKASAGO-G-002@研究開発活動 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-088 | rd_expense | FY2025 (2025-04-01〜2026-03-31) | 3931 | 百万円 | 連結 | S-TAKASAGO-G-001@研究開発活動 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-089 | capex_total | FY2015 (2015-04-01〜2016-03-31) | 2324 | 百万円 | 連結 | S-TAKASAGO-G-007@設備投資等の概要 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-090 | capex_total | FY2025 (2025-04-01〜2026-03-31) | 5030 | 百万円 | 連結 | S-TAKASAGO-G-001@p.39 設備投資等の概要 | 使用権資産除く、無形含む |
| M-TAKASAGO-G-091 | shareholder_returns | FY2025 (2025-04-01〜2026-03-31) | 20636 | 百万円 | 連結 | S-TAKASAGO-G-001@p.35 | 配当12,634+自己株式取得8,002 |
| M-TAKASAGO-G-092 | female_manager_ratio | FY2025 (2025-04-01〜2026-03-31) | 3.5 | % | 単体 | S-TAKASAGO-G-001@p.86 | 2026-04-01基準 |
| M-TAKASAGO-G-093 | male_childcare_leave_rate | FY2025 (2025-04-01〜2026-03-31) | 101.7 | % | 単体 | S-TAKASAGO-G-001@p.86 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-094 | gender_pay_ratio_all | FY2025 (2025-04-01〜2026-03-31) | 62.9 | % | 単体 | S-TAKASAGO-G-001@p.86 | 男性賃金に対する女性賃金 |
| M-TAKASAGO-G-095 | union_members | FY2025 (2025-04-01〜2026-03-31) | 1746 | 人 | 単体 | S-TAKASAGO-G-001@p.86 | 2026-03-31 |
| M-TAKASAGO-G-096 | segment_operating_income_equipment_construction | FY2025 (2025-04-01〜2026-03-31) | 46766 | 百万円 | 設備工事事業 | S-TAKASAGO-G-001@p.31 | セグメント間含む |
| M-TAKASAGO-G-097 | segment_operating_income_equipment_manufacturing | FY2025 (2025-04-01〜2026-03-31) | 907 | 百万円 | 設備機器の製造・販売事業 | S-TAKASAGO-G-001@p.31 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-098 | orders_consolidated | FY2025 (2025-04-01〜2026-03-31) | 460057 | 百万円 | 連結 | S-TAKASAGO-G-001@p.32 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-099 | overseas_sales | FY2024 (2024-04-01〜2025-03-31) | 71579 | 百万円 | 連結 | S-TAKASAGO-G-001@p.32 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-100 | overseas_sales | FY2025 (2025-04-01〜2026-03-31) | 90756 | 百万円 | 連結 | S-TAKASAGO-G-001@p.32 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-101 | maintenance_sales | FY2025 (2025-04-01〜2026-03-31) | 33299 | 百万円 | 連結 | S-TAKASAGO-G-001@p.32 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-102 | order_backlog_standalone_general | FY2025 (2025-04-01〜2026-03-31) | 252009 | 百万円 | 単体 一般設備 | S-TAKASAGO-G-001@p.33 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-103 | order_backlog_standalone_industrial | FY2025 (2025-04-01〜2026-03-31) | 104802 | 百万円 | 単体 産業設備 | S-TAKASAGO-G-001@p.33 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-104 | gross_profit_construction | FY2021 (2021-04-01〜2022-03-31) | 31075 | 百万円 | 単体 | S-TAKASAGO-G-004@p.122 損益計算書 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-105 | gross_profit_construction | FY2022 (2022-04-01〜2023-03-31) | 33865 | 百万円 | 単体 | S-TAKASAGO-G-004@p.122 損益計算書 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-106 | gross_profit_construction | FY2023 (2023-04-01〜2024-03-31) | 45703 | 百万円 | 単体 | S-TAKASAGO-G-003@p.131 損益計算書 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-107 | gross_profit_construction | FY2024 (2024-04-01〜2025-03-31) | 56509 | 百万円 | 単体 | S-TAKASAGO-G-001@p.損益計算書 損益計算書 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-108 | gross_profit_construction | FY2025 (2025-04-01〜2026-03-31) | 74216 | 百万円 | 単体 | S-TAKASAGO-G-001@p.損益計算書 損益計算書 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-109 | completed_construction_revenue | FY2021 (2021-04-01〜2022-03-31) | 220622 | 百万円 | 単体 | S-TAKASAGO-G-001@p.3 提出会社の経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-110 | completed_construction_revenue | FY2022 (2022-04-01〜2023-03-31) | 244149 | 百万円 | 単体 | S-TAKASAGO-G-001@p.3 提出会社の経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-111 | completed_construction_revenue | FY2023 (2023-04-01〜2024-03-31) | 268657 | 百万円 | 単体 | S-TAKASAGO-G-001@p.3 提出会社の経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-112 | completed_construction_revenue | FY2024 (2024-04-01〜2025-03-31) | 274274 | 百万円 | 単体 | S-TAKASAGO-G-001@p.3 提出会社の経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-113 | completed_construction_revenue | FY2025 (2025-04-01〜2026-03-31) | 294497 | 百万円 | 単体 | S-TAKASAGO-G-001@p.3 提出会社の経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-114 | gross_margin_construction_derived | FY2021 (2021-04-01〜2022-03-31) | 14.1 | % | 単体 | S-TAKASAGO-G-001@算定（総利益/完成工事高） | 算定値、四捨五入 |
| M-TAKASAGO-G-115 | gross_margin_construction_derived | FY2022 (2022-04-01〜2023-03-31) | 13.9 | % | 単体 | S-TAKASAGO-G-001@算定（総利益/完成工事高） | 算定値、四捨五入 |
| M-TAKASAGO-G-116 | gross_margin_construction_derived | FY2023 (2023-04-01〜2024-03-31) | 17.0 | % | 単体 | S-TAKASAGO-G-001@算定（総利益/完成工事高） | 算定値、四捨五入 |
| M-TAKASAGO-G-117 | gross_margin_construction_derived | FY2024 (2024-04-01〜2025-03-31) | 20.6 | % | 単体 | S-TAKASAGO-G-001@算定（総利益/完成工事高） | 算定値、四捨五入 |
| M-TAKASAGO-G-118 | gross_margin_construction_derived | FY2025 (2025-04-01〜2026-03-31) | 25.2 | % | 単体 | S-TAKASAGO-G-001@算定（総利益/完成工事高） | 算定値、四捨五入 |
| M-TAKASAGO-G-119 | payout_ratio | FY2011 (2011-04-01〜2012-03-31) | 80.6 | % | 単体 | S-TAKASAGO-G-007@p.3 提出会社の経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-120 | payout_ratio | FY2012 (2012-04-01〜2013-03-31) | 115.2 | % | 単体 | S-TAKASAGO-G-007@p.3 提出会社の経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-121 | payout_ratio | FY2014 (2014-04-01〜2015-03-31) | 38.5 | % | 単体 | S-TAKASAGO-G-007@p.3 提出会社の経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-122 | payout_ratio | FY2019 (2019-04-01〜2020-03-31) | 32.5 | % | 単体 | S-TAKASAGO-G-006@p.3 提出会社の経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-123 | payout_ratio | FY2025 (2025-04-01〜2026-03-31) | 44.4 | % | 単体 | S-TAKASAGO-G-001@p.3 提出会社の経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-124 | tsr | FY2025 (2025-04-01〜2026-03-31) | 535.4 | % | 単体 | S-TAKASAGO-G-001@p.3 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-125 | tsr_topix | FY2025 (2025-04-01〜2026-03-31) | 202.2 | % | 単体 | S-TAKASAGO-G-001@p.3 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-126 | per | FY2025 (2025-04-01〜2026-03-31) | 15.0 | 倍 | 連結 | S-TAKASAGO-G-001@p.2 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-127 | per | FY2021 (2021-04-01〜2022-03-31) | 10.2 | 倍 | 連結 | S-TAKASAGO-G-001@p.2 | J-GAAP、原値、名目 |
| M-TAKASAGO-G-128 | top_shareholder_ratio | FY2025 (2025-04-01〜2026-03-31) | 10.64 | % | 提出会社 | S-TAKASAGO-G-001@大株主の状況 | 日本マスタートラスト信託銀行（信託口） |
| M-TAKASAGO-G-129 | scope12_reduction_vs_2022 | FY2024 (2024-04-01〜2025-03-31) | -15.8 | % | グループ | S-TAKASAGO-G-001@p.21 | 2022年度比、第三者保証あり |
| M-TAKASAGO-G-130 | scope12_reduction_vs_2019_sbti | FY2024 (2024-04-01〜2025-03-31) | -24.4 | % | グループ | S-TAKASAGO-G-001@p.21 | 2019年度比 |
| M-TAKASAGO-G-131 | sales_per_employee_standalone_derived | FY2014 (2014-04-01〜2015-03-31) | 97.1 | 百万円 | 単体 | S-TAKASAGO-G-007@算定 | 完成工事高/従業員数、名目 |
| M-TAKASAGO-G-132 | sales_per_employee_standalone_derived | FY2025 (2025-04-01〜2026-03-31) | 119.3 | 百万円 | 単体 | S-TAKASAGO-G-001@算定 | 完成工事高/従業員数、名目 |
| M-HVC-G-001 | completed_works_or_net_sales | FY2016 (2016-04-01〜2017-03-31) | 200945 | 百万円 | 単体 | S-HVC-G-001@同表 当事業年度／損益計算書 | J-GAAP 原値 名目 |
| M-HVC-G-002 | gross_profit | FY2016 (2016-04-01〜2017-03-31) | 25726 | 百万円 | 単体 | S-HVC-G-001@同表 当事業年度／損益計算書 | J-GAAP 原値 名目 |
| M-HVC-G-003 | backlog_end | FY2016 (2016-04-01〜2017-03-31) | 205412 | 百万円 | 単体 | S-HVC-G-001@同表 当事業年度／損益計算書 | J-GAAP 原値 名目 |
| M-HVC-G-004 | orders_received | FY2016 (2016-04-01〜2017-03-31) | 203262 | 百万円 | 単体 | S-HVC-G-001@同表 当事業年度／損益計算書 | J-GAAP 原値 名目 |
| M-HVC-G-005 | completed_works_or_net_sales | FY2020 (2020-04-01〜2021-03-31) | 211731 | 百万円 | 単体 | S-HVC-G-002@同表 当事業年度／損益計算書 | J-GAAP 原値 名目 |
| M-HVC-G-006 | gross_profit | FY2020 (2020-04-01〜2021-03-31) | 27261 | 百万円 | 単体 | S-HVC-G-002@同表 当事業年度／損益計算書 | J-GAAP 原値 名目 |
| M-HVC-G-007 | backlog_end | FY2020 (2020-04-01〜2021-03-31) | 203275 | 百万円 | 単体 | S-HVC-G-002@同表 当事業年度／損益計算書 | J-GAAP 原値 名目 |
| M-HVC-G-008 | orders_received | FY2020 (2020-04-01〜2021-03-31) | 222444 | 百万円 | 単体 | S-HVC-G-002@同表 当事業年度／損益計算書 | J-GAAP 原値 名目 |
| M-HVC-G-009 | completed_works_or_net_sales | H1 FY2025 (2025-04-01〜2025-09-30) | 144098 | 百万円 | 単体 | S-HVC-G-004@p.27 単体業績サマリー | J-GAAP 原値 名目 |
| M-HVC-G-010 | gross_profit | H1 FY2025 (2025-04-01〜2025-09-30) | 37276 | 百万円 | 単体 | S-HVC-G-004@p.27 単体業績サマリー | J-GAAP 原値 名目 |
| M-HVC-G-011 | backlog_end | H1 FY2025 (2025-04-01〜2025-09-30) | 329931 | 百万円 | 単体 | S-HVC-G-004@p.27 単体業績サマリー | J-GAAP 原値 名目 |
| M-HVC-G-012 | orders_received | H1 FY2025 (2025-04-01〜2025-09-30) | 165355 | 百万円 | 単体 | S-HVC-G-004@p.27 単体業績サマリー | J-GAAP 原値 名目 |
| M-HVC-G-013 | completed_works_or_net_sales | H1 FY2026 (2026-04-01〜2026-09-30) | 126268 | 百万円 | 単体 | S-HVC-G-004@p.27 単体業績サマリー | J-GAAP 原値 名目 |
| M-HVC-G-014 | gross_profit | H1 FY2026 (2026-04-01〜2026-09-30) | 30376 | 百万円 | 単体 | S-HVC-G-004@p.27 単体業績サマリー | J-GAAP 原値 名目 |
| M-HVC-G-015 | backlog_end | H1 FY2026 (2026-04-01〜2026-09-30) | 411677 | 百万円 | 単体 | S-HVC-G-004@p.27 単体業績サマリー | J-GAAP 原値 名目 |
| M-HVC-G-016 | orders_received | H1 FY2026 (2026-04-01〜2026-09-30) | 181133 | 百万円 | 単体 | S-HVC-G-004@p.27 単体業績サマリー | J-GAAP 原値 名目 |
| M-HVC-G-075 | employees_standalone | FY2016 | 1950 | 名 | 単体 | S-HVC-G-002@提出会社の経営指標等（5年） | 期末人数 |
| M-HVC-G-076 | employees_standalone | FY2017 | 2025 | 名 | 単体 | S-HVC-G-002@提出会社の経営指標等（5年） | 期末人数 |
| M-HVC-G-077 | employees_standalone | FY2018 | 2051 | 名 | 単体 | S-HVC-G-002@提出会社の経営指標等（5年） | 期末人数 |
| M-HVC-G-078 | employees_standalone | FY2019 | 2064 | 名 | 単体 | S-HVC-G-002@提出会社の経営指標等（5年） | 期末人数 |
| M-HVC-G-079 | employees_standalone | FY2020 | 2116 | 名 | 単体 | S-HVC-G-002@提出会社の経営指標等（5年） | 期末人数 |
| M-HVC-G-085 | capex_cf | H1 FY2026 (2026-04-01〜2026-09-30) | 2428 | 百万円 | 連結 | S-HVC-G-003@中間連結CF 有形無形固定資産取得 | 開示値（Phase3は計画期間累計） |
| M-HVC-G-086 | dividends_cf | H1 FY2026 (2026-04-01〜2026-09-30) | 9602 | 百万円 | 連結 | S-HVC-G-003@中間連結CF | 開示値（Phase3は計画期間累計） |
| M-HVC-G-087 | buyback_cf | H1 FY2026 (2026-04-01〜2026-09-30) | 0 | 百万円 | 連結 | S-HVC-G-003@中間連結CF | 開示値（Phase3は計画期間累計） |
| M-HVC-G-088 | debt_repay_cf | H1 FY2026 (2026-04-01〜2026-09-30) | 29149 | 百万円 | 連結 | S-HVC-G-003@短期借入金純減24149+社債償還5000 | 開示値（Phase3は計画期間累計） |
| M-TAKASAGO-GR-001 | employees_standalone | FY2021 | 2131 | 人 | 単体 | S-TAKASAGO-G-001@p.3 提出会社の経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-GR-002 | employees_standalone | FY2022 | 2166 | 人 | 単体 | S-TAKASAGO-G-001@p.3 提出会社の経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-GR-003 | employees_standalone | FY2023 | 2230 | 人 | 単体 | S-TAKASAGO-G-001@p.3 提出会社の経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-GR-004 | employees_standalone | FY2024 | 2365 | 人 | 単体 | S-TAKASAGO-G-001@p.3 提出会社の経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-GR-005 | employees_consolidated | FY2021 | 6018 | 人 | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-GR-006 | employees_consolidated | FY2022 | 5885 | 人 | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-GR-007 | employees_consolidated | FY2023 | 5606 | 人 | 連結 | S-TAKASAGO-G-001@p.2 連結経営指標等 | J-GAAP、原値、名目 |
| M-TAKASAGO-GR-008 | growth_investment_company_defined_cum | FY2023〜FY2025 | 58000 | 百万円 | 連結（会社定義：事業投資370億円＋人的投資210億円） | S-HVC-G-004@スライド24（PDF p.25） | 会社の管理区分。CF科目と不一致 |
| M-TAKASAGO-GR-009 | human_capital_investment_cum | FY2023〜FY2025 | 21000 | 百万円 | 連結（会社定義） | S-HVC-G-004@スライド24（PDF p.25） | 会社の管理区分。算定方法未開示 |
| M-TAKASAGO-GR-010 | shareholder_returns_company_defined_cum | FY2023〜FY2025 | 43000 | 百万円 | 連結（配当350億円＋自己株式80億円） | S-HVC-G-004@スライド24（PDF p.25） | 会社の集計。集計基準未確認 |
| M-TAKASAGO-GR-011 | growth_investment_execution_ratio_company_defined | FY2023〜FY2025 | 64.4 | % | 中計枠900億円比（算定） | S-HVC-G-004@スライド24（PDF p.25）から算定 | 本タスクの算定 |
| M-TAKASAGO-GR-012 | dividend_per_share_forecast | FY2026 | 123 | 円 | 提出会社（分割後） | S-HVC-G-003@p.1 配当の状況 | 予想 |
| M-TAKASAGO-GR-013 | payout_ratio_forecast | FY2026 | 40.2 | % | 連結 | S-HVC-G-004@スライド18（PDF p.19） | 予想 |
| M-TAKASAGO-GR-014 | ordinary_income_forecast | FY2026 | 63000 | 百万円 | 連結 | S-HVC-G-003@p.1 連結業績予想 | 予想 |
| M-TAKASAGO-GR-015 | net_income_attributable_forecast | FY2026 | 40000 | 百万円 | 連結 | S-HVC-G-003@p.1 連結業績予想 | 予想 |

## 仮説（全版・全状態 13）

- **H-TAKASAGO-G-01** v1 状態=candidate 置換元=- 作成=TAKASAGO-general-W1 企業=TAKASAGO
  - 主張：FY2021以降の完成工事総利益率の上昇は、受注段階の採算選別と施工効率（供給制約下の価格転嫁）による構造的な利益率の水準変化であり、一時的な案件構成効果だけではない。
  - 予測：受注残が高水準の間（FY2026〜FY2027）単体粗利率が20%超を維持する; 一般設備の繰越が積み上がる期間に粗利率が反落しない ／ 反証条件：受注残が増加または高水準にもかかわらず、単体粗利率が2期以内に前年から3pt以上低下する、あるいは工事損失引当金繰入が増える
- **H-TAKASAGO-G-02** v1 状態=candidate 置換元=- 作成=TAKASAGO-general-W1 企業=TAKASAGO
  - 主張：資本配分は成長投資の絶対額（設備投資・研究開発）より株主還元・政策保有縮減に比重が移り、ROE上昇は主に利益率改善と還元で説明され、成長投資枠（900億円超）の消化は限定的である。
  - 予測：株主還元が設備投資+研究開発費を上回る状態が続く; 自己資本比率の上昇継続（55%超） ／ 反証条件：成長投資枠の実績が累計で計画の大半に達し、かつ株主還元額が設備投資+研究開発費を下回る期が2期連続する
- **H-TAKASAGO-G-03** v1 状態=candidate 置換元=- 作成=TAKASAGO-general-W1 企業=TAKASAGO
  - 主張：単体従業員の伸びが売上の伸びより小さく、施工管理人材が成長の容量制約となるため、連結ではM&A・海外子会社化（THS等）で人員容量を外部調達している。
  - 予測：単体従業員の年増加率が完成工事高の増加率を下回る; 売上/従業員が上昇し続ける; 追加のM&Aで連結従業員が増える ／ 反証条件：単体従業員の増加率が完成工事高の増加率を2期連続で上回り、売上/従業員が低下する
- **H-HVC-G-001** v2 状態=registered 置換元=H-TAKASAGO-G-02 作成=XFER-general-HVC-W2 企業=TAKASAGO
  - 主張：高砂の株主還元が設備投資+研究開発費を上回るのは、配当性向40%目途の配当方針が利益急増に連動し、余剰資金が生じた年に自己株式取得が上乗せされる「利益水準×還元方針」の機械的帰結であり、中計期間中に資本配分の優先順位が一方向に移行したことを示すものではない。中計2026の成長投資枠（900億円以上）の実行率は低位にとどまる。
  - 予測：FY2026通期の配当総額/純利益は35〜50%の帯に入る; FY2026に純利益が減少しても配当総額は前期を下回らない（累進配当）; 中計2026（FY2023–FY2026）の設備+研究+子会社取得累計は900億円の50%未満; ROE上昇・低下の主因は純利益の変化で、還元の寄与は±2pt以内 ／ 反証条件：中計最終年度FY2026までに設備+研究+子会社取得累計が900億円の70%以上に達する、またはFY2026に配当性向が30%未満へ下がり還元が投資を下回る（方針連動でない資本配分の転換）
  - 改訂理由：V-HVC-G-002：FY2022〜FY2023は投資>還元で「移行」が未使用期間で成立せず、FY2021は中計前に還元>投資。ROE上昇への還元の寄与は約9%で「還元で説明」は不支持。比較指標にM&Aを加えても結論不変。
- **H-HVC-G-002** v2 状態=registered 置換元=H-TAKASAGO-G-03 作成=XFER-general-HVC-W2 企業=TAKASAGO,SANKI,SHINRYO
  - 主張：空調設備工事会社の従業員数は需要と無関係に年1〜3%で積み上がる粘着的ストックであり、売上/従業員の上昇は受注残が厚く施工能力が制約となる局面（受注残/売上が過去平均を上回り、各社が「施工体制を勘案した受注」を明示する局面）でのみ生じる。需要減少局面では売上/従業員は低下する。
  - 予測：人員増加率の年次標準偏差は売上増加率の標準偏差の1/3未満（3社とも）; 受注残が積み上がる局面（FY2026〜）では3社とも売上/従業員が上昇; 需要減少局面（売上減少年）では売上/従業員が低下する ／ 反証条件：受注残/売上が過去平均以上で施工体制制約が明示されている2期連続の局面で、人員増加率が売上増加率を上回り売上/従業員が低下する（2社以上で）。または売上減少年に人員を3%以上削減する（人員が粘着的でない）。
  - 改訂理由：V-HVC-G-003：無条件の反証条件が高砂FY2019–FY2020、三機FY2015–2017・FY2019–2022で発動（RUN-HVC-G-03）。局面依存へ限定し、M&Aによる外部調達の主張は連結人員の不連続1回（THS等）に依存するため予測から外した。
- **H-HVC-G-008** v1 状態=registered 置換元=- 作成=XFER-general-HVC-W2 企業=TAKASAGO,SANKI,SHINRYO
  - 主張：2023年以降の空調設備工事会社の粗利率上昇は、受注残の厚さではなく業界共通の需給逼迫局面（施工能力制約下で新規受注の採算・価格水準が切り替わり、旧採算案件の完成とともに売上に置き換わる）によるもので、各社固有の施策は水準差と時期差を説明するにとどまる。ただし局面は十分条件ではなく、局面下でも粗利率が上がらない会社がある（新日本空調）。
  - 予測：3社と上場同業の粗利率は2026年度通期も前年水準±3pt以内で並行して推移; 建設需要の下降局面（業界の受注/売上が2年連続1未満）では3社の粗利率がそろって低下; 新菱のFY2026連結粗利率は20%以上 ／ 反証条件：業界局面が変わらない（同業の粗利率中央値が維持）中で3社のうち1社だけが3pt以上低下する、または受注残/売上の変化が粗利率の変化を各社で一貫して説明する（局面より受注残が主因）
- **H-HVC-G-009** v1 状態=registered 置換元=- 作成=XFER-general-HVC-W2 企業=TAKASAGO,SANKI
  - 主張：上場空調設備工事2社（高砂・三機）の中期経営計画の「成長投資」枠は実行率が計画の約3割にとどまり、資金は配当・自己株式・負債返済へ優先配分される傾向が、複数の中計期間で繰り返される。
  - 予測：高砂 中計2026（FY2023–FY2026）の設備+研究+子会社取得累計は900億円の50%未満; 三機 MTP2027の成長投資累計は400億円未満; 両社とも計画期間中の配当性向/DOE目標は達成または超過 ／ 反証条件：いずれか1社が計画期間終了時に成長投資計画の70%以上を実行する
- **H-XG-01** v1 状態=registered 置換元=- 作成=XFER-general-CROSS-W4 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SANKI,SHINRYO,KANDENKO,EXEO
  - 主張：建設サプライチェーンでは、投入コストの急騰局面に、長い固定価格の手持ち工事を抱える元請（総合建設）が採算の圧縮を負担し、施工能力が逼迫する専門工事層（空調設備・電気通信工事の上場大手）は約2年で価格を改定して採算を上げる。利益率の年次変化には層をまたぐ共通成分（約5割）があるが、コスト急騰期には層ごとに位相がずれる（リスク配分の層構造）。
  - 予測：次に建築工事費デフレーターが2年連続で年+5%以上上昇する局面では、総合建設5社の利益率中央値が2年累計で1pt以上低下し、空調設備・電気通信工事の上場大手（高砂・三機・関電工）の利益率は同期間に低下しない（−1pt以内）; HVC・EICの利益率変化とデフレーター上昇率の相関は2年遅れ（k=2）で正、総合建設では同年（k=0）で負となる関係がFY2026〜FY2030を加えても維持される; コストが落ち着いた局面（デフレーター上昇率が年2%未満）では、層間の位相差が消え、3クラスタの利益率変化は同方向に動く ／ 反証条件：FY2026〜FY2030のコスト上昇局面で、専門工事層（高砂・三機・関電工の2社以上）の利益率が総合建設と同時に1pt以上低下する、または総合建設の利益率がコスト上昇年に専門工事層より大きく上昇する場合。HVC・EICのk=2相関が負に転じる場合。
- **H-XG-02** v1 状態=registered 置換元=- 作成=XFER-general-CROSS-W4 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SANKI,KANDENKO,EXEO,MEC,KEPCO,CHUBU,JPOWER,TEPCO
  - 主張：本体（提出会社）人員の連結人員に対する弾性は業種ではなく成長経路で決まる：グループ外からの取り込み（M&A）による連結増加には本体がほぼ反応せず（弾性≈0）、本体が施工・運営を担う内部成長には0.4〜1.2で反応する。グループ内の分社では連結が保存され本体が段差で減る。総合商社・エクシオの非弾性（<0.2）は、成長の大半が子会社層・M&Aで起きることの帰結である。
  - 予測：FY2026〜FY2028に連結+10%以上のM&Aがあった年は、業種を問わず本体人員の変化が±5%以内; 総合建設・空調設備・関電工の長期弾性（境界変更を除く5年以上の窓）は0.3以上を維持; グループ内分社では連結人員の変化が±3%以内（電力・不動産以外の業種を含む） ／ 反証条件：M&A年に本体人員が+10%以上増える例が2件以上出る、または内部成長が主の企業（総合建設・関電工）で長期弾性が0.2未満となる場合。
- **H-XG-03** v1 状態=registered 置換元=- 作成=XFER-general-CROSS-W4 企業=TAKASAGO,SANKI,SHIMIZU,OBAYASHI,KANEMATSU
  - 主張：中期経営計画の成長投資の実行率は、投資の受け皿（不動産開発・再エネ等の資産パイプライン）を持つか否かで分かれる。受け皿を持つ総合建設は計画を経過按分でおおむね実行し（0.7〜1.0）、資産軽量の専門工事・専門商社は計画の3〜5割にとどまり、資金を配当・自己株式・負債返済に回す。
  - 予測：清水の中計2024-2026は期間終了時に成長投資計画の80%以上を実行する; 高砂・三機・兼松の現中計は期間終了時に成長投資計画の60%未満; 次期中計でも受け皿のない資産軽量企業の経過按分実行率は0.6未満 ／ 反証条件：資産軽量企業（高砂・三機・兼松）のいずれかが計画期間終了時に成長投資計画の70%以上を実行する、または清水・大林が経過按分0.5未満にとどまる場合。
- **H-SHINRYO-GR-01** v2 状態=registered 置換元=H-HVC-G-008 作成=SHINRYO-general-W5 企業=TAKASAGO,SANKI,SHINRYO
  - 主張：2023年以降の空調設備工事会社の粗利率上昇は、建設業全体ではなく専門工事層（空調・電気設備工事の大手）に共通する局面による。コスト急騰期に元請（総合建設）が固定価格の手持ち工事で採算圧縮を負担し、施工能力が逼迫する専門工事層が約2年遅れで新規受注の価格を改定する（層間の再配分を含む）。各社固有の施策は上昇の水準差と幅の差を説明するにとどまり、局面は十分条件ではない（新日本空調）。判定は連結の粗利率で行う（単体は国内の元請比率で位相が変わりうる）。
  - 予測：新菱のFY2026（2025-10〜2026-09）連結粗利率は20%以上で、高砂・三機の2026年4〜9月中間粗利率（22.1%・23.3%）との差は±4pt以内; 総合建設の利益率回復が続く間（FY2026）、高砂・三機・新菱の粗利率は前年水準±3pt以内; 次に整列デフレーターが年+5%以上上昇する局面で、新菱・高砂・三機の連結粗利率は同年に1pt超低下しない ／ 反証条件：新菱のFY2026連結粗利率が18%未満に戻り、同時期の高砂・三機の粗利率が22%以上を維持する（局面ではなく新菱固有の一時要因が主因）。または新菱のFY2026連結粗利率が高砂・三機の中間粗利率を5pt以上上回り、固有要因（研究由来技術・特定大型案件）が開示される。
  - 改訂理由：V-SHINRYO-GR-004（K-XG-002後の起点再検証）：総合建設はFY2023にトラフで逆位相（RUN-XG-02）、新菱（標本外）も連結で20→22 −0.7pt・23→25 +7.3ptと専門工事層の位相に従った。「業界共通」を専門工事層に限定し、元請からの再配分を機構に含め、単体と連結で判定が割れるため連結判定を明記した。新菱FY2026の予測は継承し、同業の中間期との差で固有項を識別できる形にした。
- **H-TAKASAGO-GR-001** v3 状態=registered 置換元=H-HVC-G-001 作成=TAKASAGO-general-W5 企業=TAKASAGO
  - 主張：高砂の株主還元は「配当性向40%目途の累進配当＋余剰時の機動的な自己株式取得」という規則で利益に追随して決まり、成長投資は会社定義では人的投資・BIM/T-Base・研究開発など費用性・無形の支出が中心で、M&Aや有形資産の形成は小さい。このため成長投資の「実行率」は定義に強く依存し、会社定義では計画に沿って実行される（経過按分0.8以上）一方、キャッシュ・フロー基準の設備投資＋研究開発費＋子会社取得では約3割にとどまる。両者の乖離は資産軽量の専門工事会社が成長投資を人材と工程技術へ向ける構造の表れであり、還元優先への移行でも受け皿欠如による投資抑制でもない。
  - 予測：FY2026の配当性向は38〜45%、1株配当は115円以上（累進）; 中計2026最終の会社開示の成長投資累計は800億円以上（会社定義）、一方CF基準の設備投資＋研究開発費＋子会社取得のFY2023〜FY2026累計は450億円（枠の50%）未満; 中計期間のM&A累計（会社定義）は150億円未満; 次期中計（2027〜）でも成長投資の最大項目は人的投資またはBIM・T-Base・研究開発で、M&Aが成長投資の過半を占めない ／ 反証条件：FY2026に減配または配当性向30%未満となる、会社開示の中計累計成長投資が700億円未満で終わる（規則的実行でなく抑制）、CF基準の累計が630億円以上に達する（資産形成型への転換）、または中計期間のM&Aが300億円以上となる場合。
  - 改訂理由：V-TAKASAGO-GR-009：W2で画像扱いだった会社のキャピタルアロケーション表（C-TAKASAGO-GR-001）により、会社定義の成長投資は3年で580億円（64%、経過按分0.86）と判明し、H-HVC-G-001の予測「900億円の50%未満」は会社定義では成立しない。還元の方針連動（配当性向40.2%予想）は支持されたため維持し、実行率の定義依存を主張の中心に据えた。
- **H-TAKASAGO-GR-002** v2 状態=registered 置換元=H-TAKASAGO-G-01 作成=TAKASAGO-general-W5 企業=TAKASAGO
  - 主張：高砂のFY2021以降の完成工事総利益率の上昇の大半は、専門工事層（上場空調設備・電気通信工事）に共通するコスト上昇後の価格改定局面で説明され、同社固有の「採算選別・施工効率」成分は、連結粗利率の同業中央値との差として±3pt以内にとどまる。受注残の厚さそのものは上昇の原因ではない。固有成分の候補（施工体制を勘案した受注、T-Base®による現場労務削減、産業設備案件の構成）は、局面が反転したときの下落幅の差としてのみ識別できる。
  - 予測：FY2026通期の高砂連結粗利率と同業（三機・ダイダン・大気社・新日本空調）中央値との差は±3pt以内; FY2026の単体粗利率は22%以上（FY2025比−3.2pt以内）; 同業中央値が2年累計で2pt以上低下する局面では、高砂の粗利率も同方向に低下する（固有成分は下落を打ち消さない） ／ 反証条件：同業中央値が2年累計で2pt以上低下する局面で高砂の粗利率が維持または上昇する（固有の構造変化を支持し本版は棄却）、または同業中央値が維持される中で高砂だけが1年で3pt以上低下する、あるいは高砂と同業中央値の差が2年連続で+3ptを超える場合。
  - 改訂理由：V-TAKASAGO-GR-001：K-HVC-G-001（新日本空調）に加え、2026年4–9月に高砂連結22.1%が三機23.3%・ダイダン27.6%・大気社個別25.4%を下回り（C-HVC-G-006）、FY2025も三機22.0%・新菱23.6%と同水準で、原版の「同社固有の構造変化」を連結水準で同業から区別できない。原版の予測（20%超維持）は成立しているが識別力がないため、固有成分の大きさを検定できる形に改めた。

## 検証（51）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|
| V-HVC-G-001 | H-TAKASAGO-G-01 | mixed | True | FY2013–FY2020, 2026-04〜2026-09 | XFER-general-HVC-W2 (opus/high) | 事前登録の反証条件（単体粗利率の前年比3pt以上低下）を未使用の2026年4–9月期で判定。形成期間外FY2013–FY2020で粗利率と受注残カバレッジの関係を検証。同業5社の同期比較で競合仮説（業界共通の局面）を点検。 | 判定：登録（原文のまま）。予測「受注残高水準の間は単体粗利率20%超を維持」は2026年4–9月で24.1%と維持、前年同期比−1.8ptで反証条件（3pt）は未発動、通期予想は上方修正（連結粗利率23.1%見込み）。ただし(1)カバレッジ単独では上昇幅を説明できず（FY2013–2020 r=0.45、n=7）、(2)同時期に三機・ダイダン・大気社個別でも+4pt超の上昇があり「同社固有の採算選別・施工効率」と業界共通の局面を識別できない、(3)新日本空調は受注残+14.7%でも粗利率が低下（K-HVC-G-001）。仮説は生存したが因果帰属は未確定。 | K-HVC-G-001 |
| V-HVC-G-002 | H-TAKASAGO-G-02 | mixed | True | FY2021–FY2025, 2026-04〜2026-09 | XFER-general-HVC-W2 (opus/high) | 未使用期間FY2021–FY2023の資金実績で「還元>設備+研究」の持続性を検証。ROEを純利益と平均自己資本に分解し還元の寄与を反実仮想で算出。M&A・投資有価証券を加えた比較。2026年4–9月CF。 | 判定：改訂（H-HVC-G-001）。FY2022・FY2023は設備+研究が還元を上回り、FY2021は中計前に自己株式取得で還元が上回った（一方向の「移行」は不成立）。ROE 8.9→19.2%の上昇のうち還元の寄与は約1pt（約9%）で「還元で説明」は不支持、主因は純利益3.06倍。成長投資枠900億円に対しFY2023–FY2025の設備+研究+子会社取得は248億円（28%）で「消化は限定的」は支持。2026年4–9月も配当9,602>設備投資2,428だが自己株式取得はなく、借入返済29,149百万円が大きい。 | K-HVC-G-004 |
| V-HVC-G-003 | H-TAKASAGO-G-03 | contradicts | True | FY2013–FY2025（高砂）、FY2010–FY202 | XFER-general-HVC-W2 (opus/high) | 事前登録の反証条件（人員増加率>売上増加率が2期連続かつ売上/人低下）を形成期間外FY2013–FY2020に適用し、三機（FY2010–FY2025）・新菱へ転用。 | 判定：改訂（H-HVC-G-002）。高砂単体でFY2019–FY2020に反証条件が成立（売上−0.9%/−12.9%、人員+0.6%/+2.5%、売上/人119.5→100.1百万円）。三機でもFY2015–17、FY2019–22に連続成立。新菱は総合層の証拠に人員の時系列が無く判定不能（FY2025売上/人約110百万円のみ、C-SHINRYO-G-069）。人員は需要に連動せず平滑に増える粘着的ストックで、売上/人の上昇は需要局面に依存する。無条件形の仮説は反証された。 | K-HVC-G-002,K-HVC-G-003 |
| V-HVC-G-011 | H-SANKI-G-02 | mixed | True | FY2021–FY2025 | XFER-general-HVC-W2 (opus/high) | 三機の仮説（公式の成長投資計画と実績の乖離、還元優先）を高砂の中計2026へ転用。 | 高砂でもFY2023–FY2025の設備+研究+子会社取得は成長投資枠900億円の28%（3/4年経過）にとどまり、FY2024–FY2025は還元が投資を上回る。ただしFY2022–FY2023は投資が還元を上回っており「還元が先に配分される」は年により異なる。乖離部分は転用可能、還元優先は部分的。 |  |
| V-HVC-G-012 | H-SANKI-G-01 | supports | True | FY2025 | XFER-general-HVC-W2 (opus/high) | 三機の二層構造仮説（工事事業が利益の大宗、他事業の寄与小）を高砂へ転用。 | 高砂のFY2025セグメント営業利益は設備工事46,766、設備機器907百万円で設備機器の寄与は約1.9%。工事事業が利益の大宗を占める二層構造は高砂にも当てはまる。 |  |
| V-HVC-G-013 | H-SHINRYO-G-01 | supports | True | FY2024–FY2025, 2026-04〜2026-09 | XFER-general-HVC-W2 (opus/high) | 新菱の「利益率上昇は販管費ではなく粗利率主導」を高砂・三機へ転用。 | 高砂連結FY2025は粗利率22.1%（前期18.8%）、販管費率10.8%（10.3%）、三機FY2025は粗利率22.0%（18.8%）・営業利益率11.0%（8.6%）で、両社とも利益率上昇は粗利主導。2026年4–9月は高砂で販管費率が10.1→12.1%へ上昇し営業利益率を押し下げており、販管費が常に安定とは限らない。 |  |
| V-HVC-G-014 | H-TAKASAGO-G-01 | mixed | True | FY2019–FY2025, 2026-04〜2026-09 | XFER-general-HVC-W2 (opus/high) | 高砂の「受注残高水準下で粗利率が反落しない」を三機へ転用（2026年4–9月）。 | 三機は繰越+8.9%の下で粗利率19.2→23.3%に上昇し予測と整合。ただし三機の期首カバレッジは0.72〜0.85年と高砂より薄く、カバレッジの厚さが粗利率を決めるという機構は三機では観察されない（局面共通性の方が整合的）。 |  |
| V-XG-007 | H-HVC-G-008 | mixed | True | FY2019〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種（層）転用：空調設備の粗利率上昇（FY2023〜）を、同じ建設需要局面の総合建設と電気通信工事の利益率で対照（RUN-XG-02 [2][3]）。 | 電気通信工事の関電工はFY2023→FY2025に+4.4ptと空調設備と同期し、専門工事層に共通の局面は支持される。一方、総合建設はFY2023にトラフ（クラスタ平均z −0.8 対 HVC +0.6）で、「業界共通の需給逼迫」は建設業全体の採算上昇ではなく、専門工事層に限られる。FY2024〜FY2025には総合建設も回復し、3層が同方向に動いた。 | K-XG-002 |
| V-XG-009 | H-HVC-G-002 | mixed | True | FY2004〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：関電工（FY2004〜FY2025）、エクシオ（FY2009〜FY2025）、大成（FY2021〜FY2025）の本体人員と売上の年次系列で、人員増加率の変動比と売上減少年の人員・売上/人を検定（RUN-XG-03 [A]）。 | 人員sd/売上sdは関電工0.15、大成0.20で予測（<1/3）を満たし、エクシオは0.35と境界。売上減少年11件中10件で人員は減らず売上/人が低下（関電工FY2020売上−10.3%・人員+2.0%、大成FY2025−12.0%・+5.7%）。例外はエクシオFY2022（売上−5.1%、単体人員−8.2%）で、反証条件（売上減少年の3%超削減）に形式上該当するが、理由は未開示でグループ内配置換えの可能性がある。 | K-XG-010 |
| V-XG-010 | H-HVC-G-009 | mixed | True | FY2019〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：総合建設（清水・大林）と専門商社（兼松）の中計投資実行率を経過按分で比較（RUN-XG-03 [C]）。 | 空調設備の経過按分実行率0.29〜0.40に対し、清水0.98、大林0.72と総合建設は計画に近いペースで実行。兼松は3年配分計画約930億円に対し2年で約321億円（経過按分約0.52）で中間。低実行は資産軽量・受け皿のない企業の条件付き現象とみられる（H-XG-03）。 | K-XG-006 |
| V-KANEMATSU-GR-007 | H-XG-03 | contradicts | True | FY2024-FY2026上期（後発事象2026-10を含む | KANEMATSU-general-W5 (opus/high) | 事前登録予測の中間検定（兼松部分）：作成者（XFER-general-CROSS-W4）が使っていないFY2026上期CFと後発事象で、予測2『兼松の現中計は期間終了時に成長投資計画の60%未満』と反証条件『資産軽量企業が計画の70%以上を実行』を点検。 | 中計期間2.5年の累計は配分計画約930億円の45.4%（経過按分0.55）だが、IDAJ取得の現金対価を加えると82.3%、DX関連＋強み分野約600億円に対しては127.6%に達する見込み。兼松は不動産開発・再エネの資産パイプラインを持たない資産軽量の専門商社だが、ICT系事業子会社による企業取得が投資の『受け皿』として機能した。期間終了時の実行率60%未満という兼松への予測は不成立、反証条件（70%以上）は発動する見込みが高い。受け皿の定義を『実物資産パイプライン』から『取得候補を含む投資機会のパイプライン（M&Aを含む）』へ広げる必要がある。反例K-KANEMATSU-GR-001とし |  |
| V-TOYOTA_TSUSHO-GR-007 | H-XG-02 | supports | False | FY2010-FY2025 | TOYOTA_TSUSHO-general-W5 (opus/high) | 事前登録予測の当社データでの点検：豊田通商FY2010〜FY2025の境界変更年（M&A）と内部成長年（連結+1〜5%の年）の本体反応を比較（RUN-TRG-G-01入力パネル）。 | M&A年（FY2012 CFAO：連結+42.8%・本体+0.5%、FY2019：+12.8%・+0.3%）の本体変化は±5%以内で予測と整合。Radius取得年FY2025（+8.4%）も本体−0.04%。連結が内部成長で+1〜4%増えたFY2021〜FY2023は本体が−0.7〜−1.6%で、成長が子会社層で起きる商社型の帰結という主張と整合する。グループ内分社の予測は当社に該当事例がない。 |  |
| V-KEPCO-GR-008 | H-XG-02 | inconclusive | True | FY2010〜FY2025 | KEPCO-general-W5 (opus/high) | 関電の連結・提出会社人員の長期系列（FY2010〜FY2025）で、境界変更年（2020年送配電分社）と非境界期間の弾性（Δln提出会社／Δln連結）を算出し、事前登録予測の適用可能性を点検。 | 関電の分社年（FY2019→FY2020）は連結+0.3%・提出会社−52%で予測3と整合（既使用データ）。非境界期間の弾性はFY2010→FY2014 0.50（連結+3.5%、提出会社+1.7%）、FY2015→FY2019 2.44（連結-3.7%、提出会社-8.9%）、FY2020→FY2025 -2.98（連結+1.7%、提出会社-4.9%）で、窓によって符号・大きさが大きく変わる。人員の変化幅が小さく（±5%前後）、比が不安定である。関電の連結人員の増分は情報通信・不動産など子会社層で生じており（C-KEPCO-G-045）、『成長が子会社層で起きる場合は本体の弾性が小さい』という |  |
| V-ITOCHU-GR-008 | H-XG-02 | supports | False | FY2004〜FY2025 | ITOCHU-general-W5 (opus/high) | 伊藤忠について、連結人員の増加年をM&A型（子会社化の注記がある年）とそれ以外に分け、本体人員の反応を点検。予測（FY2026〜FY2028のM&A年に本体±5%以内）は未到来のため、過去のM&A年での整合を確認。 | 子会社化が注記・沿革で確認できる年（FY2011：Kwik-Fit等、連結+12.8%・本体−1.1%、FY2018：ユニー・ファミリーマートHD株式取得、連結+17.3%・本体0.0%）では本体人員はほぼ動かず、H-XG-02の『グループ外取込みには本体が反応しない』と整合する。伊藤忠の長期弾性0.03は、成長の大半が子会社層・M&Aで起きたことと矛盾しない。ただし伊藤忠には本体主導の内部成長年を識別できる系列がなく、仮説の対照部分（内部成長には0.4〜1.2で反応）は伊藤忠では検定できない。 |  |
| V-JPOWER-GR-006 | H-XG-02 | inconclusive | True | FY2010〜FY2025 | JPOWER-general-W5 (opus/high) | J-POWERへの適用検定：境界変更を含まない窓・分社後の窓・GENEX取得年（FY2024）の連結と提出会社人員の変化を比較し、提出会社の就業＋出向人員等も確認（RUN-JPOWER-GR-01 D）。 | GENEX取得年（FY2023→FY2024）は連結+0.6%で「連結+10%以上のM&A年」の条件に該当せず予測1は検定不能。J-POWERは連結人員がFY2013〜FY2025に7,078〜7,285人とほぼ一定で内部成長がなく、弾性（本体/連結）は分母がほぼゼロで定義できない。境界変更を含まないFY2014→FY2019は連結−0.3%・提出会社+3.5%、分社後FY2020→FY2025は連結+0.6%・提出会社+15.8%で、提出会社の変化は連結の成長ではなく出向との区分移動（在籍合計2,994〜3,154人）で生じている。反証条件には該当しないが、H-XG-02の変数（内部成長／M |  |
| V-MARUBENI-GR-006 | H-XG-02 | mixed | True | FY2005〜FY2025 | MARUBENI-general-W5 (opus/high) | pending validation（作成者XFER-general-CROSS-W4以外による独立検証）：丸紅の作成者未使用データ（FY2005→FY2010の局面、FY2015、M&A年FY2013）で「本体人員の弾性は成長経路で決まり、総合商社の非弾性はM&A・子会社層成長の帰結」を点検（RU | 予測1に対応するM&A年（FY2013、Gavilon取得期、連結+17.4%）の本体変化は+3.0%で±5%以内（ただしこの点は作成者も使用）。一方、FY2005→FY2010には総合商社の丸紅で本体と連結がほぼ同率で拡大（ε≈1.08）しており、商社の非弾性は全期間の性質ではない。この局面の連結増の内訳（M&Aか内部成長か）は未取得のため、成長経路による説明が成り立つかは判定できず、人事方針（採用拡大）による説明（H-TRG-G-10の水準ドリフト）とも区別できない。 |  |
| V-SUMITOMO_CORP-GR-007 | H-XG-02 | supports | True | FY2003-FY2025 | SUMITOMO_CORP-general-W5 (opus/high) | 未検証仮説の検証（住友商事データ）：作成者（XFER-general-CROSS-W4）のRUN-XG-01で未使用のFY2003〜FY2007（連結が約2倍化）とFY2015・FY2018（連結−10%超）の本体反応を確認（RUN-SUMITOMO_CORP-GR-01 [B]）。 | 子会社層での成長・縮小に本体はほぼ反応しない：連結+10%超の5年（FY2004〜FY2007、FY2019）の本体変化は−0.9〜+1.7%、連結−10%超の2年（FY2015・FY2018）は−0.1%と+0.7%。長期弾性は0.03〜0.16。仮説の「グループ外からの取り込み（M&A）には本体が反応しない」側は住友商事で支持。ただし住友商事の連結増加がM&Aか子会社の内部成長かは分解できておらず、「本体が施工・運営を担う内部成長には0.4〜1.2」の側は住友商事では検定対象がない。 |  |
| V-TEPCO-GR-011 | H-XG-02 | supports | True | FY2018〜FY2020 | TEPCO-general-W5 (opus/high) | 東電に該当する予測3（グループ内分社では連結人員の変化が±3%以内、本体は段差）を、作成者が使っていない2020年4月のリニューアブルパワー承継（グループ内）で検定し、対照として2019年4月のJERA既存火力承継（グループ外）を比較（RUN-TEPCO-GR-01 [E]）。 | グループ内分社（2020年4月）：連結37,892人→37,891人（±0.0%）、提出会社8,291人→7,180人（−13.4%、RPの2020年度末1,348人と同程度の規模）で、連結保存・本体段差の予測どおり。グループ外移管（2019年4月）：連結41,086人→37,892人（−7.8%）、提出会社−0.2%で、外部移管では連結が段差で減るという対照の挙動とも一致。→ 東電に該当する予測は支持。M&A年の予測1は東電に該当事例がなく未検定。 |  |
| V-SOJITZ-GR-010 | H-XG-02 | mixed | False | FY2010〜FY2025 | SOJITZ-general-W5 (opus/high) | 事前登録予測の照合（双日）：M&A年（連結+10%以上）の本体反応と、M&A年以外の本体の動きを双日パネルで分解（RUN-SOJITZ-GR-01）。 | M&A年3件の本体変化は+0.3〜+0.7%で予測（±5%以内）と整合。M&A年以外の年次傾きも0.061と小さく、双日の本体人員の長期変化は連結の成長経路（M&Aか内部成長か）ではなく、2年の段差（人事方針・定義）で生じている。「非弾性は成長がM&A・子会社層で起きることの帰結」という説明は双日では必要条件にとどまり、本体側の方針という別の変数が残る。 |  |
| V-OBAYASHI-GR-008 | H-XG-03 | supports | True | FY2022–FY2026（見通しを含む） | OBAYASHI-general-W5 (opus/high) | 事前登録予測（受け皿を持つ総合建設は経過按分0.7〜1.0で実行、反証：清水・大林が0.5未満）を、作成者が用いた再エネ投資枠だけでなく、統合報告書2026の中計2022の投資計画全体（7,500億円）と2026年度見通しで点検。 | 計画全体では2022〜2025年度に6,566億円（計画比87.5%、4/5年経過で経過按分1.09）を実行し、2026年度見通しを含めた期間計は9,306億円（計画比124%）で、反証条件（0.5未満）は発動しない。受け皿は開発事業（2,906/3,000）と工事機械（752/750）で、作成者の用いた再エネ枠（346/600、経過按分0.72）は内訳の中で最も実行率が低い。さらに計画外のMultiplex社取得（取得原価約498億円＋債務返済約295億円、C-OBAYASHI-GR-007）が加わる。総合建設は計画どおりかそれ以上を実行するという方向は支持されるが、予測の上限1.0は大林で |  |
| V-OBAYASHI-GR-009 | H-XG-02 | supports | True | FY2015–FY2025 | OBAYASHI-general-W5 (opus/high) | 事前登録予測（M&A年は本体人員±5%以内、総合建設の長期弾性≥0.3）を、作成者が用いていないFY2024末の人員（FY2024有報）とGCON社取得年度（FY2025）で点検。 | FY2015→FY2025の長期弾性（対数差の比）は単体+12.7%/連結+31.7%で約0.43（≥0.3、予測と整合）。GCON社を取得したFY2025は連結+4.2%・単体+0.9%で、M&A年の閾値（連結+10%以上）に達しないため予測1は適用外だが、本体がほぼ動かない点は仮説の方向と一致。連結増加の主因は海外子会社（海外土木350→1,601人等）で、成長経路説と整合。Multiplex社（2026-10取得）の連結はFY2026に入り、M&A年の検定対象となる。 |  |
| V-TAISEI-GR-008 | H-XG-01 | inconclusive | False | 2026-11時点 | TAISEI-general-W5 (opus/high) | 予測はコスト急騰局面の到来を要するため、大成の契約条件の変化（スライド条項・不可抗力条項、S-TAISEI-GR-003）が仮説の前提（元請が固定価格の手持ち工事で採算圧縮を負担する）を変えるかを点検。 | 判定不能（未検証のまま）。建築工事費デフレーターの2年連続+5%以上の局面は本タスク時点で確認していない。大成は「ほとんどの受注工事にスライド条項」「不可抗力の上昇も転嫁できる契約条件」と説明しており（C-TAISEI-GR-008）、これが実態であれば、次のコスト急騰で元請の利益率中央値が2年累計1pt以上下がるという予測は、層の位置ではなく契約条件の変化により外れる可能性がある。仮説の機構（位置s）に契約条件（未改定比率u）を競合条件として併記して検証することを推奨する（H-TAISEI-GR-01と重なる）。 |  |
| V-TAISEI-GR-009 | H-XG-02 | mixed | True | FY2021–FY2025 | TAISEI-general-W5 (opus/high) | 作成者（RUN-XG-01）が大成について使ったのはFY2015とFY2025の端点の長期弾性のみで、M&A年の年次変化（[C]境界変更イベント）には大成が含まれていない。大成のM&A年2件（FY2023 PS三菱、FY2025 東洋建設）の連結・提出会社の人員変化で予測1（連結+10%以上のM&A | 一部成立。FY2023は連結+12.6%に対し提出会社+1.2%で予測帯内。FY2025は連結+12.9%に対し提出会社+5.8%で、±5%の帯をわずかに外れた（C-TAISEI-GR-013）。反証条件（M&A年に本体+10%以上が2件以上）には当たらない。FY2025の提出会社増はM&Aと無関係の内部成長（採用増）がM&A年に重なったものとみられ、「M&A年の本体変化±5%」という予測は、内部成長が同年に起きる施工主体の企業では帯が狭すぎる。M&Aによる連結増に本体が反応しないという中核（弾性≈0）は、FY2023・FY2025とも本体増が連結増の半分未満である点で整合する。 |  |
| V-KANDENKO-GR-010 | H-XG-01 | inconclusive | True | FY2005–FY2010 | KANDENKO-general-W5 (opus/high) | 作成者（RUN-XG-02、FY2011–FY2025）が使っていない関電工FY2005–FY2010で、建築工事費デフレーター上昇率と営業利益率変化の遅れ相関、コスト上昇初年度の利益率、平穏年の総合建設との同方向性を点検（RUN-KANDENKO-GR-01 [A]）。 | 判定不能（閾値未達）。FY2005–FY2010のデフレーター上昇率は最大+2.8%で、予測1の条件（年+5%以上が2年連続）に達しない。2年遅れ相関はr=−0.65（n=4）と予測2と逆符号だが標本が極小。FY2006（+2.0%）に関電工の営業利益率は2.46→0.96%へ低下し、緩やかなコスト上昇局面では専門工事層も同年に採算を落とした例がある（原因は未確認）。平穏年（FY2009–10）の総合建設中央値との同符号は2年中1年。H-XG-01は閾値以上の急騰局面に限定して読む必要がある。 |  |
| V-KANDENKO-GR-011 | H-XG-02 | supports | True | FY2004–FY2008 | KANDENKO-general-W5 (opus/high) | 作成者（RUN-XG-01、FY2008–FY2025）が使っていない第95期有報の連結・提出会社人員FY2004–FY2008で、内部成長期の弾性とM&A年の本体反応を点検（RUN-KANDENKO-GR-01 [B]）。 | 関電工について予測と整合。内部成長期FY2004→FY2007の弾性は0.93（連結+4.5%、提出会社+4.2%）で「内部成長が主の企業で0.3以上」を満たす。川崎設備工業を連結したFY2008は連結+7.9%（条件の+10%未満）・提出会社+2.6%で、増分620人のうち462人が提出会社外であり、M&Aに本体がほぼ反応しないという方向とも整合する。 |  |
| V-SHINRYO-GR-001 | H-TAKASAGO-G-01 | inconclusive | True | FY2020〜FY2025（新菱） | SHINRYO-general-W5 (opus/high) | origin re-validation after counterexample K-HVC-G-001：高砂起点の仮説（受注残が高水準の間は採算選別・施工効率による構造的な粗利率水準の上昇が続く）を、転用先の新菱（X-HVC-G-002）の証拠で再点検。新菱の単体系列（FY2021〜FY2023 | 新菱では受注高・受注残が開示されておらず、仮説の条件部分（受注残高水準）を観測できない。新菱の粗利率は連結でFY2023まで15.7〜16.5%と横ばい、FY2024 17.5%、FY2025 23.6%と上昇し、単体もFY2022 15.4%→FY2025 25.3%で、上昇の時期は同業と重なる（C-SHINRYO-GR-003、C-HVC-G-006）。単体以外の部分でも差分粗利率が10.5→18.9%へ上がっており（C-SHINRYO-GR-004）、上昇は一社の特定部門に限られない。K-HVC-G-001（新日本空調は繰越+14.7%でも粗利率低下）により、受注残の厚さは十分条件でない | K-HVC-G-001 |
| V-SHINRYO-GR-004 | H-HVC-G-008 | mixed | True | FY2019〜FY2025 | SHINRYO-general-W5 (opus/high) | origin re-validation after counterexample K-XG-002：『業界共通の需給逼迫局面』仮説を、総合建設の逆位相（RUN-XG-02）と、RUN-XG-02の標本に入っていない新菱の連結・単体系列（9月決算をデフレーター年度へ半期加重で整列、RUN-SHINR | 新菱（標本外）は専門工事層の位相に従った。連結粗利率はコスト急騰期FY2020→FY2022に−0.7pt、FY2020→FY2023に±0.0ptで、総合建設（−0.1〜−8.2pt）のような圧縮は小さく、FY2023→FY2025に+7.3ptと高砂単体（+8.2pt）・三機（+6.4pt）と同程度に上昇した。整列デフレーターとの相関はk=0で負、k=2で正（連結+0.27、単体+0.37、n=5）で型は専門工事層と同じ（C-SHINRYO-GR-006）。したがって粗利率上昇の『局面共通性』は専門工事層の中では新菱にも成り立つが、『業界（建設業全体）共通』は成り立たない（K-XG-002 | K-XG-002 |
| V-SHINRYO-GR-005 | H-HVC-G-002 | inconclusive | False | 2025-09時点 | SHINRYO-general-W5 (opus/high) | origin re-validation after counterexample K-XG-010：人員の粘着性仮説（売上減少年にも人員を減らさない）について、エクシオの境界変更による例外を踏まえ、新菱の人員データとグループ境界（人材派遣子会社、2024年以降の持株会社への不動産管理機能の集約）を | 新菱は単体2,292名・グループ6,037名（2025年9月末）の1時点しかなく、人員増加率・売上減少年の人員変化を算出できないため判定不能。売上はFY2020〜FY2025に一度も減少しておらず（C-SHINRYO-G-016）、反証条件の前提（売上減少年）も観測されていない。K-XG-010の含意は新菱で特に重要である：グループ内に人材派遣会社（グローバルスタッフ）を持ち（C-SHINRYO-G-031）、FY2025に不動産が本体から外れたこと（C-SHINRYO-GR-001）から、不動産管理機能の担当者が本体から持株会社側へ移る境界変更が起こりうる。今後の新菱の単体人員の減少は、境界 | K-XG-010 |
| V-SHINRYO-GR-008 | H-XG-01 | mixed | True | FY2019〜FY2025 | SHINRYO-general-W5 (opus/high) | 保留中検証（作成者以外）：層構造のリスク配分仮説を、作成時のモデル（RUN-XG-02）に含まれていない新菱の連結・単体系列で標本外検定（9月決算を半期加重でデフレーター年度へ整列、RUN-XG-02と同じ区間・同じ遅れk）。 | 部分的に成立。(1)遅れの型は成立：粗利率変化と整列デフレーター上昇率の相関はk=0で負、k=2で正（連結−0.39/+0.27、単体−0.50/+0.37、n=5）、FY2023→FY2025に連結+7.3pt・単体+8.1ptの上昇（C-SHINRYO-GR-006、C-SHINRYO-GR-003）。(2)『専門工事層は急騰期に採算圧縮を負担しない（−1pt以内）』は連結では成立（FY2020→FY2022 −0.7pt）、単体では不成立（−2.7pt、FY2020→FY2023でも−0.9pt）。新菱単体は国内の元請工事（設備の分離発注・直接受注）を多く含む可能性があり、層の位置は会社 |  |
| V-SANKI-GR-001 | H-TAKASAGO-G-03 | contradicts | True | FY2010–FY2025 | SANKI-general-W5 (opus/high) | origin re-validation after counterexample K-HVC-G-003：三機の連結・提出会社人員と売上をFY2021–FY2025の有報第102期の表（作成者未使用の提出会社系列を含む）で再計算し、反例の計算と境界変更の有無を点検。 | 反例は再現した。連結では売上減少年（FY2015・FY2016・FY2019・FY2020・FY2022）に人員は一度も減らず、売上/人が低下した。提出会社系列でもFY2022の人員減は1.1%にとどまる。三機ではFY2010以降に人員の段差を生む分社・大型M&Aは開示されておらず（2025年の邦英商興取得は小規模）、反例は境界変更の産物ではない。無条件形の『人員は施工能力の制約』は三機で成立しない。改訂版H-HVC-G-002（局面依存）への置換は妥当。 | K-HVC-G-003 |
| V-SANKI-GR-002 | H-HVC-G-002 | mixed | True | FY2010–H1 FY2026 | SANKI-general-W5 (opus/high) | origin re-validation after counterexample K-XG-010：境界変更を除いた系列で、三機の売上減少年の人員と、反証条件（受注残/売上が過去平均以上かつ施工体制制約が明示された局面で2期連続して人員増加率＞売上増加率）を点検。過去平均は期首受注残/売上のFY2 | 粘着性の部分は三機で支持される：境界変更のない系列で売上減少年に3%以上の人員削減はない（K-XG-010の機構は三機に存在しない）。一方、局面条件の部分は弱い。FY2021（期首カバー0.73）とFY2022（0.79）は平均を上回り、売上/人は2年連続で低下した（74.6→74.1→72.7百万円）。施工体制の制約はFY2022有報で明示（『施工要員と協力会社工事量を踏まえた事業活動』）、FY2021有報は協力会社技能者減少の一般的リスク記載にとどまる。FY2025もカバー0.83で売上/人が低下し、2026年上期資料は『施工体制を考慮した受注活動』と明記した。三機単独では反証条件の『2期 | K-XG-010 |
| V-SANKI-GR-006 | H-HVC-G-008 | mixed | True | FY2020–FY2026予想 | SANKI-general-W5 (opus/high) | origin re-validation after counterexample K-XG-002：『業界共通の需給逼迫局面』を、三機の2026年上期の事業別利益率、FY2021・FY2022有報の価格改定条項に関する記載、2026年度予想粗利率で点検し、局面の範囲（専門工事層）と元請からの価格転 | 三機の証拠は専門工事層の局面と整合し、建設業全体の局面とは言えない（K-XG-002を受け入れる）。三機はFY2021から受注前の価格改定条項の交渉を対策に掲げ（FY2021有報）、粗利率はコスト急騰の2年後から上昇した（経常利益率とデフレーターの2年遅れ相関+0.54）。2026年度予想の粗利率24.3%は前年22.0%から+2.3ptで予測1（±3pt）の範囲内だが、上期実績は+4.1ptであった。2026年上期の建築設備の増益には『特定の大型繰越工事の利益改善』（ビル空調衛生3.3→12.6%）という案件固有の要因が含まれ、局面項と固有項の分離は三機データでは粗い。元請からの価格転嫁（層 | K-XG-002 |
| V-SANKI-GR-007 | H-HVC-G-009 | mixed | True | FY2021–H1 FY2026 | SANKI-general-W5 (opus/high) | origin re-validation after counterexample K-XG-006：低実行が『受け皿（M&A案件・開発）の欠如』による条件付き現象かを、MTP2027の成長投資の定義（有報）と2025〜2026年のM&A実績で点検。 | 三機の成長投資枠はM&A投資と人的投資を含み（C-SANKI-GR-010）、M&A案件は実在する（2025年邦英商興、2026年ES Matrix社）。それでも累計実行は計画の約23%以下（経過按分約0.46以下）で、前中計Phase3の30%と同じ低実行が続く。低実行の反復（予測）は三機で支持される一方、『受け皿の欠如』は三機ではM&Aの規模が小さいことを意味し、案件の有無ではなく大型案件の有無が分岐点とみられる。総合建設との差（K-XG-006）は受け皿の有無と整合するが、三機内部では検定できない。反証（70%以上）にはFY2027末までに約235億円以上の追加投資（大型M&A相当）が必 | K-XG-006 |
| V-SANKI-GR-008 | H-XG-03 | mixed | True | FY2021–H1 FY2026 | SANKI-general-W5 (opus/high) | origin re-validation after counterexample K-KANEMATSU-GR-001：兼松の反例（M&Aの案件パイプラインが受け皿として機能し、途中の低実行率が最終的な高実行に転じうる）を三機に当て、三機の成長投資の定義・実績・時間分布を点検。 | 三機への予測（期間終了時に計画の60%未満）は現時点で維持される（約23%以下、経過按分約0.46以下）。ただし兼松の反例が示す『途中の経過按分は離散的な大型取得で覆りうる』は三機にも当てはまり、三機の計画はM&Aを含むため、FY2027に大型取得があれば予測は外れうる。前中計Phase3（期間終了で30%、経過按分0.29）は最終値で、途中判定ではない。受け皿の定義を『実物資産パイプライン』から『M&Aを含む投資機会』へ広げると、三機はM&A案件を持ちながら低実行であり、受け皿の有無ではなく案件規模・意思決定の慎重さが差を生む可能性がある。H-XG-03の改訂は返却先（横断検証）に委ね、三機 | K-KANEMATSU-GR-001 |
| V-SANKI-GR-011 | H-XG-01 | mixed | False | FY2010–FY2025 | SANKI-general-W5 (opus/high) | 事前登録予測（専門工事層はコスト急騰局面で2年累計の利益率低下が−1pt以内、利益率変化とデフレーターの相関は2年遅れで正）を、作成者が使った粗利率ではなく三機の連結経常利益率で再検定（RUN-SANKI-GR-01 [5]）。 | 2年遅れの正相関は経常利益率でも再現した（k=2 r=+0.54、k=0 +0.02、n=14）。価格改定の機構は有報の対策記載（受注前の価格改定条項の交渉、FY2021）と整合する。一方、過去の急騰局面FY2020→FY2022の2年累計で三機の経常利益率は−1.04pt（粗利率も−1.0pt）と、予測1の閾値（−1pt以内）をわずかに超えて低下した（FY2021→FY2022単年は−1.81pt）。FY2020→FY2023では+1.43ptに戻る。三機は『低下しない』の境界上にあり、閾値の判定は窓（2年か3年か）の取り方に依存する。予測1・反証条件はFY2026〜FY2030の次の局面を |  |
| V-TAKENAKA-GR-008 | H-XG-02 | supports | True | FY2008〜FY2025 | TAKENAKA-general-W5 (opus/high) | 未検証仮説の検証（竹中データ）：提出会社人員の連結人員に対する弾性（Δln提出会社/Δln連結）を、竹中の2008・2012・2015・2020・2025年の就業人員で窓ごとに算出し、予測2（総合建設の長期弾性≥0.3）を判定（RUN-TAKENAKA-GR-01 [D]）。 | 弾性は2008→2025で0.37、2012→2025で0.66、2015→2025で0.74、2015→2020で1.11、縮小期2008→2012で1.18（提出会社−6.9%、連結−5.8%）と、5年以上の窓はすべて0.3以上で予測2に合う。2020→2025は0.35と下限に近く、同期間に子会社が54→59社（FY2019→FY2025）に増えており、グループ外の取り込み・子会社層での増加が弾性を下げる方向に働いた可能性がある（M&A分の識別は未実施）。竹中の成長は本体が施工を担う内部成長型で、仮説の分類と整合する。 |  |
| V-KAJIMA-GR-009 | H-XG-01 | supports | True | FY2020–FY2026上期 | KAJIMA-general-W5 (opus/high) | 異なる分析単位（同一企業グループ内の層）への適用：コスト急騰局面FY2020→FY2023（建築工事費デフレーター+14.1%、V-XG-005）に、元請である親会社建築セグメントと、専門工事子会社を含む国内関係会社セグメントの利益率を比較（作成者は会社間の層比較のみで、鹿島のグループ内セグメントは | 同局面で鹿島の建築セグメント営業利益率は−2.6pt（7.4%→4.8%）、国内関係会社は+2.1pt（4.5%→6.6%）と逆方向に動き、元請がコスト上昇を負担し専門工事側の採算が上がるという層構造の予測方向と整合した。FY2023→FY2025のコスト落ち着き期には建築7.1%（外部売上基準、M-KAJIMA-G-079/078）へ回復し、国内関係会社も外部売上基準で9.4%→13.2%と上昇した（M-KAJIMA-G-083/082）。FY2026上期には建築の粗利率が13.1%へ上がる一方、国内関係会社は道路・内装系の粗利減で減益となり（C-KAJIMA-GR-004/005）、位相が |  |
| V-KAJIMA-GR-010 | H-XG-02 | supports | True | FY2016–FY2025 | KAJIMA-general-W5 (opus/high) | 長期弾性（本体人員/連結人員）の予測（総合建設は境界変更を除く5年以上の窓で0.3以上）を、作成者が使用した端点（FY2016・FY2025、RUN-XG-01）に加え、未使用の中間点FY2021・FY2023で窓を分けて点検。 | 対数変化での弾性はFY2016→FY2025で0.64（作成者と同値）、FY2016→FY2021で0.37（本体7,611→8,080、連結16,422→19,295）、FY2021→FY2025で1.11（本体→8,959、連結→21,170）。5年窓でも0.3以上を維持し予測と整合。連結増加の内訳は海外関係会社4,369→5,955→6,158→6,599人（C-KAJIMA-G-049、C-KAJIMA-GR-011）で、前半の窓で弾性が低いのは海外子会社層の増加が大きいことと整合する（M&Aの有無は未確認）。 |  |
| V-TAKASAGO-GR-001 | H-TAKASAGO-G-01 | mixed | True | FY2020〜FY2025, 2026-04〜09 | TAKASAGO-general-W5 (opus/high) | origin re-validation after counterexample K-HVC-G-001：原仮説の予測・反証条件を2026年4–9月実績と通期予想で再判定し、固有成分の識別可能性を同業の連結粗利率（FY2025・2026年4–9月）と比較して点検。 | 反証条件（受注残高水準で単体粗利率が前年比3pt以上低下）は未発動：2026年4–9月の単体24.1%（前年同期25.9%、−1.8pt）、繰越411,677百万円は過去最高、通期は上方修正。予測「20%超維持」も成立。ただしK-HVC-G-001（新日本空調は繰越+14.7%で粗利率低下）により受注残・逼迫は十分条件でなく、連結水準では高砂22.1%が三機23.3%・ダイダン27.6%・大気社個別25.4%を下回り、FY2025も三機22.0%・新菱23.6%と同水準で、「同社固有の構造的水準変化」は同業と区別できない。粗利率の上昇（FY2020→FY2023 +4.1pt、FY2023→F | K-HVC-G-001 |
| V-TAKASAGO-GR-002 | H-TAKASAGO-G-03 | contradicts | True | FY2013〜FY2025 | TAKASAGO-general-W5 (opus/high) | origin re-validation after counterexample K-HVC-G-002：RUN-HVC-G-03の高砂単体系列（FY2013〜FY2025）を再点検し、FY2021〜FY2025の単体・連結人員（C-TAKASAGO-GR-005）と2025年の連結化（C-TAK | 反証は確認された：FY2019（売上−0.9%・人員+0.6%）とFY2020（−12.9%・+2.5%）で反証条件が2期連続成立し、売上/人は119.5→100.1百万円。加えてFY2014・FY2016・FY2024でも人員増加率が売上増加率を上回った（FY2024 +6.1%対+2.1%）。単体人員はFY2013〜FY2025で一度も減っていない。第三要素（M&Aによる外部調達）はFY2025に連結+1,429名のうち1,287名がTHS等の連結化によるもので一回は観察されるが、FY2021〜FY2023は連結が412名減少する中で単体が99名増えており、連結人員を一貫した容量調達経路と | K-HVC-G-002 |
| V-TAKASAGO-GR-003 | H-TAKASAGO-G-03 | contradicts | True | FY2010〜FY2025（三機・高砂） | TAKASAGO-general-W5 (opus/high) | origin re-validation after counterexample K-HVC-G-003：三機での同型成立（FY2015–2017、FY2019–2022）を、高砂の条件（単体・受注残・施工体制）と対照し、反例が高砂の原仮説にも及ぶかを判定。 | 三機（連結、人員増加率平均1.1%・標準偏差1.5pt）でも需要減少年に人員が売上より速く増え、高砂（平均2.4%・1.7pt）と同じ粘着性を示す。関電工・大成でも売上減少年11件中10件で人員は減らない（C-XG-013）。人員を常時の容量制約とする原版は、業界の異なる3層で同型の反例を持ち、高砂固有の事情では救えない。判定は反証の確認。人員の容量としての意味は需要局面に依存する（H-HVC-G-002）。 | K-HVC-G-003 |
| V-TAKASAGO-GR-004 | H-TAKASAGO-G-02 | contradicts | True | FY2021〜FY2025 | TAKASAGO-general-W5 (opus/high) | origin re-validation after counterexample K-HVC-G-004：作成者・W2が使っていない会社のキャピタルアロケーション表（スライド24）で、還元と成長投資の比重を会社定義で再比較。 | K-HVC-G-004（FY2022–FY2023は設備＋研究>還元、ROE上昇への還元寄与約9%）に加え、会社定義ではFY2023〜2025の成長投資580億円（事業投資370億円＋人的投資210億円）が株主還元430億円を上回り、成長投資枠900億円に対する実行は64%（経過按分0.86）である。原版の「還元に比重が移り成長投資枠の消化は限定的」は、会社定義では両部分とも成立しない。狭義のCF基準（28%）でのみ「消化限定的」が成り立つ。原版の不成立を確認し、置換版H-HVC-G-001もさらにH-TAKASAGO-GR-001へ改訂。 | K-HVC-G-004 |
| V-TAKASAGO-GR-005 | H-HVC-G-008 | mixed | True | FY2019〜FY2025, 2026-04〜09 | TAKASAGO-general-W5 (opus/high) | origin re-validation after counterexample K-XG-002：高砂の粗利率系列を総合建設の同期間の利益率（RUN-XG-02）と、2026年4–9月の同業粗利率（作成者未使用の中間期を含む）で再点検し、「業界共通の需給局面」の範囲と元請からの転嫁という競合説明 | 高砂単体の粗利率はFY2020→FY2023に+4.1pt（建築工事費+14.1%）で、同期に総合建設5社は−0.1〜−8.2pt（K-XG-002）。したがって「業界共通の局面」は建設業全体ではなく専門工事層に限定して読む必要がある。空調3社の同時上昇（高砂+8.2pt、三機+6.4pt：FY2023→FY2025）と関電工の同期（+4.4pt）は層内の共通性を支持。2026年4–9月は高砂−0.7pt（連結）・単体−1.8pt、三機+4.1pt、ダイダン+4.4pt、新日本空調−1.5ptで、反証条件「局面不変の中で1社だけ3pt以上低下」は未発動。元請から専門工事への価格転嫁（層間の再配 | K-XG-002 |
| V-TAKASAGO-GR-006 | H-HVC-G-009 | contradicts | True | FY2023〜FY2025, 2026-04〜09 | TAKASAGO-general-W5 (opus/high) | origin re-validation after counterexample K-XG-006：K-XG-006が求めた「計画値に含まれるM&A枠と案件パイプライン」を、会社の中計キャピタルアロケーション表（作成者未使用）で確認し、高砂部分の予測「中計2026の投資累計は900億円の50%未満 | 中計2026の成長投資枠900億円は事業投資（BIM・T-Base・研究開発、CN他、M&A）と人的投資を含み、FY2023〜2025の会社集計は580億円（64%、経過按分0.86）。うちM&Aは75億円（13%）にとどまり、2026年4–9月も「投資規律を重視し、継続検討」で子会社取得はない。分母（計画）と分子を同じ会社定義に揃えると、高砂部分の予測（50%未満）は既に不成立で、反証条件（期間終了時70%以上）もFY2026に約50億円の追加で発動する見込みが高い。「実行率約3割」はCF基準の狭義集計（設備＋研究＋子会社取得、28%）に依存した結果であった。M&A枠の低実行（受け皿としての | K-XG-006 |
| V-TAKASAGO-GR-007 | H-HVC-G-002 | mixed | True | FY2013〜FY2025, 2026-04〜09 | TAKASAGO-general-W5 (opus/high) | origin re-validation after counterexample K-XG-010：高砂単体系列に境界変更（グループ内の分社・配置換え）が含まれるかを沿革で点検し、売上減少年と受注残の厚い年の売上/人を、FY2021〜FY2025の単体人員（C-TAKASAGO-GR-005）と2 | 高砂単体ではFY2013〜FY2025に本体からの分社は沿革上確認されず（保守子会社の統合は子会社同士の合併、C-TAKASAGO-G-004）、売上減少年（FY2014・FY2019・FY2020）に人員削減はなく売上/人は低下：予測3と粘着性は支持。FY2025の連結化年も単体は+4.4%（連結+24.4%）で、境界変更を除いた系列で判定すべきというK-XG-010の注意は高砂では結論を変えない。一方、予測2（受注残が厚い局面では売上/人が上昇）はFY2024に不一致：期首カバレッジ約1.0年（過去平均0.78〜1.01年の上端）の下で人員+6.1%・売上+2.1%で売上/人は120.5→ | K-XG-010 |
| V-TAKASAGO-GR-008 | H-XG-03 | contradicts | True | FY2023〜FY2025, 2026-04〜09 | TAKASAGO-general-W5 (opus/high) | origin re-validation after counterexample K-KANEMATSU-GR-001：兼松での反例（M&A案件が受け皿）を受け、高砂部分の予測「現中計は期間終了時に成長投資計画の60%未満」を会社定義のキャピタルアロケーション表（作成者未使用）で判定し、受け皿の定 | 高砂は会社定義で3年累計64%に達しており、累計は減らないため予測「期間終了時60%未満」は既に不成立、反証条件（70%以上）の発動見込みも高い。ただし機構は兼松（M&A案件が受け皿）と異なり、高砂の実行を支えたのは人的投資（210億円）とBIM・T-Base・研究開発（200億円）という費用性・無形の支出で、M&Aは75億円にとどまる。資産パイプライン（開発・再エネ）もM&A案件パイプラインも持たない資産軽量企業でも、成長投資を人材・工程技術と定義すれば計画並みに実行される。「受け皿の有無」は、計画の定義（何を成長投資と数えるか）を統制しない限り検定できない。反例K-TAKASAGO-GR- | K-KANEMATSU-GR-001 |
| V-TAKASAGO-GR-009 | H-HVC-G-001 | mixed | True | FY2023〜FY2026（予想） | TAKASAGO-general-W5 (opus/high) | pending validation（作成者XFER-general-HVC-W2以外の初回検証）：事前登録の4予測を、作成者未使用の2026年度配当予想・業績予想と会社のキャピタルアロケーション表で判定。 | 予測1（FY2026配当性向35〜50%）：予想40.2%で整合（実績未確定）。予測2（純利益が減っても配当総額は前期以上）：純利益予想+6.7%、1株配当115→123円で累進は継続（減益の場合の検定は未実施）。予測3（中計2026投資累計<900億円の50%）：会社定義では3年で580億円（64%）で不成立、CF基準の狭義集計（28%）でのみ成立。予測4（ROE変化への還元寄与±2pt以内）：2026年4–9月は自己株式取得0で整合。還元の方針連動は支持、成長投資実行率の部分は定義依存で不支持。H-TAKASAGO-GR-001へ改訂。 |  |
| V-TAKASAGO-GR-010 | H-XG-01 | inconclusive | True | FY2013〜FY2016, 2026-04〜09 | TAKASAGO-general-W5 (opus/high) | pending validation（作成者XFER-general-CROSS-W4以外の初回検証）：高砂の粗利率系列について、形成に使われた局面（FY2020→FY2023）以外の局面（FY2013→FY2016の緩やかなコスト上昇）と2026年4–9月を点検し、予測の検定可能性を判定。 | 主予測は「次に建築工事費デフレーターが2年連続で年+5%以上上昇する局面」を条件とし、2026-12時点でFY2026のデフレーターは未取得のため検定できない。形成外の局面FY2013→FY2016（デフレーター+3.9%）では、高砂単体粗利率は10.1%→12.8%、総合建設5社の経常利益率も+5〜+7pt（C-GCN-G-008）と同方向で、緩やかなコスト上昇では層間の位相差が生じないことは予測3（コストが落ち着いた局面では同方向）と矛盾しない。2026年4–9月は空調大手で符号が分かれ（高砂−0.7pt連結、三機+4.1pt）、専門工事層の中でも位相がそろわない。判定は未検証（incon |  |
| V-SHIMIZU-GR-006 | H-XG-03 | mixed | True | 中計2024-2026（2026-03末時点） | SHIMIZU-general-W5 (opus/high) | origin re-validation after counterexample K-KANEMATSU-GR-001：兼松で『受け皿』がM&A案件で成立した反例を受け、清水の中計成長投資の実行を、M&A枠（別枠）を含む定義と含まない定義の両方で経過按分（RUN-SHIMIZU-GR-01 [D] | 清水分の予測（期間終了時に計画3,600億円の80%以上）は中間時点で順調：2026年3月末の実績2,350億円（65.3%、経過按分0.98）で、最終年度に530億円以上の実行で達成する。別枠のM&A等897億円を加えると90.2%（経過按分1.35）。清水は不動産開発・再エネという実物資産の受け皿と、日本道路・丸彦渡辺建設・あおみ建設の取得というM&Aの受け皿の両方を持つため、兼松の反例が示す『受け皿の定義をM&Aパイプラインまで広げる』改訂は清水の判定を変えない。他方、仮説の機構（資産軽量企業は実行できない）は兼松で否定されており、受け皿の定義と計画枠（M&A枠を含むか）の統一がCROS | K-KANEMATSU-GR-001 |
| V-EXEO-GR-009 | H-XG-01 | mixed | False | FY2019〜FY2025 | EXEO-general-W5 (opus/high) | EXEO（company_idsに含まれる電気通信工事の上場大手）について、FY2020〜FY2023のコスト急騰局面の利益率経路を、作成者（XFER-general-CROSS-W4）が用いた利益率系列に加え、作成者が使っていない会社自身の減益要因の記述（FY2022有報）で点検。 | EXEOの営業利益率はFY2021 7.12%→FY2022 5.19%（▲1.94pt、2年累計FY2020→22で▲1.2pt）と、コスト急騰期に同年で1pt超低下し、会社は要因に『資材価格の高騰』と『不採算案件の発生』を挙げた。専門工事層は低下しない（−1pt以内）という層構造の予測とは、EXEOでは合わない。k=2の回復（FY2024 6.33%、FY2025 6.60%）は整合的だが、同時期にキャリア投資の回復（NTT3社向け+6.3%・+14.4%）があり識別できない。EXEOは顧客が固定価格の発注者（キャリア）である専門工事層で、価格改定力が逼迫度だけで決まらない境界事例である。 | K-EXEO-GR-001 |
| V-EXEO-GR-010 | H-XG-02 | supports | False | FY2009〜FY2025 | EXEO-general-W5 (opus/high) | EXEO固有の年次点検：本体人員と連結人員の年次対数変化（FY2010〜FY2025）を、M&A年・企業結合の重要性（FY2022・FY2025の注記）と照合。 | 連結+10%以上の年はFY2018（連結+45.7%対数、本体+1.5%）のみで、予測（M&A年の本体±5%以内）と整合。長期でも本体の弾性は小さい（RUN-XG-01でε=0.07）。例外はFY2022で、連結+5.7%・本体▲8.5%（対数）と本体が段差で減ったが、グループ内分社の記載はなく（C-EXEO-GR-009）、H-XG-02の三類型（M&A・内部成長・グループ内分社）のどれに当たるか未確認。仮説の反証条件には触れない。 |  |

## 転用（15）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|
| X-HVC-G-001 | H-TAKASAGO-G-01 | TAKASAGO | SANKI | partially_supported | V-HVC-G-014 | 粗利率の高止まりは三機でも観察（2026年4–9月23.3%）。ただし三機の受注残カバレッジは薄く、受注残水準を条件とする機構は転用できない。三機は連結（非建築設備を含む）で比較。 |
| X-HVC-G-002 | H-TAKASAGO-G-01 | TAKASAGO | SHINRYO | testing | V-HVC-G-004 | 新菱FY2026（2026年9月期）決算が未公表。非上場で中間開示がなく、受注残も未開示のため条件部分（受注残高水準）は検証できない可能性。 |
| X-HVC-G-003 | H-TAKASAGO-G-03 | TAKASAGO | SANKI | refuted | V-HVC-G-003 | 無条件形の反証条件が三機FY2015–2017、FY2019–2022で発動。改訂版H-HVC-G-002（局面依存）で再検証する。 |
| X-HVC-G-004 | H-TAKASAGO-G-03 | TAKASAGO | SHINRYO | testing | V-HVC-G-003 | 総合層の証拠には新菱の単体人員が2025年9月末（2,292名）の1時点しかなく増加率を算出できない。改訂版H-HVC-G-002で人員時系列（社史・採用資料・自社開示）を取得して検証する。M&Aによる人員調達は新菱では未確認。 |
| X-HVC-G-005 | H-SANKI-G-02 | SANKI | TAKASAGO | partially_supported | V-HVC-G-011 | 成長投資枠の低実行（28%）は再現。還元優先は年により逆転（FY2022–2023は投資>還元）。両社の「成長投資」定義差に注意。 |
| X-HVC-G-007 | H-SANKI-G-01 | SANKI | TAKASAGO | supported | V-HVC-G-012 | 設備機器製造の利益寄与は約1.9%（FY2025）。時間遅れ部分は転用していない（三機で不支持）。 |
| X-HVC-G-008 | H-SHINRYO-G-01 | SHINRYO | TAKASAGO | supported | V-HVC-G-013 | FY2025の利益率上昇は粗利主導。2026年4–9月は販管費率上昇（海外子会社連結化）が別要因として現れた。 |
| X-HVC-G-012 | H-TAKASAGO-G-02 | TAKASAGO | SANKI | partially_supported | V-HVC-G-009,V-HVC-G-002 | 三機でも還元が成長投資を上回る（FY2025配当約100億円+自己株式>成長投資66億円）。ただし三機は中計で還元目標（DOE5%以上）を明示しており、高砂の配当性向連動とは機構が異なる。 |
| X-XG-017 | H-HVC-G-008 | HVC | EIC | partially_supported | V-XG-007 | 関電工は同期して上昇、エクシオは小幅（+1.0pt）。 |
| X-XG-018 | H-HVC-G-008 | HVC | GCN | refuted | V-XG-007 | FY2023に総合建設はトラフで逆位相。FY2024〜25は同方向。 |
| X-XG-020 | H-HVC-G-002 | HVC | EIC | partially_supported | V-XG-009 | 関電工は成立、エクシオFY2022は例外（境界変更の疑い）。 |
| X-XG-021 | H-HVC-G-002 | HVC | GCN | partially_supported | V-XG-009 | 大成のみ（n=4）で成立。他4社は年次系列不足。 |
| X-XG-022 | H-HVC-G-009 | HVC | GCN | refuted | V-XG-010 | 清水0.98、大林0.72。 |
| X-XG-023 | H-HVC-G-009 | HVC | TRS | partially_supported | V-XG-010 | 兼松約0.52（計画ペース未満だが3割よりは高い）。 |
| X-TAKASAGO-GR-001 | H-TAKASAGO-GR-001 | TAKASAGO | SANKI | proposed |  | 成長投資実行率の定義依存（会社定義とCF基準の乖離）を三機のPhase3・MTP2027に適用する提案。三機は還元目標をDOEで明示しており、還元規則の部分は機構が異なる。 |

## 反例（13）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-HVC-G-001 | H-TAKASAGO-G-01 | 新日本空調（S-HVC-G-013） | TAKASAGO,SHINRYO | revalidated | TAKASAGO-general-validation,SHINRYO-general-validation | 同じ需給局面・受注残の積み上がり（繰越+14.7%）と「採算・施工体制を考慮した受注」の下でも粗利率が16.7→15.2%に低下した同業がある。受注残の厚さ・需給逼迫は粗利率上昇の十分条件ではなく、高砂・新菱の上昇を「受注残高水準」や業界局面だけで説明する推論への反例。 |
| K-HVC-G-002 | H-TAKASAGO-G-03 | TAKASAGO（FY2019–FY2020） | TAKASAGO | revalidated | TAKASAGO-general-validation | 事前登録の反証条件（人員増加率>完成工事高増加率が2期連続、売上/人低下）が形成期間外のFY2019–FY2020に成立。人員は需要に連動しない。 |
| K-HVC-G-003 | H-TAKASAGO-G-03 | SANKI（FY2015–2017, FY2019–2022） | TAKASAGO,SANKI | revalidated | TAKASAGO-general-validation,SANKI-general-validation | 転用先の三機でも同じ反証条件が複数期間で成立。人員容量制約は常時ではなく局面依存。 |
| K-HVC-G-004 | H-TAKASAGO-G-02 | TAKASAGO（FY2021–FY2023） | TAKASAGO | revalidated | TAKASAGO-general-validation | FY2022・FY2023は設備投資+研究開発費が株主還元を上回り、FY2021は中計前に還元が上回っていた。還元優位への一方向の「移行」は観察されず、ROE上昇への還元の寄与も約9%。 |
| K-XG-002 | H-HVC-G-008 | 総合建設5社 FY2021〜FY2023（RUN-XG-02） | TAKASAGO,SANKI,SHINRYO | revalidated | TAKASAGO-general-validation,SANKI-general-validation,SHINRYO-general-validation | 空調設備の粗利率が上昇し始めたFY2023に、同じ建設需要局面にある総合建設5社の利益率はトラフ（FY2020→FY2023で−0.1〜−8.2pt）にあり、クラスタ平均の標準化変化はGCN−0.8、HVC+0.6と逆符号だった。「業界共通の需給逼迫局面」は建設業全体の採算を同時に押し上げたのではなく、専門工事層に限られ、元請からの価格転嫁（層間の再配分）を含む可能性がある。H-HVC-G-008の「業界」の範囲と、上昇の一部が元請負担の裏側である可能性を検証すること。 |
| K-XG-006 | H-HVC-G-009 | 清水（中計2024-2026）・大林（中計2022の再エネ投資） | TAKASAGO,SANKI | revalidated | TAKASAGO-general-validation,SANKI-general-validation | 受注産業でも、総合建設は成長投資を経過按分0.72〜0.98で実行している。低実行の反復は「受注産業」「上場設備工事」一般ではなく、投資の受け皿（不動産開発・再エネ）を持たない資産軽量企業の条件付きの現象である可能性がある（H-XG-03）。高砂・三機の計画値に含まれるM&A枠と案件パイプラインの有無を確認すること。 |
| K-XG-010 | H-HVC-G-002 | エクシオ FY2022（RUN-XG-03） | TAKASAGO,SANKI,SHINRYO | revalidated | TAKASAGO-general-validation,SANKI-general-validation,SHINRYO-general-validation | エクシオは単体売上−5.1%の年に単体人員を−8.2%（4,194→3,851人）減らした（理由未開示）。グループ内の配置換え・分社があれば本体人員は粘着的でなくなり、反証条件「売上減少年に人員を3%以上削減」が境界変更で満たされうる。人員の粘着性の検定は、グループ内の境界変更を除いた系列（または連結）で行うこと。 |
| K-KANEMATSU-GR-001 | H-XG-03 | KANEMATSU | KANEMATSU,TAKASAGO,SANKI,SHIMIZU,OBAYASHI | revalidated | general-CROSS-validation | 資産軽量の専門商社である兼松で、中計期間2.5年時点の経過按分実行率は0.55だったが、2026年10月に事業子会社がIDAJ等を取得原価約395億円で取得し、3年累計の投資的支出は配分計画約930億円の約82%（DX＋強み分野約600億円比で約128%）に達する見込み。実物資産パイプラインが無くても、M&Aの案件パイプラインが投資の受け皿となりうる。『受け皿の有無』の定義と、経過按分による途中判定の妥当性への反例（FY2026通期CFで確定）。 |
| K-SHINRYO-GR-001 | H-XG-01 | SHINRYO（単体 FY2020→FY2022、RUN-SHINRYO-GR-01） | TAKASAGO,SANKI,KANDENKO,SHINRYO | open | TAKASAGO-general-validation,SANKI-general-validation,KANDENKO-general-validation | 専門工事層の新菱は、建築コスト急騰期（整列デフレーター FY2020→FY2022 +9.7%）に単体粗利率が18.1→15.4%（−2.7pt）と、総合建設並みの採算圧縮を負担した（連結では−0.7pt）。『専門工事層は急騰期に圧縮を負担しない（−1pt以内）』は利益率の範囲（単体/連結）で判定が割れ、層の位置は会社単位ではなく契約単位（元請工事か下請工事か）で決まる可能性がある。高砂（単体）・三機・関電工でも、元請工事の比率と急騰期の単体利益率の変化を確認すること。 |
| K-SANKI-GR-001 | H-HVC-G-002 | SANKI | SANKI,TAKASAGO,SHINRYO | open | TAKASAGO-general-validation,SHINRYO-general-validation,general-CROSS-validation | 三機はFY2021（期首受注残/売上0.73）とFY2022（0.79）に過去平均（FY2011–FY2024で0.69）を上回る受注残を持ち、売上/人は2年連続で低下した（74.6→74.1→72.7百万円）。施工体制の制約はFY2022有報で明示（『施工要員と協力会社工事量を踏まえた事業活動』）、FY2021有報は協力会社技能者減少の一般的リスク記載。FY2025も同条件で単期に低下。H-HVC-G-002の反証条件は『過去平均』と『制約の明示』の操作的定義次第で三機で発動しうる。2社以上の条件のため、高砂・新菱で同じ定義による判定が必要。 |
| K-TAKASAGO-GR-001 | H-HVC-G-009 | TAKASAGO（2026年度第2四半期決算説明資料 スライド24、中計2026キャピタルアロケーション） | TAKASAGO,SANKI | open | SANKI-general-validation,general-CROSS-validation | 高砂の中計2026成長投資枠900億円は人的投資・BIM/T-Base/研究開発・CN事業投資・M&Aを含む会社定義で、FY2023〜2025の会社集計は580億円（64%、経過按分0.86）。CF基準の狭義集計（28%）で導いた「実行率約3割」は分子と分母の定義が不一致だった。M&A部分（75億円）だけは低実行。三機の成長投資計画（Phase3・MTP2027）も同じく定義（人的投資・研究開発を含むか）を揃えて再判定すること。 |
| K-TAKASAGO-GR-002 | H-XG-03 | TAKASAGO（中計2026キャピタルアロケーション） | TAKASAGO,SANKI,KANEMATSU,SHIMIZU,OBAYASHI | open | general-CROSS-validation | 資産パイプラインもM&A案件パイプラインも乏しい資産軽量の専門工事会社（高砂）が、会社定義では成長投資を3年で計画の64%（経過按分0.86）実行していた。実行を支えたのは人的投資210億円とBIM・T-Base・研究開発200億円で、M&Aは75億円。兼松（K-KANEMATSU-GR-001、M&Aが受け皿）とは別機構の反例で、「受け皿の有無」は計画の定義（費用性の人的投資を含むか）を統制しないと検定できない。清水・大林の実行率と定義を揃えて再比較すること。 |
| K-EXEO-GR-001 | H-XG-01 | EXEO（FY2022有価証券報告書 S-EIC-G-020、営業利益率系列 FY2020〜FY2023） | EXEO,KANDENKO | revalidated | general-CROSS-validation | 電気通信工事の上場大手EXEOは、建築コスト急騰期のFY2022に営業利益率が7.12%→5.19%（▲1.94pt）と同年で低下し、会社は要因に資材価格の高騰と不採算案件を挙げた。『専門工事層は逼迫期に約2年で価格を改定し同期間に採算を落とさない』という層構造は、主要顧客が単価・発注量を決める通信キャリアである専門工事会社には当てはまらない可能性がある（キャリア投資抑制が同年に重なり寄与は未分離）。 |
