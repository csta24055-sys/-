# 証拠パック｜SANKI｜general（正本台帳からの自動生成・引用は各レコードIDで行う）

## 法人同定

```json
{
 "status": "verified",
 "legal_name": "三機工業株式会社",
 "legal_name_en": "SANKI ENGINEERING CO., LTD.",
 "corporate_number": null,
 "securities_code": "1961",
 "listed": true,
 "established": "1949-08（旧三機工業の第二会社として設立、創立は1925年とされる）",
 "headquarters": "東京都中央区明石町8-1",
 "boundaries": [
  {
   "period": "1925〜1949",
   "entity": "旧三機工業株式会社",
   "relation": "predecessor",
   "scope_note": "1943年に東洋鋼材が合併し商号変更との二次情報あり（未確認）",
   "source_ids": [
    "S-SANKI-G-001",
    "S-SANKI-G-007"
   ]
  },
  {
   "period": "1949-08〜現在",
   "entity": "三機工業株式会社",
   "relation": "self",
   "scope_note": "連結子会社8社（2026年3月末）。2008年に東和興産を吸収合併、2010年に三機食品設備を吸収合併",
   "source_ids": [
    "S-SANKI-G-001"
   ]
  },
  {
   "period": "FY2010〜FY2025",
   "entity": "三機工業株式会社連結",
   "relation": "self",
   "scope_note": "J-GAAP連結。セグメント：建築設備・機械システム・環境システム・不動産（その他）。2026-05-01に1:3株式分割",
   "source_ids": [
    "S-SANKI-G-001",
    "S-SANKI-G-002",
    "S-SANKI-G-003"
   ]
  }
 ],
 "consolidation_notes": "連結と提出会社（単体）を区別。事業名称は旧『建設設備』から『建築設備』へ、『プラント設備』は機械・環境の総称として使用。三井系との境界：資本関係はなく（最大株主は信託・生保）、人的・歴史的接続のみ。搬送（機械システム）・水処理等（環境システム）は同一法人内の事業部で、別法人の境界ではない。法人番号は未確認。",
 "single_source_fields": [],
 "verification_issues": [],
 "source_ids": [
  "S-SANKI-G-001",
  "S-SANKI-G-002",
  "S-SANKI-G-007",
  "S-SANKI-E-001",
  "S-SANKI-E-002",
  "S-SANKI-E-003",
  "S-SANKI-E-005"
 ]
}
```

## 資料（26）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-017 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-12-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 1961.T (Sanki Engineering Co., Ltd.) | https://query1.finance.yahoo.com/v8/finance/chart/1961.T?range=max&interval=1mo&events=div,split |
| S-HVC-G-005 | securities_report | 三機工業株式会社（EDINET提出） | 2017-06 | FY2016 (2016-04-01〜2017-03-31) | partial |  | 三機工業 有価証券報告書 第93期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100AM49.pdf |
| S-HVC-G-006 | securities_report | 三機工業株式会社（EDINET提出） | 2021-06 | FY2020 (2020-04-01〜2021-03-31) | partial |  | 三機工業 有価証券報告書 第97期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100LKCW.pdf |
| S-HVC-G-007 | securities_report | 三機工業株式会社（EDINET提出） | 2022-06 | FY2021 (2021-04-01〜2022-03-31) | partial |  | 三機工業 有価証券報告書 第98期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100OCLF.pdf |
| S-HVC-G-008 | securities_report | 三機工業株式会社（EDINET提出） | 2023-06 | FY2022 (2022-04-01〜2023-03-31) | partial |  | 三機工業 有価証券報告書 第99期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100R2EJ.pdf |
| S-HVC-G-009 | securities_report | 三機工業株式会社（EDINET提出） | 2024-06 | FY2023 (2023-04-01〜2024-03-31) | partial | S-SANKI-E-001 | 三機工業 有価証券報告書 第100期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100TP39.pdf |
| S-HVC-G-010 | earnings_release | 三機工業株式会社（TDnet） | 2026-11-13 | H1 FY2026 (2026-04-01〜2026-09-30) | full |  | 三機工業 2027年3月期 第2四半期（中間期）決算短信〔日本基準〕(連結) | https://www.release.tdnet.info/inbs/140120261112577106.pdf |
| S-HVC-G-011 | ir_presentation | 三機工業株式会社（TDnet） | 2026-11-13 | H1 FY2026 | partial |  | 三機工業 2026年度第2四半期 決算説明資料 | https://www.release.tdnet.info/inbs/140120261112577167.pdf |
| S-HVC-G-012 | earnings_release | 株式会社大気社（TDnet） | 2026-11-10 | H1 FY2026 (2026-04-01〜2026-09-30) | partial |  | 大気社 2027年3月期第2四半期（中間期）決算短信〔日本基準〕(連結) | https://www.release.tdnet.info/inbs/140120261110570464.pdf |
| S-HVC-G-013 | earnings_release | 新日本空調株式会社（TDnet） | 2026-11-12 | H1 FY2026 | partial |  | 新日本空調 2027年3月期 第2四半期（中間期）決算短信〔日本基準〕（連結） | https://www.release.tdnet.info/inbs/140120261111573175.pdf |
| S-HVC-G-014 | earnings_release | ダイダン株式会社（TDnet） | 2026-11-11 | H1 FY2026 | partial |  | ダイダン 2027年３月期 第２四半期（中間期）決算短信［日本基準］（連結） | https://www.release.tdnet.info/inbs/140120261110572215.pdf |
| S-HVC-G-017 | database | houjin.jp（国税庁法人番号公表データの二次集約） | 2025-12-18 | 2015〜2025（名称変更履歴） | partial |  | 全国法人リスト（houjin.jp）大樹生命保険株式会社 法人番号6010001087220（旧名称：三井生命保険株式会社） | https://houjin.jp/c/6010001087220 |
| S-HVC-G-018 | timely_disclosure | 株式会社朝日工業社（TDnet） | 2026-11-10 | 2026-11 | full |  | 朝日工業社 2027年３月期第２四半期決算発表の延期および半期報告書の提出期限延長申請の検討に関するお知らせ | https://www.release.tdnet.info/inbs/140120261110571428.pdf |
| S-SANKI-G-001 | securities_report | 三機工業株式会社（EDINET提出） | 2026-06-23 | FY2025 (2025-04-01〜2026-03-31) | partial |  | 有価証券報告書 第102期（三機工業株式会社） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YH3A.pdf |
| S-SANKI-G-002 | securities_report | 三機工業株式会社（EDINET提出） | 2015-06-25 | FY2014 (2014-04-01〜2015-03-31) | partial | S-SANKI-E-002 | 有価証券報告書 第91期（三機工業株式会社） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S1005613.pdf |
| S-SANKI-G-003 | securities_report | 三機工業株式会社（EDINET提出） | 2020-06-25 | FY2019 (2019-04-01〜2020-03-31) | partial |  | 有価証券報告書 第96期（三機工業株式会社） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100IS9R.pdf |
| S-SANKI-G-004 | government | 国土交通省 | 2015-11-04 | 2015-10〜2015-12 | full |  | 北陸新幹線融雪・消雪基地機械設備工事の入札参加業者らに対する排除措置命令等に伴う指名停止について（国土交通省） | https://www.mlit.go.jp/common/001108277.pdf |
| S-SANKI-G-005 | diet_record | 国立国会図書館 | 2026-12-06 | 1949〜2006（発言日） | partial |  | 国会会議録検索システム API 検索結果（キーワード「三機工業」16件） | https://kokkai.ndl.go.jp/api/speech?any=%E4%B8%89%E6%A9%9F%E5%B7%A5%E6%A5%AD&maximumRecords=10&recordPacking=json |
| S-SANKI-G-006 | other | 国立情報学研究所 CiNii Research | 2026-12-06 | 1925〜2025（社史対象） | metadata_only |  | CiNii Research 検索「三機工業 年史」（三機工業三十五年史 1960／七十年史 1995／百年史 2025 の書誌） | https://cir.nii.ac.jp/opensearch/all?q=%E4%B8%89%E6%A9%9F%E5%B7%A5%E6%A5%AD+%E5%B9%B4%E5%8F%B2&format=json&count=8 |
| S-SANKI-G-007 | corporate_history | the-shashi.com（個人運営の社史解説サイト） | 2026-10-23 | 1925〜1943 | partial | S-SANKI-E-005 | 三機工業 第1章 1925年〜1943年 三井物産機械部を母体とした従業員12名での創立（三機工業三十五年史等を典拠とする二次解説） | https://the-shashi.com/tse/1961/chapter-1/ |
| S-SANKI-G-008 | recruitment | 三機工業株式会社 | 2026 | 2026時点 | full |  | 三機工業 採用サイト 研修制度 | https://www.sanki.co.jp/recruit/environment/education/ |
| S-SANKI-G-009 | recruitment | 三機工業株式会社 | 2026 | 2025年度〜2026年3月 | partial |  | 三機工業 採用サイト 数字でみる三機 | https://www.sanki.co.jp/recruit/environment/data/ |
| S-SANKI-G-010 | recruitment | 三機工業株式会社 | 2026 | 2026時点 | partial |  | 三機工業 採用サイト トップ（事業別職種案内） | https://www.sanki.co.jp/recruit/ |
| S-SANKI-G-011 | company_web | 三機工業株式会社 | 2026 | 2026時点 | metadata_only |  | 三機工業 IRライブラリ（ページ目次のみ確認） | https://www.sanki.co.jp/ir/library/ |
| S-SANKI-G-012 | government | 公正取引委員会 | 2015-10-09 | 2015-10 | not_retrieved |  | 公正取引委員会 報道発表 2015-10-09 北陸新幹線消融雪設備工事の排除措置命令（取得不能） | https://www.jftc.go.jp/houdou/pressrelease/h27/oct/151009_1.html |
| S-XG-004 | public_agency_registry | 国税庁 長官官房企画課 法人番号管理室 | 2025-12-17 | 2015-10-05（番号指定）〜2025-12-15 | full |  | 国税庁法人番号公表サイト 大樹生命保険株式会社（法人番号6010001087220）変更履歴情報 | https://www.houjin-bangou.nta.go.jp/henkorireki-johoto.html?selHouzinNo=6010001087220 |

## 査読記録の範囲と限界（25）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-SANKI-G-001 | S-SANKI-G-001 | partial | 158頁中、リスク各論・財務諸表注記・監査報告・株主総会関連等は精読していない。有報は自社作成であり自己評価的記述に偏る。 |
| R-SANKI-G-002 | S-SANKI-G-002 | partial | 100頁中、リスク・財務諸表注記等は未精読。第89期（2013/3）赤字の原因説明は本書に無く未確認。 |
| R-SANKI-G-003 | S-SANKI-G-003 | partial | それ以外の章は未読。 |
| R-SANKI-G-004 | S-SANKI-G-004 | full | 課徴金額・合意の詳細（命令本文）は本資料に無い。 |
| R-SANKI-G-005 | S-SANKI-G-005 | partial | 残り6件と発言全文は未読。文脈の一部（1999年環境関連の16社列挙）は前後未確認。 |
| R-SANKI-G-006 | S-SANKI-G-006 | metadata | 本文は未入手・未読。 |
| R-SANKI-G-007 | S-SANKI-G-007 | partial | 個人運営サイトであり、一次の三機工業三十五年史（1960）を直接読んでいない。「筆者考察」部分は証拠として使わない。 |
| R-SANKI-G-008 | S-SANKI-G-008 | full | 社員紹介・社員の声ページは未取得（非役員の個人情報は記録しない方針）。 |
| R-SANKI-G-009 | S-SANKI-G-009 | partial | 数値データは抽出できず、有報側の数値を採用。 |
| R-SANKI-G-010 | S-SANKI-G-010 | partial | 配属・ローテーションの詳細は未確認。 |
| R-SANKI-G-011 | S-SANKI-G-011 | metadata | 統合報告書・決算説明資料本体は未取得。 |
| R-SANKI-G-012 | S-SANKI-G-012 | metadata | 内容は読んでいない。S4の記述（排除措置命令日）で代替。 |
| R-HVC-G-005 | S-HVC-G-005 | partial | pdftotext抽出。図表画像内の数値は未確認。数値は表の行を目視照合したもののみ使用 |
| R-HVC-G-006 | S-HVC-G-006 | partial | pdftotext抽出。図表画像内の数値は未確認。数値は表の行を目視照合したもののみ使用 |
| R-HVC-G-007 | S-HVC-G-007 | partial | pdftotext抽出。図表画像内の数値は未確認。数値は表の行を目視照合したもののみ使用 |
| R-HVC-G-008 | S-HVC-G-008 | partial | pdftotext抽出。図表画像内の数値は未確認。数値は表の行を目視照合したもののみ使用 |
| R-HVC-G-009 | S-HVC-G-009 | partial | pdftotext抽出。図表画像内の数値は未確認。数値は表の行を目視照合したもののみ使用 |
| R-HVC-G-010 | S-HVC-G-010 | partial | pdftotext抽出。図表画像内の数値は未確認。数値は表の行を目視照合したもののみ使用 |
| R-HVC-G-011 | S-HVC-G-011 | partial | pdftotext抽出。図表画像内の数値は未確認。数値は表の行を目視照合したもののみ使用 |
| R-HVC-G-012 | S-HVC-G-012 | partial | pdftotext抽出。図表画像内の数値は未確認。数値は表の行を目視照合したもののみ使用 |
| R-HVC-G-013 | S-HVC-G-013 | partial | pdftotext抽出。図表画像内の数値は未確認。数値は表の行を目視照合したもののみ使用 |
| R-HVC-G-014 | S-HVC-G-014 | partial | pdftotext抽出。図表画像内の数値は未確認。数値は表の行を目視照合したもののみ使用 |
| R-HVC-G-016 | S-HVC-G-018 | full | pdftotext抽出。図表画像内の数値は未確認。数値は表の行を目視照合したもののみ使用 |
| R-XG-004 | S-XG-004 | full | 名称変更の事実のみで、資本関係（日本生命グループ入り）は記載されない |
| R-XG-005 | S-HVC-G-017 | partial | houjin.jpは国税庁データの二次集約で独自データを含む。日本生命グループ入りの経緯・資本関係は本資料に記載が無く未確認のまま。ページ下部の決算・評判欄は読んでいない |

## 主張（70）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-SANKI-G-001 | fact | 1925 | history,supplement | 1925年4月に三井物産機械部を母体として従業員12名・資本金50万円で創立されたとする二次解説がある（高田商会倒産を契機、大谷工務所の営業経歴を借用）。 | S-SANKI-G-007@第1章 本文(support) | 一次社史（三機工業三十五年史1960）の直接確認なし。 |
| C-SANKI-G-002 | fact | 1949 | history | 1949年8月、企業再建整備法に基づき旧三機工業株式会社の第二会社として現・三機工業が設立された。 | S-SANKI-G-001@p.4 【沿革】(support); S-SANKI-G-007@第1章・第2章案内（二次）(context) | 旧会社の解散経緯の詳細は未確認。 |
| C-SANKI-G-003 | fact | 1950-2022 | history,market | 1950年東証上場、1957年大証、1961年名証に上場。2010年8月に大証・名証の上場を廃止、2022年4月に東証プライムへ移行した。 | S-SANKI-G-001@p.4 【沿革】(support) |  |
| C-SANKI-G-004 | fact | 1960-1973 | history,business | 1960年に鋼管部門を富士三機鋼管へ、1973年に窓枠部門を三井軽金属加工へ営業譲渡し、設備工事・機械・環境へ事業を絞った（軌跡）。 | S-SANKI-G-001@p.4 【沿革】(support) | 譲渡理由・対価は有報沿革に記載なし。 |
| C-SANKI-G-005 | fact | 1980-2026 | history,business,governance | 1980年に建築設備・機械システム・環境システムごとに「センター」系施工子会社を設立し、2008年に建築設備系は三機テクノサポートへ統合された（現在も子会社が提出会社受注工事の一部を施工）。 | S-SANKI-G-001@p.4 沿革、p.6 関係会社の状況(support) |  |
| C-SANKI-G-006 | fact | 2006 | history,technology | 2006年9月にオーストリアの散気装置メーカーAQUACONSULTの経営権を取得し環境システム子会社化した（現在も連結子会社、施工用材料の一部を製造）。 | S-SANKI-G-001@p.4 沿革、p.6(support) | 取得額は未確認。 |
| C-SANKI-G-007 | fact | 2018-2019 | history,technology,young | 2018年10月に総合研修・研究施設「三機テクノセンター」、2019年9月に機械システム主力工場「大和プロダクトセンター」を神奈川県大和市に稼働させた。 | S-SANKI-G-001@p.4 沿革(support) |  |
| C-SANKI-G-008 | fact | 2025 | history,business | 2025年4月に創立100周年を迎え、2025年8月に三機グリーンテックが邦英商興の全株式を取得した。 | S-SANKI-G-001@p.4 沿革(support) | 邦英商興の事業内容は未確認。 |
| C-SANKI-G-009 | fact | FY2012 | history,finance | 第89期（2013年3月期）の連結当期純損失は4,992百万円（1株当たり△71.04円）で、前後の黒字期と対照的であった。 | S-SANKI-G-002@【主要な経営指標等の推移】(support) | 赤字の原因はFY2014有報には記載がなく未確認。 |
| C-SANKI-G-010 | fact | 2015 | external,history,governance | 2015年10月9日に公取委から排除措置命令を受けた北陸新幹線融雪・消雪基地機械設備工事の件で、国交省は三機工業を2015-11-04〜12-17（1.5ヶ月）指名停止とした。三機工業は課徴金減免制度対象者として公表されており期間は2分の1とされた。 | S-SANKI-G-004@1・3・4項、運用基準(support) | 課徴金額・刑事手続の有無は本資料で未確認。公取委原文は取得不能(S12)。 |
| C-SANKI-G-011 | fact | FY2014 | external,governance | FY2014有報は北陸新幹線設備工事の入札に関する独占禁止法違反行為につき公取委の調査が継続中と記載している。 | S-SANKI-G-002@【経営成績】末尾(support) |  |
| C-SANKI-G-012 | fact | 2006 | external,supplement,governance | 2006年2月、防衛施設庁発注の空調工事談合（自衛隊中央病院・市ヶ谷庁舎）で大気社・新菱冷熱工業・三機工業の社員が略式起訴され、防衛庁は指名停止を行った。 | S-SANKI-G-005@2006-02-03参院外交防衛委、2006-02-27衆院安保委、2006-03-02衆院予算委(support) | 発言は国会答弁の抜粋。処分の詳細は未確認。 |
| C-SANKI-G-013 | inference | 2006-2015 | external,culture,supplement | 2006年と2014〜15年の二度、空調・設備工事の入札不正（談合）事案に三機工業が関与しており、業界構造（受注調整が起こりやすい少数寡占的な官公庁工事市場）が背景にある可能性がある。 | S-SANKI-G-005@2006年答弁(support); S-SANKI-G-004@指名停止事実概要(support) | 二事案のみ。因果の検証なし。仮説段階。 |
| C-SANKI-G-014 | fact | FY2025 | business | 2026年3月末の事業は建築設備・機械システム・環境システム・不動産の4報告セグメントで、連結子会社は8社である。 | S-SANKI-G-001@p.5 事業の内容(support) |  |
| C-SANKI-G-015 | fact | FY2024 | business | FY2024の建築設備の顧客契約収益内訳は、産業空調91,264、ビル空調衛生73,782、電気30,553、ファシリティシステム13,381（百万円）で、産業空調がビル空調衛生より大きい。 | S-SANKI-G-001@p.115 収益認識関係（前連結会計年度）(support) | FY2025の内訳は未抽出。 |
| C-SANKI-G-016 | fact | FY2025 | business,finance | FY2025のセグメント利益は建築設備28,054（前年比+36.5%）、機械システム△918、環境システム1,146、不動産837（百万円）で、連結利益は建築設備にほぼ依存している。 | S-SANKI-G-001@p.28 主要セグメント別経営成績(support) | セグメント利益の定義（営業利益ベース）の詳細は未確認。 |
| C-SANKI-G-017 | fact | FY2024-2025 | business,finance,technology | 機械システム事業はFY2024△614、FY2025△918百万円のセグメント損失で、二次電池製造施設の物流設備がBEV投資の不透明化により厳しい受注環境と有報は説明している。 | S-SANKI-G-001@p.28、p.10(support) | 損失の継続年数（FY2023以前）は未確認。 |
| C-SANKI-G-018 | fact | FY2025 | business,external | 環境システム事業は官公庁発注の上下水道・廃棄物処理施設が中心で、FY2025受注高は22,024百万円（前期比△34.1%）、DBO案件が増え提案力強化が課題とされている。 | S-SANKI-G-001@p.10、p.28(support) |  |
| C-SANKI-G-019 | fact | FY2025 | business,external | 建築設備は大都市再開発・データセンター・半導体・研究施設向けの民間投資が活発で、連結次期繰越受注高は250,794百万円（前期比+19.0%）である。一方で労務費・資機材高騰と技術者不足、大型工事の工期遅延リスクを課題とする。 | S-SANKI-G-001@p.9、p.27(support) |  |
| C-SANKI-G-020 | fact | FY2025 | finance,business | FY2025の連結売上総利益率は22.0%（前年18.8%）、営業利益率は11.0%（前年8.6%）で、売上は+0.6%に対し営業利益は+27.9%であり、増益は主に利益率改善による。 | S-SANKI-G-001@p.27 経営成績表(support) |  |
| C-SANKI-G-021 | fact | FY2014 | business,finance | FY2014のセグメント経常利益は建築設備2,943、機械システム105、環境システム24、不動産207百万円で、当時も建築設備が大宗を占めていた。 | S-SANKI-G-002@【経営成績】セグメント(support) | FY2025とは損益指標の定義が異なる（経常利益 vs セグメント利益）。 |
| C-SANKI-G-022 | fact | FY2021-2025 | finance | 連結売上高はFY2021の193,189からFY2025の254,674百万円へ、経常利益は9,817から29,287百万円へ、純利益は6,489から23,688百万円へ推移した（FY2022の経常6,247が谷）。 | S-SANKI-G-001@p.2 連結5期推移(support) |  |
| C-SANKI-G-023 | fact | FY2010-2019 | finance,history | FY2010〜FY2014の連結経常利益は2,268〜4,239百万円、純利益はFY2012に赤字、ROEは△6.4〜3.0%と低収益期で、FY2015〜FY2019は経常6,880〜11,224百万円、ROE4.5〜10.3%であった。 | S-SANKI-G-002@p.2 連結5期推移(support); S-SANKI-G-003@p.2 連結5期推移(support) | FY2012（2013/3）とFY2013の決算期ラベルは有報の「第89期・第90期」表記に従う。 |
| C-SANKI-G-024 | fact | FY2025 | finance | FY2025の営業CFは13,167百万円で純利益23,688百万円を下回り、財務CFは△16,068百万円（配当・自己株取得等）、期末現金39,784百万円であった。 | S-SANKI-G-001@p.2 CF(support) | 運転資本の内訳は未確認。 |
| C-SANKI-G-025 | fact | FY2014/FY2025 | finance,technology | 設備投資は連結でFY2014の395百万円からFY2025の2,367百万円へ増加したが、主因は三機テクノセンターの改修・更新であり、研究開発費はFY2014の1,014百万円からFY2025の1,978百万円へ増加した。 | S-SANKI-G-002@【設備投資等の概要】【研究開発活動】(support); S-SANKI-G-001@p.37, 設備投資等の概要(support) | 算定範囲の変更（無形固定資産含む等）の影響は未確認。 |
| C-SANKI-G-026 | fact | FY2025 | finance,market | 中期経営計画2027（FY2025〜27）は27年度売上3,000億円・営業利益300億円、期間ROE16%以上、成長投資500億円程度、DOE5%以上、自己株式1,200万株程度（分割後）を掲げ、FY2025実績はROE18.6%、成長投資66億円、DOE8.8%、自己株式287万株（計画の24%）であった。 | S-SANKI-G-001@p.8, p.34(support) | 成長投資の定義（M&A、人的投資等）の詳細は未確認。 |
| C-SANKI-G-027 | fact | FY2025 | finance,market | FY2025の年間配当は195円（中間82.5円＋期末112.5円、分割前株式数基準）で配当性向43.6%、配当総額は中間4,268＋期末5,728百万円。1株当たり利益は2026-05-01の3分割後基準で148.99円と基準が混在する。 | S-SANKI-G-001@p.3, 【配当政策】(support) | 基準の混在に注意。 |
| C-SANKI-G-028 | fact | FY2025 | market,finance | FY2025末の有報は時価総額が3,000億円超（1年で約2倍）、PBR約3倍、株主資本コストの認識を従来の7〜8%から8〜9%へ引き上げたと述べる。 | S-SANKI-G-001@p.10(support) | 自己申告。 |
| C-SANKI-G-029 | fact | 2026-03-31 | market,governance | 2026年3月末の大株主は日本マスタートラスト信託口10.84%、明治安田生命9.90%、三機共栄会6.02%、大樹生命5.70%、日本生命4.23%、従業員持株会2.91%など。 | S-SANKI-G-001@【大株主の状況】(support) | 三機共栄会の性格（取引先持株会等）は未確認。 |
| C-SANKI-G-030 | fact | 2015-03-31 | market,governance | 2015年3月末の筆頭株主は三井生命保険9.45%、次いで明治安田生命8.55%、日本生命7.01%、三機共栄会4.16%であった。 | S-SANKI-G-002@【大株主の状況】(support) | 三井生命は後に大樹生命へ商号変更（2026年の大樹生命と同一系統かは未確認）。 |
| C-SANKI-G-031 | fact | 2026 | market | 2026年5月1日付で普通株式1株を3株に分割した。 | S-SANKI-G-001@p.2 注記(support) |  |
| C-SANKI-G-032 | fact | 2012-2026 | leaders | 社長は梶浦卓一（2012-04〜2015-04）、長谷川勉（2015-04〜2020-04）、石田博一（2020-04〜2026-04）、名古屋和宏（2026-04〜）の順で、三者は会長へ移行した。 | S-SANKI-G-002@【役員の状況】(support); S-SANKI-G-001@p.52 【役員の状況】(support) | 2012年以前の社長は未調査。 |
| C-SANKI-G-033 | fact | 2012-2026 | leaders,senior | 梶浦・長谷川・石田の各社長は入社後、営業本部/営業統括本部/建築設備事業本部の要職と支社長・支店長を経て社長に就いており、建築設備の営業系から経営トップが輩出されている。 | S-SANKI-G-002@【役員の状況】梶浦・長谷川略歴(support); S-SANKI-G-001@p.52 石田略歴(support) | 3名のみ。 |
| C-SANKI-G-034 | fact | 2023-2026 | leaders,governance | 現社長の名古屋和宏は1991年三井物産入社（建機・産業システム、Mitsui Rail Capital等）、2023年4月に三機工業の常任理事（デジタル改革推進副本部長）、2024年4月執行役員、2026年4月に代表取締役社長となった。 | S-SANKI-G-001@p.52 役員一覧(support) | 三井物産出向・転籍の形式、過去社長に外部出身者がいたかは未確認。 |
| C-SANKI-G-035 | inference | 2023-2026 | leaders,governance | 三井物産出身者が3年で社長に就いた人事は、創立来の三井物産との縁（C-SANKI-G-001）と整合する一方、本資料では歴代最初の外部出身社長かは断定できない。 | S-SANKI-G-001@p.52(support); S-SANKI-G-007@第1章(context) | 歴代社長全員の経歴を未調査。 |
| C-SANKI-G-036 | fact | 2016-2026 | leaders,senior,technology | 現専務の飯嶋和明は技術研究所長・R&Dセンター長を経てプラント設備事業本部長（機械システム・環境システム担当）に就いており、研究開発部門からプラント系事業長へ進む経路が存在する。 | S-SANKI-G-001@p.52(support) | 1名のみ。 |
| C-SANKI-G-037 | fact | 2026 | governance | 2026年6月提出時点の取締役は12名（社外5名）で議長は社外取締役、人事報酬諮問委員会は社外取締役のみで構成され、監査役会（5名うち社外3名）を置く監査役設置会社である。 | S-SANKI-G-001@コーポレート・ガバナンス(support) | 実効性は評価していない。 |
| C-SANKI-G-038 | fact | 2015/2026 | governance | 役員17名中女性1名（5.9%、2026年）で、2015年は12名中0名であった。 | S-SANKI-G-001@p.52(support); S-SANKI-G-002@【役員の状況】(support) |  |
| C-SANKI-G-039 | fact | 2014-2026 | governance,market,leaders | 三井系の人材・資本が経営監督に長期的に関与している：2015年に社外取締役の山本幸央（元三井生命社長）が就任中で、同氏は2026年も社外取締役であり、社外監査役の江頭敏明は三井住友海上名誉顧問、社外取締役の柏倉和彦はSMBCファイナンスサービス元会長、2015年筆頭株主は三井生命であった。 | S-SANKI-G-001@p.52-63 社外役員略歴(support); S-SANKI-G-002@【役員の状況】【大株主】(support) | 「三井系」の定義は筆者の整理。系列取引・議決権の実態は未確認。 |
| C-SANKI-G-040 | inference | 2014-2026 | governance | 元三井生命社長が約12年間社外取締役を務める事実は、独立性の形式要件を満たしても資本・取引関係と経営監督者が重なる構造であることを示唆する。 | S-SANKI-G-001@社外役員の独立性記載(support) | 取締役会の独立性判断資料は未精読。 |
| C-SANKI-G-041 | fact | FY2025 | business,governance | 連結子会社の多くは提出会社受注の設備工事の一部を施工する下請的位置づけで、海外子会社は設備工事の一部を提出会社に発注または債務保証を受ける。 | S-SANKI-G-001@p.6 関係会社の状況(support) |  |
| C-SANKI-G-042 | fact | 2026 | young,mid,employment | 新入社員は事務系・技術系とも三機テクノセンターで約1ヶ月の導入研修を受け、建築設備部門配属者はその後約6ヶ月の基礎・実地研修を経て配属先OJTに入る。入社2・4・7・10年目に階層別研修、3・5・8年目に技術研修がある。 | S-SANKI-G-008@研修制度本文(support) | 採用ページの制度記述であり実施実態は未確認。 |
| C-SANKI-G-043 | fact | FY2022-2025 | young,employment | 新卒採用はFY2022〜2025が89・51・91・107名（計画90・100・90・90）、キャリア採用は6・8・14・13名（計画10・28・10・25）で、キャリア採用は計画を下回る年が多い。 | S-SANKI-G-001@p.18 採用(support) | 新卒は翌4月入社者数。 |
| C-SANKI-G-044 | fact | 2020-2023 | employment,young | 自己都合離職率は全体として低位だが20代と女性で相対的に高いと有報が述べ、新卒入社3年後の退職者数は入社年度2020・2021・2022・2023で9・16・8・3名であった。 | S-SANKI-G-001@人的資本 離職者数・離職率表(support) | 分母（入社者数）と表の読み取りは要再確認（2023年度入社は3年未経過の可能性）。 |
| C-SANKI-G-045 | fact | FY2014-2025 | employment,mid | 提出会社の平均年間給与はFY2014の6,921,991円（42.6歳・勤続18.2年）、FY2019の9,136,856円（43.2歳・18.5年）、FY2025の12,280,992円（42.5歳・18.1年、前年比+13.9%）と上昇した。 | S-SANKI-G-002@【従業員の状況】(support); S-SANKI-G-003@【従業員の状況】(support); S-SANKI-G-001@p.76(support) | 賞与・基準外賃金を含む。 |
| C-SANKI-G-046 | fact | 2026 | mid,employment,senior | 2026年4月に給与水準引き上げを含む人事制度改正を実施し、総合職の昇格要件から同一グレード経験年数を撤廃した。管理職平均年齢は課長46.8歳・部長52.7歳・統括部長55.6歳で目標（45.8/50.2/53.5歳）に届いていない。 | S-SANKI-G-001@p.9, p.19(support) |  |
| C-SANKI-G-047 | fact | 2026 | senior,employment | 技術継承として全店から専任する技術エキスパートによる現場OJT（着工検討会・施工監査）を実施し、定年後再雇用者が多く勤続50周年の者もいると採用ページは述べる。 | S-SANKI-G-008@技術継承への取り組み(support); S-SANKI-G-009@平均在籍年数の説明(support) | 広報的記述。数値未確認。 |
| C-SANKI-G-048 | fact | FY2025 | employment | 連結従業員は2026年3月末2,705名（臨時399名）、うち建築設備1,844、環境368、機械212で、MIRAI 2030では2027年度末2,900名を目標とする。提出会社は2,128名、労働組合員1,464名（2015年は1,213名）。 | S-SANKI-G-001@p.2, p.18, p.76(support); S-SANKI-G-002@【従業員の状況】(support) |  |
| C-SANKI-G-049 | fact | FY2025 | employment,culture | 提出会社の女性従業員比率は15.6%（目標16.4%）、女性管理職比率2.3%（目標3.0%）、男性育休取得率122.0%、男女賃金差は全労働者で60.4%であり、同一グレード内の賃金格差はないと注記している。 | S-SANKI-G-001@人的資本 指標表 p.19, p.76-77(support) | 賃金差は管理職比率差が主因と自社が説明。 |
| C-SANKI-G-050 | fact | FY2025 | employment,senior,young | 人財開発・育成投資は2025年度232百万円（1人約100千円）で、業務上必要な資格数は3,297件（目標3,575件、2028年3月）。 | S-SANKI-G-001@p.18(support) |  |
| C-SANKI-G-051 | fact | FY2025 | culture | 経営理念「三機スタンダード」を掲げ、長時間労働削減の「スマイル・プロジェクト」をPhase2（業務プロセス見直し・自動化）へ移行し、健康経営優良法人に4年連続認定、労働安全衛生マネジメントシステム（OHSMS）を2001年に導入した。 | S-SANKI-G-001@p.7, p.9(support); S-SANKI-G-008@安全衛生教育(support) |  |
| C-SANKI-G-052 | fact | FY2025 | technology | FY2025の研究開発費は1,978百万円で、自社3施設のZEB化改修、低高温環境風洞（R448A直膨からCO2へ、2027年度構築目標）、棚レス自動倉庫、2D図面から3Dモデルを生成するS-TRANDIMなどを実施・開発している。 | S-SANKI-G-001@p.37(support) | 特許・共同研究先は未調査。 |
| C-SANKI-G-053 | fact | FY2025 | external,culture | 有報は経営環境として脱炭素・少子高齢化・AI進展を挙げ、「省エネルギー・創エネルギー事業」「自動化・省人化事業」と働き方改革を重点とし、環境省30by30、CDP気候変動Aリスト4年連続、水循環ACTIVE企業認証を取得したと述べる。 | S-SANKI-G-001@p.9(support) | 自己申告。 |
| C-SANKI-G-054 | fact | 2026 | supplement,history | 三機工業の社史として『三十五年史』（1960）『七十年史 1925-1994』（1995）『百年史 1925-2025』（2025）の書誌がCiNiiで確認できる。 | S-SANKI-G-006@検索結果(support) | 本文未入手。 |
| C-SANKI-G-055 | fact | 1949-1999 | supplement,external,history | 国会会議録には1954〜1955年の足場鋼管・サッシ関連、1982年の自治体入札落札、1998-99年の環境（廃棄物処理設備）メーカー列挙の文脈で三機工業が言及されている。 | S-SANKI-G-005@API結果各件(support) | 各発言の前後文脈は未精読。 |
| C-SANKI-G-056 | inference | FY2025 | finance,market | MTP2027は成長投資500億円程度・自己株式1,200万株を掲げるが、初年度実績は成長投資66億円（約13%）、自己株式は計画の24%にとどまり、配当は前年比で大幅増配（DOE8.8%）と株主還元を優先した。 | S-SANKI-G-001@p.34(support) | 3年計画の初年度のみで進捗の遅れとは断定できない。 |
| C-SANKI-G-057 | inference | FY2025 | finance,business | FY2025の増益は建築設備の利益率改善（セグメント利益+7,505百万円）が連結営業利益増加（+6,098百万円）を上回っており、機械システムと環境システムが利益を押し下げた構造である。 | S-SANKI-G-001@p.27-28(support) | セグメント利益の合計と営業利益の調整額は未確認。 |
| C-SANKI-G-058 | inference | FY2025 | business,finance | 建築設備は大型工事の長期工程のため、受注の増加（FY2025受注+20.1%）が売上・利益に反映されるまで時間遅れがあり、FY2025の売上が+0.6%にとどまる一方で繰越受注は+19.0%となった。 | S-SANKI-G-001@p.27-28(support) | 工期分布の公表資料は未確認。 |
| C-SANKI-G-059 | fact | 2000-2026 | market | 1961.Tの月次株価（分割調整・配当除き）は2000-12の173円から2026-12-04の2,634円へ上昇し、年率約11.1%、2005-12〜2012-08の最大下落は△66.1%であった（共通市場データ）。 | S-CORE-017@evidence/model_runs/RUN-CORE-MARKET-001/summary.csv(support) | Yahoo Finance二次データ。S-CORE-017/M-CORE-065〜068を参照。 |
| C-HVC-G-004 | fact | H1 FY2026 | margin,segment,out_of_sample | 三機工業の2026年4〜9月期連結は売上116,915百万円（+14.7%）、売上総利益27,282百万円（率23.3%、前年同期19.2%）、営業利益12,803百万円、期末繰越受注280,673百万円（+8.9%）。建築設備セグメント利益13,904百万円に対し機械システム△575、環境システム△1,139百万円。 | S-HVC-G-010@経営成績表・主要セグメント別経営成績(support); S-HVC-G-011@p.8 プラント設備・不動産(support) | 中間期 |
| C-HVC-G-005 | inference | FY2013〜FY2025 | margin,model_run | 三機連結の売上総利益率はFY2013 10.7%→FY2019 15.5%→FY2022 14.2%→FY2025 22.0%。期首繰越/売上はFY2019〜FY2025に0.72〜0.85年とほぼ一定で、FY2023→FY2025の+6.4ptは受注残の厚さの変化では説明できない（RUN-HVC-G-01）。 | S-SANKI-G-002@連結損益計算書(support); S-HVC-G-005@連結損益計算書(support); S-SANKI-G-003@MD&A表(support); S-HVC-G-006@MD&A表(support); S-HVC-G-008@MD&A表(support); S-HVC-G-009@MD&A表(support); S-SANKI-G-001@p.27(support) | 連結（非建築設備を含む）。FY2017粗利未抽出 |
| C-HVC-G-008 | inference | FY2010〜FY2025 | lag,segment,model_run | 三機連結の売上成長率と受注成長率の相関は同年r=0.54（FY2012–2020, n=9）に対し、1年ラグr=0.08、2年ラグr=−0.09で、経常利益成長との1年ラグ相関もr=0.26（n=14）。年次・連結では「受注増が1〜2年遅れて売上・利益に表れる」関係は検出されない。機械+環境のセグメント利益比率はFY2014〜FY2025で−4.6〜+7.5%、不動産は2.7〜12.1%（RUN-HVC-G-02）。 | S-SANKI-G-002@連結経営指標等(support); S-HVC-G-005@連結経営指標等・セグメント情報(support); S-SANKI-G-003@連結経営指標等・セグメント情報(support); S-HVC-G-006@セグメント情報(support); S-HVC-G-007@セグメント情報(support); S-HVC-G-008@セグメント情報(support); S-HVC-G-009@セグメント情報(support); S-SANKI-G-001@p.28(support) | 年次・小標本・連結受注は非建築設備を含む。セグメント利益の定義が経常→営業に変化 |
| C-HVC-G-009 | fact | FY2014〜H1 FY2026 | segment,governance | 機械システム事業のセグメント損益はFY2014 +105、FY2015 +275、FY2016 △138、FY2018 +238、FY2019 +320の後、FY2020 △393、FY2021 △193、FY2022 △1,055、FY2023 △946、FY2024 △614、FY2025 △918、2026年4〜9月 △575百万円と6期連続赤字で、この間（内部昇進の社長下）に撤退・売却等の再編は開示されていない。 | S-HVC-G-005@セグメント情報(support); S-SANKI-G-003@セグメント情報(support); S-HVC-G-006@セグメント情報(support); S-HVC-G-007@セグメント情報(support); S-HVC-G-008@セグメント情報(support); S-HVC-G-009@セグメント情報(support); S-SANKI-G-001@p.28(support); S-HVC-G-011@p.8(support) | FY2017は未抽出。再編「非開示」は有報・説明資料の範囲での不在確認 |
| C-HVC-G-010 | fact | 2026-11 | segment,strategy | 2026年度第2四半期決算説明資料（2026-11-13）は、機械システム事業の制御・加工技術を施工支援ロボット開発・施工DXに活かす「建築設備×機械システムのシナジー」を事例として示しており、同事業の撤退・売却の方針は示していない。 | S-HVC-G-011@p.22 施工体制強化に向けた取り組み事例(support) | 経営の意図は推定しない。今後の再編可能性を否定するものではない |
| C-HVC-G-011 | fact | 2015〜2026 | ownership,mitsui | 2026年3月31日現在の大株主は日本マスタートラスト信託銀行（信託口）10.84%、明治安田生命9.90%、三機共栄会6.02%、大樹生命保険5.70%、日本生命4.23%等で、上位に三井物産は含まれない。2015年3月末の筆頭株主は三井生命保険9.45%であった（C-SANKI-G-030）。 | S-SANKI-G-001@【大株主の状況】(support); S-SANKI-G-002@【大株主の状況】(support) | 信託口の実質株主は不明 |
| C-HVC-G-012 | fact | 2019-04-01 | ownership,mitsui | 大樹生命保険株式会社（法人番号6010001087220）は2019年4月1日に三井生命保険株式会社から名称・商号を変更した法人である。 | S-HVC-G-017@名称変更履歴(support) | 日本生命グループ入りの経緯は本資料で未確認（検索要約のみ） |
| C-HVC-G-013 | fact | FY2021〜FY2023 | capital_allocation,out_of_sample | 前中期経営計画Phase3の目標（成長投資200億円程度、自己株式500万株程度、配当性向50%以上）に対し、計画期間累計の実績は成長投資59億円、自己株式292万株（58%）、配当性向はFY2022 87.4%・FY2023 51.3%で、還元目標は達成・超過し成長投資は約30%にとどまった。 | S-HVC-G-009@Phase3期間中の目標と結果(support); S-HVC-G-008@Phase3期間中の目標と結果（2022年度）(support); S-HVC-G-007@中期経営計画目標表(support) | 成長投資の定義（人的投資・IT投資・省エネ設備投資を含む）は自社定義 |
| C-HVC-G-014 | fact | H1 FY2026 | capital_allocation | 2026年4〜9月期に三機はマレーシアの電気・通信設備工事会社ES Matrix社株式を成長投資として取得（持分法適用関連会社化）し、投資CF△4,916百万円、配当支払△6,792百万円。450万株（100億円）上限の自己株式取得を実施中で10月末までに約92万株取得、8月に450万株を消却、通期配当85円（DOE10.3%）を予定。 | S-HVC-G-011@p.11 CF、p.14 株主還元(support) | 投資CFにはES Matrix以外も含む |
| C-HVC-G-020 | inference | FY2010〜FY2025 | capacity,model_run | 三機連結ではFY2015〜FY2017とFY2019〜FY2022に、従業員増加率が売上増加率を上回り売上/従業員が低下する年が連続した（例：FY2020 売上−8.5%・人員+1.9%、FY2021 +1.6%・+2.3%、FY2022 −1.2%・+0.8%）。人員増加率は平均1.1%（標準偏差1.5pt）。 | S-SANKI-G-002@連結経営指標等(support); S-HVC-G-005@連結経営指標等(support); S-SANKI-G-003@連結経営指標等(support); S-HVC-G-006@連結経営指標等(support); S-HVC-G-008@連結経営指標等(support); S-SANKI-G-001@連結経営指標等(support) | 連結人員。外注を含まない |
| C-XG-011 | fact | 2019-04-01 | SANKI,shareholder | 国税庁法人番号公表サイトによれば、法人番号6010001087220の大樹生命保険株式会社は平成31年（2019年）4月1日に商号を三井生命保険株式会社から変更した。 | S-XG-004@変更履歴情報 No.2(support); S-HVC-G-017@登記の変更履歴欄(support) | 資本関係（日本生命グループ入り）は確認できない。 |

## 数値（159）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-065 | share_price_first_available_monthly_close | 2000-12-31 | 173.0 | JPY | listed share (ticker 1961.T) | S-CORE-017@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-066 | share_price_latest_monthly_close | 2026-12-04 | 2634.0 | JPY | listed share (ticker 1961.T) | S-CORE-017@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-067 | share_price_max_drawdown_monthly | 2005-12-31→2012-08-31 | -0.6605 | ratio | listed share (ticker 1961.T) | S-CORE-017@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-068 | share_price_cagr_ex_dividend | 2000-12-31〜2026-12-04 | 0.1107 | ratio/yr | listed share (ticker 1961.T) | S-CORE-017@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-SANKI-G-001 | net_sales | FY2021 (2021-04-01〜2022-03-31) | 193189 | 百万円 | 連結 | S-SANKI-G-001@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-002 | ordinary_profit | FY2021 (2021-04-01〜2022-03-31) | 9817 | 百万円 | 連結 | S-SANKI-G-001@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-003 | profit_attributable_to_owners | FY2021 (2021-04-01〜2022-03-31) | 6489 | 百万円 | 連結 | S-SANKI-G-001@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-004 | orders_received | FY2021 (2021-04-01〜2022-03-31) | 202250 | 百万円 | 連結 | S-SANKI-G-001@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-005 | net_sales | FY2022 (2022-04-01〜2023-03-31) | 190865 | 百万円 | 連結 | S-SANKI-G-001@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-006 | ordinary_profit | FY2022 (2022-04-01〜2023-03-31) | 6247 | 百万円 | 連結 | S-SANKI-G-001@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-007 | profit_attributable_to_owners | FY2022 (2022-04-01〜2023-03-31) | 4750 | 百万円 | 連結 | S-SANKI-G-001@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-008 | orders_received | FY2022 (2022-04-01〜2023-03-31) | 228554 | 百万円 | 連結 | S-SANKI-G-001@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-009 | net_sales | FY2023 (2023-04-01〜2024-03-31) | 221920 | 百万円 | 連結 | S-SANKI-G-001@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-010 | ordinary_profit | FY2023 (2023-04-01〜2024-03-31) | 12750 | 百万円 | 連結 | S-SANKI-G-001@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-011 | profit_attributable_to_owners | FY2023 (2023-04-01〜2024-03-31) | 8951 | 百万円 | 連結 | S-SANKI-G-001@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-012 | orders_received | FY2023 (2023-04-01〜2024-03-31) | 232396 | 百万円 | 連結 | S-SANKI-G-001@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-013 | net_sales | FY2024 (2024-04-01〜2025-03-31) | 253136 | 百万円 | 連結 | S-SANKI-G-001@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-014 | ordinary_profit | FY2024 (2024-04-01〜2025-03-31) | 23071 | 百万円 | 連結 | S-SANKI-G-001@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-015 | profit_attributable_to_owners | FY2024 (2024-04-01〜2025-03-31) | 17203 | 百万円 | 連結 | S-SANKI-G-001@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-016 | orders_received | FY2024 (2024-04-01〜2025-03-31) | 264965 | 百万円 | 連結 | S-SANKI-G-001@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-017 | net_sales | FY2025 (2025-04-01〜2026-03-31) | 254674 | 百万円 | 連結 | S-SANKI-G-001@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-018 | ordinary_profit | FY2025 (2025-04-01〜2026-03-31) | 29287 | 百万円 | 連結 | S-SANKI-G-001@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-019 | profit_attributable_to_owners | FY2025 (2025-04-01〜2026-03-31) | 23688 | 百万円 | 連結 | S-SANKI-G-001@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-020 | orders_received | FY2025 (2025-04-01〜2026-03-31) | 294738 | 百万円 | 連結 | S-SANKI-G-001@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-021 | net_sales | FY2010 (2010-04-01〜2011-03-31) | 151794 | 百万円 | 連結 | S-SANKI-G-002@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-022 | ordinary_profit | FY2010 (2010-04-01〜2011-03-31) | 4239 | 百万円 | 連結 | S-SANKI-G-002@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-023 | net_sales | FY2011 (2011-04-01〜2012-03-31) | 147994 | 百万円 | 連結 | S-SANKI-G-002@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-024 | ordinary_profit | FY2011 (2011-04-01〜2012-03-31) | 2268 | 百万円 | 連結 | S-SANKI-G-002@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-025 | net_sales | FY2012 (2012-04-01〜2013-03-31) | 154658 | 百万円 | 連結 | S-SANKI-G-002@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-026 | ordinary_profit | FY2012 (2012-04-01〜2013-03-31) | 2680 | 百万円 | 連結 | S-SANKI-G-002@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-027 | net_sales | FY2013 (2013-04-01〜2014-03-31) | 171496 | 百万円 | 連結 | S-SANKI-G-002@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-028 | ordinary_profit | FY2013 (2013-04-01〜2014-03-31) | 3146 | 百万円 | 連結 | S-SANKI-G-002@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-029 | net_sales | FY2014 (2014-04-01〜2015-03-31) | 179598 | 百万円 | 連結 | S-SANKI-G-002@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-030 | ordinary_profit | FY2014 (2014-04-01〜2015-03-31) | 3809 | 百万円 | 連結 | S-SANKI-G-002@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-031 | net_income_loss | FY2012 (2012-04-01〜2013-03-31) | -4992 | 百万円 | 連結 | S-SANKI-G-002@p.2 | J-GAAP 連結 原値 純損失（有報第89期） |
| M-SANKI-G-032 | net_sales | FY2015 (2015-04-01〜2016-03-31) | 178901 | 百万円 | 連結 | S-SANKI-G-003@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-033 | ordinary_profit | FY2015 (2015-04-01〜2016-03-31) | 8135 | 百万円 | 連結 | S-SANKI-G-003@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-034 | net_sales | FY2016 (2016-04-01〜2017-03-31) | 168512 | 百万円 | 連結 | S-SANKI-G-003@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-035 | ordinary_profit | FY2016 (2016-04-01〜2017-03-31) | 6880 | 百万円 | 連結 | S-SANKI-G-003@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-036 | net_sales | FY2017 (2017-04-01〜2018-03-31) | 170157 | 百万円 | 連結 | S-SANKI-G-003@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-037 | ordinary_profit | FY2017 (2017-04-01〜2018-03-31) | 7434 | 百万円 | 連結 | S-SANKI-G-003@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-038 | net_sales | FY2018 (2018-04-01〜2019-03-31) | 212314 | 百万円 | 連結 | S-SANKI-G-003@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-039 | ordinary_profit | FY2018 (2018-04-01〜2019-03-31) | 11204 | 百万円 | 連結 | S-SANKI-G-003@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-040 | net_sales | FY2019 (2019-04-01〜2020-03-31) | 207684 | 百万円 | 連結 | S-SANKI-G-003@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-041 | ordinary_profit | FY2019 (2019-04-01〜2020-03-31) | 11224 | 百万円 | 連結 | S-SANKI-G-003@p.2 連結経営指標等 | J-GAAP 連結 原値 名目 |
| M-SANKI-G-042 | operating_profit | FY2025 (2025-04-01〜2026-03-31) | 27991 | 百万円 | 連結 | S-SANKI-G-001@p.27 経営成績 | J-GAAP 連結 |
| M-SANKI-G-043 | operating_margin | FY2025 (2025-04-01〜2026-03-31) | 11.0 | % | 連結 | S-SANKI-G-001@p.27 | J-GAAP 連結 売上高比 |
| M-SANKI-G-044 | operating_margin | FY2024 (2024-04-01〜2025-03-31) | 8.6 | % | 連結 | S-SANKI-G-001@p.27 | J-GAAP 連結 |
| M-SANKI-G-045 | backlog_carried_over | FY2025 (2025-04-01〜2026-03-31) | 250794 | 百万円 | 連結 | S-SANKI-G-001@p.27 | 次期繰越受注高 |
| M-SANKI-G-046 | roe | FY2025 (2025-04-01〜2026-03-31) | 20.8 | % | 連結 | S-SANKI-G-001@p.2 | J-GAAP 有報記載値（政策保有株式売却益含む） |
| M-SANKI-G-047 | roe_ex_strategic_holding_gain | FY2025 (2025-04-01〜2026-03-31) | 18.6 | % | 連結 | S-SANKI-G-001@p.34 | 政策保有株式売却益除く |
| M-SANKI-G-048 | equity_ratio | FY2025 (2025-04-01〜2026-03-31) | 55.3 | % | 連結 | S-SANKI-G-001@p.2 | J-GAAP |
| M-SANKI-G-049 | operating_cf | FY2025 (2025-04-01〜2026-03-31) | 13167 | 百万円 | 連結 | S-SANKI-G-001@p.2 | J-GAAP |
| M-SANKI-G-050 | cash_end | FY2025 (2025-04-01〜2026-03-31) | 39784 | 百万円 | 連結 | S-SANKI-G-001@p.2 | J-GAAP |
| M-SANKI-G-051 | segment_profit_building_services | FY2025 (2025-04-01〜2026-03-31) | 28054 | 百万円 | 建築設備事業 | S-SANKI-G-001@p.28 | J-GAAP セグメント利益 |
| M-SANKI-G-052 | segment_profit_machinery | FY2025 (2025-04-01〜2026-03-31) | -918 | 百万円 | 機械システム事業 | S-SANKI-G-001@p.28 | J-GAAP セグメント損失 |
| M-SANKI-G-053 | segment_profit_environment | FY2025 (2025-04-01〜2026-03-31) | 1146 | 百万円 | 環境システム事業 | S-SANKI-G-001@p.28 | J-GAAP セグメント利益 |
| M-SANKI-G-054 | segment_profit_real_estate | FY2025 (2025-04-01〜2026-03-31) | 837 | 百万円 | 不動産事業 | S-SANKI-G-001@p.28 | J-GAAP セグメント利益 |
| M-SANKI-G-055 | segment_orders_building_services | FY2025 (2025-04-01〜2026-03-31) | 262480 | 百万円 | 建築設備事業 | S-SANKI-G-001@p.28 | J-GAAP |
| M-SANKI-G-056 | segment_orders_environment | FY2025 (2025-04-01〜2026-03-31) | 22024 | 百万円 | 環境システム事業 | S-SANKI-G-001@p.28 | J-GAAP |
| M-SANKI-G-057 | ordinary_profit_by_segment_building_services | FY2014 (2014-04-01〜2015-03-31) | 2943 | 百万円 | 建築設備事業 | S-SANKI-G-002@【経営成績】 | J-GAAP セグメント経常利益 |
| M-SANKI-G-058 | capex | FY2025 (2025-04-01〜2026-03-31) | 2367 | 百万円 | 連結 | S-SANKI-G-001@設備投資等の概要 | 無形固定資産520百万円含む |
| M-SANKI-G-059 | capex | FY2014 (2014-04-01〜2015-03-31) | 395 | 百万円 | 連結 | S-SANKI-G-002@設備投資等の概要 | 無形固定資産34百万円含む |
| M-SANKI-G-060 | rd_expense | FY2025 (2025-04-01〜2026-03-31) | 1978 | 百万円 | 連結 | S-SANKI-G-001@p.37 |  |
| M-SANKI-G-061 | rd_expense | FY2014 (2014-04-01〜2015-03-31) | 1014 | 百万円 | 連結 | S-SANKI-G-002@【研究開発活動】 |  |
| M-SANKI-G-062 | growth_investment_actual_fy2025 | FY2025 (2025-04-01〜2026-03-31) | 6600 | 百万円 | 連結 | S-SANKI-G-001@p.34 | MTP2027の成長投資の定義に基づく自社集計（M&A・人的投資等）。計画3年累計50,000 |
| M-SANKI-G-063 | dividend_per_share_pre_split | FY2025 (2025-04-01〜2026-03-31) | 195 | 円 | 提出会社 | S-SANKI-G-001@p.3 | 2026-05-01の3分割前株式数基準。配当性向43.6% |
| M-SANKI-G-064 | payout_ratio | FY2025 (2025-04-01〜2026-03-31) | 43.6 | % | 提出会社 | S-SANKI-G-001@p.3 |  |
| M-SANKI-G-065 | eps_post_split | FY2025 (2025-04-01〜2026-03-31) | 153.51 | 円 | 連結 | S-SANKI-G-001@p.2 | 3分割後基準 |
| M-SANKI-G-066 | employees_consolidated | FY2025 (2025-04-01〜2026-03-31) | 2705 | 人 | 連結 | S-SANKI-G-001@p.2、p.76 | 臨時399名外数 |
| M-SANKI-G-067 | employees_company | FY2025 (2025-04-01〜2026-03-31) | 2128 | 人 | 提出会社 | S-SANKI-G-001@p.76 |  |
| M-SANKI-G-068 | employees_company | FY2014 (2014-04-01〜2015-03-31) | 1908 | 人 | 提出会社 | S-SANKI-G-002@【従業員の状況】 |  |
| M-SANKI-G-069 | average_age_company | FY2025 (2025-04-01〜2026-03-31) | 42.5 | 歳 | 提出会社 | S-SANKI-G-001@p.76 |  |
| M-SANKI-G-070 | average_age_company | FY2014 (2014-04-01〜2015-03-31) | 42.6 | 歳 | 提出会社 | S-SANKI-G-002@【従業員の状況】 |  |
| M-SANKI-G-071 | average_tenure_company | FY2025 (2025-04-01〜2026-03-31) | 18.1 | 年 | 提出会社 | S-SANKI-G-001@p.76 |  |
| M-SANKI-G-072 | average_annual_salary | FY2025 (2025-04-01〜2026-03-31) | 12280992 | 円 | 提出会社 | S-SANKI-G-001@p.76 | 賞与・基準外賃金含む |
| M-SANKI-G-073 | average_annual_salary | FY2019 (2019-04-01〜2020-03-31) | 9136856 | 円 | 提出会社 | S-SANKI-G-003@【従業員の状況】 |  |
| M-SANKI-G-074 | average_annual_salary | FY2014 (2014-04-01〜2015-03-31) | 6921991 | 円 | 提出会社 | S-SANKI-G-002@【従業員の状況】 |  |
| M-SANKI-G-075 | new_graduate_hires | FY2025 (2025年度採用・翌4月入社) | 107 | 人 | 提出会社 | S-SANKI-G-001@p.18 | 計画90 |
| M-SANKI-G-076 | career_hires | FY2025 (2025-04-01〜2026-03-31) | 13 | 人 | 提出会社 | S-SANKI-G-001@p.18 | 計画25 |
| M-SANKI-G-077 | female_manager_ratio | 2026-04 | 2.3 | % | 提出会社 | S-SANKI-G-001@p.19 | 目標3.0% |
| M-SANKI-G-078 | female_employee_ratio | 2026-04 | 15.6 | % | 提出会社 | S-SANKI-G-001@p.19 | 目標16.4% |
| M-SANKI-G-079 | hr_development_investment | FY2025 (2025-04-01〜2026-03-31) | 232 | 百万円 | 提出会社 | S-SANKI-G-001@p.18 |  |
| M-SANKI-G-080 | union_members | 2026-03-31 | 1464 | 人 | 提出会社 | S-SANKI-G-001@p.76 |  |
| M-SANKI-G-081 | union_members | 2015-03-31 | 1213 | 人 | 提出会社 | S-SANKI-G-002@【従業員の状況】 |  |
| M-SANKI-G-082 | largest_shareholder_ratio | 2015-03-31 | 9.45 | % | 提出会社 | S-SANKI-G-002@【大株主の状況】 | 三井生命保険 |
| M-SANKI-G-083 | largest_shareholder_ratio | 2026-03-31 | 10.84 | % | 提出会社 | S-SANKI-G-001@【大株主の状況】 | 日本マスタートラスト信託口（名義） |
| M-HVC-G-017 | completed_works_or_net_sales | FY2015 (2015-04-01〜2016-03-31) | 178901 | 百万円 | 連結 | S-HVC-G-005@連結経営指標等／連結損益計算書 | J-GAAP 原値 名目 |
| M-HVC-G-018 | gross_profit | FY2015 (2015-04-01〜2016-03-31) | 22929 | 百万円 | 連結 | S-HVC-G-005@連結経営指標等／連結損益計算書 | J-GAAP 原値 名目 |
| M-HVC-G-019 | orders_received | FY2015 (2015-04-01〜2016-03-31) | 183270 | 百万円 | 連結 | S-HVC-G-005@連結経営指標等／連結損益計算書 | J-GAAP 原値 名目 |
| M-HVC-G-020 | completed_works_or_net_sales | FY2016 (2016-04-01〜2017-03-31) | 168512 | 百万円 | 連結 | S-HVC-G-005@同上 | J-GAAP 原値 名目 |
| M-HVC-G-021 | gross_profit | FY2016 (2016-04-01〜2017-03-31) | 22538 | 百万円 | 連結 | S-HVC-G-005@同上 | J-GAAP 原値 名目 |
| M-HVC-G-022 | orders_received | FY2016 (2016-04-01〜2017-03-31) | 185880 | 百万円 | 連結 | S-HVC-G-005@同上 | J-GAAP 原値 名目 |
| M-HVC-G-023 | completed_works_or_net_sales | FY2020 (2020-04-01〜2021-03-31) | 190067 | 百万円 | 連結 | S-HVC-G-006@同上 | J-GAAP 原値 名目 |
| M-HVC-G-024 | gross_profit | FY2020 (2020-04-01〜2021-03-31) | 28754 | 百万円 | 連結 | S-HVC-G-006@同上 | J-GAAP 原値 名目 |
| M-HVC-G-025 | backlog_end | FY2020 (2020-04-01〜2021-03-31) | 141676 | 百万円 | 連結 | S-HVC-G-006@同上 | J-GAAP 原値 名目 |
| M-HVC-G-026 | orders_received | FY2020 (2020-04-01〜2021-03-31) | 195580 | 百万円 | 連結 | S-HVC-G-006@同上 | J-GAAP 原値 名目 |
| M-HVC-G-027 | completed_works_or_net_sales | FY2021 (2021-04-01〜2022-03-31) | 193189 | 百万円 | 連結 | S-HVC-G-007@同上 | J-GAAP 原値 名目 |
| M-HVC-G-028 | gross_profit | FY2021 (2021-04-01〜2022-03-31) | 30223 | 百万円 | 連結 | S-HVC-G-007@同上 | J-GAAP 原値 名目 |
| M-HVC-G-029 | backlog_end | FY2021 (2021-04-01〜2022-03-31) | 150737 | 百万円 | 連結 | S-HVC-G-007@同上 | J-GAAP 原値 名目 |
| M-HVC-G-030 | orders_received | FY2021 (2021-04-01〜2022-03-31) | 202250 | 百万円 | 連結 | S-HVC-G-007@同上 | J-GAAP 原値 名目 |
| M-HVC-G-031 | completed_works_or_net_sales | FY2022 (2022-04-01〜2023-03-31) | 190865 | 百万円 | 連結 | S-HVC-G-008@同上 | J-GAAP 原値 名目 |
| M-HVC-G-032 | gross_profit | FY2022 (2022-04-01〜2023-03-31) | 27012 | 百万円 | 連結 | S-HVC-G-008@同上 | J-GAAP 原値 名目 |
| M-HVC-G-033 | backlog_end | FY2022 (2022-04-01〜2023-03-31) | 188426 | 百万円 | 連結 | S-HVC-G-008@同上 | J-GAAP 原値 名目 |
| M-HVC-G-034 | orders_received | FY2022 (2022-04-01〜2023-03-31) | 228554 | 百万円 | 連結 | S-HVC-G-008@同上 | J-GAAP 原値 名目 |
| M-HVC-G-035 | completed_works_or_net_sales | FY2023 (2023-04-01〜2024-03-31) | 221920 | 百万円 | 連結 | S-HVC-G-009@同上 | J-GAAP 原値 名目 |
| M-HVC-G-036 | gross_profit | FY2023 (2023-04-01〜2024-03-31) | 34642 | 百万円 | 連結 | S-HVC-G-009@同上 | J-GAAP 原値 名目 |
| M-HVC-G-037 | backlog_end | FY2023 (2023-04-01〜2024-03-31) | 198902 | 百万円 | 連結 | S-HVC-G-009@同上 | J-GAAP 原値 名目 |
| M-HVC-G-038 | orders_received | FY2023 (2023-04-01〜2024-03-31) | 232396 | 百万円 | 連結 | S-HVC-G-009@同上 | J-GAAP 原値 名目 |
| M-HVC-G-039 | completed_works_or_net_sales | H1 FY2025 (2025-04-01〜2025-09-30) | 101970 | 百万円 | 連結 | S-HVC-G-010@p.2-3 経営成績表 | J-GAAP 原値 名目 |
| M-HVC-G-040 | gross_profit | H1 FY2025 (2025-04-01〜2025-09-30) | 19615 | 百万円 | 連結 | S-HVC-G-010@p.2-3 経営成績表 | J-GAAP 原値 名目 |
| M-HVC-G-041 | backlog_end | H1 FY2025 (2025-04-01〜2025-09-30) | 257757 | 百万円 | 連結 | S-HVC-G-010@p.2-3 経営成績表 | J-GAAP 原値 名目 |
| M-HVC-G-042 | orders_received | H1 FY2025 (2025-04-01〜2025-09-30) | 148997 | 百万円 | 連結 | S-HVC-G-010@p.2-3 経営成績表 | J-GAAP 原値 名目 |
| M-HVC-G-043 | completed_works_or_net_sales | H1 FY2026 (2026-04-01〜2026-09-30) | 116915 | 百万円 | 連結 | S-HVC-G-010@p.2-3 経営成績表 | J-GAAP 原値 名目 |
| M-HVC-G-044 | gross_profit | H1 FY2026 (2026-04-01〜2026-09-30) | 27282 | 百万円 | 連結 | S-HVC-G-010@p.2-3 経営成績表 | J-GAAP 原値 名目 |
| M-HVC-G-045 | backlog_end | H1 FY2026 (2026-04-01〜2026-09-30) | 280673 | 百万円 | 連結 | S-HVC-G-010@p.2-3 経営成績表 | J-GAAP 原値 名目 |
| M-HVC-G-046 | orders_received | H1 FY2026 (2026-04-01〜2026-09-30) | 146794 | 百万円 | 連結 | S-HVC-G-010@p.2-3 経営成績表 | J-GAAP 原値 名目 |
| M-HVC-G-047 | segment_profit_building | FY2015 (2015-04-01〜2016-03-31) | 7698 | 百万円 | buildingセグメント | S-HVC-G-005@セグメント情報 前連結会計年度 | セグメント利益（経常） |
| M-HVC-G-048 | segment_profit_machinery | FY2015 (2015-04-01〜2016-03-31) | 275 | 百万円 | machineryセグメント | S-HVC-G-005@セグメント情報 前連結会計年度 | セグメント利益（経常） |
| M-HVC-G-049 | segment_profit_environment | FY2015 (2015-04-01〜2016-03-31) | -315 | 百万円 | environmentセグメント | S-HVC-G-005@セグメント情報 前連結会計年度 | セグメント利益（経常） |
| M-HVC-G-050 | segment_profit_realestate | FY2015 (2015-04-01〜2016-03-31) | 233 | 百万円 | realestateセグメント | S-HVC-G-005@セグメント情報 前連結会計年度 | セグメント利益（経常） |
| M-HVC-G-051 | segment_profit_building | FY2016 (2016-04-01〜2017-03-31) | 6404 | 百万円 | buildingセグメント | S-HVC-G-005@セグメント情報 当連結会計年度 | セグメント利益（経常） |
| M-HVC-G-052 | segment_profit_machinery | FY2016 (2016-04-01〜2017-03-31) | -138 | 百万円 | machineryセグメント | S-HVC-G-005@セグメント情報 当連結会計年度 | セグメント利益（経常） |
| M-HVC-G-053 | segment_profit_environment | FY2016 (2016-04-01〜2017-03-31) | 671 | 百万円 | environmentセグメント | S-HVC-G-005@セグメント情報 当連結会計年度 | セグメント利益（経常） |
| M-HVC-G-054 | segment_profit_realestate | FY2016 (2016-04-01〜2017-03-31) | 189 | 百万円 | realestateセグメント | S-HVC-G-005@セグメント情報 当連結会計年度 | セグメント利益（経常） |
| M-HVC-G-055 | segment_profit_building | FY2020 (2020-04-01〜2021-03-31) | 7677 | 百万円 | buildingセグメント | S-HVC-G-006@セグメント情報 当連結会計年度 | セグメント利益（経常） |
| M-HVC-G-056 | segment_profit_machinery | FY2020 (2020-04-01〜2021-03-31) | -393 | 百万円 | machineryセグメント | S-HVC-G-006@セグメント情報 当連結会計年度 | セグメント利益（経常） |
| M-HVC-G-057 | segment_profit_environment | FY2020 (2020-04-01〜2021-03-31) | 20 | 百万円 | environmentセグメント | S-HVC-G-006@セグメント情報 当連結会計年度 | セグメント利益（経常） |
| M-HVC-G-058 | segment_profit_realestate | FY2020 (2020-04-01〜2021-03-31) | 777 | 百万円 | realestateセグメント | S-HVC-G-006@セグメント情報 当連結会計年度 | セグメント利益（経常） |
| M-HVC-G-059 | segment_profit_building | FY2021 (2021-04-01〜2022-03-31) | 8825 | 百万円 | buildingセグメント | S-HVC-G-007@セグメント情報 当連結会計年度 | セグメント利益（経常） |
| M-HVC-G-060 | segment_profit_machinery | FY2021 (2021-04-01〜2022-03-31) | -193 | 百万円 | machineryセグメント | S-HVC-G-007@セグメント情報 当連結会計年度 | セグメント利益（経常） |
| M-HVC-G-061 | segment_profit_environment | FY2021 (2021-04-01〜2022-03-31) | 184 | 百万円 | environmentセグメント | S-HVC-G-007@セグメント情報 当連結会計年度 | セグメント利益（経常） |
| M-HVC-G-062 | segment_profit_realestate | FY2021 (2021-04-01〜2022-03-31) | 798 | 百万円 | realestateセグメント | S-HVC-G-007@セグメント情報 当連結会計年度 | セグメント利益（経常） |
| M-HVC-G-063 | segment_profit_building | FY2022 (2022-04-01〜2023-03-31) | 5497 | 百万円 | buildingセグメント | S-HVC-G-008@セグメント情報 当連結会計年度 | セグメント利益（経常） |
| M-HVC-G-064 | segment_profit_machinery | FY2022 (2022-04-01〜2023-03-31) | -1055 | 百万円 | machineryセグメント | S-HVC-G-008@セグメント情報 当連結会計年度 | セグメント利益（経常） |
| M-HVC-G-065 | segment_profit_environment | FY2022 (2022-04-01〜2023-03-31) | 805 | 百万円 | environmentセグメント | S-HVC-G-008@セグメント情報 当連結会計年度 | セグメント利益（経常） |
| M-HVC-G-066 | segment_profit_realestate | FY2022 (2022-04-01〜2023-03-31) | 724 | 百万円 | realestateセグメント | S-HVC-G-008@セグメント情報 当連結会計年度 | セグメント利益（経常） |
| M-HVC-G-067 | segment_profit_building | FY2023 (2023-04-01〜2024-03-31) | 11876 | 百万円 | buildingセグメント | S-HVC-G-009@セグメント情報 当連結会計年度 | セグメント利益（経常） |
| M-HVC-G-068 | segment_profit_machinery | FY2023 (2023-04-01〜2024-03-31) | -946 | 百万円 | machineryセグメント | S-HVC-G-009@セグメント情報 当連結会計年度 | セグメント利益（経常） |
| M-HVC-G-069 | segment_profit_environment | FY2023 (2023-04-01〜2024-03-31) | 979 | 百万円 | environmentセグメント | S-HVC-G-009@セグメント情報 当連結会計年度 | セグメント利益（経常） |
| M-HVC-G-070 | segment_profit_realestate | FY2023 (2023-04-01〜2024-03-31) | 866 | 百万円 | realestateセグメント | S-HVC-G-009@セグメント情報 当連結会計年度 | セグメント利益（経常） |
| M-HVC-G-071 | segment_profit_building | H1 FY2026 (2026-04-01〜2026-09-30) | 13904 | 百万円 | buildingセグメント | S-HVC-G-011@p.8 プラント設備・不動産 | セグメント利益（営業） |
| M-HVC-G-072 | segment_profit_machinery | H1 FY2026 (2026-04-01〜2026-09-30) | -575 | 百万円 | machineryセグメント | S-HVC-G-011@p.8 プラント設備・不動産 | セグメント利益（営業） |
| M-HVC-G-073 | segment_profit_environment | H1 FY2026 (2026-04-01〜2026-09-30) | -1139 | 百万円 | environmentセグメント | S-HVC-G-011@p.8 プラント設備・不動産 | セグメント利益（営業） |
| M-HVC-G-074 | segment_profit_realestate | H1 FY2026 (2026-04-01〜2026-09-30) | 535 | 百万円 | realestateセグメント | S-HVC-G-011@p.8 プラント設備・不動産 | セグメント利益（営業） |
| M-HVC-G-080 | employees_consolidated | FY2015 (2015-04-01〜2016-03-31) | 2309 | 人 | 連結 | S-HVC-G-005@連結経営指標等（5年） | 期末人数 |
| M-HVC-G-081 | employees_consolidated | FY2016 (2016-04-01〜2017-03-31) | 2339 | 人 | 連結 | S-HVC-G-005@連結経営指標等（5年） | 期末人数 |
| M-HVC-G-082 | employees_consolidated | FY2020 (2020-04-01〜2021-03-31) | 2548 | 人 | 連結 | S-HVC-G-006@連結経営指標等（5年） | 期末人数 |
| M-HVC-G-083 | employees_consolidated | FY2021 (2021-04-01〜2022-03-31) | 2607 | 人 | 連結 | S-HVC-G-008@連結経営指標等（5年） | 期末人数 |
| M-HVC-G-084 | employees_consolidated | FY2022 (2022-04-01〜2023-03-31) | 2627 | 人 | 連結 | S-HVC-G-008@連結経営指標等（5年） | 期末人数 |
| M-HVC-G-089 | growth_plan | Phase3 | 20000 | 百万円 | 連結 | S-HVC-G-009@Phase3期間中の目標と結果 | 開示値（Phase3は計画期間累計） |
| M-HVC-G-090 | growth_actual_cum | Phase3 | 5900 | 百万円 | 連結 | S-HVC-G-009@同上（FY2022-2023累計） | 開示値（Phase3は計画期間累計） |
| M-HVC-G-091 | buyback_plan_shares | Phase3 | 5000000 | 株 | 連結 | S-HVC-G-009@同上 | 開示値（Phase3は計画期間累計） |
| M-HVC-G-092 | buyback_actual_shares | Phase3 | 2920000 | 株 | 連結 | S-HVC-G-009@同上 | 開示値（Phase3は計画期間累計） |
| M-HVC-G-093 | payout_target | Phase3 | 50 | % | 連結 | S-HVC-G-009@同上（以上） | 開示値（Phase3は計画期間累計） |
| M-HVC-G-094 | payout_actual | FY2022 (2022-04-01〜2023-03-31) | 87.4 | % | 連結 | S-HVC-G-009@同上 | 開示値（Phase3は計画期間累計） |
| M-HVC-G-095 | payout_actual | FY2023 (2023-04-01〜2024-03-31) | 51.3 | % | 連結 | S-HVC-G-009@同上 | 開示値（Phase3は計画期間累計） |
| M-HVC-G-096 | investing_cf | H1 FY2026 (2026-04-01〜2026-09-30) | 4916 | 百万円 | 連結 | S-HVC-G-011@p.11 CF（ES Matrix社株式取得を含む） | 開示値（Phase3は計画期間累計） |
| M-HVC-G-097 | dividends_cf | H1 FY2026 (2026-04-01〜2026-09-30) | 6792 | 百万円 | 連結 | S-HVC-G-011@p.11 CF | 開示値（Phase3は計画期間累計） |

## 仮説（全版・全状態 11）

- **H-SANKI-G-01** v1 状態=candidate 置換元=- 作成=SANKI-general-W1 企業=SANKI
  - 主張：三機工業の連結利益水準は、建築設備事業の受注残（大型・長工期案件）と粗利率の積で決まり、機械システム・環境システムは利益への寄与が小さく変動が小さい二層構造である。
  - 予測：建築設備の受注増は1〜2年遅れて売上・利益増に表れる; 機械システム・環境システムのセグメント利益は連結利益の10%未満にとどまる; 資機材・労務費高騰期に建築設備の利益率が先に低下する ／ 反証条件：機械システムまたは環境システムのセグメント利益が3期連続で連結の15%を超える、または建築設備の繰越受注が増加しても2年後の売上・利益が増えない
- **H-SANKI-G-02** v1 状態=candidate 置換元=- 作成=SANKI-general-W1 企業=SANKI
  - 主張：三機工業の公式な資本配分方針（成長投資・自己株式取得）と実際の配分は乖離しやすく、手元資金は株主還元（配当・自己株式）と運転資本に先に配分される。
  - 予測：MTP2027期間の累計成長投資は計画500億円を下回る（FY2027終了時に400億円未満）; 増配は継続しDOE5%以上が維持される; M&A案件が実現した年に成長投資額が段階的に増える ／ 反証条件：FY2027までに成長投資累計が400億円以上、または自己株式取得が1,200万株程度に到達
- **H-SANKI-G-03** v1 状態=candidate 置換元=- 作成=SANKI-general-W1 企業=SANKI
  - 主張：三機工業は歴史的に三井系（創立時の三井物産機械部、筆頭株主、社外役員、現社長）との接続を外部資源・規律の経路として維持しており、2026年の三井物産出身社長への交代は事業ポートフォリオ（特に赤字の機械システム）見直しの前触れである。
  - 予測：2026〜2028年に機械システム事業の再編・撤退・提携・統合のいずれかが開示される; 新社長下の執行役員にコーポレート/DX出身者の比率が上がる; 社外取締役に三井系出身者の交代が生じない ／ 反証条件：2028年3月までに機械システム事業の再編が開示されず、執行役員人事が営業・施工出身者のみで維持される
- **H-HVC-G-002** v2 状態=registered 置換元=H-TAKASAGO-G-03 作成=XFER-general-HVC-W2 企業=TAKASAGO,SANKI,SHINRYO
  - 主張：空調設備工事会社の従業員数は需要と無関係に年1〜3%で積み上がる粘着的ストックであり、売上/従業員の上昇は受注残が厚く施工能力が制約となる局面（受注残/売上が過去平均を上回り、各社が「施工体制を勘案した受注」を明示する局面）でのみ生じる。需要減少局面では売上/従業員は低下する。
  - 予測：人員増加率の年次標準偏差は売上増加率の標準偏差の1/3未満（3社とも）; 受注残が積み上がる局面（FY2026〜）では3社とも売上/従業員が上昇; 需要減少局面（売上減少年）では売上/従業員が低下する ／ 反証条件：受注残/売上が過去平均以上で施工体制制約が明示されている2期連続の局面で、人員増加率が売上増加率を上回り売上/従業員が低下する（2社以上で）。または売上減少年に人員を3%以上削減する（人員が粘着的でない）。
  - 改訂理由：V-HVC-G-003：無条件の反証条件が高砂FY2019–FY2020、三機FY2015–2017・FY2019–2022で発動（RUN-HVC-G-03）。局面依存へ限定し、M&Aによる外部調達の主張は連結人員の不連続1回（THS等）に依存するため予測から外した。
- **H-HVC-G-006** v2 状態=registered 置換元=H-SANKI-G-01 作成=XFER-general-HVC-W2 企業=SANKI
  - 主張：三機の連結利益は建築設備の粗利率（価格・採算の局面）でほぼ決まり、受注量の変化が1〜2年遅れて売上・利益に表れる関係は年次連結では検出されない。プラント設備（機械・環境）の利益寄与は±10%以内で、機械システムの恒常的赤字を環境システムと不動産が相殺する。
  - 予測：FY2026通期の営業利益増減の8割以上が建築設備セグメント利益の増減で説明される; FY2026の機械+環境のセグメント利益比率は−10〜+10%; FY2026〜FY2027の売上成長率と前年受注成長率の相関は低い（同年の方が高い） ／ 反証条件：機械+環境のセグメント利益が2期連続で連結の15%超、または建築設備の粗利率が低下した年に連結営業利益が増加する（他事業が利益を主導）
  - 改訂理由：V-HVC-G-008：二層構造はFY2014〜FY2025の未使用期間で支持されたが、受注→売上の1〜2年ラグ予測は年次連結で不支持（ラグ1年r=0.08）。不動産の安定寄与を明示。
- **H-HVC-G-007** v2 状態=registered 置換元=H-SANKI-G-03 作成=XFER-general-HVC-W2 企業=SANKI
  - 主張：三機の2026年の社長交代（三井物産出身）後、2028年3月までに機械システム事業の再編（撤退・売却・他社との統合・資本提携のいずれか）が開示される。
  - 予測：2028年3月までに機械システム事業の再編が適時開示または有報で開示される ／ 反証条件：2028年3月末までに再編が開示されず、機械システムが建築設備との統合（社内シナジー）として維持される
  - 改訂理由：V-HVC-G-010：「三井系との接続を外部規律の経路として維持」は資本面で弱化（筆頭株主の三井生命9.45%→大樹生命5.70%、三井物産は大株主外）し、検証不能な部分を含むため削除。予測部分のみ残した。基準率として、内部昇進社長下で機械システムは6期連続赤字でも再編されていない。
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

## 検証（13）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|
| V-HVC-G-006 | H-SHINRYO-G-03 | inconclusive | True | 2026時点 | XFER-general-HVC-W2 (opus/high) | 反証条件に必要な役員経歴データの入手可能性を確認。同業（三機）の育成制度・社長人事と比較し競合仮説「業界共通の育成型」を点検。 | 判定：untestable（H-HVC-G-004）。新菱は非上場で役員の経歴・昇格実績が公開されておらず反証条件を判定できない。同業比較では集合研修→配属→資格の型は三機にもあり、新菱固有なのは研修期間（約1年・全寮制）と4年目全員の海外トレーニーに限られる。三機は2026年に外部出身社長を選任しており、業界で「内部選抜」は一様でない。 | K-HVC-G-008 |
| V-HVC-G-008 | H-SANKI-G-01 | mixed | True | FY2010–FY2025, 2026-04〜2026-09 | XFER-general-HVC-W2 (opus/high) | 未使用期間FY2012–FY2023の有報5年表・セグメント情報で(a)受注→売上・利益のラグ相関、(b)機械+環境の利益寄与率を算出。2026年4–9月期で再確認。高砂へ転用。 | 判定：改訂（H-HVC-G-006）。二層構造は支持：機械+環境のセグメント利益比率はFY2014–FY2025で最大7.5%、2026年4–9月は−13.5%で「10%未満」を全期間で維持。時間遅れは不支持：売上成長と受注成長の相関は同年r=0.54に対しラグ1年0.08・ラグ2年−0.09（FY2012–2020）、利益とのラグ1年0.26。資機材高騰期（FY2022）に粗利率14.2%へ低下した点は予測3と整合。不動産が2.7〜12.1%の安定寄与で、非建築設備で最大。 | K-HVC-G-006 |
| V-HVC-G-009 | H-SANKI-G-02 | supports | True | FY2021–FY2023, FY2025, 2026-04 | XFER-general-HVC-W2 (opus/high) | 前中計Phase3（FY2021–FY2023、未使用期間）の計画対実績で同じ乖離が再現するかを検証。2026年4–9月の資本配分で継続を確認。 | 判定：登録（原文のまま）。Phase3では成長投資59/200億円（30%）、自己株式58%、配当性向87.4%・51.3%（目標50%以上）と、還元が先行し成長投資が計画を大きく下回るパターンが再現。2026年4–9月はES Matrix社取得で投資CF△4,916百万円（予測3「M&A実現年に成長投資が段階的に増える」と整合）、通期DOE10.3%予定（予測2と整合）。反証閾値400億円まで残り約285億円を1.5年で要し、現時点で反証の兆候なし。 |  |
| V-HVC-G-010 | H-SANKI-G-03 | mixed | False | 2015〜2026-11 | XFER-general-HVC-W2 (opus/high) | 仮説を構成要素に分け、(a)三井系の資本的接続の継続、(b)再編の基準率、(c)直近の経営発信を確認。 | 判定：改訂（H-HVC-G-007）。(a)筆頭株主は三井生命9.45%（2015）から信託口10.84%へ、旧三井生命（2019年に大樹生命へ商号変更）は5.70%に低下、三井物産は大株主外で「資本的接続の維持」は不支持（人的接続は社外役員・社長で継続）。(b)機械システムはFY2020以降6期連続赤字でも内部昇進社長下で再編されておらず、赤字は再編の十分条件でない。(c)2026-11の説明資料は機械システムを施工ロボットのシナジー源と位置付け、再編の兆候は見えない。予測（2028年3月までの再編）は未到来で、検証可能な部分のみ残す。 | K-HVC-G-007,K-HVC-G-009 |
| V-HVC-G-011 | H-SANKI-G-02 | mixed | True | FY2021–FY2025 | XFER-general-HVC-W2 (opus/high) | 三機の仮説（公式の成長投資計画と実績の乖離、還元優先）を高砂の中計2026へ転用。 | 高砂でもFY2023–FY2025の設備+研究+子会社取得は成長投資枠900億円の28%（3/4年経過）にとどまり、FY2024–FY2025は還元が投資を上回る。ただしFY2022–FY2023は投資が還元を上回っており「還元が先に配分される」は年により異なる。乖離部分は転用可能、還元優先は部分的。 |  |
| V-HVC-G-012 | H-SANKI-G-01 | supports | True | FY2025 | XFER-general-HVC-W2 (opus/high) | 三機の二層構造仮説（工事事業が利益の大宗、他事業の寄与小）を高砂へ転用。 | 高砂のFY2025セグメント営業利益は設備工事46,766、設備機器907百万円で設備機器の寄与は約1.9%。工事事業が利益の大宗を占める二層構造は高砂にも当てはまる。 |  |
| V-HVC-G-013 | H-SHINRYO-G-01 | supports | True | FY2024–FY2025, 2026-04〜2026-09 | XFER-general-HVC-W2 (opus/high) | 新菱の「利益率上昇は販管費ではなく粗利率主導」を高砂・三機へ転用。 | 高砂連結FY2025は粗利率22.1%（前期18.8%）、販管費率10.8%（10.3%）、三機FY2025は粗利率22.0%（18.8%）・営業利益率11.0%（8.6%）で、両社とも利益率上昇は粗利主導。2026年4–9月は高砂で販管費率が10.1→12.1%へ上昇し営業利益率を押し下げており、販管費が常に安定とは限らない。 |  |
| V-XG-007 | H-HVC-G-008 | mixed | True | FY2019〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種（層）転用：空調設備の粗利率上昇（FY2023〜）を、同じ建設需要局面の総合建設と電気通信工事の利益率で対照（RUN-XG-02 [2][3]）。 | 電気通信工事の関電工はFY2023→FY2025に+4.4ptと空調設備と同期し、専門工事層に共通の局面は支持される。一方、総合建設はFY2023にトラフ（クラスタ平均z −0.8 対 HVC +0.6）で、「業界共通の需給逼迫」は建設業全体の採算上昇ではなく、専門工事層に限られる。FY2024〜FY2025には総合建設も回復し、3層が同方向に動いた。 | K-XG-002 |
| V-XG-009 | H-HVC-G-002 | mixed | True | FY2004〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：関電工（FY2004〜FY2025）、エクシオ（FY2009〜FY2025）、大成（FY2021〜FY2025）の本体人員と売上の年次系列で、人員増加率の変動比と売上減少年の人員・売上/人を検定（RUN-XG-03 [A]）。 | 人員sd/売上sdは関電工0.15、大成0.20で予測（<1/3）を満たし、エクシオは0.35と境界。売上減少年11件中10件で人員は減らず売上/人が低下（関電工FY2020売上−10.3%・人員+2.0%、大成FY2025−12.0%・+5.7%）。例外はエクシオFY2022（売上−5.1%、単体人員−8.2%）で、反証条件（売上減少年の3%超削減）に形式上該当するが、理由は未開示でグループ内配置換えの可能性がある。 | K-XG-010 |
| V-XG-010 | H-HVC-G-009 | mixed | True | FY2019〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：総合建設（清水・大林）と専門商社（兼松）の中計投資実行率を経過按分で比較（RUN-XG-03 [C]）。 | 空調設備の経過按分実行率0.29〜0.40に対し、清水0.98、大林0.72と総合建設は計画に近いペースで実行。兼松は3年配分計画約930億円に対し2年で約321億円（経過按分約0.52）で中間。低実行は資産軽量・受け皿のない企業の条件付き現象とみられる（H-XG-03）。 | K-XG-006 |
| V-XG-017 | H-EIC-G-010 | inconclusive | True | 2015〜2026 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：顧客・取引先出身の経営人材の有無と持分関係を、空調設備（三機の三井物産出身社長）、総合商社（豊田通商のトヨタ出身会長）、不動産・設計（三菱地所設計）で点検。 | 三機の社長は三井物産出身だが、三井物産は大株主上位になく（旧三井生命は2019年に大樹生命へ商号変更、C-XG-011）、三井物産が三機の主要顧客かは未確認で、「取引依存」を判定できない。豊田通商はトヨタとの持分と取引の両方があり識別できない。三菱地所設計は親会社の完全子会社で持分経路。いずれも持分と取引を分離できず判定不能。 |  |
| V-XG-022 | H-TRG-G-11 | supports | True | 2005〜2026 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：社長が就任前に全社横断機能（経営企画・財務・デジタル・海外統括）を経るかを、三菱地所（RED）と三機（HVC）の社長経歴で点検。 | 三菱地所の歴代社長は海外事業部門担当（木村）、経理・総務・経営企画（杉山）、ロックフェラーグループ社（中島）と全社横断・海外統括の経歴を持つ。三機の2026年社長は三井物産出身で当社のデジタル改革推進副本部長を経た。少数事例で予測と整合。 |  |
| V-XG-025 | H-TRS-G-08 | mixed | True | FY2015〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：「利益は少数の高マージン経路、取扱高最大の事業は低マージン基盤」という並列経路構造を、三機のセグメント（建築設備・機械・環境・不動産）で点検。 | 三機FY2025のセグメント利益は建築設備28,054、機械△918、環境1,146、不動産837百万円で、利益の約96%を建築設備が稼ぐ（少数経路への集中は成立）。しかし建築設備は受注でも全社の約9割を占める最大事業で、「取扱高最大の事業は低マージン基盤」という部分は成立しない。並列経路の非同期性（機械の恒常赤字を環境・不動産が相殺）は観察される。 |  |

## 転用（15）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|
| X-HVC-G-001 | H-TAKASAGO-G-01 | TAKASAGO | SANKI | partially_supported | V-HVC-G-014 | 粗利率の高止まりは三機でも観察（2026年4–9月23.3%）。ただし三機の受注残カバレッジは薄く、受注残水準を条件とする機構は転用できない。三機は連結（非建築設備を含む）で比較。 |
| X-HVC-G-003 | H-TAKASAGO-G-03 | TAKASAGO | SANKI | refuted | V-HVC-G-003 | 無条件形の反証条件が三機FY2015–2017、FY2019–2022で発動。改訂版H-HVC-G-002（局面依存）で再検証する。 |
| X-HVC-G-005 | H-SANKI-G-02 | SANKI | TAKASAGO | partially_supported | V-HVC-G-011 | 成長投資枠の低実行（28%）は再現。還元優先は年により逆転（FY2022–2023は投資>還元）。両社の「成長投資」定義差に注意。 |
| X-HVC-G-006 | H-SANKI-G-02 | SANKI | SHINRYO | not_applicable | V-HVC-G-009 | 新菱は非上場で資本配分の公式数値計画（成長投資枠・還元目標）が公開されておらず、計画対実績の乖離を測れない。 |
| X-HVC-G-007 | H-SANKI-G-01 | SANKI | TAKASAGO | supported | V-HVC-G-012 | 設備機器製造の利益寄与は約1.9%（FY2025）。時間遅れ部分は転用していない（三機で不支持）。 |
| X-HVC-G-009 | H-SHINRYO-G-01 | SHINRYO | SANKI | supported | V-HVC-G-013 | FY2024→FY2025、2026年4–9月とも粗利率上昇が営業利益率上昇を主導。 |
| X-HVC-G-010 | H-SHINRYO-G-03 | SHINRYO | SANKI | partially_supported | V-HVC-G-006 | 集合研修→配属の育成型は三機にも存在（固有性は弱い）。一方、三機の2026年社長は三井物産出身で入社3年であり「現場出身幹部の内部選抜」は三機の最上位人事には当てはまらない。 |
| X-HVC-G-011 | H-SHINRYO-G-02 | SHINRYO | SANKI | not_applicable | V-HVC-G-005 | 三機は不動産事業を報告セグメントとして保有し安定利益源としている（FY2022は利益の12.1%）。持株会社への不動産移転という新菱の再編は同族・非上場の固有条件で、上場2社に適用条件がない。 |
| X-HVC-G-012 | H-TAKASAGO-G-02 | TAKASAGO | SANKI | partially_supported | V-HVC-G-009,V-HVC-G-002 | 三機でも還元が成長投資を上回る（FY2025配当約100億円+自己株式>成長投資66億円）。ただし三機は中計で還元目標（DOE5%以上）を明示しており、高砂の配当性向連動とは機構が異なる。 |
| X-XG-017 | H-HVC-G-008 | HVC | EIC | partially_supported | V-XG-007 | 関電工は同期して上昇、エクシオは小幅（+1.0pt）。 |
| X-XG-018 | H-HVC-G-008 | HVC | GCN | refuted | V-XG-007 | FY2023に総合建設はトラフで逆位相。FY2024〜25は同方向。 |
| X-XG-020 | H-HVC-G-002 | HVC | EIC | partially_supported | V-XG-009 | 関電工は成立、エクシオFY2022は例外（境界変更の疑い）。 |
| X-XG-021 | H-HVC-G-002 | HVC | GCN | partially_supported | V-XG-009 | 大成のみ（n=4）で成立。他4社は年次系列不足。 |
| X-XG-022 | H-HVC-G-009 | HVC | GCN | refuted | V-XG-010 | 清水0.98、大林0.72。 |
| X-XG-023 | H-HVC-G-009 | HVC | TRS | partially_supported | V-XG-010 | 兼松約0.52（計画ペース未満だが3割よりは高い）。 |

## 反例（7）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-HVC-G-003 | H-TAKASAGO-G-03 | SANKI（FY2015–2017, FY2019–2022） | TAKASAGO,SANKI | returned | TAKASAGO-general-validation,SANKI-general-validation | 転用先の三機でも同じ反証条件が複数期間で成立。人員容量制約は常時ではなく局面依存。 |
| K-HVC-G-006 | H-SANKI-G-01 | SANKI（FY2012–FY2025 年次連結） | SANKI | returned | SANKI-general-validation | 受注成長が1〜2年遅れて売上・利益成長に表れるという予測に対し、ラグ相関はほぼゼロ（ラグ1年r=0.08、ラグ2年r=−0.09）。 |
| K-HVC-G-007 | H-SANKI-G-03 | SANKI（大株主の状況 2015/2026、houjin.jp） | SANKI | returned | SANKI-general-validation | 「三井系との資本的接続を維持」に対し、旧三井生命（大樹生命）の持株は9.45%→5.70%に低下し筆頭から外れ、三井物産は大株主に含まれない。 |
| K-HVC-G-009 | H-SANKI-G-03 | SANKI（機械システム FY2020–H1 FY2026） | SANKI | returned | SANKI-general-validation | 機械システムは6期連続赤字でも再編されず、2026-11の説明資料は建築設備とのシナジー（施工ロボット）を強調。赤字・社長交代が再編につながるという推論の基準率は低い。 |
| K-XG-002 | H-HVC-G-008 | 総合建設5社 FY2021〜FY2023（RUN-XG-02） | TAKASAGO,SANKI,SHINRYO | returned | TAKASAGO-general-validation,SANKI-general-validation,SHINRYO-general-validation | 空調設備の粗利率が上昇し始めたFY2023に、同じ建設需要局面にある総合建設5社の利益率はトラフ（FY2020→FY2023で−0.1〜−8.2pt）にあり、クラスタ平均の標準化変化はGCN−0.8、HVC+0.6と逆符号だった。「業界共通の需給逼迫局面」は建設業全体の採算を同時に押し上げたのではなく、専門工事層に限られ、元請からの価格転嫁（層間の再配分）を含む可能性がある。H-HVC-G-008の「業界」の範囲と、上昇の一部が元請負担の裏側である可能性を検証すること。 |
| K-XG-006 | H-HVC-G-009 | 清水（中計2024-2026）・大林（中計2022の再エネ投資） | TAKASAGO,SANKI | returned | TAKASAGO-general-validation,SANKI-general-validation | 受注産業でも、総合建設は成長投資を経過按分0.72〜0.98で実行している。低実行の反復は「受注産業」「上場設備工事」一般ではなく、投資の受け皿（不動産開発・再エネ）を持たない資産軽量企業の条件付きの現象である可能性がある（H-XG-03）。高砂・三機の計画値に含まれるM&A枠と案件パイプラインの有無を確認すること。 |
| K-XG-010 | H-HVC-G-002 | エクシオ FY2022（RUN-XG-03） | TAKASAGO,SANKI,SHINRYO | returned | TAKASAGO-general-validation,SANKI-general-validation,SHINRYO-general-validation | エクシオは単体売上−5.1%の年に単体人員を−8.2%（4,194→3,851人）減らした（理由未開示）。グループ内の配置換え・分社があれば本体人員は粘着的でなくなり、反証条件「売上減少年に人員を3%以上削減」が境界変更で満たされうる。人員の粘着性の検定は、グループ内の境界変更を除いた系列（または連結）で行うこと。 |
