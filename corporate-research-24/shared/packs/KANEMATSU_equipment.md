# 証拠パック｜KANEMATSU｜equipment（正本台帳からの自動生成・引用は各レコードIDで行う）

## 法人同定

```json
{
 "status": "verified",
 "legal_name": "兼松株式会社",
 "legal_name_en": "KANEMATSU CORPORATION",
 "corporate_number": "7140001005647",
 "securities_code": "8020",
 "listed": true,
 "established": "1918-03-18（株式会社兼松商店設立。前身は1889-08-15創業の豪州貿易兼松房治郎商店）",
 "headquarters": "登記上の本店：神戸市中央区伊藤町119番地、本社：東京都千代田区丸の内（2022年11月移転）",
 "boundaries": [
  {
   "period": "1918-1967",
   "entity": "兼松商店／兼松株式会社",
   "relation": "self",
   "scope_note": "単体中心（連結開示期以前）",
   "source_ids": [
    "S-KANEMATSU-G-001",
    "S-KANEMATSU-G-005"
   ]
  },
  {
   "period": "1967-1999",
   "entity": "兼松江商（1990年以降兼松）",
   "relation": "merger",
   "scope_note": "江商との合併。繊維・非繊維を含む総合商社型",
   "source_ids": [
    "S-KANEMATSU-G-001"
   ]
  },
  {
   "period": "1999-2002",
   "entity": "兼松",
   "relation": "self",
   "scope_note": "構造改革で専門商社化、本社人員を約6割削減（二次資料）",
   "source_ids": [
    "S-KANEMATSU-G-001",
    "S-KANEMATSU-G-006"
   ]
  },
  {
   "period": "2003-2014",
   "entity": "兼松",
   "relation": "self",
   "scope_note": "J-GAAP連結。売上高は総額基準",
   "source_ids": [
    "S-KANEMATSU-G-003"
   ]
  },
  {
   "period": "2014-現在",
   "entity": "兼松",
   "relation": "self",
   "scope_note": "IFRS連結。収益は純額寄りでJ-GAAP売上高と非連続。FY2024末に連結子会社109社・持分法26社",
   "source_ids": [
    "S-KANEMATSU-G-001",
    "S-KANEMATSU-G-004"
   ]
  },
  {
   "period": "2025-04以降",
   "entity": "兼松（兼松トレーディング除外）",
   "relation": "self",
   "scope_note": "鉄鋼貿易子会社を阪和興業へ全株譲渡し連結から外れる",
   "source_ids": [
    "S-KANEMATSU-G-001"
   ]
  }
 ],
 "consolidation_notes": "法人番号は本タスクで未確認（null）。FY2014以降はIFRS連結、それ以前はJ-GAAP。2023年に兼松エレクトロニクスと兼松サステックを完全子会社化しており、従業員・収益の増加にM&A・連結範囲変更の寄与が含まれうる。2026-01-01に1対2の株式分割。",
 "single_source_fields": [],
 "verification_issues": [],
 "source_ids": [
  "S-KANEMATSU-G-001",
  "S-KANEMATSU-G-002",
  "S-KANEMATSU-G-003",
  "S-KANEMATSU-G-004",
  "S-KANEMATSU-G-005",
  "S-KANEMATSU-G-006",
  "S-KANEMATSU-E-001",
  "S-KANEMATSU-E-002",
  "S-KANEMATSU-E-004",
  "S-KANEMATSU-E2-009",
  "S-KANEMATSU-E2-010"
 ]
}
```

## 資料（31）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-007 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2001-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 8020.T (Kanematsu Corporation) | https://query1.finance.yahoo.com/v8/finance/chart/8020.T?range=max&interval=1mo&events=div,split |
| S-KANEMATSU-E-001 | securities_report | 兼松株式会社（EDINET E02506） | 2025-06-26 | FY2024 (2024-04〜2025-03) | partial |  | 兼松株式会社 有価証券報告書 第131期（2024-04-01〜2025-03-31） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100W7BP.pdf |
| S-KANEMATSU-E-002 | securities_report | 兼松株式会社（EDINET E02506） | 2015 | FY2014 (2014-04〜2015-03) | partial |  | 兼松株式会社 有価証券報告書 第117期〜（2014-04〜2015-03、平成27年3月期） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100531W.pdf |
| S-KANEMATSU-E-003 | company_web | 兼松株式会社 | None | 2026-12時点の公開ページ | partial |  | 兼松株式会社 事業紹介ページ | https://www.kanematsu.co.jp/business/ |
| S-KANEMATSU-E-004 | other | edinetdb.jp | None | 1971-2024 | metadata_only |  | 兼松エンジニアリング株式会社 の沿革（EDINET DB、検索結果の要約のみ） | https://edinetdb.jp/company/E01721/history |
| S-KANEMATSU-E2-001 | securities_report | 兼松株式会社（EDINET E02506） | 2026-06-22 | FY2025 (2025-04〜2026-03) | partial |  | 兼松株式会社 有価証券報告書 第132期（2025-04-01〜2026-03-31） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YGCZ.pdf |
| S-KANEMATSU-E2-002 | company_web | 兼松株式会社 | 2026-08 | 2022年3月期〜2026年3月期 | partial |  | 兼松 ESGデータ（環境・社会・ガバナンス） | https://www.kanematsu.co.jp/sustainability/esg-data |
| S-KANEMATSU-E2-003 | company_web | 兼松株式会社 | 2026-08-24 | 2026-08-24現在 | partial |  | 兼松 気候変動（TCFD開示） | https://www.kanematsu.co.jp/sustainability/environment/climate |
| S-KANEMATSU-E2-004 | integrated_report | 兼松株式会社 | 2026-06 | 2026年3月期（主なグループ会社は2026-04-01現在） | partial |  | KANEMATSU CORPORATE PROFILE 2026 | https://d11k6pweekc5r2.cloudfront.net/4fc335af47b5f95e26a8020ed3401146/common/assets/pdf/company/Kanematsu_Corporate_pro |
| S-KANEMATSU-E2-005 | company_web | 兼松株式会社 | None | 2026-12時点 | partial |  | 兼松 GXアクセラレーション（事業紹介） | https://www.kanematsu.co.jp/business/gx/gx-acceleration |
| S-KANEMATSU-E2-006 | company_web | 兼松サステック株式会社 | None | 2026-03-31現在 | partial |  | 兼松サステック株式会社 会社概要 | https://www.ksustech.co.jp/company/about |
| S-KANEMATSU-E2-007 | company_web | 兼松サステック株式会社 | None | 2026-12時点 | partial |  | 兼松サステック 木材・住建事業部 事業案内 | https://www.ksustech.co.jp/whm/business |
| S-KANEMATSU-E2-008 | company_web | 兼松サステック株式会社 | None | 2026-11時点（ニュース最新2026-11-02） | partial |  | 兼松サステック株式会社 トップページ | https://www.ksustech.co.jp/ |
| S-KANEMATSU-E2-009 | government | 経済産業省（gBizINFO、法人番号公表サイト等を転載） | None | データ取得2025-12〜2026-12 | partial |  | gBizINFO 兼松株式会社（法人番号7140001005647） | https://info.gbiz.go.jp/hojin/ichiran?hojinBango=7140001005647 |
| S-KANEMATSU-E2-010 | company_web | 兼松株式会社 | None | 2026-09-30現在 | partial |  | 兼松 株主・株式情報 | https://www.kanematsu.co.jp/ir/shareholder_stock |
| S-KANEMATSU-E2-011 | securities_report | 兼松エンジニアリング株式会社（EDINET E01721） | 2026-06-18 | 2025-04〜2026-03 | partial |  | 兼松エンジニアリング株式会社 有価証券報告書 第55期（2025-04-01〜2026-03-31） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YD22.pdf |
| S-KANEMATSU-E2-012 | academic_paper | 科学技術振興機構 J-STAGE | None | 検索実施2026-12-06 | metadata_only |  | J-STAGE Web API 検索「兼松株式会社」（33件） | https://api.jstage.jst.go.jp/searchapi/do?service=3&text=%E5%85%BC%E6%9D%BE%E6%A0%AA%E5%BC%8F%E4%BC%9A%E7%A4%BE&count=40 |
| S-KANEMATSU-E2-013 | other | 国立情報学研究所 CiNii Research | None | 検索実施2026-12-06 | metadata_only |  | CiNii Research 検索「兼松 空調」ほか | https://cir.nii.ac.jp/opensearch/all?q=%E5%85%BC%E6%9D%BE%20%E7%A9%BA%E8%AA%BF&format=json&count=5 |
| S-KANEMATSU-E2-014 | diet_record | 国立国会図書館 | None | 1966〜2007の発言ヒット | metadata_only |  | 国会会議録検索API 検索「兼松株式会社」（11件） | https://kokkai.ndl.go.jp/api/speech?any=%E5%85%BC%E6%9D%BE%E6%A0%AA%E5%BC%8F%E4%BC%9A%E7%A4%BE&maximumRecords=5&recordPa |
| S-KANEMATSU-E2-015 | recruitment | 兼松株式会社 | None | 2026-12時点 | partial | S-KANEMATSU-G-008 | 兼松 採用情報トップ（グループ会社事業説明を含む） | https://www.kanematsu.co.jp/recruit/ |
| S-KANEMATSU-E2-016 | company_web | 兼松株式会社 | None | 2025-06現在 | partial |  | 兼松 環境マネジメント（ISO14001） | https://www.kanematsu.co.jp/sustainability/environment/management |
| S-KANEMATSU-E2-017 | company_web | 兼松エンジニアリング株式会社 | None | 2026-03現在 | partial |  | 兼松エンジニアリング 会社概要 | https://www.kanematsu-eng.jp/company/overview |
| S-KANEMATSU-ER-001 | integrated_report | 兼松株式会社 | 2026-08〜09（PDFメタデータ：作成2026-08-21、更新2026-09-24。誌面上の発行日は未確認） | 2026年3月期（FY2025）中心、目標は2051年3月期まで | partial |  | 兼松株式会社 統合報告書2026（KANEMATSU INTEGRATED REPORT 2026） | https://www.kanematsu.co.jp/integrated_report/IR2026 |
| S-KANEMATSU-ER-002 | academic_paper | 公益社団法人土木学会（J-STAGE掲載） | 2025 | 2025年発行 | partial |  | 地下水位付近の地盤と木杭の水分変化が地盤状態や引抜抵抗に与える影響（土木学会論文集 81巻28号、2025）J-STAGE論文頁 | https://www.jstage.jst.go.jp/article/jscejj/81/28/81_24-28001/_article/-char/ja/ |
| S-KANEMATSU-ER-003 | academic_paper | 科学技術振興機構 J-STAGE | None | 検索実施2026-12-06 | metadata_only |  | J-STAGE Web API 検索『兼松サステック』（34件）『兼松日産農林』（56件）『兼松ペトロ』（1件） | https://api.jstage.jst.go.jp/searchapi/do?service=3&text=%E5%85%BC%E6%9D%BE%E3%82%B5%E3%82%B9%E3%83%86%E3%83%83%E3%82%AF |
| S-TRS-E-001 | company_web | 兼松株式会社（兼松ペトロ株式会社） | 2025（ファイル更新時刻から推定、資料に日付なし） | 資料作成時点（未記載） | full |  | 兼松 GXアクセラレーション資料『工場の低炭素化支援』（兼松ペトロ 省エネ低炭素支援サービス） | https://d11k6pweekc5r2.cloudfront.net/4fc335af47b5f95e26a8020ed3401146/common/assets/pdf/business/gx/gx-acceleration/%E5 |
| S-TRS-E-002 | company_web | 兼松株式会社 | 2025（推定、資料に日付なし） | 平成26年度〜令和5年度の案件一覧 | full |  | 兼松 GXアクセラレーション資料『JCM海外設備補助事業』 | https://d11k6pweekc5r2.cloudfront.net/4fc335af47b5f95e26a8020ed3401146/common/assets/pdf/business/gx/gx-acceleration/JCM |
| S-TRS-E-003 | company_web | 兼松株式会社 | 2025（推定） | 資料作成時点（未記載） | full |  | 兼松 GXアクセラレーション資料『デマンドレスポンス』（GridBeyond連携） | https://d11k6pweekc5r2.cloudfront.net/4fc335af47b5f95e26a8020ed3401146/common/assets/pdf/business/gx/gx-acceleration/%E3 |
| S-TRS-E-004 | public_agency_registry | 公益財団法人地球環境センター | 不明（頁に更新日なし） | 2018年採択〜登録（TH022, 30 Oct 25） | full |  | 地球環境センター（GEC）JCM事例紹介『食品工場への0.8MW太陽光発電及び高効率冷凍機の導入』（タイ、2018年採択） | https://gec.jp/jcm/jp/projects/18pro_tha_05/ |
| S-TRS-E-005 | public_agency_registry | 公益財団法人地球環境センター | 不明 | 2016年採択（未登録・稼働中） | full |  | 地球環境センター（GEC）JCM事例紹介『産業用冷蔵庫における省エネ冷却システムの導入』（タイ、2016年採択） | https://gec.jp/jcm/jp/projects/16pro_tha_09/ |
| S-TRS-E-006 | public_agency_registry | 公益財団法人地球環境センター | 2026-12-06取得 | 検索時点 | metadata_only |  | 地球環境センター JCMサイト 検索『Kanematsu』RSSフィード（3件） | https://gec.jp/jcm/jp/search/Kanematsu/feed/rss2/ |

## 査読記録の範囲と限界（34）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-KANEMATSU-E-001 | S-KANEMATSU-E-001 | partial | 約185頁のうち未読が多い（財務諸表注記、ガバナンス、役員経歴詳細、リスク全文）。空調・換気等の語は全文grepで0件だが、画像化文字や表記揺れの漏れは排除できない。設備担当部署・資格者数の記載は確認できず。 |
| R-KANEMATSU-E-002 | S-KANEMATSU-E-002 | partial | 1990年代の事業再構築の詳細（撤退・売却の個別案件）は沿革に1999年5月『構造改革計画』の一行のみで、内容は未確認。それ以前の年次の有報は未取得。 |
| R-KANEMATSU-E-003 | S-KANEMATSU-E-003 | excerpt | 各事業部の個別ページ、サステナビリティ・ESGデータ、組織図、採用ページは未取得。kanematsu-sustech.comは接続不能（HTTP 000）。 |
| R-KANEMATSU-E-004 | S-KANEMATSU-E-004 | metadata | ページ自体は開いていない。兼松株式会社との資本関係は未確認。名称の類似による混同防止のための記録。 |
| R-KANEMATSU-E2-001 | S-KANEMATSU-E2-001 | partial | 財務諸表注記・ガバナンス・リスク全文は未読。画像化文字は抽出できない可能性。1999年前後の有報（EDINET対象外年代）は未取得。 |
| R-KANEMATSU-E2-002 | S-KANEMATSU-E2-002 | partial | 社会・ガバナンスデータの後半は未精読。算定の詳細注記（※）は一部省略表示。保証報告書PDFは未取得。 |
| R-KANEMATSU-E2-003 | S-KANEMATSU-E2-003 | partial | TCFD詳細PDF（2022〜2024）は未取得。 |
| R-KANEMATSU-E2-004 | S-KANEMATSU-E2-004 | partial | 8.8MBのPDFのうちテキスト抽出で読んだ範囲のみ。表の列が混在して抽出されるため会社名と事業内容の対応は一部推定が必要。 |
| R-KANEMATSU-E2-005 | S-KANEMATSU-E2-005 | excerpt | PDFの個別資料は未取得。実績件数・金額は記載なし。 |
| R-KANEMATSU-E2-006 | S-KANEMATSU-E2-006 | full | 許可の有効期限・実績工事は未確認。 |
| R-KANEMATSU-E2-007 | S-KANEMATSU-E2-007 | full | 製品仕様・技術資料は未取得。 |
| R-KANEMATSU-E2-008 | S-KANEMATSU-E2-008 | excerpt | 個別ページ（ジオテック等）は未精読。 |
| R-KANEMATSU-E2-009 | S-KANEMATSU-E2-009 | excerpt | 特許の個別明細（名称・分類）は未取得。件数は特許庁データの転載であり、J-PlatPatでの照合は未実施。 |
| R-KANEMATSU-E2-010 | S-KANEMATSU-E2-010 | excerpt |  |
| R-KANEMATSU-E2-011 | S-KANEMATSU-E2-011 | partial | 76頁のうち上記以外は未読。上位10名以外の株主構成は未確認。 |
| R-KANEMATSU-E2-012 | S-KANEMATSU-E2-012 | metadata | 全文検索ではなく書誌検索のヒットで、著者所属が兼松か言及のみかは個別に未確認。 |
| R-KANEMATSU-E2-013 | S-KANEMATSU-E2-013 | metadata | ヒット3件は兼松株式会社との関連を原本で確認していない。 |
| R-KANEMATSU-E2-014 | S-KANEMATSU-E2-014 | metadata | 発言本文は未読。設備・エネルギー政策との関係は未確認。 |
| R-KANEMATSU-E2-015 | S-KANEMATSU-E2-015 | excerpt | 本体の職種別募集要項・資格要件は動的ページで未取得。 |
| R-KANEMATSU-E2-016 | S-KANEMATSU-E2-016 | excerpt | ISO認定一覧の個別会社は未精読。 |
| R-KANEMATSU-E2-017 | S-KANEMATSU-E2-017 | excerpt | ページは動的で抽出が部分的。 |
| R-TRS-E-001 | S-TRS-E-001 | full | 事例の顧客名・実施件数・売上は記載なし。診断機関登録の真正性は事業者登録簿で未照合。 |
| R-TRS-E-002 | S-TRS-E-002 | full | 各案件のEPC・施工者は記載なし。自社営業資料。 |
| R-TRS-E-003 | S-TRS-E-003 | full | 実績件数なし。 |
| R-TRS-E-004 | S-TRS-E-004 | full | 想定値であり実績のモニタリング報告は未取得。 |
| R-TRS-E-005 | S-TRS-E-005 | full | 想定値。登録・クレジット発行の有無は未確認。 |
| R-TRS-E-006 | S-TRS-E-006 | metadata | 検索語依存で網羅性は不明。 |
| R-TRS-E-010 | S-KANEMATSU-E2-002 | excerpt | 社会・ガバナンスデータは読んでいない。削減貢献量の事業別内訳は掲載なし。 |
| R-TRS-E-011 | S-KANEMATSU-E2-003 | excerpt | シナリオ分析の詳細表は読んでいない。 |
| R-TRS-E-012 | S-KANEMATSU-E2-001 | excerpt | 全文ではない。頁番号はpdftotextの頁区切り。 |
| R-TRS-E-013 | S-KANEMATSU-E-002 | excerpt | 遮熱塗料の製品名・売上は記載なし。 |
| R-KANEMATSU-ER-001 | S-KANEMATSU-ER-001 | partial | 財務諸表・ガバナンス・事業概況の大半は精読していない。図表内の画像化文字は抽出できない。削減貢献量の事業別内訳は環境パイル工法以外に数値がない。出資比率・連結区分・性能保証の有無は記載を確認できない。 |
| R-KANEMATSU-ER-002 | S-KANEMATSU-ER-002 | partial | 本文PDF・抄録の詳細は読んでいない。研究費の出所・事業との関係は未確認。 |
| R-KANEMATSU-ER-003 | S-KANEMATSU-ER-003 | metadata | 全文検索ヒットで、著者所属・言及のみの区別は個別に未確認（1件のみ確認）。網羅性は検索語に依存。 |

## 主張（81）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-KANEMATSU-E-001 | fact | 1889-1918 | connections | 兼松は1889年に兼松房治郎が神戸で開いた豪州貿易の商店を前身とし、1918年に株式会社兼松商店として設立された。 | S-KANEMATSU-E-001@p.4 【沿革】(support) | 自社報告書の記述で独立検証なし |
| C-KANEMATSU-E-002 | fact | 1967-1990 | connections | 1967年に江商株式会社と合併し兼松江商株式会社となり、1990年1月に兼松株式会社へ商号を改めた。 | S-KANEMATSU-E-001@p.4 【沿革】(support) | 合併の経緯・事業重複は未確認 |
| C-KANEMATSU-E-003 | fact | 1999 | connections | 1999年5月に『構造改革計画』を発表し『第二の創業』に取り組むと沿革に記載されている。具体的な撤退・売却案件は有報沿革には記載がない。 | S-KANEMATSU-E-001@p.4 【沿革】(support); S-KANEMATSU-E-002@p.4/111 【沿革】(support) | 1990年代の事業境界の変化（電子・食品・鉄鋼等）の内容は未確認。当時の有報・社史が必要 |
| C-KANEMATSU-E-004 | fact | 1968-2023 | connections | 1968年に兼松電子サービス（現・兼松エレクトロニクス）を設立し、同社は1987年に東証二部上場、2023年5月に完全子会社化されて上場廃止となった。 | S-KANEMATSU-E-001@p.4 【沿革】(support) | 子会社上場期間中の少数株主構造の影響は未確認 |
| C-KANEMATSU-E-005 | fact | 2014-2023 | connections | 2014年12月に兼松日産農林（現・兼松サステック）の過半数株式を取得し、2023年6月に完全子会社化した。 | S-KANEMATSU-E-001@p.4 【沿革】(support) | 取得の戦略意図は未確認 |
| C-KANEMATSU-E-006 | fact | FY2024 | connections | 2025年3月31日現在の兼松グループは連結子会社109社・持分法適用会社26社の計135社で、ICTソリューション・電子・デバイス・食料・鉄鋼・素材・プラント・車両・航空を中心とする5報告セグメントに分類されている。 | S-KANEMATSU-E-001@p.5 【事業の内容】(support) |  |
| C-KANEMATSU-E-007 | fact | FY2024 | connections | 2024年4月の組織再編で、ICTソリューションを電子・デバイスから分離し、工作機械・産業機械を車両・航空へ移し、兼松サステックの事業を鉄鋼・素材・プラントの環境関連事業へ区分した。 | S-KANEMATSU-E-001@【経営成績等の状況】セグメント変更の記述(support) | 過去年度との直接比較には再表示が必要 |
| C-KANEMATSU-E-008 | fact | FY2024 | connections | 兼松サステックは地盤調査・改良工事等を営むと関係会社表に記載され、有報は同社を鉄鋼・素材・プラントの『ジオテック』『木材加工』『環境関連ビジネス』の文脈で扱う。建築設備（空調・換気）の記載は確認できない。 | S-KANEMATSU-E-001@【関係会社の状況】、p.5 事業区分(support) | 同社の事業全体は別資料未確認 |
| C-KANEMATSU-E-009 | fact | FY2024 | energy,connections | 鉄鋼・素材・プラントの取扱品目に、太陽光・風力発電設備、バイオマスエネルギー、温室効果ガス排出権、化学プラント、各種ODA案件が含まれる。 | S-KANEMATSU-E-001@p.5 【事業の内容】(support) | 案件規模・設計施工関与の有無は未確認。取扱は商社機能であり施工責任主体とは限らない |
| C-KANEMATSU-E-010 | fact | FY2024 | connections,hvac_air | 電子・デバイスは半導体・液晶製造装置を取り扱い、連結子会社にジェイエムテクノロジー（半導体製造装置エンジニアリング・部品修理販売）とNSテクノロジーズ（ICテストハンドラーの設計・開発・製造）がある。 | S-KANEMATSU-E-001@p.5 【事業の内容】・【関係会社の状況】(support) | クリーンルーム・空調など工場建屋側の設備への関与は記載なし |
| C-KANEMATSU-E-011 | fact | FY2014,FY2024 | people_roles,energy | 2025年3月期の研究開発費は連結で1,232百万円で、ICTソリューションのセキュリティ・マネージドサービス・生成AI等が内容とされ、熱・空調・環境工学系の研究開発は記載されていない。2015年3月期は614百万円で電子・デバイスのシステム・ストレージ開発が中心だった。 | S-KANEMATSU-E-001@p.36 【研究開発活動】(support); S-KANEMATSU-E-002@【研究開発活動】(support) | 研究開発費以外の技術活動（顧客向けエンジニアリング）は別 |
| C-KANEMATSU-E-012 | fact | FY2024 | connections,energy | 2025年3月期に重要な設備投資はなく、提出会社の東京本社は建物及び構築物733百万円・使用権資産2,335百万円（賃借中心）で、土地所有の記載はない。 | S-KANEMATSU-E-001@【設備投資等の概要】【主要な設備の状況】(support) | 賃借ビルの設備（空調等）は貸主責任と推定されるが記載なし |
| C-KANEMATSU-E-013 | fact | FY2024 | thermal,energy | 主要設備には久喜工場（兼松アグリテック・飼肥料製造設備）、小倉油槽所（兼松油槽・オイル/LPGタンク）、給油所、兼松食品の冷蔵倉庫業など、製造・貯蔵設備が一部存在する。 | S-KANEMATSU-E-001@【主要な設備の状況】【関係会社の状況】(support) | 熱源・冷凍設備の仕様、エネルギー使用量は未確認 |
| C-KANEMATSU-E-014 | fact | FY2024 | wlc,energy | 有報は『火力発電や石炭事業をはじめとする環境負荷の高い事業のない事業ポートフォリオ』であり、Scope1,2は事業規模に照らし極めて低く、SBTの追加削減目標設定は現実的でないとの立場を示す。 | S-KANEMATSU-E-001@p.19 【サステナビリティ】気候変動(support) | 自己評価の記述であり、第三者検証は確認していない |
| C-KANEMATSU-E-015 | fact | FY2023 | energy,wlc | 2024年3月期のScope1は8,781t-CO2、Scope2は17,788t-CO2、計26,569t-CO2で、対象会社100社。2025年3月期は算定中（2025年7月完了予定）と記載。 | S-KANEMATSU-E-001@p.19-20 TCFD指標表(support) | 2025年3月期確報は未取得。算定境界・基準は未確認 |
| C-KANEMATSU-E-016 | inference | FY2023 | energy | Scope2がScope1+2の約67%を占め、グループ排出の主因は購入電力（事務所・店舗等）と読み取れる。 | S-KANEMATSU-E-001@p.19-20 TCFD指標表(support) | 電力の用途内訳（空調・照明等）は未確認。店舗174か所のモバイル事業の寄与は未確認 |
| C-KANEMATSU-E-017 | fact | FY2024 | wlc | Scope3は2025年3月期有報時点でカテゴリー1,2,3,6,7,15を部分的に算定し、カテゴリー1は牛肉のみを対象とし、カテゴリー11（販売製品の使用）は対象外と記載されている。 | S-KANEMATSU-E-001@p.19-20 TCFD指標表注記(support) | 鉄鋼等の購入品の埋込炭素は算定対象外とみられるが、確定には開示全文が必要 |
| C-KANEMATSU-E-018 | fact | FY2024-2050 | wlc,energy | CO2削減貢献量を2025年3月期から算定開始し1,151,264t-CO2とし、2030年度1,000,000t、2050年度1,500,000tを目標、Scope1,2は30,000t以下に抑える方針を示す。 | S-KANEMATSU-E-001@p.19-20 目標表(support) | 削減貢献量の算定方法（森林保全・二国間クレジット等）は未確認 |
| C-KANEMATSU-E-019 | fact | FY2024 | people_roles | 2025年3月期の連結従業員は8,644人（電子・デバイス3,769人、ICT1,589人、鉄鋼・素材・プラント1,213人）、提出会社は821人・平均年齢38.2歳・平均勤続12.7年。 | S-KANEMATSU-E-001@【従業員の状況】(support) | 設備・建築系の職種別人数は記載なし |
| C-KANEMATSU-E-020 | fact | FY2024 | people_roles | グループ内の環境関連ビジネス推進のため『GXアクセラレーター』を組織し、各社で高い業界知識を持つ社員で構成すると記載され、役員には鉄鋼・素材・プラント部門長兼GX推進担当がいる。 | S-KANEMATSU-E-001@【人材育成】【役員の状況】(support) | 構成人数・所属・資格要件は未確認 |
| C-KANEMATSU-E-021 | fact | 2025-03-31 | connections | 大株主上位は日本マスタートラスト信託銀行（信託口）17.20%、日本カストディ銀行（信託口）6.81%等で、上位に支配的な親会社は確認できない。 | S-KANEMATSU-E-001@【大株主の状況】(support) | 信託口の実質株主は不明 |
| C-KANEMATSU-E-022 | fact | FY2024 | connections | 2025年3月期の連結収益は1,050,936百万円、親会社所有者帰属当期利益は27,469百万円で、国際会計基準（IFRS）で作成されている。 | S-KANEMATSU-E-001@【主要な経営指標等の推移】(support) |  |
| C-KANEMATSU-E-023 | fact | FY2024 | hvac_air,thermal,wlc | 有報（2025年3月期）の全文grepで、空調、換気、クリーンルーム、ZEB、省エネ、データセンター、LCAの語は0件であった。 | S-KANEMATSU-E-001@全文テキスト検索(support) | 不在は事業が無いことの証明ではない（Missing≠zero） |
| C-KANEMATSU-E-024 | fact | 2025-04 | wlc,connections | 子会社の兼松トレーディングは一般鋼材・建築用資材を販売していたが、2025年4月1日付で全株式が譲渡された。 | S-KANEMATSU-E-001@【関係会社の状況】、p.5 注記(support) | 譲渡先・理由は未確認 |
| C-KANEMATSU-E-025 | fact | FY2014,FY2024 | connections | 2015年3月期には電子・デバイスに太陽電池製造装置、鉄鋼・素材・プラントに電力プロジェクト・製紙機械・光ファイバー敷設、その他に繊維素材・寝装品・住宅関連資材が含まれており、2025年3月期の記載とは構成が異なる。 | S-KANEMATSU-E-002@p.5/111 【事業の内容】(support); S-KANEMATSU-E-001@p.5 【事業の内容】(context) | 1999年以前との比較は未確認。区分見直しと実際の撤退の区別は不明 |
| C-KANEMATSU-E-026 | inference | 2015-2025 | connections | 2015年3月期の上場子会社は兼松エレクトロニクス、兼松日産農林、日本オフィス・システムの3社であり、2025年3月期にはいずれも完全子会社化または非上場化されている。 | S-KANEMATSU-E-002@p.5/111 注記(support); S-KANEMATSU-E-001@p.4 【沿革】(context) | 日本オフィス・システムは2025年期の関係会社表で100%子会社として確認。上場廃止時期は未確認 |
| C-KANEMATSU-E-027 | fact | FY2024 | connections | 兼松エンジニアリング株式会社（EDINET E01721）は兼松株式会社の連結子会社として有報の関係会社表では確認しておらず、検索要約では高知で環境整備機器を製造する別事業者とされる。資本関係は未確認で、名称類似による混同に注意が必要。 | S-KANEMATSU-E-004@検索結果要約のみ(support); S-KANEMATSU-E-001@【関係会社の状況】(context) | 関係会社表の全行確認は未了 |
| C-KANEMATSU-E-028 | fact | 2026-12 | people_roles,connections | 兼松の事業サイトの事業部名には、半導体装置部、エネルギー部、プラント・船舶部、ジオテック/木材・住建/映像ソリューション、GXアクセラレーション、Kanematsu Venturesがあり、建築設備を名称に持つ事業部は確認できない。 | S-KANEMATSU-E-003@事業紹介ページ ナビゲーション(support) | 事業部の業務内容は個別ページ未取得 |
| C-KANEMATSU-E-029 | fact | FY2024 | connections | 電子・デバイス収益は2,713億73百万円、鉄鋼・素材・プラント収益は1,984億8百万円、食料は3,575億36百万円で（2025年3月期）、半導体製造装置事業は市況回復の遅れで苦戦するもM&A効果で堅調と記述されている。 | S-KANEMATSU-E-001@【経営成績等の状況】セグメント別(support) | 半導体製造装置の売上内訳は未確認 |
| C-KANEMATSU-E-030 | interpretation | FY2024 | connections,hvac_air | 【解釈】半導体製造装置の商社取扱は、クリーンルーム・空調・排気などのファブ側設備需要と技術的に隣接するが、記載上は装置・部品の販売・保守が中心で、建屋設備の発注・設計・施工は確認できないため、接続は『潜在』に留まる。 | S-KANEMATSU-E-001@p.5 事業の内容・関係会社(support) | 取引形態・顧客・納入範囲は未確認 |
| C-KANEMATSU-E-031 | interpretation | FY2024 | energy,connections | 【解釈】兼松は商社機能（取引・投資・保有）が中心で、建築設備の発注・施工・運転の責任は主に顧客・賃貸ビル貸主・個別子会社側にあり、グループ全体の設備エネルギー責任は連結Scope2（購入電力）として観測される。 | S-KANEMATSU-E-001@p.19-20、設備の状況(support) | 検証には事業所別エネルギーデータが必要 |
| C-KANEMATSU-E2-001 | fact | 2026-12 | connections | 兼松株式会社の法人番号は7140001005647で、証券コードは8020、東京証券取引所プライム市場に上場している。 | S-KANEMATSU-E2-009@基本情報(support); S-KANEMATSU-E2-010@株式基本情報(support) | 法人番号は国税庁サイトの直接画面ではなくgBizINFO転載で確認。有報本文には証券コードの記載をgrepで見つけられなかった。 |
| C-KANEMATSU-E2-002 | fact | FY2025 | energy,wlc | 2026年3月期の兼松グループのScope1は8,766t-CO2、Scope2は18,151t-CO2、計26,917t-CO2で、KPMGあずさサステナビリティによる限定的保証の対象に含まれる。 | S-KANEMATSU-E2-002@環境データ Scope1,2表(support) | 保証対象の範囲（Scope1,2のどこまでか）の詳細は保証報告書未取得。 |
| C-KANEMATSU-E2-003 | fact | FY2021-FY2025 | energy | Scope2はScope1+2の約67%（18,151/26,917）で、2022〜2026年3月期の5年間、Scope1+2は26,569〜29,497t-CO2の範囲で推移した。 | S-KANEMATSU-E2-002@環境データ表(support) | 算出は本記録による割算。 |
| C-KANEMATSU-E2-004 | fact | FY2025 | energy | 兼松グループの電力使用量は2026年3月期に43,397MWh、エネルギー使用量は520,286GJで、うち再生可能エネルギー由来電力は6,488MWhであり、連結子会社が電力の約98%を占める。 | S-KANEMATSU-E2-002@電力・エネルギー使用量表(support) | 電力の用途別内訳（空調・照明等）は未開示。 |
| C-KANEMATSU-E2-005 | fact | FY2025 | wlc | Scope3は2026年3月期に算定され、カテゴリー1,2,3,4,5,6,7,14,15が掲載されている一方、カテゴリー11（販売した製品の使用）の行は存在せず、合計は6,062,559t-CO2でカテゴリー1が5,684,337t-CO2を占める。 | S-KANEMATSU-E2-002@Scope3表(support); S-KANEMATSU-E2-003@TCFD指標表(support) | カテゴリー11の不在は『算定対象外』の明記ではなく表に行が無いことの観察。カテゴリー1は2025年3月期から食料セグメントの購入全体に範囲拡大され、期間間の比較は不連続。 |
| C-KANEMATSU-E2-006 | fact | FY2024 | energy,wlc | 【矛盾・更新】既存パックは『2025年3月期Scope1,2は算定中』としていたが、2025年3月期の確報はScope1が8,398t-CO2、Scope2が18,530t-CO2（計26,928t-CO2、対象106社）であり、削減貢献量は1,151,264t-CO2であった。 | S-KANEMATSU-E2-002@環境データ表(support); S-KANEMATSU-E-001@p.19-20 TCFD指標表(contradict) | 矛盾は時点差による。 |
| C-KANEMATSU-E2-007 | fact | FY2025 | connections,people_roles | 2026年3月期の連結収益は1兆676億65百万円、営業活動に係る利益は486億63百万円、親会社の所有者に帰属する当期利益は325億23百万円で、連結従業員は8,604名（提出会社861名）である。 | S-KANEMATSU-E2-004@会社概要(support); S-KANEMATSU-E2-001@【従業員の状況】(support) |  |
| C-KANEMATSU-E2-008 | fact | FY2025 | people_roles,energy | 2026年3月期の研究開発費は連結で1,145百万円で、内容はICTソリューションのセキュリティ・マネージドサービス・生成AI・データ活用のサービス開発であり、熱・空調・環境工学系の記載はない。 | S-KANEMATSU-E2-001@【研究開発活動】(support) | R&D以外の技術活動は含まない。 |
| C-KANEMATSU-E2-009 | fact | FY2025 | people_roles | 2026年3月期の連結セグメント別従業員は、電子・デバイス3,857名、ICT1,652名、鉄鋼・素材・プラント982名、車両・航空771名、食料809名で、建築設備系の職種別人数は開示されていない。 | S-KANEMATSU-E2-001@【従業員の状況】(1)(support) |  |
| C-KANEMATSU-E2-010 | fact | FY2025 | connections,energy | 2026年3月期に重要な設備投資はなく、提出会社の東京本社は建物及び構築物406百万円、使用権資産7,696百万円（従業員718名）で、土地の所有はなく賃借中心である。 | S-KANEMATSU-E2-001@【設備投資等の概要】【主要な設備の状況】(support) | 賃借ビルの設備責任は貸主側と推定されるが記載はない。 |
| C-KANEMATSU-E2-011 | fact | FY2025 | hvac_air,energy,wlc | 2026年3月期有報の全文テキスト検索で、空調、換気、クリーンルーム、ZEB、省エネ、データセンター、LCA、建築設備の語は0件であった。 | S-KANEMATSU-E2-001@全文テキスト検索(support) | 不在は事業が無いことの証明ではない。画像化文字は検索できない。 |
| C-KANEMATSU-E2-012 | fact | 2026-03-31 | connections,hvac_air | 【既存主張への補足】兼松サステックは建設業許可（特定）で建築工事業・土木工事業・とび・土工・屋根・塗装・内装仕上・水道施設工事業、一般で電気工事業・電気通信工事業を持ち、一級建築士事務所登録（千葉県知事）があり、従業員は単体240名（連結307名）、資本金33億2,560万円、兼松株式会社が100%株主である。 | S-KANEMATSU-E2-006@会社概要(support); S-KANEMATSU-E-001@【関係会社の状況】(context) | 許可業種に管工事業（空調衛生）は含まれていない（記載の範囲）。実際の工事実績は未確認。 |
| C-KANEMATSU-E2-013 | fact | 2026-12 | connections,hvac_air | 兼松サステックの3事業は地盤調査・地盤改良、木材保存処理（防腐・防蟻）と非住宅木造建築の利用促進・設計支援、映像監視機器の販売・設置であり、空調・換気設備を扱う事業部は存在しない。 | S-KANEMATSU-E2-008@事業案内(support); S-KANEMATSU-E2-007@事業案内(support) | 事業部下の個別ページは未精読。 |
| C-KANEMATSU-E2-014 | fact | 2026-11 | connections | 兼松サステックは2026年11月2日に乾式保存処理材の新保証制度『ウッドガードプラス』の提供開始を発表しており、木材利用促進が同社の現在の新規事業発信の中心の一つである。 | S-KANEMATSU-E2-008@News & Topics(support) | 制度内容は未読。 |
| C-KANEMATSU-E2-015 | fact | 2026-12 | energy,connections | 兼松のGXアクセラレーションの取扱ソリューションには『工場の低炭素化支援（省エネ診断から設備導入まで補助金を活用して一括支援）』、デマンドレスポンス（AIを用いた設備の稼働調整）、コーポレートPPA、EV充電管理、JCM海外設備補助事業が含まれ、事業の対象業種に建設業が挙げられている。 | S-KANEMATSU-E2-005@主なGXソリューション(support) | 提案メニューの列挙であり、受注実績・件数・金額は確認できない。建築設備（空調・熱源）を名指すメニューはない。 |
| C-KANEMATSU-E2-016 | inference | 2026-04 | connections,hvac_air | 【既存主張との整合】2026年3月期の主なグループ会社一覧（2026-04-01現在）に、建築設備の設計・施工・保守を主とする会社は見当たらず、関連しうるのは兼松サステック、相生設計（プラント設備の設計・製造・施工）、埼玉八栄工業（鉄構製品・産業機械、土木建築工事の請負）、KGKエンジニアリング（機械据付・保守）である。 | S-KANEMATSU-E2-004@主なグループ会社 p.16-17(support) | 抽出時に列が混在し事業説明の割り当ては一部推定。各社の実際の事業範囲は未確認。 |
| C-KANEMATSU-E2-017 | fact | FY2025 | connections,thermal,energy | 鉄鋼・素材・プラントのプラント取扱に『ユーティリティー設備、プロセス機器、インフラ設備、環境関連設備』が含まれ、電力プロジェクトには『設計、エンジニアリング、据付を含む』と注記されるが、建築設備（ビル空調・熱源）の記載はない。 | S-KANEMATSU-E2-004@鉄鋼・素材・プラント p.13(support) | 取引形態は商社機能かエンジニアリング受託か不明。 |
| C-KANEMATSU-E2-018 | fact | FY2025 | connections | 兼松エンジニアリング株式会社（EDINET E01721、高知県、環境整備機器・特装車両の製造販売）は、有報の関係会社の状況が『該当事項はありません』、親会社等はなく、大株主上位10名に兼松株式会社は含まれず、兼松株式会社の2026年3月期有報にも同社の名称は現れない（grep 0件）ため、兼松株式会社グループの会社とは確認できない別個の上場企業である。 | S-KANEMATSU-E2-011@【関係会社の状況】【大株主の状況】【親会社等の情報】(support); S-KANEMATSU-E2-001@全文grep(support) | 資本関係が皆無であることの証明ではなく、有報の記載範囲での確認。商号の由来（兼松との歴史的関係）は未確認。 |
| C-KANEMATSU-E2-019 | fact | 検索2026-12-06 | hvac_air,connections | J-STAGEの書誌検索『兼松株式会社』33件のジャーナルコードにSHASE（空気調和・衛生工学会）・AIJ（日本建築学会）系の誌名はなく、建築設備・熱工学に関する兼松株式会社発の論文は確認できなかった。 | S-KANEMATSU-E2-012@検索結果一覧(support) | 本文検索や著者所属検索ではなく、ヒットの主題確認も抽出一覧に限る。 |
| C-KANEMATSU-E2-020 | fact | 検索2026-12-06 | hvac_air | CiNii Researchで『兼松 空調』に3件ヒットしたが、いずれも病院新築の設備竣工紹介や潜熱蓄熱材の研究であり、兼松株式会社の技術発表であることは確認できていない。『兼松株式会社 省エネルギー』『兼松 ZEB』は0件であった。 | S-KANEMATSU-E2-013@検索結果(support) | ヒット3件の関連性は未確認で、兼松の寄与とは断定できない。 |
| C-KANEMATSU-E2-021 | fact | 2026-12 | connections,hvac_air | 兼松株式会社の特許は、gBizINFO上で特許12件・意匠0件・商標37件と表示されるが、名称・分類は未確認で、空調・熱・エネルギー関連かどうかは判断できない。 | S-KANEMATSU-E2-009@特許情報件数(support) | 個別明細未取得。子会社の特許は含まれない。 |
| C-KANEMATSU-E2-022 | fact | 1966-2007 | connections | 国会会議録で『兼松株式会社』を含む発言は11件で、1966年〜2007年の逓信・農林水産・法務委員会等であり、建築設備・省エネ政策の文脈では確認していない。 | S-KANEMATSU-E2-014@検索結果一覧(support) | 本文未読。 |
| C-KANEMATSU-E2-023 | fact | 2025-06 | energy,people_roles | 兼松のISO14001認証取得率は国内連結子会社を含め50社中11社（22%、2025年6月現在）で、環境管理はオフィス設備・営業活動の環境配慮を主眼とした記述である。 | S-KANEMATSU-E2-016@ISO14001取得率(support) | 認証対象の事業所・業務範囲は未確認。 |
| C-KANEMATSU-E2-024 | interpretation | FY2025 | connections | 【矛盾・更新】既存パック（C-KANEMATSU-E-027）は兼松エンジニアリングとの資本関係を『未確認』としていたが、同社有報の記載（関係会社なし・親会社等なし・大株主に兼松株式会社なし）により、グループ会社ではないとみなせる。 | S-KANEMATSU-E2-011@【関係会社の状況】【親会社等の情報】(support); S-KANEMATSU-E-004@検索要約(context) | グループ外の確認であり、過去の資本関係は未検証。 |
| C-KANEMATSU-E2-025 | interpretation | 2026-12 | connections,hvac_air,energy | 【解釈】新規収集後も、兼松は建築設備（空調・換気・熱源）の設計・施工・運転を事業とせず、設備に関するエネルギー責任は連結Scope2（購入電力、グループ計18,151t-CO2）として観測され、建築・設備側との接点は子会社の建設業許可（建築工事業・電気工事業）、地盤・木造建築支援、GXの省エネ診断提案に限られる、という『潜在』との評価が維持される。 | S-KANEMATSU-E2-002@Scope1,2表(support); S-KANEMATSU-E2-006@会社概要(context); S-KANEMATSU-E2-005@主なGXソリューション(context) | 不在証拠中心であり、取引先案件の内部は未確認。 |
| C-TRS-E-001 | fact | FY2021-FY2025 | energy | 兼松グループのScope1+2はFY2021〜FY2025に29,497→28,321→26,569→26,928→26,917t-CO2（対象95→103社）、電力使用量は41,031→42,556→42,843→43,818→43,397MWh、エネルギー使用量は518,079→525,789→527,464→478,495→520,286GJで推移した。 | S-KANEMATSU-E2-002@CO2排出量(Scope1,2)表・電力使用量表・エネルギー使用量表(support); S-KANEMATSU-E2-003@TCFD b) 表（対象会社数）(support) | FY2024のエネルギー値のみ不連続（電力は増加）。原因は未開示。 |
| C-TRS-E-002 | fact | FY2021-FY2025 | finance | 兼松の連結収益はFY2021〜FY2025に767,963→911,408→985,993→1,050,936→1,067,665百万円（+39.0%）、連結従業員は7,446→7,866→8,353→8,644→8,604人（+15.6%）である。 | S-KANEMATSU-E2-001@p.1 主要な経営指標等の推移(support) | IFRS。2026-01-01の株式分割は収益・従業員に影響しない。 |
| C-TRS-E-003 | estimate | FY2021-FY2025 | energy,model | 【推計・RUN-TRS-E-01】FY2021→FY2025で兼松の電力使用量の収益弾性は0.17、総エネルギーは0.01で、物理エネルギー需要は事業規模にほぼ非感応である。Scope2比率は5年すべてで66.4〜68.8%、Scope2/電力は0.481→0.418t/MWhへ低下した。 | S-KANEMATSU-E2-002@電力・エネルギー・Scope1,2表（RUN-TRS-E-01の入力）(support); S-KANEMATSU-E2-001@p.1 主要な経営指標等の推移(support) | 5年・単一企業の記述統計。対象会社数・排出係数制度・譲渡が交絡し、因果ではない。 |
| C-TRS-E-004 | fact | FY2021-FY2025 | energy,regime_change | 兼松のScope2算定は国内電力について、2023年度以前は環境省『調整後排出係数』、2024年度以降は『基礎排出係数（非化石電源調整済）』を使用しており、期間内に算定方法の制度的変更がある。 | S-KANEMATSU-E2-002@Scope1,2 算定方法・排出係数注記(support) | 変更による影響額は未開示。 |
| C-TRS-E-005 | fact | FY2025時点（2026-08-24更新頁） | policy | 兼松は、投資・重要契約・資産取得時に環境負荷の高い事業を回避するガバナンスを置き、SBTに基づく追加削減目標は現実的でないとする一方、Scope1,2を『再生可能エネルギーへの転換で』グループ会社数が増えても30,000t以下に抑制する上限型目標と、森林保全（REDD+等）・二国間クレジット・再エネ関連事業による削減貢献量目標を掲げる。設備効率改善の目標・KPIは示されていない。 | S-KANEMATSU-E2-003@方針・基本的な考え方、Scope1,2および3に関する目標(support); S-KANEMATSU-E-001@p.19-20 気候変動(support) | 自社記述であり、運用実態（設備更新の意思決定）は未確認。 |
| C-TRS-E-006 | fact | FY2024-FY2025 | avoided_emissions | 兼松の削減貢献量はFY2025実績1,303,096tで同年目標800,000tを63%上回り、FY2024実績1,151,264tも既に2030年目標1,000,000tを超えていたが、2030年目標（1,000,000t）・2050年目標（1,500,000t）はFY2024有報時点から引き上げられていない。 | S-KANEMATSU-E2-003@TCFD c) 目標表(support); S-KANEMATSU-E2-002@CO2削減貢献量目標表(support); S-KANEMATSU-E-001@p.19-20 目標表(support) | 削減貢献量の算定方法・事業別内訳は非開示。目標の据え置き理由は不明（実績の年変動を見込んだ可能性）。 |
| C-TRS-E-007 | fact | FY2021-FY2025 | wlc,scope3 | 兼松のScope3カテゴリー1の算定範囲は、FY2023まで兼松単体の牛肉のみ、FY2024は兼松の食料セグメント、FY2025は兼松グループ全体へ拡大し、値は980,261/773,773/740,394/4,008,365/5,684,337t（FY2021〜FY2025）。FY2025からカテゴリー4（297,306t）・5・14も追加された。 | S-KANEMATSU-E2-002@Scope3表と算定方法(support); S-KANEMATSU-E2-003@TCFD注2(support); S-KANEMATSU-E-001@p.19-20 指標表注記（FY2024時点の範囲）(context) | カテゴリー1のセグメント・品目別内訳（鋼材の寄与）は非開示。 |
| C-TRS-E-008 | fact | FY2025 | wlc,materials | FY2025有報の事業の内容で、鉄鋼・素材・プラントは『各種鋼板、条鋼・線材、鋼管、ステンレス製品、一般鋼材』『ジオテック、木材加工』を引き続き取り扱う。『建築用資材』の語は、2025-04-01に阪和興業へ譲渡された兼松トレーディング（現HKGトレーディング）の記述にのみ残る。 | S-KANEMATSU-E2-001@p.5 事業の内容、p.154 注記37(support) | 鋼材の用途別（建築向け）比率は非開示。 |
| C-TRS-E-009 | fact | 2025前後 | thermal,energy,people_roles | 兼松ペトロの低炭素化推進室は、環境省『CO2削減計画策定支援事業』と経産省『中小企業等に向けた省エネルギー診断拡充事業』の診断機関として、エネルギー計測・省エネ診断・計画策定支援を提供し、事例としてコンプレッサのエア漏れ改善、蒸気配管の保温、廃蒸気の熱回収（削減蒸気475t/年、71.97tCO2/年）、ポンプのインバータ制御を示している。 | S-TRS-E-001@全1頁(support) | 診断件数・売上・資格者数は不明。資料日付未記載。施工は含むか不明（『製品の供給』の記載のみ）。 |
| C-TRS-E-010 | fact | 2016-2025 | hvac,thermal,energy | GEC（環境省JCM設備補助事業の執行団体）の事例頁で、兼松株式会社はタイの新設産業用冷蔵倉庫へのNH3/CO2間接冷却システム導入（2016年採択、フロン比約20%省エネ、想定293tCO2/年）の代表事業者、兼松KGKはタイ食品工場の0.8MW太陽光＋高効率冷凍機（2018年採択、想定500tCO2/年のうち冷凍機132t、TH022登録）の代表事業者であり、両案件の方法論TH_AM011（自然冷媒を用いた冷蔵倉庫用高効率冷凍機）の提案者はKANEMATSU CORPORATIONと記載されている。 | S-TRS-E-005@代表事業者・概要・JCM方法論(support); S-TRS-E-004@代表事業者・概要・JCM方法論・登録(support); S-TRS-E-002@案件一覧(support) | 想定値。冷凍機の設計・施工者は記載なし。兼松の役割は申請・取りまとめ・MRVと推定（S-TRS-E-002）。 |
| C-TRS-E-011 | fact | 平成26年度〜令和5年度 | energy,value_chain | 兼松はJCM設備補助事業で、公募・交付申請書類作成、関係機関との渉外、設備建設期の月次報告・確定検査対応、完工後から法定耐用年数満期までの年次削減量報告、JCMクレジット発行申請を一括して担うと説明し、案件にはベトナムの49MW・57MW太陽光、16MW小水力、タイ35MW太陽光・蓄電池、サウジ塩素電解槽、インドネシア製紙工場の古紙処理、インドネシアREDD+等が含まれる。 | S-TRS-E-002@全1頁(support) | EPC・機器メーカー・施工者の分担は記載なし。 |
| C-TRS-E-012 | estimate | FY2025 | avoided_emissions,model | 【推計・RUN-TRS-E-01】JCMの冷凍・冷却設備効率2案件の想定削減量合計425tCO2/年は、FY2025削減貢献量1,303,096tの0.033%にすぎず、設備効率改善は削減貢献量の主要要素ではないと推定される。 | S-TRS-E-005@想定GHG排出削減量(support); S-TRS-E-004@想定GHG排出削減量(support); S-KANEMATSU-E2-002@CO2削減貢献量目標表(support) | 削減貢献量の内訳は非開示で、JCM案件が算定に含まれるかも不明。GX経由の省エネ診断・設備導入支援の削減量は未把握。 |
| C-TRS-E-013 | fact | 2025前後 | energy,control | 兼松のGXアクセラレーターはGridBeyondと連携し、契約電力1,000kW以上の法人のコジェネ、冷凍・冷蔵庫、工業炉、蓄電池等の稼働調整によるデマンドレスポンスを成功報酬型で提供すると説明している。 | S-TRS-E-003@全1頁(support) | 実績件数なし。 |
| C-TRS-E-014 | fact | FY2014 | thermal,history | FY2014（2015年3月期）有報では、その他セグメントに住宅関連資材、鉄鋼・素材・プラントに『遮熱塗料など環境関連素材・新技術の開発』が記載され、兼松新東亜食品が冷蔵庫事業を営んでいた。熱環境・建材への接点は2015年時点にも存在した。 | S-KANEMATSU-E-002@p.5 事業の内容、p.6 関係会社、p.85 セグメント事業内容(support) | 遮熱塗料の製品・規模・継続性は不明。 |
| C-TRS-E-015 | fact | FY2025時点 | energy,regulation | 兼松は省エネ法・温対法に基づき年1回、エネルギー使用量、省エネルギー目標の達成状況、温室効果ガス排出量を行政へ報告していると記載しており、設備エネルギー管理の法定報告義務の対象である。 | S-KANEMATSU-E2-003@気候変動関連の法令への取組み(support) | 報告内容（特定事業者番号・原単位改善率）は非公開で未確認。 |
| C-KANEMATSU-ER-001 | fact | FY2021-FY2050（2026年8〜9月公表） | energy,wlc,policy | 統合報告書2026は、気候目標をScope1,2計『30,000t以下』（2026年3月期・2031年3月期・2051年3月期の各対象年度）とCO2削減貢献量 800,000t（FY2025）・1,000,000t（FY2030）・1,500,000t（FY2050）として掲げ、実績表ではScope1,2の対象会社数を95（2022年3月期）・97（2023年3月期）・100（2024年3月期）・106（2025年3月期）・103社（2026年3月期）、削減貢献量を1,151,264t（2025年3月期）・1,303,096t（2026年3月期）と示す。同期のサステナビリティ推進委員会の議題に | S-KANEMATSU-ER-001@PDF p.70（誌面68）気候変動に関する指標と目標・実績表・主な議題(support); S-KANEMATSU-E2-003@TCFD c) 目標表(context) | 『再設定』の内容（新目標）は誌面に現れていない。対象会社数の増減理由は未記載。 |
| C-KANEMATSU-ER-002 | fact | FY2025（2026年3月期）、累計 | wlc,materials,avoided_emissions | 統合報告書2026のマテリアリティ取組み事例（2026年3月期）で、兼松サステックの『環境パイル工法』（木杭による地盤補強）は施工棟数4,746棟（累計57,424棟）、材積23,190㎥（累計294,421㎥）、CO2削減貢献量13,349t-CO2（累計169,486t-CO2）と記載されている。 | S-KANEMATSU-ER-001@PDF p.72（誌面70）マテリアリティ一覧・主な取組み事例（鉄鋼・素材・プラント）(support) | 削減貢献量の算定方法（炭素貯蔵か代替材との比較か、基準シナリオ）は未記載。累計の起点年は不明。 |
| C-KANEMATSU-ER-003 | estimate | FY2025 | avoided_emissions,wlc,model | 【推計】環境パイル工法の削減貢献量13,349tは、2026年3月期の削減貢献量1,303,096tの1.02%、同期Scope1+2（26,917t）の約0.50倍に当たる。これは建物基礎の材料（木材）による炭素貯蔵・材料代替系の項目で設備効率改善ではない。開示された内訳で設備効率改善と同定できるのは、JCM冷凍・冷却2案件の想定425t/年（0.033%）のみで、内訳の残り約99%は事業別数値が開示されていない。 | S-KANEMATSU-ER-001@PDF p.72（誌面70）環境パイル工法の数値(support); S-KANEMATSU-E2-002@CO2削減貢献量・Scope1,2表(support); S-TRS-E-005@想定GHG排出削減量(context) | 本記録による割算。削減貢献量に含まれる案件の範囲は非開示で、JCM案件が算入されているかも不明。 |
| C-KANEMATSU-ER-004 | fact | 2026年3月期〜2027年3月期 | people_roles,organization,energy | 統合報告書2026のGX推進体制は、取締役会・経営会議の下にGX推進委員会（委員長＝上席執行役員、委員＝執行役員〔営業部門長または職能担当役員〕、専門委員＝本社営業部長・統括室長・室員、関係会社取締役・部長）を置き、事務局を鉄鋼・素材・プラント統括室GXビジネス推進課、実働組織としてGXアクセラレーター（独自ビジネス組成〔イノベーション〕と社内のGX取組み推進〔インキュベーション〕）を置く。2027年3月期の委員長は食糧部門出身で、『農業・食品・畜産GX』（カーボンインセット）を大きな柱と位置づける。 | S-KANEMATSU-ER-001@PDF p.67-68（誌面65-66）GX推進委員会委員長メッセージ・GX推進体制図(support) | 各組織の人数・技術資格・設備系職種の有無は記載なし。体制図の抽出で一部レイアウトが崩れており、委員構成の読み取りに推定を含む。 |
| C-KANEMATSU-ER-005 | fact | 2025-09〜2026-03 | energy,connections,assets | 統合報告書2026によれば、兼松は2025年9月にインドネシアの再生可能エネルギー企業PT Alam Energy Indonesiaへ出資し（同社と傘下企業は同国で屋根置き太陽光のレンタル事業を営む）、グループのPT Kanemory Food Serviceが太陽光発電設備637kWpを導入して消費電力の約15%を再生可能エネルギーに切り替え、GX推進の覚書を結んだ現地食品製造企業の2工場に計2,232kWpの太陽光設備が導入された。また出光興産・兼松油槽と共同で、兼松油槽所有の小倉油槽所タンクでFAMEと重油を混合し、2025年10月〜2026年3月に外航船向けバイオ混合燃料約6,500 | S-KANEMATSU-ER-001@PDF p.68（誌面66）取組み状況、p.72（誌面70）取組み事例(support) | 出資比率・連結区分、太陽光設備の所有・施工・保守の主体、性能保証の有無は記載を確認できない。 |
| C-KANEMATSU-ER-006 | fact | 2026（統合報告書2026） | hvac_air,thermal,wlc | 統合報告書2026（89頁）のテキスト走査で、空調・換気・ZEB・クリーンルーム・LCA・低炭素化・デマンドレスポンスの語は0件で、『省エネ』は電子・デバイス部門の『省エネ型化合物半導体』（PDF p.77）、『データセンター』は電子・デバイス製品の需要要因（PDF p.20-21・77）としてのみ現れる。 | S-KANEMATSU-ER-001@全頁テキスト走査、PDF p.77(support) | 不在は事業がないことの証明ではない（欠測≠ゼロ）。 |
| C-KANEMATSU-ER-007 | fact | 2025 | people_roles,knowledge,wlc | 土木学会論文集（2025年）掲載の木杭と地盤の水分変化・引抜抵抗に関する論文は、著者のうち2名の所属が兼松サステック株式会社 木材・住建事業部開発部で、森林総合研究所・高知大学との共著である。J-STAGEの書誌検索では兼松サステック34件・旧社名の兼松日産農林56件がヒットし、誌名は『木材保存』『土木学会論文集』『地盤工学研究発表会 発表講演集』等で、空気調和・衛生工学会系の誌名は含まれない。 | S-KANEMATSU-ER-002@論文頁 著者情報（所属）(support); S-KANEMATSU-ER-003@検索結果一覧(context) | 所属を確認したのは1件のみで、ヒット件数は全文検索の索引値（未確認扱い）。 |
| C-KANEMATSU-ER-008 | interpretation | 2003-2026 | knowledge,people_roles,hvac_air | 【解釈】兼松グループの技術知識は、資本保有・取引を担う本体名義（J-STAGEでSHASE・AIJ系の誌名なし）ではなく、施工・製造を担う子会社（兼松サステック／旧兼松日産農林の木材保存・地盤工学）の名義に現れる。ただしグループのどの法人にも空調・換気・熱源の技術発表は確認できず、知識所在の構造は『空調知識が子会社にある』のではなく『空調知識がグループに存在しない』形で現れる。 | S-KANEMATSU-ER-002@著者情報（所属）(support); S-KANEMATSU-ER-003@検索結果一覧(context); S-KANEMATSU-E2-012@検索結果一覧（兼松株式会社）(context) | 論文件数は粗い代理で、社内技術報告・特許明細は未確認。 |
| C-KANEMATSU-ER-009 | estimate | FY2021-FY2025 | energy,model | 【推計】Scope1,2算定の対象会社数（95→97→100→106→103社）で割ると、電力使用量は1社当たり431.9→438.7→428.4→413.4→421.3MWhで、FY2021→FY2025の電力増加（+5.8%）は対象会社数の増加（+8.4%）を下回り、1社当たりでは−2.4%である（同期の収益は+39.0%）。総エネルギーが落ち込んだFY2024（478,495GJ）は対象会社数が最大（106社）の年で、算定対象の減少では説明できない。 | S-KANEMATSU-ER-001@PDF p.70（誌面68）実績表 対象会社数(support); S-KANEMATSU-E2-002@電力使用量表・エネルギー使用量表(support) | 本記録による割算（raw作業ディレクトリのcalc.pyで再現可能）。対象会社の構成（業種・規模）の変化は不明で、1社当たり値は代理にすぎない。 |
| C-KANEMATSU-ER-010 | estimate | FY2022-FY2023 | energy,model,regime_change | 【推計】FY2022→FY2023のScope1+2減少（28,321→26,569t、−6.2%）は、Scope1が−726t（−7.6%）、Scope2が−1,026tで、Scope2のうち電力量要因は+127t、原単位（Scope2/電力 0.442→0.415t/MWh）要因が−1,153tである。同年度の対象会社数は+3社（97→100）で排出を増やす方向であり、読んだ資料の範囲では同年度の資産売却・算定定義変更・再エネ調達切替の開示は見当たらない（算定係数の制度変更はFY2024から）。 | S-KANEMATSU-E2-002@Scope1,2表・電力使用量表・排出係数注記(support); S-KANEMATSU-ER-001@PDF p.70（誌面68）実績表 対象会社数(support) | 小売電気事業者別の調整後排出係数の年次更新（外生）が原単位要因の主因と推定されるが、事業者別係数・再エネ契約の年次内訳は非開示で確定できない。Scope1減少の内訳も非開示。 |

## 数値（80）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-025 | share_price_first_available_monthly_close | 2001-01-31 | 392.5 | JPY | listed share (ticker 8020.T) | S-CORE-007@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-026 | share_price_latest_monthly_close | 2026-12-04 | 2639.0 | JPY | listed share (ticker 8020.T) | S-CORE-007@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-027 | share_price_max_drawdown_monthly | 2001-05-31→2009-10-31 | -0.8507 | ratio | listed share (ticker 8020.T) | S-CORE-007@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-028 | share_price_cagr_ex_dividend | 2001-01-31〜2026-12-04 | 0.0765 | ratio/yr | listed share (ticker 8020.T) | S-CORE-007@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-KANEMATSU-E-001 | revenue | FY2024 (2024-04-01〜2025-03-31) | 1050936 | 百万円 | 連結 | S-KANEMATSU-E-001@主要な経営指標等の推移 | IFRS、原値、名目 |
| M-KANEMATSU-E-002 | profit_attributable_to_owners | FY2024 (2024-04-01〜2025-03-31) | 27469 | 百万円 | 連結 | S-KANEMATSU-E-001@主要な経営指標等の推移 | IFRS、原値 |
| M-KANEMATSU-E-003 | total_assets | FY2024 (2024-04-01〜2025-03-31) | 689337 | 百万円 | 連結 | S-KANEMATSU-E-001@主要な経営指標等の推移 | IFRS、原値 |
| M-KANEMATSU-E-004 | employees_consolidated | FY2024 (2024-04-01〜2025-03-31) | 8644 | 人 | 連結 | S-KANEMATSU-E-001@【従業員の状況】 | 2025-03-31時点、臨時除く |
| M-KANEMATSU-E-005 | employees_parent | FY2024 (2024-04-01〜2025-03-31) | 821 | 人 | 単体 | S-KANEMATSU-E-001@【従業員の状況】 | 2025-03-31時点 |
| M-KANEMATSU-E-006 | parent_avg_age | FY2024 (2024-04-01〜2025-03-31) | 38.2 | 歳 | 単体 | S-KANEMATSU-E-001@【従業員の状況】 |  |
| M-KANEMATSU-E-007 | parent_avg_tenure | FY2024 (2024-04-01〜2025-03-31) | 12.7 | 年 | 単体 | S-KANEMATSU-E-001@【従業員の状況】 |  |
| M-KANEMATSU-E-008 | rd_expense | FY2024 (2024-04-01〜2025-03-31) | 1232 | 百万円 | 連結 | S-KANEMATSU-E-001@p.36 【研究開発活動】 | IFRS |
| M-KANEMATSU-E-009 | rd_expense | FY2014 (2014-04-01〜2015-03-31) | 614 | 百万円 | 連結 | S-KANEMATSU-E-002@【研究開発活動】 | 旧基準（日本基準と推定、未確認） |
| M-KANEMATSU-E-010 | scope1_emissions | FY2023 (2023-04-01〜2024-03-31) | 8781 | t-CO2e | グループ（対象100社） | S-KANEMATSU-E-001@p.19-20 TCFD指標表 | 自社算定、基準未確認 |
| M-KANEMATSU-E-011 | scope2_emissions | FY2023 (2023-04-01〜2024-03-31) | 17788 | t-CO2e | グループ（対象100社） | S-KANEMATSU-E-001@p.19-20 TCFD指標表 | 自社算定、ロケーション/マーケット基準は未確認 |
| M-KANEMATSU-E-012 | avoided_emissions_contribution | FY2024 (2024-04-01〜2025-03-31) | 1151264 | t-CO2e | グループ | S-KANEMATSU-E-001@p.19-20 TCFD指標表 | 削減貢献量、Scope排出量とは別概念 |
| M-KANEMATSU-E-013 | segment_revenue_electronics_devices | FY2024 (2024-04-01〜2025-03-31) | 271373 | 百万円 | セグメント:電子・デバイス | S-KANEMATSU-E-001@経営成績等セグメント別 | IFRS |
| M-KANEMATSU-E-014 | segment_revenue_steel_materials_plant | FY2024 (2024-04-01〜2025-03-31) | 198408 | 百万円 | セグメント:鉄鋼・素材・プラント | S-KANEMATSU-E-001@経営成績等セグメント別 | IFRS |
| M-KANEMATSU-E-015 | consolidated_subsidiaries_count | FY2024 (2024-04-01〜2025-03-31) | 109 | 社 | 連結 | S-KANEMATSU-E-001@p.5 【事業の内容】 | 2025-03-31時点 |
| M-KANEMATSU-E2-001 | scope1_emissions | FY2021 (2021-04-01〜2022-03-31) | 9772 | t-CO2e | 当社グループ | S-KANEMATSU-E2-002@環境データ Scope1表 | 自社算定、基準は環境省排出係数等 |
| M-KANEMATSU-E2-002 | scope2_emissions | FY2021 (2021-04-01〜2022-03-31) | 19725 | t-CO2e | 当社グループ | S-KANEMATSU-E2-002@環境データ Scope2表 | 自社算定、基準は環境省排出係数等 |
| M-KANEMATSU-E2-003 | scope1_emissions | FY2022 (2022-04-01〜2023-03-31) | 9507 | t-CO2e | 当社グループ | S-KANEMATSU-E2-002@環境データ Scope1表 | 自社算定、基準は環境省排出係数等 |
| M-KANEMATSU-E2-004 | scope2_emissions | FY2022 (2022-04-01〜2023-03-31) | 18814 | t-CO2e | 当社グループ | S-KANEMATSU-E2-002@環境データ Scope2表 | 自社算定、基準は環境省排出係数等 |
| M-KANEMATSU-E2-005 | scope1_emissions | FY2024 (2024-04-01〜2025-03-31) | 8398 | t-CO2e | 当社グループ | S-KANEMATSU-E2-002@環境データ Scope1表 | 自社算定、基準は環境省排出係数等 |
| M-KANEMATSU-E2-006 | scope2_emissions | FY2024 (2024-04-01〜2025-03-31) | 18530 | t-CO2e | 当社グループ | S-KANEMATSU-E2-002@環境データ Scope2表 | 自社算定、基準は環境省排出係数等 |
| M-KANEMATSU-E2-007 | scope1_emissions | FY2025 (2025-04-01〜2026-03-31) | 8766 | t-CO2e | 当社グループ | S-KANEMATSU-E2-002@環境データ Scope1表 | 自社算定、基準は環境省排出係数等、KPMG限定的保証 |
| M-KANEMATSU-E2-008 | scope2_emissions | FY2025 (2025-04-01〜2026-03-31) | 18151 | t-CO2e | 当社グループ | S-KANEMATSU-E2-002@環境データ Scope2表 | 自社算定、基準は環境省排出係数等、KPMG限定的保証 |
| M-KANEMATSU-E2-009 | scope1_2_emissions_total | FY2025 (2025-04-01〜2026-03-31) | 26917 | t-CO2e | 当社グループ（103社） | S-KANEMATSU-E2-002@環境データ 計 |  |
| M-KANEMATSU-E2-010 | scope3_total | FY2025 (2025-04-01〜2026-03-31) | 6062559 | t-CO2e | 当社グループ | S-KANEMATSU-E2-003@TCFD指標表 Scope3 | カテゴリー1,2,3,4,5,6,7,14,15の合計 |
| M-KANEMATSU-E2-011 | scope3_total | FY2024 (2024-04-01〜2025-03-31) | 4109773 | t-CO2e | 当社グループ | S-KANEMATSU-E2-003@TCFD指標表 Scope3 | カテゴリー1,2,3,6,7,15（有報注記） |
| M-KANEMATSU-E2-012 | scope3_category1_purchased_goods | FY2025 (2025-04-01〜2026-03-31) | 5684337 | t-CO2e | 当社グループ | S-KANEMATSU-E2-002@Scope3表 カテゴリー1 | 食料セグメント以外へ範囲拡大の可能性、期間比較は不連続 |
| M-KANEMATSU-E2-013 | avoided_emissions_contribution | FY2025 (2025-04-01〜2026-03-31) | 1303096 | t-CO2e | 当社グループ | S-KANEMATSU-E2-002@削減貢献量表 | 削減貢献量、排出量とは別概念 |
| M-KANEMATSU-E2-014 | electricity_use | FY2025 (2025-04-01〜2026-03-31) | 43397 | MWh | 当社グループ | S-KANEMATSU-E2-002@電力使用量表 |  |
| M-KANEMATSU-E2-015 | renewable_electricity_use | FY2025 (2025-04-01〜2026-03-31) | 6488 | MWh | 当社グループ | S-KANEMATSU-E2-002@電力使用量表注記 |  |
| M-KANEMATSU-E2-016 | energy_use | FY2025 (2025-04-01〜2026-03-31) | 520286 | GJ | 当社グループ | S-KANEMATSU-E2-002@エネルギー使用量表 |  |
| M-KANEMATSU-E2-017 | revenue | FY2025 (2025-04-01〜2026-03-31) | 1067665 | 百万円 | 連結 | S-KANEMATSU-E2-004@会社概要 | IFRS |
| M-KANEMATSU-E2-018 | rd_expense | FY2025 (2025-04-01〜2026-03-31) | 1145 | 百万円 | 連結 | S-KANEMATSU-E2-001@【研究開発活動】 | IFRS |
| M-KANEMATSU-E2-019 | employees_consolidated | FY2025 (2025-04-01〜2026-03-31) | 8604 | 人 | 連結 | S-KANEMATSU-E2-001@【従業員の状況】 | 2026-03-31現在、臨時雇用除く |
| M-KANEMATSU-E2-020 | employees_parent | FY2025 (2025-04-01〜2026-03-31) | 861 | 人 | 単体 | S-KANEMATSU-E2-004@会社概要 | 2026-03-31現在 |
| M-KANEMATSU-E2-021 | tokyo_hq_buildings_book_value | FY2025 (2025-04-01〜2026-03-31) | 406 | 百万円 | 単体 東京本社 | S-KANEMATSU-E2-001@【主要な設備の状況】 | 建物及び構築物の帳簿価額 |
| M-KANEMATSU-E2-022 | tokyo_hq_right_of_use_assets | FY2025 (2025-04-01〜2026-03-31) | 7696 | 百万円 | 単体 東京本社 | S-KANEMATSU-E2-001@【主要な設備の状況】 | 使用権資産の帳簿価額 |
| M-KANEMATSU-E2-023 | employees_ksustech | FY2025 (2025-04-01〜2026-03-31) | 240 | 人 | 兼松サステック単体 | S-KANEMATSU-E2-006@会社概要 | 連結は307名 |
| M-KANEMATSU-E2-024 | ksustech_capital | FY2025 (2025-04-01〜2026-03-31) | 3325.6 | 百万円 | 兼松サステック | S-KANEMATSU-E2-006@会社概要 | 33億2,560万円 |
| M-KANEMATSU-E2-025 | patents_count | FY2025 (2025-04-01〜2026-03-31) | 12 | 件 | 兼松株式会社 | S-KANEMATSU-E2-009@特許情報件数 | gBizINFO表示、特許庁データ |
| M-KANEMATSU-E2-026 | iso14001_certified_ratio | FY2024 (2024-04-01〜2025-03-31) | 22 | % | 国内連結子会社等50社中11社 | S-KANEMATSU-E2-016@ISO14001取得率 | 2025年6月現在 |
| M-TRS-E-001 | electricity_use | FY2021 (2021-04-01〜2022-03-31) | 41031 | MWh | 当社グループ | S-KANEMATSU-E2-002@電力使用量表 | 当社＋連結子会社 |
| M-TRS-E-002 | electricity_use | FY2022 (2022-04-01〜2023-03-31) | 42556 | MWh | 当社グループ | S-KANEMATSU-E2-002@電力使用量表 | 当社＋連結子会社 |
| M-TRS-E-003 | electricity_use | FY2023 (2023-04-01〜2024-03-31) | 42843 | MWh | 当社グループ | S-KANEMATSU-E2-002@電力使用量表 | 当社＋連結子会社 |
| M-TRS-E-004 | electricity_use | FY2024 (2024-04-01〜2025-03-31) | 43818 | MWh | 当社グループ | S-KANEMATSU-E2-002@電力使用量表 | 当社＋連結子会社 |
| M-TRS-E-005 | energy_use | FY2021 (2021-04-01〜2022-03-31) | 518079 | GJ | 当社グループ | S-KANEMATSU-E2-002@エネルギー使用量表 | 換算係数は未記載。FY2024は他年と不連続 |
| M-TRS-E-006 | energy_use | FY2022 (2022-04-01〜2023-03-31) | 525789 | GJ | 当社グループ | S-KANEMATSU-E2-002@エネルギー使用量表 | 換算係数は未記載。FY2024は他年と不連続 |
| M-TRS-E-007 | energy_use | FY2023 (2023-04-01〜2024-03-31) | 527464 | GJ | 当社グループ | S-KANEMATSU-E2-002@エネルギー使用量表 | 換算係数は未記載。FY2024は他年と不連続 |
| M-TRS-E-008 | energy_use | FY2024 (2024-04-01〜2025-03-31) | 478495 | GJ | 当社グループ | S-KANEMATSU-E2-002@エネルギー使用量表 | 換算係数は未記載。FY2024は他年と不連続 |
| M-TRS-E-009 | revenue | FY2021 (2021-04-01〜2022-03-31) | 767963 | 百万円 | 連結 | S-KANEMATSU-E2-001@p.1 主要な経営指標等の推移 | IFRS、原値 |
| M-TRS-E-010 | revenue | FY2022 (2022-04-01〜2023-03-31) | 911408 | 百万円 | 連結 | S-KANEMATSU-E2-001@p.1 主要な経営指標等の推移 | IFRS、原値 |
| M-TRS-E-011 | revenue | FY2023 (2023-04-01〜2024-03-31) | 985993 | 百万円 | 連結 | S-KANEMATSU-E2-001@p.1 主要な経営指標等の推移 | IFRS、原値 |
| M-TRS-E-012 | employees_consolidated | FY2021 (2021-04-01〜2022-03-31) | 7446 | 人 | 連結 | S-KANEMATSU-E2-001@p.1 主要な経営指標等の推移 | 期末、臨時雇用除く |
| M-TRS-E-013 | employees_consolidated | FY2022 (2022-04-01〜2023-03-31) | 7866 | 人 | 連結 | S-KANEMATSU-E2-001@p.1 主要な経営指標等の推移 | 期末、臨時雇用除く |
| M-TRS-E-014 | employees_consolidated | FY2023 (2023-04-01〜2024-03-31) | 8353 | 人 | 連結 | S-KANEMATSU-E2-001@p.1 主要な経営指標等の推移 | 期末、臨時雇用除く |
| M-TRS-E-015 | jcm_project_expected_reduction_cold_storage_refrigeration | 2016年採択案件（想定・年当たり） | 293 | t-CO2/年 | タイ・Better Foods産業用冷蔵倉庫（代表事業者 兼 | S-TRS-E-005@GHG排出削減プロジェクトの概要・想定GHG排出削減量 | 事業者想定値、実績ではない |
| M-TRS-E-017 | jcm_project_expected_reduction_refrigerator | 2018年採択案件（想定・年当たり） | 132 | t-CO2/年 | タイ・THAI DELMAR食品工場の高効率冷凍機部分（代表 | S-TRS-E-004@想定GHG排出削減量 | 事業者想定値。同案件のPV部分368t/年は含まない |
| M-TRS-E-018 | avoided_emissions_target | FY2025 (2025-04-01〜2026-03-31) | 800000 | t-CO2e | 当社グループ | S-KANEMATSU-E2-003@TCFD c) 目標表 | 実績1,303,096に対する目標 |
| M-TRS-E-019 | avoided_emissions_target | FY2030 (2031年3月期) | 1000000 | t-CO2e | 当社グループ | S-KANEMATSU-E2-003@TCFD c) 目標表 | FY2024有報時点から不変 |
| M-TRS-E-020 | scope3_category1_purchased_goods | FY2021 (2021-04-01〜2022-03-31) | 980261 | t-CO2e | 兼松（牛肉のみ） | S-KANEMATSU-E2-002@Scope3表 カテゴリー1と算定方法 | 算定範囲が年度で異なり期間比較不可 |
| M-TRS-E-021 | scope3_category1_purchased_goods | FY2022 (2022-04-01〜2023-03-31) | 773773 | t-CO2e | 兼松（牛肉のみ） | S-KANEMATSU-E2-002@Scope3表 カテゴリー1と算定方法 | 算定範囲が年度で異なり期間比較不可 |
| M-TRS-E-022 | scope3_category1_purchased_goods | FY2023 (2023-04-01〜2024-03-31) | 740394 | t-CO2e | 兼松（牛肉のみ） | S-KANEMATSU-E2-002@Scope3表 カテゴリー1と算定方法 | 算定範囲が年度で異なり期間比較不可 |
| M-TRS-E-023 | scope3_category1_purchased_goods | FY2024 (2024-04-01〜2025-03-31) | 4008365 | t-CO2e | 兼松食料セグメント | S-KANEMATSU-E2-002@Scope3表 カテゴリー1と算定方法 | 算定範囲が年度で異なり期間比較不可 |
| M-TRS-E-026 | scope1_2_coverage_companies | FY2021 (2021-04-01〜2022-03-31) | 95 | 社 | 当社グループ | S-KANEMATSU-E2-003@TCFD b) 表 対象会社数 | FY2025は103社 |
| M-KANEMATSU-ER-001 | avoided_emissions_environmental_pile | FY2025 (2025-04-01〜2026-03-31) | 13349 | t-CO2 | 兼松サステック 環境パイル工法 | S-KANEMATSU-ER-001@PDF p.72（誌面70） | 自社算定の削減貢献量。算定方法未記載 |
| M-KANEMATSU-ER-002 | avoided_emissions_environmental_pile_cumulative | 累計（起点不明）〜2026-03-31 | 169486 | t-CO2 | 兼松サステック 環境パイル工法 | S-KANEMATSU-ER-001@PDF p.72（誌面70） | 自社算定の累計 |
| M-KANEMATSU-ER-003 | environmental_pile_buildings | FY2025 (2025-04-01〜2026-03-31) | 4746 | 棟 | 兼松サステック 環境パイル工法 | S-KANEMATSU-ER-001@PDF p.72（誌面70） | 累計57,424棟 |
| M-KANEMATSU-ER-004 | environmental_pile_timber_volume | FY2025 (2025-04-01〜2026-03-31) | 23190 | m3 | 兼松サステック 環境パイル工法 | S-KANEMATSU-ER-001@PDF p.72（誌面70） | 累計294,421㎥ |
| M-KANEMATSU-ER-005 | scope1_2_coverage_companies | FY2022 (2022-04-01〜2023-03-31) | 97 | 社 | 当社グループ | S-KANEMATSU-ER-001@PDF p.70（誌面68）実績表 | Scope1,2算定対象会社数 |
| M-KANEMATSU-ER-006 | scope1_2_coverage_companies | FY2023 (2023-04-01〜2024-03-31) | 100 | 社 | 当社グループ | S-KANEMATSU-ER-001@PDF p.70（誌面68）実績表 | Scope1,2算定対象会社数 |
| M-KANEMATSU-ER-007 | scope1_2_coverage_companies | FY2024 (2024-04-01〜2025-03-31) | 106 | 社 | 当社グループ | S-KANEMATSU-ER-001@PDF p.70（誌面68）実績表 | Scope1,2算定対象会社数 |
| M-KANEMATSU-ER-008 | scope1_2_coverage_companies | FY2025 (2025-04-01〜2026-03-31) | 103 | 社 | 当社グループ | S-KANEMATSU-ER-001@PDF p.70（誌面68）実績表 | Scope1,2算定対象会社数 |
| M-KANEMATSU-ER-009 | onsite_pv_capacity_subsidiary | FY2025 (2025-04-01〜2026-03-31) | 637 | kWp | PT. Kanemory Food Service（インドネ | S-KANEMATSU-ER-001@PDF p.72（誌面70） | 消費電力の約15%を再エネ化と記載 |
| M-KANEMATSU-ER-010 | customer_pv_capacity_installed | FY2025 (2025-04-01〜2026-03-31) | 2232 | kWp | GX覚書先の現地食品製造企業2工場 | S-KANEMATSU-ER-001@PDF p.72（誌面70） | 設置主体・所有者は未記載 |
| M-KANEMATSU-ER-011 | bio_blended_marine_fuel_supplied | 2025-10〜2026-03 | 6500 | t | 出光興産・兼松油槽と共同 | S-KANEMATSU-ER-001@PDF p.68（誌面66）、p.72（誌面70） | 『約6,500トン』 |
| M-KANEMATSU-ER-012 | electricity_per_covered_company | FY2025 (2025-04-01〜2026-03-31) | 421.3 | MWh/社 | 当社グループ（103社） | S-KANEMATSU-E2-002@電力使用量表÷対象会社数（S-KANEMATSU-ER-001 p.70） | 本記録の推計（C-KANEMATSU-ER-009）。FY2021は431.9 |

## 仮説（全版・全状態 15）

- **H-KANEMATSU-E-01** v1 状態=candidate 置換元=- 作成=KANEMATSU-equipment-W1 企業=KANEMATSU
  - 主張：兼松の設備・環境工学への接続は、商社として装置・資材を取り扱う潜在的接続に留まり、建築設備の発注・設計・施工・運転の責任主体は顧客や貸主側にある。
  - 予測：半導体装置・資材の取引文書でクリーンルーム・空調工事を兼松が請け負う例は稀である; 設備関連の資格者・専任部署はグループで少数である ／ 反証条件：兼松またはグループ会社がクリーンルーム・空調工事を元請・設計施工として受注した公開事例が複数見つかること
- **H-KANEMATSU-E-02** v1 状態=candidate 置換元=- 作成=KANEMATSU-equipment-W1 企業=KANEMATSU
  - 主張：グループの物理設備エネルギーは冷蔵倉庫・工場・油槽所・店舗など少数の資産に集中し、全体の環境課題は設備運用よりも取引ポートフォリオの選択で管理される。
  - 予測：Scope2が総排出の過半を占め続ける; 事業所別エネルギーが開示されれば上位数拠点で大部分を占める ／ 反証条件：Scope1,2の内訳で単一の工場・倉庫が突出せず、設備運用改善目標が設定されている場合
- **H-KANEMATSU-E-03** v1 状態=candidate 置換元=- 作成=KANEMATSU-equipment-W1 企業=KANEMATSU
  - 主張：兼松は削減貢献量を排出量の数十倍とする指標で自社の環境価値を定義しており、設備効率改善とは異なる価値連鎖を採る。
  - 予測：今後も削減貢献量目標は引き上げられ、Scope1,2は30,000t付近で維持される; 削減貢献量は森林・クレジット・再エネが大半を占める ／ 反証条件：削減貢献量の算定基盤に設備効率改善事業が主要要素として現れる場合
- **H-KANEMATSU-E-04** v1 状態=candidate 置換元=- 作成=KANEMATSU-equipment-W1 企業=KANEMATSU
  - 主張：兼松トレーディング譲渡と事業ポートフォリオの再編により、建築・インフラ資材の埋込炭素は連結の直接的な責任範囲から外れつつあるが、Scope3開示は同時に可視化されていない。
  - 予測：2026年3月期以降の事業説明から建築用資材の記載が減る; Scope3カテゴリー1の対象が拡大しない限り資材由来排出は不可視のまま ／ 反証条件：Scope3で鉄鋼等の購入品を算定開示した場合、または他子会社が建築資材を継続して扱う場合
- **H-TRS-E-001** v2 状態=registered 置換元=H-KANEMATSU-E-01 作成=XFER-equipment-TRS-W2 企業=KANEMATSU
  - 主張：兼松グループは建築設備（空調・換気・熱源）の設計・施工の元請主体ではないが、設備との接続は『潜在』に留まらず、(a)省エネ診断・補助金申請・MRV（測定・報告・検証）・クレジット化を取りまとめる非施工型の直接関与（兼松ペトロ低炭素化推進室、JCM代表事業者、方法論TH_AM011提案者）と、(b)自社グループが所有・運転する冷蔵倉庫・工場・油槽所という二つの経路で現れる。設備の物理的な設計・施工・保守の責任は機器メーカー・施工会社・設備所有者に残る。
  - 予測：今後公表されるJCM・補助金案件で兼松（グループ）が代表事業者となる場合も、設計・施工は別のEPC・メーカーが担うと記載される; 兼松および主要子会社（兼松ペトロ・兼松KGK・兼松サステック・埼玉八栄工業）に管工事業の建設業許可は確認されない; 省エネ診断・JCM取りまとめの収益はセグメント・事業部単位で開示されない（規模が小さい） ／ 反証条件：兼松グループ会社が管工事業許可を持ち空調・冷凍設備工事を元請として受注した公開事例が2件以上、またはJCMのPDD/モニタリング報告で兼松がEPC/施工者と記載される場合は棄却。
  - 改訂理由：V-TRS-E-001で、元請施工の反証条件は満たされない一方、『潜在的接続に留まる』『責任主体は顧客や貸主側』の部分がJCM冷凍設備案件（GEC記録）、省エネ診断機関登録、自社保有冷蔵倉庫により反証された（K-TRS-E-001, K-TRS-E-002）。接続の型を潜在→非施工型直接関与＋自社設備に修正。
- **H-TRS-E-002** v2 状態=registered 置換元=H-KANEMATSU-E-02 作成=XFER-equipment-TRS-W2 企業=KANEMATSU
  - 主張：兼松グループの物理エネルギー需要（電力・燃料）は事業規模（収益）にほぼ非弾性な『背景負荷』で、Scope1+2の変化は電力排出係数と再エネ調達で決まる。経営はこれを設備効率改善ではなく、30,000tの上限キャップ、再エネ切替、投資時の高排出事業回避（ポートフォリオ選択）で管理する。
  - 予測：FY2026〜FY2027に連結子会社が5社以上増える製造系M&Aがない限り、電力使用量はFY2025比±10%以内（39,000〜47,700MWh）に留まる; Scope1+2は30,000t以下を維持し、Scope2比率は60〜75%の範囲; エネルギー原単位・設備効率のKPIは新設されず、目標は上限キャップ型のまま ／ 反証条件：FY2025→FY2027で電力の収益弾性が0.7を超える、設備効率KPI（原単位改善率等）が経営目標として開示される、またはScope1+2が30,000tを超えても上限目標が維持されず削減策が示されない場合は棄却。
  - 改訂理由：V-TRS-E-003でScope2過半の予測は未使用年度でも成立したが識別力が低く、『少数資産への集中』は開示がなく検証不能。MISIへの転用（V-TRS-E-004）では集中は成立したが運用管理型で、管理方法の部分は企業固有と判明（K-TRS-E-003）。検証可能な弾性・目標型の予測に置換し、集中の主張は削除。
- **H-TRS-E-003** v2 状態=registered 置換元=H-KANEMATSU-E-03 作成=XFER-equipment-TRS-W2 企業=KANEMATSU
  - 主張：兼松の環境価値指標（削減貢献量）は、森林保全（REDD+）・二国間クレジット・再エネ等の取引・投資案件から生じ、設備効率改善（冷凍機・省エネ診断等）由来の削減は量的に1%未満に留まる。
  - 予測：削減貢献量の事業別内訳が開示された場合、設備効率改善由来は1%未満; 削減貢献量/Scope1+2は25倍以上を維持; 2030年目標（1,000,000t）は実績を上回る水準へ引き上げられない限り達成扱いが続く（目標は保守的） ／ 反証条件：内訳開示で設備効率改善（省エネ設備・冷凍機・診断・DR）由来が10%以上を占める、または削減貢献量指標を廃止しScope1+2の削減率目標へ転換した場合は棄却。
  - 改訂理由：V-TRS-E-005で中核（削減貢献量中心・設備効率とは異なる連鎖）はFY2025未使用データで維持されたが、予測『削減貢献量目標は引き上げられる』は外れた（K-TRS-E-004）。外れた予測を削除し、設備効率由来の量的上限（1%）という反証可能な形に縮約。
- **H-TRS-E-004** v2 状態=rejected 置換元=H-KANEMATSU-E-04 作成=XFER-equipment-TRS-W2 企業=KANEMATSU
  - 主張：【棄却】兼松トレーディング譲渡と事業ポートフォリオの再編により、建築・インフラ資材の埋込炭素は連結の直接的な責任範囲から外れつつあるが、Scope3開示は同時に可視化されていない。
  - 予測：（旧予測）Scope3カテゴリー1の対象が拡大しない限り資材由来排出は不可視のまま ／ 反証条件：（旧反証条件）Scope3で鉄鋼等の購入品を算定開示した場合、または他子会社が建築資材を継続して扱う場合 → 両方とも成立した。
  - 改訂理由：V-TRS-E-007：FY2025にScope3カテゴリー1の算定範囲が兼松グループ全体へ拡大（5,684,337t）し、鉄鋼・素材・プラントは鋼板・条鋼・鋼管等と木材加工を継続して扱う。事前登録の反証条件が二つとも成立したため棄却（K-TRS-E-005）。MISIへの転用でも反例（K-TRS-E-006）。
- **H-TRS-E-008** v1 状態=registered 置換元=- 作成=XFER-equipment-TRS-W2 企業=KANEMATSU,MISI
  - 主張：【クラスタ】専門・中堅商社では、自社Scope1+2は取扱物のScope3の1%未満であり、本社の空調熱源はビル所有者側（テナントとして購入電力またはScope3カテゴリー8で計上）にあるため、設備・環境工学上の主要な接続は建築設備の運転ではなく『取引物の炭素会計』（Scope3カテゴリー1・10、CFP/EPD、削減貢献量）に現れる。
  - 予測：同クラスタ外の総合商社でもScope1+2/Scope3（カテゴリー1を算定する場合）は2%未満; 専門・中堅商社の本社は賃借で、空調熱源の所有・運転は貸主側; 設備関連の新規施策は算定・認証・調達（再エネ）であり、自社設備の高効率化投資は開示上の主要施策にならない ／ 反証条件：Scope3カテゴリー1を算定する商社でScope1+2/Scope3が5%以上となる例、または本社ビルを自社保有し自ら熱源を運転する専門商社が見つかる場合は棄却（その企業は固有モデルとする）。
- **H-TRS-E-009** v1 状態=registered 置換元=- 作成=XFER-equipment-TRS-W2 企業=KANEMATSU,MISI
  - 主張：【クラスタ】商社の気候目標の型は所有・統治構造に従う：独立上場の専門商社（兼松）は上限キャップ＋削減貢献量型（SBT不採用）、総合商社2社の折半出資会社（MISI）は親会社方針と整合する基準年比削減率型（1.5℃整合を明言）を採る。
  - 予測：総合商社の子会社・合弁の金属・鉄鋼商社（例：メタルワン等）は基準年比削減率目標を持つ; 独立系の中堅商社は削減率目標よりも上限・原単位・削減貢献量型を選ぶ比率が高い ／ 反証条件：総合商社の子会社・合弁の商社で削減率目標を持たない例が複数、または独立系中堅商社の過半がSBT認定の削減率目標を持つ場合は棄却。
- **H-TRS-E-010** v1 状態=registered 置換元=- 作成=XFER-equipment-TRS-W2 企業=KANEMATSU,MISI
  - 主張：【クラスタ・等価構造】専門・中堅商社の設備・環境工学への直接関与は、熱・空気を扱う物理設備の設計施工（導体）ではなく、測定・算定・認証・資金化（省エネ診断、MRV、CFP/EPD、補助金・クレジット申請）の『情報と資金の仲介』として現れ、価値は設備性能そのものではなく性能の証明可能性に付く。
  - 予測：両社とも今後の新規脱炭素サービスは算定・認証・調達・資金化に分類され、施工・保守契約型は現れない; 仲介の対象は兼松では顧客工場・海外設備、MISIでは鋼材製品と、取扱物の種類に応じて変わる ／ 反証条件：いずれかの社がESCO・設備保守契約・熱供給など性能保証を伴う物理サービスを事業化した場合は棄却（その社は別モデル）。
- **H-XE-01** v1 状態=registered 置換元=- 作成=XFER-equipment-CROSS-W4 企業=TEPCO,KEPCO,CHUBU,JPOWER,SOJITZ,MARUBENI,KANEMATSU,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,MISI,TOBU_REAL_ESTATE,MEC,MJD,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SHINRYO,SANKI,KANDENKO,EXEO
  - 主張：【層横断・知識所在】設備（空調・熱）の技術知識が法人本体の名義に現れるかは、業種や需要側事業の有無ではなく、その法人本体が設計・施工・運転（技術判断）の役割を担うかで決まる。資本保有体（総合商社本体、デベロッパー本体、持株会社）では技術成果は設計・施工・運転子会社の名義に現れる。
  - 予測：クラスタ外の資本保有型デベロッパー・商社の本体所属の空調論文は、同グループの設計・熱供給・設備子会社より少ない; 本体が設計・運転を内製するデベロッパー（森ビル型）では本体所属の論文・特許が専門子会社と同等以上; 需要側事業を新設しても本体の役割が資本保有にとどまる場合、本体所属の設備研究は増えない ／ 反証条件：資本保有型の本体が設計・運転子会社を持ちながら自ら設備研究を継続的に発表する例が複数、または技術者・運転者型の本体（電力・ガス・総合建設）で設備研究が途絶し子会社のみに移る例が複数見つかる場合。
- **H-XE-03** v1 状態=registered 置換元=- 作成=XFER-equipment-CROSS-W4 企業=TEPCO,KEPCO,CHUBU,JPOWER,SOJITZ,MARUBENI,KANEMATSU,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,MISI,TOBU_REAL_ESTATE,MEC,MJD,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SHINRYO,SANKI,KANDENKO,EXEO
  - 主張：【層横断・運用炭素の会計回路】建物設備の運用排出は算定境界で所在が決まり（自社Scope1+2／Scope3カテゴリ11・13・14）、自社Scope1+2の変化は ΔE ≒ 資産イベント＋算定定義変更＋電力調達属性＋運用効率 で、運用効率項は年数%以下にとどまる。カテゴリ11の変動様式は業種ではなく算定アルゴリズム（竣工コホート×供用年数／金額原単位／自社原単位連動）で決まる。
  - 予測：どのクラスタでも年5%超のScope1+2変化の大半に、資産イベント・定義変更・調達属性変更のいずれかが同年度に開示される; 竣工コホート型のカテゴリ11は売上の5倍以上変動し、金額原単位型は売上並み以下; 建築物LCA制度化後、カテゴリ11の算定アルゴリズムが収斂すると社間の変動様式差が縮小する ／ 反証条件：同一境界・同一係数で運用効率のみによる年5%超の削減が複数社で定量開示される、または同じアルゴリズムのカテゴリ11で変動様式が大きく異なる場合。
- **H-KANEMATSU-ER-001** v2 状態=registered 置換元=H-TRS-E-009 作成=KANEMATSU-equipment-W5 企業=KANEMATSU
  - 主張：兼松の気候目標の型（Scope1,2の上限キャップ30,000t以下＋削減貢献量、SBT型の基準年比削減率目標を採らない）は、所有・統治構造（独立上場）から導かれるのではなく、(i)燃焼資産を持たず自社Scope1+2がScope3の1%未満という排出構造と、(ii)取引を起点に顧客・サプライチェーンのScope3削減（カーボンインセット、削減貢献）を価値化するトレーディング型事業モデルの自己規定、に対応した企業固有の選択である。
  - 予測：統合報告書2026で議題化された『指標と目標の再設定』の結果が公表されても、燃焼資産を連結しない限り基準年比削減率型（SBT等）は採用されず、Scope1,2は上限型のまま維持される; 削減貢献量の事業別内訳の開示は増えるが、設備効率改善（空調・冷凍・省エネ診断）由来の項目は内訳の1%未満にとどまる; 発電所等の大型燃焼資産を連結化した場合に限り、削減率型への移行またはScope1,2上限の大幅引き上げが起きる ／ 反証条件：燃焼資産を連結しないまま基準年比削減率目標（SBT認定を含む）を採用する、または削減貢献量指標を廃止する場合は棄却。逆に燃焼資産を連結しても上限型・削減貢献量型を維持する場合は（ii）の比重を上げて改訂。
  - 改訂理由：V-KANEMATSU-ER-007：K-XE-008（他クラスタの独立系上場・非上場企業がすべて基準年比削減率型）により、『目標型は所有・統治構造に従う』という機構は支持されない。兼松自身は統合報告書2026で、投資によるポートフォリオ組替えと対比してトレーディングに根差した取組みを自社の特徴と述べており、機構を排出構造と事業モデルの自己規定に置き換え、兼松単独の企業固有仮説に縮約した（MISIへの適用はMISI側の再検証に委ねる）。
- **H-KANEMATSU-ER-002** v2 状態=registered 置換元=H-TRS-E-008 作成=KANEMATSU-equipment-W5 企業=KANEMATSU,MISI
  - 主張：【クラスタ・適用範囲限定】連結に大型燃焼資産（発電所・資源権益等）を持たない商社では、自社Scope1+2は取扱物のScope3（カテゴリー1を算定する場合）の1%未満で、本社の空調熱源はビル所有者側（テナントとして購入電力またはScope3カテゴリー8で計上）にあるため、設備・環境工学上の主要な接続は建築設備の運転ではなく取引物の炭素会計（Scope3カテゴリー1・10、CFP/EPD、削減貢献量）に現れる。大型燃焼資産を連結する商社（例：住友商事）は本仮説の適用外で、固有モデルとして扱う。
  - 予測：兼松のScope1+2/Scope3はFY2026・FY2027も1%未満（FY2025は0.44%）にとどまる（燃焼資産を連結しない限り）; 兼松の東京本社は使用権資産中心の賃借のまま維持され、空調熱源の所有・運転の記載は現れない; 燃焼資産を持たない他の商社がカテゴリー1を算定する場合、Scope1+2/Scope3は2%未満 ／ 反証条件：大型燃焼資産を連結しない商社でカテゴリー1算定時にScope1+2/Scope3が5%以上となる例、または兼松が本社ビルを自社保有して熱源を自ら運転する場合は棄却。
  - 改訂理由：V-KANEMATSU-ER-008：K-XE-009（住友商事FY2025のScope1+2/Scope3=6.6%）で反証条件が成立。兼松（0.44%）では予測どおりだが、仮説の適用範囲を『連結に大型燃焼資産を持たない商社』に限定し、該当しない商社を明示的に適用外とした。

## 検証（68）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|
| V-TRS-E-001 | H-KANEMATSU-E-01 | mixed | True | FY2014、2016〜2026 | XFER-equipment-TRS-W2 (opus/high) | 反証条件の直接探索（元請施工の公開事例）、形成時に未使用の資料（GECのJCM事例頁＝公的執行団体記録、GX資料、FY2014有報）による過程追跡、競合仮説（子会社経由の設備工事）の点検 | 空調・クリーンルーム工事を元請・設計施工として受注した公開事例は見つからず、反証条件そのものは不成立。予測2（設備関連の資格者・専任部署は少数）は定量不能。一方、陳述の『潜在的接続に留まる』は、兼松がタイ産業用冷蔵倉庫NH3/CO2冷却システムのJCM代表事業者で方法論TH_AM011の提案者（GEC記録）、兼松ペトロ低炭素化推進室が国の省エネ診断機関として計測・診断を行う点で反証され、『運転の責任主体は顧客や貸主側』も自社保有の冷蔵倉庫・工場・油槽所には当てはまらない。2015年時点の遮熱塗料開発（FY2014有報）も熱環境への接点の歴史的先例。 | K-TRS-E-001,K-TRS-E-002 |
| V-TRS-E-002 | H-KANEMATSU-E-01 | mixed | True | FY2025 | XFER-equipment-TRS-W2 (opus/high) | 他社転用（MISI）：設備責任の所在を本社テナント境界・自社加工拠点・事業内容で比較 | MISIも空調等の設備工事事業はなく、旧本社の空調熱源（コージェネ）はビル所有者側でテナント排出はScope3カテゴリー8（47t）と、責任境界の構造は一致。ただしMISIはScope2の主要源である加工・製造拠点を自ら運転し、太陽光導入等の設備判断を行うため、『責任主体は顧客・貸主側』は自社生産設備には転用できない。 |  |
| V-TRS-E-003 | H-KANEMATSU-E-02 | mixed | True | FY2021〜FY2025 | XFER-equipment-TRS-W2 (opus/high) | 未使用年度（FY2021・FY2022・FY2025）での予測1の検証、弾性値・原単位の記述統計（RUN-TRS-E-01）、競合仮説・制度変更の点検 | 予測1（Scope2が過半）は5年すべて66.4〜68.8%で成立（未使用3年を含む）が、商社では自明に近く識別力が低い。予測2（上位数拠点への集中）は拠点別データ非開示で検証不能。連結子会社が電力の約98%を占めるが、どの子会社かは不明で競合仮説（モバイル店舗主因）は未決着。後半の『取引ポートフォリオ選択で管理』は、投資時の高排出事業回避・SBT不採用・上限30,000t目標（再エネ転換で抑制）という方針記述と整合。補足：収益+39%に対し電力+5.8%（弾性0.17）、エネルギー+0.4%で物理需要は規模に非感応。Scope2/電力は0.481→0.418t/MWhで、排出係数の制度変更（ |  |
| V-TRS-E-004 | H-KANEMATSU-E-02 | mixed | True | FY2020（基準年）〜FY2025 | XFER-equipment-TRS-W2 (opus/high) | 他社転用（MISI）：集中構造と管理方法の比較 | 集中の部分はMISIでより明確に成立（Scope2約6割、加工・製造系グループ会社の電力が主要源、上位4か国で電力の約8割）。しかし管理方法は逆で、MISIは基準年比50%削減目標（1.5℃整合と明言）の下、加工拠点7か所へのオンサイト太陽光、倉庫の再エネ切替、電動フォークリフト等の設備運用で削減する。『設備運用よりも取引ポートフォリオの選択で管理』は商社クラスタ共通の構造ではなく兼松固有。 | K-TRS-E-003 |
| V-TRS-E-005 | H-KANEMATSU-E-03 | mixed | True | FY2024〜FY2025 | XFER-equipment-TRS-W2 (opus/high) | FY2025（形成時未使用）データでの予測検証、反証条件の量的点検（JCM設備効率案件の比率）、方針記述の再読 | 中核は維持：削減貢献量/Scope1+2はFY2025に48.4倍、方針は削減貢献量の源泉を森林保全・二国間クレジット・再エネと明記。設備効率改善由来と確認できるJCM冷凍・冷却2案件は想定425t/年で削減貢献量の0.033%にすぎず、反証条件（設備効率改善が主要要素）は不成立。予測1b（Scope1,2は30,000t付近で維持）は成立（26,917t）。一方、予測1a『削減貢献量目標は引き上げられる』は外れた：FY2024実績で既に2030年目標を超えたのに目標は不変。予測2（森林・クレジット・再エネが大半）は定性的には支持されるが内訳非開示で定量未検証。 | K-TRS-E-004 |
| V-TRS-E-006 | H-KANEMATSU-E-03 | contradicts | True | FY2025 | XFER-equipment-TRS-W2 (opus/high) | 他社転用（MISI）：環境価値の定義方法の比較 | MISIのサステナビリティレポート2026（p.10〜12）には削減貢献量の指標・目標は確認できず、環境価値は基準年比削減率目標と低炭素鋼材（ECOBO）・CFP/EPD支援という製品炭素の可視化で定義される。『削減貢献量を排出量の数十倍とする指標で環境価値を定義』はMISIには当てはまらない。共通点は設備効率改善が価値連鎖の中心でないことのみ。 |  |
| V-TRS-E-007 | H-KANEMATSU-E-04 | contradicts | True | FY2021〜FY2025 | XFER-equipment-TRS-W2 (opus/high) | 事前登録された反証条件の直接確認（FY2025 Scope3算定範囲、FY2025有報の事業内容） | Scope3カテゴリー1の算定範囲はFY2023まで牛肉のみ→FY2024食料セグメント→FY2025兼松グループ全体へ拡大し（5,684,337t）、鉄鋼・素材・プラントは各種鋼板・条鋼・鋼管・一般鋼材と木材加工を継続して扱う。反証条件『Scope3で鉄鋼等の購入品を算定開示』『他子会社が建築資材を継続して扱う』の双方が成立。カテゴリー1のセグメント別内訳は非開示で、鋼材の寄与量自体は未確認だが、陳述『Scope3開示は可視化されていない』は成り立たない。 | K-TRS-E-005 |
| V-TRS-E-008 | H-KANEMATSU-E-04 | contradicts | True | FY2025 | XFER-equipment-TRS-W2 (opus/high) | 他社転用（MISI）：資材埋込炭素の開示状況 | MISIは取扱数量ベースでScope3カテゴリー1（47,054,616t）とカテゴリー10（鋼材種別の一次加工原単位、7,240,811t）を算定・限定的保証まで受けており、鋼材埋込炭素は可視化されている。商社では資材埋込炭素が不可視という一般化は成立しない。 | K-TRS-E-006 |
| V-TRS-E-010 | H-MISI-E-01 | mixed | True | FY2014〜FY2025 | XFER-equipment-TRS-W2 (opus/high) | 他社転用（兼松）：素材上流リンクの有無と設備事業の有無 | 兼松も空調・熱供給の設備事業はなく、鋼板・条鋼・鋼管と木材加工（非住宅木造支援）を通じた建築素材の上流接続があり、FY2025からカテゴリー1をグループ全体で算定する点で部分的に成立。ただし兼松にはJCM冷凍設備・省エネ診断という非施工型の設備直接関与があり、『素材上流に限られる』は兼松には転用できない。 |  |
| V-TRS-E-012 | H-MISI-E-02 | inconclusive | True | FY2021〜FY2025 | XFER-equipment-TRS-W2 (opus/high) | 他社転用（兼松）：利益と鋼材市況の連動の適用可能性 | 兼松の鉄鋼・素材・プラント収益はFY2024で連結の約19%（198,408/1,050,936百万円）にとどまり、FY2021〜FY2025の親会社帰属利益は15,986→32,523百万円と鋼材価格が横ばい〜低下したFY2024〜2025も増加した。鋼材市況を主駆動とする構造は兼松には適用できない（セグメント構成が異なる）。 |  |
| V-TRS-E-014 | H-MISI-E-03 | contradicts | True | 2016〜2026 | XFER-equipment-TRS-W2 (opus/high) | 他社転用（兼松）：自社内の設備・環境専門機能の有無 | 兼松グループには、GX推進担当役員とGXアクセラレーターに加え、省エネ診断機関の兼松ペトロ低炭素化推進室（計測・診断）、JCM冷凍設備方法論の提案、一級建築士事務所登録を持つ兼松サステックがあり、設備・建築系の技術機能がグループ内に存在する。『固有の設備・環境専門人材や組織は公開資料に現れない』は兼松には転用できない。 | K-TRS-E-009 |
| V-XE-015 | H-TRS-E-008 | mixed | True | FY2024〜FY2025 | XFER-equipment-CROSS-W4 (opus/high) | 予測1（総合商社でもScope1+2/Scope3<2%）と反証条件（カテゴリ1算定の商社で≥5%）を総合商社5社で検定 | 双日1.3%、丸紅1.3%、伊藤忠1.1%、豊田通商0.8%は2%未満だが、住友商事はFY2025で6.6%と反証条件（5%以上）を満たす。仮説が予告したとおり、連結に大型燃焼資産を持つ商社は固有モデルとなる。 | K-XE-009 |
| V-XE-016 | H-TRS-E-009 | contradicts | True | 2021〜2026 | XFER-equipment-CROSS-W4 (opus/high) | 「目標型は所有・統治構造に従う」を他クラスタの独立系・非上場企業に転用 | 独立系上場（高砂・鹿島・大林組・清水）・電力系持分法会社（関電工は2020年度比）・独立系通信工事（エクシオ）・非上場独立（竹中）のいずれも基準年比削減率型を採り、上限キャップ＋削減貢献量型は兼松のみ。所有・統治構造の違いは目標型の違いを生んでおらず、兼松の型は所有構造ではなく同社固有の選択（事業構成・SBT不採用判断）として扱うべき。 | K-XE-008 |
| V-XE-017 | H-TRS-E-010 | mixed | True | 2011〜2025 | XFER-equipment-CROSS-W4 (opus/high) | 「情報と資金の仲介」を総合商社に転用 | 総合商社は省エネサービス事業会社（双日：のれん12,513百万円）、DC運営会社（さくらインターネット、2011〜2017）、設計施工会社（伊藤忠：中設エンジ50%）を持ち、物理的な設計・施工・運転を子会社・持分会社で担う。仲介モデルは専門商社2社には当てはまるが総合商社には当てはまらない（資本で導体を保有）。 |  |
| V-MISI-ER-004 | H-TRS-E-009 | contradicts | True | 2020〜2026 | MISI-equipment-W5 (opus/high) | origin re-validation after counterexample K-XE-008（MISIの目標型が所有・統治構造で説明されるか、業種横断の標準型で説明されるかを再点検） | MISIの2020年度比50%削減・1.5℃整合という型（C-TRS-E-017）は、他クラスタの独立系上場・非上場独立企業も一様に採る基準年比削減率型（C-XE-016）と同じで、『総合商社2社の折半出資だから削減率型』という所有構造の機構を識別できない。MISIの排出はScope2が約6割で加工拠点の電力に集中し（C-TRS-E-016、C-MISI-ER-010）、再エネ切替・オンサイト太陽光で削減率目標を追える排出構造である点が、型の選択と整合する別の説明になる。所有構造説はMISIについても支持されない。MISI単独の改訂版H-MISI-ER-02を登録する（兼松側の扱いは兼松の検証 | K-XE-008 |
| V-MISI-ER-005 | H-TRS-E-008 | mixed | True | FY2024〜FY2025 | MISI-equipment-W5 (opus/high) | origin re-validation after counterexample K-XE-009（適用範囲の限定がMISIの結論を変えるかを点検） | 住友商事（6.6%）の反例は大型燃焼資産を連結する商社に限られ、MISIのScope1+2/Scope3は0.105%（C-TRS-E-023）、Scope1は約2.2万t（C-MISI-E2-004）で大型燃焼資産を持たない。本社は旧本社・新本社ともテナントで、旧本社の空調熱源はビル所有者側（Scope3カテゴリー8、47t、C-TRS-E-019）、新本社はZEB Ready認証ビルへの入居（C-MISI-E2-007）である。MISIについて仮説の内容は成立するが、仮説の一般化（総合商社でも2%未満）は反例で崩れたため、適用範囲を『連結に大型燃焼資産を持たない商社』に限定する改訂が必要。 | K-XE-009 |
| V-MISI-ER-009 | H-TRS-E-010 | supports | True | 2025-12〜2026-11 | MISI-equipment-W5 (opus/high) | MISIの新規脱炭素サービス（2025年12月〜2026年1月開始分）の分類による予測1の点検（V-XE-017は総合商社への転用で、MISI自体の新規データでは未検証） | MISIの新規サービスは、低炭素鉄鋼製品の開発・販売支援（CFP算定・第三者検証支援・非化石電力等の調達、C-MISI-ER-005）、ECOBO（電力属性・クレジット・上流範囲の区分、C-MISI-ER-012）、αBANK GX（見える化・コンサル・削減支援・資金調達等への活用、C-MISI-ER-001）で、算定・認証・調達・資金化に分類でき、性能保証を伴う施工・保守・熱供給契約は現れない。反証条件は不成立。MISIについて予測1は支持。ただし『削減支援』の実行段階で設備工事を誰が担うかは未確認で、仲介と施工の境界は開示単位では観測できない。グループ内の外皮施工会社（C-MISI-ER- |  |
| V-MISI-ER-010 | H-XE-01 | supports | True | 2023〜2026 | MISI-equipment-W5 (opus/high) | MISIへの適用：本体の役割と本体名義の知識成果の対応を、RUN-XE-02とは別の索引（CiNii）と、本体名義で公表された算定支援事業の記述で点検 | MISIは本体が設計・施工・運転を担わず（流通・加工・算定支援）、RUN-XE-02で本体名義の空調論文は0件（C-XE-015）、別索引のCiNii検索でもSHASE/AIJ等の技術論文は一致しなかった（C-MISI-E2-017、索引メタデータのみの確認で未確認扱い）。一方、本体名義で外部に現れる知識成果は、本体が実際に担う算定支援の役割（MIeCO2、CFP/EPD支援、建設業向けデータ収集の仕組み）に対応している（C-MISI-E2-011、C-MISI-ER-006）。『本体名義の知識成果は本体の役割で決まる』という関係とMISIの観測は整合する。ただしMISIは設備子会社を持つ資本 |  |
| V-MISI-ER-011 | H-XE-03 | inconclusive | True | FY2020〜FY2025 | MISI-equipment-W5 (opus/high) | MISIへの適用：Scope1+2の年変化と開示された要因、Scope3カテゴリ11の算定状況による予測1・2の点検 | 予測1（年5%超のScope1+2変化には資産イベント・定義変更・調達属性変更が同年度に開示される）は、MISIの観測年（FY2024→FY2025）が+2.7%で5%未満のため適用できない（C-MISI-ER-010）。内訳ではScope1が+15.2%、Scope2が-3.5%で、構成変化の理由は非開示。基準年比-26.3%（5年間）の期間には、算定範囲の拡大（81社→99社、C-TRS-E-017）、加工拠点の太陽光・倉庫の非化石証書付電力（C-TRS-E-016）、本社移転とグリーン電力（C-MISI-E2-007）が開示され、分解式の項（資産イベント・調達属性）と整合するが、年次系列 |  |
| V-MARUBENI-ER-007 | H-XE-03 | inconclusive | True | FY2021〜FY2025 | MARUBENI-equipment-W5 (opus/high) | 丸紅の5か年データで予測1（年5%超のScope1+2変化の大半に資産イベント・定義変更・調達属性変更が同年度に開示される）を判定。予測2（Cat11の変動様式）は丸紅のCat11が化石燃料等で建物の算定アルゴリズムに当たらないため対象外。 | 丸紅で年5%超のScope1+2変化はFY2024→25の1件のみで、同年度に定義変更・調達属性変更（再エネ比率は22→20%と逆方向）はなく、資産イベントは特定できない（燃料活動量−11.4%）。1件中0件が説明されるが標本1で、予測の『大半』は判定できない。サブ系列ではScope2のFY2023→24（−15.8%）が係数基準の変更と同年度で一致し、調達属性・定義の項の必要性は支持。運用効率のみで年5%超の削減を示す開示はなく反証条件は発動しない。 |  |
| V-MARUBENI-ER-008 | H-XE-01 | inconclusive | True | 1955〜2026 | MARUBENI-equipment-W5 (opus/high) | 丸紅について、作成者が用いた2015〜2025年の件数照会（S-XE-001）と異なる全期間のJ-STAGE所属検索（S-MARUBENI-ER-004）と、運転・開発主体側の開示（Yondr、MDA）で、本体の名義に設備技術成果が現れるかを点検。 | 丸紅本体の有報の研究開発欄は記載なし、気候関連研究開発費は年1千万円前後で、設備研究組織は確認できない（既存証拠）。DCの冷却・PUEの判断はYondr（Energy and Sustainability専門家、Development Team）とMDAの名義で現れ、M1の型と整合。一方、J-STAGE所属検索は1970〜90年代の空気調和・衛生工学会の記録を含む可能性を示すが、所属未照合のため未確認であり、『資本保有体の本体には設備研究が現れない』を全期間について確定できない。 |  |
| V-TOYOTA_TSUSHO-ER-006 | H-XE-01 | supports | True | 1980〜2026 | TOYOTA_TSUSHO-equipment-W5 (opus/high) | 予測（資本保有型の本体では設備技術の成果が設計・施工・運転子会社の名義に現れる）を、J-STAGE所属検索（本体・ユーラスエナジー・エネ・ビジョン）で判定。V-XE-018は空調誌に限った件数だったため、本検証は全誌の書誌と、運転子会社の担当技術（風力）への拡張で行った。 | 判定：支持（弱）。空調・建築環境系は本体・子会社とも0件で、この分野では識別力がない。運転子会社ユーラスは自らの運転対象である風力で17件を法人名義で発表し、全額出資の親会社である本体には風力の論文がない。本体47件は燃料（DME・BDF）・水素・金属・LCA等で、本体自身が実証の主体となった領域に偏る。研究開発欄は2016年3月期から一貫して特記事項なし（C-TOYOTA_TSUSHO-ER-001、C-TOYOTA_TSUSHO-E-011）。技術知識は技術判断を担う法人の名義に現れるという型と整合する。 |  |
| V-TOYOTA_TSUSHO-ER-007 | H-XE-03 | inconclusive | True | 2019〜2025 | TOYOTA_TSUSHO-equipment-W5 (opus/high) | 予測（年5%超のScope1+2変化には資産イベント・定義変更・調達属性変更が伴う、運用効率項は年数%以下）を、豊田通商の2019・2025実績、FY2025両基準値、2030計画で点検。 | 判定：未決。端点比較では2019→2025年のScope1+2は約−2.5%（6年）で、LED化・太陽光設置等の運用施策を続けても効率項が年数%以下にとどまるという主張と矛盾しない。属性項がFY2025に15.3%の大きさを持つことは分解式に属性項を含む本仮説と整合する。ただし年度別系列がなく、年5%超の変化とその同年度事象の照合（予測1）は実施できない。カテゴリ11（35,038千t）の算定アルゴリズムも未確認で予測2は判定できない。 |  |
| V-SUMITOMO_CORP-ER-004 | H-XE-01 | supports | True | 1990〜2025 | SUMITOMO_CORP-equipment-W5 (opus/high) | 予測1・3を住友商事グループ内で検定：J-STAGE所属検索を本体と運営会社（北海道地域暖房、エス・シー・ビルサービス、住商ビルマネージメント、SCSK、住友商事マシネックス）および空調関連の政策保有先（東テク）に拡張し（作成者のRUN-XE-02は本体のみ）、ヒットの書誌を読んで誤一致を除いた。 | 本体（資本保有体）の空調関連書誌は誤一致2件を除くと0件。設備の運用・熱供給を担う会社には書誌がある（住商ビルマネージメント2013年1件のエネルギーマネジメント実践、北海道地域暖房1990〜91年3件の廃熱利用・温熱生理）。取引先の東テクは2020〜2024年に7件。予測1（本体＜設計・熱供給・設備子会社）は成立。予測3（需要側事業を新設しても本体の役割が資本保有なら本体研究は増えない）も、ZEB認証9棟を開発した2015〜2025年に本体0件で整合。ただし運営会社の記録も2015年以降は0件で、子会社側も『継続的な研究発表』ではない点に注意（知識は論文ではなく運用実務・資格に置かれている可 |  |
| V-SUMITOMO_CORP-ER-005 | H-XE-03 | supports | True | FY2021〜FY2025 | SUMITOMO_CORP-equipment-W5 (opus/high) | 予測1（年5%超のScope1+2変化の大半に資産・定義・調達属性変更が同年度開示）と主命題（建物設備の運用排出の所在は算定境界で決まる）を、住友商事の2021〜2025年度系列と電力使用量注記で点検。予測2（カテゴリ11の様式）は2年度分で点検可能性を確認。 | 予測1：±5%超の3回のうち2回（2023・2024年度）に定義変更・資産イベントが同年度開示、2022年度は未分類で、『大半』（3分の2）は成立。主命題：2025年度にデータセンター利用者が管理権原を持つ機器の電力（DC冷却・空調を含む建物設備の運用電力）がScope2からScope3カテゴリ13へ移され、建物設備の運用排出の所在が算定境界の規則で決まることを住友商事の一次資料で直接確認した。予測2：住友商事のカテゴリ11は『販売物量×使用シナリオ』型で建物ではなく、2年度（38,015→33,273千t、−12.5%）しかなく変動様式は検定不能。 |  |
| V-TOBU_REAL_ESTATE-ER-006 | H-XE-01 | supports | True | J-STAGE発行2000〜2026、開発2022〜2027 | TOBU_REAL_ESTATE-equipment-W5 (opus/high | 予測1（資本保有型の本体所属の空調論文は同グループの設計・熱供給・設備子会社より少ない）と予測3（需要側事業を新設しても本体の役割が資本保有にとどまれば本体所属の設備研究は増えない）を、東武グループ5法人のJ-STAGE所属検索と東武不動産の新規開発の設計・施工体制で判定。 | 予測1は東武グループで支持：資本保有・発注型の東武不動産0件、東武鉄道の空調0件（RUN-XE-02）に対し、熱供給子会社（運転者）計16件。予測3も支持：東武不動産は2020年以降開発を新設し第三弾まで進めたが、設計・施工は外部で本体所属の設備研究は0件。補足：同じ「運転・保守」でも建物管理受託会社（東武ビルマネジメント）は0件で、M1の「技術者・運転者型」は中央熱源プラントの運転・改善判断を担う主体に限って成果が出ると読むのが東武グループの観察と整合する。 |  |
| V-TOBU_REAL_ESTATE-ER-007 | H-XE-03 | mixed | True | FY2022〜FY2025 | TOBU_REAL_ESTATE-equipment-W5 (opus/high | 予測1（年5%超のScope1+2変化の大半に資産イベント・定義変更・調達属性変更のいずれかが同年度に対応する）を、東武グループの保証付き4年系列（マーケット・ロケーション両基準、電気使用量、CO2フリー電力量）で分解。反証条件（同一境界・同一係数での運用効率のみによる年5%超削減の定量開示）を点検 | 年5%超の変化は3回（FY22→23 −6.9%、FY23→24 ＋7.2%、FY24→25 −7.7%）。前2回は電気使用量がほぼ不変（＋3.6%・−0.6%）でマーケット基準とロケーション基準が逆向きに動き、係数・調達属性の項が支配（支持）。FY24→25はScope2が減少の98.8%を占め、うち約3分の1がCO2フリー電力の増加（調達属性、同年度に東武のでんきCO2フリー化を開示）、約3分の2は電気使用量−7.1%で、その原因（資産・事業変動か運用効率か）は開示されず判定不能。反証条件の定量開示は無い。加えて、有報（保証前）と環境データ頁（保証付き）でScope1が約18%異なり、集計 |  |
| V-JPOWER-ER-003 | H-XE-01 | mixed | True | J-STAGE収録全期間 | JPOWER-equipment-W5 (opus/high) | pending validation：電源開発の本体・子会社のJ-STAGE所属件数（領域別語・子会社名、作成者未使用の照会）で予測3と反証条件を照合 | 反証条件（技術者・運転者型の本体で設備研究が途絶し子会社のみに移る例）には当たらない：電源開発の空調研究は本体でも子会社でも乏しく、子会社への移転は見られない（C-JPOWER-ER-003）。本体は技術者・運転者型として自らの運転・建設領域（ダム・ボイラ・ガス化・揚水・石炭灰・脱硫）で多数の成果を本体名義で出しており（C-JPOWER-ER-001）、『技術成果は技術判断を担う法人の名義に現れる』という関係自体は支持される。予測3（需要側事業を新設しても本体の役割が資本保有にとどまれば本体研究は増えない）は、卸供給・VPP参画・オンサイトPPA等のメニュー（C-JPOWER-E-039）の下 | K-JPOWER-ER-001 |
| V-JPOWER-ER-004 | H-XE-03 | mixed | True | FY2023〜FY2025 | JPOWER-equipment-W5 (opus/high) | pending validation：電源開発のFY2023〜FY2025のScope1（国内・海外）・Scope2・Scope3カテゴリ11の年次変化を分解式の各項と照合（作成者未使用の会社データ） | 部分的に支持、部分的に不適合。①定義変更項：FY2025のScope2は揚水動力の全量計上で14→107万tとなり、定義変更が同年度に開示されている（C-JPOWER-E-019）点は予測1と整合。②運用効率項は小さい：石炭1t当たりCO2は2.64〜2.66 t/tで一定、国内原単位0.67〜0.68 kg/kWhで、運用効率による年5%超の削減は観察されない（支持）。③しかしScope1+2の年変化はFY2024 +3.5%、FY2025 -3.7%でいずれも5%未満となり、予測1の対象（年5%超）に当たる合計変化は存在しない。その内部で、国内Scope1のFY2024 +6.4%は石炭使 | K-JPOWER-ER-002 |
| V-KANEMATSU-ER-001 | H-KANEMATSU-E-01 | contradicts | True | 2016〜2026 | KANEMATSU-equipment-W5 (opus/high) | origin re-validation after counterexample K-TRS-E-001（GEC記録・GX資料の再読と統合報告書2026による追加確認） | 反例K-TRS-E-001は原仮説の『潜在的接続に留まる』部分を反証する。GEC記録（公的執行団体）で兼松がタイ産業用冷蔵倉庫のNH3/CO2間接冷却システムのJCM代表事業者で方法論TH_AM011の提案者であること、兼松ペトロ低炭素化推進室が国の省エネ診断機関として計測・診断を行うことは、再読でも事実として維持される。一方、原仮説の反証条件（空調・クリーンルーム工事の元請・設計施工の公開事例が複数）は依然として満たされず、統合報告書2026にも空調・換気・ZEBの語はない。結論：原仮説は『潜在』の部分で棄却され、既登録の改訂版H-TRS-E-001（非施工型の直接関与＋自社保有設備の2経路 | K-TRS-E-001 |
| V-KANEMATSU-ER-002 | H-KANEMATSU-E-01 | contradicts | True | FY2014、FY2024〜FY2025 | KANEMATSU-equipment-W5 (opus/high) | origin re-validation after counterexample K-TRS-E-002（有報の設備の状況・統合報告書2026による自社設備運転の確認） | 反例K-TRS-E-002（冷蔵倉庫・久喜工場・小倉油槽所の自社保有・運転、2015年の冷蔵庫事業と遮熱塗料開発）は維持される。統合報告書2026では、兼松油槽が所有する小倉油槽所の陸上タンクでFAMEと重油を混合して外航船向けに約6,500tを供給し、インドネシアの子会社が637kWpの太陽光設備を導入しており、グループが自ら設備を所有・運転して燃料・エネルギーを扱う事実が追加で確認された。『運転の責任主体は顧客や貸主側』は自社保有設備に当てはまらない。改訂版H-TRS-E-001の経路(b)で吸収済みで、追加改版は不要。 | K-TRS-E-002 |
| V-KANEMATSU-ER-003 | H-KANEMATSU-E-02 | mixed | True | FY2021〜FY2025 | KANEMATSU-equipment-W5 (opus/high) | origin re-validation after counterexample K-TRS-E-003（兼松内部での設備運用型施策の有無の確認） | K-TRS-E-003（MISIは同じ排出構造で設備運用型管理）は『ポートフォリオ選択で管理』が商社クラスタの構造でないことを示す。兼松内部を再確認すると、統合報告書2026でインドネシア子会社が太陽光637kWpを導入し消費電力の約15%を再エネ化しており、兼松にも拠点単位の設備施策は存在する。ただしそれは再エネ切替であって設備効率改善ではなく、目標は上限型のまま（C-KANEMATSU-ER-001）。原仮説の『設備運用よりも取引ポートフォリオの選択で管理』は兼松でも排他的な二分法としては成り立たず、『集中』の部分は拠点別開示がなく検証不能。改訂版H-TRS-E-002（上限キャップ・再エ | K-TRS-E-003 |
| V-KANEMATSU-ER-004 | H-KANEMATSU-E-03 | mixed | True | FY2024〜FY2025（2026年公表） | KANEMATSU-equipment-W5 (opus/high) | origin re-validation after counterexample K-TRS-E-004（統合報告書2026＝形成時・W2時点未使用の資料で目標を再確認） | 統合報告書2026（2026年8〜9月公表）でも削減貢献量目標は2030年度100万t・2050年度150万tのまま据え置かれ、同年の委員会議題に『指標と目標の再設定』が挙がっているにもかかわらず掲載値は変わらない。原仮説の予測『削減貢献量目標は引き上げられる』の外れ（K-TRS-E-004）は再確認された。中核（削減貢献量中心で設備効率改善と異なる価値連鎖）は、新たに開示された内訳項目（環境パイル工法13,349t＝1.02%、材料・炭素貯蔵系）でも設備効率由来が現れないことで維持される。改訂版H-TRS-E-003で外れた予測は削除済みで追加改版は不要。 | K-TRS-E-004 |
| V-KANEMATSU-ER-005 | H-KANEMATSU-E-04 | contradicts | True | FY2021〜FY2025 | KANEMATSU-equipment-W5 (opus/high) | origin re-validation after counterexample K-TRS-E-005（反証条件成立の再確認） | Scope3カテゴリー1の算定範囲はFY2025に兼松グループ全体（5,684,337t）へ拡大し、鉄鋼・素材・プラントは鋼板・条鋼・鋼管・木材加工を継続する（K-TRS-E-005）。さらに統合報告書2026では建物基礎材料（環境パイル工法の木杭）の削減貢献量が数値で開示され、建設材料の炭素は『不可視』ではなく削減貢献の側でも可視化されている。原仮説の棄却（H-TRS-E-004、rejected）を維持し、復活させる理由はない。 | K-TRS-E-005 |
| V-KANEMATSU-ER-006 | H-KANEMATSU-E-04 | contradicts | True | FY2025 | KANEMATSU-equipment-W5 (opus/high) | origin re-validation after counterexample K-TRS-E-006（クラスタ反例の兼松への含意の確認） | K-TRS-E-006（MISIが鋼材のカテゴリー1・10を取扱数量ベースで算定・保証）は、商社一般で資材埋込炭素が不可視という前提を否定する。兼松自身でもFY2025にカテゴリー1がグループ全体へ拡大しており、兼松側の証拠と独立に同じ結論になる。棄却を維持。ただし兼松はカテゴリー10を算定しておらず（MISIとの差）、鋼材の加工段階の炭素は兼松では未算定のまま残る。 | K-TRS-E-006 |
| V-KANEMATSU-ER-007 | H-TRS-E-009 | contradicts | True | 2021〜2026 | KANEMATSU-equipment-W5 (opus/high) | origin re-validation after counterexample K-XE-008（兼松の目標型の決定要因の再検討） | K-XE-008により、独立系上場・非上場独立の他業種企業はすべて基準年比削減率型で、所有・統治構造は目標型の違いを説明しない。兼松の型を説明する候補として、(i)燃焼資産を持たない排出構造（有報：火力・石炭事業のない事業ポートフォリオ、Scope1,2は事業規模に照らし極めて低くSBT追加目標は非現実的）と、(ii)統合報告書2026で示されたトレーディング起点の事業モデルの自己規定（投資によるポートフォリオ組替えと対比し、顧客のScope3削減を価値化）がある。所有構造を機構とする仮説は兼松について支持されないため、企業固有仮説H-KANEMATSU-ER-001（v2）へ改訂した。 | K-XE-008 |
| V-KANEMATSU-ER-008 | H-TRS-E-008 | mixed | True | FY2024〜FY2025 | KANEMATSU-equipment-W5 (opus/high) | origin re-validation after counterexample K-XE-009（兼松での成立と適用範囲の再定義） | 兼松ではScope1+2/Scope3=0.44%（FY2025）で、東京本社は使用権資産7,696百万円中心の賃借（土地所有なし）であり、予測は成立する。住友商事（6.6%）は大型燃焼資産を連結しており、反証条件（5%以上）を満たすが、兼松とは連結資産構成が異なる。仮説は兼松について棄却されないが、商社一般への適用は過大であるため、適用範囲を『連結に大型燃焼資産を持たない商社』に限定した改訂版H-KANEMATSU-ER-002（v2）を登録した。 | K-XE-009 |
| V-KANEMATSU-ER-009 | H-TRS-E-001 | supports | True | 2025〜2026 | KANEMATSU-equipment-W5 (opus/high) | 事前登録予測・反証条件の点検（形成時未使用の統合報告書2026、J-STAGE子会社名義の論文所属を使用） | 反証条件（管工事業許可を持つグループ会社の空調・冷凍工事元請2件以上、またはJCM文書で兼松がEPC/施工者）を満たす証拠は新資料にもない。統合報告書2026に空調・換気・ZEB・クリーンルームの語はなく、GX推進体制は委員会・事務局（鉄鋼・素材・プラント統括室GXビジネス推進課）・GXアクセラレーターという企画・取りまとめ型で、施工部門を含まない。予測3（省エネ診断・JCM取りまとめの収益はセグメント・事業部単位で開示されない）は成立。予測1（今後のJCM・補助金案件でも設計施工は別主体）は新規JCM案件（フィリピン水田メタン）が設備案件でなく検定対象外、予測2（主要子会社に管工事業許可なし |  |
| V-KANEMATSU-ER-010 | H-TRS-E-002 | inconclusive | True | FY2021〜FY2025 | KANEMATSU-equipment-W5 (opus/high) | 事前登録予測の点検（対象会社数の年次系列〔形成時未使用〕による弾性の再計算と、統合報告書2026の目標型確認） | 予測の主要部（FY2026〜FY2027の電力39,000〜47,700MWh、Scope1+2≤30,000t、Scope2比率60〜75%）は対象期間が未到来で未検証。検定可能な部分では、統合報告書2026（2026年8〜9月）で目標は上限型（30,000t以下）のまま、設備効率・原単位KPIの新設はなく、予測3と整合。対象会社数で正規化すると電力は1社当たり−2.4%（FY2021→FY2025）、電力増加+5.8%は対象会社数増加+8.4%に追随しており、『収益に非弾性な背景負荷』は新しい正規化でも維持される。ただしFY2022→FY2023の−6.2%は排出原単位要因（Scope2/ |  |
| V-KANEMATSU-ER-011 | H-TRS-E-003 | supports | True | FY2025（2026年公表） | KANEMATSU-equipment-W5 (opus/high) | 事前登録予測・反証条件の点検（統合報告書2026で初めて開示された削減貢献量の事業別数値を使用） | 統合報告書2026で事業別の削減貢献量として初めて数値が出た環境パイル工法（13,349t）は削減貢献量の1.02%で、材料・炭素貯蔵系であって設備効率改善ではない。設備効率改善と同定できる項目はJCM冷凍・冷却案件の想定0.033%のみで、予測1（設備効率由来<1%）と整合し、反証条件（設備効率由来≥10%）は不成立。予測2（削減貢献量/Scope1+2≥25倍）はFY2025の48.4倍で成立（W2既使用）、予測3（2030年目標は引き上げられない限り達成扱いが続く）は2026年公表資料でも目標不変で成立。 |  |
| V-KANEMATSU-ER-012 | H-XE-01 | supports | True | 2003〜2026 | KANEMATSU-equipment-W5 (opus/high) | 兼松グループ内の法人別知識所在の点検（本体と子会社のJ-STAGE名義を比較、子会社名義はRUN-XE-02未使用） | 資本保有・取引を担う本体（兼松株式会社）名義ではSHASE・AIJ系の論文が確認できない一方、施工・製造を担う子会社兼松サステック（旧兼松日産農林）は木材保存・地盤工学分野で学会誌論文を持ち、2025年の土木学会論文集論文で所属（木材・住建事業部開発部）を原本で確認した。技術成果が技術判断を担う法人の名義に現れるという機構と整合し、反証条件（資本保有型本体が自ら設備研究を継続発表）は兼松では満たされない。ただし空調・熱に限ると、グループのどの法人にも研究が確認できず、予測1（本体＜設計・設備子会社）は0対0で兼松では識別力がない。機構の支持は空調以外の技術領域による。 |  |
| V-KANEMATSU-ER-013 | H-XE-03 | mixed | True | FY2021〜FY2025 | KANEMATSU-equipment-W5 (opus/high) | 兼松の年次Scope1+2変化の分解（RUN-TRS-E-01の入力を年次差分で再計算、対象会社数の年次系列を追加） | 兼松で年5%超のScope1+2変化はFY2022→FY2023（−6.2%）の1回のみで、その主因はScope2原単位の低下（−1,153t）とScope1の減少（−726t）であり、同年度に資産売却・算定定義変更・再エネ調達切替の開示は見当たらない（対象会社数は+3社で逆方向）。予測1（年5%超変化の大半に資産イベント・定義変更・調達属性変更が同年度開示される）は兼松の1事例では成立しない。原単位低下は電力事業者の排出係数の年次更新（外生）と推定され、分解式に『系統・事業者排出係数（外生）』の項がないことが限界として現れる。一方、運用効率項が小さいという主張とは矛盾せず（Scope1の減少 |  |
| V-KANEMATSU-ER-014 | H-TRS-E-010 | mixed | True | 2025〜2026 | KANEMATSU-equipment-W5 (opus/high) | 反証条件の点検（統合報告書2026の出資・設備導入事例を使用） | 兼松の新規脱炭素施策の多くは算定・認証・資金化（カーボンインセット、ISCC EU認証、JCMの検証）に分類され、仮説と整合する。しかし2025年9月のインドネシア屋根置き太陽光レンタル企業への出資は、性能（発電量）に依存する物理的なエネルギーサービスを資本で取り込む動きで、反証条件『性能保証を伴う物理サービスの事業化』に該当しうる潜在的反例（K-KANEMATSU-ER-001）である。出資比率・連結区分・性能保証の有無が未確認のため、反証は確定しない。 | K-KANEMATSU-ER-001 |
| V-CHUBU-ER-008 | H-XE-01 | mixed | True | 2014〜2026 | CHUBU-equipment-W5 (opus/high) | 中部電力の法人別役割（研究・実装・施工）と所属名義の対応を、著者未使用の議事録・過去有報・査読論文で検定 | 法人単位で見ると、提出会社は分社後も研究所を持ち原子力・再エネを運転する技術者・運転者型の本体で、本体所属の空調研究が継続しており（C-CHUBU-ER-013、C-CHUBU-ER-014）予測と整合。一方、建物空調という領域単位で見ると、設計・施工・運転（技術判断）の実務はミライズ（製品）、シーエナジー（設備運転）、トーエネック（施工）にありながら、研究成果は提出会社名義に現れる（C-CHUBU-ER-007、C-CHUBU-E-040）。『その法人本体が設計・施工・運転の役割を担うか』を領域単位で解すると中部電力は例外となり、法人単位で解すると整合する。仮説の判定単位（法人／技術領域）を |  |
| V-TEPCO-ER-011 | H-XE-01 | mixed | True | 2015〜2025 | TEPCO-equipment-W5 (opus/high) | 転用検定：本体の役割で技術名義が決まるという関係を東京電力グループ内の法人名義（10法人）に適用（作成者が使わなかった法人別照会） | 方向は整合：技術者・運転者型のHD（空調149件）・JFS（67件）・EP（61件）・東京都市サービス（11件）に名義が現れ、資本保有型のアット東京は0件。ただし2点で役割分類の精緻化が必要。(1) アット東京はDCの運用者（設備の運転主体）とみられるのに0件で、『運転者型』に分類すると例外になる（運転の技術判断を外部の設計・保守会社に委ねている可能性、または表記揺れ）。(2) 設計・施工型の東電設計は全187件と多いが空調は2件で、『設計者』の役割は分野（電力土木・構造か建築設備か）を限定しないと予測を誤る。H-XE-01の業種横断の予測は本データでは検定していない。 | K-TEPCO-ER-002 |
| V-TEPCO-ER-012 | H-XE-03 | inconclusive | True | FY2023〜FY2024 | TEPCO-equipment-W5 (opus/high) | 予測1の東京電力への転用：FY2023→FY2024のScope1+2の変化と、同年度の資産イベント・定義変更・調達属性の開示の有無 | Scope2（マーケット基準）は590万t→490万t（−16.9%）、Scope1は20万tで不変。年5%超の変化だが、有報には増減理由の記載がなく、マーケット基準（電力購入先ごとの排出係数）という算定注記のみ。調達属性の変化が寄与している可能性は算定方法から示唆されるが、予測1の『同年度に開示される』は有報では確認できない。建物設備の運用排出がScope2のどの部分に含まれるかも開示がない。ESGデータ集は未取得。 |  |
| V-ITOCHU-ER-006 | H-XE-01 | supports | True | 2015〜2025 | ITOCHU-equipment-W5 (opus/high) | 予測1（資本保有型本体の空調論文は同グループの設計・熱供給・設備子会社より少ない）を、RUN-XE-02と同一手順のJ-STAGE所属照会で、作成者が照会していない伊藤忠のグループ・持分会社12名義に拡張して検定（RUN-ITOCHU-ER-02）。 | 本体0件に対し、熱供給の運転法人（東京都市サービス11件）、建材製造（大建工業9件、換気9件）、設備施工（中設エンジ2件）に成果があり、資本保有・管理・開発の名義（アーバンコミュニティ、都市開発、プランテック、エネクス本体の空調）は0件だった。知識が「技術判断を担う法人」の名義に現れる型は伊藤忠グループ内でも再現した。例外的に、総合建設の西松建設（持分22%）は全70件中空調2件と少なく、施工者型本体なら研究が出るという対の命題は弱い（M1の閾値5件を下回る）。 |  |
| V-ITOCHU-ER-007 | H-XE-03 | supports | True | FY2021〜FY2025 | ITOCHU-equipment-W5 (opus/high) | 予測1（年5%超のScope1+2変化の大半に資産・定義・調達属性の事象が同年度に開示）と、建物設備の運用排出がScope3側に置かれる命題を伊藤忠の5か年系列で検定（RUN-ITOCHU-ER-01）。 | ±5%超の2回とも同年度に資産イベントまたは境界・係数の事象があり（2/2）、運用効率のみで5%超を説明する開示はない。建物設備の運用排出は加盟店分がカテゴリ14（Scope1+2の約0.5倍）に置かれ、命題と整合する。予測2（カテゴリ11の変動様式）は伊藤忠のカテゴリ11が2年度（70・73百万t）しかなく、商品の使用（燃料等）で建物ではないため検定できない。 |  |
| V-SOJITZ-ER-006 | H-XE-01 | supports | True | FY2014〜FY2025 | SOJITZ-equipment-W5 (opus/high) | 予測3（需要側事業を新設しても本体の役割が資本保有にとどまる場合、本体所属の設備研究は増えない）を、作成者が用いたJ-STAGE所属件数ではなく、双日の有報研究開発欄（FY2020を補完）と、空調事業会社取得（2021・2023・2025年）後の本体の役割記述で判定。 | 双日は2021年以降、空調・機械設備の事業会社を相次いで取得した（需要側事業の新設）が、研究開発欄はFY2014・FY2020・FY2023〜FY2025で特記事項なしのままで、本体は「資金面の支援」「自律経営を目指し主導権を握らない」と役割を資本・経営支援に限定している。設計、NEBB調整、BIM・予知保全などの技術は事業会社の名義で示される。予測3と整合。 |  |
| V-SOJITZ-ER-007 | H-XE-03 | supports | True | FY2019〜FY2025 | SOJITZ-equipment-W5 (opus/high) | 予測（年5%超のScope1+2変化に資産・定義・属性のいずれかが同年度に開示される、Cat11の変動様式は算定アルゴリズムで決まる）を、双日のFY2019〜FY2025系列（版の違いを明記）と環境データサマリのScope3算定方法で判定（RUN-SOJITZ-ER-01）。 | ±5%超の年度変化は2回（2019→2020年度−18.8%、2022→2023年度−18.1%）で、いずれも資産事象と同年。他の4回は±3.4%以内。属性項は0.4〜2.8%。運用効率の定量開示はない。建物設備の排出の所在については、冷凍空調機器の冷媒HFC漏洩が2024年度から連結Scope1の内側に計上された（約0.5%）ことが新たに確認され、建物・施設設備の排出が算定定義の変更で境界内へ入る経路があることを示す。Cat11は「使用時に直接排出する物品（自動車・機械等）」「販売重量×原単位」の数量型だが、単年度しかなく変動様式の予測は検定できない。 |  |
| V-KEPCO-ER-010 | H-XE-01 | supports | True | 2015〜2025 | KEPCO-equipment-W5 (opus/high) | 関西電力グループ10名義の役割（技術者・運転者／設計／資本保有・通信）と空調文献件数の対応を検定 | 技術者・運転者型の本体（126件）と熱源の所有・運転法人Kenes（18件、比率75%）、設計法人ニュージェック（16件）に空調文献があり、不動産保有の関電不動産開発（3件）、施設管理受託の関電ファシリティーズ（0件）、通信のオプテージ（0件）、送配電（0件）で少ない。本体の研究は途絶していない。予測の向きと整合し反証条件は不成立。ただし施設の運転管理を担う関電ファシリティーズと、DCを運営するオプテージに空調文献が無い点は、『運転者なら成果が出る』の単純形に対する緊張として残る。 |  |
| V-KEPCO-ER-011 | H-XE-03 | supports | True | FY2021〜FY2024 | KEPCO-equipment-W5 (opus/high) | 関西電力のScope1+2・Scope3の年次変化（FY2021〜FY2024、図版から取得）と資産イベント・定義変更の同時性を検定 | Scope1+2の年5%超の変化は2023年度（−13.8%）のみで、同年度に高浜1・2号機の再稼働による火力発電電力量−13.6%という資産イベントがある。火力1MWh当たりの原単位変化は年4%以内。Scope3の大変化（カテゴリ3の2022年度+131%、カテゴリ13の2023年度の急増）は算定対象の拡大・計上区分の再整理と同年度。カテゴリ11（ガス・不動産・通信販売、売却量×原単位型）は+6〜9%・0%で緩やか。予測1と整合し、反証条件（運用効率のみで年5%超の削減）は不成立。 |  |
| V-OBAYASHI-ER-006 | H-XE-03 | mixed | True | FY2021〜FY2025 | OBAYASHI-equipment-W5 (opus/high) | 事前登録予測1の照合。大林組の連結・単体Scope1+2の年次系列（FY2021〜FY2025）で年5%超の変化を抽出し、同年度の再エネ調達・燃料属性・資産・定義の記載と対照（作成者が使っていない単体エネルギー表を使用）。 | 年5%超の変化は連結3件（−22.6・−5.2・+7.4%）、単体3件（−27.7・−7.2・−8.5%）。連結2021→22・2022→23と単体2021→22は再エネ調達（単体再エネ822→63,084→111,864MWh）と同年度、単体2024→25は軽油代替燃料の拡大と同年度で、調達属性の項が大きいことは支持される。ただし（a）連結2023→24の+7.4%（単体以外のScope1+29%）は同年度の資産・定義事象を確認できず、（b）2021→22の連結減少の過半（45.6千t）はScope1（建設現場の軽油使用量−9%）で、属性・資産・定義・運用効率のいずれでもない「施工量（活動量 |  |
| V-OBAYASHI-ER-007 | H-XE-01 | supports | True | 1966〜2026 | OBAYASHI-equipment-W5 (opus/high) | 反証条件の照合（技術者・施工者型の本体で設備研究が途絶し子会社のみに移るか）。大林組本体名義の技術研究所報（1966創刊〜2026）と、設備子会社オーク設備工業の公開情報を対照。 | 大林組本体は設計・施工の技術判断を担い（設計本部設備設計部、技術研究所、C-OBAYASHI-E-048、C-OBAYASHI-E-049）、本体名義の研究所報は1966年創刊から2025年号まで空調・換気・熱環境の題名を継続して含む（C-GCN-E-016、C-OBAYASHI-E-022）。設備子会社オーク設備工業は一級建築士事務所と設計・監理を営業種目に持つが（C-OBAYASHI-ER-011）、研究刊行物は今回の取得範囲にない。反証条件（本体の研究途絶・子会社への移転）は成立しない。判定：supports（弱）。総合建設本体は「技術判断を担う本体」の典型であり、識別力は資本保有型の本 |  |
| V-SHIMIZU-ER-009 | H-XE-03 | supports | True | FY2017〜FY2025 | SHIMIZU-equipment-W5 (opus/high) | 清水のScope1+2の版間変化（有報FY2022・FY2024、公式サイト）を予測1（年5%超の変化には資産イベント・定義変更・調達属性変更が同年度に開示される）に照合 | 2022年度実績214,709t（2017年度基準275,575t比−22%）から2023年度基準325,340tへの+51.5%の跳ねは、基準年の再設定と目標体系の変更（定義変更）と同時に開示されており、運用効率では説明できない規模で予測1と整合。2023年度基準→2025年度実績の−5.6%（2年、年率約−2.8%）は年5%未満で、同時期に新規着工現場の電力100%再エネ化（調達属性、C-SHIMIZU-E-025）が開示されている。運用効率のみによる年5%超の削減の開示はなく、反証条件は不成立。 |  |
| V-SHIMIZU-ER-010 | H-XE-01 | supports | True | FY2017〜FY2024 | SHIMIZU-equipment-W5 (opus/high) | 清水の研究開発費の本体（単体）比率8年系列と、技術成果の名義・流通経路（FY2019有報）を予測（技術者・運転者型の本体では本体名義の設備研究が継続）に照合 | 設計・施工の技術判断を担う本体型の清水では、研究開発費の94.9〜98.6%が当社（単体）に計上され（FY2017〜FY2024）、技術研究所（252人）を本体が保有し（C-SHIMIZU-E-015）、空調・熱の成果は本体名義で8年連続記載される（C-SHIMIZU-ER-005）。子会社（テクネット）は技術商品の流通を担うが研究名義は本体に残る。研究の子会社への移転は観測されず、予測と整合。 |  |
| V-TAKENAKA-ER-005 | H-XE-01 | supports | True | 全期間（2026-12-06時点） | TAKENAKA-equipment-W5 (opus/high) | 竹中グループ内の法人別検定：著者が用いたC-XE-006（2015〜2025年・本文語『空調』の法人横断件数）とは別に、グループ内の役割の異なる法人（設計施工本体、土木子会社、建物管理子会社、設備工事子会社、持株会社）のJ-STAGE所属件数を取得（S-TAKENAKA-ER-002）。反証条件の後 | 設計・施工・研究を担う本体（竹中工務店）は全誌3,867件・空調学会大会1,019件で、索引上の年代別件数も1990年代138件→2020〜2026年330件と途絶していない（C-TAKENAKA-E2-024。年代別内訳はmetadata_onlyの索引応答のみに依拠し未確認、総数は本タスクで再確認）。資本保有体の持株会社TAKプロパティは該当なし、設備工事子会社TAKイーヴァックも該当なし、建物の運転・管理を担うアサヒファシリティズは8件（2024年のスマートビル研究を含む）と少数ながら存在した。空調特許の出願人も本体である（C-TAKENAKA-E2-025）。予測（資本保有体の本体は少 |  |
| V-TAKENAKA-ER-007 | H-XE-03 | mixed | True | 2019〜2025 | TAKENAKA-equipment-W5 (opus/high) | 竹中グループのScope1+2の年次変化（2019〜2025年）を、同年度に開示された資産イベント・定義変更・調達属性の変更と照合し、単体の建設活動量（延べ床面積・軽油・電力）との連動を確認（RUN-TAKENAKA-ER-01 §1・§2、著者未使用の単体マテリアルフロー系列）。予測2は既存の竹中 | 前年比5%超の変化は4年（2021年−8.6%、2023年+47.5%、2024年−33.2%、2025年−27.9%）。2025年は合計の算定基準がロケーション基準からマーケット基準に切り替わり（減少の約51%）、GHG化の注記もあり、予測1の『調達属性・定義変更』に該当する。2023年は第三者検証開始の注記があるが数値への影響は不明。2021年・2024年は開示された定義・資産イベントがなく、グループScope1は単体の軽油使用量とr=0.97で連動しており、主因は施工活動の燃料使用量（工事の進捗・工種構成）である。運用効率のみで年5%超の削減を同一境界で定量開示した例はなく、反証条件は成 | K-TAKENAKA-ER-001 |
| V-TAISEI-ER-004 | H-XE-03 | inconclusive | True | FY2022〜FY2024 | TAISEI-equipment-W5 (opus/high) | 大成建設のScope1+2・Scope3（カテゴリ1+11）の基準年更新と変化幅で会計回路の各項を点検 | Scope1+2は2022年度318千t→2024年度305千t（−4%、2年で年5%未満）で、基準年値は対象会社追加により更新されており「定義・範囲変更」項の存在は確認できる。ただし年5%超の変化がなく予測1の検定対象にならない。カテゴリ1+11は7,458千t→5,393千t（−28%）でScope1+2の約18倍の規模にあり、建物設備の運用排出がScope3側に置かれる構図とは整合するが、カテゴリ11単独の系列・算定方法は未取得で、変動様式の判定はできない。 |  |
| V-TAISEI-ER-005 | H-XE-01 | supports | True | 2015〜2025 | TAISEI-equipment-W5 (opus/high) | 大成グループ内の本体（設計施工・技術判断）と設備施工子会社（大成設備）のJ-STAGE所属件数を比較（著者のRUN-XE-02とは別に検索を再実行） | 所属「大成建設」×「空調」（2015〜2025年）は253件で著者の集計（C-XE-006）を再現し、所属「大成設備」は3件（実測解析1件、取扱説明書指針2件）にとどまった。大成設備は空調・衛生・電気の施工を担う専門工事会社だが技術判断（設計・仕様決定）は本体にあり、知識の名義は施工の担い手ではなく技術判断の担い手に現れるという予測と整合する。同時に「設計・施工・専門工事の本体」を一括りにすると、グループ内で技術判断を持たない施工子会社は例外となるため、役割の判定は「施工」ではなく「技術判断」で行う必要がある。 |  |
| V-EXEO-ER-014 | H-XE-03 | supports | True | FY2020〜FY2025 | EXEO-equipment-W5 (opus/high) | 予測の検定（エクシオFY2024→FY2025のScope1+2変化） | FY2025のScope1+2変化は−7.5%（5%超）で、同年度に電力調達属性の変更（自社管理拠点の再エネ由来電力100%達成）と車両の電動化（EV等100%）が開示されており、予測1（5%超の変化の大半に資産・定義・調達属性の変化が同年開示される）と整合。運用効率（拠点設備の運転改善）による削減の定量開示は無い。予測2（Cat11の変動様式は算定アルゴリズムで決まる）について、エクシオのCat11は売上原単位が年々低下（1.25→1.15t/百万円）しつつ当年は売上と同方向で、金額原単位型の変種とみられるが算定法は非開示。 |  |
| V-KAJIMA-ER-004 | H-XE-01 | supports | True | 2015〜2026 | KAJIMA-equipment-W5 (opus/high) | 鹿島グループ内の法人別検定：本体（設計・施工の技術判断）、建物総合管理子会社（運用・保全）、設備工事子会社（施工）のJ-STAGE所属件数と題名の主題を照会（作成者は本体の件数のみ使用、子会社は未使用） | 技術判断を担う本体は空調226件・BEMS34件で予測と整合。運用・保全を担う鹿島建物総合管理は27件（空調21件）で、題名は竣工後の運用実績・保全データ解析・換気量実測など自らの役割（運転・保全）に対応した主題に集中した。施工実体の一部を担うクリマテックは6件と少なく、主題は給水設計原単位など設計寄り。技術知識は役割を担う法人の名義に、役割に対応した主題で現れるという機構はグループ内でも再現した。反証条件（技術者型本体での研究途絶）には当たらない。補足：施工を担う子会社の件数が少ないことは、施工実務の知識が論文化されにくいことを示唆し、M1を『設計・運転の判断』に限定する方が精確である。 |  |
| V-KAJIMA-ER-006 | H-XE-03 | mixed | True | FY2021〜FY2025 | KAJIMA-equipment-W5 (opus/high) | 予測1の検定：グループScope1+2の年5%超変化と同年度の開示事象の照合、Scope1と単体建設現場化石燃料の連動（作成者未使用のScope1・2別系列と単体エネルギー表、RUN-KAJIMA-ER-01）。予測2は単体カテゴリ11で確認 | 年5%超の変化は2回（FY2022 +14.7%、FY2025 −8.8%）。FY2025は調達属性の変更（グリーン電力の初計上、カーボンニュートラル都市ガス）が同年度に開示され整合するが、属性項で説明できるのは一部で、現場化石燃料も−12%であった。FY2022は資産イベント・定義変更・属性変更の開示がなく、現場化石燃料+26%（活動量）と同時に起きた。Scope1の変化は現場燃料とr=0.996で連動し、総合建設のScope1+2は建物設備の運用ではなく施工の活動量が支配する。予測1の『大半』は1/2で成立しない。予測2（竣工コホート×供用年数型のカテゴリ11は売上の5倍以上変動）は単体1 | K-KAJIMA-ER-001 |
| V-MEC-ER-009 | H-XE-03 | mixed | True | FY2019〜FY2025 | MEC-equipment-W5 (opus/high) | 予測1（年5%超のScope1+2変化の大半に資産イベント・定義変更・調達属性変更のいずれかが同年度に対応）と反証条件（同一境界・同一係数での運用効率のみによる年5%超削減の定量開示）を、三菱地所のESGデータ年次系列FY2019〜FY2025（境界注記・延床面積・再エネ量・ガス熱量）で年度ごとに分 | 5%超の変化5回のうち4回（FY2021境界変更＋再エネ、FY2022再エネ、FY2023延床面積−13.2%＋ガス係数低下、FY2025再エネ61.9→100%）は同年度の資産・定義・調達属性で説明でき、予測1は成立。反証条件の定量開示は無く、統合報告書2026は省エネ・運用改善を挙げるが寄与量を示さない（C-MEC-ER-012）。ただしFY2020の−13.3%は電力使用量−17.5%（テナント込み境界）が主因で、再エネは+2ポイントのみ、延床面積は+2.8%であり、4項のどれにも当たらない需要側の活動量（在館）変動である（K-MEC-ER-001）。分解式に需要・活動量項が必要。 | K-MEC-ER-001 |
| V-TAKASAGO-ER-009 | H-XE-01 | supports | True | 2015〜2025 | TAKASAGO-equipment-W5 (opus/high) | 作成者が用いた本体件数（RUN-XE-02）に加え、未使用の子会社名義（日本ピーマック、TMES、旧丸誠）のJ-STAGE所属件数と題名で、技術判断を担う法人の名義に成果が出るかを確認 | 設計・施工を担う本体（211件）、機器の設計・製造を担う日本ピーマック（20件：水熱源ヒートポンプ、潜顕分離、ウォールスルー空調等の機器開発・実証）、運転・保守・設備総合管理を担うTMES（11件：データセンター熱源改修後の性能検証、LCC削減、異常検知）のいずれにも、それぞれの役割に対応する主題の成果が名義として現れた。役割に応じて知識の所在が分かれるという命題と整合する。ただし高砂グループには資本保有のみの本体が無く、予測1・3の対照（資本保有体に成果が出ない）は検定できないため、支持は弱い。 |  |
| V-TAKASAGO-ER-011 | H-XE-03 | inconclusive | False | 2019〜FY2025 | TAKASAGO-equipment-W5 (opus/high) | 高砂の有報でScope1+2の年度系列・変化要因の開示を点検 | 高砂の有報は2019→2024年度の累計△24.4%と施策（HV・EV化、LED化、コーポレートPPA等の再エネ電力、空調の効率的利用、施工プロセス改革）を記すが、年度別系列がなく、年5%超の変化の年度と同年度の事象を対応づけられない。施策に調達属性（PPA）が含まれる点は分解式と矛盾しない。Scope1+2（約8千t）はScope3（約5,402千t）の約0.15%で、建物設備の運用排出がScope3側に置かれるという命題と整合するが、予測1・2は検定できない。 |  |
| V-SANKI-ER-007 | H-XE-01 | supports | True | 2000〜2025 | SANKI-equipment-W5 (opus/high) | pre-registered prediction check（予測2：本体が設計・施工を内製する技術者型では本体名義の成果が子会社以上）：作成者未使用の2000〜2014年と子会社6名義のJ-STAGE所属件数（RUN-SANKI-ER-03）、R&D体制の一次資料 | 三機は本体が設計・施工管理・研究を担う専門工事会社で、R&Dセンター（53名）と三機テクノセンターは本体にある。J-STAGEの所属件数は本体が2000〜2014年360件・2015〜2025年159件に対し、施工を受託する100%子会社（三機テクノサポート2件、三機産業設備は応答なし）や環境系子会社（三機化工建設4件ほか応答なし）はごく少ない。技術判断を担う法人本体に設備知識の名義が現れるという予測と整合し、反証条件（技術者型の本体で研究が途絶し子会社に移る）には当たらない。補足：本体の年あたり件数は約24件→約14件に減ったが、研究開発費は増えており（C-SANKI-ER-012）、名義の |  |
| V-SANKI-ER-009 | H-XE-03 | mixed | True | 2020〜2025年度 | SANKI-equipment-W5 (opus/high) | pre-registered prediction check（予測1：年5%超のScope1+2変化の大半に資産イベント・定義変更・調達属性変更が同年度開示）：W2未使用の2021年度を含む三機のScope1・Scope2系列（ESGデータ2026、RUN-SANKI-ER-02） | 年5%超の変化は3回（2022年度−30.5%、2023年度−14.7%、2025年度−20.2%）。2023年度は自己託送型太陽光PPAの運用開始、2025年度は他拠点の再エネ電力契約という調達属性・資産イベントが同年度に開示され、Scope2の減少（−17.7%、−26.4%）が主因で整合する。2022年度（Scope2−41%）は同年度の開示を確認できず、3回中2回の説明で「大半」は形式上成立する。ただし2023年度・2025年度はエネルギー使用量も−10.5%・−8.7%と大きく、Scope1も−11%・−13%で、運用・活動量の項が年数%以下にとどまるとは言い切れない（効率と活動量の |  |

## 転用（14）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|
| X-TRS-E-001 | H-KANEMATSU-E-01 | KANEMATSU | MISI | partially_supported | V-TRS-E-002 | 適用条件：本社をテナントとして賃借し、建築設備工事を事業としない商社。差分：MISIは加工・製造拠点を自ら運転し、Scope2の主要源となるため『責任は顧客・貸主側』は生産設備に不適用。 |
| X-TRS-E-002 | H-KANEMATSU-E-02 | KANEMATSU | MISI | partially_supported | V-TRS-E-004 | 集中構造は成立（加工系子会社・上位4か国で電力約8割）。管理方法は逆（MISIは基準年比削減目標＋設備運用）。管理方法は所有・統治構造に依存する可能性→H-TRS-E-009。 |
| X-TRS-E-003 | H-KANEMATSU-E-03 | KANEMATSU | MISI | refuted | V-TRS-E-006 | MISIは削減貢献量指標を用いず、削減率目標と製品炭素（ECOBO・CFP/EPD）で環境価値を定義。共通点は設備効率改善が中心でないことのみ。 |
| X-TRS-E-004 | H-KANEMATSU-E-04 | KANEMATSU | MISI | refuted | V-TRS-E-008 | MISIは鋼材のカテゴリー1・10を取扱数量ベースで算定・保証。原仮説自体も兼松で棄却（V-TRS-E-007）。 |
| X-TRS-E-005 | H-MISI-E-01 | MISI | KANEMATSU | partially_supported | V-TRS-E-010 | 素材上流（鋼材・木材）接続と設備事業の不在は兼松でも成立。ただし兼松はJCM冷凍設備・省エネ診断の非施工型関与を持つため『限られる』は不適用。 |
| X-TRS-E-006 | H-MISI-E-02 | MISI | KANEMATSU | not_applicable | V-TRS-E-012 | 兼松は鉄鋼の収益比率が約19%で利益は鋼材価格と独立に増加。セグメント構成が異なり鋼材市況駆動のモデルは不適用。 |
| X-TRS-E-007 | H-MISI-E-03 | MISI | KANEMATSU | refuted | V-TRS-E-014 | 兼松グループには省エネ診断機関・JCM方法論提案・一級建築士事務所など設備・建築系の技術機能が存在。 |
| X-TRS-E-008 | H-TRS-E-008 | KANEMATSU | ITOCHU | proposed |  | 総合商社への持ち出し。発電・資源権益を持つ場合はScope1+2が大きく適用外の可能性。MISIの親会社で連結範囲の重複に注意（MISIは持分法）。 |
| X-TRS-E-009 | H-TRS-E-009 | MISI | ITOCHU | proposed |  | MISIの削減率目標が親会社方針と整合するかを親会社側の記録で確認する。親会社の目標型・子会社への展開方法を比較。 |
| X-TRS-E-010 | H-TRS-E-009 | MISI | MARUBENI | proposed |  | 同上（もう一方の50%株主）。両親会社の方針差がMISIの目標型にどう反映されるか。 |
| X-TRS-E-011 | H-TRS-E-010 | KANEMATSU | SOJITZ | proposed |  | JCM・再エネ案件を持つ総合商社で、設備関与が仲介（MRV・資金化）型か、所有・運転型かを比較。 |
| X-XE-015 | H-TRS-E-008 | TRS | TRG（総合商社5社） | partially_supported | V-XE-015 | 4社で<2%、住友商事は6.6%で固有モデル。 |
| X-XE-016 | H-TRS-E-009 | TRS | GCN・HVC・EIC・RED | refuted | V-XE-016 | 他業種では所有構造にかかわらず基準年比削減率型が標準。 |
| X-XE-017 | H-TRS-E-010 | TRS | TRG | not_applicable | V-XE-017 | 総合商社は物理サービス会社を資本で保有するため仲介モデルの外。 |

## 反例（17）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-TRS-E-001 | H-KANEMATSU-E-01 | KANEMATSU | KANEMATSU | revalidated | KANEMATSU-equipment-validation | 兼松はタイの新設産業用冷蔵倉庫へのNH3/CO2間接冷却システム導入（JCM設備補助、2016年採択）の代表事業者で、自然冷媒冷蔵倉庫用高効率冷凍機の方法論TH_AM011の提案者（GEC記録）。兼松ペトロ低炭素化推進室は国の省エネ診断機関として計測・診断を行う。『潜在的接続に留まる』の反例。 |
| K-TRS-E-002 | H-KANEMATSU-E-01 | KANEMATSU | KANEMATSU | revalidated | KANEMATSU-equipment-validation | 兼松グループは冷蔵倉庫業（兼松食品）・久喜工場・小倉油槽所を保有・運転し、2015年時点でも冷蔵庫事業と遮熱塗料開発があった。『運転の責任主体は顧客や貸主側』は自社保有設備には当てはまらない。 |
| K-TRS-E-003 | H-KANEMATSU-E-02 | MISI | KANEMATSU | revalidated | KANEMATSU-equipment-validation | MISIは同じ商社クラスタで、Scope2主体・加工拠点集中という同じ排出構造を持ちながら、基準年比50%削減目標の下でオンサイト太陽光・再エネ切替・電動フォークリフトなど設備運用で管理する。『設備運用よりも取引ポートフォリオ選択で管理』は商社の業態から導かれる構造ではなく兼松の方針選択。 |
| K-TRS-E-004 | H-KANEMATSU-E-03 | KANEMATSU | KANEMATSU | revalidated | KANEMATSU-equipment-validation | 予測『削減貢献量目標は引き上げられる』に反し、FY2024実績1,151,264tが既に2030年目標1,000,000tを超えた後も、FY2025開示で2030・2050年目標は据え置かれ、FY2025目標800,000tは実績の61%。 |
| K-TRS-E-005 | H-KANEMATSU-E-04 | KANEMATSU | KANEMATSU | revalidated | KANEMATSU-equipment-validation | FY2025にScope3カテゴリー1の算定範囲が兼松グループ全体へ拡大し、鉄鋼・素材・プラントは鋼板・条鋼・鋼管・一般鋼材・木材加工を継続。事前登録した反証条件2つがともに成立。 |
| K-TRS-E-006 | H-KANEMATSU-E-04 | MISI | KANEMATSU | revalidated | KANEMATSU-equipment-validation | MISIは鋼材の購入品（カテゴリー1）と加工（カテゴリー10）を取扱数量ベースで算定し保証を受けており、商社の資材埋込炭素が不可視という前提はクラスタでも成立しない。 |
| K-TRS-E-009 | H-MISI-E-03 | KANEMATSU | MISI | revalidated | MISI-equipment-validation | 同クラスタの兼松では、省エネ診断機関（兼松ペトロ低炭素化推進室）、JCM冷凍設備方法論の提案、一級建築士事務所登録子会社など、設備・建築系の技術機能がグループ内に公開資料で現れる。商社に設備系専門組織が現れないという一般化への反例。 |
| K-XE-008 | H-TRS-E-009 | 高砂・鹿島・大林組・清水・エクシオ・竹中の削減目標（他クラスタ） | KANEMATSU,MISI | revalidated | KANEMATSU-equipment-validation,MISI-equipment-validation | 独立系上場・非上場独立のいずれも基準年比削減率型で、上限キャップ＋削減貢献量型は兼松のみ。目標型が所有・統治構造に従うという機構は業種横断で支持されない。 |
| K-XE-009 | H-TRS-E-008 | 住友商事FY2025（Scope1+2 7,284千t、Scope3 110,169千t） | KANEMATSU,MISI | revalidated | KANEMATSU-equipment-validation,MISI-equipment-validation | カテゴリ1を算定する総合商社でScope1+2/Scope3=6.6%となり反証条件（5%以上）が成立。仮説の適用範囲を「連結に大型燃焼資産を持たない商社」に限定する必要。 |
| K-JPOWER-ER-001 | H-XE-01 | J-STAGE所属：電源開発（本体）と設計・施工・環境設備子会社（S-JPOWER-ER-001） | JPOWER,TEPCO,KEPCO,CHUBU | revalidated | XFER-equipment-CROSS | 電源開発の本体は技術者・運転者型で全1,140件を本体名義で発表するが、空調は15件（建物主題5件）で、発表はダム・ボイラ・ガス化・揚水・石炭灰・脱硫に集中し、子会社名義でも空調0件。『本体の役割』を領域横断で分類すると技術者・運転者型の例外になる。役割を設備領域（プラント・土木／建物・需要側）ごとに定義し直すべき。 |
| K-JPOWER-ER-002 | H-XE-03 | 電源開発 ESGデータ FY2023〜FY2025（S-JPOWER-E-002） | JPOWER,KEPCO,SUMITOMO_CORP | revalidated | XFER-equipment-CROSS | 発電事業者の国内Scope1のFY2024 +6.4%は石炭使用+5.6%・発電+4.2%の活動量（稼働）が主項で、分解式『資産イベント＋定義変更＋調達属性＋運用効率』のいずれにも当たらない。またFY2025はScope1 -5.7%（海外-25.8%）をScope2の定義変更+93万tが相殺し、合計の年変化が5%未満に隠れる。燃焼資産を持つ主体では活動量項を加え、項別に検定すべき。 |
| K-KANEMATSU-ER-001 | H-TRS-E-010 | KANEMATSU | KANEMATSU,MISI | revalidated | MISI-equipment-validation | 兼松は2025年9月にインドネシアで屋根置き太陽光のレンタル事業を営むPT Alam Energy Indonesiaへ出資し、事業拡大と脱炭素ソリューション提供を推進すると述べる。性能（発電量）に依存する物理的エネルギーサービスを資本で取り込む動きで、『専門・中堅商社の設備関与は情報と資金の仲介に限られ、性能保証を伴う物理サービスは現れない』への潜在的反例。出資比率・連結区分・性能保証の有無は未確認で、成立は条件付き。 |
| K-TEPCO-ER-002 | H-XE-01 | TEPCO | TEPCO | revalidated | XFER-equipment-CROSS | 東京電力グループ内で、DCを運用する持分法会社アット東京の名義の文献は0件、設計会社の東電設計は全187件中空調2件。役割『運転者』『設計者』は対象分野（建築設備か否か）と運転の内製・委託を限定しないと名義の所在を予測できない。 |
| K-OBAYASHI-ER-001 | H-XE-03 | OBAYASHI | OBAYASHI | open | equipment-CROSS-validation | 大林組連結のScope1+2は2021→2022年度に−22.6%（83.7千t減）で、再エネ調達（Scope2）の寄与は38.1千tにとどまり、過半はScope1（建設現場の軽油使用量−9%）の減少であった。総合建設の自社排出は施工量（活動量）に比例する燃料燃焼が支配的で、H-XE-03の分解式（資産イベント＋定義変更＋調達属性＋運用効率）には活動量の項がない。施工会社に適用する際は活動量項を加えるか、資産イベントの定義に施工量変動を含めることを明示する必要がある。 |
| K-TAKENAKA-ER-001 | H-XE-03 | TAKENAKA | TAKENAKA,SHIMIZU,KAJIMA,TAISEI,OBAYASHI | revalidated | XFER-equipment-CROSS-revalidation（H-XE-03 発見元） | 竹中グループのScope1+2の前年比5%超の変化4年のうち、資産イベント・定義変更・調達属性の開示を伴うのは2025年（マーケット基準への切替が減少の約51%）と2023年（第三者検証開始、影響不明）のみで、2021年・2024年はグループScope1が単体の施工用軽油使用量（r=0.97）と連動した。元請の自社排出には『施工活動量（工事の燃料・電力投入）』の項が支配的で、H-XE-03の関係式（資産イベント＋定義変更＋調達属性＋運用効率）に欠けている。また竹中のカテゴリ11振幅は売上の4.6倍で予測2の5倍閾値をわずかに下回る。 |
| K-KAJIMA-ER-001 | H-XE-03 | KAJIMA（S-GCN-E-001 pp.5-7、FY2021〜FY2025） | SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA | revalidated | SHIMIZU-equipment-validation,TAISEI-equipment-validation,OBAYASHI-equipment-validation,TAKENAKA-equipment-validation | 鹿島グループのScope1+2のFY2022の+14.7%は、資産イベント・算定定義変更・調達属性変更の開示を伴わず、単体の建設現場化石燃料+26%と同時に起きた（Scope1と現場燃料の対数変化r=0.996）。総合建設のScope1+2は施工の活動量に支配され、H-XE-03の分解式（資産イベント＋定義変更＋調達属性＋運用効率）には活動量の項が欠けている。予測1『年5%超変化の大半に同年度の事象開示』は鹿島で1/2。 |
| K-MEC-ER-001 | H-XE-03 | 三菱地所 ESGデータFY2019〜FY2020（S-MEC-E2-030）・クラウドBEMS論文（S-MEC-ER-002） | MEC | revalidated | XFER-equipment-CROSS | 三菱地所のFY2020のScope1+2 −13.3%は、テナント込み境界の電力使用量−17.5%がScope2 −17.3%とほぼ同率で動いたもので、再エネ比率は+2ポイント、総延床面積は+2.8%であり、分解式『資産イベント＋定義変更＋調達属性＋運用効率』のどれにも当たらない需要側の活動量（在館）変動である（COVID-19下と同時期）。K-JPOWER-ER-002の活動量項を需要側にも加える必要を示す。 |
