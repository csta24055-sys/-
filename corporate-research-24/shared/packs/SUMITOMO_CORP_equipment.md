# 証拠パック｜SUMITOMO_CORP｜equipment（正本台帳からの自動生成・引用は各レコードIDで行う）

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
| S-SUMITOMO_CORP-E-001 | securities_report | 住友商事株式会社 | 2024-06-21 | FY2023 (2023-04〜2024-03) | full |  | 住友商事 有価証券報告書 第156期（2023年4月〜2024年3月） | https://www.sumitomocorp.com/-/media/Files/hq/ir/report/yuho/2023/20240621yuho.pdf |
| S-SUMITOMO_CORP-E-002 | securities_report | 住友商事株式会社 | 2011-06 | FY2010 (2010-04〜2011-03) | partial |  | 住友商事 有価証券報告書 第143期（2010年4月〜2011年3月） | https://www.sumitomocorp.com/-/media/Files/hq/ir/report/yuho/2010/yuho143.pdf |
| S-SUMITOMO_CORP-E-003 | securities_report | 住友商事株式会社 | 2002-06 | FY2001 (2001-04〜2002-03) | partial |  | 住友商事 有価証券報告書 第134期（平成13年4月〜平成14年3月） | https://www.sumitomocorp.com/-/media/Files/hq/ir/report/yuho/2001/yuho134.pdf |
| S-SUMITOMO_CORP-E-004 | company_web | 住友商事株式会社 | None | FY2024実績・2035/2050目標 | full |  | 住友商事グループのカーボンニュートラル化（気候関連資料・2026年2月目標更新） | https://www.sumitomocorp.com/-/media/Files/hq/sustainability/climate/climate_ja |
| S-SUMITOMO_CORP-E-005 | company_web | 住友商事株式会社 | 2026-12 | 2026-12時点の組織・ニュース一覧 | full |  | 住友商事 事業紹介：都市総合開発グループ（公式サイト） | https://www.sumitomocorp.com/ja/jp/business/business04 |
| S-SUMITOMO_CORP-E-006 | company_web | 住友商事株式会社 | 2026-12 | 2001〜2026年度の有報掲載リスト | partial |  | 住友商事 IR 有価証券報告書一覧ページ（2001-2015 / 2016-2020 / 2021-2025 / 2026-2030） | https://www.sumitomocorp.com/ja/jp/ir/report/yuka |
| S-SUMITOMO_CORP-E2-001 | securities_report | 住友商事株式会社（EDINET提出） | 2026-06-12 | FY2025 (2025-04-01〜2026-03-31) | partial | S-SUMITOMO_CORP-G-001 | 住友商事 有価証券報告書 第158期（2025年4月〜2026年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YARD.pdf |
| S-SUMITOMO_CORP-E2-002 | company_web | 住友商事株式会社 | 2026 | FY2024・FY2025 | full |  | ESGデータ GHG排出量（Scope 3） | https://sumitomocorp.disclosure.site/ja/themes/53 |
| S-SUMITOMO_CORP-E2-003 | company_web | 住友商事株式会社 | 2026 | FY2024・FY2025 | partial |  | 気候変動 ／ 環境 ／ サステナビリティ（取り組み事例：八重洲通フィルテラスZEB Ready、国内不動産のGHG削減） | https://sumitomocorp.disclosure.site/ja/themes/24 |
| S-SUMITOMO_CORP-E2-004 | company_web | 住友商事株式会社 | 2026 | FY2021〜FY2025 | full |  | ESGデータ 環境関連データ（Scope1・2、エネルギー使用量・電力使用量） | https://sumitomocorp.disclosure.site/ja/themes/18 |
| S-SUMITOMO_CORP-E2-005 | company_web | エス・シー・ビルサービス株式会社 | 2026 | 2026-12時点 | full |  | 設備管理業務（エス・シー・ビルサービス） | https://www.scb.co.jp/services/equipment |
| S-SUMITOMO_CORP-E2-006 | company_web | エス・シー・ビルサービス株式会社 | 2026 | 2026-12時点 | full |  | 会社概要・関連会社（エス・シー・ビルサービス） | https://www.scb.co.jp/company/about |
| S-SUMITOMO_CORP-E2-007 | recruitment | エス・シー・ビルサービス株式会社 | 2026 | 2026-12時点 | full |  | 育成システム・業種に適した資格（エス・シー・ビルサービス） | https://www.scb.co.jp/staff/teaching |
| S-SUMITOMO_CORP-E2-008 | company_web | 住友商事株式会社 | 2026 | 2026-12時点 | full |  | 都市総合開発：主要グループ会社（営業グループから探す） | https://www.sumitomocorp.com/ja/jp/about/company/scgroup/business/business04 |
| S-SUMITOMO_CORP-E2-009 | company_web | 北海道地域暖房株式会社 | 2026 | 2026-06時点（従業員）・第56期（売上高） | full |  | 会社概要（北海道地域暖房株式会社） | https://www.chidan.co.jp/web/company/index.php |
| S-SUMITOMO_CORP-E2-010 | company_web | 北海道地域暖房株式会社 | 2026 | 2026-12時点 | full |  | 熱供給システム（北海道地域暖房株式会社） | https://www.chidan.co.jp/web/district-heat/ |
| S-SUMITOMO_CORP-E2-011 | corporate_history | 北海道地域暖房株式会社 | 2026 | 1970〜2015の沿革 | full |  | 会社沿革（北海道地域暖房株式会社） | https://www.chidan.co.jp/web/company/history.php |
| S-SUMITOMO_CORP-E2-012 | company_web | 住商建物株式会社 | 2026 | 1964〜2025沿革 | full |  | 私たちについて（住商建物株式会社 会社案内・沿革） | https://www.sumisho-tatemono.co.jp/company/ |
| S-SUMITOMO_CORP-E2-013 | recruitment | 住商建物株式会社 | 2026 | 2026-07時点管理実績 | full |  | キャリア採用 募集職種一覧（住商建物） | https://www.sumisho-tatemono.co.jp/recruit/career/ |
| S-SUMITOMO_CORP-E2-014 | government | 経済産業省（gBizINFO） | 2026-12-05 | 2026-12時点 | full |  | 住友商事株式会社 基本情報（gBizINFO） | https://info.gbiz.go.jp/hojin/ichiran?hojinBango=1010001008692 |
| S-SUMITOMO_CORP-E2-015 | diet_record | 国立国会図書館（国会会議録検索システム） | 1978-04-12 | 1978 | partial |  | 国会会議録 第84回国会 物価等対策特別委員会 第3号（1978-04-12）北海道地域暖房への言及 | https://kokkai.ndl.go.jp/txt/108415061X00319780412/170 |
| S-SUMITOMO_CORP-E2-016 | diet_record | 国立国会図書館 | 2026-12-06 | 検索実施日2026-12-06 | metadata_only |  | 国会会議録検索API 検索「住友商事 空調」(1件・無関連) | https://kokkai.ndl.go.jp/api/speech?any=%E4%BD%8F%E5%8F%8B%E5%95%86%E4%BA%8B%20%E7%A9%BA%E8%AA%BF&maximumRecords=5&recor |
| S-SUMITOMO_CORP-E2-017 | academic_paper | 国立情報学研究所 | 2026-12-06 | 検索実施日2026-12-06 | metadata_only |  | CiNii Research 検索「住友商事 空調」(0件) | https://cir.nii.ac.jp/opensearch/all?q=%E4%BD%8F%E5%8F%8B%E5%95%86%E4%BA%8B+%E7%A9%BA%E8%AA%BF&format=json&count=5 |
| S-TRG-E-007 | news_article | 株式会社インプレス（クラウド Watch） | 2014-12-20 | 2014-12〜2015-02 | partial |  | クラウド Watch データセンターサービスガイド：SCSK netXDC 千葉第2センター（2014-12-20） | https://cloud.watch.impress.co.jp/docs/cdc/dcguide/1110965.html |

## 査読記録の範囲と限界（26）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-SUMITOMO_CORP-E-001 | S-SUMITOMO_CORP-E-001 | partial | 262頁のうち連結財務諸表注記、セグメント詳細、関係会社一覧の大半、役員略歴の大半、監査報告は未読。設備固有の記述は希薄で、キーワード検索(空調/熱供給/地域冷暖房/ZEB)にヒットした範囲に依存。ヒットゼロは『開示なし』であって『事業なし』の証明ではない。 |
| R-SUMITOMO_CORP-E-002 | S-SUMITOMO_CORP-E-002 | partial | 全文の大部分は未読。事業概況は不動産記述のみ抽出。 |
| R-SUMITOMO_CORP-E-003 | S-SUMITOMO_CORP-E-003 | partial | 1996年の事件発生時点そのものの記述は当該有報では未確認（和解局面のみ）。事件の金額規模・経緯の全体像は未読。設備関連は検索ヒットなし。 |
| R-SUMITOMO_CORP-E-004 | S-SUMITOMO_CORP-E-004 | partial | pdftotextの文字化け・字間スペースにより一部数値表を完全には検証していない。日付は文書メタデータ(2026-09作成)と本文中の2026年2月設定からの推定で公表日は未確認。 |
| R-SUMITOMO_CORP-E-005 | S-SUMITOMO_CORP-E-005 | full | 本文は概要と見出しのみ。個別事業（ビル運営、熱源、設備）の技術情報なし。ニュースは見出しのみで本文は未読。 |
| R-SUMITOMO_CORP-E-006 | S-SUMITOMO_CORP-E-006 | metadata | 2025年度(2026-03期)有報リンク(202603yuho.pdf, 202503yuho.pdf, 2023/20250618.pdf)はHTTP 200だが本文は「Not Found」HTMLで取得不能。最新通期有報の本文は未取得。 |
| R-SUMITOMO_CORP-E2-001 | S-SUMITOMO_CORP-E2-001 | partial | 連結財務諸表注記、セグメント詳細の大半、関係会社一覧の大半、監査報告は未読。ヒットなしは非存在の証明ではない。pdftotext由来の頁は印字フッタ(N/288)基準。 |
| R-SUMITOMO_CORP-E2-002 | S-SUMITOMO_CORP-E2-002 | full | 自社開示のみ。第三者保証報告書本体は未取得。Cat11の内訳(製品別)は非開示。 |
| R-SUMITOMO_CORP-E2-003 | S-SUMITOMO_CORP-E2-003 | partial | 本ページは約5万字のうちZEB・不動産GHG・排出量表付近を抽出。BEI以外の設備仕様・竣工年月以外の詳細は未確認。住友商事自己申告。 |
| R-SUMITOMO_CORP-E2-004 | S-SUMITOMO_CORP-E2-004 | full | 単体(国内)のビル別エネルギー原単位は未取得。エネルギー使用量はバイオマス燃料を含み発電事業が支配的と解されるが内訳は未確認。 |
| R-SUMITOMO_CORP-E2-005 | S-SUMITOMO_CORP-E2-005 | full | 営業資料的記述。実績数値や有資格者数は非掲載。 |
| R-SUMITOMO_CORP-E2-006 | S-SUMITOMO_CORP-E2-006 | full | 従業員数は『約』。決算数値は掲載なし。 |
| R-SUMITOMO_CORP-E2-007 | S-SUMITOMO_CORP-E2-007 | full | 保有者数は非開示。 |
| R-SUMITOMO_CORP-E2-008 | S-SUMITOMO_CORP-E2-008 | full | 一覧の最終更新日は未表示。出資比率は本頁では不明。 |
| R-SUMITOMO_CORP-E2-009 | S-SUMITOMO_CORP-E2-009 | full | 住友商事の出資比率は『出資額順』のみで%は不明。 |
| R-SUMITOMO_CORP-E2-010 | S-SUMITOMO_CORP-E2-010 | full | 供給熱量・CO2排出係数の数値は本頁に無い。 |
| R-SUMITOMO_CORP-E2-011 | S-SUMITOMO_CORP-E2-011 | full | 沿革は2015年付近まで抽出。住友商事の資本参加時期は不明。 |
| R-SUMITOMO_CORP-E2-012 | S-SUMITOMO_CORP-E2-012 | full | 本社設備技術の記述は乏しい。 |
| R-SUMITOMO_CORP-E2-013 | S-SUMITOMO_CORP-E2-013 | full | 建築設備士等の設備系職種の募集は本ページに無い。 |
| R-SUMITOMO_CORP-E2-014 | S-SUMITOMO_CORP-E2-014 | full | gBizINFOは法人番号公表サイト・EDINET等の集約。国税庁サイト本体は未照会。従業員4,829人は職場情報総合サイト由来で有報(単体4,938人)と時点・定義が異なる。 |
| R-SUMITOMO_CORP-E2-015 | S-SUMITOMO_CORP-E2-015 | excerpt | 1978年の質疑で、住友商事との関係は記載なし。文脈情報のみ。 |
| R-SUMITOMO_CORP-E2-016 | S-SUMITOMO_CORP-E2-016 | metadata | 全文検索の網羅性は保証されない。 |
| R-SUMITOMO_CORP-E2-017 | S-SUMITOMO_CORP-E2-017 | metadata | CiNii上の論文著者所属表記が『住友商事』でない場合は拾えない。J-STAGE本体・特許(J-PlatPat)は未検索。 |
| R-TRG-E-007 | S-TRG-E-007 | excerpt | WebFetch要約経由の抜粋。実績PUEではなく目標値。SCSK一次資料は未取得。 |
| R-TRG-E-015 | S-SUMITOMO_CORP-E-004 | full | Scope3全カテゴリの合計値は本資料にない（サステナビリティサイト未取得）。 |
| R-TRG-E-016 | S-SUMITOMO_CORP-E-001 | partial | W1で通読済みの資料を検証用に再読。 |

## 主張（68）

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
| C-SUMITOMO_CORP-E2-001 | fact | FY2025 | hvac_air,people_roles | FY2025(2026年3月期)有価証券報告書の【研究開発活動】は『特記事項はありません』であり、FY2023版と同じである。 | S-SUMITOMO_CORP-E2-001@p.92 【研究開発活動】(support) | 単体の研究開発開示のみ。子会社や出資先の技術開発は対象外。 |
| C-SUMITOMO_CORP-E2-002 | fact | FY2025 | connections,energy | FY2025有報の【設備投資等の概要】は、都市総合開発グループが国内オフィスビルを売却し、国内オフィスビルの土地・建物を取得した旨のみで、金額・設備仕様は記載がない。 | S-SUMITOMO_CORP-E2-001@p.93 【設備投資等の概要】(support) | 連結CF注記には投資不動産取得等の金額があるが設備仕様は不明。 |
| C-SUMITOMO_CORP-E2-003 | fact | 2026-03-31 | hvac_air,connections | FY2025有報の政策保有株式表に、都市総合開発グループが『空調設備等の取引』を行う東テク株(946,500株、前期末2,308百万円、当期末3,445百万円)が掲載されており、同表(読んだ範囲)にダイキン工業は見当たらない。 | S-SUMITOMO_CORP-E2-001@p.172 政策保有株式表(support) | 表全体ではなく全文grep結果に基づく。ダイキンは売却・基準以下への縮小等の可能性があり理由は不明。期間は2026-03-31。 |
| C-SUMITOMO_CORP-E2-004 | fact | 2026-03-31 | people_roles | FY2025有報の【従業員の状況】では、連結従業員82,488人(臨時22,032人)のうち都市総合開発セグメントは4,924人(臨時2,428人)で、提出会社は4,938人・平均年齢43.3歳(うち都市総合開発593人)である。 | S-SUMITOMO_CORP-E2-001@p.177 従業員の状況(support) | 職種別・資格別の内訳は非開示。提出会社人数は出向者を含む定義(FY2023の注記に基づく推定、FY2025では注記未確認)。 |
| C-SUMITOMO_CORP-E2-005 | fact | FY2025 | connections | 住友商事の事業の内容に、都市総合開発グループが『不動産・工業団地・サステナブルシティ・基幹インフラ・デジタルインフラの開発・運営・アセットマネジメント、建設資材の製造・販売、機電設備関連事業』を担う旨が記載され、主要関係会社にアイジー工業・住友商事マシネックス等が挙がる。 | S-SUMITOMO_CORP-E2-001@p.5 【事業の内容】(support) | 個別会社の設備事業の中身は本節では不明。 |
| C-SUMITOMO_CORP-E2-006 | fact | 2026-12 | hvac_air,connections,people_roles | 住友商事は、ビル設備管理を担うエス・シー・ビルサービス(従業員約1,600名、住商ビルマネージメント100%出資、住商ビルマネージメントは住友商事100%出資)を介して、空調設備管理・電気・給排水・消防設備管理・空気環境測定を事業として行っている。 | S-SUMITOMO_CORP-E2-005@設備管理業務(support); S-SUMITOMO_CORP-E2-006@会社概要表(support); S-SUMITOMO_CORP-E2-008@国内表(support) | 『約1,600名』は同社公表、住友商事の連結有報では10.0=従業員規模区分のみ。いずれも自己申告。 |
| C-SUMITOMO_CORP-E2-007 | fact | 2026-12 | hvac_air,connections | エス・シー・ビルサービスは、空調設備管理で建築物衛生法・フロン排出抑制法を遵守した冷却塔の清掃・水質管理、フィルター清掃、空気環境測定を行い、神田周辺・大阪淀屋橋周辺の2か所のエリアセンターで運営情報をデータベース管理するとしている。 | S-SUMITOMO_CORP-E2-005@空調設備管理・空気環境測定・エリアセンター(support) | サービス説明であり実績・品質は検証していない。 |
| C-SUMITOMO_CORP-E2-008 | fact | 2026-12 | people_roles,hvac_air | エス・シー・ビルサービスは、建築物環境衛生総合管理業の登録(東京都2総第492号、大阪府8総第4-31号)を有し、設備管理要員に第3種電気主任技術者・建築物環境衛生管理技術者の取得を働きかけ、エネルギー管理士の取得も推奨している。 | S-SUMITOMO_CORP-E2-006@登録・認定番号(support); S-SUMITOMO_CORP-E2-007@設備管理業務 資格(support) | 取得者数は非開示。『働きかけている』であり全員保有ではない。 |
| C-SUMITOMO_CORP-E2-009 | fact | 2026-12 | thermal,connections | 北海道地域暖房株式会社(1970年設立、札幌市厚別・真駒内地区で熱供給事業)の株主は出資額順で住友商事が筆頭と同社サイトに記載され、住友商事の主要グループ会社一覧(都市総合開発)にも『熱供給業』として掲載されている。 | S-SUMITOMO_CORP-E2-009@株主(support); S-SUMITOMO_CORP-E2-008@国内表(support); S-SUMITOMO_CORP-E2-011@沿革(context) | 出資比率(%)・連結/持分法区分は不明。FY2025有報の主要関係会社には出現せず(全文検索で未ヒット)、重要性は小さいと推測される。 |
| C-SUMITOMO_CORP-E2-010 | fact | 2026-12 | thermal,energy,hvac_air | 北海道地域暖房の熱供給は、140℃の高温水を導管で供給し、厚別地区はRDF(紙・木・廃プラ由来)、真駒内地区は札幌市清掃工場の焼却廃熱を熱源とし、商業・業務・公共施設では吸収式冷凍機による冷房にも利用される。 | S-SUMITOMO_CORP-E2-010@熱供給システム(support) | 熱供給量・CO2排出原単位の数値は未取得。 |
| C-SUMITOMO_CORP-E2-011 | fact | 1988 | thermal,hvac_air | 北海道地域暖房は1988年に真駒内メインプラントの廃熱利用で空気調和・衛生工学会の第2回振興賞を受賞したと自社沿革に記載している。 | S-SUMITOMO_CORP-E2-011@沿革 1988(support) | 受賞を学会側資料で未照合。住友商事本体の関与の程度は不明。 |
| C-SUMITOMO_CORP-E2-012 | fact | 令和7年度 | thermal | 北海道地域暖房の従業員は52人(2026年6月)、売上高は12億84百万円(第56期・令和7年度)、資本金は8億円である。 | S-SUMITOMO_CORP-E2-009@会社概要(support) | 監査済財務ではない。連結会計上の位置づけ不明。 |
| C-SUMITOMO_CORP-E2-013 | fact | 1978 | thermal | 1978年の国会審議で、札幌市下野幌の北海道地域暖房は熱供給事業の赤字と金利負担(営業収入に対する支払利息比率の議論)の文脈で言及されており、同社が1970年代から熱供給事業者として存在したことが国会会議録上も確認できる。 | S-SUMITOMO_CORP-E2-015@物価等対策特別委員会 第3号 発言170(context) | 議員の調査に基づく発言であり数値は未検証。住友商事の関与は同記録では不明。 |
| C-SUMITOMO_CORP-E2-014 | fact | 2026-12 | connections,hvac_air | 住商ビルマネージメントは、住友商事サイト上でオフィスビル・物流施設等の運営管理に加え『建築・設備・電気各種工事の施行・管理および請負』を事業内容とすると記載されている。 | S-SUMITOMO_CORP-E2-008@国内表 住商ビルマネージメント(support) | 同社自社サイトの業務ページ(sumisho-bm.co.jp)は本調査で内容未確認(トップのみ取得)。 |
| C-SUMITOMO_CORP-E2-015 | fact | 2026-07 | people_roles,connections | 住商建物は2025年1月にマンション管理事業を承継した住友商事100%出資のマンション管理専業会社で、管理実績は344組合・34,388戸(2026年7月)、募集職種は大規模修繕の建築技術者(一級建築施工管理技士等)で、設備系(建築設備士等)の募集は掲載がない。 | S-SUMITOMO_CORP-E2-012@沿革(support); S-SUMITOMO_CORP-E2-013@募集職種(support) | 掲載求人は時点依存。空調更新等の設備技術業務を行わないことの証明ではない。 |
| C-SUMITOMO_CORP-E2-016 | fact | 2025-01 | energy,hvac_air | 住友商事が開発したオフィスビル『八重洲通フィルテラス』(2025年1月竣工、共同事業)は同社開発オフィスとして初のZEB Ready認証を取得し、BEI0.48(基準比52%削減)で、Low-Eガラス・ライトシェルフ・空調高効率化・照明制御等を採用したと同社が記載している。 | S-SUMITOMO_CORP-E2-003@取り組み事例 ZEB Ready(support) | 第三者認証書(BELS等)は未取得。共同事業者の持分比率不明。 |
| C-SUMITOMO_CORP-E2-017 | fact | 2026 | energy,hvac_air | 住友商事は、ZEB認証を9棟のオフィスビル(開発中含む)で取得しており、今後開発する物件でもZEB認証を取得する予定と記載している。 | S-SUMITOMO_CORP-E2-003@取り組み事例 ZEB Ready(support) | 『9棟』の棟名・規模・認証区分(Ready/Oriented等)の内訳は未確認。 |
| C-SUMITOMO_CORP-E2-018 | fact | 2026 | wlc,energy | 住友商事は、中古オフィスビルのリノベーションによるEmbodied Carbon(EC)削減に取り組み、WORK VILLA MITOSHIRO/KYOBASHI/HIRAKAWACHOが竣工済みで、MITOSHIROはZEB Oriented水準の省エネ化によりOperational Carbonを削減したと記載している。 | S-SUMITOMO_CORP-E2-003@国内不動産事業におけるGHG削減(support); S-SUMITOMO_CORP-E2-001@p.93 主要設備(WORK VILLA KYOBASHI/MITOSHIRO計上)(context) | EC削減量の数値・算定手法(LCAツール)は非開示。HIRAKAWACHOは有報主要設備表に不掲載。 |
| C-SUMITOMO_CORP-E2-019 | fact | FY2024-FY2025 | energy,wlc | 住友商事の2025年度Scope3(全15カテゴリ・第三者保証)は110,169千t-CO2eで、最大はカテゴリ11『販売した製品の使用』33,273千t(2024年度38,015千t)、次いでカテゴリ1が31,807千t、カテゴリ13が18,707千t、カテゴリ15が16,305千tである。 | S-SUMITOMO_CORP-E2-002@§5排出量実績(support) | 自社開示。ビル由来(入居テナントの運用エネルギー)のカテゴリ13内訳は非開示。 |
| C-SUMITOMO_CORP-E2-020 | fact | FY2025 | wlc,energy | 住友商事のScope3カテゴリ11は『販売した製品の物量』と『合理的な仮定に基づく使用シナリオ』で算定され、カテゴリ1・10はEcoinvent LCAデータベース(カテゴリ3はIDEA)を排出原単位に利用する。 | S-SUMITOMO_CORP-E2-002@§4主要な算定方法(support) | 使用シナリオの具体(製品別年数・負荷)は非開示。建築LCAツールの使用は確認できず。 |
| C-SUMITOMO_CORP-E2-021 | fact | FY2025 | energy | 2025年度のScope1・2は合計7,284千t-CO2e(Scope1 6,799、Scope2 485)で、うち発電事業が6,626千t、発電事業以外が659千tであり、エネルギー使用量は90,478千GJ、電力使用量は1,297,936MWhである。 | S-SUMITOMO_CORP-E2-004@GHG排出量表・エネルギー使用量表(support) | 単体オフィス・賃貸ビルのエネルギー使用量は別建てで未取得。エネルギー使用量は2025年度から高位発熱量へ変更あり。 |
| C-SUMITOMO_CORP-E2-022 | fact | 2026-03-31 | connections,wlc | FY2025有報の主要設備の状況では、都市総合開発の賃貸用オフィスビルとして神田スクエア(建物・構築物49,736百万円)、住友商事竹橋ビル(39,881百万円)、学士会館開発事業(61,756百万円)、淀屋橋ゲートタワー(20,697百万円)等が計上され、本社は賃借面積50,028㎡・従業員2,952人である。 | S-SUMITOMO_CORP-E2-001@p.93 主要な設備の状況(support) | MEP比率や設備仕様は帳簿から不明。 |
| C-SUMITOMO_CORP-E2-023 | inference | 2026-12-06 | hvac_air,people_roles | 国会会議録検索(「住友商事 空調」)は1件で無関係、CiNii Research(「住友商事 空調」)は0件であり、住友商事本体を主体とする空調・建築設備の国会審議・学術論文は本調査の検索語では確認できなかった。 | S-SUMITOMO_CORP-E2-016@検索結果(support); S-SUMITOMO_CORP-E2-017@検索結果(support) | 検索語が限定的。J-STAGE・特許(J-PlatPat)は未検索。ヒットなしは非存在の証明ではない。 |
| C-SUMITOMO_CORP-E2-024 | interpretation | 2026-12 | connections,hvac_air,thermal | 住友商事のグループは、本体が研究開発を持たない一方、設備管理(エス・シー・ビルサービス)、熱供給(北海道地域暖房)、建築設備機器販売(住友商事マシネックス)を子会社・関連会社に持つため、建築設備との接続は『本体には無く、グループ会社に分散する』と解釈できる。 | S-SUMITOMO_CORP-E2-001@p.92 研究開発/ p.5 事業の内容(context); S-SUMITOMO_CORP-E2-008@国内表(support); S-SUMITOMO_CORP-E2-005@設備管理業務(support); S-SUMITOMO_CORP-E2-009@会社概要(support) | 各社の連結会計上の重要性・売上規模・出資比率は未確認。解釈であり確定ではない。 |
| C-SUMITOMO_CORP-E2-025 | fact | 2026-12-05 | connections | gBizINFOは住友商事株式会社の法人番号を1010001008692、本店を東京都千代田区大手町二丁目3番2号、資本金を221,650,000,000円と表示し、代表者は代表取締役社長執行役員CEO上野真吾である(出典表記EDINET)。 | S-SUMITOMO_CORP-E2-014@基本情報(support) | 国税庁法人番号公表サイト本体では未照合。 |
| C-SUMITOMO_CORP-E2-026 | fact | FY2025 | connections | FY2025有報の表紙は提出日2026年6月12日・第158期・EDINETコードE02528で、株価情報は東京証券取引所プライム市場のものと記載されている。 | S-SUMITOMO_CORP-E2-001@表紙・p.1 主要経営指標等(support) | 証券コード8053は本PDFでは未確認。 |
| C-TRG-E-016 | fact | FY2019〜FY2024 | energy,wlc | 住友商事は2024年度Scope1・2を7.2百万t（2019年度1.5百万t）とし、約6百万tの増加は100%保有のVan Phong火力の稼働開始によるもので、同発電所は持分50%譲渡が決定しておりその後はScope3カテゴリ15で認識する予定と説明する。Scope2は主に連結子会社の製造・保管設備および店舗の電力使用とされ、目標範囲（Scope1・2＋Cat13・15、Cat13・15基準値38百万t）にCat1・11（トレーディング）は含めない。 | S-SUMITOMO_CORP-E-004@p.5 2024年度実績の排出要因、p.4 対象範囲の移行、p.7 更新後目標(support) | Scope3全カテゴリ合計は未取得。 |
| C-TRG-E-017 | inference | FY2024 | energy | 台帳の M-SUMITOMO_CORP-E-013（metric名 scope3_total_baseline、38百万t）は、出典上はScope3全体ではなく目標範囲のCategory13および15の基準値であり、Scope3全体との比較には使えない。 | S-SUMITOMO_CORP-E-004@p.7 「Scope3（Category13および15）」基準年度2024年度38百万t(contradict) | Scope3全カテゴリ合計はサステナビリティサイトで未取得。 |
| C-TRG-E-018 | fact | 2014-12 | hvac_air,energy,connections | 住友商事の連結子会社SCSK（議決権50.60%、FY2023有報）が運営するnetXDC千葉第2センター（2015年2月開設予定）は、開設前の2014年12月時点で外気冷却の導入とPUE1.3の目標値を公表していた。 | S-SUMITOMO_CORP-E-001@p.9 関係会社の状況（SCSK）(support); S-TRG-E-007@記事本文(support) | 目標値で実績ではない。資本関係はFY2023時点で、2014年時点の比率は本タスクで未確認。SCSK一次資料は未取得。 |
| C-TRG-E-019 | fact | 2023-03〜2024-03 | connections | 住友商事のダイキン工業株式保有は2023年3月末・2024年3月末とも284,600株で増減がなく、貸借対照表計上額は6,732→5,863百万円で、保有目的は主にインフラ事業部門の取引関係（空調設備等の取引）の維持・強化である。 | S-SUMITOMO_CORP-E-001@p.136 特定投資株式（ダイキン工業）(support) | 取引高・収益は非開示。 |

## 数値（59）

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
| M-SUMITOMO_CORP-E2-001 | scope3_cat1_purchased_goods | FY2025 (2025-04-01〜2026-03-31) | 31807 | t-CO2e | 連結(千t-CO2e単位の値) | S-SUMITOMO_CORP-E2-002@§5 排出量実績 | 原表は千t-CO2e。第三者保証あり。値は千t単位のまま記録 |
| M-SUMITOMO_CORP-E2-002 | scope3_cat2_capital_goods | FY2025 (2025-04-01〜2026-03-31) | 590 | t-CO2e | 連結(千t-CO2e単位の値) | S-SUMITOMO_CORP-E2-002@§5 排出量実績 | 原表は千t-CO2e。第三者保証あり。値は千t単位のまま記録 |
| M-SUMITOMO_CORP-E2-003 | scope3_cat3_fuel_energy_related | FY2025 (2025-04-01〜2026-03-31) | 4115 | t-CO2e | 連結(千t-CO2e単位の値) | S-SUMITOMO_CORP-E2-002@§5 排出量実績 | 原表は千t-CO2e。第三者保証あり。値は千t単位のまま記録 |
| M-SUMITOMO_CORP-E2-004 | scope3_cat4_upstream_transport | FY2025 (2025-04-01〜2026-03-31) | 2304 | t-CO2e | 連結(千t-CO2e単位の値) | S-SUMITOMO_CORP-E2-002@§5 排出量実績 | 原表は千t-CO2e。第三者保証あり。値は千t単位のまま記録 |
| M-SUMITOMO_CORP-E2-005 | scope3_cat9_downstream_transport | FY2025 (2025-04-01〜2026-03-31) | 124 | t-CO2e | 連結(千t-CO2e単位の値) | S-SUMITOMO_CORP-E2-002@§5 排出量実績 | 原表は千t-CO2e。第三者保証あり。値は千t単位のまま記録 |
| M-SUMITOMO_CORP-E2-006 | scope3_cat10_processing_sold_products | FY2025 (2025-04-01〜2026-03-31) | 2539 | t-CO2e | 連結(千t-CO2e単位の値) | S-SUMITOMO_CORP-E2-002@§5 排出量実績 | 原表は千t-CO2e。第三者保証あり。値は千t単位のまま記録 |
| M-SUMITOMO_CORP-E2-007 | scope3_cat11_use_of_sold_products | FY2024 (2024-04-01〜2025-03-31) | 38015 | t-CO2e | 連結(千t-CO2e単位の値) | S-SUMITOMO_CORP-E2-002@§5 排出量実績 | 原表は千t-CO2e。第三者保証あり。値は千t単位のまま記録 |
| M-SUMITOMO_CORP-E2-008 | scope3_cat11_use_of_sold_products | FY2025 (2025-04-01〜2026-03-31) | 33273 | t-CO2e | 連結(千t-CO2e単位の値) | S-SUMITOMO_CORP-E2-002@§5 排出量実績 | 原表は千t-CO2e。第三者保証あり。値は千t単位のまま記録 |
| M-SUMITOMO_CORP-E2-009 | scope3_cat12_eol_sold_products | FY2025 (2025-04-01〜2026-03-31) | 332 | t-CO2e | 連結(千t-CO2e単位の値) | S-SUMITOMO_CORP-E2-002@§5 排出量実績 | 原表は千t-CO2e。第三者保証あり。値は千t単位のまま記録 |
| M-SUMITOMO_CORP-E2-010 | scope3_cat13_downstream_leased_assets | FY2024 (2024-04-01〜2025-03-31) | 20052 | t-CO2e | 連結(千t-CO2e単位の値) | S-SUMITOMO_CORP-E2-002@§5 排出量実績 | 原表は千t-CO2e。第三者保証あり。値は千t単位のまま記録 |
| M-SUMITOMO_CORP-E2-011 | scope3_cat13_downstream_leased_assets | FY2025 (2025-04-01〜2026-03-31) | 18707 | t-CO2e | 連結(千t-CO2e単位の値) | S-SUMITOMO_CORP-E2-002@§5 排出量実績 | 原表は千t-CO2e。第三者保証あり。値は千t単位のまま記録 |
| M-SUMITOMO_CORP-E2-012 | scope3_cat15_investments | FY2025 (2025-04-01〜2026-03-31) | 16305 | t-CO2e | 連結(千t-CO2e単位の値) | S-SUMITOMO_CORP-E2-002@§5 排出量実績 | 原表は千t-CO2e。第三者保証あり。値は千t単位のまま記録 |
| M-SUMITOMO_CORP-E2-013 | scope3_total | FY2024 (2024-04-01〜2025-03-31) | 117688 | t-CO2e | 連結(千t-CO2e単位の値) | S-SUMITOMO_CORP-E2-002@§5 排出量実績 | 原表は千t-CO2e。第三者保証あり。値は千t単位のまま記録 |
| M-SUMITOMO_CORP-E2-014 | scope3_total | FY2025 (2025-04-01〜2026-03-31) | 110169 | t-CO2e | 連結(千t-CO2e単位の値) | S-SUMITOMO_CORP-E2-002@§5 排出量実績 | 原表は千t-CO2e。第三者保証あり。値は千t単位のまま記録 |
| M-SUMITOMO_CORP-E2-015 | scope1_scope2_total | FY2025 (2025-04-01〜2026-03-31) | 7284 | t-CO2e | 連結・経営支配力基準(千t-CO2e単位の値) | S-SUMITOMO_CORP-E2-004@環境(気候変動) GHG排出量(Scope1,2) | 原表は千t-CO2e。第三者保証★ |
| M-SUMITOMO_CORP-E2-016 | scope1_total | FY2025 (2025-04-01〜2026-03-31) | 6799 | t-CO2e | 連結・経営支配力基準(千t-CO2e単位の値) | S-SUMITOMO_CORP-E2-004@同上 | 原表は千t-CO2e |
| M-SUMITOMO_CORP-E2-017 | scope2_total | FY2025 (2025-04-01〜2026-03-31) | 485 | t-CO2e | 連結・経営支配力基準(千t-CO2e単位の値) | S-SUMITOMO_CORP-E2-004@同上 | 原表は千t-CO2e |
| M-SUMITOMO_CORP-E2-018 | energy_use_total | FY2025 (2025-04-01〜2026-03-31) | 90478 | GJ | 連結(千GJ単位の値) | S-SUMITOMO_CORP-E2-004@エネルギー使用量・電力使用量 | 原表は千GJ。2025年度から高位発熱量。バイオマス含む |
| M-SUMITOMO_CORP-E2-019 | electricity_use | FY2025 (2025-04-01〜2026-03-31) | 1297936 | MWh | 連結 | S-SUMITOMO_CORP-E2-004@同上 | 原表MWh |
| M-SUMITOMO_CORP-E2-020 | employees_consolidated | FY2025 (2025-04-01〜2026-03-31) | 82488 | 人 | 連結 | S-SUMITOMO_CORP-E2-001@p.177 従業員の状況(1) | 就業人員。臨時22,032人は外数 |
| M-SUMITOMO_CORP-E2-021 | employees_urban_development_segment | FY2025 (2025-04-01〜2026-03-31) | 4924 | 人 | 都市総合開発セグメント | S-SUMITOMO_CORP-E2-001@p.177 従業員の状況(1) | 就業人員。臨時2,428人は外数 |
| M-SUMITOMO_CORP-E2-022 | employees_parent_company | FY2025 (2025-04-01〜2026-03-31) | 4938 | 人 | 単体 | S-SUMITOMO_CORP-E2-001@p.177 従業員の状況(2) | 平均年齢43.3歳、平均勤続18年3ヶ月 |
| M-SUMITOMO_CORP-E2-023 | employees_parent_company_avg_age | FY2025 (2025-04-01〜2026-03-31) | 43.3 | 歳 | 単体 | S-SUMITOMO_CORP-E2-001@p.177 従業員の状況(2) | 平均年齢 |
| M-SUMITOMO_CORP-E2-024 | employees_parent_company_urban_development | FY2025 (2025-04-01〜2026-03-31) | 593 | 人 | 単体・都市総合開発 | S-SUMITOMO_CORP-E2-001@p.177-178 従業員の状況(2) | セグメント別就業人員 |
| M-SUMITOMO_CORP-E2-025 | toteku_shares_book_value | 2026-03-31 | 3445 | 百万円 | 単体 | S-SUMITOMO_CORP-E2-001@p.172 政策保有株式表 | 貸借対照表計上額。保有株数946,500株、前期末2,308百万円 |
| M-SUMITOMO_CORP-E2-026 | hq_leased_floor_area | 2026-03-31 | 50028 | ㎡ | 単体 | S-SUMITOMO_CORP-E2-001@p.93 主要な設備の状況 本社 | 賃借面積 |
| M-SUMITOMO_CORP-E2-027 | kanda_square_building_book_value | 2026-03-31 | 49736 | 百万円 | 単体 | S-SUMITOMO_CORP-E2-001@p.93 主要な設備の状況 | 建物・構築物帳簿価額 |
| M-SUMITOMO_CORP-E2-028 | sc_building_service_employees | 2026-12 | 1600 | 人 | エス・シー・ビルサービス | S-SUMITOMO_CORP-E2-006@会社概要 従業員数 | 『約1,600名』の概数 |
| M-SUMITOMO_CORP-E2-029 | hokkaido_chiiki_danbo_employees | 2026-06 | 52 | 人 | 北海道地域暖房 | S-SUMITOMO_CORP-E2-009@会社概要 社員数 |  |
| M-SUMITOMO_CORP-E2-030 | hokkaido_chiiki_danbo_revenue | 第56期(令和7年度) | 1284 | 百万円 | 北海道地域暖房 | S-SUMITOMO_CORP-E2-009@会社概要 売上高 | 自社サイト表記『12億84百万円』 |
| M-SUMITOMO_CORP-E2-031 | hokkaido_chiiki_danbo_capital | 2026-12 | 800 | 百万円 | 北海道地域暖房 | S-SUMITOMO_CORP-E2-009@会社概要 資本金 | 『8億円』 |
| M-SUMITOMO_CORP-E2-032 | sumisho_tatemono_managed_units | 2026-07 | 34388 | 戸 | 住商建物(首都圏・近畿圏・仙台) | S-SUMITOMO_CORP-E2-013@募集職種 管理実績 | 管理組合数344 |
| M-SUMITOMO_CORP-E2-033 | yaesudori_philtera_bei | 2025-01竣工時 | 0.48 | 比率 | 八重洲通フィルテラス | S-SUMITOMO_CORP-E2-003@ZEB Ready認証 | BEI値。基準比52%削減と記載。自社記述 |
| M-SUMITOMO_CORP-E2-034 | zeb_certified_office_buildings_count | 2026 | 9 | 件 | 開発中含む | S-SUMITOMO_CORP-E2-003@ZEB Ready認証取得 | 自社記述。内訳未確認 |
| M-TRG-E-024 | scope1_2_total | FY2019 (2019-04〜2020-03) | 1500000 | t-CO2e | 連結 | S-SUMITOMO_CORP-E-004@p.7 Scope1・2注記 | 百万t表記（1.5） |
| M-TRG-E-033 | daikin_shares_held_book_value | 2023-03-31 | 6732 | 百万円 | 単体（284,600株） | S-SUMITOMO_CORP-E-001@p.136 特定投資株式 | 前期末値 |

## 仮説（全版・全状態 9）

- **H-SUMITOMO_CORP-E-01** v1 状態=candidate 置換元=- 作成=SUMITOMO_CORP-equipment-W1 企業=SUMITOMO_CORP
  - 主張：住友商事において建築設備・空調性能の価値は、自社設計・製造ではなく、不動産資産の所有・投資(資本配分)を通じて収益・減損リスクとして現れ、設備技術の判断は外部の設計者・施工者・PM会社・テナントに委ねられる。
  - 予測：賃貸ビルの開示は帳簿価額・市況リスク中心で、空調・ZEB・BELSなどの性能指標の開示は年度を通じて乏しい; 同一ポートフォリオの他社総合商社でも設備性能指標は不動産SBU資料より投資評価資料に限られる; 不動産減損・市況リスクが設備陳腐化リスクより優先して記述される ／ 反証条件：自社運営のBEMS・熱源・設備改修方針、ZEB/BELS認証取得ビルの体系的開示、設備系技術者の組織記載が複数年で見つかれば棄却
- **H-SUMITOMO_CORP-E-02** v1 状態=candidate 置換元=- 作成=SUMITOMO_CORP-equipment-W1 企業=SUMITOMO_CORP
  - 主張：環境指標(GHG)の算定境界は発電・化石権益に設計されており、建築物の埋込炭素・運用エネルギーなどWLC的指標は組織的に把握されていない(境界の見えない領域)。
  - 予測：Scope3の主要排出源は発電所(Cat13/15)とトレーディング(Cat1/11)に集中; 建築・不動産関連の排出原単位や埋込炭素の個別開示は無い; 不動産事業のScope3カテゴリ別内訳が別資料で出る場合も全体比は小さい ／ 反証条件：不動産事業の運用エネルギー・埋込炭素を別途算定した数値または建築LCA基準(例えばCASBEE/LCA)の採用が開示されれば棄却
- **H-SUMITOMO_CORP-E-03** v1 状態=candidate 置換元=- 作成=SUMITOMO_CORP-equipment-W1 企業=SUMITOMO_CORP
  - 主張：設備・環境工学上の実質的な接点は『資材・機器のトレーディングと取引先関係』(ダイキン保有、建材・鋼材、機電設備)に在り、技術的付加価値ではなく調達・金融・販売網機能を通じて価値を生む。
  - 予測：空調機器メーカー等との取引は政策保有株式の保有目的欄に現れる; 研究開発欄は長期にわたり特記事項なしで推移する; 設備関連の収益は取引高・手数料型で技術開発投資を伴わない ／ 反証条件：提出会社または子会社が空調・熱源・設備サービスで自社技術・特許・保守契約を持ち、収益の主要部分を占めることが示されれば棄却
- **H-TRG-E-08** v2 状態=registered 置換元=H-SUMITOMO_CORP-E-02 作成=XFER-equipment-TRG-W2 企業=SUMITOMO_CORP
  - 主張：住友商事のGHG算定境界は、連結子会社が保有・運営する建物（店舗・製造・保管設備）の運用段階の電力をScope2として捕捉するが、建物種別ごとの運用原単位と、建物の埋込炭素（建設・改修の資材）を区分せず、カーボンニュートラル目標の境界（Scope1・2＋Cat13・15）では建物設備はScope2の一部としてのみ扱われる。
  - 予測：今後の開示でもScope2の施設種別内訳（店舗・倉庫・オフィス）や賃貸ビルの運用原単位は示されない; 不動産開発の埋込炭素は目標範囲外で、数値開示されない; Scope2の変化は店舗・倉庫事業の連結範囲変化と同じ方向に動く ／ 反証条件：住友商事がScope2の施設種別内訳、賃貸ビルの運用エネルギー原単位、または開発物件の埋込炭素（建築LCA）を数値開示した場合に棄却。
  - 改訂理由：検証（V-TRG-E-012）で、Scope2は「主に連結子会社の製造・保管設備および店舗の電力」と明示されており、旧版の「運用エネルギーなどWLC的指標は組織的に把握されていない」は運用段階については誤り（把握されているが区分されない）だった。埋込炭素の不在は維持。台帳の M-SUMITOMO_CORP-E-013 がScope3全体ではなくCat13+15である点も修正した（C-TRG-E-017）。
- **H-TRG-E-09** v1 状態=registered 置換元=- 作成=XFER-equipment-TRG-W2 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU
  - 主張：【クラスタ仮説：運転責任所在＝性能指標の開示所在】総合商社グループでは、施設の物理性能指標（冷却方式・PUE・エネルギー原単位・冷媒）は、その施設の設備運転責任を持つ法人の開示にのみ現れ、商社本体の開示では資本（のれん・投資額）、電力量・電源属性、算定境界区分（Scope1・2/Cat13・14・15）へ変換される。本体の研究開発欄は「特記事項なし」で、技術判断は運転法人・提携先に置かれる。
  - 予測：5社の今後のDC・地域冷暖房・熱供給案件で、PUE・冷却方式・供給熱量が開示されるのは運転法人の資料（または運転法人を引用した本体資料）に限られる; 本体が運転責任を持たない案件の本体リリースは、MW・再エネ比率・投資額・パートナー名を記載し、冷却・熱性能を記載しない; 運転責任が本体の連結子会社にある場合でも、本体の有報・統合報告書には子会社の性能指標は数値として現れない ／ 反証条件：本体が運転責任を持たない施設について、本体が自らPUE・熱性能を目標や経営指標として開示する事例、または運転法人が性能指標を持たないまま性能で価値を訴求する事例が、5社のうち2社以上で確認された場合に棄却。
- **H-TRG-E-10** v1 状態=registered 置換元=- 作成=XFER-equipment-TRG-W2 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU
  - 主張：【クラスタ等価構造モデル：排出の段差】総合商社のScope1+2の年度変化は ΔE ≒ Σ(連結燃焼資産の出入り・稼働開始/停止) ＋ 算定定義の変更項 ＋ 運用効率項 で表され、前2項が支配的で、建物設備を含む運用効率項は年1〜2%程度以下にとどまる。本体（単体）の建物運用はScope1+2の0.2%未満である。
  - 予測：5社で今後3年間に生じるScope1+2の±5%超の年度変化の大半（3分の2以上）は、資産イベントまたは算定定義の変更が同年度に開示される; 単体/本社のScope1+2はいずれの社でもグループの0.2%未満のまま; 運用効率のみで年5%超の削減を同一境界で示す開示は出ない ／ 反証条件：±5%超の年度変化の過半が資産イベント・定義変更のいずれも伴わずに起きる、または同一境界の運用効率改善が年5%超の削減を説明すると定量開示される場合に棄却。
- **H-TRG-E-11** v1 状態=registered 置換元=- 作成=XFER-equipment-TRG-W2 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU
  - 主張：【クラスタ仮説：建物設備排出の境界外化】総合商社グループでは、建物設備（空調・冷凍冷蔵・照明）を起源とする運用排出の所在が算定境界の選択で決まる：直営・連結施設はScope2（住友商事の店舗・倉庫、伊藤忠の国内グループ会社）、加盟店舗はScope3カテゴリ14（伊藤忠）、賃貸先のテナント消費はカテゴリ13または算定外となり、本社建物（0.1%台）だけを見ると建物設備の比重を2桁過小評価する。
  - 予測：小売・店舗網を連結する商社では建物設備起因の電力がScope2の主要部分になる（住友商事・伊藤忠）; 加盟店モデルを持つ商社ではカテゴリ14が本社建物の100倍以上になる; 小売・店舗網を持たない商社（丸紅はCat14該当なし、双日はCat14該当なし）ではこの構造は現れない ／ 反証条件：店舗網を持つ社でScope2の主因が店舗・倉庫以外（例：製造の動力）と開示される、または加盟店の建物設備エネルギーがScope1+2に含まれると開示される場合に棄却。
- **H-XE-01** v1 状態=registered 置換元=- 作成=XFER-equipment-CROSS-W4 企業=TEPCO,KEPCO,CHUBU,JPOWER,SOJITZ,MARUBENI,KANEMATSU,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,MISI,TOBU_REAL_ESTATE,MEC,MJD,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SHINRYO,SANKI,KANDENKO,EXEO
  - 主張：【層横断・知識所在】設備（空調・熱）の技術知識が法人本体の名義に現れるかは、業種や需要側事業の有無ではなく、その法人本体が設計・施工・運転（技術判断）の役割を担うかで決まる。資本保有体（総合商社本体、デベロッパー本体、持株会社）では技術成果は設計・施工・運転子会社の名義に現れる。
  - 予測：クラスタ外の資本保有型デベロッパー・商社の本体所属の空調論文は、同グループの設計・熱供給・設備子会社より少ない; 本体が設計・運転を内製するデベロッパー（森ビル型）では本体所属の論文・特許が専門子会社と同等以上; 需要側事業を新設しても本体の役割が資本保有にとどまる場合、本体所属の設備研究は増えない ／ 反証条件：資本保有型の本体が設計・運転子会社を持ちながら自ら設備研究を継続的に発表する例が複数、または技術者・運転者型の本体（電力・ガス・総合建設）で設備研究が途絶し子会社のみに移る例が複数見つかる場合。
- **H-XE-03** v1 状態=registered 置換元=- 作成=XFER-equipment-CROSS-W4 企業=TEPCO,KEPCO,CHUBU,JPOWER,SOJITZ,MARUBENI,KANEMATSU,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,MISI,TOBU_REAL_ESTATE,MEC,MJD,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SHINRYO,SANKI,KANDENKO,EXEO
  - 主張：【層横断・運用炭素の会計回路】建物設備の運用排出は算定境界で所在が決まり（自社Scope1+2／Scope3カテゴリ11・13・14）、自社Scope1+2の変化は ΔE ≒ 資産イベント＋算定定義変更＋電力調達属性＋運用効率 で、運用効率項は年数%以下にとどまる。カテゴリ11の変動様式は業種ではなく算定アルゴリズム（竣工コホート×供用年数／金額原単位／自社原単位連動）で決まる。
  - 予測：どのクラスタでも年5%超のScope1+2変化の大半に、資産イベント・定義変更・調達属性変更のいずれかが同年度に開示される; 竣工コホート型のカテゴリ11は売上の5倍以上変動し、金額原単位型は売上並み以下; 建築物LCA制度化後、カテゴリ11の算定アルゴリズムが収斂すると社間の変動様式差が縮小する ／ 反証条件：同一境界・同一係数で運用効率のみによる年5%超の削減が複数社で定量開示される、または同じアルゴリズムのカテゴリ11で変動様式が大きく異なる場合。

## 検証（10）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|
| V-TRG-E-011 | H-SUMITOMO_CORP-E-01 | inconclusive | True | FY2023（再読）、2014（SCSK）、2026（伊藤忠 | XFER-equipment-TRG-W2 (opus/high) | FY2023有報を検証用に再読し（ZEB/BELS・設備改修方針の有無）、予測2（他社総合商社でも設備性能指標は投資評価資料に限られる）を伊藤忠グループREITの認証開示で点検。技術判断の所在をSCSK（連結子会社）のDC事例で点検。 | 判定：登録（原文のまま）。住友商事本体の開示に設備性能指標は見当たらず、伊藤忠ではグループREIT（投資家向け）がCASBEE・BELS等の認証比率を示すにとどまり、予測2と整合。一方、連結子会社SCSKはDCで外気冷却・PUE目標を自ら決めて公表しており、技術判断が「外部」ではなく連結子会社に在る場合がある。不動産に限れば反証条件（自社運営BEMS・ZEB体系開示・設備技術者の組織記載）は発動しない。 |  |
| V-TRG-E-012 | H-SUMITOMO_CORP-E-02 | mixed | False | FY2019〜FY2024 | XFER-equipment-TRG-W2 (opus/high) | 気候資料（2026年2月）を全文再読し、Scope2の排出源定義、目標境界、Scope3の内訳を確認。台帳メトリクスの定義を出典と突合。 | 判定：改訂（H-TRG-E-08へ）。予測1（Scope3主要排出源は発電Cat13/15と取引Cat1/11）・予測2（建築関連の原単位・埋込炭素の個別開示なし）は成立。しかしScope2は「主に連結子会社の製造・保管設備および店舗の電力使用」と定義されており、建物の運用段階エネルギーは算定に入っている。旧版の「運用エネルギーなどWLC的指標は組織的に把握されていない」は運用段階について誤り（把握されているが区分されない）。また M-SUMITOMO_CORP-E-013（scope3_total_baseline=38百万t）は出典上Cat13+15の目標基準値であり、Scope3全体と誤 | K-TRG-E-007 |
| V-TRG-E-013 | H-SUMITOMO_CORP-E-03 | supports | True | 2023-03〜2024-03（保有推移）、2014（SCS | XFER-equipment-TRG-W2 (opus/high) | 予測1（空調機器メーカーとの取引は政策保有株式欄に現れる）を前期末・当期末の保有推移で確認。反証条件（子会社が空調・熱源・設備サービスで主要収益）を連結子会社SCSKのDC事業で点検。 | 判定：登録（原文のまま）。ダイキン株は284,600株で不変、計上額6,732→5,863百万円、保有目的は空調設備等の取引関係で予測1と整合。研究開発欄は特記事項なし。SCSKはDCの冷却設計（外気冷却・PUE目標）を持つが、収益の主要部分が空調・熱源サービスであるとは言えず反証条件は発動しない。予測3（収益が取引高・手数料型）は取引高が非開示で未判定。 |  |
| V-TRG-E-020 | H-SOJITZ-E-01 | mixed | False | 2014〜2024 | XFER-equipment-TRG-W2 (opus/high) | 転用（双日→住友商事）：設備技術を持つ事業会社の資本取込が住友商事でも見られるか。 | 住友商事ではDCの冷却設計を自ら決めるSCSK（50.60%）を連結し、空調機器メーカー（ダイキン）を政策保有するが、省エネ・設備工事の事業会社をM&Aで取り込む型は読んだ範囲で確認できない。型は「技術を持つ事業会社を連結」までは一致し、「省エネサービスの買収」は一致しない。 |  |
| V-TRG-E-021 | H-MARUBENI-E-03 | supports | True | FY2019〜FY2024 | XFER-equipment-TRG-W2 (opus/high) | 転用（丸紅→住友商事）：Scope1+2の変化がポートフォリオ（資産の出入り）に駆動されるか。 | 住友商事のScope1+2は2019年度1.5→2024年度7.2百万tで、増加約6百万tはVan Phong火力（100%）の稼働開始という単一資産で説明され、50%譲渡後はCat15へ移る予定。2023年度の経営支配力基準適用で2,081→5,102千tの境界変更もあった。ポートフォリオ（と境界）駆動は強く支持されるが、丸紅版の「石炭容量」の機構ではなく「連結燃焼資産の出入り」の機構である。 |  |
| V-TRG-E-029 | H-ITOCHU-E-02 | mixed | False | FY2024 | XFER-equipment-TRG-W2 (opus/high) | 転用（伊藤忠→住友商事）：建物設備の運用が炭素上小さいか。 | 住友商事ではScope2が「主に連結子会社の製造・保管設備および店舗の電力」と明示され、建物（店舗・倉庫）の運用エネルギーはScope1・2の内側にある。Scope2の絶対値は未取得のため比率は判定できないが、「建物運用は本社だけ」という見方は成り立たない。 |  |
| V-TRG-E-031 | H-SUMITOMO_CORP-E-01 | supports | False | 2026年時点 | XFER-equipment-TRG-W2 (opus/high) | 転用（住友商事→伊藤忠）：不動産の設備性能指標が投資評価資料（REIT等）に限られるか。 | 伊藤忠ではグループ運営REITがCASBEE・BELS・DBJ認証の取得比率（床面積33.4%等）を示し、本体の有報には建物性能の実測値はない。施設管理はアーバンコミュニティ（100%子会社）。投資家向け資料に限られるという予測と整合。 |  |
| V-XE-018 | H-TRG-E-09 | supports | True | 2015〜2025 | XFER-equipment-CROSS-W4 (opus/high) | 運転責任＝性能指標の開示所在を、J-STAGE所属（本体と運転法人）で別媒体検定し、不動産・電力に転用 | 総合商社5社本体の空調研究は0〜1件（有報以外の媒体でも本体に技術成果なし）。不動産では運転法人の丸の内熱供給12件に対し三菱地所本体は最大5件、電力では熱源の保有・運転を担うKenes等の事業実装層と本体研究層が併存。運転責任を持つ法人に性能の記録が現れるという型は不動産・電力でも整合。 |  |
| V-XE-019 | H-TRG-E-10 | mixed | True | FY2019〜FY2025 | XFER-equipment-CROSS-W4 (opus/high) | ΔE≒資産イベント＋定義変更＋運用効率 を不動産・専門商社に転用（RUN-XE-03） | 三菱地所のFY2025のScope2−79%は資産イベント・定義変更ではなく電力調達属性（再エネ証書・契約）の切替で生じ、丸紅でもScope2減少の68%が属性要因。分解式には「調達属性項」が別に必要で、それを欠くと前2項が支配的とはいえない。兼松は数%規模の変動で3項いずれとも識別困難。 | K-XE-010 |
| V-XE-020 | H-TRG-E-11 | supports | True | FY2023〜FY2025 | XFER-equipment-CROSS-W4 (opus/high) | 建物設備排出の境界外化を不動産・総合建設・通信工事に転用 | 三菱地所FY2025はカテゴリ11 405,802t がScope1+2 124,635t の3.3倍、鹿島カテゴリ11 8.3百万t がScope1+2 0.43百万t の約19倍、エクシオはScope3の72%がカテゴリ11、関電工単体はScope3が97%。建物の空調・設備の運用排出が自社Scope1+2の外（カテゴリ11/13/14）に置かれる構造は建物に関わる全クラスタで成立。 |  |

## 転用（9）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|
| X-TRG-E-003 | H-SOJITZ-E-01 | SOJITZ | SUMITOMO_CORP | partially_supported | V-TRG-E-020 | 技術を持つ事業会社の連結（SCSK）は一致、省エネ・設備事業のM&Aは不一致。 |
| X-TRG-E-004 | H-MARUBENI-E-03 | MARUBENI | SUMITOMO_CORP | supported | V-TRG-E-021 | ポートフォリオ駆動は単一資産（Van Phong）で強く成立。ただし機構は「連結燃焼資産の出入り」であり、丸紅版の石炭容量機構ではない（H-TRG-E-02・H-TRG-E-10へ）。 |
| X-TRG-E-008 | H-TOYOTA_TSUSHO-E-03 | TOYOTA_TSUSHO | SUMITOMO_CORP | refuted | V-TRG-E-025 | SCSKは開設前にPUE目標を公表。差分：DC運営が本業のIT子会社。 |
| X-TRG-E-011 | H-TOYOTA_TSUSHO-E-02 | TOYOTA_TSUSHO | SUMITOMO_CORP | not_applicable | V-TRG-E-027 | 大型火力の連結で比が1桁小さく、目標からCat1・11を除外しており適用条件を満たさない。 |
| X-TRG-E-013 | H-ITOCHU-E-02 | ITOCHU | SUMITOMO_CORP | partially_supported | V-TRG-E-029 | 本社部分は推定上成立するが、店舗・倉庫の建物設備エネルギーはScope2内にあり、「建物運用＝本社」という見方は成り立たない。 |
| X-TRG-E-015 | H-SUMITOMO_CORP-E-01 | SUMITOMO_CORP | ITOCHU | supported | V-TRG-E-031 | 建物性能はREITの認証比率として投資家向けに現れ、本体開示には実測値がない。 |
| X-XE-018 | H-TRG-E-09 | TRG | RED・PWR | supported | V-XE-018 | 運転法人に性能記録、本体には資本・調達指標。 |
| X-XE-019 | H-TRG-E-10 | TRG | RED（三菱地所）・TRS（兼松） | partially_supported | V-XE-019 | 調達属性項の追加が必要。 |
| X-XE-020 | H-TRG-E-11 | TRG | RED・GCN・EIC | supported | V-XE-020 | 建物設備の運用排出は全クラスタでScope3側に置かれる。 |

## 反例（2）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-TRG-E-007 | H-SUMITOMO_CORP-E-02 | SUMITOMO_CORP（気候資料2026 S-SUMITOMO_CORP-E-004） | SUMITOMO_CORP | returned | SUMITOMO_CORP-equipment-validation | Scope2は主に連結子会社の店舗・製造・保管設備の電力と定義され、建物運用エネルギーは算定されている（区分されないだけ）。また台帳 M-SUMITOMO_CORP-E-013 はScope3全体ではなくCat13+15の目標基準値（誤ラベル）。 |
| K-XE-010 | H-TRG-E-10 | 三菱地所FY2019〜2025のScope1・2（RED）、丸紅のScope2（既存C-TRG-E-015） | SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU | returned | SOJITZ-equipment-validation,MARUBENI-equipment-validation,TOYOTA_TSUSHO-equipment-validation,SUMITOMO_CORP-equipment-validation,ITOCHU-equipment-validation | Scope1+2の大きな段差（三菱地所FY2025のScope2−79%）が資産イベント・定義変更なしに電力調達属性の切替で生じる。分解式に調達属性項を追加しない限り「前2項が支配的」は成立しない。 |
