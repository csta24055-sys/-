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

## 資料（28）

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
| S-TRS-E-001 | company_web | 兼松株式会社（兼松ペトロ株式会社） | 2025（ファイル更新時刻から推定、資料に日付なし） | 資料作成時点（未記載） | full |  | 兼松 GXアクセラレーション資料『工場の低炭素化支援』（兼松ペトロ 省エネ低炭素支援サービス） | https://d11k6pweekc5r2.cloudfront.net/4fc335af47b5f95e26a8020ed3401146/common/assets/pdf/business/gx/gx-acceleration/%E5 |
| S-TRS-E-002 | company_web | 兼松株式会社 | 2025（推定、資料に日付なし） | 平成26年度〜令和5年度の案件一覧 | full |  | 兼松 GXアクセラレーション資料『JCM海外設備補助事業』 | https://d11k6pweekc5r2.cloudfront.net/4fc335af47b5f95e26a8020ed3401146/common/assets/pdf/business/gx/gx-acceleration/JCM |
| S-TRS-E-003 | company_web | 兼松株式会社 | 2025（推定） | 資料作成時点（未記載） | full |  | 兼松 GXアクセラレーション資料『デマンドレスポンス』（GridBeyond連携） | https://d11k6pweekc5r2.cloudfront.net/4fc335af47b5f95e26a8020ed3401146/common/assets/pdf/business/gx/gx-acceleration/%E3 |
| S-TRS-E-004 | public_agency_registry | 公益財団法人地球環境センター | 不明（頁に更新日なし） | 2018年採択〜登録（TH022, 30 Oct 25） | full |  | 地球環境センター（GEC）JCM事例紹介『食品工場への0.8MW太陽光発電及び高効率冷凍機の導入』（タイ、2018年採択） | https://gec.jp/jcm/jp/projects/18pro_tha_05/ |
| S-TRS-E-005 | public_agency_registry | 公益財団法人地球環境センター | 不明 | 2016年採択（未登録・稼働中） | full |  | 地球環境センター（GEC）JCM事例紹介『産業用冷蔵庫における省エネ冷却システムの導入』（タイ、2016年採択） | https://gec.jp/jcm/jp/projects/16pro_tha_09/ |
| S-TRS-E-006 | public_agency_registry | 公益財団法人地球環境センター | 2026-12-06取得 | 検索時点 | metadata_only |  | 地球環境センター JCMサイト 検索『Kanematsu』RSSフィード（3件） | https://gec.jp/jcm/jp/search/Kanematsu/feed/rss2/ |

## 査読記録の範囲と限界（31）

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

## 主張（71）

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

## 数値（68）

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

## 仮説（全版・全状態 13）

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

## 検証（14）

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

## 反例（9）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-TRS-E-001 | H-KANEMATSU-E-01 | KANEMATSU | KANEMATSU | returned | KANEMATSU-equipment-validation | 兼松はタイの新設産業用冷蔵倉庫へのNH3/CO2間接冷却システム導入（JCM設備補助、2016年採択）の代表事業者で、自然冷媒冷蔵倉庫用高効率冷凍機の方法論TH_AM011の提案者（GEC記録）。兼松ペトロ低炭素化推進室は国の省エネ診断機関として計測・診断を行う。『潜在的接続に留まる』の反例。 |
| K-TRS-E-002 | H-KANEMATSU-E-01 | KANEMATSU | KANEMATSU | returned | KANEMATSU-equipment-validation | 兼松グループは冷蔵倉庫業（兼松食品）・久喜工場・小倉油槽所を保有・運転し、2015年時点でも冷蔵庫事業と遮熱塗料開発があった。『運転の責任主体は顧客や貸主側』は自社保有設備には当てはまらない。 |
| K-TRS-E-003 | H-KANEMATSU-E-02 | MISI | KANEMATSU | returned | KANEMATSU-equipment-validation | MISIは同じ商社クラスタで、Scope2主体・加工拠点集中という同じ排出構造を持ちながら、基準年比50%削減目標の下でオンサイト太陽光・再エネ切替・電動フォークリフトなど設備運用で管理する。『設備運用よりも取引ポートフォリオ選択で管理』は商社の業態から導かれる構造ではなく兼松の方針選択。 |
| K-TRS-E-004 | H-KANEMATSU-E-03 | KANEMATSU | KANEMATSU | returned | KANEMATSU-equipment-validation | 予測『削減貢献量目標は引き上げられる』に反し、FY2024実績1,151,264tが既に2030年目標1,000,000tを超えた後も、FY2025開示で2030・2050年目標は据え置かれ、FY2025目標800,000tは実績の61%。 |
| K-TRS-E-005 | H-KANEMATSU-E-04 | KANEMATSU | KANEMATSU | returned | KANEMATSU-equipment-validation | FY2025にScope3カテゴリー1の算定範囲が兼松グループ全体へ拡大し、鉄鋼・素材・プラントは鋼板・条鋼・鋼管・一般鋼材・木材加工を継続。事前登録した反証条件2つがともに成立。 |
| K-TRS-E-006 | H-KANEMATSU-E-04 | MISI | KANEMATSU | returned | KANEMATSU-equipment-validation | MISIは鋼材の購入品（カテゴリー1）と加工（カテゴリー10）を取扱数量ベースで算定し保証を受けており、商社の資材埋込炭素が不可視という前提はクラスタでも成立しない。 |
| K-TRS-E-009 | H-MISI-E-03 | KANEMATSU | MISI | returned | MISI-equipment-validation | 同クラスタの兼松では、省エネ診断機関（兼松ペトロ低炭素化推進室）、JCM冷凍設備方法論の提案、一級建築士事務所登録子会社など、設備・建築系の技術機能がグループ内に公開資料で現れる。商社に設備系専門組織が現れないという一般化への反例。 |
| K-XE-008 | H-TRS-E-009 | 高砂・鹿島・大林組・清水・エクシオ・竹中の削減目標（他クラスタ） | KANEMATSU,MISI | returned | KANEMATSU-equipment-validation,MISI-equipment-validation | 独立系上場・非上場独立のいずれも基準年比削減率型で、上限キャップ＋削減貢献量型は兼松のみ。目標型が所有・統治構造に従うという機構は業種横断で支持されない。 |
| K-XE-009 | H-TRS-E-008 | 住友商事FY2025（Scope1+2 7,284千t、Scope3 110,169千t） | KANEMATSU,MISI | returned | KANEMATSU-equipment-validation,MISI-equipment-validation | カテゴリ1を算定する総合商社でScope1+2/Scope3=6.6%となり反証条件（5%以上）が成立。仮説の適用範囲を「連結に大型燃焼資産を持たない商社」に限定する必要。 |
