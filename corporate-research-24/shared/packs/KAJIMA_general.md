# 証拠パック｜KAJIMA｜general（正本台帳からの自動生成・引用は各レコードIDで行う）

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

## 資料（15）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-013 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 1812.T (Kajima Corporation) | https://query1.finance.yahoo.com/v8/finance/chart/1812.T?range=max&interval=1mo&events=div,split |
| S-KAJIMA-G-001 | securities_report | 鹿島建設株式会社（EDINET提出） | 2026-06-24 | FY2025 (2025-04-01〜2026-03-31) | partial | S-KAJIMA-E-001 | 鹿島建設 有価証券報告書 第129期（2025年4月〜2026年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YGGI.pdf |
| S-KAJIMA-G-002 | securities_report | 鹿島建設株式会社（EDINET提出） | 2017-06 | FY2016 (2016-04-01〜2017-03-31)；経営指標はFY20 | partial |  | 鹿島建設 有価証券報告書 第120期（平成28年4月〜平成29年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100AF55.pdf |
| S-KAJIMA-G-003 | securities_report | 鹿島建設株式会社（EDINET提出） | 2022-06 | FY2021 (2021-04-01〜2022-03-31)；経営指標はFY20 | partial | S-KAJIMA-E-004 | 鹿島建設 有価証券報告書 第125期（2021年4月〜2022年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100OBLA.pdf |
| S-KAJIMA-G-004 | securities_report | 鹿島建設株式会社（EDINET提出） | 2019-06 | FY2018 (2018-04-01〜2019-03-31) | partial |  | 鹿島建設 有価証券報告書 第122期（2018年4月〜2019年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100G4O0.pdf |
| S-KAJIMA-G-005 | securities_report | 鹿島建設株式会社（EDINET提出） | 2024-06 | FY2023 (2023-04-01〜2024-03-31) | partial | S-KAJIMA-E-008 | 鹿島建設 有価証券報告書 第127期（2023年4月〜2024年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100TP3I.pdf |
| S-KAJIMA-G-006 | corporate_history | 鹿島建設株式会社 | None | 1840〜2020 | full | S-KAJIMA-E-010 | 鹿島 沿革（企業情報） | https://www.kajima.co.jp/prof/history/ |
| S-KAJIMA-G-007 | recruitment | 鹿島建設株式会社 | None | 2026〜2028年入社向け | partial |  | 鹿島 新卒採用サイト トップ（職種一覧） | https://www.kajima.co.jp/prof/recruit/new/ |
| S-KAJIMA-G-008 | government | 国土交通省関東地方整備局建政部 | 2026-10-23 | 2026-10〜2027-03 | full |  | 建設業者に対する監督処分について（令和8年10月23日） | https://www.ktr.mlit.go.jp/kisha/kisha_03814.pdf |
| S-KAJIMA-G-009 | diet_record | 国立国会図書館 国会会議録検索システム | 2018-02-08 | 2018-02 | partial | S-SHIMIZU-G-006 | 第196回国会 衆議院予算委員会 2018年2月8日 発言（リニア中央新幹線工事の談合疑惑） | https://kokkai.ndl.go.jp/txt/119605261X00820180208/398 |
| S-KAJIMA-G-010 | diet_record | 国立国会図書館 国会会議録検索システム | 2018-01-30 | 2018-01 | partial | S-SHIMIZU-G-007 | 参議院 議院運営委員会 2018年1月30日 発言（スーパーゼネコン4社の談合疑惑への言及） | https://kokkai.ndl.go.jp/txt/119614024X00420180130/71 |
| S-KAJIMA-G-011 | news | NetIB-News（データ・マックス） | 2021-03-16 | 1840〜2021 | partial |  | 【企業研究】鹿島の創業家物語 女系家族への大政奉還は「ジ・エンド」（前） | https://data-max.co.jp/article/40641 |
| S-KAJIMA-G-012 | corporate_history | CiNii Research（鹿島建設 2022刊） | 2022 | 社史書誌（1971・1980・2003・2022刊の4系列） | metadata_only |  | 鹿島建設社史2001年-2020年（書誌記録） | https://cir.nii.ac.jp/crid/1970023484919926086 |
| S-KAJIMA-G-013 | news | coki.jp | 2026 | 2026-01〜2026-06 | metadata_only |  | 鹿島 社長急逝・後任人事に関する報道（検索結果で存在のみ確認） | https://coki.jp/article/column/67577/ |
| S-KAJIMA-G-014 | government | 公正取引委員会 | 2020-12-22 | 2020-12 | not_retrieved | S-SHIMIZU-E-017 | 公正取引委員会 排除措置命令・課徴金納付命令報道発表（2020-12-22） | https://www.jftc.go.jp/houdou/pressrelease/2020/dec/201222.html |

## 査読記録の範囲と限界（14）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-KAJIMA-G-001 | S-KAJIMA-G-001 | partial | 186頁中の上記範囲のみ。関係会社一覧・財務諸表本体・注記の大半・ガバナンス詳細（取締役会活動回数等）・サステナビリティ詳細は未読。離職率の数値は抽出できず（「離職状況及び対応」の記載行のみ確認）。会社自己報告で独立性は低い。 |
| R-KAJIMA-G-002 | S-KAJIMA-G-002 | partial | 経営方針・役員の詳細・ガバナンス・リスク記載は未読。FY2015(平成27年度)単独の有報(第119期)は未取得で、第120期内の比較表で代替。 |
| R-KAJIMA-G-003 | S-KAJIMA-G-003 | partial | セグメント利益表は期間の特定が不十分なため採用せず。その他未読。 |
| R-KAJIMA-G-004 | S-KAJIMA-G-004 | excerpt | その他は未読。 |
| R-KAJIMA-G-005 | S-KAJIMA-G-005 | excerpt | その他は未読。 |
| R-KAJIMA-G-006 | S-KAJIMA-G-006 | full | 会社公式の自己叙述であり、失敗・危機の記述は少ない（選択バイアス）。年表は主要事項の抜粋。curlで取得（WebFetchは403）。 |
| R-KAJIMA-G-007 | S-KAJIMA-G-007 | partial | 研修・初期配属・配属ルールの詳細ページは未取得。 |
| R-KAJIMA-G-008 | S-KAJIMA-G-008 | full | 取引・受注への影響額は記載なし。 |
| R-KAJIMA-G-009 | S-KAJIMA-G-009 | excerpt | 質問者の主張であり事実認定ではない。会議録全体は未読。 |
| R-KAJIMA-G-010 | S-KAJIMA-G-010 | excerpt | 全体未読。 |
| R-KAJIMA-G-011 | S-KAJIMA-G-011 | partial | 前編のみ。2021年時点の記事で、中・後編と最新状況は未確認。報道機関の解釈を含み、検証は有報等で別途要。 |
| R-KAJIMA-G-012 | S-KAJIMA-G-012 | metadata | 本文は未読（図書館資料）。次段階で参照要。 |
| R-KAJIMA-G-013 | S-KAJIMA-G-013 | metadata | 記事本文は開かず。事実認定には使わず、有報の役員経歴で確認できた範囲（2026-01会長兼社長就任）のみ採用。死去の事実・日付は未確認扱い。 |
| R-KAJIMA-G-014 | S-KAJIMA-G-014 | metadata | 未取得。排除措置命令の事実は有報の訴訟注記で確認。課徴金額は未確認。 |

## 主張（65）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-KAJIMA-G-001 | fact | 1840〜1947 | history | 当社の創業は1840(天保11)年の鹿島岩吉による「大岩」の店で、1880(明治13)年に鹿島組を名乗って鉄道請負に転身、1930(昭和5)年3月に資本金300万円で株式会社鹿島組を設立、1947年12月に鹿島建設株式会社へ改称した。 | S-KAJIMA-G-001@【沿革】(support); S-KAJIMA-G-006@1840〜1947年の年表(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-002 | fact | 1880〜1930 | history,business | 1880年の鉄道請負進出以降、鉄道・水力発電・ダムなどの土木を手掛け、大正期に建築分野を拡充して総合建設業の基礎を確立した。1899年に台湾・朝鮮での海外工事を開始している。 | S-KAJIMA-G-001@【沿革】冒頭(support); S-KAJIMA-G-006@1880〜1924年(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-003 | fact | 1912〜2015 | history,leaders | 社長・会長の交代は、1912年鹿島精一組長、1938年鹿島守之助社長、1957年鹿島卯女社長、1966年渥美健夫社長、1978年石川六郎社長（鹿島昭一副会長）、1984年鹿島昭一社長、1990年宮崎明社長、1996年梅田貞夫社長、2005年中村満義社長、2015年押味至一社長の順と年表に記載される。 | S-KAJIMA-G-006@1912〜2015年の人事記載(support) | 年表は主要事項の抜粋で、各人の出身部門・同族関係の記載はない。 |
| C-KAJIMA-G-004 | interpretation | 1912〜2021 | history,leaders,governance | 創業家は本家の鹿島家と分家（渥美・石川・平泉）から成るとされ、婿養子による承継が続いた。2021年のトップ人事で渥美氏が退任し創業一族の役員は2名となり、社長は5代続けて非同族となる、と報じられている。 | S-KAJIMA-G-011@前編本文(support) | 前編のみ未検証の報道。同族関係の確定には有報の大株主・役員の続柄等の追加確認が必要。 |
| C-KAJIMA-G-005 | fact | 1949 | history,technology | 1949(昭和24)年に建設業界初の研究所として鹿島建設技術研究所を設立した（社内沿革の自己叙述）。 | S-KAJIMA-G-006@1949年(support) | 「業界初」は会社の自己主張で独立確認なし。 |
| C-KAJIMA-G-006 | fact | 1950〜1986 | history,business | 戦後は1950年にモリソン＝クヌードセン社（米）と沖縄工事で提携してJV方式に先鞭をつけ、1954年に賠償第一号工事（ビルマ）で海外工事へ進出、1964年にロサンゼルスにKAJIMA INTERNATIONAL、1986年にKAJIMA USAを発足させた。 | S-KAJIMA-G-006@1950〜1986年(support); S-KAJIMA-G-001@【沿革】1986年カジマ ユー エス エー設立(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-007 | fact | 1963〜1981 | history,business | 1963年に年間受注高世界第一位(1,368億円)、1968年に霞が関ビルディング完成、1981年に業界初の受注高1兆円を達成と年表にある。 | S-KAJIMA-G-006@1963・1968・1981年(support) | 「世界第一位」は会社の自己叙述。 |
| C-KAJIMA-G-008 | fact | 1978〜1982 | history,culture | 1978年にTQCを導入し、1982年にデミング賞実施賞を受賞した。 | S-KAJIMA-G-006@1978・1982年(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-009 | fact | 2005〜2017 | history,governance | 2005年に執行役員制度を導入し、同年に東京土木支店・東京建築支店・海外支店を開設して東京支店を分離、2017年には海外土木支店を廃止して本社直轄の海外土木事業部を新設した。 | S-KAJIMA-G-001@【沿革】2005年・2017年(support); S-KAJIMA-G-006@2005年(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-010 | fact | 1961〜2022 | history,market | 1961年に東京・大阪証券取引所、1962年に名古屋証券取引所へ上場し、2022年4月に東証プライム・名証プレミアへ移行した。 | S-KAJIMA-G-001@【沿革】(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-011 | fact | 1984〜2022 | history,business | 2010年3月に鹿島道路を株式交換で完全子会社化、1984年に鹿島リース、1985年に鹿島建物総合管理、2022年8月にイートンリアルエステートを設立した。 | S-KAJIMA-G-001@【沿革】(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-012 | fact | FY2025 | business | 当社グループは当社、子会社219社、関連会社106社で構成され、土木・建築・開発事業等・国内関係会社・海外関係会社の5セグメントで開示している。 | S-KAJIMA-G-001@【事業の内容】(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-013 | fact | FY2025 | business | 国内関係会社（鹿島道路、ケミカルグラウト、クリマテック、イリア等の専門工事、鹿島リース、鹿島建物総合管理など）の事業の一部は当社が発注しており、グループ内取引が存在する。 | S-KAJIMA-G-001@【事業の内容】(4)(support) | 取引額は本文範囲では未確認。 |
| C-KAJIMA-G-014 | fact | FY2025 | business,finance | FY2025のセグメント売上高(外部)は土木4,308億円、建築1兆1,809億円、開発事業等927億円、国内関係会社2,711億円、海外関係会社1兆918億円、セグメント利益は土木767億円、建築833億円、開発176億円、国内関係358億円、海外267億円、連結営業利益2,408億円。 | S-KAJIMA-G-001@セグメント情報 当連結会計年度(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-015 | estimate | FY2015〜FY2025 | business,finance | 海外関係会社の外部売上構成比はFY2015(2016-03期)の21.1%、FY2016の22.0%から、FY2025の35.6%へ上昇した（算出値）。一方、FY2025の海外セグメント利益は営業利益合計の約11%にとどまる。 | S-KAJIMA-G-002@セグメント情報 FY2015・FY2016(support); S-KAJIMA-G-001@セグメント情報 FY2025(support) | 比率は当方の算出値。セグメント間取引・調整額を無視。 |
| C-KAJIMA-G-016 | fact | FY2015〜FY2025 | business,finance | 土木事業のセグメント利益は、FY2015の288億円、FY2016の360億円、FY2024の357億円から、FY2025は767億円へ増加した。 | S-KAJIMA-G-002@セグメント利益 FY2015・FY2016(support); S-KAJIMA-G-001@セグメント利益 FY2024・FY2025(support) | FY2025の増加要因（工事採算か一過性か）は未確認。 |
| C-KAJIMA-G-017 | fact | FY2025 | business | 重点分野「生産施設」で半導体・自動車関連を含め4,000億円以上を受注し、国内建設事業を深める戦略の成果として開示している。 | S-KAJIMA-G-001@【経営方針】②成長戦略1)(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-018 | fact | 2015〜FY2025 | business,finance | 成長領域として流通倉庫開発事業を米国から欧州・東南アジア・豪州へ展開しており、倉庫開発床面積は2015年以降の累計で745万㎡に達したとされる。国内賃貸物件は57棟で入居率95%。 | S-KAJIMA-G-001@【経営方針】②成長戦略2)(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-019 | fact | FY2025 | business,finance | 開発事業では共同事業者を招聘して外部資金を活用し、事業リスク低減と資本効率向上を図る方針を実行している。 | S-KAJIMA-G-001@【経営方針】②成長戦略2)・⑤投資計画(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-020 | fact | FY2026予想 | business,finance | 2027年3月期予想は売上高2.9兆円（減収）、営業利益2,000億円、親会社株主純利益1,700億円（中計目標1,300億円以上を大幅に上回る）、売上総利益率は土木20.4%・建築12.0%を予想する。 | S-KAJIMA-G-001@【経営方針】(6)目標とする経営指標(support) | 予想値であり実績ではない。 |
| C-KAJIMA-G-021 | fact | FY2014〜FY2016 | finance,history | 連結経常利益は平成27年3月期（FY2014）214億円（経常利益率約1.3%）から、翌FY2015に1,134億円、FY2016に1,634億円へ急増し、売上高の伸びは1.7兆円→1.8兆円（+7.6%/2期）にとどまった。 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1)(support) | 要因（採算改善・労務/資材・不動産等）は本文範囲では未確認。 |
| C-KAJIMA-G-022 | fact | FY2012〜FY2025 | finance | 自己資本比率は平成25年3月期(FY2012)の19.0%から、FY2016 27.5%、FY2020 40.4%を経てFY2025は39.0%となった。 | S-KAJIMA-G-002@(1)連結経営指標等(support); S-KAJIMA-G-003@(1)連結経営指標等(support); S-KAJIMA-G-001@(1)連結経営指標等(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-023 | fact | FY2012〜FY2025 | finance,market | 1株当たり配当は5円(FY2012-14)→12円(FY2015)→20円(FY2016)と推移し、配当性向は59.6%・103.5%・64.7%・32.0%・25.4%(FY2012〜FY2016)、FY2021〜FY2025は40.2%〜48.2%（FY2025は46.5%）で、現行方針は配当性向40%を目安とする。 | S-KAJIMA-G-002@(1)主要指標 配当(support); S-KAJIMA-G-001@(1)主要指標・【配当政策】(support) | FY2017前後に株式併合とみられる変化があり（EPSの水準変化）、1株あたり値は直接比較不可。併合の実施は本調査範囲で未確認。 |
| C-KAJIMA-G-024 | fact | FY2016・FY2025 | finance | 設備投資額は、FY2016がグループ全体で294億円、FY2025が610億円（当社340億円、国内関係149億円、海外関係141億円）で、いずれも賃貸事業用不動産が中心である。 | S-KAJIMA-G-002@【設備投資等の概要】(support); S-KAJIMA-G-001@【設備投資等の概要】(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-025 | fact | FY2024〜FY2026計画 | finance,business,technology | 中期経営計画(2024〜2026)の3年投資総額は1兆1,600億円（策定時から400億円減）、ネット投資額は4,900億円で、内訳はR&D600億円、デジタル600億円、戦略的投資枠800億円、業務用不動産等700億円、国内開発2,800億円（回収1,300億円）、海外開発6,100億円（回収5,400億円、ネット700億円）。 | S-KAJIMA-G-001@【経営方針】⑤投資計画(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-026 | fact | FY2024〜FY2026 | finance,market | 財務戦略の更新として、ROE13.3%（株主資本コスト約8%）、D/Eレシオ0.7倍程度の維持、配当性向40%目安、政策保有株式を2027年3月期末までに連結純資産の20%未満とする目標（3年売却額900億円程度）、FY2026に400億円の自己株式取得と発行済株式の約5%の消却を示した。 | S-KAJIMA-G-001@【経営方針】財務戦略の更新(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-027 | fact | FY2025 | finance | FY2025の営業CFは1,146億円、投資CF△465億円、財務CF△305億円、期末現金392,273百万円で、財務CFには配当540億円と自己株式取得200億円が含まれる。政策保有株式の売却額は210億円。 | S-KAJIMA-G-001@(1)主要指標・【経営者による分析】(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-028 | fact | FY2025 | finance | FY2025の親会社株主純利益は1,773億円（前期1,258億円）で過去最高益、中計3年累計は計画3,500億円程度から4,700億円以上に上振れる見通しとされる。 | S-KAJIMA-G-001@(1)主要指標・【経営方針】財務戦略(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-029 | fact | FY2025 | finance,business,employment | サプライチェーン強化に1,000億円程度を充当し、工事代金の現金比率を高める支払早期化、建設技能者向けポイントサービス、手当・報奨金拡充を実施している。 | S-KAJIMA-G-001@【経営方針】財務戦略更新ポイント・成果(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-030 | fact | FY2021〜FY2025 | finance | 営業CFは年度による振れが大きく（FY2021 302億円、FY2022 △291億円、FY2023 1,237億円、FY2024 306億円、FY2025 1,146億円）、売上高・利益の伸びと同調しない。 | S-KAJIMA-G-001@(1)連結経営指標等(support) | 運転資本・開発事業支出の内訳は未精査。 |
| C-KAJIMA-G-031 | fact | FY2017〜FY2025 | finance | 連結経常利益は、FY2017の1,797億円をピークにFY2020の1,397億円まで減少し、FY2025に2,404億円へ水準を切り上げた。売上高は同期間に1.83兆円→3.07兆円。 | S-KAJIMA-G-003@(1)連結経営指標等(support); S-KAJIMA-G-001@(1)連結経営指標等(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-032 | fact | 2000-01〜2026-12 | market | 1812.Tの月次株価は2000-01の560円から2026-12-04の4,707円（配当抜き年率換算約8.25%）、最大下落率は2005-12〜2009-10の-78.3%である。 | S-CORE-013@M-CORE-049..052(support) | 既存CORE集計の引用。分割・併合調整後の値。 |
| C-KAJIMA-G-033 | fact | FY2012〜FY2025 | market,finance | 株価収益率(PER)はFY2012の11.4倍、FY2014の38.3倍（利益低水準）、FY2022の7.0倍、FY2025の15.6倍と変動し、直近2年で評価倍率が上昇した。有報は株価上昇を利益成長と株主還元への評価と認識している。 | S-KAJIMA-G-002@(1)主要指標(support); S-KAJIMA-G-001@(1)主要指標・【経営方針】現状分析(support) | 期末株価基準。 |
| C-KAJIMA-G-034 | fact | FY2016・FY2025 | market,governance | 大株主は信託口（日本マスタートラスト15.20%、日本カストディ7.07%）、個人株主3.39%、社員持株会1.84%、公益財団法人鹿島学術振興財団1.55%の順で、FY2016時点も信託口・個人（2.99%）・社員持株会1.74%・同財団1.37%が上位であった。 | S-KAJIMA-G-001@【大株主の状況】(support); S-KAJIMA-G-002@【大株主の状況】(support) | 個人株主と創業家の関係は有報本文では特定されず（未確認）。自己株式除く比率。 |
| C-KAJIMA-G-035 | fact | 2026 | leaders,governance | 2026年6月26日の株主総会後に桐生雅文氏（1984年入社、東京建築支店の新日比谷プロジェクト所長・建築部長、2021年執行役員、2024年常務・横浜支店長、2026年4月副社長）が代表取締役社長に就任する予定と有報に記載され、同年10月の国交省文書でも代表者として記載される。 | S-KAJIMA-G-001@【役員の状況】株主総会後の一覧(support); S-KAJIMA-G-008@処分対象業者 代表者(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-036 | fact | 2015〜2026 | leaders | 押味至一氏（1974年入社、建築管理本部長・関西支店長を経て2015年社長、2021年会長）は2026年1月に代表取締役会長兼社長兼社長執行役員となり、総会後に代表取締役会長に戻る予定。 | S-KAJIMA-G-001@【役員の状況】(support) | 2026年1月の兼務の理由は有報該当範囲に記載なし。 |
| C-KAJIMA-G-037 | interpretation | 2026-01〜2026-06 | leaders,governance | 2026年1月に会長が社長を兼務する異例の体制となり、2026年4月に後任が副社長へ昇格、6月に社長就任という経過を取っている。社長交代の経緯は検索結果上は急逝とされるが記事本文は未確認。 | S-KAJIMA-G-001@【役員の状況】2026年1月(support); S-KAJIMA-G-013@検索結果の要約のみ(context) | 死去の事実は未確認。 |
| C-KAJIMA-G-038 | interpretation | 2026 | leaders,governance | 業務執行取締役・副社長級の経歴は、建築（社長、東京建築支店等）、土木（土木管理本部長）、海外（米国現地法人社長・海外事業本部長を経た副社長）、営業、総務・経営企画・安全環境、財務・監査と複数系統に分かれ、建築・土木の双方が執行の中核を占める。 | S-KAJIMA-G-001@【役員の状況】経歴欄(support) | 個別経歴の読み取りに基づく定性的整理。 |
| C-KAJIMA-G-039 | fact | 2026 | governance,technology | 執行役員の担当には、土木管理本部、建築管理本部、建築設計本部、開発事業本部、営業本部、海外事業本部、エンジニアリング事業本部、研究技術開発担当（専務）、技術研究所長（執行役員）、デジタル推進室等が並ぶ。 | S-KAJIMA-G-001@【役員の状況】執行役員一覧(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-040 | fact | 2026 | governance | 取締役は社外取締役5名を含む11名（任期1年）、監査役は社外3名を含む5名。社外取締役の経歴は元外務省大使、元IHI会長、元三井物産会長、元検事長、経営コンサルタントなど。2026年6月の総会で監査等委員会設置会社へ移行し、取締役14名中社外7名とする議案を提出した。 | S-KAJIMA-G-001@【コーポレート・ガバナンスの状況】・【役員の状況】(support) | 総会での可決結果は本調査範囲で未確認。 |
| C-KAJIMA-G-041 | fact | 2026 | governance | 取締役・監査役の候補指名では「人事委員会」で基本的な考え方等を協議し、取締役会がその助言・提言を踏まえて決定する。役員のうち女性比率は18.7%（16名中3名）。 | S-KAJIMA-G-001@【コーポレート・ガバナンスの状況】・【役員の状況】(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-042 | fact | 2018〜2026-06 | external,supplement,governance | リニア中央新幹線の品川・名古屋駅新設工事に関する独禁法違反事件で、当社と社員は2018-03-23に起訴され、2021-03-01に東京地裁が罰金2億5,000万円（社員は執行猶予付き有罪）、2023-03-02に控訴棄却、上告。公取委からは2020-12-22に排除措置命令を受け、取消訴訟は2024-06に棄却、2025-05に控訴棄却、上告・上告受理申立て中と有報（2026-06）に記載。 | S-KAJIMA-G-001@訴訟等に関する注記（独占禁止法違反事件）(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-043 | fact | 2026-09〜2027-03 | external,supplement,governance,culture | 国交省関東地方整備局は2026-10-23、同事件につき当社の刑が2026年9月19日に確定したとして建設業法に基づき民間の土木工事業の営業停止120日（2026-11-07〜2027-03-06）を命じた。 | S-KAJIMA-G-008@本文・処分理由(support) | 公共工事・建築への影響や受注額への影響は記載なし。 |
| C-KAJIMA-G-044 | interpretation | 2018〜2026 | governance,culture,supplement | 有報（2026-06）は当社が無罪を主張し「競争が存在しない状況」だったと一貫して主張してきたと記し、同時に事業等のリスクで法令違反による刑事・行政処分のリスクとコンプライアンス教育を挙げていた。その後に刑が確定し行政処分が行われた。 | S-KAJIMA-G-001@訴訟等注記・【事業等のリスク】(support); S-KAJIMA-G-008@処分理由(support) | 法的主張と結果の対比であり、倫理的評価は行わない。 |
| C-KAJIMA-G-045 | fact | 2018-01〜2018-02 | external,supplement | 2018年2月の衆院予算委員会で議員が、4社への家宅捜索とリニア工事の受注が各社に分かれている（鹿島3件）旨を指摘し、同年1月の参院議運でも4社の談合疑惑に言及があった（質問者の主張）。 | S-KAJIMA-G-009@発言/398・/404(support); S-KAJIMA-G-010@発言/71(support) | 発言内容は事実認定ではない。 |
| C-KAJIMA-G-046 | fact | FY2025 | external,culture,governance | 事業等のリスクとして、建設業法・独禁法等の法令違反による刑事・行政処分、2024年4月からの時間外労働上限規制への対応（集約化・デジタル化・人員配置・必要工期を考慮した見積）、重大な人身・品質事故を挙げている。 | S-KAJIMA-G-001@【事業等のリスク】(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-047 | fact | FY2025 | external,business | 当社は国内建設市場を高水準の需要が継続する一方で需給ひっ迫が常態化し、構造的な労働力不足と建設コスト上昇が根幹の課題と認識している。 | S-KAJIMA-G-001@【経営方針】(4)経営環境(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-048 | fact | FY2016〜FY2025 | employment,young,mid,senior | 提出会社の従業員数は、FY2016 7,611人（平均43.9歳・勤続18.3年・年間給与947万円）、FY2021 8,080人（44.1歳・18.3年・1,128万円）、FY2025 8,959人（41.2歳・15.7年・1,245万円、前年比+5.1%）。 | S-KAJIMA-G-002@【従業員の状況】(support); S-KAJIMA-G-003@【従業員の状況】(support); S-KAJIMA-G-001@【従業員の状況等】(support) | 平均年間給与は賞与・基準外を含む。 |
| C-KAJIMA-G-049 | fact | FY2016〜FY2025 | employment,business | 連結従業員は16,422人(FY2016)から21,170人(FY2025)へ増加し、海外関係会社が4,369人から6,599人、国内関係会社が4,442人から5,612人、建築事業が5,003人から6,086人に増えた。 | S-KAJIMA-G-002@【従業員の状況】(1)(support); S-KAJIMA-G-001@【従業員の状況】①(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-050 | inference | FY2016〜FY2025 | employment,young,mid | 提出会社の平均年齢・平均勤続の低下（43.9歳→41.2歳、18.3年→15.7年）と従業員数増加（7,611→8,959人）は、直近約10年の採用増による構成の若返りと整合する（推論）。 | S-KAJIMA-G-002@【従業員の状況】(support); S-KAJIMA-G-001@【従業員の状況等】(support) | 年齢別分布・入社年次別採用数は未取得で、中途採用・出向の影響は不明。 |
| C-KAJIMA-G-051 | fact | FY2025 | employment,culture | 社員組合は1946年6月に結成され、2026年3月31日の組合員は8,030人（提出会社従業員8,959人に対して）。結成以来円満に推移とされる。 | S-KAJIMA-G-001@【従業員の状況等】③(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-052 | fact | FY2025 | employment,senior,young,mid,culture | 人材戦略は「人材確保」「人材開発・育成」「エンゲージメント向上」の3本柱で、専門性の高い人材と管理人材の育成、現場の知を持つシニア人材を技術・技能・企業文化の継承に不可欠な人的資本と位置づけ支援を拡充するとしている。 | S-KAJIMA-G-001@【従業員の状況等】(1)人材戦略(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-053 | fact | FY2023〜FY2025 | employment,mid | 総合職女性採用比率は21.1%(2023)→23.2%→22.2%→27.1%(2026年度)、女性管理職比率は2.2%→2.6%→2.9%→3.5%と推移し、目標は2028年度に総合職採用の女性比率30%、2035年度に女性管理職10%。男女賃金差異（女性/男性）は全労働者58.2%、正規雇用60.0%で、同一労働の差ではなく採用区分・等級構成の差によると説明している。 | S-KAJIMA-G-001@【従業員の状況等】指標・⑤(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-054 | fact | FY2022〜FY2025 | employment,culture | 男性社員の育児休業等取得率は64.3%(2022)→92.2%→91.2%→94.3%(2025)、30日以上取得率は31.9%→62.3%。エンゲージメントスコア（25点満点）は17.45(2023)→17.65→17.98(2025)。 | S-KAJIMA-G-001@【従業員の状況等】指標(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-055 | fact | 2026〜2028年入社向け | young,employment | 新卒採用サイトの職種一覧は事務系、土木系、建築技術系、建築設計系、設備技術系、設備設計系、エンジニアリング系、環境系、機電系、数理(情報)系、開発系で、総合職と専門職（建築技術系・設備技術系）の採用区分があり、「研修・キャリア」ページが存在する。 | S-KAJIMA-G-007@職種一覧・採用情報メニュー(support) | 配属・研修・ローテーションの具体的内容は未確認。 |
| C-KAJIMA-G-056 | fact | FY2025 | employment,market,senior | 一定の職務等級以上の従業員を対象に、信託を用いた株式交付型のインセンティブ・プランを導入しており、社員持株会も大株主上位（1.84%）にある。 | S-KAJIMA-G-001@【従業員の状況等】④・【大株主の状況】(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-057 | fact | FY2025 | mid,young,business | 提出会社従業員の所在は本社2,452人、東京建築支店1,467人、東北521人、横浜566人、関東545人、東京土木503人などで、本社・東京圏に多く配置される。 | S-KAJIMA-G-001@【主要な設備の状況】(1)提出会社(support) | 一部支店のみ抽出。 |
| C-KAJIMA-G-058 | fact | FY2025 | culture | 経営理念は「科学的合理主義と人道主義に基づく創造的な進歩と発展」。人材戦略では「人道主義」に基づく家族的な社風を価値創造の源泉の一つとして挙げる。 | S-KAJIMA-G-001@【経営方針】(1)・【従業員の状況等】(1)(support) | 理念の記述と実態の一致は別途検証要。 |
| C-KAJIMA-G-059 | fact | FY2025 | culture,external | 安全衛生・環境・品質を企業経営の根幹とする基本方針を定め、重大な人身事故・品質事故は信用毀損・損害賠償・工程遅延につながるリスクとして管理している。 | S-KAJIMA-G-001@【経営方針】(1)・【事業等のリスク】②(support) | 労災・事故の実績数値は未取得。 |
| C-KAJIMA-G-060 | fact | FY2016〜FY2025 | technology,finance | 研究開発費は、FY2016 82億円、FY2018 139億円、FY2021 173億円、FY2023 207億円、FY2025 242億円と増加した。 | S-KAJIMA-G-002@【研究開発活動】(support); S-KAJIMA-G-004@【研究開発活動】(support); S-KAJIMA-G-003@【研究開発活動】(support); S-KAJIMA-G-005@【研究開発活動】(support); S-KAJIMA-G-001@【研究開発活動】(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-061 | estimate | FY2016〜FY2026計画 | technology,finance | 研究開発費の連結売上高比は約0.45%(FY2016)から約0.79%(FY2025)へ上昇した（算出値）一方、3年投資計画1.16兆円に占めるR&D投資は600億円（約5%）で、投資の大半は開発事業である。 | S-KAJIMA-G-002@R&D費・売上(support); S-KAJIMA-G-001@R&D費・投資計画(support) | 売上高はR&D費総額の開示対象と範囲が一致しない可能性。算出値。 |
| C-KAJIMA-G-062 | fact | FY2025 | technology,business | FY2025の主な技術成果は、自動化施工システムA4CSEL(4機種連携)、UHPFRC耐震補強、制震装置D3SKY-L、光ファイバセンシング、環境配慮型コンクリートCO2-SUICOM、純木質耐火集成材の木造支店ビル（社有林約5,500ha活用）、シンガポールの拠点「The GEAR」における自然換気活用（ASHRAE Technology Awards最優秀賞）。 | S-KAJIMA-G-001@【研究開発活動】・【経営方針】②3)4)(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-063 | fact | FY2025 | technology,governance | 研究組織は専務執行役員の「研究技術開発担当」と、執行役員の「技術研究所長」で構成され、技術研究所本館は東京都調布市にある。外部とは東京大学生産技術研究所、NTT東日本等との共同研究を行っている。 | S-KAJIMA-G-001@【役員の状況】・【研究開発活動】(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-064 | fact | 1971〜2022 | supplement,history | 社史は1971年（百三十年史）、1980年（百四十年の歩み）、2003年（1970-2000年）、2022年（2001-2020年）に刊行されている。 | S-KAJIMA-G-012@CiNii書誌(support) | 本文未読。 |
| C-KAJIMA-G-065 | fact | 2020-12 | supplement,external | 公正取引委員会の2020-12-22の報道発表ページは取得できなかった。排除措置命令の存在は有報の記載で確認した。 | S-KAJIMA-G-014@アクセス不可(403)(context); S-KAJIMA-G-001@訴訟等注記(support) | 課徴金額は未確認。 |

## 数値（151）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-049 | share_price_first_available_monthly_close | 2000-01-31 | 560.0 | JPY | listed share (ticker 1812.T) | S-CORE-013@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-050 | share_price_latest_monthly_close | 2026-12-04 | 4707.0 | JPY | listed share (ticker 1812.T) | S-CORE-013@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-051 | share_price_max_drawdown_monthly | 2005-12-31→2009-10-31 | -0.7834 | ratio | listed share (ticker 1812.T) | S-CORE-013@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-052 | share_price_cagr_ex_dividend | 2000-01-31〜2026-12-04 | 0.0825 | ratio/yr | listed share (ticker 1812.T) | S-CORE-013@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-KAJIMA-G-001 | net_sales | FY2012 (2012-04-01〜2013-03-31) | 1485019 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-002 | ordinary_income | FY2012 (2012-04-01〜2013-03-31) | 24633 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-003 | net_income_attributable | FY2012 (2012-04-01〜2013-03-31) | 23429 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-004 | equity_ratio | FY2012 (2012-04-01〜2013-03-31) | 19.0 | % | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-005 | net_sales | FY2013 (2013-04-01〜2014-03-31) | 1521191 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-006 | ordinary_income | FY2013 (2013-04-01〜2014-03-31) | 27006 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-007 | net_income_attributable | FY2013 (2013-04-01〜2014-03-31) | 20752 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-008 | equity_ratio | FY2013 (2013-04-01〜2014-03-31) | 20.6 | % | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-009 | net_sales | FY2014 (2014-04-01〜2015-03-31) | 1693658 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-010 | ordinary_income | FY2014 (2014-04-01〜2015-03-31) | 21365 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-011 | net_income_attributable | FY2014 (2014-04-01〜2015-03-31) | 15139 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-012 | equity_ratio | FY2014 (2014-04-01〜2015-03-31) | 23.6 | % | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-013 | net_sales | FY2015 (2015-04-01〜2016-03-31) | 1742700 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-014 | ordinary_income | FY2015 (2015-04-01〜2016-03-31) | 113376 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-015 | net_income_attributable | FY2015 (2015-04-01〜2016-03-31) | 72323 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-016 | equity_ratio | FY2015 (2015-04-01〜2016-03-31) | 25.0 | % | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-017 | net_sales | FY2016 (2016-04-01〜2017-03-31) | 1821805 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-018 | ordinary_income | FY2016 (2016-04-01〜2017-03-31) | 163438 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-019 | net_income_attributable | FY2016 (2016-04-01〜2017-03-31) | 104857 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-020 | equity_ratio | FY2016 (2016-04-01〜2017-03-31) | 27.5 | % | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-021 | net_sales | FY2017 (2017-04-01〜2018-03-31) | 1830625 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-022 | ordinary_income | FY2017 (2017-04-01〜2018-03-31) | 179716 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-023 | net_income_attributable | FY2017 (2017-04-01〜2018-03-31) | 126778 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-024 | equity_ratio | FY2017 (2017-04-01〜2018-03-31) | 32.5 | % | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-025 | net_sales | FY2018 (2018-04-01〜2019-03-31) | 1974269 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-026 | ordinary_income | FY2018 (2018-04-01〜2019-03-31) | 162901 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-027 | net_income_attributable | FY2018 (2018-04-01〜2019-03-31) | 109839 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-028 | equity_ratio | FY2018 (2018-04-01〜2019-03-31) | 36.0 | % | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-029 | net_sales | FY2019 (2019-04-01〜2020-03-31) | 2010751 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-030 | ordinary_income | FY2019 (2019-04-01〜2020-03-31) | 146645 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-031 | net_income_attributable | FY2019 (2019-04-01〜2020-03-31) | 103242 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-032 | equity_ratio | FY2019 (2019-04-01〜2020-03-31) | 36.5 | % | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-033 | net_sales | FY2020 (2020-04-01〜2021-03-31) | 1907176 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-034 | ordinary_income | FY2020 (2020-04-01〜2021-03-31) | 139729 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-035 | net_income_attributable | FY2020 (2020-04-01〜2021-03-31) | 98522 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-036 | equity_ratio | FY2020 (2020-04-01〜2021-03-31) | 40.4 | % | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-037 | net_sales | FY2021 (2021-04-01〜2022-03-31) | 2079695 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-038 | ordinary_income | FY2021 (2021-04-01〜2022-03-31) | 152103 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-039 | net_income_attributable | FY2021 (2021-04-01〜2022-03-31) | 103867 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-040 | equity_ratio | FY2021 (2021-04-01〜2022-03-31) | 40.5 | % | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-041 | net_sales | FY2022 (2022-04-01〜2023-03-31) | 2391579 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-042 | ordinary_income | FY2022 (2022-04-01〜2023-03-31) | 156731 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-043 | net_income_attributable | FY2022 (2022-04-01〜2023-03-31) | 111789 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-044 | equity_ratio | FY2022 (2022-04-01〜2023-03-31) | 38.0 | % | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-045 | net_sales | FY2023 (2023-04-01〜2024-03-31) | 2665175 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-046 | ordinary_income | FY2023 (2023-04-01〜2024-03-31) | 150112 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-047 | net_income_attributable | FY2023 (2023-04-01〜2024-03-31) | 115033 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-048 | equity_ratio | FY2023 (2023-04-01〜2024-03-31) | 38.6 | % | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-049 | net_sales | FY2024 (2024-04-01〜2025-03-31) | 2911816 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-050 | ordinary_income | FY2024 (2024-04-01〜2025-03-31) | 160663 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-051 | net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 125817 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-052 | equity_ratio | FY2024 (2024-04-01〜2025-03-31) | 36.4 | % | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-053 | net_sales | FY2025 (2025-04-01〜2026-03-31) | 3067275 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-054 | ordinary_income | FY2025 (2025-04-01〜2026-03-31) | 240420 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-055 | net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 177334 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-056 | equity_ratio | FY2025 (2025-04-01〜2026-03-31) | 39.0 | % | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-057 | operating_cash_flow | FY2021 (2021-04-01〜2022-03-31) | 30215 | 百万円 | 連結 | S-KAJIMA-G-001@(1)連結経営指標等 | J-GAAP、連結、原値 |
| M-KAJIMA-G-058 | operating_cash_flow | FY2022 (2022-04-01〜2023-03-31) | -29116 | 百万円 | 連結 | S-KAJIMA-G-001@(1)連結経営指標等 | J-GAAP、連結、原値 |
| M-KAJIMA-G-059 | operating_cash_flow | FY2023 (2023-04-01〜2024-03-31) | 123734 | 百万円 | 連結 | S-KAJIMA-G-001@(1)連結経営指標等 | J-GAAP、連結、原値 |
| M-KAJIMA-G-060 | operating_cash_flow | FY2024 (2024-04-01〜2025-03-31) | 30632 | 百万円 | 連結 | S-KAJIMA-G-001@(1)連結経営指標等 | J-GAAP、連結、原値 |
| M-KAJIMA-G-061 | operating_cash_flow | FY2025 (2025-04-01〜2026-03-31) | 114606 | 百万円 | 連結 | S-KAJIMA-G-001@(1)連結経営指標等 | J-GAAP、連結、原値 |
| M-KAJIMA-G-062 | cash_and_equivalents_end | FY2025 (2025-04-01〜2026-03-31) | 392273 | 百万円 | 連結 | S-KAJIMA-G-001@(1)連結経営指標等 | J-GAAP、連結、原値 |
| M-KAJIMA-G-063 | roe | FY2025 (2025-04-01〜2026-03-31) | 13.3 | % | 連結 | S-KAJIMA-G-001@(1)連結経営指標等 | J-GAAP、連結、原値 |
| M-KAJIMA-G-064 | per | FY2025 (2025-04-01〜2026-03-31) | 15.6 | 倍 | 連結 | S-KAJIMA-G-001@(1)連結経営指標等 | 期末株価基準 |
| M-KAJIMA-G-065 | per | FY2022 (2022-04-01〜2023-03-31) | 7.0 | 倍 | 連結 | S-KAJIMA-G-001@(1)連結経営指標等 | 期末株価基準 |
| M-KAJIMA-G-066 | dividend_per_share | FY2025 (2025-04-01〜2026-03-31) | 146.0 | 円 | 提出会社 | S-KAJIMA-G-001@(1)主要指標 | 年間（中間56円含む）。株式併合調整の有無は未確認 |
| M-KAJIMA-G-067 | dividend_payout_ratio | FY2025 (2025-04-01〜2026-03-31) | 46.5 | % | 連結 | S-KAJIMA-G-001@(1)主要指標 | J-GAAP、連結、原値 |
| M-KAJIMA-G-068 | dividend_payout_ratio | FY2016 (2016-04-01〜2017-03-31) | 25.4 | % | 連結 | S-KAJIMA-G-002@(1)主要指標 | J-GAAP、連結、原値 |
| M-KAJIMA-G-069 | capex_group | FY2025 (2025-04-01〜2026-03-31) | 61000 | 百万円 | グループ | S-KAJIMA-G-001@【設備投資等の概要】 | 億円表記610億円を百万円換算。連結調整前 |
| M-KAJIMA-G-070 | capex_group | FY2016 (2016-04-01〜2017-03-31) | 29400 | 百万円 | グループ | S-KAJIMA-G-002@【設備投資等の概要】 | 億円表記294億円を百万円換算。連結調整前 |
| M-KAJIMA-G-071 | rd_expense | FY2016 (2016-04-01〜2017-03-31) | 8200 | 百万円 | 連結 | S-KAJIMA-G-002@【研究開発活動】 | 億円表記を百万円換算（開示は億円単位） |
| M-KAJIMA-G-072 | rd_expense | FY2018 (2018-04-01〜2019-03-31) | 13900 | 百万円 | 連結 | S-KAJIMA-G-004@【研究開発活動】 | 億円表記を百万円換算（開示は億円単位） |
| M-KAJIMA-G-073 | rd_expense | FY2021 (2021-04-01〜2022-03-31) | 17300 | 百万円 | 連結 | S-KAJIMA-G-003@【研究開発活動】 | 億円表記を百万円換算（開示は億円単位） |
| M-KAJIMA-G-074 | rd_expense | FY2023 (2023-04-01〜2024-03-31) | 20700 | 百万円 | 連結 | S-KAJIMA-G-005@【研究開発活動】 | 億円表記を百万円換算（開示は億円単位） |
| M-KAJIMA-G-075 | rd_expense | FY2025 (2025-04-01〜2026-03-31) | 24200 | 百万円 | 連結 | S-KAJIMA-G-001@【研究開発活動】 | 億円表記を百万円換算（開示は億円単位） |
| M-KAJIMA-G-076 | segment_external_sales | FY2025 (2025-04-01〜2026-03-31) | 430767 | 百万円 | 土木事業 | S-KAJIMA-G-001@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-077 | segment_profit | FY2025 (2025-04-01〜2026-03-31) | 76742 | 百万円 | 土木事業 | S-KAJIMA-G-001@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-078 | segment_external_sales | FY2025 (2025-04-01〜2026-03-31) | 1180918 | 百万円 | 建築事業 | S-KAJIMA-G-001@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-079 | segment_profit | FY2025 (2025-04-01〜2026-03-31) | 83292 | 百万円 | 建築事業 | S-KAJIMA-G-001@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-080 | segment_external_sales | FY2025 (2025-04-01〜2026-03-31) | 92676 | 百万円 | 開発事業等 | S-KAJIMA-G-001@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-081 | segment_profit | FY2025 (2025-04-01〜2026-03-31) | 17607 | 百万円 | 開発事業等 | S-KAJIMA-G-001@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-082 | segment_external_sales | FY2025 (2025-04-01〜2026-03-31) | 271117 | 百万円 | 国内関係会社 | S-KAJIMA-G-001@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-083 | segment_profit | FY2025 (2025-04-01〜2026-03-31) | 35774 | 百万円 | 国内関係会社 | S-KAJIMA-G-001@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-084 | segment_external_sales | FY2025 (2025-04-01〜2026-03-31) | 1091795 | 百万円 | 海外関係会社 | S-KAJIMA-G-001@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-085 | segment_profit | FY2025 (2025-04-01〜2026-03-31) | 26655 | 百万円 | 海外関係会社 | S-KAJIMA-G-001@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-086 | segment_external_sales | FY2024 (2024-04-01〜2025-03-31) | 404143 | 百万円 | 土木事業 | S-KAJIMA-G-001@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-087 | segment_profit | FY2024 (2024-04-01〜2025-03-31) | 35703 | 百万円 | 土木事業 | S-KAJIMA-G-001@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-088 | segment_external_sales | FY2024 (2024-04-01〜2025-03-31) | 1052902 | 百万円 | 建築事業 | S-KAJIMA-G-001@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-089 | segment_profit | FY2024 (2024-04-01〜2025-03-31) | 51225 | 百万円 | 建築事業 | S-KAJIMA-G-001@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-090 | segment_external_sales | FY2024 (2024-04-01〜2025-03-31) | 97953 | 百万円 | 開発事業等 | S-KAJIMA-G-001@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-091 | segment_profit | FY2024 (2024-04-01〜2025-03-31) | 27838 | 百万円 | 開発事業等 | S-KAJIMA-G-001@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-092 | segment_external_sales | FY2024 (2024-04-01〜2025-03-31) | 242463 | 百万円 | 国内関係会社 | S-KAJIMA-G-001@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-093 | segment_profit | FY2024 (2024-04-01〜2025-03-31) | 16403 | 百万円 | 国内関係会社 | S-KAJIMA-G-001@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-094 | segment_external_sales | FY2024 (2024-04-01〜2025-03-31) | 1114353 | 百万円 | 海外関係会社 | S-KAJIMA-G-001@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-095 | segment_profit | FY2024 (2024-04-01〜2025-03-31) | 20070 | 百万円 | 海外関係会社 | S-KAJIMA-G-001@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-096 | segment_external_sales | FY2016 (2016-04-01〜2017-03-31) | 296857 | 百万円 | 土木事業 | S-KAJIMA-G-002@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-097 | segment_profit | FY2016 (2016-04-01〜2017-03-31) | 35994 | 百万円 | 土木事業 | S-KAJIMA-G-002@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-098 | segment_external_sales | FY2016 (2016-04-01〜2017-03-31) | 830107 | 百万円 | 建築事業 | S-KAJIMA-G-002@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-099 | segment_profit | FY2016 (2016-04-01〜2017-03-31) | 78610 | 百万円 | 建築事業 | S-KAJIMA-G-002@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-100 | segment_external_sales | FY2016 (2016-04-01〜2017-03-31) | 69869 | 百万円 | 開発事業等 | S-KAJIMA-G-002@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-101 | segment_profit | FY2016 (2016-04-01〜2017-03-31) | 9888 | 百万円 | 開発事業等 | S-KAJIMA-G-002@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-102 | segment_external_sales | FY2016 (2016-04-01〜2017-03-31) | 223999 | 百万円 | 国内関係会社 | S-KAJIMA-G-002@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-103 | segment_profit | FY2016 (2016-04-01〜2017-03-31) | 19594 | 百万円 | 国内関係会社 | S-KAJIMA-G-002@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-104 | segment_external_sales | FY2016 (2016-04-01〜2017-03-31) | 400971 | 百万円 | 海外関係会社 | S-KAJIMA-G-002@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-105 | segment_profit | FY2016 (2016-04-01〜2017-03-31) | 11683 | 百万円 | 海外関係会社 | S-KAJIMA-G-002@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-106 | segment_external_sales | FY2015 (2015-04-01〜2016-03-31) | 307964 | 百万円 | 土木事業 | S-KAJIMA-G-002@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-107 | segment_profit | FY2015 (2015-04-01〜2016-03-31) | 28846 | 百万円 | 土木事業 | S-KAJIMA-G-002@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-108 | segment_external_sales | FY2015 (2015-04-01〜2016-03-31) | 822635 | 百万円 | 建築事業 | S-KAJIMA-G-002@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-109 | segment_profit | FY2015 (2015-04-01〜2016-03-31) | 57437 | 百万円 | 建築事業 | S-KAJIMA-G-002@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-110 | segment_external_sales | FY2015 (2015-04-01〜2016-03-31) | 32767 | 百万円 | 開発事業等 | S-KAJIMA-G-002@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-111 | segment_profit | FY2015 (2015-04-01〜2016-03-31) | 693 | 百万円 | 開発事業等 | S-KAJIMA-G-002@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-112 | segment_external_sales | FY2015 (2015-04-01〜2016-03-31) | 211391 | 百万円 | 国内関係会社 | S-KAJIMA-G-002@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-113 | segment_profit | FY2015 (2015-04-01〜2016-03-31) | 20639 | 百万円 | 国内関係会社 | S-KAJIMA-G-002@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-114 | segment_external_sales | FY2015 (2015-04-01〜2016-03-31) | 367941 | 百万円 | 海外関係会社 | S-KAJIMA-G-002@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-115 | segment_profit | FY2015 (2015-04-01〜2016-03-31) | 7502 | 百万円 | 海外関係会社 | S-KAJIMA-G-002@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-116 | employees_parent | FY2016 (2016-04-01〜2017-03-31) | 7611 | 人 | 単体 | S-KAJIMA-G-002@【従業員の状況】 | 就業人員（臨時除く） |
| M-KAJIMA-G-117 | employees_parent | FY2021 (2021-04-01〜2022-03-31) | 8080 | 人 | 単体 | S-KAJIMA-G-003@【従業員の状況】 | 就業人員（臨時除く） |
| M-KAJIMA-G-118 | employees_parent | FY2025 (2025-04-01〜2026-03-31) | 8959 | 人 | 単体 | S-KAJIMA-G-001@【従業員の状況】 | 就業人員（臨時除く） |
| M-KAJIMA-G-119 | average_age_parent | FY2016 (2016-04-01〜2017-03-31) | 43.9 | 歳 | 単体 | S-KAJIMA-G-002@【従業員の状況】 | 平均 |
| M-KAJIMA-G-120 | average_age_parent | FY2021 (2021-04-01〜2022-03-31) | 44.1 | 歳 | 単体 | S-KAJIMA-G-003@【従業員の状況】 | 平均 |
| M-KAJIMA-G-121 | average_age_parent | FY2025 (2025-04-01〜2026-03-31) | 41.2 | 歳 | 単体 | S-KAJIMA-G-001@【従業員の状況】 | 平均 |
| M-KAJIMA-G-122 | average_tenure_parent | FY2016 (2016-04-01〜2017-03-31) | 18.3 | 年 | 単体 | S-KAJIMA-G-002@【従業員の状況】 | 平均 |
| M-KAJIMA-G-123 | average_tenure_parent | FY2021 (2021-04-01〜2022-03-31) | 18.3 | 年 | 単体 | S-KAJIMA-G-003@【従業員の状況】 | 平均 |
| M-KAJIMA-G-124 | average_tenure_parent | FY2025 (2025-04-01〜2026-03-31) | 15.7 | 年 | 単体 | S-KAJIMA-G-001@【従業員の状況】 | 平均 |
| M-KAJIMA-G-125 | average_annual_salary_parent | FY2016 (2016-04-01〜2017-03-31) | 9473.671 | 千円 | 単体 | S-KAJIMA-G-002@【従業員の状況】 | 賞与・基準外賃金含む |
| M-KAJIMA-G-126 | average_annual_salary_parent | FY2021 (2021-04-01〜2022-03-31) | 11279.551 | 千円 | 単体 | S-KAJIMA-G-003@【従業員の状況】 | 賞与・基準外賃金含む |
| M-KAJIMA-G-127 | average_annual_salary_parent | FY2025 (2025-04-01〜2026-03-31) | 12454.406 | 千円 | 単体 | S-KAJIMA-G-001@【従業員の状況】 | 賞与・基準外賃金含む |
| M-KAJIMA-G-128 | employees_consolidated | FY2016 (2016-04-01〜2017-03-31) | 16422 | 人 | 連結 | S-KAJIMA-G-002@【従業員の状況】 | 就業人員 |
| M-KAJIMA-G-129 | employees_consolidated | FY2025 (2025-04-01〜2026-03-31) | 21170 | 人 | 連結 | S-KAJIMA-G-001@【従業員の状況】 | 就業人員 |
| M-KAJIMA-G-130 | employees_overseas_segment | FY2016 (2016-04-01〜2017-03-31) | 4369 | 人 | 海外関係会社 | S-KAJIMA-G-002@【従業員の状況】 | 就業人員 |
| M-KAJIMA-G-131 | employees_overseas_segment | FY2025 (2025-04-01〜2026-03-31) | 6599 | 人 | 海外関係会社 | S-KAJIMA-G-001@【従業員の状況】 | 就業人員 |
| M-KAJIMA-G-132 | female_manager_ratio | FY2025 (2026-04-01時点) | 3.5 | % | 単体 | S-KAJIMA-G-001@人材戦略 指標 | 女性活躍推進法基準 |
| M-KAJIMA-G-133 | female_hiring_ratio_sogoshoku | FY2025 (2026年度入社) | 27.1 | % | 単体 | S-KAJIMA-G-001@人材戦略 指標 | 総合職採用 |
| M-KAJIMA-G-134 | male_childcare_leave_rate | FY2025 | 94.3 | % | 単体 | S-KAJIMA-G-001@人材戦略 指標 | 育休等取得率 |
| M-KAJIMA-G-135 | engagement_score | FY2025 | 17.98 | 点 | 単体 | S-KAJIMA-G-001@人材戦略 指標 | 25点満点 |
| M-KAJIMA-G-136 | gender_pay_ratio_all | FY2025 | 58.2 | % | 単体 | S-KAJIMA-G-001@男女賃金差異 | 男性=100 |
| M-KAJIMA-G-137 | union_members | FY2025 (2026-03-31) | 8030 | 人 | 単体 | S-KAJIMA-G-001@【従業員の状況等】③ | 組合員数 |
| M-KAJIMA-G-138 | top_shareholder_trust_bank | FY2025 (2026-03-31) | 15.2 | % | 提出会社 | S-KAJIMA-G-001@【大株主の状況】 | 日本マスタートラスト信託銀行(信託口) |
| M-KAJIMA-G-139 | strategic_shareholdings_sold | FY2025 | 21000 | 百万円 | 連結 | S-KAJIMA-G-001@【経営方針】財務戦略 | 売却額210億円 |
| M-KAJIMA-G-140 | investment_plan_gross_3yr | FY2024〜FY2026計画 | 1160000 | 百万円 | グループ | S-KAJIMA-G-001@⑤投資計画 | 更新後計画値 |
| M-KAJIMA-G-141 | investment_plan_net_3yr | FY2024〜FY2026計画 | 490000 | 百万円 | グループ | S-KAJIMA-G-001@⑤投資計画 | 更新後計画値 |
| M-KAJIMA-G-142 | net_income_forecast | FY2026 (2026-04-01〜2027-03-31) 予想 | 170000 | 百万円 | 連結 | S-KAJIMA-G-001@(6)目標とする経営指標 | 会社予想値 |
| M-KAJIMA-G-143 | share_price_latest_monthly_close_ref | 2026-12-04 | 4707.0 | 円 | 1812.T | S-CORE-013@M-CORE-050 | 参照（CORE） |
| M-KAJIMA-G-144 | rd_to_sales_ratio_calc | FY2025 (2025-04-01〜2026-03-31) | 0.79 | % | 連結 | S-KAJIMA-G-001@算出：242億/30,673億 | 当方算出値 |
| M-KAJIMA-G-145 | rd_to_sales_ratio_calc | FY2016 (2016-04-01〜2017-03-31) | 0.45 | % | 連結 | S-KAJIMA-G-002@算出：82億/18,218億 | 当方算出値 |
| M-KAJIMA-G-146 | overseas_sales_share_calc | FY2025 (2025-04-01〜2026-03-31) | 35.6 | % | 連結 | S-KAJIMA-G-001@セグメント売上/連結売上 | 当方算出値 |
| M-KAJIMA-G-147 | overseas_sales_share_calc | FY2016 (2016-04-01〜2017-03-31) | 22.0 | % | 連結 | S-KAJIMA-G-002@セグメント売上/連結売上 | 当方算出値 |

## 仮説（全版・全状態 4）

- **H-KAJIMA-G-01** v1 状態=candidate 置換元=- 作成=KAJIMA-general-W1 企業=KAJIMA
  - 主張：FY2014からFY2016の経常利益の急増は、売上量の増加ではなく受注採算（選別受注・価格転嫁）の構造的改善による。
  - 予測：FY2014→FY2016で売上増が1割未満に対し経常利益は5倍超（実測：売上+7.6%、経常+665%）; 同期間に同業他社でも需給ひっ迫期に利益率が連動して上昇する; 需給緩和時（FY2019〜FY2020）に利益率は低下する(FY2017経常1,797億→FY2020 1,397億) ／ 反証条件：粗利率の改善が小さく、利益増の大半が不動産売却益・為替・一過性益等で説明される場合
- **H-KAJIMA-G-02** v1 状態=candidate 置換元=- 作成=KAJIMA-general-W1 企業=KAJIMA
  - 主張：海外・国内開発事業は「投資→共同事業化・売却による回収」の資本循環で運営され、売上構成は海外へ拡大する一方で利益寄与は売却時期に支配されて振れやすい。
  - 予測：海外売上比率は22%(FY2016)→35.6%(FY2025)と上昇しつつ、海外セグメント利益は比率ほど増えず年度間変動が大きい; 計画上の海外ネット投資/グロス投資は約11%(700/6,100億円)にとどまる; 金融環境悪化時には投資・回収時期の後ろ倒しと計画ネット投資の削減が起きる(実測:計画400億円減) ／ 反証条件：海外セグメント利益が売上と同率で安定して増加し、開発資産売却額との相関が見られない場合
- **H-KAJIMA-G-03** v1 状態=candidate 置換元=- 作成=KAJIMA-general-W1 企業=KAJIMA
  - 主張：法令違反事件は、発覚から行政処分までに約8〜9年の時間遅れを持つ抵抗として作用し、公式の無罪主張・コンプライアンス方針と最終結果の乖離が業績ではなく受注制約（営業停止）として現れる。
  - 予測：営業停止期間(2026-11-07〜2027-03-06)中の民間土木外部売上は低下するが、土木事業全体の業績は公共工事比率が高ければ限定的; 事件発覚(2017-12)から刑確定(2026-09)まで約9年; 同事件の他社（大成建設）で同様の処分と業績影響が観測される ／ 反証条件：FY2026〜FY2027に民間土木売上・受注・利益率に有意な低下が見られず、かつ指名停止等の他の制約も業績に影響しない場合
- **H-KAJIMA-G-04** v1 状態=candidate 置換元=- 作成=KAJIMA-general-W1 企業=KAJIMA
  - 主張：「技術立社」「R&D強化」の公式発信は研究費の絶対額の増加と整合するが、資本配分上のR&D比重は小さく、成長投資の主力は不動産開発である。
  - 予測：R&D費は売上比0.45%→0.79%と上昇しつつ、3年投資計画に占める割合は約5%; R&D比重は計画更新でも変わらない(計画600億円据え置き); デジタル投資は計画比+100億円増で増加(実測) ／ 反証条件：R&D費が開発事業投資を上回る、またはR&D比重が計画で顕著に高まる場合

## 検証（0）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|

## 転用（0）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|

## 反例（0）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
