# 証拠パック｜SANKI｜general（正本台帳からの自動生成・引用は各レコードIDで行う）

## 法人同定

```json
{
 "status": "unverified",
 "legal_name": null,
 "legal_name_en": null,
 "corporate_number": null,
 "securities_code": null,
 "listed": null,
 "established": null,
 "headquarters": null,
 "boundaries": [],
 "consolidation_notes": null,
 "single_source_fields": null,
 "verification_issues": null,
 "source_ids": []
}
```

## 資料（13）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-017 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-12-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 1961.T (Sanki Engineering Co., Ltd.) | https://query1.finance.yahoo.com/v8/finance/chart/1961.T?range=max&interval=1mo&events=div,split |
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

## 査読記録の範囲と限界（12）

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

## 主張（59）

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

## 数値（87）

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

## 仮説（全版・全状態 3）

- **H-SANKI-G-01** v1 状態=candidate 置換元=- 作成=SANKI-general-W1 企業=SANKI
  - 主張：三機工業の連結利益水準は、建築設備事業の受注残（大型・長工期案件）と粗利率の積で決まり、機械システム・環境システムは利益への寄与が小さく変動が小さい二層構造である。
  - 予測：建築設備の受注増は1〜2年遅れて売上・利益増に表れる; 機械システム・環境システムのセグメント利益は連結利益の10%未満にとどまる; 資機材・労務費高騰期に建築設備の利益率が先に低下する ／ 反証条件：機械システムまたは環境システムのセグメント利益が3期連続で連結の15%を超える、または建築設備の繰越受注が増加しても2年後の売上・利益が増えない
- **H-SANKI-G-02** v1 状態=candidate 置換元=- 作成=SANKI-general-W1 企業=SANKI
  - 主張：三機工業の公式な資本配分方針（成長投資・自己株式取得）と実際の配分は乖離しやすく、手元資金は株主還元（配当・自己株式）と運転資本に先に配分される。
  - 予測：MTP2027期間の累計成長投資は計画500億円を下回る（FY2027終了時に400億円未満）; 増配は継続しDOE5%以上が維持される; M&A案件が実現した年に成長投資額が段階的に増える ／ 反証条件：FY2027までに成長投資累計が400億円以上、または自己株式取得が1,200万株程度に到達
- **H-SANKI-G-03** v1 状態=candidate 置換元=- 作成=SANKI-general-W1 企業=SANKI
  - 主張：三機工業は歴史的に三井系（創立時の三井物産機械部、筆頭株主、社外役員、現社長）との接続を外部資源・規律の経路として維持しており、2026年の三井物産出身社長への交代は事業ポートフォリオ（特に赤字の機械システム）見直しの前触れである。
  - 予測：2026〜2028年に機械システム事業の再編・撤退・提携・統合のいずれかが開示される; 新社長下の執行役員にコーポレート/DX出身者の比率が上がる; 社外取締役に三井系出身者の交代が生じない ／ 反証条件：2028年3月までに機械システム事業の再編が開示されず、執行役員人事が営業・施工出身者のみで維持される

## 検証（0）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|

## 転用（0）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|

## 反例（0）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
