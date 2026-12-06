# 証拠パック｜SUMITOMO_CORP｜general（正本台帳からの自動生成・引用は各レコードIDで行う）

## 法人同定

```json
{
 "status": "verified",
 "legal_name": "住友商事株式会社",
 "legal_name_en": "Sumitomo Corporation",
 "corporate_number": "1010001008692",
 "securities_code": "8053",
 "listed": true,
 "established": "1919-12-24（大阪北港株式会社として設立。1952年に住友商事へ改称）",
 "headquarters": "東京都千代田区（2018年9月に中央区から本店移転）",
 "boundaries": [
  {
   "period": "1919-1952",
   "entity": "大阪北港→住友土地工務→日本建設産業→住友商事",
   "relation": "predecessor",
   "scope_note": "同一法人の商号変更。1950年に設計監理部門を日建設計として分離",
   "source_ids": [
    "S-SUMITOMO_CORP-G-001"
   ]
  },
  {
   "period": "FY2014-FY2025",
   "entity": "住友商事株式会社連結",
   "relation": "self",
   "scope_note": "IFRS連結。単体（提出会社）は別指標。SCSK・サミット等の子会社と持分法適用会社（JCOM、三井住友ファイナンス＆リース等）を含む／含まない範囲に注意",
   "source_ids": [
    "S-SUMITOMO_CORP-G-001",
    "S-SUMITOMO_CORP-G-002"
   ]
  },
  {
   "period": "2026-03",
   "entity": "SCSK株式会社",
   "relation": "subsidiary",
   "scope_note": "公開買付けにより上場廃止、完全子会社化の方向",
   "source_ids": [
    "S-SUMITOMO_CORP-G-001"
   ]
  }
 ],
 "consolidation_notes": "連結IFRS（FY2014以降確認）。1株指標は2026年7月1日の4分割前基準。法人番号は未取得（国税庁サイト未確認）のためnull。",
 "single_source_fields": [],
 "verification_issues": [],
 "source_ids": [
  "S-SUMITOMO_CORP-G-001",
  "S-SUMITOMO_CORP-G-002",
  "S-SUMITOMO_CORP-E-001",
  "S-SUMITOMO_CORP-E-003",
  "S-CORE-009",
  "S-SUMITOMO_CORP-E2-014",
  "S-SUMITOMO_CORP-E2-001",
  "S-SUMITOMO_CORP-G2-005",
  "S-SUMITOMO_CORP-G2-004"
 ]
}
```

## 資料（25）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-009 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 8053.T (Sumitomo Corporation) | https://query1.finance.yahoo.com/v8/finance/chart/8053.T?range=max&interval=1mo&events=div,split |
| S-SUMITOMO_CORP-G-001 | securities_report | 関東財務局提出（EDINET） | 2026-06-12 | FY2025 (2025-04〜2026-03) | partial |  | 住友商事株式会社 有価証券報告書 第158期（2025年4月〜2026年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YARD.pdf |
| S-SUMITOMO_CORP-G-002 | securities_report | 関東財務局提出（EDINET） | 2019-06-21 | FY2018 (2018-04〜2019-03); 5年指標はFY2014〜FY | partial |  | 住友商事株式会社 有価証券報告書 第151期（2018年4月〜2019年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100G2LA.pdf |
| S-SUMITOMO_CORP-G-003 | diet_record | 国立国会図書館 国会会議録検索システム | 1996-06-20 | 1996年6月（銅不正取引判明直後） | partial |  | 参議院 決算委員会 会議録（1996年6月20日）住友商事銅地金取引に関する質疑 | https://kokkai.ndl.go.jp/txt/113614103X00119960620/133 |
| S-SUMITOMO_CORP-G-004 | diet_record | 国立国会図書館 国会会議録検索システム | 2001-11-28 | 2001年11月（事件・代表訴訟・和解の事後言及） | partial |  | 衆議院 法務委員会 会議録（2001年11月28日 住友商事銅不正取引事件の言及） | https://kokkai.ndl.go.jp/txt/115305206X01420011128/218 |
| S-SUMITOMO_CORP-G-005 | diet_record | 国立国会図書館 国会会議録検索システム | 2017-02-08 | 2017年2月（資源事業の損失への言及） | partial |  | 参議院 資源エネルギーに関する調査会 会議録（2017年2月8日） | https://kokkai.ndl.go.jp/txt/119314396X00120170208/12 |
| S-SUMITOMO_CORP-G-006 | diet_record | 国立国会図書館 国会会議録検索システム | 2001-11-27 | 2001年11月 | partial |  | 衆議院 法務委員会 会議録（2001年11月27日）住友商事銅不正取引事件・代表訴訟への言及 | https://kokkai.ndl.go.jp/txt/115305206X01320011127/30 |
| S-SUMITOMO_CORP-G-007 | recruitment | 住友商事 | None | 現行 | not_retrieved |  | 住友商事 採用情報ページ（取得試行） | https://www.sumitomocorp.com/ja/jp/careers |
| S-SUMITOMO_CORP-G2-001 | securities_report | 関東財務局提出（EDINET） | 2016-06-24 | FY2015 (2015-04-01〜2016-03-31); 5年指標はFY2 | partial |  | 住友商事株式会社 有価証券報告書 第148期（2015年4月〜2016年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S1007V4T.pdf |
| S-SUMITOMO_CORP-G2-002 | securities_report | 住友商事（EDINET提出データの出力版） | 2008-06-20 | FY2007 (2007-04-01〜2008-03-31); 5年指標はFY2 | partial |  | 住友商事株式会社 有価証券報告書 第140期（2007年4月〜2008年3月）（会社IRサイト掲載の提出データ出力版） | https://www.sumitomocorp.com/-/media/Files/hq/ir/report/yuho/2007/yuho140.pdf |
| S-SUMITOMO_CORP-G2-003 | securities_report | 関東財務局提出（EDINET） | 2026-06-12 | FY2025 (2025-04-01〜2026-03-31) | partial | S-SUMITOMO_CORP-G-001 | 住友商事株式会社 有価証券報告書 第158期（2025年4月〜2026年3月）（W1B追加読了：人財・リスク・沿革） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YARD.pdf |
| S-SUMITOMO_CORP-G2-004 | integrated_report | 住友商事 | 2025 | FY2024 (2024-04-01〜2025-03-31)、一部2025年4月 | partial |  | 住友商事 統合報告書2025（全体版PDF） | https://www.sumitomocorp.com/jp/-/media/Files/hq/ir/report/investors-guide/2025/ar2025jp_all.pdf |
| S-SUMITOMO_CORP-G2-005 | government | 国税庁 | 2018-09-20 | 2026-12時点の公表情報（最終更新2018-09-20） | full |  | 国税庁 法人番号公表サイト 住友商事株式会社（変更履歴情報） | https://www.houjin-bangou.nta.go.jp/henkorireki-johoto.html?selHouzinNo=1010001008692 |
| S-SUMITOMO_CORP-G2-006 | recruitment | 住友商事 | 2026-01 | 2027年度入社新卒採用（2026年1月現在） | full |  | 住友商事 新卒採用 募集要項（2027年度入社） | https://sumitomocorp-recruiting.com/recruit/new-graduate/description/ |
| S-SUMITOMO_CORP-G2-007 | diet_record | 国立国会図書館 国会会議録検索システム | 2022-04-14 | 2022年4月（住友商事の気候変動方針改定への言及） | partial |  | 参議院 外交防衛委員会 会議録（2022年4月14日）マタバリ石炭火力・住友商事の方針改定への質疑 | https://kokkai.ndl.go.jp/txt/120813950X00920220414/92 |
| S-SUMITOMO_CORP-G2-008 | diet_record | 国立国会図書館 国会会議録検索システム | 2025-05-27 | 2025年5月（2019年の就職活動中の事件への議員言及） | partial |  | 参議院 厚生労働委員会 会議録（2025年5月27日）就職活動中のハラスメントに関する質疑 | https://kokkai.ndl.go.jp/txt/121714260X01520250527/76 |
| S-SUMITOMO_CORP-G2-009 | diet_record | 国立国会図書館 国会会議録検索システム | 2023-11-10 | 2023年11月 | partial |  | 衆議院 環境委員会 会議録（2023年11月10日）輸入木質バイオマス発電と商社の関与 | https://kokkai.ndl.go.jp/txt/121204006X00220231110/80 |
| S-SUMITOMO_CORP-G2-010 | news | ロイター | 2024-05-02 | 2024年1〜3月期（FY2023 Q4） | full |  | ロイター「住商、マダガスカルのニッケル事業で減損 あらゆる選択肢検討」 | https://jp.reuters.com/markets/world-indices/5LHWO336TZL2BDCHSS4U5D7UNQ-2024-05-02/ |
| S-SUMITOMO_CORP-G2-011 | news | Reuters | 2026-06-08 | 2026年5〜6月 | partial |  | Reuters "Sumitomo finances Ambatovy stake sale to exit project, sources say" | https://www.reuters.com/world/africa/sumitomo-finances-ambatovy-stake-sale-exit-project-sources-say-2026-06-08/ |
| S-SUMITOMO_CORP-G2-012 | news | 日本経済新聞 | 2026-05-02 | 2026年5月 | partial |  | 日本経済新聞「住商、マダガスカルのニッケル事業撤退 今期損失700億円 英資源投資会社に売却」 | https://www.nikkei.com/article/DGKKZO96033700R00C26A5TB0000/ |
| S-SUMITOMO_CORP-G2-013 | news | 日本経済新聞 | 2020-07-20 | 2020年4〜6月期 | partial |  | 日本経済新聞「住友商事、4～6月期 ニッケル鉱山減損550億円」 | https://www.nikkei.com/article/DGXMZO61732420Q0A720C2DTA000/ |
| S-SUMITOMO_CORP-G2-014 | academic_paper | CiNii Research（国立情報学研究所） | 2014-11-22 | 2014年11月（FY2014赤字決算の時期） | metadata_only |  | CiNii Research 記録「4番手総合商社の苦衷 住友商事：資源大敗の研究」週刊東洋経済 2014-11-22 | https://cir.nii.ac.jp/crid/1522825130813276928 |
| S-SUMITOMO_CORP-G2-015 | company_web | 住友商事 | 2016 | FY2001〜FY2015 | partial |  | 住友商事 2001年度〜2015年度：有価証券報告書（IRライブラリ索引） | https://www.sumitomocorp.com/ja/jp/ir/report/yuka/20012015 |
| S-SUMITOMO_CORP-GR-001 | securities_report | 住友商事（EDINET提出データの出力版） | 2010-06-21 | FY2009 (2009-04-01〜2010-03-31); 5年指標はFY2 | full |  | 住友商事株式会社 有価証券報告書 第142期（2009年4月〜2010年3月）（会社IRサイト掲載の提出データ出力版） | https://www.sumitomocorp.com/-/media/Files/hq/ir/report/yuho/2009/yuho142.pdf |
| S-TRG-G-002 | statutory_filing | 住友商事株式会社（EDINET提出） | 2021-06-18 | FY2020（2017年3月期〜2021年3月期） | partial |  | 住友商事株式会社 有価証券報告書 第153期（2020年4月1日〜2021年3月31日） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100LJW1.pdf |

## 査読記録の範囲と限界（28）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-SUMITOMO_CORP-G-001 | S-SUMITOMO_CORP-G-001 | partial | 288頁中の財務諸表注記・リスク全文・ガバナンス詳細・報酬・子会社一覧・図表（画像）は未読。キャッシュ・フロー・アロケーション図は画像のため数値未取得。役員一覧は一部のみ。 |
| R-SUMITOMO_CORP-G-002 | S-SUMITOMO_CORP-G-002 | partial | 199頁中の大半（リスク、役員、注記）は未読。FY2014赤字の個別原因は本資料で未確認。 |
| R-SUMITOMO_CORP-G-003 | S-SUMITOMO_CORP-G-003 | excerpt | 会議録の該当発言のみ。事件全体の経緯・原因分析は別資料が必要。議員の「1960億円」等は発言者の換算。 |
| R-SUMITOMO_CORP-G-004 | S-SUMITOMO_CORP-G-004 | excerpt | 国会議員の発言であり当事者資料ではない。和解額『四億三千万円』は発言のまま（単位・内容の確認は未了）。 |
| R-SUMITOMO_CORP-G-005 | S-SUMITOMO_CORP-G-005 | excerpt | 議員による報道引用であり、損失の内訳・事業名は未確認。独立検証は未了。 |
| R-SUMITOMO_CORP-G-006 | S-SUMITOMO_CORP-G-006 | excerpt | 発言の一部のみ。裁判記録自体は未取得。 |
| R-SUMITOMO_CORP-G-007 | S-SUMITOMO_CORP-G-007 | metadata | 採用区分・初期配属・研修の公式記述は取得できず。有報の人的資本記述で代替。 |
| R-TRG-G-002 | S-TRG-G-002 | partial | 減損の案件別内訳は未読。 |
| R-SUMITOMO_CORP-G2-001 | S-SUMITOMO_CORP-G2-001 | partial | 関係会社の状況の一覧表、リスク本文、役員全員の略歴、財務諸表注記は未読。表はpdftotext -layoutの抽出で、数値は目視で原表と照合したが全桁の機械照合は未実施。 |
| R-SUMITOMO_CORP-G2-002 | S-SUMITOMO_CORP-G2-002 | partial | 会計基準が米国会計基準でIFRS（FY2015以降）と非連続。沿革・役員・関係会社の本文は未読。EDINET上の原本DOCIDは未特定で、会社IRサイトのEDINET提出データ出力版を引用。 |
| R-SUMITOMO_CORP-G2-003 | S-SUMITOMO_CORP-G2-003 | partial | キャッシュ・フロー・アロケーション図（p.21付近）は画像で数値未取得。288頁中の大半は既存レビューまたは未読。 |
| R-SUMITOMO_CORP-G2-004 | S-SUMITOMO_CORP-G2-004 | partial | 対象期間はFY2024（2025年3月期）で、有報FY2025より1年古い。他の章（社長メッセージ、ガバナンス座談会等）は未読。離職率の開示は確認できず。 |
| R-SUMITOMO_CORP-G2-005 | S-SUMITOMO_CORP-G2-005 | full | 登記簿（履歴事項全部証明書）そのものではない。 |
| R-SUMITOMO_CORP-G2-006 | S-SUMITOMO_CORP-G2-006 | full | 旧URL(/ja/jp/careers)は404のため別ドメインの採用サイトを使用。過去の採用実績ページは未取得。 |
| R-SUMITOMO_CORP-G2-007 | S-SUMITOMO_CORP-G2-007 | excerpt | 政府答弁の一部。企業の判断理由は政府が説明する立場にないとされ、動機は未確認。API検索結果の当該発言のみ。 |
| R-SUMITOMO_CORP-G2-008 | S-SUMITOMO_CORP-G2-008 | excerpt | 議員の発言であり、事実認定（裁判・行政記録）は未確認。個人の氏名は記録しない。 |
| R-SUMITOMO_CORP-G2-009 | S-SUMITOMO_CORP-G2-009 | excerpt | 議員の発言であり、資本関係は有報（関係会社の状況）との照合が必要。 |
| R-SUMITOMO_CORP-G2-010 | S-SUMITOMO_CORP-G2-010 | full | 記事の文言のみ。エリオットの出資は匿名の関係者談で未確認。 |
| R-SUMITOMO_CORP-G2-011 | S-SUMITOMO_CORP-G2-011 | partial | 記事の途中までの取得。金額は記事中の記述（匿名の関係者を含む）で、有報・適時開示との照合は未了。 |
| R-SUMITOMO_CORP-G2-012 | S-SUMITOMO_CORP-G2-012 | excerpt | 会員限定記事で本文は未読。 |
| R-SUMITOMO_CORP-G2-013 | S-SUMITOMO_CORP-G2-013 | excerpt | 記事の範囲のみ。19年3月期の「約150億円」は有報の104億円と差があり、定義差の可能性。 |
| R-SUMITOMO_CORP-G2-014 | S-SUMITOMO_CORP-G2-014 | metadata | 記事本文は未読。題名が示す内容の裏付けにはならない。 |
| R-SUMITOMO_CORP-G2-015 | S-SUMITOMO_CORP-G2-015 | partial | 索引のみ。 |
| R-SUMITOMO_CORP-GR-001 | S-SUMITOMO_CORP-GR-001 | partial | 米国会計基準でIFRS期間と非連続。リスク・注記・セグメント・役員全員の略歴は未読。IRサイト掲載版で、EDINET原本との同一性は表紙の提出日時（2010/06/21）のみで確認。 |
| R-SUMITOMO_CORP-GR-002 | S-TRG-G-002 | partial | 一過性損益の会社定義による全社合計は本文で確認できず、注記記載分のみを集計。FY2019の一過性の全体は未取得。 |
| R-SUMITOMO_CORP-GR-003 | S-SUMITOMO_CORP-G2-001 | partial | IFRS初度適用年（FY2010）は5年表に含まれない。役員の出身部門は略歴の記載範囲に限られる。 |
| R-SUMITOMO_CORP-GR-004 | S-SUMITOMO_CORP-G2-002 | partial | 連結従業員の増加の内訳（M&A・連結範囲拡大・子会社の内部成長）は未分解。 |
| R-SUMITOMO_CORP-GR-005 | S-SUMITOMO_CORP-G-002 | partial | 持分法による投資損益のうち同事業の操業損益の金額は本文で確認できず、報道の約150億円との差は未解決。 |

## 主張（96）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-SUMITOMO_CORP-G-001 | fact | 1919 | history | 1919年12月24日に大阪北港株式会社として設立され、大阪北港地帯の埋立・整地・港湾修築と不動産経営を行った。 | S-SUMITOMO_CORP-G-001@【沿革】p.4(support) | 有報の沿革記述に基づく。 |
| C-SUMITOMO_CORP-G-002 | fact | 1944 | history,business | 1944年に株式会社住友ビルデイングを合併し住友土地工務株式会社と改称、長谷部竹腰建築事務所の営業を譲り受け不動産経営と土木建築の設計・監理を営む総合不動産会社となった。 | S-SUMITOMO_CORP-G-001@【沿革】p.4(support) |  |
| C-SUMITOMO_CORP-G-003 | fact | 1945-1952 | history | 1945年11月に終戦後の新分野として商事部門へ進出し日本建設産業株式会社と改称、1952年6月に住友商事株式会社へ改称した。住友連系各社の製品と各業界大手生産会社の製品を扱った。 | S-SUMITOMO_CORP-G-001@【沿革】p.4(support) |  |
| C-SUMITOMO_CORP-G-004 | fact | 1950 | history,business | 1950年7月に土木建築の設計監理部門を日建設計工務株式会社（現・日建設計）として独立させた。 | S-SUMITOMO_CORP-G-001@【沿革】p.4(support) | 現在の資本関係は未確認。 |
| C-SUMITOMO_CORP-G-005 | fact | 1962-2001 | history,governance | 1962年に大阪・東京の営業部門を一体化して商品本部制（9本部）を導入し、1979年に4営業部門制、2001年に6グループのコーポレート部門と9事業部門28本部へ再編した。 | S-SUMITOMO_CORP-G-001@【沿革】p.4(support) |  |
| C-SUMITOMO_CORP-G-006 | fact | 2014-2024 | history,governance | 2014年に国内ブロック制を廃止、2015年にコーポレート部門のグループ制を廃止して担当役員制を導入、2024年4月に営業部門を戦略ビジネスユニット（SBU）に再編し9営業グループを設置した。 | S-SUMITOMO_CORP-G-001@【沿革】p.4(support) |  |
| C-SUMITOMO_CORP-G-007 | fact | 1969-2026 | history,business,finance | 1969年に住商コンピューターサービス（現SCSK）、1995年にジュピターテレコム（現JCOM）を設立した。2026年3月にSCSKは連結子会社SCインベストメンツ・マネジメントを通じた公開買付けで上場廃止となった。 | S-SUMITOMO_CORP-G-001@【沿革】p.4(support) | 買付価格・総額は未確認。 |
| C-SUMITOMO_CORP-G-008 | fact | 1996 | history,supplement,governance | 1996年6月、担当大臣は国会答弁で、住友商事職員の無許可の銅地金取引により会社が負担するおそれのある金額が約18億ドル程度と予想されると報告を受けていると述べた。米CFTCと英当局の調査に同社が協力する過程で判明したとされる。 | S-SUMITOMO_CORP-G-003@発言133（塚原国務大臣答弁）(support) | 最終損失額は別資料（未取得）。 |
| C-SUMITOMO_CORP-G-009 | fact | 1985-2001 | history,supplement,governance | 2001年の国会審議で議員は、同事件を、部長が銅地金の簿外取引による米国銀行への債務返済のため1985年から無許可の会社名義取引を続け約2,850億円の損害を与えた事件で、取締役の監督義務違反を理由とする代表訴訟を経て和解したと説明した。 | S-SUMITOMO_CORP-G-004@発言218(support); S-SUMITOMO_CORP-G-006@発言030(support) | 同じ国会会議録系統の複数発言のため独立証拠は1系統として扱う。原典（判決・和解文書）未確認。 |
| C-SUMITOMO_CORP-G-010 | fact | 2016-2017 | history,external,supplement | 2017年の国会調査会で議員が、日経新聞朝刊を引用して住友金属鉱山・住友商事の損失1,100億円に触れ、資源の評価能力の問題だと指摘した。 | S-SUMITOMO_CORP-G-005@発言012(support) | 損失の事業名はこの資料から確定できない。有報側との照合が必要。 |
| C-SUMITOMO_CORP-G-011 | fact | FY2014-FY2015 | history,finance | FY2014（2015年3月期）は親会社の所有者に帰属する当期損失△731.7億円（IFRS連結）で、翌FY2015は745.5億円の利益に回復した。 | S-SUMITOMO_CORP-G-002@【主要な経営指標等の推移】p.2(support) | 赤字の個別原因は本資料内で未確認。 |
| C-SUMITOMO_CORP-G-012 | fact | FY2017-FY2018 | history,finance,business | 2018年度にマダガスカルニッケル事業で約104億円の減損損失を計上した。前期（2017年度）はインドネシア商業銀行で151億円の減損があった。 | S-SUMITOMO_CORP-G-002@業績説明（減損）(support) | 金額は有報本文の記述（億円）。 |
| C-SUMITOMO_CORP-G-013 | fact | 2018-2026 | history,finance | 2018年5月に『中期経営計画2020』（2020年度までの3か年）、2024年度から『中期経営計画2026』（テーマ『No.1事業群』）を実施している。 | S-SUMITOMO_CORP-G-002@経営方針 中計2020(support); S-SUMITOMO_CORP-G-001@経営方針 pp.12-13(support) |  |
| C-SUMITOMO_CORP-G-014 | fact | 2022-2024 | history,governance,market | 2022年4月に東京証券取引所プライム市場へ移行し、2024年4月から監査等委員会設置会社となった。 | S-SUMITOMO_CORP-G-001@【沿革】p.4／ガバナンスの概要(support) | 監査等委員会設置会社への移行時期は『2024年4月よりスタートした中計2026において…移行』との記述による。 |
| C-SUMITOMO_CORP-G-015 | fact | FY2025-FY2026 | finance | FY2025の親会社の所有者に帰属する当期利益は6,003億円で過去最高。FY2026は6,300億円の過去最高更新を計画している（中東情勢等に備えた△300億円のバッファーを含む）。 | S-SUMITOMO_CORP-G-001@【経営方針】pp.12,20(support) | 計画は会社見通しであり実績ではない。 |
| C-SUMITOMO_CORP-G-016 | fact | FY2025 | finance,business | FY2025のセグメント別当期利益は、エネルギートランスフォーメーション1,024億円、輸送機・建機889億円、資源823億円、都市総合開発815億円、鉄鋼743億円、自動車632億円、化学品・エレクトロニクス・農業265億円、メディア・デジタル512億円、ライフスタイル△36億円、消去又は全社335億円（合計6,003億円）。 | S-SUMITOMO_CORP-G-001@pp.81-82 事業セグメント別当期利益(support) | 消去又は全社に繰越欠損金等への税効果計上が含まれる。 |
| C-SUMITOMO_CORP-G-017 | fact | FY2024-FY2025 | finance,business | FY2025の資源セグメント当期利益は823億円で前期911億円から88億円減（豪州石炭の価格下落・原料炭販売減、南ア鉄鉱石の価格下落、銅は価格上昇で増益）。 | S-SUMITOMO_CORP-G-001@p.82(support) |  |
| C-SUMITOMO_CORP-G-018 | fact | FY2024-FY2025 | finance | 親会社所有者帰属持分比率は2024年度末の40.0%から2025年度末の33.9%へ低下し、総資産は11.63兆円から13.64兆円へ増加した。 | S-SUMITOMO_CORP-G-001@【主要な経営指標等の推移】p.2(support) | 増加の要因別内訳は本調査では未取得。 |
| C-SUMITOMO_CORP-G-019 | fact | FY2026-FY2028 | finance | 会社は、財務健全性を大型投資実行前（2024年度末）の水準まで2028年度末までの3年間で戻す計画で、一方で株主還元方針は継続し戦略的投資も例年と同規模で実施するとしている。 | S-SUMITOMO_CORP-G-001@p.21(support) | 計画値であり実現は将来の検証対象。 |
| C-SUMITOMO_CORP-G-020 | fact | FY2025-FY2026 | finance,market | 株主還元方針は総還元性向40%以上、累進配当で、2026年5月に800億円（うち2025年度追加100億円、2026年度700億円）を上限とする自己株式取得を決定し、2026年7月1日付で1株を4株に分割する。 | S-SUMITOMO_CORP-G-001@p.22／配当政策(support) |  |
| C-SUMITOMO_CORP-G-021 | fact | FY2024-FY2025 | finance | FY2025の営業CFは8,135億円、投資CFは△1,559億円、財務CFは△2,525億円で、前年度（営業6,123億円、投資△4,614億円）に比べ投資支出が縮小した。 | S-SUMITOMO_CORP-G-001@【主要な経営指標等の推移】p.2(support) |  |
| C-SUMITOMO_CORP-G-022 | fact | FY2025 | finance,technology,business | FY2025の設備投資等の概要の記述は、都市総合開発グループでの国内オフィスビルの売却と国内オフィスビル土地建物の取得に限られ、研究開発活動は『特記事項なし』とされている。 | S-SUMITOMO_CORP-G-001@p.92-93 研究開発活動・設備投資等の概要(support) | 総合商社の主な投資は事業投資（金融資産）であり、設備投資記述は投資の全体像を示さない。 |
| C-SUMITOMO_CORP-G-023 | fact | FY2025-FY2026 | finance,business,history | 会社は2025年度に政策保有株式、ティーガイア、マイダス、北米メロン事業、Sekal ASの売却等の資産入替を進め、アンバトビーニッケル事業は2026年5月に全出資持分の譲渡契約を締結したとする。 | S-SUMITOMO_CORP-G-001@p.13(support) | 譲渡完了や損益影響は未確認。 |
| C-SUMITOMO_CORP-G-024 | fact | 2026-03-31 | market | 2026年3月末の大株主は日本マスタートラスト信託銀行（信託口）15.83%、STATE STREET BANK 505104 9.78%、日本カストディ銀行（信託口）5.40%、住友生命保険2.64%、ADR預託銀行1.85%（上位5件を確認）。 | S-SUMITOMO_CORP-G-001@【大株主の状況】(support) | 上位5件のみ確認。名義と実質所有は一致しない。 |
| C-SUMITOMO_CORP-G-025 | fact | FY2025 | market | 株主総利回りはFY2025で406.5%（比較指標TOPIX配当込み202.2%）で、5期前基準で前年から上昇。最高株価6,755円、最低2,786.5円（分割前）。 | S-SUMITOMO_CORP-G-001@【提出会社の経営指標等】p.3(support) | 算定起点は会社開示による。 |
| C-SUMITOMO_CORP-G-026 | fact | 2000-2026 | market | 東証8053.Tの月次終値データ（Yahoo由来の二次集約）が既存のS-CORE-009/M-CORE-033〜036にあり、2000年以降の最大ドローダウンは2007年6月→2008年11月の△66.5%。 | S-CORE-009@M-CORE-035(support) | 他の指標詳細は本タスクでは再取得しない。 |
| C-SUMITOMO_CORP-G-027 | fact | 1982-2024 | leaders,governance | 現社長上野真吾は1982年入社、2013年執行役員、2023年6月代表取締役副社長執行役員（金属事業部門、資源・化学品事業部門及びエネルギーイノベーション・イニシアチブ管掌）、2024年4月に社長執行役員CEOとなった。 | S-SUMITOMO_CORP-G-001@【役員の状況】(support) | 有報掲載の公的役員情報。 |
| C-SUMITOMO_CORP-G-028 | fact | 1984-2024 | leaders,governance | 取締役会長の兵頭誠之は1984年入社、2018年4月に社長執行役員CEO、2018年6月代表取締役社長、2024年4月取締役会長となった。 | S-SUMITOMO_CORP-G-001@【役員の状況】(support) | 在任中の事業部門の出身は抜粋範囲では未確認。 |
| C-SUMITOMO_CORP-G-029 | fact | 2019-2024 | leaders,business | 取締役副会長の南部智一は1982年入社で、2019年からメディア・デジタル事業部門長（CDO）、2022年に副社長（メディア・デジタル事業部門及び生活・不動産事業部門管掌）を務めた。 | S-SUMITOMO_CORP-G-001@【役員の状況】(support) |  |
| C-SUMITOMO_CORP-G-030 | fact | 2023-2026 | leaders,governance | 社長付取締役の清島隆之は2023年に人材・総務・法務担当役員（CAO・CCO）、2024年に企画・サステナビリティ・人材等の管掌副社長、副社長執行役員諸岡礼二は財務・経理・リスクマネジメントグループ長（CFO）を務め、コーポレート部門出身役員が経営中枢に存在する。 | S-SUMITOMO_CORP-G-001@【役員の状況】(support) | 全役員の出身部門の集計は未実施。 |
| C-SUMITOMO_CORP-G-031 | fact | 2026-06 | governance,leaders | 取締役15名のうち過半数の8名が独立社外取締役で、指名・報酬諮問委員会は過半数が社外取締役で社外取締役が委員長を務める。役員15名中女性3名（20%）。 | S-SUMITOMO_CORP-G-001@【役員の状況】／コーポレート・ガバナンスの概要(support) |  |
| C-SUMITOMO_CORP-G-032 | fact | 2026-06 | governance | 社外取締役の経歴には他社の元経営者（元NTT代表取締役社長、元日本航空、ユニ・チャーム社長等）が含まれる。 | S-SUMITOMO_CORP-G-001@【役員の状況】(support) | 有報の記述を要約。個別の氏名は記載しない。 |
| C-SUMITOMO_CORP-G-033 | fact | FY2025 | business,governance | 事業は9つの営業グループ（鉄鋼、自動車、輸送機・建機、都市総合開発、メディア・デジタル、ライフスタイル、資源、化学品・エレクトロニクス・農業、エネルギートランスフォーメーション）に区分され、戦略ビジネスユニット（SBU）が基本単位である。 | S-SUMITOMO_CORP-G-001@【事業の内容】p.5(support) | 2026年4月にメディア・デジタルはコミュニケーションサービスに改称、DX・ITグループをデジタル・AIグループとして営業グループ化。 |
| C-SUMITOMO_CORP-G-034 | fact | FY2025 | business,history | 不動産は都市総合開発グループ（不動産・工業団地・サステナブルシティ・基幹インフラ・デジタルインフラの開発・運営・アセットマネジメント、建設資材、機電設備、物流・保険）に属し、FY2025は資産回転の積極促進と大口案件の引渡しで当期利益815億円（前期771億円）。 | S-SUMITOMO_CORP-G-001@p.5, p.82(support) | 不動産単独の利益は未開示（グループ合計）。 |
| C-SUMITOMO_CORP-G-035 | fact | 2026-03-31 | business,employment,governance | 連結従業員数は82,488人（臨時22,032人）で、ライフスタイル16,885人（臨時12,710人）、メディア・デジタル21,583人が大きい。連結セグメント別従業員の大半はグループ会社（サミット、SCSK等）に所属する。 | S-SUMITOMO_CORP-G-001@【従業員の状況】p.177(support) | 『大半がグループ会社所属』は有報の主要関係会社表からの推論を含む。 |
| C-SUMITOMO_CORP-G-036 | fact | FY2025 | business,history | 三井住友ファイナンス＆リース、JCOM、ショップチャンネル等は持分法適用会社、SCSK・サミット・住友商事グローバルメタルズ等は連結子会社として主要関係会社に挙げられる（住友グループ他社との合弁を含む）。 | S-SUMITOMO_CORP-G-001@【事業の内容】p.5(support) |  |
| C-SUMITOMO_CORP-G-037 | fact | FY2026 | business,finance | FY2026の利益計画は成長8分野（デジタル、リース、不動産、エネルギーソリューション、鉄鋼、ヘルスケア、建機、アグリ）の積み上げで6,600億円、前年度比790億円増をSCSK・米国航空機リース会社の貢献等で見込む。 | S-SUMITOMO_CORP-G-001@pp.13,20(support) | 計画であり実績ではない。 |
| C-SUMITOMO_CORP-G-038 | fact | FY2026 | external,business | 有報は中東情勢（ホルムズ海峡の航行困難）による供給途絶と価格上昇を足元の経営環境として記載し、鉄鋼・自動車等のセグメント見通しに織り込んでいる。 | S-SUMITOMO_CORP-G-001@pp.16-17(support) | 同環境の独立確認は未実施（会社記述）。 |
| C-SUMITOMO_CORP-G-039 | fact | 2026-03-31 | employment,mid,senior,young | 提出会社の従業員数は4,938人、平均年齢43.3歳、平均勤続18年3か月、平均年間給与18,402,971円（前年度比5.5%増、嘱託除く18,906,975円）。うち他社への出向者は1,639人、嘱託は366人。 | S-SUMITOMO_CORP-G-001@【従業員の状況】p.177(support) | 個人情報なし。『出向者』は営業グループ等の出向先別の内訳は未確認。 |
| C-SUMITOMO_CORP-G-040 | fact | FY2018-FY2025 | employment,senior,mid | 単体の従業員数は2019年3月5,126人（平均42.6歳、勤続18年2か月、年間給与13,895,582円）から2026年3月4,938人（43.3歳、18年3か月、18,402,971円）へ、人数微減・給与は約32%増となった。 | S-SUMITOMO_CORP-G-001@p.177(support); S-SUMITOMO_CORP-G-002@提出会社の従業員状況(support) | 賞与・手当の算入基準が年により異なる可能性。 |
| C-SUMITOMO_CORP-G-041 | fact | 2026-03-31 | employment,culture,mid | 管理職に占める女性従業員の割合は11.2%、男性育休取得率79.6%、男女間賃金差異は全労働者63.1%（正規62.6%）。会社は差異の主因を、従来採用時に2つの職掌区分があり女性の多くが転居を伴う転勤のない事務職掌に属していたことと説明し、2022年に職掌を一本化した。 | S-SUMITOMO_CORP-G-001@p.178(support) | 会社の説明であり独立検証ではない。 |
| C-SUMITOMO_CORP-G-042 | fact | FY2025 | young,employment,culture,technology | 人材育成として、階層別研修と別子銅山訪問研修で住友の事業精神に触れる機会を設け、営業グループごとの研修、海外トレイニー派遣や事業会社への出向による現場経験、e-learning、2026年度からのデジタルスキル認定制度『Dグレード』を整備している。 | S-SUMITOMO_CORP-G-001@p.56(support) | 制度の実施規模・参加率は未取得。 |
| C-SUMITOMO_CORP-G-043 | fact | FY2025 | mid,senior,employment | 職務等級制度は、組織マネジメントを担うマネジメント職群と、専門性でプロジェクトを牽引するエキスパート職群の複線型で、Pay for Job, Pay for Performanceの考え方に基づく。 | S-SUMITOMO_CORP-G-001@pp.56-57, p.178(support) | 制度の運用実態（昇格比率等）は未確認。 |
| C-SUMITOMO_CORP-G-044 | fact | FY2025 | leaders,mid,governance,employment | 次世代経営人財については、社長・グループCEO・地域組織長によるタレントレビュー、グループ越境異動や異なるセグメントでの経験付与、Job Grading導入を進めており、有報は年功や属性にとらわれた配置から脱却できない場合に経営人財パイプラインが枯渇するリスクを明記している。 | S-SUMITOMO_CORP-G-001@pp.55-56(support) | リスクの自己認識であり、現状の実態を示すわけではない。 |
| C-SUMITOMO_CORP-G-045 | fact | FY2025 | culture,governance | 会社は『住友の事業精神』と経営理念を企業倫理のバックボーンとし、コーポレートガバナンス原則を策定している。 | S-SUMITOMO_CORP-G-001@ガバナンスの概要(support) | 理念の実際の行動への反映は別途検証が必要。 |
| C-SUMITOMO_CORP-G-046 | fact | FY2025 | technology,business | DX・AI面では、SCSKの完全子会社化を経てデジタル・AI戦略（DAIS）を策定し、事業現場でのデジタル・AI活用による収益性向上を掲げる。 | S-SUMITOMO_CORP-G-001@p.13(support) | 成果は未確認。 |
| C-SUMITOMO_CORP-G-047 | inference | FY2025 | governance,employment,mid | 【推論】単体従業員4,938人に対し連結82,488人であり、単体の約3分の1（1,639人）が他社へ出向しているため、人材形成と収益の多くは子会社・関連会社の現場を通じて行われていると推察される。 | S-SUMITOMO_CORP-G-001@p.177(support) | 出向先の構成・業務の実態は未確認。要検証。 |
| C-SUMITOMO_CORP-G-048 | inference | FY2014-FY2025 | history,finance,business | 【推論】FY2014赤字（△732億円）、FY2017のインドネシア銀行減損（151億円）、FY2018のマダガスカルニッケル減損（104億円）、2025年度のアンバトビー譲渡契約は、大型・海外・資源/金融系出資の評価時点の遅れが損益に現れる傾向を示唆する。 | S-SUMITOMO_CORP-G-001@p.13, p.2(support); S-SUMITOMO_CORP-G-002@業績説明(support) | 各案件の個別原因は未確認で、単一原因とは断定できない。 |
| C-SUMITOMO_CORP-G-049 | inference | 2014-2024 | governance,history | 【推論】2014年以降、国内ブロック制廃止（2014）、グループ制から担当役員制（2015）、SBU再編（2024）と、組織階層を簡素化し戦略単位へ権限を寄せる方向の再編が続いている。 | S-SUMITOMO_CORP-G-001@【沿革】p.4(support) | 組織図・権限規程は未取得。 |
| C-SUMITOMO_CORP-G-050 | interpretation | FY2025 | finance | 2025年度は自己資本比率が低下した一方で営業CFは過去5期で最大の8,135億円であり、財務健全性の低下を営業CFが補う構図が同時に観察される。 | S-SUMITOMO_CORP-G-001@p.2(support) | 営業CFと配当・投資の対応は未分解。 |
| C-TRG-G-008 | fact | FY2018-FY2025 |  | 提出会社従業員のうち他社への出向者は2019年3月期1,836人（従業員5,126人）、2021年3月期1,754人（5,240人）、2026年3月期1,639人（4,938人）で、出向比率は35.8%→33.5%→33.2%と緩やかに低下した。 | S-SUMITOMO_CORP-G-002@【従業員の状況】(2)提出会社 注1 p.12(support); S-TRG-G-002@【従業員の状況】(2)提出会社 注1 p.12(support); S-SUMITOMO_CORP-G-001@【従業員の状況】(2)提出会社 注1 p.177(support) | 2024年SBU再編直前（2024年3月期）の値は未取得。 |
| C-TRG-G-014 | fact | FY2018-FY2022 |  | 持分比率は2019年3月期35.0%から2020年3月期31.3%（親会社帰属包括損益△694億円）に低下し、2021年3月期も31.3%（当期損失△1,531億円）、2022年3月期33.4%、2023年3月期37.4%へ回復した。この間の投資CFは△2,034億円、△1,201億円、＋490億円、△915億円であった。 | S-TRG-G-002@p.1-2 主要な経営指標等の推移(support); S-SUMITOMO_CORP-G-001@p.2 主要な経営指標等の推移(support) | 損失の案件別内訳は未読。 |
| C-TRG-G-015 | fact | FY2025 |  | 2026年3月期の持分比率低下（40.0%→33.9%）について、会社は資産合計の増加＋2兆72億円の要因に営業資産の増加（貴金属リース取引に係る時価評価等）・円安・現金の増加を、株主資本の減少△199億円の要因にSCSK株式の追加取得による減少と配当・自己株式取得を挙げ、ネットDERは0.57→0.68倍となった。SCSK株式の追加取得は財務CFに区分され、投資CFは△1,559億円にとどまった。米国航空機リース会社の買収は2026年4月に完了した。 | S-SUMITOMO_CORP-G-001@p.87 (7)資産及び負債・資本, (8)キャッシュ・フロー; p.13 ②事業ポートフォリオ変革(support) | 各要因の金額内訳は開示されていない。 |
| C-SUMITOMO_CORP-G2-001 | fact | FY2014 | history,finance,business | FY2015（2016年3月期）有報は、2014年度に大型減損損失が発生したと明記し、前期（FY2014）には資源・化学品事業部門で米国タイトオイル開発・ブラジル鉄鉱石・米国シェールガス・豪州石炭等に計2,278億円、海外現地法人・海外支店で米国タイトオイル・米国タイヤ等に計750億円の減損損失及び引当金を計上したと記載している。 | S-SUMITOMO_CORP-G2-001@経営方針（BBBO2017）／資源・化学品事業部門・海外現地法人・海外支店の業績説明(support) | 前期比較の記述であり、FY2014有報本体（第147期）は未取得。2セグメント分の合計であり、全社の減損総額ではない。 |
| C-SUMITOMO_CORP-G2-002 | fact | FY2015 | history,finance,business | FY2015は減損損失計1,951億円（連結純利益への影響額ベース）を計上し、連結純利益は目標2,300億円に対し745億円となった。主な内訳はマダガスカルニッケル△770億円、南アフリカ鉄鉱石△183億円、Edgen Group△181億円、ブラジル鉄鉱石△146億円、チリ銅・モリブデン△140億円、豪州石炭△121億円、豪州穀物△114億円。 | S-SUMITOMO_CORP-G2-001@経営方針・中期経営計画「BBBO2017」・2015年度減損の主な事業の表(support) | 金額は連結純利益への影響額と記載されている。減損の個別の測定前提は注記を未読。 |
| C-SUMITOMO_CORP-G2-003 | fact | 2015-2026 | history,finance,business,external | マダガスカルニッケル（アンバトビー）事業の減損は、FY2015（有報記載の純利益影響△770億円）、FY2018（有報記載約104億円、凍結スナップショットC-012）、FY2023 Q4（ロイター報道約890億円）と複数回に及び、2026年5月に全持分売却が発表された。スナップショットが挙げる2018年度の約104億円のみでは累積の規模を表さない。 | S-SUMITOMO_CORP-G2-001@2015年度減損の主な事業の表(support); S-SUMITOMO_CORP-G2-010@記事全文(support); S-SUMITOMO_CORP-G2-012@リード(support) | 各年の金額は集計基準（税引後影響額か減損損失額か）が異なる可能性がある。 |
| C-SUMITOMO_CORP-G2-004 | fact | FY2015-FY2018 | finance,external | 日本経済新聞（2020-07-20）は、アンバトビーで16年3月期に770億円、19年3月期にも約150億円の損失を計上したと報じており、19年3月期の金額は有報記載（約104億円、スナップショットC-012）と一致しない。 | S-SUMITOMO_CORP-G2-013@記事本文(contradict); S-SUMITOMO_CORP-G2-001@2015年度減損の主な事業の表(support) | 差が減損損失と持分法損益等の定義差によるのか未確認。FY2018有報側の再確認が必要。 |
| C-SUMITOMO_CORP-G2-005 | fact | FY2023 | history,finance,external | 2024年5月2日、社長は記者会見でアンバトビーについて「実質全損」と述べ、2024年1〜3月期に約890億円の減損損失を計上し、ミャンマー通信事業の引当やグローバル青果事業の減損等を含む一過性損失は計約1,500億円に達した（ロイター）。 | S-SUMITOMO_CORP-G2-010@記事本文(support) | 会見発言の報道による引用で、適時開示本文は未取得。 |
| C-SUMITOMO_CORP-G2-006 | fact | 2026 | finance,external | 住友商事はアンバトビーの全持分（約54%）を2026年9月末までに売却し、報道によれば2027年3月期に約700億円（ロイターは4.18億ドル）の損失を計上する。ロイターによれば売却に際し買い手へ金融支援を行い、累計投資額は約30億ドル、累計損失は約25億ドルとされる。 | S-SUMITOMO_CORP-G2-012@リード(support); S-SUMITOMO_CORP-G2-011@冒頭要約(support) | 日経とロイターは損失の定義・換算が異なる。ロイターの融資記述は匿名情報源。 |
| C-SUMITOMO_CORP-G2-007 | fact | FY2007-FY2015 | finance,history | FY2007（2008年3月期、米国会計基準）の連結純利益は2,389億円、FY2015（IFRS）は745億円、FY2014は△731.7億円で、FY2011〜FY2013（IFRS）は2,231〜2,507億円であり、純利益水準は期間を通じて大きく変動している。 | S-SUMITOMO_CORP-G2-002@主要な経営指標等の推移 p.1(support); S-SUMITOMO_CORP-G2-001@主要な経営指標等の推移 p.2(support) | FY2007は米国会計基準、FY2011以降はIFRSで連続しない。 |
| C-SUMITOMO_CORP-G2-008 | fact | FY2015 | finance | FY2015は営業CF5,997億円、投資CF△854億円、財務CF△5,072億円で、親会社所有者帰属持分比率は28.8%（FY2014は27.5%）であった。 | S-SUMITOMO_CORP-G2-001@主要な経営指標等の推移 p.2(support) |  |
| C-SUMITOMO_CORP-G2-009 | fact | FY2007-FY2025 | employment,mid,senior | 提出会社の従業員数は、FY2007 4,795人（平均42才、平均年間給与14,029,374円、他社出向1,562人）、FY2015 5,204人（42.9才、12,556,251円、出向1,814人）、FY2025 4,938人（43.3歳、18,402,971円、出向1,639人）で、出向者の比率は約33%（FY2007）、約35%（FY2015）、約33%（FY2025）と概ね3分の1で推移している。 | S-SUMITOMO_CORP-G2-002@従業員の状況 p.10(support); S-SUMITOMO_CORP-G2-001@従業員の状況 p.12(support) | FY2025の数値は既存資料S-SUMITOMO_CORP-G-001を参照（W1Bでは再計算せず）。出向者比率は筆者による計算。 |
| C-SUMITOMO_CORP-G2-010 | fact | FY2007-FY2025 | employment,mid,senior | 単体の平均年間給与は、FY2007の14.03百万円からFY2015の12.56百万円へ低下した後、FY2018の13.90百万円（既存資料）、FY2025の18.40百万円（既存資料）へ上昇しており、スナップショットが示す約32%増（FY2018→FY2025）は2015年前後の低水準からの回復局面を含む。 | S-SUMITOMO_CORP-G2-002@従業員の状況 p.10(support); S-SUMITOMO_CORP-G2-001@従業員の状況 p.12(support) | 給与は賞与・時間外手当を含み、年齢・人員構成の影響を受ける。FY2015の低下は赤字（減損）の影響を含む可能性があるが因果は未検証。 |
| C-SUMITOMO_CORP-G2-011 | fact | FY2015 | leaders,governance | FY2015有報の役員は男性18名・女性1名（女性比率5%）で、FY2025（役員15名中女性3名、20%）と比べ、女性比率は上昇している。FY2015の社外取締役の構成は抜粋範囲では未確認。 | S-SUMITOMO_CORP-G2-001@【役員の状況】冒頭 (男性18名 女性1名)(support) | FY2025側は既存資料を参照。FY2015の社外取締役人数は未取得。 |
| C-SUMITOMO_CORP-G2-012 | fact | FY2015 | leaders,governance | FY2015有報の役員欄は、代表取締役社長が1974年入社、取締役会長が1971年入社、輸送機・建機担当の副社長が1976年入社であり、通商産業省出身で2010年に当社執行役員に就いた者が資源・化学品事業部門長（取締役専務執行役員）を務める。 | S-SUMITOMO_CORP-G2-001@【役員の状況】(support) | 本人の氏名は記載しない（役員だが略歴情報のみ記録）。抜粋範囲は役員冒頭の5名のみ。 |
| C-SUMITOMO_CORP-G2-013 | fact | FY2015-FY2025 | governance,business,finance | FY2015有報の事業等のリスクは(1)期間損益変動、(2)中期経営計画未達、(3)事業環境変化、(4)競争関係、(5)取引先の信用、(6)投資等、(7)鉱物資源・石油・ガス開発・生産、(8)金利・為替・商品市況、(9)不動産等固定資産の価値下落など、事項列挙型であった。FY2025有報は、リスクマネジメントの基本方針・体制から始まり、事業投資に係るリスク管理（新規投資時の投資案件選定指針（2021年策定）、100日プラン、撤退候補の洗い出し、AIプラットフォーム）を詳述する構成へ変わっている。 | S-SUMITOMO_CORP-G2-001@【事業等のリスク】項目見出し(support); S-SUMITOMO_CORP-G2-003@【事業等のリスク】(2)事業投資に係るリスク p.73(support) | FY2015のリスク本文、FY2025のリスク全項目は未読。構成変化の因果（減損の経験）は有報自体には明記を確認していない。 |
| C-SUMITOMO_CORP-G2-014 | fact | 2021 | governance,history | FY2025有報は、2021年に過去の大型投資案件の計画未達・損失の要因を網羅的に分析して投資案件選定指針を設定したと記載している。 | S-SUMITOMO_CORP-G2-003@【事業等のリスク】(2)事業投資に係るリスク (a)新規投資実行時 p.73(support) | 指針の内容・適用結果は未確認。 |
| C-SUMITOMO_CORP-G2-015 | fact | FY2007,FY2015 | finance,business | FY2015有報の設備投資等の概要は「米国オフィスビルの一部を売却」のみで、FY2007有報は「重要な設備投資及び重要な設備の除却、売却等はありません」であり、設備投資の記述は両期とも軽微である。 | S-SUMITOMO_CORP-G2-001@【設備投資等の概要】(support); S-SUMITOMO_CORP-G2-002@設備投資等の概要 p.40(support) | 投資事業（持分法・事業投資）の規模は設備投資等の概要には現れない。 |
| C-SUMITOMO_CORP-G2-016 | fact | 2001-2018 | history | 住友商事の本店は、FY2015有報では東京都中央区晴海1丁目8番11号であり、FY2025有報の沿革は2018年9月に東京都千代田区（現在地）へ本店を移転したと記載し、法人番号公表サイトも2018年9月18日の所在地変更（晴海→大手町二丁目3番2号）を記録している。 | S-SUMITOMO_CORP-G2-001@表紙(support); S-SUMITOMO_CORP-G2-003@【沿革】p.4／表紙(support); S-SUMITOMO_CORP-G2-005@変更履歴情報(support) |  |
| C-SUMITOMO_CORP-G2-017 | fact | 2026 | supplement | 住友商事株式会社の法人番号は1010001008692、2015年10月5日指定で、本店所在地は東京都千代田区大手町二丁目3番2号である。 | S-SUMITOMO_CORP-G2-005@法人番号・変更履歴(support) | 登記簿本体は未取得。 |
| C-SUMITOMO_CORP-G2-018 | fact | FY2003-FY2007 | employment,business,history | FY2007有報（米国会計基準）では連結従業員は68,633人（臨時19,300人）で、FY2003の33,799人から約2倍に増え、増加の主な理由としてバナナ事業関連の事業拡大が注記されている。 | S-SUMITOMO_CORP-G2-002@主要な経営指標等の推移 p.1／従業員の状況 p.10(support) | 従業員数の増加はFY2004以降の連結範囲拡大も含み、増加要因の全体は未分解。 |
| C-SUMITOMO_CORP-G2-019 | fact | FY2022-FY2024 | young,employment,culture | 統合報告書2025によれば、新卒採用者数は2022〜2024年度で101名（男72・女29）、100名（63・37）、98名（62・36）、キャリア採用者数は75名、88名、64名で、新入社員に占めるWILL選考経由は約30%、WILL選考導入前比でエントリー者数は19%増とされる。 | S-SUMITOMO_CORP-G2-004@p.78 非財務指標サマリー／人的資本（WILL選考）(support) | 対象は単体。離職者数・離職率は確認できず。 |
| C-SUMITOMO_CORP-G2-020 | fact | 2027年度入社 | young,employment | 採用サイトの募集要項（2026年1月現在）は、2027年度入社の新卒採用を「プロフェッショナル職」、採用予定数「100名程度」、初任給学卒335,000円・院了375,000円とし、変更の範囲は会社の定める全ての所属・業務としている。 | S-SUMITOMO_CORP-G2-006@募集要項(support) | 公式の採用ページのみで第三者検証は未実施。 |
| C-SUMITOMO_CORP-G2-021 | fact | FY2024-FY2026 | young,culture,employment | 住友商事は新卒採用で、内定時に初期配属先を確約するWILL選考（2025年4月入社から）と、確約しないOPEN選考を併設している。 | S-SUMITOMO_CORP-G2-004@人的資本（WILL選考比率）(support); S-SUMITOMO_CORP-G2-006@募集要項（採用サイト）(context) | WILL選考の実際の配属・定着の結果は未確認。 |
| C-SUMITOMO_CORP-G2-022 | fact | FY2024 | employment,mid,senior,culture | 統合報告書2025（FY2024）の人員データは、単体従業員5,086人、平均年齢43.2歳、平均勤続18年4カ月、女性管理職数306名（比率10.4%）、男女間賃金差異61.4%、男性育児休業取得率78.6%である。 | S-SUMITOMO_CORP-G2-004@p.78 非財務指標サマリー(support) | FY2025有報（女性管理職比率11.3%等）とは年度が異なる。 |
| C-SUMITOMO_CORP-G2-023 | fact | FY2024-FY2025 | employment,mid,senior,culture | FY2025有報によれば、全管理職に占めるキャリア採用比率は2024年度13.7%、2025年度14.6%、女性管理職比率は10.4%から11.3%（単体）、女性部長級比率は2.6%で横ばい（目標10%以上）である。 | S-SUMITOMO_CORP-G2-003@人的資本 モニタリング指標 p.59-60(support) | FY2025有報の他の個所の「11.2%」（既存主張）との差は算定時点または定義の違いの可能性があり未確認。 |
| C-SUMITOMO_CORP-G2-024 | fact | FY2025 | employment,young,mid | FY2025有報は人財獲得を明示的なリスクとして挙げ、デジタル・AIやGXの進展に伴う高度専門人財の獲得競争の中で採用・育成が想定通り進まない場合の戦略停滞を記載している。 | S-SUMITOMO_CORP-G2-003@人的資本 リスク・機会 p.57付近(support) | リスクの顕在化度合いは未検証。 |
| C-SUMITOMO_CORP-G2-025 | fact | FY2024-FY2025 | business,governance | 連結子会社数は2025年3月末で315社（日本92社・海外223社）、持分法適用会社192社（合計507社）で、FY2025有報の事業等のリスクは連結子会社327社・持分法適用会社192社（期末）と記載している。 | S-SUMITOMO_CORP-G2-004@p.79 企業情報(support); S-SUMITOMO_CORP-G2-003@【事業等のリスク】(2)事業投資に係るリスク p.73(support) | 年度が異なる（FY2024末とFY2025末）。連結範囲の増減要因は未分解。 |
| C-SUMITOMO_CORP-G2-026 | fact | 2022 | external,business,governance | 国会会議録（2022-04-14）で外務省担当者は、住友商事が2022年2月28日に気候変動方針を改定し、バングラデシュ・マタバリ石炭火力のフェーズ2に実質参画しない旨を明らかにしたことを承知していると答弁した。 | S-SUMITOMO_CORP-G2-007@発言092(support) | 企業側の一次資料（方針改定の開示）は未取得。 |
| C-SUMITOMO_CORP-G2-027 | fact | 2023 | external,business | 国会会議録（2023-11-10）で議員は、酒田バイオマス及びサミット半田パワーを住友商事の100%出資の発電所として例示し、輸入木質バイオマス発電で商社の関与を問うた。 | S-SUMITOMO_CORP-G2-009@発言080(context) | 議員の発言のみ。出資関係の事実確認は有報の関係会社の状況が必要。 |
| C-SUMITOMO_CORP-G2-028 | fact | 2019,2025 | external,young,culture | 国会会議録（2025-05-27）で議員は、2019年に住友商事等で就職活動中の学生に対する事件が起きたと発言した。 | S-SUMITOMO_CORP-G2-008@発言076(context) | 事実認定は裁判・行政記録で確認していない。会社の対応は未確認。 |
| C-SUMITOMO_CORP-G2-029 | fact | 2014 | external,history | CiNii Researchに「4番手総合商社の苦衷 住友商事：資源大敗の研究」（週刊東洋経済、2014-11-22）の記録があり、FY2014赤字（2015年3月期）の時期に外部の経済誌が資源投資の失敗を特集していたことを示す。 | S-SUMITOMO_CORP-G2-014@書誌メタデータ(context) | 題名のみで内容は未読。 |
| C-SUMITOMO_CORP-G2-030 | inference | FY2014-FY2026 | history,finance,business | 【推論】FY2014赤字とFY2015の大型減損、FY2023 Q4の「実質全損」、2026年の売却決定は、資源上流の大型出資で損失の確定が複数年にわたり繰り返された点で共通しており、FY2015有報が示す減損の主な事業にアンバトビーが含まれることから、同事業の損失計上は10年以上続いた。 | S-SUMITOMO_CORP-G2-001@2015年度減損の主な事業の表(support); S-SUMITOMO_CORP-G2-010@記事(support); S-SUMITOMO_CORP-G2-012@リード(support) | 資源以外の損失要因（ミャンマー通信、米国タイヤ、鋼管等）を含む一般化は別途の検証が必要。 |
| C-SUMITOMO_CORP-GR-001 | fact | FY2011-FY2015 | finance,history | FY2011〜FY2015（IFRS）の親会社所有者帰属持分比率は23.4%、26.2%、27.7%、27.5%、28.8%。当期利益（親会社帰属）は2,507億円、2,325億円、2,231億円、△732億円、745億円、包括利益は1,800億円、4,398億円、4,115億円、1,460億円、△1,644億円で、親会社所有者帰属持分はFY2014末2兆4,814億円からFY2015末2兆2,515億円へ減少し、総資産は9兆214億円から7兆8,178億円へ減少した。FY2014の当期損失年に比率は−0.2ptしか下がらず、FY2015は持分額が減ったのに比率は上昇した。 | S-SUMITOMO_CORP-G2-001@1 主要な経営指標等の推移 (1)連結経営指標等 p.2(support) | 比率の変化の解釈（分母効果）は本タスクの計算。FY2010（IFRS移行年）は表に含まれない。 |
| C-SUMITOMO_CORP-GR-002 | fact | FY2011-FY2015 | employment,mid,senior | 提出会社の従業員数はFY2011〜FY2015に5,185人、5,213人、5,228人、5,208人、5,204人で、連結従業員（72,087〜75,448人）の変動と無関係にほぼ一定だった。 | S-SUMITOMO_CORP-G2-001@(2)提出会社の経営指標等 p.3(support); S-SUMITOMO_CORP-G2-001@(1)連結経営指標等 p.2(support) | 提出会社の従業員数は出向者を含む就業人員の定義（FY2015注記）。 |
| C-SUMITOMO_CORP-GR-003 | fact | FY2003-FY2007 | finance,history | FY2003〜FY2007（米国会計基準）の株主資本比率は14.6%、16.9%、19.4%、17.5%、19.7%。FY2006は総資産が6兆7,119億円から8兆4,305億円（+25.6%）へ膨らみ投資CFが△4,531億円（前期末総資産の6.8%）となった年に比率が1.9pt低下し、翌FY2007に総資産が7兆5,714億円へ縮小して19.7%に戻った（株主資本は1兆4,731億円→1兆4,927億円とほぼ横ばい）。 | S-SUMITOMO_CORP-G2-002@主要な経営指標等の推移 (1)連結経営指標等 p.1(support) | 米国会計基準で、IFRS期間の持分比率と直接比較しない。総資産縮小の内訳は未取得。 |
| C-SUMITOMO_CORP-GR-004 | fact | FY2003-FY2007 | employment,business,history | FY2003〜FY2007の連結従業員は33,799人から68,633人へ約2倍になった一方、提出会社の従業員数は4,683人、4,643人、4,637人、4,717人、4,795人で、年次変化は−0.9%〜+1.7%にとどまった。 | S-SUMITOMO_CORP-G2-002@主要な経営指標等の推移 (1)連結 p.1／(2)提出会社の経営指標等（従業員数）(support) | 連結増加の内訳（M&A・連結範囲拡大・子会社の内部成長）は未分解（FY2007はバナナ事業関連の拡大が主因と注記）。 |
| C-SUMITOMO_CORP-GR-005 | fact | FY2007-FY2009 | finance,employment,history | FY2009有報（米国会計基準）によれば、株主資本比率はFY2008 19.3%、FY2009 22.2%、株主資本はFY2007末1兆4,927億円からFY2008末1兆3,531億円へ減少（当期純利益2,151億円の年）、FY2009末1兆5,837億円へ回復した。連結従業員はFY2008 70,755人、FY2009 72,030人（FY2007は65,494人に遡及修正）、提出会社の従業員数は4,968人、5,100人で、FY2009の他社への出向者は1,601人であった。 | S-SUMITOMO_CORP-GR-001@主要な経営指標等の推移 (1)(2)／従業員の状況 注1(support) | FY2007の連結従業員の遡及修正の理由は未確認。 |
| C-SUMITOMO_CORP-GR-006 | fact | FY2019-FY2020 | finance,history,external | 会社はFY2020の当期損失1,531億円（前期比3,244億円の減益）の原因を、新型コロナウイルス感染症拡大の影響と低採算事業の整理等に伴う多額の一過性損失とし、同年の基礎収益は38億円（前期比2,182億円減）、持分法による投資損益は414億円の損失（前期比1,262億円減）、固定資産損益は856億円の損失であった。電力EPC案件のピークアウト・工事遅延の追加コストや豪州石炭の価格下落も売上総利益の減少要因に挙げている。 | S-TRG-G-002@1 経営方針 中期経営計画2020の総括 p.13(support); S-TRG-G-002@(2)業績 p.30(support) | 基礎収益には持分法による投資損益（持分法適用会社での減損を含む）が算入される会社定義で、一過性除きの指標ではない。 |
| C-SUMITOMO_CORP-GR-007 | fact | FY2019-FY2020 | finance,business | FY2020有報のセグメント注記が記載する当期利益への影響額は、マダガスカルニッケル事業の減損△848億円、欧米州青果事業の減損△383億円（税効果考慮後）、豪州発電事業の減損等△263億円、インドネシア自動車金融事業の減損△150億円、UAE発電・造水事業の減損△101億円（計約△1,746億円）で、前期（FY2019）の記載は鋼管事業会社B&L PIPECOの減損△173億円であった。 | S-TRG-G-002@セグメント情報 注6〜10 p.138(support) | 注記記載分のみの合計で、会社定義の一過性損益の全額ではない（下限）。 |
| C-SUMITOMO_CORP-GR-008 | fact | 1966-2009 | leaders,governance,history | FY2009有報の役員欄によれば、取締役会長（2001年6月社長就任、2007年6月会長）は1966年入社で鋼管貿易・鉄鋼本部長から業務企画・人事・法務等のコーポレート分掌を経ており、取締役社長（2007年6月就任）は1970年入社で薄板貿易・鉄鋼本部から人事総務グループ長、コーポレート・コーディネーションオフィサー、米州総支配人を経ていた。 | S-SUMITOMO_CORP-GR-001@5 役員の状況 p.62(support) | 冒頭3名のみ確認。社長の選任理由は開示されていない。 |
| C-SUMITOMO_CORP-GR-009 | fact | 2001-2024 | leaders,governance | FY2015有報の役員欄では、取締役社長は1974年入社で2012年6月に社長就任、取締役会長は1971年入社で輸送機・建機事業部門長（FY2009有報）を経て2013年6月に会長就任しており、2001年以降の社長就任は2001年、2007年、2012年、2018年（C-SUMITOMO_CORP-G-028）、2024年（C-SUMITOMO_CORP-G-027）であった。 | S-SUMITOMO_CORP-G2-001@5 役員の状況 p.66(support); S-SUMITOMO_CORP-GR-001@5 役員の状況 p.62(support); S-SUMITOMO_CORP-G-001@【役員の状況】(support) | FY2015社長の出身部門は抜粋範囲では未確認。 |
| C-SUMITOMO_CORP-GR-010 | inference | FY2003-FY2025 | finance,history | 【推論・計算】持分比率の対数変化を持分額と総資産に分解すると（RUN-SUMITOMO_CORP-GR-01）、FY2006→FY2007の比率回復（+0.118）の約91%、FY2014→FY2015の比率上昇の全部は総資産の縮小によるもので、FY2024→FY2025の比率低下（−0.165）の約96%は総資産の膨張による。一方、FY2019ショック（35.0→31.3%）からFY2022（37.4%）への回復は持分額の増加（+0.396）が担い、FY2021〜FY2022の包括利益1兆5,397億円のうち約33%はその他の包括利益（為替等）であった。 | S-SUMITOMO_CORP-G2-002@主要な経営指標等の推移 p.1(support); S-SUMITOMO_CORP-G2-001@主要な経営指標等の推移 p.2(support); S-SUMITOMO_CORP-G-001@【主要な経営指標等の推移】p.2(support); S-TRG-G-002@主要な経営指標等の推移 p.1-2(support) | FY2016以降の持分額は比率×総資産による推計。米国会計基準とIFRSを跨いで比較しない。総資産縮小の内訳（資産売却・為替・運転資本）は未分解。 |
| C-SUMITOMO_CORP-GR-011 | inference | FY2003-FY2025 | employment,governance | 【推論・計算】本体（提出会社）人員の連結人員に対する年次弾性は、FY2003〜FY2009とFY2011〜FY2025の20組で傾き+0.014であり、連結が前年比+10%超増えた5年（FY2004〜FY2007、FY2019）の本体変化は−0.9%〜+1.7%、連結が10%超減った2年（FY2015、FY2018）も−0.1%、+0.7%であった。長期差分の弾性はFY2003→FY2007で0.03、FY2003→FY2025で0.06、FY2007→FY2025で0.16。出向比率はFY2007 32.6%、FY2009 31.4%、FY2015 34.9%、FY2018 35.8%、FY | S-SUMITOMO_CORP-G2-002@p.1／p.10(support); S-SUMITOMO_CORP-GR-001@主要な経営指標等の推移／従業員の状況(support); S-SUMITOMO_CORP-G2-001@p.2-3／p.12(support); S-SUMITOMO_CORP-G-001@p.2／p.177(support); S-SUMITOMO_CORP-G-002@p.2／p.12(support); S-TRG-G-002@p.1-2／p.12(support) | FY2007の連結従業員の遡及修正（68,633→65,494人）により、FY2007→FY2008の連結変化は+3.0%（修正前基準）または+7.7%（修正後基準）となる。人員定義は年により注記が異なりうる。 |
| C-SUMITOMO_CORP-GR-012 | inference | FY2013-FY2023 | finance,history,external | 【推論・計算】当期利益の大幅減少年について、判明分の一過性悪化額が減益額に占める割合は、FY2014（資源価格下落期）約102%、FY2023（Q4の一過性損失約1,500億円の報道ベース）約84%、FY2020（コロナ期、セグメント注記記載分のみ）約49%であった。FY2020は会社自身が一過性損失とEPC追加コスト・資源価格・コロナ影響を併記し、判明分だけでは一過性主導と判定できない。 | S-SUMITOMO_CORP-G2-001@2014年度の減損（資源・化学品2,278億円、海外750億円）の記述(support); S-TRG-G-002@セグメント情報 注6〜10 p.138／業績 p.30(support); S-SUMITOMO_CORP-G2-010@記事本文(support) | 前年の一過性を0と置いた年（FY2014・FY2023）は比率が上振れする可能性がある。FY2014の金額は2セグメント分で税効果の扱いは原文どおり。会社定義の一過性損益の年次系列は未取得。 |
| C-SUMITOMO_CORP-GR-013 | fact | FY2018 | finance,history,external | FY2018有報は、マダガスカルニッケル事業の減損損失10,431百万円（当期利益への影響額△10,431百万円）を持分法による投資損益に含めて計上したと記載し、基礎収益（除く減損損失）の注記でも同事業を△104億円としている。同有報の記述からは、日本経済新聞（2020-07-20）が報じた19年3月期の「約150億円」の損失に一致する金額は確認できない。 | S-SUMITOMO_CORP-G-002@(1)経営成績等の状況 業績 p.26（基礎収益の注記）(support); S-SUMITOMO_CORP-G-002@セグメント情報 注7 p.131／持分法適用会社に関する注記 p.141(support); S-SUMITOMO_CORP-G2-013@記事本文(context) | 約150億円が減損以外の持分法損失（操業損失）を含む額か、税前の額かは未確認。W1Bが挙げた矛盾（C-SUMITOMO_CORP-G2-004）は、有報側の104億円を減損損失の当期利益影響額として確定させたが、報道側の定義は未解決のまま残 |

## 数値（162）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-033 | share_price_first_available_monthly_close | 2000-01-31 | 304.5 | JPY | listed share (ticker 8053.T) | S-CORE-009@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-034 | share_price_latest_monthly_close | 2026-12-04 | 1648.0 | JPY | listed share (ticker 8053.T) | S-CORE-009@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-035 | share_price_max_drawdown_monthly | 2007-06-30→2008-11-30 | -0.6652 | ratio | listed share (ticker 8053.T) | S-CORE-009@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-036 | share_price_cagr_ex_dividend | 2000-01-31〜2026-12-04 | 0.0649 | ratio/yr | listed share (ticker 8053.T) | S-CORE-009@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-SUMITOMO_CORP-G-001 | revenue | FY2014 (2014-04-01〜2015-03-31) | 3762236 | 百万円 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-002 | net_income_attributable_to_owners | FY2014 (2014-04-01〜2015-03-31) | -73170 | 百万円 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-003 | operating_cash_flow | FY2014 (2014-04-01〜2015-03-31) | 243695 | 百万円 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-004 | employees_consolidated | FY2014 (2014-04-01〜2015-03-31) | 75448 | 人 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | 期末就業人員、臨時除く |
| M-SUMITOMO_CORP-G-005 | revenue | FY2015 (2015-04-01〜2016-03-31) | 4010808 | 百万円 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-006 | net_income_attributable_to_owners | FY2015 (2015-04-01〜2016-03-31) | 74546 | 百万円 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-007 | operating_cash_flow | FY2015 (2015-04-01〜2016-03-31) | 599708 | 百万円 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-008 | employees_consolidated | FY2015 (2015-04-01〜2016-03-31) | 66860 | 人 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | 期末就業人員、臨時除く |
| M-SUMITOMO_CORP-G-009 | revenue | FY2018 (2018-04-01〜2019-03-31) | 5339238 | 百万円 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-010 | net_income_attributable_to_owners | FY2018 (2018-04-01〜2019-03-31) | 320523 | 百万円 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-011 | operating_cash_flow | FY2018 (2018-04-01〜2019-03-31) | 268883 | 百万円 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-012 | employees_consolidated | FY2018 (2018-04-01〜2019-03-31) | 65662 | 人 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | 期末就業人員、臨時除く |
| M-SUMITOMO_CORP-G-013 | revenue | FY2023 (2023-04-01〜2024-03-31) | 6910302 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-014 | net_income_attributable_to_owners | FY2023 (2023-04-01〜2024-03-31) | 386352 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-015 | total_assets | FY2023 (2023-04-01〜2024-03-31) | 11032583 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-016 | equity_ratio_attributable_to_owners | FY2023 (2023-04-01〜2024-03-31) | 40.3 | % | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-017 | roe_attributable_to_owners | FY2023 (2023-04-01〜2024-03-31) | 9.4 | % | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-018 | operating_cash_flow | FY2023 (2023-04-01〜2024-03-31) | 608850 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-019 | investing_cash_flow | FY2023 (2023-04-01〜2024-03-31) | -219210 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-020 | employees_consolidated | FY2023 (2023-04-01〜2024-03-31) | 79692 | 人 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | 期末就業人員、臨時除く |
| M-SUMITOMO_CORP-G-021 | revenue | FY2024 (2024-04-01〜2025-03-31) | 7292084 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-022 | net_income_attributable_to_owners | FY2024 (2024-04-01〜2025-03-31) | 561859 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-023 | total_assets | FY2024 (2024-04-01〜2025-03-31) | 11631161 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-024 | equity_ratio_attributable_to_owners | FY2024 (2024-04-01〜2025-03-31) | 40.0 | % | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-025 | roe_attributable_to_owners | FY2024 (2024-04-01〜2025-03-31) | 12.4 | % | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-026 | operating_cash_flow | FY2024 (2024-04-01〜2025-03-31) | 612281 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-027 | investing_cash_flow | FY2024 (2024-04-01〜2025-03-31) | -461386 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-028 | employees_consolidated | FY2024 (2024-04-01〜2025-03-31) | 83327 | 人 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | 期末就業人員、臨時除く |
| M-SUMITOMO_CORP-G-029 | revenue | FY2025 (2025-04-01〜2026-03-31) | 7337259 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-030 | net_income_attributable_to_owners | FY2025 (2025-04-01〜2026-03-31) | 600334 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-031 | total_assets | FY2025 (2025-04-01〜2026-03-31) | 13638338 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-032 | equity_ratio_attributable_to_owners | FY2025 (2025-04-01〜2026-03-31) | 33.9 | % | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-033 | roe_attributable_to_owners | FY2025 (2025-04-01〜2026-03-31) | 12.9 | % | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-034 | operating_cash_flow | FY2025 (2025-04-01〜2026-03-31) | 813456 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-035 | investing_cash_flow | FY2025 (2025-04-01〜2026-03-31) | -155892 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-036 | employees_consolidated | FY2025 (2025-04-01〜2026-03-31) | 82488 | 人 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | 期末就業人員、臨時除く |
| M-SUMITOMO_CORP-G-037 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 743 | 億円 | 鉄鋼 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値 |
| M-SUMITOMO_CORP-G-038 | segment_net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 684 | 億円 | 鉄鋼 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値、前期比較欄 |
| M-SUMITOMO_CORP-G-039 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 632 | 億円 | 自動車 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値 |
| M-SUMITOMO_CORP-G-040 | segment_net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 512 | 億円 | 自動車 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値、前期比較欄 |
| M-SUMITOMO_CORP-G-041 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 889 | 億円 | 輸送機・建機 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値 |
| M-SUMITOMO_CORP-G-042 | segment_net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 1015 | 億円 | 輸送機・建機 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値、前期比較欄 |
| M-SUMITOMO_CORP-G-043 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 815 | 億円 | 都市総合開発 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値 |
| M-SUMITOMO_CORP-G-044 | segment_net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 771 | 億円 | 都市総合開発 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値、前期比較欄 |
| M-SUMITOMO_CORP-G-045 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 512 | 億円 | メディア・デジタル | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値 |
| M-SUMITOMO_CORP-G-046 | segment_net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 452 | 億円 | メディア・デジタル | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値、前期比較欄 |
| M-SUMITOMO_CORP-G-047 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | -36 | 億円 | ライフスタイル | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値 |
| M-SUMITOMO_CORP-G-048 | segment_net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 141 | 億円 | ライフスタイル | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値、前期比較欄 |
| M-SUMITOMO_CORP-G-049 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 823 | 億円 | 資源 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値 |
| M-SUMITOMO_CORP-G-050 | segment_net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 911 | 億円 | 資源 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値、前期比較欄 |
| M-SUMITOMO_CORP-G-051 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 265 | 億円 | 化学品・エレクトロニクス・農業 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値 |
| M-SUMITOMO_CORP-G-052 | segment_net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 214 | 億円 | 化学品・エレクトロニクス・農業 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値、前期比較欄 |
| M-SUMITOMO_CORP-G-053 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 1024 | 億円 | エネルギートランスフォーメーション | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値 |
| M-SUMITOMO_CORP-G-054 | segment_net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 964 | 億円 | エネルギートランスフォーメーション | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値、前期比較欄 |
| M-SUMITOMO_CORP-G-055 | employees_non_consolidated | FY2025 (2025-04-01〜2026-03-31) | 4938 | 人 | 単体（提出会社） | S-SUMITOMO_CORP-G-001@p.177 | 他社への出向者1,639人を含む |
| M-SUMITOMO_CORP-G-056 | average_age_non_consolidated | FY2025 (2025-04-01〜2026-03-31) | 43.3 | 歳 | 単体（提出会社） | S-SUMITOMO_CORP-G-001@p.177 |  |
| M-SUMITOMO_CORP-G-057 | average_tenure_non_consolidated | FY2025 (2025-04-01〜2026-03-31) | 18.25 | 年 | 単体（提出会社） | S-SUMITOMO_CORP-G-001@p.177 | 18年3か月を小数換算 |
| M-SUMITOMO_CORP-G-058 | average_annual_salary_non_consolidated | FY2025 (2025-04-01〜2026-03-31) | 18402971 | 円 | 単体（提出会社） | S-SUMITOMO_CORP-G-001@p.177 | 賞与・時間外・在宅勤務手当を含む。単位は円 |
| M-SUMITOMO_CORP-G-059 | average_annual_salary_non_consolidated | FY2018 (2018-04-01〜2019-03-31) | 13895582 | 円 | 単体（提出会社） | S-SUMITOMO_CORP-G-002@提出会社の状況 | 賞与・時間外を含む。単位は円 |
| M-SUMITOMO_CORP-G-060 | female_manager_ratio | FY2025 (2025-04-01〜2026-03-31) | 11.2 | % | 単体（提出会社） | S-SUMITOMO_CORP-G-001@p.178 |  |
| M-SUMITOMO_CORP-G-061 | male_childcare_leave_rate | FY2025 (2025-04-01〜2026-03-31) | 79.6 | % | 単体（提出会社） | S-SUMITOMO_CORP-G-001@p.178 | 育児休業等及び育児目的休暇の取得割合 |
| M-SUMITOMO_CORP-G-062 | gender_pay_gap_all_workers_ratio | FY2025 (2025-04-01〜2026-03-31) | 63.1 | % | 単体（提出会社） | S-SUMITOMO_CORP-G-001@p.178 | 男性賃金に対する女性賃金の割合 |
| M-SUMITOMO_CORP-G-063 | shareholder_return_ratio_floor_policy | FY2026- | 40 | % | 連結 | S-SUMITOMO_CORP-G-001@p.22 | 方針の下限値（総還元性向40%以上） |
| M-SUMITOMO_CORP-G-064 | treasury_stock_buyback_cap | 2026-05-01決議 | 800 | 億円 | 連結 | S-SUMITOMO_CORP-G-001@p.22 | 上限額 |
| M-SUMITOMO_CORP-G-065 | top_shareholder_ratio_master_trust | 2026-03-31 | 15.83 | % | 大株主 | S-SUMITOMO_CORP-G-001@【大株主の状況】 | 自己株式除く発行済株式総数に対する割合 |
| M-SUMITOMO_CORP-G-066 | total_shareholder_return_5y_index | FY2025 | 406.5 | % | 提出会社 | S-SUMITOMO_CORP-G-001@p.3 | 会社開示、比較指標TOPIX 202.2% |
| M-TRG-G-008 | employees_seconded_out_parent | FY2018 (2019-03-31) | 1836 | 人 | 提出会社 | S-SUMITOMO_CORP-G-002@p.12 従業員の状況(2)注1 | 有報記載値 |
| M-TRG-G-009 | employees_seconded_out_parent | FY2020 (2021-03-31) | 1754 | 人 | 提出会社 | S-TRG-G-002@p.12 従業員の状況(2)注1 | 有報記載値 |
| M-TRG-G-010 | employees_seconded_out_parent | FY2025 (2026-03-31) | 1639 | 人 | 提出会社 | S-SUMITOMO_CORP-G-001@p.177 従業員の状況(2)注1 | 有報記載値 |
| M-TRG-G-016 | net_income_attributable | FY2020 (2020-04-01〜2021-03-31) | -153067 | 百万円 | 連結IFRS | S-TRG-G-002@p.1-2 主要な経営指標等の推移 | 有報記載値 |
| M-SUMITOMO_CORP-G2-001 | revenue | FY2015 (2015-04-01〜2016-03-31) | 4010808 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等 | IFRS・原値 |
| M-SUMITOMO_CORP-G2-002 | net_income_attributable_to_owners | FY2015 (2015-04-01〜2016-03-31) | 74546 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等 | IFRS・原値 |
| M-SUMITOMO_CORP-G2-003 | net_income_attributable_to_owners | FY2014 (2014-04-01〜2015-03-31) | -73170 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等 | IFRS・原値 |
| M-SUMITOMO_CORP-G2-004 | total_assets | FY2015 (2015-04-01〜2016-03-31) | 7817818 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等 | IFRS・原値 |
| M-SUMITOMO_CORP-G2-005 | equity_ratio_attributable_to_owners | FY2015 (2015-04-01〜2016-03-31) | 28.8 | % | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等 | IFRS・原値 |
| M-SUMITOMO_CORP-G2-006 | operating_cash_flow | FY2015 (2015-04-01〜2016-03-31) | 599708 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等 | IFRS・原値 |
| M-SUMITOMO_CORP-G2-007 | investing_cash_flow | FY2015 (2015-04-01〜2016-03-31) | -85448 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等 | IFRS・原値 |
| M-SUMITOMO_CORP-G2-008 | financing_cash_flow | FY2015 (2015-04-01〜2016-03-31) | -507157 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等 | IFRS・原値 |
| M-SUMITOMO_CORP-G2-009 | operating_cash_flow | FY2014 (2014-04-01〜2015-03-31) | 243695 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等 | IFRS・原値 |
| M-SUMITOMO_CORP-G2-010 | investing_cash_flow | FY2014 (2014-04-01〜2015-03-31) | -399586 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等 | IFRS・原値 |
| M-SUMITOMO_CORP-G2-011 | employees_consolidated | FY2015 (2015-04-01〜2016-03-31) | 66860 | 人 | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等／p.12 | 就業人員。臨時雇用者20,313人は外数 |
| M-SUMITOMO_CORP-G2-012 | employees_consolidated | FY2014 (2014-04-01〜2015-03-31) | 75448 | 人 | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等 | 就業人員。臨時雇用者21,347人は外数 |
| M-SUMITOMO_CORP-G2-013 | impairment_loss_net_income_impact | FY2015 (2015-04-01〜2016-03-31) | 195100 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-001@経営方針 2015年度減損の主な事業の表 | 連結純利益への影響額合計（1,951億円）。表の値を百万円換算 |
| M-SUMITOMO_CORP-G2-014 | impairment_madagascar_nickel_net_income_impact | FY2015 (2015-04-01〜2016-03-31) | 77000 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-001@経営方針 2015年度減損の主な事業の表 | 連結純利益への影響額（△770億円）。表の値を百万円換算 |
| M-SUMITOMO_CORP-G2-015 | employees_standalone | FY2015 (2015-04-01〜2016-03-31) | 5204 | 人 | 単体 | S-SUMITOMO_CORP-G2-001@p.12 提出会社の状況 | 就業人員 |
| M-SUMITOMO_CORP-G2-016 | average_age_standalone | FY2015 (2015-04-01〜2016-03-31) | 42.9 | 歳 | 単体 | S-SUMITOMO_CORP-G2-001@p.12 提出会社の状況 | 有報記載は「42.9才」 |
| M-SUMITOMO_CORP-G2-017 | average_annual_salary_standalone | FY2015 (2015-04-01〜2016-03-31) | 12556251 | 円 | 単体 | S-SUMITOMO_CORP-G2-001@p.12 提出会社の状況 | 賞与・時間外手当含む |
| M-SUMITOMO_CORP-G2-018 | seconded_out_employees_standalone | FY2015 (2015-04-01〜2016-03-31) | 1814 | 人 | 単体 | S-SUMITOMO_CORP-G2-001@p.12 提出会社の状況 注1 | 他社への出向者 |
| M-SUMITOMO_CORP-G2-019 | net_income | FY2007 (2007-04-01〜2008-03-31) | 238928 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-002@p.1 連結経営指標等 | 米国会計基準・当期純利益。IFRS期間と非連続 |
| M-SUMITOMO_CORP-G2-020 | revenue | FY2007 (2007-04-01〜2008-03-31) | 3670896 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-002@p.1 連結経営指標等 | 米国会計基準 |
| M-SUMITOMO_CORP-G2-021 | total_assets | FY2007 (2007-04-01〜2008-03-31) | 7571399 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-002@p.1 連結経営指標等 | 米国会計基準 |
| M-SUMITOMO_CORP-G2-022 | operating_cash_flow | FY2007 (2007-04-01〜2008-03-31) | 320651 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-002@p.1 連結経営指標等 | 米国会計基準 |
| M-SUMITOMO_CORP-G2-023 | employees_consolidated | FY2007 (2007-04-01〜2008-03-31) | 68633 | 人 | 連結 | S-SUMITOMO_CORP-G2-002@p.1／p.10 従業員の状況 | 就業人員。臨時19,300人は外数 |
| M-SUMITOMO_CORP-G2-024 | employees_consolidated | FY2003 (2003-04-01〜2004-03-31) | 33799 | 人 | 連結 | S-SUMITOMO_CORP-G2-002@p.1 連結経営指標等 | 就業人員。米国会計基準期 |
| M-SUMITOMO_CORP-G2-025 | employees_standalone | FY2007 (2007-04-01〜2008-03-31) | 4795 | 人 | 単体 | S-SUMITOMO_CORP-G2-002@p.10 提出会社の状況 | 就業人員 |
| M-SUMITOMO_CORP-G2-026 | average_age_standalone | FY2007 (2007-04-01〜2008-03-31) | 42 | 歳 | 単体 | S-SUMITOMO_CORP-G2-002@p.10 提出会社の状況 | 有報記載は「42才」（小数点以下なし） |
| M-SUMITOMO_CORP-G2-027 | average_annual_salary_standalone | FY2007 (2007-04-01〜2008-03-31) | 14029374 | 円 | 単体 | S-SUMITOMO_CORP-G2-002@p.10 提出会社の状況 | 賞与・時間外手当含む |
| M-SUMITOMO_CORP-G2-028 | seconded_out_employees_standalone | FY2007 (2007-04-01〜2008-03-31) | 1562 | 人 | 単体 | S-SUMITOMO_CORP-G2-002@p.10 提出会社の状況 注1 | 他社への出向者 |
| M-SUMITOMO_CORP-G2-029 | new_graduate_hires_standalone | FY2022 (2022-04-01〜2023-03-31) | 101 | 人 | 単体 | S-SUMITOMO_CORP-G2-004@p.78 非財務指標サマリー | 男72・女29 |
| M-SUMITOMO_CORP-G2-030 | new_graduate_hires_standalone | FY2023 (2023-04-01〜2024-03-31) | 100 | 人 | 単体 | S-SUMITOMO_CORP-G2-004@p.78 非財務指標サマリー | 男63・女37 |
| M-SUMITOMO_CORP-G2-031 | new_graduate_hires_standalone | FY2024 (2024-04-01〜2025-03-31) | 98 | 人 | 単体 | S-SUMITOMO_CORP-G2-004@p.78 非財務指標サマリー | 男62・女36 |
| M-SUMITOMO_CORP-G2-032 | mid_career_hires_standalone | FY2022 (2022-04-01〜2023-03-31) | 75 | 人 | 単体 | S-SUMITOMO_CORP-G2-004@p.78 非財務指標サマリー | キャリア採用者数 |
| M-SUMITOMO_CORP-G2-033 | mid_career_hires_standalone | FY2023 (2023-04-01〜2024-03-31) | 88 | 人 | 単体 | S-SUMITOMO_CORP-G2-004@p.78 非財務指標サマリー | キャリア採用者数 |
| M-SUMITOMO_CORP-G2-034 | mid_career_hires_standalone | FY2024 (2024-04-01〜2025-03-31) | 64 | 人 | 単体 | S-SUMITOMO_CORP-G2-004@p.78 非財務指標サマリー | キャリア採用者数 |
| M-SUMITOMO_CORP-G2-035 | employees_standalone | FY2024 (2024-04-01〜2025-03-31) | 5086 | 人 | 単体 | S-SUMITOMO_CORP-G2-004@p.78 非財務指標サマリー | 海外支店等が現地で雇用する従業員を含む（注*1） |
| M-SUMITOMO_CORP-G2-036 | female_manager_ratio_standalone | FY2024 (2024-04-01〜2025-03-31) | 10.4 | % | 単体 | S-SUMITOMO_CORP-G2-004@p.78 非財務指標サマリー | 翌年度4月1日時点（注*3） |
| M-SUMITOMO_CORP-G2-037 | gender_pay_gap_all_workers | FY2024 (2024-04-01〜2025-03-31) | 61.4 | % | 単体 | S-SUMITOMO_CORP-G2-004@p.78 非財務指標サマリー | 男性賃金に対する女性賃金の割合 |
| M-SUMITOMO_CORP-G2-038 | male_childcare_leave_rate | FY2024 (2024-04-01〜2025-03-31) | 78.6 | % | 単体 | S-SUMITOMO_CORP-G2-004@p.78 非財務指標サマリー | 注*5の算定方法 |
| M-SUMITOMO_CORP-G2-039 | will_selection_share_of_new_hires | FY2024入社相当（統合報告書2025記載） | 30 | % | 単体 | S-SUMITOMO_CORP-G2-004@人的資本（WILL選考） | 「約30%」の記述。分母は新入社員 |
| M-SUMITOMO_CORP-G2-040 | consolidated_subsidiaries_count | FY2024末 (2025-03-31) | 315 | 社 | 連結 | S-SUMITOMO_CORP-G2-004@p.79 企業情報 | 日本92社・海外223社 |
| M-SUMITOMO_CORP-G2-041 | equity_method_affiliates_count | FY2024末 (2025-03-31) | 192 | 社 | 連結 | S-SUMITOMO_CORP-G2-004@p.79 企業情報 | 日本46社・海外146社 |
| M-SUMITOMO_CORP-G2-042 | consolidated_subsidiaries_count | FY2025末 (2026-03-31) | 327 | 社 | 連結 | S-SUMITOMO_CORP-G2-003@p.73 事業等のリスク(2)① | 有報本文記載（連結子会社が保有する関係会社346社等は除く） |
| M-SUMITOMO_CORP-G2-043 | equity_method_affiliates_count | FY2025末 (2026-03-31) | 192 | 社 | 連結 | S-SUMITOMO_CORP-G2-003@p.73 事業等のリスク(2)① | 有報本文記載 |
| M-SUMITOMO_CORP-G2-044 | mid_career_share_of_managers_standalone | FY2025 (2025-04-01〜2026-03-31) | 14.6 | % | 単体 | S-SUMITOMO_CORP-G2-003@人的資本 モニタリング指標 p.59-60 | 全管理職に占めるキャリア採用比率。2024年度は13.7% |
| M-SUMITOMO_CORP-G2-045 | female_manager_ratio_standalone | FY2025 (2025-04-01〜2026-03-31) | 11.3 | % | 単体 | S-SUMITOMO_CORP-G2-003@人的資本 モニタリング指標 p.59-60 | 指標表の値 |
| M-SUMITOMO_CORP-G2-046 | starting_salary_new_graduate_bachelor | 2026年1月現在 | 335000 | 円 | 単体 | S-SUMITOMO_CORP-G2-006@募集要項 処遇 | 月額（初任給）。2027年度入社 |
| M-SUMITOMO_CORP-G2-047 | starting_salary_new_graduate_master | 2026年1月現在 | 375000 | 円 | 単体 | S-SUMITOMO_CORP-G2-006@募集要項 処遇 | 月額（初任給）。院了 |
| M-SUMITOMO_CORP-G2-048 | new_graduate_hiring_target | 2027年度入社 | 100 | 人 | 単体 | S-SUMITOMO_CORP-G2-006@募集要項 採用予定数 | 「100名程度」 |
| M-SUMITOMO_CORP-G2-049 | ambatovy_impairment_q4_fy2023 | FY2023 Q4 (2024-01-01〜2024-03-31) | 89000 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-010@記事本文 | 報道記載の「約890億円」。百万円換算 |
| M-SUMITOMO_CORP-G2-050 | one_off_losses_q4_fy2023 | FY2023 Q4 (2024-01-01〜2024-03-31) | 150000 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-010@記事本文 | 報道記載の「計1,500億円」。百万円換算 |
| M-SUMITOMO_CORP-GR-001 | shareholders_equity_ratio_usgaap | FY2003 | 14.6 | % | 連結 | S-SUMITOMO_CORP-G2-002@主要な経営指標等の推移 p.1 | 米国会計基準 株主資本比率 |
| M-SUMITOMO_CORP-GR-002 | shareholders_equity_ratio_usgaap | FY2004 | 16.9 | % | 連結 | S-SUMITOMO_CORP-G2-002@主要な経営指標等の推移 p.1 | 米国会計基準 株主資本比率 |
| M-SUMITOMO_CORP-GR-003 | shareholders_equity_ratio_usgaap | FY2005 | 19.4 | % | 連結 | S-SUMITOMO_CORP-G2-002@主要な経営指標等の推移 p.1 | 米国会計基準 株主資本比率 |
| M-SUMITOMO_CORP-GR-004 | shareholders_equity_ratio_usgaap | FY2006 | 17.5 | % | 連結 | S-SUMITOMO_CORP-G2-002@主要な経営指標等の推移 p.1 | 米国会計基準 株主資本比率 |
| M-SUMITOMO_CORP-GR-005 | shareholders_equity_ratio_usgaap | FY2007 | 19.7 | % | 連結 | S-SUMITOMO_CORP-G2-002@主要な経営指標等の推移 p.1 | 米国会計基準 株主資本比率 |
| M-SUMITOMO_CORP-GR-006 | shareholders_equity_ratio_usgaap | FY2008 | 19.3 | % | 連結 | S-SUMITOMO_CORP-GR-001@主要な経営指標等の推移 | 米国会計基準 株主資本比率 |
| M-SUMITOMO_CORP-GR-007 | shareholders_equity_ratio_usgaap | FY2009 | 22.2 | % | 連結 | S-SUMITOMO_CORP-GR-001@主要な経営指標等の推移 | 米国会計基準 株主資本比率 |
| M-SUMITOMO_CORP-GR-008 | equity_ratio_attributable_to_owners | FY2011 | 23.4 | % | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等 | IFRS |
| M-SUMITOMO_CORP-GR-009 | equity_ratio_attributable_to_owners | FY2012 | 26.2 | % | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等 | IFRS |
| M-SUMITOMO_CORP-GR-010 | equity_ratio_attributable_to_owners | FY2013 | 27.7 | % | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等 | IFRS |
| M-SUMITOMO_CORP-GR-011 | net_income_attributable_to_owners | FY2011 | 250669 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等 | IFRS |
| M-SUMITOMO_CORP-GR-012 | net_income_attributable_to_owners | FY2012 | 232451 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等 | IFRS |
| M-SUMITOMO_CORP-GR-013 | net_income_attributable_to_owners | FY2013 | 223064 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等 | IFRS |
| M-SUMITOMO_CORP-GR-014 | comprehensive_income_attributable_to_owners | FY2014 | 145989 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等 | IFRS |
| M-SUMITOMO_CORP-GR-015 | comprehensive_income_attributable_to_owners | FY2015 | -164394 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等 | IFRS |
| M-SUMITOMO_CORP-GR-016 | equity_attributable_to_owners | FY2014 | 2481432 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等 | IFRS |
| M-SUMITOMO_CORP-GR-017 | equity_attributable_to_owners | FY2015 | 2251509 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-001@p.2 連結経営指標等 | IFRS |
| M-SUMITOMO_CORP-GR-018 | employees_standalone | FY2003 | 4683 | 人 | 単体 | S-SUMITOMO_CORP-G2-002@(2)提出会社の経営指標等 | 従業員数（就業人員） |
| M-SUMITOMO_CORP-GR-019 | employees_standalone | FY2004 | 4643 | 人 | 単体 | S-SUMITOMO_CORP-G2-002@(2)提出会社の経営指標等 | 従業員数（就業人員） |
| M-SUMITOMO_CORP-GR-020 | employees_standalone | FY2005 | 4637 | 人 | 単体 | S-SUMITOMO_CORP-G2-002@(2)提出会社の経営指標等 | 従業員数（就業人員） |
| M-SUMITOMO_CORP-GR-021 | employees_standalone | FY2006 | 4717 | 人 | 単体 | S-SUMITOMO_CORP-G2-002@(2)提出会社の経営指標等 | 従業員数（就業人員） |
| M-SUMITOMO_CORP-GR-022 | employees_standalone | FY2008 | 4968 | 人 | 単体 | S-SUMITOMO_CORP-GR-001@(2)提出会社の経営指標等 | 従業員数（就業人員） |
| M-SUMITOMO_CORP-GR-023 | employees_standalone | FY2009 | 5100 | 人 | 単体 | S-SUMITOMO_CORP-GR-001@(2)提出会社の経営指標等 | 従業員数（就業人員） |
| M-SUMITOMO_CORP-GR-024 | employees_standalone | FY2011 | 5185 | 人 | 単体 | S-SUMITOMO_CORP-G2-001@p.3 提出会社の経営指標等 | 従業員数 |
| M-SUMITOMO_CORP-GR-025 | employees_standalone | FY2012 | 5213 | 人 | 単体 | S-SUMITOMO_CORP-G2-001@p.3 提出会社の経営指標等 | 従業員数 |
| M-SUMITOMO_CORP-GR-026 | employees_standalone | FY2013 | 5228 | 人 | 単体 | S-SUMITOMO_CORP-G2-001@p.3 提出会社の経営指標等 | 従業員数 |
| M-SUMITOMO_CORP-GR-027 | employees_standalone | FY2014 | 5208 | 人 | 単体 | S-SUMITOMO_CORP-G2-001@p.3 提出会社の経営指標等 | 従業員数 |
| M-SUMITOMO_CORP-GR-028 | employees_consolidated | FY2004 | 39797 | 人 | 連結 | S-SUMITOMO_CORP-G2-002@主要な経営指標等の推移 p.1 | 就業人員、臨時は外数 |
| M-SUMITOMO_CORP-GR-029 | employees_consolidated | FY2005 | 51700 | 人 | 連結 | S-SUMITOMO_CORP-G2-002@主要な経営指標等の推移 p.1 | 就業人員、臨時は外数 |
| M-SUMITOMO_CORP-GR-030 | employees_consolidated | FY2006 | 61490 | 人 | 連結 | S-SUMITOMO_CORP-G2-002@主要な経営指標等の推移 p.1 | 就業人員、臨時は外数 |
| M-SUMITOMO_CORP-GR-031 | employees_consolidated | FY2008 | 70755 | 人 | 連結 | S-SUMITOMO_CORP-GR-001@主要な経営指標等の推移 | 就業人員、臨時は外数 |
| M-SUMITOMO_CORP-GR-032 | employees_consolidated | FY2009 | 72030 | 人 | 連結 | S-SUMITOMO_CORP-GR-001@主要な経営指標等の推移 | 就業人員、臨時は外数 |
| M-SUMITOMO_CORP-GR-033 | seconded_out_employees_standalone | FY2009 | 1601 | 人 | 単体 | S-SUMITOMO_CORP-GR-001@従業員の状況 注1 | 他社への出向者 |
| M-SUMITOMO_CORP-GR-034 | investing_cash_flow_usgaap | FY2006 | -453120 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-002@主要な経営指標等の推移 p.1 | 米国会計基準（FY2009有報では△449,740に組替） |
| M-SUMITOMO_CORP-GR-035 | total_assets_usgaap | FY2006 | 8430477 | 百万円 | 連結 | S-SUMITOMO_CORP-G2-002@主要な経営指標等の推移 p.1 | 米国会計基準 |
| M-SUMITOMO_CORP-GR-036 | core_earnings_company_definition | FY2020 | 3800 | 百万円 | 連結 | S-TRG-G-002@(2)業績 p.30 | 会社定義の基礎収益（38億円）。持分法損益を含む |
| M-SUMITOMO_CORP-GR-037 | identified_impairment_impact_sum | FY2020 | -174617 | 百万円 | 連結 | S-TRG-G-002@セグメント情報 注6〜10 p.138 | 注記記載5件の当期利益影響額の合計（本タスク集計） |
| M-SUMITOMO_CORP-GR-038 | impairment_madagascar_nickel_net_income_impact | FY2020 | -84810 | 百万円 | 連結 | S-TRG-G-002@セグメント情報 注9 p.138／重要な会計上の見積り | 持分法投資損失としての減損 |

## 仮説（全版・全状態 21）

- **H-SUMITOMO_CORP-G-01** v1 状態=candidate 置換元=- 作成=SUMITOMO_CORP-general-W1 企業=SUMITOMO_CORP
  - 主張：住友商事の資本配分は『大型投資で自己資本比率が低下→資産入替で回復』の循環で動き、回復には2〜3年の時間遅れがある（投資が先行し、売却益が後追いする）。
  - 予測：大型投資の翌年度に持分比率が低下し、2〜3年後までに投資前水準へ戻る（会社計画は2028年度末）; 資産入替益の大きい年度に投資CFが縮小する ／ 反証条件：2028年度末までに持分比率が投資前（40%前後）に戻らず、かつ資産入替が増えない場合、または過去期に同様の低下→回復の対がない場合
- **H-SUMITOMO_CORP-G-02** v1 状態=candidate 置換元=- 作成=SUMITOMO_CORP-general-W1 企業=SUMITOMO_CORP
  - 主張：同社の大きな損失は、不正・統制事案（1996年）と大型海外資源・金融出資の評価遅れ（2014年以降）に二分され、後者は出資後数年で減損として顕在化する。
  - 予測：大型出資から5〜10年内に減損・譲渡が発生する; 事件後（1996〜2001）に統制強化が開示されるが、2010年代の損失は別系統である ／ 反証条件：主要な減損が小型案件や単年度の市況のみで説明でき、大型出資との関係がない場合
- **H-SUMITOMO_CORP-G-03** v1 状態=candidate 置換元=- 作成=SUMITOMO_CORP-general-W1 企業=SUMITOMO_CORP
  - 主張：単体の人員は小さく（約4,900人）で約3分の1が出向中であり、収益と人材形成の実質的な場は子会社・関連会社にあるため、本社の権限は組織再編（SBU化等）で戦略単位へ集約される方向に動く。
  - 予測：単体人員は連結の伸びに比べ横ばい（5,126→4,938）; 再編後も出向比率は低下しない; SBU単位のROIC管理が強まる ／ 反証条件：出向比率が低下し連結従業員に占める単体比率が上昇する、またはSBU再編後に権限規程が分散化する場合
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
- **H-TRG-G-10** v1 状態=registered 置換元=- 作成=XFER-general-TRG-W2 企業=SOJITZ,MARUBENI,SUMITOMO_CORP,TOYOTA_TSUSHO,ITOCHU
  - 主張：総合商社5社では、提出会社（本体）人員は連結人員の変化とM&Aに対して非弾性（年次対数変化の弾性値<0.2）であり、本体人員の長期変化は連結規模ではなく各社固有の人事方針（採用・出向定義・再雇用）で決まる。
  - 予測：FY2026〜FY2028に5社いずれかで連結が前年比+10%以上増える年、提出会社人員の変化は±3%以内; 5社の弾性値はFY2026以降を加えても0.2未満にとどまる ／ 反証条件：連結+10%以上の年に提出会社人員が±5%を超えて変化する例が2件以上出る、または弾性値が0.2以上となる社が出る場合。
- **H-TRG-G-12** v2 状態=registered 置換元=H-SUMITOMO_CORP-G-03 作成=XFER-general-TRG-W2 企業=SUMITOMO_CORP
  - 主張：住友商事の単体人員は連結の伸びと無関係に約4,900〜5,300人で推移し、単体の出向比率は30%台前半で緩やかに低下している。2024年SBU再編が権限を戦略単位へ集約したかは人員指標からは判定できない。
  - 予測：FY2026〜FY2028の単体人員は4,700〜5,300人; 出向比率は30〜36%の範囲にとどまる ／ 反証条件：単体人員が範囲外、または出向比率が30%未満/36%超となる場合。権限集約については権限規程・決裁基準の開示比較が得られない限り判定しない。
  - 改訂理由：原予測「再編後も出向比率は低下しない」に対し、出向比率は35.8%（2019年3月期）→33.5%（2021年3月期）→33.2%（2026年3月期）と緩やかに低下した（C-TRG-G-008）。権限集約の主張は人員データでは検証不能なため分離。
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
- **H-SUMITOMO_CORP-GR-001** v3 状態=registered 置換元=H-TRG-G-04 作成=SUMITOMO_CORP-general-W5 企業=SUMITOMO_CORP
  - 主張：住友商事の持分比率は、持分額（当期利益＋その他の包括利益−還元−資本取引）と総資産（取得・資産膨張・圧縮・為替）の二経路の合成として動く。ショック後1〜3年で戻る時定数は、当期利益が黒字（g>0）で外部資本の注入がないことを条件に成立するが、戻りの主経路は局面で異なり、持分額の蓄積が主の回復（FY2019→FY2022）と総資産の縮小が主の回復（FY2006→FY2007）が併存する。比率ショックと持分額ショックは別の事象として扱う。
  - 予測：FY2026〜FY2028の当期利益が各年黒字で増資がなければ、FY2028末の持分比率は36%以上に戻る（2025年度ショック前水準40.0%からの下落幅6.1ptの半分以上を回復）; FY2028末に比率が38%以上に戻っている場合、総資産はFY2025末（13.64兆円）の+10%以内にとどまる（総資産の膨張下では比率回復は起きない）; 次に持分額が前年比−5%以下となるショックが起きた場合、当期損失が2期以上続かない限り3年以内に持分額が戻る ／ 反証条件：当期利益が3年とも黒字で増資もないのにFY2028末の比率が36%未満にとどまる場合、または比率が38%以上に戻った時点で総資産がFY2025末比+10%を超えている場合、または損失が1期以内のショックで持分額の回復に4年以上かかる場合。
  - 改訂理由：K-XG-004（回復はg>0と外部資本の有無に依存）とK-TRG-G-04の再検証（V-SUMITOMO_CORP-GR-001、V-SUMITOMO_CORP-GR-004）で、住友商事の持分比率の戻りには総資産の縮小が主となる回（FY2007、FY2015）があり、v2の「主に利益蓄積で回復」は持分額の回復には当てはまるが比率の回復には一般化できないことが判明したため、住友商事に限定して経路を分解した版として登録する。クラスタ全体のv2（H-TRG-G-04）の改訂は他社の検証結果と合わせて統括が判断する。
- **H-SUMITOMO_CORP-GR-002** v3 状態=registered 置換元=H-TRG-G-03 作成=SUMITOMO_CORP-general-W5 企業=SUMITOMO_CORP
  - 主張：住友商事の大幅減益・損失年の主経路は出資・固定資産の評価損（一過性）だが、その支配度は外乱の型で異なる。資源価格下落型の局面（FY2014）と個別案件の損失確定（FY2023）では判明した一過性の悪化が減益額の大半を占め、需要ショック型の局面（FY2020）では一過性と経常的な悪化（EPC追加コスト・資源価格・持分法利益の減少）が同程度となる。燃料費等の経常費用が損益変動の主経路である業態（電力）には適用しない。
  - 予測：FY2026以降に前年比−30%以下の減益年が生じ、それが資源価格の下落局面であれば、判明した一過性の悪化は減益額の50%以上を占める; 需要ショック型（世界的な需要の急減）の減益年では、一過性の比率は30〜70%の範囲となる ／ 反証条件：資源価格下落型の減益年に判明した一過性の悪化が減益額の50%未満となる場合、または減益年の一過性比率が30%未満となる場合。
  - 改訂理由：K-XG-005（電力の損失は経常費用主導）を受けた発見元再検証（V-SUMITOMO_CORP-GR-005）で、住友商事のFY2014は判明分の一過性が減益額の約102%、FY2023は約84%で非対称性が成立した一方、FY2020は注記記載分で約49%にとどまり、会社自身も経常的要因を併記していた。v2の「損失年は一過性が主導」を外乱の型で条件付け、適用業態を限定した版として住友商事に限って登録する（クラスタ全体の改訂は統括判断）。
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

## 検証（48）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|
| V-TRG-G-013 | H-SUMITOMO_CORP-G-01 | mixed | True | FY2005-FY2025 | XFER-general-TRG-W2 (opus/high) | 5社の持分比率イベントスタディ（同一会計基準内で−1pt以下の低下、原因分類と回復年数、RUN-TRG-G-02）と、住友商事2026年3月期の低下要因の分解（有報の資産・資本増減説明）。 | 回復済み8件の回復年数は1〜3年（中央値2）で「2〜3年」の時間遅れは概ね支持。だが低下原因は投資関与3/10、損失/包括損益4/10、資産膨張4/10。住友商事自身の2020年3月期低下は包括損益マイナス（投資CFは前期総資産比−2.6%）、2026年3月期は総資産+2.0兆円（貴金属リース時価評価・円安・現金）とSCSK資本取引で、投資CFは△1,559億円にとどまる。回復の担い手は利益蓄積で、資産入替が主因であった例は確認できない。 | K-TRG-G-04 |
| V-TRG-G-014 | H-SUMITOMO_CORP-G-02 | mixed | True | FY2014-FY2025 | XFER-general-TRG-W2 (opus/high) | 丸紅（転用）の2020年3月期減損の内容確認と、5社の損失・大幅減益年の同期性（RUN-TRG-G-03）。 | 丸紅2020年3月期の減損は2010年代の大型投資（石油・ガス、穀物、銅、航空機リース）で、出資から数年後の顕在化という原仮説の形と整合。しかし損失・大幅減益7件中6件が資源価格下落期・コロナ期に集中し、顕在化の時期は市況ショックで説明できる。「評価遅れ」と「市況サイクル」を分離できていない。 |  |
| V-TRG-G-015 | H-SUMITOMO_CORP-G-03 | mixed | True | FY2014-FY2025 | XFER-general-TRG-W2 (opus/high) | 未使用時点（2021年3月期）を加えた3時点の出向者数と単体/連結比で予測を照合（RUN-TRG-G-01）。 | 単体は5,208→4,938人（−5.2%）で横ばい予測と整合、単体/連結は7.8%→6.0%に低下。予測「出向比率は低下しない」に対し35.8%→33.5%→33.2%と緩やかに低下（反証条件は「出向比率低下かつ単体比率上昇」の同時成立のため不成立）。権限集約は人員データでは検証不能。 | K-TRG-G-06 |
| V-XG-001 | H-TRG-G-10 | mixed | False | FY2004〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 推定法の感度：RUN-TRG-G-01と同じ5社パネルで、年次回帰の弾性に加え、境界変更を含まない最長窓の長期差分弾性を計算（RUN-XG-01 [A][B]）。 | 年次回帰の傾きは−0.02〜+0.12で登録版の予測（<0.2）と一致し、連結+10%超の年の本体変化は±3%以内。一方、長期差分では丸紅0.26、双日0.39と0.2を超え、伊藤忠0.03、住友商事0.16、豊田通商−0.12。本体人員の長期の伸び（双日+21%）は連結の伸びと一部同方向で、反証条件の判定が推定法に依存する。 | K-XG-003 |
| V-XG-002 | H-TRG-G-10 | contradicts | True | FY2007〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：総合建設5社・空調設備2社・電気通信工事2社・三菱地所・MISIの有報人員（他クラスタの入力と台帳の数値）で、境界変更を含まない窓の長期弾性とM&A年の反応を計算（RUN-XG-01）。 | 非弾性（<0.2）が成り立ったのはエクシオ（0.07、年次0.11）のみ。総合建設0.43〜0.74、空調設備0.56・0.58、関電工1.03（年次0.68）、三菱地所1.16、MISI（2022→2026年4月）約1.8。ただしM&A年（エクシオFY2018、高砂FY2025）は本体の反応がほぼゼロ（0.03・0.20）で、非弾性は業種ではなく成長経路（M&A・子会社層）の性質とみられる（H-XG-02）。 | K-XG-003 |
| V-XG-011 | H-TRG-G-04 | mixed | True | FY2010〜FY2015 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：電力の自己資本比率ショック（東京電力FY2011、中部電力FY2013）と回復を、新規取得の東京電力第91期有報（S-XG-002）と台帳値で検定（RUN-XG-03 [B]）。 | 中部電力は−2.6ptのショックから2年で利益により回復し、時定数1〜3年と整合。東京電力は5.1%から2年でFY2010水準（10.5%）に戻ったが、FY2012の回復は当期純損失△6,853億円の下での機構の1兆円出資によるもので、仮説の反証条件（回復が増資でしか達成されない例）に当たる型。時定数は業種でなく利益の符号と外部資本で決まる（H-XG-04）。 | K-XG-004 |
| V-XG-012 | H-TRG-G-03 | contradicts | True | FY2011〜FY2022 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：電力の損失・大幅減益年（FY2011〜FY2014、FY2021〜FY2022）と回復年（FY2015）の主因を、PWR-W2の記録とRUN-PWR-G-01で点検。 | 電力の損失・回復は燃料費・期ずれ・調整力費用という経常費用の変化で生じ（関電FY2015の回復は経常費用−5,131億円、順位相関−0.56〜−0.65）、一過性損益が主導していない。損失年の一過性主導という非対称性は電力に転用できない。 | K-XG-005 |
| V-XG-013 | H-TRG-G-05 | mixed | True | FY2011〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：外部ショック期の損失の同期性を、電力（燃料・原子力停止）と総合建設（資材・労務費）で点検。 | 電力ではFY2011〜FY2012に東電・関電・中部が同時に経常損失（外部ショックへの同期）で同期性は成立。総合建設のトラフはFY2021〜FY2024に分散（大林FY2021、竹中FY2022、清水・大成FY2023、鹿島FY2024）し、同じコスト局面でも時期は社で1〜3年ずれた。同期性は外部ショックの種類（価格の即時転嫁か固定価格の消化か）で変わる。 |  |
| V-TOYOTA_TSUSHO-GR-003 | H-TRG-G-10 | mixed | False | FY2010-FY2025 | TOYOTA_TSUSHO-general-W5 (opus/high) | origin re-validation after counterexample K-XG-003：豊田通商のFY2010〜FY2025パネル（RUN-TRG-G-01入力）で、年次対数差の回帰（境界変更年を含む／除く）、境界変更年の本体反応、長期差分を並べ、推定法による判定の違いと本体の非M&A | 豊田通商では年次傾き+0.09、長期差分−0.12で、どちらの推定法でも0.2未満。境界変更年（FY2012連結+42.8%・本体+0.5%、FY2019 +12.8%・+0.3%）の本体反応は±1%未満で、Radius取得のFY2025（連結+8.4%）も本体−0.04%。一方、本体の±5%前後の段差は非M&A年（FY2016 −4.9%、FY2024 −5.4%、いずれも連結−1%未満）に生じ、長期差分はこのドリフトを弾性に混入させる。豊田通商単独では支持だが、クラスタの反証条件が推定法に依存する問題（K-XG-003）は解消していないため、推定法を固定した改訂版H-TOYOTA_TSUS | K-XG-003 |
| V-TOYOTA_TSUSHO-GR-004 | H-TRG-G-04 | mixed | True | FY2010-FY2017 | TOYOTA_TSUSHO-general-W5 (opus/high) | origin re-validation after counterexample K-XG-004：豊田通商の二つのショック（日本基準FY2011〜FY2012、IFRS FY2015）について、回復年数と持分増減の分解（当期利益・OCI・資産合計）を、作成者が使っていないIFRS移行日・組替値（ | 時定数：FY2011〜FY2012の低下（24.44→21.16%）はFY2014に24.83%で回復（3期）、IFRSのFY2015ショック（移行日25.06→23.35%、−1.71pt）はFY2016に24.94%、FY2017に27.26%で2期以内に回復し、いずれも回復期の当期利益は正（K-XG-004の条件g>0を満たす）。機構：FY2012→FY2014の自己資本増加約3,656億円に対し当期純利益は1,406億円で、増加の大半はOCI（約3,343億円）だった。FY2015はショック自体がOCI（約△1,623億円）主導で、資産合計−11.7%が比率低下を緩和し、FY2016の | K-XG-004 |
| V-TOYOTA_TSUSHO-GR-005 | H-TRG-G-03 | supports | True | FY2014-FY2016 | TOYOTA_TSUSHO-general-W5 (opus/high) | origin re-validation after counterexample K-XG-005：豊田通商の唯一の損失年FY2015（IFRS組替値）と回復年FY2016の損益を、売上総利益（実態側）と減損・税金（一過性側）に分けて点検（新規取得の決算短信・決算概要）。適用条件（出資・資産の評価 | FY2015の損失は固定資産減損71,993百万円と税引前利益を上回る法人所得税費用77,552百万円（繰延税金資産の見直しを含む）で生じ、売上総利益（612,539百万円）は翌期より大きかった。損失年は一過性主導で、豊田通商は電力型（経常費用主導）ではなく仮説の適用範囲内にある。回復年FY2016は売上総利益が417億円減る中で減損・税金の正常化により増益しており、損失年の直後の反動増益も一過性主導となる点は、『増益年は実態主導』の集計で反動年を別扱いにする必要を示す（n=1のため改訂はしない）。仮説は総合商社に範囲を限定しており、K-XG-005の適用条件は既に満たされている。 | K-XG-005 |
| V-TOYOTA_TSUSHO-GR-007 | H-XG-02 | supports | False | FY2010-FY2025 | TOYOTA_TSUSHO-general-W5 (opus/high) | 事前登録予測の当社データでの点検：豊田通商FY2010〜FY2025の境界変更年（M&A）と内部成長年（連結+1〜5%の年）の本体反応を比較（RUN-TRG-G-01入力パネル）。 | M&A年（FY2012 CFAO：連結+42.8%・本体+0.5%、FY2019：+12.8%・+0.3%）の本体変化は±5%以内で予測と整合。Radius取得年FY2025（+8.4%）も本体−0.04%。連結が内部成長で+1〜4%増えたFY2021〜FY2023は本体が−0.7〜−1.6%で、成長が子会社層で起きる商社型の帰結という主張と整合する。グループ内分社の予測は当社に該当事例がない。 |  |
| V-TOYOTA_TSUSHO-GR-008 | H-XG-04 | mixed | True | FY2010-FY2017 | TOYOTA_TSUSHO-general-W5 (opus/high) | 事前登録予測の当社データでの点検：豊田通商の持分比率ショック（日本基準FY2011〜FY2012、IFRS FY2015）について、ショック後の利益の符号、外部資本の有無、回復年数、持分増減の分解を、新規取得のIFRS移行日・組替値を加えて確認。 | 予測『総合商社で回復が3年を超える例は損失が2期以上続いた場合に限られる』に反する例はない（FY2015の損失は1期のみ、回復2期以内、増資なし。FY2011の低下は黒字下で3期後に回復、境界例）。ただし回復の速度は利益率だけでなくOCI（為替換算・有価証券評価）に大きく依存し（FY2012→FY2014の自己資本増加の大半がOCI）、FY2015のショックもOCI主導だった。仮説の変数（利益の符号・外部資本）にOCIと分母（資産）の経路が欠けており、時定数の予測は支持、機構の記述は不完全。反例候補K-TOYOTA_TSUSHO-GR-01として作成元へ返却する。 |  |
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
| V-SUMITOMO_CORP-GR-001 | H-SUMITOMO_CORP-G-01 | mixed | True | FY2003-FY2025 | SUMITOMO_CORP-general-W5 (opus/high) | origin re-validation after counterexample K-TRG-G-04：W2で未使用のFY2003〜FY2009（米国会計基準）とFY2011〜FY2013（IFRS）の持分比率・持分額・総資産・投資CFを加え、同一会計基準内の比率ショック（−1pt以下）と持分額シ | 原仮説の形（大型投資で比率低下→2〜3年で回復）に合う事例は住友商事自身の過去に1件ある：FY2006に投資CF△4,531億円（前期末総資産の6.8%）・総資産+25.6%で比率が1.9pt下がり、翌年に戻った。ただし回復は1年で、その91%は総資産の縮小による（資産入替か為替・運転資本かは未分解）。他の比率ショックはFY2019（包括損益マイナス、回復3年、持分額の蓄積が主）とFY2025（総資産膨張とSCSK資本取引、回復待ち）で、FY2014の当期損失年は包括利益がプラスで比率は−0.2ptにとどまった。投資起因は1/3件、回復年数1〜3年は支持、回復の担い手は「資産入替」ではなく総資 | K-TRG-G-04 |
| V-SUMITOMO_CORP-GR-002 | H-SUMITOMO_CORP-G-03 | mixed | True | FY2003-FY2025 | SUMITOMO_CORP-general-W5 (opus/high) | origin re-validation after counterexample K-TRG-G-06：W2が使ったFY2018・FY2020・FY2025に、未使用のFY2007・FY2009・FY2015の出向者数と提出会社・連結の人員を加えて出向比率と単体/連結比の長期推移を照合（RUN-S | 「単体は小さく約3分の1が出向」は約18年持続（出向比率31.4〜35.8%）し支持。単体人員は連結の2倍化（FY2003→FY2007）にも反応せず、単体/連結比は13.9%（FY2003）→6.0%（FY2025）と低下。一方、出向比率はFY2007 32.6%→FY2009 31.4%→FY2015 34.9%→FY2018 35.8%→FY2025 33.2%と山型で、FY2018以降の低下はK-TRG-G-06のとおり。SBU再編（2024年）直前のFY2023の出向者数が未取得のため「再編後も低下しない」は判定できず、権限集約の主張は人員データでは検証不能（H-TRG-G-12で分 | K-TRG-G-06 |
| V-SUMITOMO_CORP-GR-003 | H-TRG-G-10 | supports | True | FY2003-FY2025 | SUMITOMO_CORP-general-W5 (opus/high) | origin re-validation after counterexample K-XG-003：推定法（年次回帰・長期差分）と窓を変え、RUN-XG-01で未使用のFY2003〜FY2007（連結が約2倍化した期間）とFY2011〜FY2013を加えて住友商事の本体弾性を再計算（RUN-SUM | 住友商事では推定法に依存せず非弾性が成立：年次回帰の傾き+0.014（20組）、長期差分0.03（FY2003→FY2007）、0.06（FY2003→FY2025）、0.16（FY2007→FY2025）で、いずれも0.2未満。連結+10%超の5年の本体変化は−0.9〜+1.7%、連結−10%超の2年も±1%以内。K-XG-003が指摘した推定法による揺れは丸紅・双日の問題で、住友商事には当たらない。ただし短い窓（FY2011→FY2025）では連結の変化が小さく弾性は−0.36と不安定になるため、反証条件の判定は連結の対数変化が0.1以上の窓に限るべきである。非弾性が商社の成長経路（子会社 | K-XG-003 |
| V-SUMITOMO_CORP-GR-004 | H-TRG-G-04 | mixed | True | FY2003-FY2025 | SUMITOMO_CORP-general-W5 (opus/high) | origin re-validation after counterexample K-XG-004：住友商事の比率ショック3件・持分額ショック3件（FY2006・FY2008・FY2015・FY2019・FY2025）について、ショック後の当期利益の符号、外部資本の有無、回復の経路（持分額か総資産 | 時定数は支持：回復済みの比率ショック2件は1年（FY2006）と3年（FY2019）、持分額ショック3件は1年（FY2008）、2年（FY2015）、2年（FY2019）で、いずれも増資なし。FY2019ショックの回復はFY2020の当期損失（△1,531億円）の後、黒字転換したFY2021から進み、g>0を条件とするK-XG-004の読み替えと整合。一方、機構「主に利益蓄積で回復」は比率については不成立の回がある：FY2006→FY2007の比率回復の91%は総資産の縮小、FY2015の比率上昇は持分額が9.2%減る中での総資産の縮小によるもので、FY2021〜FY2022の持分額の回復も包 | K-XG-004 |
| V-SUMITOMO_CORP-GR-005 | H-TRG-G-03 | mixed | True | FY2013-FY2023 | SUMITOMO_CORP-general-W5 (opus/high) | origin re-validation after counterexample K-XG-005：住友商事の大幅減益・損失年（FY2014、FY2020、FY2023）について、有報の減損記述・セグメント注記と報道を使い、判明分の一過性悪化額が減益額に占める割合を計算（RUN-SUMITOMO_ | FY2014（資源価格下落期）は判明分の一過性が減益額の約102%、FY2023（アンバトビー等の一過性約1,500億円）は約84%で、非対称性は成立。FY2020（コロナ期）は注記記載分で約49%にとどまり、会社自身がEPC案件の追加コスト・豪州石炭の価格下落・コロナ影響を併記しており、判明分だけでは一過性主導と判定できない（基礎収益も△2,182億円だが持分法の減損を含む会社定義）。K-XG-005の「出資の評価損が主経路の業態に限る」という適用条件は住友商事では成立するが、外乱の型（資源価格下落・個別案件 vs 需要ショック）で一過性の支配度が変わる。FY2019（−47%）の内訳は未取 | K-XG-005 |
| V-SUMITOMO_CORP-GR-006 | H-TRG-G-12 | mixed | True | FY2003-FY2025 | SUMITOMO_CORP-general-W5 (opus/high) | 未検証仮説の検証：作成者（XFER-general-TRG-W2）が使っていないFY2003〜FY2015の提出会社人員・出向者数で、記述部分（約4,900〜5,300人で推移、出向比率は30%台前半で緩やかに低下）と予測帯（単体4,700〜5,300人、出向比率30〜36%）の過去適合を照合（RU | 連結と無関係という記述は支持（年次傾き+0.014）。予測帯4,700〜5,300人はFY2007〜FY2025の全年で成立するが、FY2003〜FY2006は4,637〜4,717人で下限付近または下回る。出向比率30〜36%の帯はFY2007〜FY2025の6時点すべてで成立。ただし「緩やかに低下」はFY2018以降に限った記述で、長期には31.4%（FY2009）→35.8%（FY2018）と上昇局面もあり、山型である。予測は前向きで未判定のため、状態はregisteredのまま。 |  |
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

## 転用（16）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|
| X-TRG-G-002 | H-SUMITOMO_CORP-G-01 | SUMITOMO_CORP | ITOCHU | partially_supported | V-TRG-G-013 | 伊藤忠の低下2件（FY2008、FY2015）は包括損益マイナスと投資を伴い翌年回復。回復の遅れは住友商事より短い（1年）。 |
| X-TRG-G-003 | H-SUMITOMO_CORP-G-01 | SUMITOMO_CORP | MARUBENI | partially_supported | V-TRG-G-013 | 丸紅FY2019の低下（−5.1pt）は当期損失・包括損益マイナスが原因で、投資ではない。回復は3年。 |
| X-TRG-G-004 | H-SUMITOMO_CORP-G-01 | SUMITOMO_CORP | TOYOTA_TSUSHO | supported | V-TRG-G-013 | CFAO取得年（FY2012）は投資CF/前期総資産−11.4%で低下−1.4pt、翌年回復。原仮説の投資起因の形に最も近い唯一の例（日本基準期）。 |
| X-TRG-G-005 | H-SUMITOMO_CORP-G-01 | SUMITOMO_CORP | SOJITZ | testing | V-TRG-G-013 | 双日FY2025の低下（31.4→29.9%）は総資産+18%の膨張で、回復は未到来（前向き検証）。 |
| X-TRG-G-007 | H-MARUBENI-G-02 | MARUBENI | SUMITOMO_CORP | partially_supported | V-TRG-G-019 | 本体非弾性は成立、出向比率は35.8→33.2%で低下。連結人員の伸び自体が小さい（+9%）ため検定力が低い。 |
| X-TRG-G-011 | H-SUMITOMO_CORP-G-02 | SUMITOMO_CORP | MARUBENI | partially_supported | V-TRG-G-014 | 丸紅FY2019の減損は2010年代の大型投資で形は一致。ただし市況ショック年への同期が強く、遅れの独立性は未確認。 |
| X-TRG-G-012 | H-ITOCHU-G-02 | ITOCHU | SUMITOMO_CORP | partially_supported | V-TRG-G-013 | 住友商事のSCSK完全子会社化はネットDER0.57→0.68の局面で実行（閾値内）。ただし資本取引で投資CFに現れず、「投資額」の定義を揃える必要がある。 |
| X-XG-001 | H-TRG-G-10 | TRG | GCN | refuted | V-XG-002 | 総合建設5社の長期弾性0.43〜0.74。本体が施工主体で、内部成長に本体人員が追随する。 |
| X-XG-002 | H-TRG-G-10 | TRG | HVC | refuted | V-XG-002 | 三機0.56、高砂0.58。ただし高砂のM&A年（FY2025）は0.20で、M&A分には非弾性。 |
| X-XG-003 | H-TRG-G-10 | TRG | EIC | partially_supported | V-XG-002 | エクシオ0.07（M&A・子会社層成長）は成立、関電工1.03（本体主導の内部成長）は不成立。 |
| X-XG-004 | H-TRG-G-10 | TRG | RED | refuted | V-XG-002 | 三菱地所FY2007→FY2025で1.16（本体就業人員の伸びが連結を上回る）。 |
| X-XG-005 | H-TRG-G-10 | TRG | TRS | refuted | V-XG-002 | MISIは2022→2026年4月で連結+7.5%、単体+13.6%（約1.8）。兼松は連結がほぼ横ばいで判定不能。 |
| X-XG-024 | H-TRG-G-04 | TRG | PWR | partially_supported | V-XG-011 | 中部は成立、東京電力は公的資本注入による回復。 |
| X-XG-025 | H-TRG-G-03 | TRG | PWR | refuted | V-XG-012 | 損失は経常費用（燃料）主導。 |
| X-XG-026 | H-TRG-G-05 | TRG | PWR | partially_supported | V-XG-013 | 同期性は成立、減損主導ではない。 |
| X-XG-027 | H-TRG-G-05 | TRG | GCN | partially_supported | V-XG-013 | 同一局面だが時期は1〜3年分散。 |

## 反例（12）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-TRG-G-04 | H-SUMITOMO_CORP-G-01 | SUMITOMO_CORP | SUMITOMO_CORP | revalidated | SUMITOMO_CORP-general-validation | 住友商事自身の2020年3月期の持分比率低下（35.0→31.3%）は包括損益マイナスによるもので大型投資ではなく、2026年3月期の低下も資産膨張（貴金属リース時価評価・円安・現金）とSCSK資本取引が主で投資CFは△1,559億円。丸紅FY2019の低下も損失起因。 |
| K-TRG-G-06 | H-SUMITOMO_CORP-G-03 | SUMITOMO_CORP | SUMITOMO_CORP | revalidated | SUMITOMO_CORP-general-validation | 出向比率が35.8%→33.5%→33.2%と緩やかに低下し、予測「再編後も出向比率は低下しない」に反する方向。 |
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
