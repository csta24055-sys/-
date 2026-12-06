# 証拠パック｜SUMITOMO_CORP｜equipment（正本台帳からの自動生成・引用は各レコードIDで行う）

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

## 資料（7）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-009 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 8053.T (Sumitomo Corporation) | https://query1.finance.yahoo.com/v8/finance/chart/8053.T?range=max&interval=1mo&events=div,split |
| S-SUMITOMO_CORP-E-001 | securities_report | 住友商事株式会社 | 2024-06-21 | FY2023 (2023-04〜2024-03) | full |  | 住友商事 有価証券報告書 第156期（2023年4月〜2024年3月） | https://www.sumitomocorp.com/-/media/Files/hq/ir/report/yuho/2023/20240621yuho.pdf |
| S-SUMITOMO_CORP-E-002 | securities_report | 住友商事株式会社 | 2011-06 | FY2010 (2010-04〜2011-03) | partial |  | 住友商事 有価証券報告書 第143期（2010年4月〜2011年3月） | https://www.sumitomocorp.com/-/media/Files/hq/ir/report/yuho/2010/yuho143.pdf |
| S-SUMITOMO_CORP-E-003 | securities_report | 住友商事株式会社 | 2002-06 | FY2001 (2001-04〜2002-03) | partial |  | 住友商事 有価証券報告書 第134期（平成13年4月〜平成14年3月） | https://www.sumitomocorp.com/-/media/Files/hq/ir/report/yuho/2001/yuho134.pdf |
| S-SUMITOMO_CORP-E-004 | company_web | 住友商事株式会社 | None | FY2024実績・2035/2050目標 | full |  | 住友商事グループのカーボンニュートラル化（気候関連資料・2026年2月目標更新） | https://www.sumitomocorp.com/-/media/Files/hq/sustainability/climate/climate_ja |
| S-SUMITOMO_CORP-E-005 | company_web | 住友商事株式会社 | 2026-12 | 2026-12時点の組織・ニュース一覧 | full |  | 住友商事 事業紹介：都市総合開発グループ（公式サイト） | https://www.sumitomocorp.com/ja/jp/business/business04 |
| S-SUMITOMO_CORP-E-006 | company_web | 住友商事株式会社 | 2026-12 | 2001〜2026年度の有報掲載リスト | partial |  | 住友商事 IR 有価証券報告書一覧ページ（2001-2015 / 2016-2020 / 2021-2025 / 2026-2030） | https://www.sumitomocorp.com/ja/jp/ir/report/yuka |

## 査読記録の範囲と限界（6）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-SUMITOMO_CORP-E-001 | S-SUMITOMO_CORP-E-001 | partial | 262頁のうち連結財務諸表注記、セグメント詳細、関係会社一覧の大半、役員略歴の大半、監査報告は未読。設備固有の記述は希薄で、キーワード検索(空調/熱供給/地域冷暖房/ZEB)にヒットした範囲に依存。ヒットゼロは『開示なし』であって『事業なし』の証明ではない。 |
| R-SUMITOMO_CORP-E-002 | S-SUMITOMO_CORP-E-002 | partial | 全文の大部分は未読。事業概況は不動産記述のみ抽出。 |
| R-SUMITOMO_CORP-E-003 | S-SUMITOMO_CORP-E-003 | partial | 1996年の事件発生時点そのものの記述は当該有報では未確認（和解局面のみ）。事件の金額規模・経緯の全体像は未読。設備関連は検索ヒットなし。 |
| R-SUMITOMO_CORP-E-004 | S-SUMITOMO_CORP-E-004 | partial | pdftotextの文字化け・字間スペースにより一部数値表を完全には検証していない。日付は文書メタデータ(2026-09作成)と本文中の2026年2月設定からの推定で公表日は未確認。 |
| R-SUMITOMO_CORP-E-005 | S-SUMITOMO_CORP-E-005 | full | 本文は概要と見出しのみ。個別事業（ビル運営、熱源、設備）の技術情報なし。ニュースは見出しのみで本文は未読。 |
| R-SUMITOMO_CORP-E-006 | S-SUMITOMO_CORP-E-006 | metadata | 2025年度(2026-03期)有報リンク(202603yuho.pdf, 202503yuho.pdf, 2023/20250618.pdf)はHTTP 200だが本文は「Not Found」HTMLで取得不能。最新通期有報の本文は未取得。 |

## 主張（38）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-SUMITOMO_CORP-E-001 | fact | 1919 | c,o,n,n,e,c,t,i,o,n,s | 同社は1919年12月に大阪北港株式会社として設立され、大阪北港地帯の埋立・整地・港湾修築・不動産経営を事業としていた。 | S-SUMITOMO_CORP-E-001@【沿革】p.3(support) | 創業期の設備的内容(空調等)は記載なし |
| C-SUMITOMO_CORP-E-002 | fact | 1944 | c,o,n,n,e,c,t,i,o,n,s,,,p,e,o,p,l,e,_,r,o,l,e,s | 1944年に株式会社住友ビルデイングを合併して住友土地工務株式会社となり、同年に長谷部竹腰建築事務所の営業を譲り受けて、不動産経営と土木建築の設計・監理を営む総合不動産会社となった。 | S-SUMITOMO_CORP-E-001@【沿革】p.3(support) | 設計監理部門の人員規模・設備設計の有無は不明 |
| C-SUMITOMO_CORP-E-003 | fact | 1945 | c,o,n,n,e,c,t,i,o,n,s | 1945年に商事部門へ進出して日本建設産業株式会社と改称し、以後事業の重点を商事部門に置いた。 | S-SUMITOMO_CORP-E-001@【沿革】p.3(support) |  |
| C-SUMITOMO_CORP-E-004 | fact | 1950 | c,o,n,n,e,c,t,i,o,n,s,,,p,e,o,p,l,e,_,r,o,l,e,s | 1950年7月に土木建築の設計監理部門が日建設計工務株式会社（現・株式会社日建設計）として独立した。 | S-SUMITOMO_CORP-E-001@【沿革】p.3(support) | 独立後の資本関係・取引関係は本資料では不明 |
| C-SUMITOMO_CORP-E-005 | fact | 1952 | c,o,n,n,e,c,t,i,o,n,s | 1952年6月に社名を住友商事株式会社と改称した。 | S-SUMITOMO_CORP-E-001@【沿革】p.3(support) |  |
| C-SUMITOMO_CORP-E-006 | fact | 2024-04 | c,o,n,n,e,c,t,i,o,n,s,,,p,e,o,p,l,e,_,r,o,l,e,s | 2024年4月に事業部門・本部制を廃止し、戦略事業単位SBUを束ねる9グループ制（鉄鋼・自動車・輸送機建機・都市総合開発・メディアデジタル・ライフスタイル・資源・化学品エレクトロニクス農業・エネルギートランスフォーメーション）へ移行した。 | S-SUMITOMO_CORP-E-001@【事業の内容】注記 p.4(support) | 2026年12月時点の公式サイトでは構成名称が一部異なる(コミュニケーションサービス、デジタル・AI等) |
| C-SUMITOMO_CORP-E-007 | fact | FY2023 | c,o,n,n,e,c,t,i,o,n,s | 生活・不動産セグメントの事業内容はビル・商業施設・住宅・物流施設・ファンドの運営等の不動産事業と、セメント・建材等の生活関連資材取引を含む。 | S-SUMITOMO_CORP-E-001@【事業の内容】セグメント表 p.4(support) | 「運営」の範囲(設備運転保守を自社で行うか外部委託か)は未確認 |
| C-SUMITOMO_CORP-E-008 | fact | FY2023 | c,o,n,n,e,c,t,i,o,n,s,,,e,n,e,r,g,y | インフラセグメントは海外発電事業、電力機器・プラント関連の建設工事請負・エンジニアリング、国内電力小売、再エネ、産業インフラ、水・環境、蓄電池を含む。 | S-SUMITOMO_CORP-E-001@【事業の内容】セグメント表 p.4(support) | 建築設備(空調等)の請負は明記なし |
| C-SUMITOMO_CORP-E-009 | fact | FY2023 | w,l,c,,,c,o,n,n,e,c,t,i,o,n,s | 金属セグメントは鉄鋼製品の国内・貿易取引、加工及び関連事業を推進する。 | S-SUMITOMO_CORP-E-001@【事業の内容】セグメント表 p.4(support) | 建築向け鋼材の比率・埋込炭素(embodied carbon)開示は未確認 |
| C-SUMITOMO_CORP-E-010 | fact | 2001-2024 | h,v,a,c,_,a,i,r,,,e,n,e,r,g,y,,,p,e,o,p,l,e,_,r,o,l,e,s | 研究開発活動の欄は、FY2001(平成14年3月期)・FY2010(2011年3月期)・FY2023(2024年3月期)の三時点の有価証券報告書のいずれも「特記事項はありません」である。 | S-SUMITOMO_CORP-E-001@【研究開発活動】p.64(support); S-SUMITOMO_CORP-E-002@【研究開発活動】p.25(support); S-SUMITOMO_CORP-E-003@【研究開発活動】p.18(support) | FY2023分を主、他2点は別資料。技報・特許・子会社研究開発は未調査 |
| C-SUMITOMO_CORP-E-011 | fact | FY2023 | c,o,n,n,e,c,t,i,o,n,s,,,e,n,e,r,g,y | FY2023の設備投資の概要は、生活・不動産事業部門で国内のオフィスビルを取得した旨のみである。 | S-SUMITOMO_CORP-E-001@【設備投資等の概要】p.64(support) | 金額・ビル名・設備仕様は非開示 |
| C-SUMITOMO_CORP-E-012 | fact | 2024-03-31 | c,o,n,n,e,c,t,i,o,n,s,,,h,v,a,c,_,a,i,r,,,e,n,e,r,g,y | 提出会社の主要な設備は、東京・大阪のオフィスビル（神田スクエア、テラススクエア、住友商事京橋ビル等）や商業施設(泉中央ショッピングセンター、松戸ショッピング広場等)の賃貸用不動産が大半を占め、事業セグメントは「生活・不動産」と表示されている。 | S-SUMITOMO_CORP-E-001@【主要な設備の状況】(1) p.64以降(support) | 一覧の全行は未読。空調熱源方式・竣工年・ZEB認証等は非開示 |
| C-SUMITOMO_CORP-E-013 | fact | 2024-03-31 | c,o,n,n,e,c,t,i,o,n,s,,,p,e,o,p,l,e,_,r,o,l,e,s | 本社（東京都千代田区）は賃借で、賃借面積は49,381㎡、従業員数2,976人と表示されている。 | S-SUMITOMO_CORP-E-001@【主要な設備の状況】本社行(support) | 賃貸人・設備維持の責任分担は不明 |
| C-SUMITOMO_CORP-E-014 | fact | 2024-03-31 | c,o,n,n,e,c,t,i,o,n,s,,,e,n,e,r,g,y | 神田スクエアは建物・構築物の帳簿価額49,736百万円、土地帳簿7,321百万円の賃貸用（一部自社使用）オフィスビルとして計上されている。 | S-SUMITOMO_CORP-E-001@【主要な設備の状況】神田スクエア行(support) | 単体ベース。建物の設備(MEP)比率は帳簿から分離不能 |
| C-SUMITOMO_CORP-E-015 | fact | FY2023 | c,o,n,n,e,c,t,i,o,n,s,,,w,l,c | 事業等のリスクとして、オフィス・商業用・居住用不動産の開発・賃貸・保守・管理事業における不動産市況悪化と、賃貸用土地建物等の減損リスクを挙げている。 | S-SUMITOMO_CORP-E-001@【事業等のリスク】⑥不動産等、固定資産の価値下落に係るリスク(support) | 設備陳腐化・省エネ規制を資産価値リスクとして明示した記述は読んだ範囲に無し |
| C-SUMITOMO_CORP-E-016 | fact | FY2023 | c,o,n,n,e,c,t,i,o,n,s | FY2023のMD&Aは、米国のオフィスビル賃貸市況低迷で海外不動産事業は低調、国内不動産事業は堅調と記載している。 | S-SUMITOMO_CORP-E-001@【経営者による分析】生活・不動産(support) | 行番号ベースの確認でページ未特定 |
| C-SUMITOMO_CORP-E-017 | fact | 2024-03-31 | h,v,a,c,_,a,i,r,,,c,o,n,n,e,c,t,i,o,n,s | 政策保有株式として、インフラ事業部門の取引関係維持・強化を目的にダイキン工業株を284,600株（期末貸借対照表計上額5,863百万円）保有し、同社と空調設備等の取引を行っていると記載している。 | S-SUMITOMO_CORP-E-001@【コーポレート・ガバナンス】保有目的が純投資以外の投資株式（ダイキン工業）(support) | 取引額・取引内容(販売代理か設備納入か)は非開示。1社の記載であり事業規模は不明 |
| C-SUMITOMO_CORP-E-018 | fact | 2019-2023 | e,n,e,r,g,y,,,w,l,c | カーボンニュートラル化対象CO2排出量は、2019年度(基準年)59,939千t-CO2eから2023年度51,606千t-CO2e(基準年比△13.9%)に減少し、うち発電事業が39,632千t、発電事業以外が782千t(△22.2%)である。 | S-SUMITOMO_CORP-E-001@【気候変動】カーボンニュートラル化対象CO2排出量(速報値) p.34(support) | 2023年度は速報値(確定値は2024年9月HP掲載予定と記載)。発電事業は持分法適用会社分を含む |
| C-SUMITOMO_CORP-E-019 | fact | 2022-2023 | e,n,e,r,g,y,,,w,l,c | GHG排出量(提出会社及び子会社)のScope1+2は2022年度2,081千t-CO2eから2023年度5,102千tへ増加し、同年度から経営支配力基準を適用したことで集計範囲が変わった（旧基準ではScope1 5,169千t、Scope2 588千t）。 | S-SUMITOMO_CORP-E-001@【気候変動】GHG排出量(GHGプロトコル)表 p.132付近(support) | 頁表記は有報内部の通し番号。年度間の比較は集計基準変更で不連続 |
| C-SUMITOMO_CORP-E-020 | fact | FY2024〜2050 | e,n,e,r,g,y,,,w,l,c | 2026年2月設定の更新後目標は、対象範囲をScope1・2およびScope3(カテゴリ13・15)とし、Scope1・2は2024年度7.2百万t-CO2eを基準に2035年度0.8百万t(85%減)、Scope3は2024年度38百万tを基準に2035年度30百万t(20%減)、2050年カーボンニュートラル化を長期目標とする。 | S-SUMITOMO_CORP-E-004@p.7（更新後のカーボンニュートラル化対象範囲と排出削減目標）(support) | 本文の一部が文字化けしており数値は抽出テキストから読み取り。p番号はpdftotext出力の頁推定 |
| C-SUMITOMO_CORP-E-021 | fact | FY2024 | e,n,e,r,g,y,,,w,l,c,,,c,o,n,n,e,c,t,i,o,n,s | 2024年度のScope1は主として連結子会社の保有・運営する発電所の直接排出、Scope2は主として連結子会社の保有する製造・保管設備及び店舗の電力使用に伴う間接排出であり、2019年度比のScope1・2増加約6百万t-CO2eは100%保有のVan Phong火力発電所の稼働開始による。 | S-SUMITOMO_CORP-E-004@p.6・p.7(support) | オフィス・賃貸ビルの運用エネルギーが排出量に占める比率は同資料に記載なし |
| C-SUMITOMO_CORP-E-022 | fact | FY2024 | w,l,c,,,e,n,e,r,g,y | Scope3のカテゴリ1・11は主として製品のトレーディングに伴う排出、カテゴリ13は連結子会社がリース資産として貸与する発電所、カテゴリ15は持分法適用会社の発電所が主な排出要因とされ、Scope3全カテゴリで第三者保証を取得している。 | S-SUMITOMO_CORP-E-004@p.6（GHG排出量2024年度実績）(support) | トレーディング品目別内訳(鉄鋼・セメント等)は同資料では未確認 |
| C-SUMITOMO_CORP-E-023 | fact | FY2024 | p,e,o,p,l,e,_,r,o,l,e,s,,,w,l,c | Scope3算定は各営業グループのCFOオフィス所属のサステナビリティ推進担当者を中心に営業グループが主体となって実施したと記載されている。 | S-SUMITOMO_CORP-E-004@p.6(support) | 担当者の専門資格・人数は非開示 |
| C-SUMITOMO_CORP-E-024 | fact | FY2023 | c,o,n,n,e,c,t,i,o,n,s,,,t,h,e,r,m,a,l,,,w,l,c | 気候変動のシナリオ分析で物理的リスクの対象事業に不動産事業を含め、投資時の地域天候確認、事業参画後の継続アセスメント、契約上の責任範囲の明確化、損害保険契約でリスクを管理するとしている。 | S-SUMITOMO_CORP-E-001@【気候変動】戦略 物理的リスク表(support) | 移行リスク側の建築物省エネ規制への言及は読んだ範囲に無し |
| C-SUMITOMO_CORP-E-025 | fact | 2011-01 | h,v,a,c,_,a,i,r,,,e,n,e,r,g,y,,,c,o,n,n,e,c,t,i,o,n,s | FY2010有報は、東京都中央区京橋一丁目のオフィスビル開発・賃貸事業で2011年1月に竣工したビルに、屋上庭園と「快適性と省エネルギーを両立させる新型の空調設備」を採用したと記載している。 | S-SUMITOMO_CORP-E-002@事業概況（生活・不動産）(support) | 空調方式・性能値・認証は非開示。同種記述が他年度に連続するかは未確認 |
| C-SUMITOMO_CORP-E-026 | fact | 2002-03頃 | c,o,n,n,e,c,t,i,o,n,s | FY2001有報は、銅地金取引問題で米国の民事訴訟3件が和解し、不正取引を幇助した外国金融機関への訴訟のうちJPモルガンチェースとの和解で125百万米ドル(約167億円)の支払いを受けたと記載している。 | S-SUMITOMO_CORP-E-003@経営方針の銅地金取引問題記述、損益計算書(support) | 1996年の事件発生時の損失規模・原因の記述は本資料では未読。損益計算書の特別項目に銅地金取引和解金・和解費用が計上されている |
| C-SUMITOMO_CORP-E-027 | fact | 2024-03-31 | p,e,o,p,l,e,_,r,o,l,e,s,,,c,o,n,n,e,c,t,i,o,n,s | 提出会社の従業員は5,020人(平均年齢43.1歳)で、連結従業員79,692人(臨時29,529人)の約6%にすぎず、連結では生活・不動産が18,641人(臨時19,289人)、提出会社の同セグメントは525人である。 | S-SUMITOMO_CORP-E-001@【従業員の状況】(1)(2)(support) | 職種別・技術系職の人数は非開示。臨時従業員には派遣を含む |
| C-SUMITOMO_CORP-E-028 | fact | FY2023 | p,e,o,p,l,e,_,r,o,l,e,s,,,c,o,n,n,e,c,t,i,o,n,s | 有報の関係会社人的資本指標表に、住商建物、エス・シー・ビルサービス、アーバン開発等のビル・不動産関連と思われる関係会社名が従業員規模区分とともに掲載されている。 | S-SUMITOMO_CORP-E-001@【関係会社の状況】人的資本指標 p.47付近(support) | 社名からの事業内容推定は不可(設備管理会社か未確認)。表の対応は要再確認 |
| C-SUMITOMO_CORP-E-029 | fact | 2024-03-31 | c,o,n,n,e,c,t,i,o,n,s | 大株主上位10社の合計持株比率は41.79%で、最大は日本マスタートラスト信託銀行(信託口)16.45%であり、住友生命保険・三井住友海上火災保険・日本生命保険が上位株主に含まれる。 | S-SUMITOMO_CORP-E-001@【大株主の状況】(support) | 支配株主・親会社の記載はこの範囲では確認されず（親会社なしの明示は未読） |
| C-SUMITOMO_CORP-E-030 | fact | 2024-06 | p,e,o,p,l,e,_,r,o,l,e,s | 代表取締役 社長執行役員 CEOは上野真吾（有価証券報告書表紙記載）、取締役は男性13名・女性3名で、2022年4月〜2023年3月に南部智一副社長がメディア・デジタル及び生活・不動産事業部門を管掌していた。 | S-SUMITOMO_CORP-E-001@表紙・【役員の状況】(support) | 役員略歴の技術・設備系経歴の有無は全員分は未読 |
| C-SUMITOMO_CORP-E-031 | fact | 2026-12 | c,o,n,n,e,c,t,i,o,n,s,,,p,e,o,p,l,e,_,r,o,l,e,s | 都市総合開発グループの取扱分野は、オフィスビル・商業施設・住宅・物流施設・ホテル・不動産ファンド、サステナブルシティ・工業団地、建材・セメントなど建設資材、産業用設備などの機電設備関連、物流・保険、鉄道・空港・水・海底ケーブルなどの基幹インフラで、不動産SBU・グローバル都市開発SBU・産業マテリアル&システムSBU・物流・保険SBU・基幹インフラSBUで構成される。 | S-SUMITOMO_CORP-E-005@本文「取扱分野」「組織図」(support) | 「機電設備関連」の具体的な建築設備・空調の範囲は不明 |
| C-SUMITOMO_CORP-E-032 | fact | 2026 | c,o,n,n,e,c,t,i,o,n,s | 2026年のニュース見出しには、九州大学箱崎キャンパス跡地地区のまちづくり土地利用事業者への正式決定(2026-03-26)とプロジェクト名「HAKOZAKI BLOCK」決定(2026-10-22)、住商リアルティ・マネジメントによる業務改善報告提出(2026-01-16)が含まれる。 | S-SUMITOMO_CORP-E-005@ニュースリリース・トピックス一覧(見出しのみ)(support) | 見出しのみで本文未読。区域エネルギー・熱供給計画の有無は未確認、業務改善報告の内容も未確認 |
| C-SUMITOMO_CORP-E-033 | inference | 2001-2026 | h,v,a,c,_,a,i,r,,,t,h,e,r,m,a,l,,,c,o,n,n,e,c,t,i,o,n,s | 有価証券報告書(FY2023)・気候資料・公式事業紹介ページのキーワード検索(空調・熱供給・地域冷暖房・ZEB・建築設備)で、ダイキン保有とFY2010の京橋ビル空調記述以外に建築設備事業を直接示す記述は確認できなかった。 | S-SUMITOMO_CORP-E-001@全文キーワード検索の結果(context) | 読んだ範囲に限る。実際の事業は子会社・関連会社・IR資料で存在し得る |
| C-SUMITOMO_CORP-E-034 | interpretation | 1950-2026 | c,o,n,n,e,c,t,i,o,n,s,,,p,e,o,p,l,e,_,r,o,l,e,s | 設計・施工・設備運転の実務は提出会社の記載範囲では確認できず、同社は不動産の所有・開発・投資、建材・鋼材・機電設備のトレーディング、発電事業への出資という「資金・調達・所有」側に位置すると解釈できる。1950年に設計監理部門を日建設計として分離した歴史とも整合する。 | S-SUMITOMO_CORP-E-001@【沿革】【事業の内容】【設備の状況】の総合判断(support); S-SUMITOMO_CORP-E-005@取扱分野(support) | 日建設計との現在の資本・取引関係は未確認（同名の旧部門であり現法人の独立性は別途確認が必要） |
| C-SUMITOMO_CORP-E-035 | interpretation | 2001-2024 | h,v,a,c,_,a,i,r,,,t,h,e,r,m,a,l | FY2001〜FY2023の有報では空調・換気・空気清浄度・電気集塵・熱環境に関する独自技術の開発・製造を提出会社が行っている記述は確認できず、設備技術は取引先・投資先・賃借設備に外在すると解釈できる。 | S-SUMITOMO_CORP-E-001@【研究開発活動】【事業の内容】(support) | 3時点のみ。技報・特許・子会社の開発は未調査 |
| C-SUMITOMO_CORP-E-036 | interpretation | 2024 | w,l,c | 建築物の埋込炭素（鉄鋼・セメント等）やビル運用段階のエネルギー消費原単位に関する数値は、読んだ有報・気候資料の範囲では確認できず、WLCの算定境界は発電・化石権益中心で設計されていると解釈できる。 | S-SUMITOMO_CORP-E-004@Scope1・2・3定義とカテゴリ別排出要因(support) | 資料範囲外のサステナビリティ詳細サイト(Scope3カテゴリ別表)を未取得 |
| C-SUMITOMO_CORP-E-037 | inference | 1996-2002 | c,o,n,n,e,c,t,i,o,n,s | 1996年銅地金取引事件は、読んだ範囲では建築設備・環境工学上の技術的・制度的接続が確認できず、設備層との関係は「非関連」と分類する。 | S-SUMITOMO_CORP-E-003@経営方針・損益計算書(support) | 事件が全社の統治・内部統制・人事に与えた影響経由の間接接続（リスク管理文化）は別途検討対象 |
| C-SUMITOMO_CORP-E-038 | inference | 2024 | p,e,o,p,l,e,_,r,o,l,e,s | 提出会社に建築設備士・管工事施工管理技士・エネルギー管理士等の保有者数や設備系専門職の人員配置を示す開示は、読んだ有報・公式事業ページの範囲では確認できなかった。 | S-SUMITOMO_CORP-E-001@【従業員の状況】(context) | 採用ページ・人的資本資料・社員インタビューは未取得のため、存在しないことの証明ではない |

## 数値（23）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-033 | share_price_first_available_monthly_close | 2000-01-31 | 304.5 | JPY | listed share (ticker 8053.T) | S-CORE-009@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-034 | share_price_latest_monthly_close | 2026-12-04 | 1648.0 | JPY | listed share (ticker 8053.T) | S-CORE-009@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-035 | share_price_max_drawdown_monthly | 2007-06-30→2008-11-30 | -0.6652 | ratio | listed share (ticker 8053.T) | S-CORE-009@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-036 | share_price_cagr_ex_dividend | 2000-01-31〜2026-12-04 | 0.0649 | ratio/yr | listed share (ticker 8053.T) | S-CORE-009@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-SUMITOMO_CORP-E-001 | revenue_consolidated | FY2023 (2023-04-01〜2024-03-31) | 6910302 | 百万円 | 連結 | S-SUMITOMO_CORP-E-001@p.1 連結経営指標等 | IFRS 原値 名目 |
| M-SUMITOMO_CORP-E-002 | gross_profit_consolidated | FY2023 (2023-04-01〜2024-03-31) | 1342488 | 百万円 | 連結 | S-SUMITOMO_CORP-E-001@p.1 連結経営指標等 | IFRS 原値 名目 |
| M-SUMITOMO_CORP-E-003 | net_income_attributable_to_owners | FY2023 (2023-04-01〜2024-03-31) | 386352 | 百万円 | 連結 | S-SUMITOMO_CORP-E-001@p.1 連結経営指標等 | IFRS 原値 名目 |
| M-SUMITOMO_CORP-E-004 | total_assets_consolidated | FY2023 (2023-04-01〜2024-03-31) | 11032583 | 百万円 | 連結 | S-SUMITOMO_CORP-E-001@p.1 連結経営指標等 | IFRS 期末 |
| M-SUMITOMO_CORP-E-005 | employees_consolidated | FY2023末 (2024-03-31) | 79692 | 人 | 連結 | S-SUMITOMO_CORP-E-001@【従業員の状況】(1) | 就業人員。臨時従業員29,529人は外数 |
| M-SUMITOMO_CORP-E-006 | employees_life_realestate_segment | FY2023末 (2024-03-31) | 18641 | 人 | 生活・不動産セグメント | S-SUMITOMO_CORP-E-001@【従業員の状況】(1) | 臨時19,289人は外数 |
| M-SUMITOMO_CORP-E-007 | employees_parent_company | FY2023末 (2024-03-31) | 5020 | 人 | 単体 | S-SUMITOMO_CORP-E-001@【従業員の状況】(2) | 出向者1,656人を含む就業人員、平均年齢43.1歳 |
| M-SUMITOMO_CORP-E-008 | employees_parent_company_avg_age | FY2023末 (2024-03-31) | 43.1 | 歳 | 単体 | S-SUMITOMO_CORP-E-001@【従業員の状況】(2) | 平均年令 |
| M-SUMITOMO_CORP-E-009 | co2_cn_target_total | FY2023 (2023-04〜2024-03) | 51606 | t-CO2e | グループ(千t-CO2e単位値) | S-SUMITOMO_CORP-E-001@【気候変動】CN対象CO2排出量表 p.34 | 速報値。単位は原表で千t-CO2e |
| M-SUMITOMO_CORP-E-010 | co2_cn_target_total | FY2019 (基準年) | 59939 | t-CO2e | グループ(千t-CO2e単位値) | S-SUMITOMO_CORP-E-001@【気候変動】CN対象CO2排出量表 p.34 | 原表は千t-CO2e。2019年度は建設中発電案件の推計含む |
| M-SUMITOMO_CORP-E-011 | scope1_scope2_total_consolidated | FY2023 (2023-04〜2024-03) | 5102 | t-CO2e | 提出会社及び子会社(千t-CO2e単位値) | S-SUMITOMO_CORP-E-001@【気候変動】GHG排出量表 | 速報値、経営支配力基準、原表は千t-CO2e |
| M-SUMITOMO_CORP-E-012 | scope1_scope2_total_baseline | FY2024 (2024-04〜2025-03) | 7.2 | t-CO2e | 連結(百万t-CO2e単位値) | S-SUMITOMO_CORP-E-004@p.7 更新後目標 | 原表は百万t-CO2e。基準年度として設定 |
| M-SUMITOMO_CORP-E-013 | scope3_total_baseline | FY2024 (2024-04〜2025-03) | 38 | t-CO2e | 連結(百万t-CO2e単位値) | S-SUMITOMO_CORP-E-004@p.7 更新後目標 | 原表は百万t-CO2e。Scope3対象はカテゴリ13・15相当 |
| M-SUMITOMO_CORP-E-014 | top10_shareholders_ratio | 2024-03-31 | 41.79 | % | 単体株主 | S-SUMITOMO_CORP-E-001@【大株主の状況】 | 発行済株式(自己株式除く)に対する割合 |
| M-SUMITOMO_CORP-E-015 | daikin_shares_held_book_value | 2024-03-31 | 5863 | 百万円 | 単体 | S-SUMITOMO_CORP-E-001@政策保有株式 ダイキン工業 | 貸借対照表計上額。保有株数284,600株 |
| M-SUMITOMO_CORP-E-016 | kanda_square_building_book_value | 2024-03-31 | 49736 | 百万円 | 単体 | S-SUMITOMO_CORP-E-001@【主要な設備の状況】神田スクエア | 建物・構築物帳簿価額 |
| M-SUMITOMO_CORP-E-017 | hq_leased_floor_area | 2024-03-31 | 49381 | ㎡ | 単体 | S-SUMITOMO_CORP-E-001@【主要な設備の状況】本社 | 賃借面積 |
| M-SUMITOMO_CORP-E-018 | revenue_consolidated_jgaap | FY2001 (平成13年4月〜平成14年3月) | 9665486 | 百万円 | 連結(売上高) | S-SUMITOMO_CORP-E-003@経営指標推移 第134期 | J-GAAP。IFRSのFY2023収益とは定義が異なり比較不可 |
| M-SUMITOMO_CORP-E-019 | jpmorgan_copper_settlement_receipt | 2002-03頃 | 125 | 百万米ドル | グループ | S-SUMITOMO_CORP-E-003@経営方針 銅地金取引問題記述 | 有報本文に「約167億円」と併記。受取額 |

## 仮説（全版・全状態 3）

- **H-SUMITOMO_CORP-E-01** v1 状態=candidate 置換元=- 作成=SUMITOMO_CORP-equipment-W1 企業=SUMITOMO_CORP
  - 主張：住友商事において建築設備・空調性能の価値は、自社設計・製造ではなく、不動産資産の所有・投資(資本配分)を通じて収益・減損リスクとして現れ、設備技術の判断は外部の設計者・施工者・PM会社・テナントに委ねられる。
  - 予測：賃貸ビルの開示は帳簿価額・市況リスク中心で、空調・ZEB・BELSなどの性能指標の開示は年度を通じて乏しい; 同一ポートフォリオの他社総合商社でも設備性能指標は不動産SBU資料より投資評価資料に限られる; 不動産減損・市況リスクが設備陳腐化リスクより優先して記述される ／ 反証条件：自社運営のBEMS・熱源・設備改修方針、ZEB/BELS認証取得ビルの体系的開示、設備系技術者の組織記載が複数年で見つかれば棄却
- **H-SUMITOMO_CORP-E-02** v1 状態=candidate 置換元=- 作成=SUMITOMO_CORP-equipment-W1 企業=SUMITOMO_CORP
  - 主張：環境指標(GHG)の算定境界は発電・化石権益に設計されており、建築物の埋込炭素・運用エネルギーなどWLC的指標は組織的に把握されていない(境界の見えない領域)。
  - 予測：Scope3の主要排出源は発電所(Cat13/15)とトレーディング(Cat1/11)に集中; 建築・不動産関連の排出原単位や埋込炭素の個別開示は無い; 不動産事業のScope3カテゴリ別内訳が別資料で出る場合も全体比は小さい ／ 反証条件：不動産事業の運用エネルギー・埋込炭素を別途算定した数値または建築LCA基準(例えばCASBEE/LCA)の採用が開示されれば棄却
- **H-SUMITOMO_CORP-E-03** v1 状態=candidate 置換元=- 作成=SUMITOMO_CORP-equipment-W1 企業=SUMITOMO_CORP
  - 主張：設備・環境工学上の実質的な接点は『資材・機器のトレーディングと取引先関係』(ダイキン保有、建材・鋼材、機電設備)に在り、技術的付加価値ではなく調達・金融・販売網機能を通じて価値を生む。
  - 予測：空調機器メーカー等との取引は政策保有株式の保有目的欄に現れる; 研究開発欄は長期にわたり特記事項なしで推移する; 設備関連の収益は取引高・手数料型で技術開発投資を伴わない ／ 反証条件：提出会社または子会社が空調・熱源・設備サービスで自社技術・特許・保守契約を持ち、収益の主要部分を占めることが示されれば棄却

## 検証（0）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|

## 転用（0）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|

## 反例（0）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
