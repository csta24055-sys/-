# 証拠パック｜TOBU_REAL_ESTATE｜equipment（正本台帳からの自動生成・引用は各レコードIDで行う）

## 法人同定

```json
{
 "status": "verified",
 "legal_name": "東武不動産株式会社",
 "legal_name_en": "TOBU REAL ESTATE CO., LTD.",
 "corporate_number": "5010601038334",
 "securities_code": null,
 "listed": false,
 "established": "2009-10-16",
 "headquarters": "東京都墨田区業平3-14-4 ノブカワビル2F",
 "boundaries": [
  {
   "period": "2016〜2018-01",
   "entity": "東武プロパティーズ㈱",
   "relation": "self",
   "scope_note": "東武鉄道の連結子会社（資本金100百万円、議決権100%）。独立財務諸表は未取得",
   "source_ids": [
    "S-TOBU_REAL_ESTATE-G-016",
    "S-TOBU_REAL_ESTATE-G-015"
   ]
  },
  {
   "period": "2018-02〜現在",
   "entity": "東武不動産㈱",
   "relation": "self",
   "scope_note": "同上。売上約82億円（会社公表）。連結/単体の独立財務は未取得",
   "source_ids": [
    "S-TOBU_REAL_ESTATE-G-012",
    "S-TOBU_REAL_ESTATE-G-001",
    "S-TOBU_REAL_ESTATE-G-005"
   ]
  },
  {
   "period": "全期間",
   "entity": "東武鉄道㈱ 不動産事業（賃貸・分譲・スカイツリータウン）",
   "relation": "parent",
   "scope_note": "親会社の不動産事業セグメントは東武不動産のほか東武鉄道本体・東武タウンソラマチ等を含み、東武不動産の代用にしてはならない。新築分譲（ソライエ）・大型商業施設は主に東武鉄道本体",
   "source_ids": [
    "S-TOBU_REAL_ESTATE-G-012",
    "S-TOBU_REAL_ESTATE-G-017"
   ]
  }
 ],
 "consolidation_notes": "親会社有報の不動産事業セグメント数値は東武鉄道連結の区分であり、東武不動産単体ではない。東武不動産単体に紐づく数値は会社採用ページ（約82億円、226名）と親会社有報の設備表・女性活躍指標・関係会社欄のみ。非上場のため株価は欠測で、親会社株価での代用はしない。法人番号は国税庁サイトで確認できず未確認。",
 "single_source_fields": [],
 "verification_issues": [],
 "source_ids": [
  "S-TOBU_REAL_ESTATE-G-001",
  "S-TOBU_REAL_ESTATE-G-012",
  "S-TOBU_REAL_ESTATE-G-015",
  "S-TOBU_REAL_ESTATE-G-016",
  "S-TOBU_REAL_ESTATE-G-005",
  "S-TOBU_REAL_ESTATE-G-011",
  "S-TOBU_REAL_ESTATE-G-017",
  "S-TOBU_REAL_ESTATE-G-020",
  "S-TOBU_REAL_ESTATE-E-001",
  "S-TOBU_REAL_ESTATE-E-003",
  "S-TOBU_REAL_ESTATE-E-018",
  "S-TOBU_REAL_ESTATE-E-020",
  "S-TOBU_REAL_ESTATE-E-023",
  "S-TOBU_REAL_ESTATE-E2-001",
  "S-TOBU_REAL_ESTATE-E2-004",
  "S-TOBU_REAL_ESTATE-E2-002",
  "S-TOBU_REAL_ESTATE-G2-007",
  "S-TOBU_REAL_ESTATE-G2-001"
 ]
}
```

## 資料（43）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-020 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 9001.T (Tobu Railway Co., Ltd.) | https://query1.finance.yahoo.com/v8/finance/chart/9001.T?range=max&interval=1mo&events=div,split |
| S-RED-E-007 | company_web | 東武不動産株式会社 | 2026-08（2026年8月末時点の情報と記載） | 2026 | full |  | 都心5区で初の挑戦。チームと他部門の連携で実現した賃貸マンション「ヴィスタコート幡ヶ谷」（東武不動産コラム） | https://www.tobu-re.co.jp/column/2609development/ |
| S-RED-E-008 | press_release | 東武不動産株式会社 | 2026-08-05 | 2026-07 | full |  | 「ヴィスタコート幡ヶ谷」2026年7月15日竣工。東武不動産が手掛ける新規開発事業の第二弾。（ニュースリリース） | https://www.tobu-re.co.jp/news/2026/0805-000068.php |
| S-RED-E-009 | trade_media | クラフトバンク株式会社（クラフトバンク総研） | 2026-08-16 | 2026-07 | full |  | 「ヴィスタコート幡ヶ谷」 東武不動産（クラフトバンク総研 竣工実績記事） | https://souken.craft-bank.com/achievement/tobu-re/ |
| S-RED-E-012 | government_database | 国土交通省 | None | 2026-12-06照会 | not_retrieved |  | 国土交通省 建設業者・宅建業者等企業情報検索システム（建設業者検索：東武不動産） | https://etsuran2.mlit.go.jp/TAKKEN/kensetuKensaku.do?outPutKbn=1 |
| S-RED-E-013 | government_database | 東京都環境局 | None | 2026-12-06照会 | not_retrieved |  | 東京都 地球温暖化対策報告書制度 公表データ検索（中小規模事業所） | https://www8.kankyo.metro.tokyo.lg.jp/ondanka/ad135gcce/index.php |
| S-TOBU_REAL_ESTATE-E-001 | company_web | 東武不動産株式会社 | None | 2026-06-22時点 | full | S-TOBU_REAL_ESTATE-G-001 | 会社概要｜東武不動産（2026年6月22日現在） | https://www.tobu-re.co.jp/company/profile.php |
| S-TOBU_REAL_ESTATE-E-002 | corporate_history | 東武不動産株式会社 | None | 2016〜2026年 | full | S-TOBU_REAL_ESTATE-G-002 | チャレンジヒストリー｜東武不動産 | https://www.tobu-re.co.jp/company/history.php |
| S-TOBU_REAL_ESTATE-E-003 | company_web | 東武不動産株式会社 | None | 2026年（取得時点） | full | S-TOBU_REAL_ESTATE-G-011 | 会社情報（ごあいさつ）｜東武不動産 | https://www.tobu-re.co.jp/company/ |
| S-TOBU_REAL_ESTATE-E-004 | company_web | 東武不動産株式会社 | 2026-12-02 | 2026年（取得時点） | full |  | 東武不動産 トップページ（事業案内・ニュース） | https://www.tobu-re.co.jp/ |
| S-TOBU_REAL_ESTATE-E-005 | company_web | 東武不動産株式会社 | None | 2026-03末時点 | full |  | プロパティマネジメント事業｜東武不動産 | https://www.tobu-re.co.jp/business/pm/ |
| S-TOBU_REAL_ESTATE-E-006 | company_web | 東武不動産株式会社 | None | 2026年（取得時点） | full |  | デベロップメント事業｜東武不動産 | https://www.tobu-re.co.jp/business/development/ |
| S-TOBU_REAL_ESTATE-E-007 | company_web | 東武不動産株式会社 | None | 2026年（取得時点） | full |  | 街づくり事業｜東武不動産 | https://www.tobu-re.co.jp/business/town_development/ |
| S-TOBU_REAL_ESTATE-E-008 | company_web | 東武不動産株式会社 | None | 2026-02末時点 | full |  | パーキング事業｜東武不動産 | https://www.tobu-re.co.jp/business/parking/ |
| S-TOBU_REAL_ESTATE-E-009 | company_web | 東武不動産株式会社 | None | 2026年（取得時点） | full |  | リイカス事業｜東武不動産 | https://www.tobu-re.co.jp/business/reikas/ |
| S-TOBU_REAL_ESTATE-E-010 | company_web | 東武不動産株式会社 | 2026-11-04 | 2024-10〜2026年 | partial |  | ヴィラリエ（PCF平屋建売住宅）公式ページ | https://reikas.tobu-re.co.jp/pcf/ |
| S-TOBU_REAL_ESTATE-E-011 | recruitment | 東武不動産株式会社 | None | 2026-06-01時点／2025年度 | full | S-TOBU_REAL_ESTATE-G-005 | 数字で知る東武不動産（採用） | https://www.tobu-re.co.jp/recruit/data/ |
| S-TOBU_REAL_ESTATE-E-012 | recruitment | 東武不動産株式会社 | None | 2025年度プログラム | full | S-TOBU_REAL_ESTATE-G-006 | 人材育成（採用）｜東武不動産 | https://www.tobu-re.co.jp/recruit/nurturing.php |
| S-TOBU_REAL_ESTATE-E-013 | recruitment | 東武不動産株式会社 | None | 2026年度採用 | full | S-TOBU_REAL_ESTATE-G-008 | 新卒採用 募集要項｜東武不動産 | https://www.tobu-re.co.jp/recruit/new-graduates/description.php |
| S-TOBU_REAL_ESTATE-E-014 | recruitment | 東武不動産株式会社 | None | 2026年（取得時点） | full | S-TOBU_REAL_ESTATE-G-010 | キャリア採用 募集要項｜東武不動産 | https://www.tobu-re.co.jp/recruit/mid-career/description.php |
| S-TOBU_REAL_ESTATE-E-015 | recruitment | 東武不動産株式会社 | None | 2026年（取得時点） | partial | S-TOBU_REAL_ESTATE-G-009 | 社員の声（新卒・キャリア）一覧｜東武不動産 | https://www.tobu-re.co.jp/recruit/new-graduates/voice/ |
| S-TOBU_REAL_ESTATE-E-016 | company_web | 東武不動産株式会社 | None | 2026年（取得時点） | full |  | 住所・アクセス一覧（組織）｜東武不動産 | https://www.tobu-re.co.jp/company/access/ |
| S-TOBU_REAL_ESTATE-E-017 | company_web | 東武不動産株式会社 | 2026-11-18 | 2026年 | partial |  | 東京都「官民連携アフォーダブル住宅供給促進ファンド」への出資について（ニュースリリース） | https://www.tobu-re.co.jp/news/2026/1118-000074.php |
| S-TOBU_REAL_ESTATE-E-018 | integrated_report | 東武鉄道株式会社 | 2026 | FY2025（2025-04〜2026-03） | partial |  | 東武グループ 統合報告書2026（全48頁） | https://www.tobu.co.jp/pdf/ir/integrated_report/2026/for_viewing.pdf?2026 |
| S-TOBU_REAL_ESTATE-E-019 | company_web | 東武鉄道株式会社 | None | FY2022〜FY2025 | full |  | 環境データ｜東武鉄道公式サイト | https://www.tobu.co.jp/corporation/kankyo/data/ |
| S-TOBU_REAL_ESTATE-E-020 | diet_record | 国立国会図書館 国会会議録検索システム | 1980-05-13 | 1980 | partial | S-TOBU_REAL_ESTATE-G-018 | 第91回国会 参議院農林水産委員会 第11号 1980-05-13 下田京子君発言 | https://kokkai.ndl.go.jp/api/speech?any=%E6%9D%B1%E6%AD%A6%E4%B8%8D%E5%8B%95%E7%94%A3&maximumRecords=5&recordPacking=jso |
| S-TOBU_REAL_ESTATE-E-021 | company_web | 株式会社東武エネルギーマネジメント | None | 取得時点 | metadata_only |  | 東武エネルギーマネジメント公式サイト（メンテナンス表示） | https://www.tobu-em.co.jp/ |
| S-TOBU_REAL_ESTATE-E-022 | statistics | 国立情報学研究所 CiNii Research | None | 取得時点 | full |  | CiNii Research 検索「東武不動産」（opensearch） | https://cir.nii.ac.jp/opensearch/all?q=%E6%9D%B1%E6%AD%A6%E4%B8%8D%E5%8B%95%E7%94%A3&format=json |
| S-TOBU_REAL_ESTATE-E-023 | government | 経済産業省 gBizINFO | None | 取得時点 | not_retrieved |  | gBizINFO 法人検索（東武不動産） | https://info.gbiz.go.jp/hojin/ichiran?hojinBango=&hojinName=%E6%9D%B1%E6%AD%A6%E4%B8%8D%E5%8B%95%E7%94%A3 |
| S-TOBU_REAL_ESTATE-E2-001 | government | 国税庁 | 2026-12-07 | 最終更新平成30年6月25日 | full | S-TOBU_REAL_ESTATE-G2-007 | 法人番号公表サイト 東武不動産株式会社の情報（法人番号5010601038334） | https://www.houjin-bangou.nta.go.jp/henkorireki-johoto.html?selHouzinNo=5010601038334 |
| S-TOBU_REAL_ESTATE-E2-002 | securities_report | 東武鉄道株式会社（EDINET提出書類 E04094の自社掲載PDF） | 2026-06-22 | FY2025（2025-04-01〜2026-03-31） | full |  | 東武鉄道 有価証券報告書 第206期（2025/04/01-2026/03/31） | https://www.tobu.co.jp/pdf/ir/fr/report20260622.pdf |
| S-TOBU_REAL_ESTATE-E2-003 | securities_report | 東武鉄道株式会社（EDINET） | 2025-06-24 | FY2024（2024-04-01〜2025-03-31） | full |  | 東武鉄道 有価証券報告書 第205期（2024/04/01-2025/03/31） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100VXA3.pdf |
| S-TOBU_REAL_ESTATE-E2-004 | company_web | 東武不動産株式会社 | 2026-06-22 | 2026-06-22現在 | full | S-TOBU_REAL_ESTATE-G-001 | 会社概要｜東武不動産（2026年6月22日現在） | https://www.tobu-re.co.jp/company/profile.php |
| S-TOBU_REAL_ESTATE-E2-005 | company_web | 東武不動産株式会社 | 2026-11-04 | 2024-10〜（情報公開日2026-11-04） | full | S-TOBU_REAL_ESTATE-E-010 | ヴィラリエ｜PCFという新発想の平屋建売住宅（リイカス） | https://reikas.tobu-re.co.jp/pcf/ |
| S-TOBU_REAL_ESTATE-E2-006 | government | 東京都環境局 | 2026-01 | 2026年1月現在 | full |  | 東京スカイツリー地域熱供給施設（東京都 地球温暖化対策 優良事業所事例PDF） | https://www.kankyo.metro.tokyo.lg.jp/documents/d/kankyo/r7_Tokyoskytree_Chiikinetsukyokyushisetsu |
| S-TOBU_REAL_ESTATE-E2-007 | government | 経済産業省 gBizINFO | 2026-04-26 | 法人番号公表サイト2025-12-05取得、職場情報総合サイト2026-04-2 | full | S-TOBU_REAL_ESTATE-G2-016 | gBizINFO 東武不動産株式会社（基本情報・事業所・特許・届出認定） | https://info.gbiz.go.jp/hojin/ichiran?hojinBango=5010601038334 |
| S-TOBU_REAL_ESTATE-E2-008 | government | 経済産業省 gBizINFO（特許庁データ） | 2026-12-06 | 特許出願日2013〜2022年 | full |  | gBizINFO 法人活動情報（特許情報）東武不動産株式会社 | https://info.gbiz.go.jp/hojin/patent?Category=1&hojinBango=5010601038334 |
| S-TOBU_REAL_ESTATE-E2-009 | industry_association | 空気調和・衛生工学会 | 2026-12-06 | 第1回(1963)〜第63回(2025) | full |  | 空気調和・衛生工学会 学会賞 技術賞 受賞一覧 | https://www.shasej.org/award/gijutsu.html |
| S-TOBU_REAL_ESTATE-E2-010 | company_web | 株式会社東武エネルギーマネジメント | 2026-12-06 | 2026-12-06時点 | partial | S-TOBU_REAL_ESTATE-E-021 | 東武エネルギーマネジメント公式サイト（メンテナンス表示） | https://www.tobu-em.co.jp/ |
| S-TOBU_REAL_ESTATE-E2-011 | recruitment | 東武不動産株式会社 | 2026-06-01 | 2026-06-01現在／2025年度実績 | full | S-TOBU_REAL_ESTATE-G-005 | 数字で知る東武不動産（採用データ） | https://www.tobu-re.co.jp/recruit/data/ |
| S-TOBU_REAL_ESTATE-E2-012 | company_web | 東武不動産株式会社 | 2026-03-31 | 2026年3月末現在 | full | S-TOBU_REAL_ESTATE-E-005 | プロパティマネジメント事業｜東武不動産 | https://www.tobu-re.co.jp/business/pm/ |
| S-TOBU_REAL_ESTATE-E2-013 | company_web | 東武不動産株式会社 | 2026 | 2022〜2026 | full | S-TOBU_REAL_ESTATE-E-006 | デベロップメント事業｜東武不動産 | https://www.tobu-re.co.jp/business/development/ |
| S-TOBU_REAL_ESTATE-E2-014 | government | 東京都環境局 | 2026 | 2024年度実績 | not_retrieved |  | 東京都 地球温暖化対策報告書制度（事業所別2024年度実績）オープンデータカタログ | https://catalog.data.metro.tokyo.lg.jp/dataset/t000009d2000000068 |

## 査読記録の範囲と限界（40）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-TOBU_REAL_ESTATE-E-001 | S-TOBU_REAL_ESTATE-E-001 | full | HTML全文を確認。法人番号の記載はなく未確認。従業員名は記録していない。 |
| R-TOBU_REAL_ESTATE-E-002 | S-TOBU_REAL_ESTATE-E-002 | full | 自社発信で成果の自己評価を含む。設備・環境の沿革項目は無い。 |
| R-TOBU_REAL_ESTATE-E-003 | S-TOBU_REAL_ESTATE-E-003 | full | 旧東武不動産の法的関係（合併/承継の種類・日付）の記載無し。 |
| R-TOBU_REAL_ESTATE-E-004 | S-TOBU_REAL_ESTATE-E-004 | full | 環境・設備に関する項目はメニューに見当たらない。 |
| R-TOBU_REAL_ESTATE-E-005 | S-TOBU_REAL_ESTATE-E-005 | full | 設備管理の実施主体・契約形態は記載無し。 |
| R-TOBU_REAL_ESTATE-E-006 | S-TOBU_REAL_ESTATE-E-006 | full | 設備仕様・環境認証の記載無し。 |
| R-TOBU_REAL_ESTATE-E-007 | S-TOBU_REAL_ESTATE-E-007 | full | T-homeの空調・熱源等の技術記載無し。 |
| R-TOBU_REAL_ESTATE-E-008 | S-TOBU_REAL_ESTATE-E-008 | full | 換気・EV充電等の記載無し。 |
| R-TOBU_REAL_ESTATE-E-009 | S-TOBU_REAL_ESTATE-E-009 | full | 断熱改修等の設備的記載無し。 |
| R-TOBU_REAL_ESTATE-E-010 | S-TOBU_REAL_ESTATE-E-010 | partial | 『性能・品質』節は画像で本文抽出不能。断熱・省エネ等級・空調方式の記載を本文中で確認できず（画像内の可能性は未確認）。 |
| R-TOBU_REAL_ESTATE-E-011 | S-TOBU_REAL_ESTATE-E-011 | full | 売上の連結/単体区分は不明。資格一覧は代表的資格のみの可能性。 |
| R-TOBU_REAL_ESTATE-E-012 | S-TOBU_REAL_ESTATE-E-012 | full | 研修の詳細内容・時間は無し。 |
| R-TOBU_REAL_ESTATE-E-013 | S-TOBU_REAL_ESTATE-E-013 | full | 技術職の別枠は記載無し。個人情報なし。 |
| R-TOBU_REAL_ESTATE-E-014 | S-TOBU_REAL_ESTATE-E-014 | full | 待遇詳細は非公開。 |
| R-TOBU_REAL_ESTATE-E-015 | S-TOBU_REAL_ESTATE-E-015 | partial | 個別インタビュー本文は未読。個人名・写真は記録していない。 |
| R-TOBU_REAL_ESTATE-E-016 | S-TOBU_REAL_ESTATE-E-016 | full | 人員配置は不明。 |
| R-TOBU_REAL_ESTATE-E-017 | S-TOBU_REAL_ESTATE-E-017 | partial | 詳細（出資額・ファンド構造）は未読。設備性能の記載は確認できず。 |
| R-TOBU_REAL_ESTATE-E-018 | S-TOBU_REAL_ESTATE-E-018 | partial | 48頁中該当頁のみ。親会社連結の資料で東武不動産個社の環境・設備データは含まない。 |
| R-TOBU_REAL_ESTATE-E-019 | S-TOBU_REAL_ESTATE-E-019 | full | 東武グループ連結集計で東武不動産単体の内訳は無い。Scope3カテゴリ別内訳は確認できず。 |
| R-TOBU_REAL_ESTATE-E-020 | S-TOBU_REAL_ESTATE-E-020 | excerpt | 当時の法人と現行法人（2009設立）の同一性は未確認。本件はAPI検索ヒット1件のみ。 |
| R-TOBU_REAL_ESTATE-E-021 | S-TOBU_REAL_ESTATE-E-021 | metadata | 事業内容の取得不能。親会社報告書の記述で代替。 |
| R-TOBU_REAL_ESTATE-E-022 | S-TOBU_REAL_ESTATE-E-022 | full | 検索語1種のみ。表記ゆれ・J-STAGE・特許は未検索（検索ツール上限のため）。 |
| R-TOBU_REAL_ESTATE-E-023 | S-TOBU_REAL_ESTATE-E-023 | metadata | アクセス制限は迂回していない。 |
| R-TOBU_REAL_ESTATE-E2-001 | S-TOBU_REAL_ESTATE-E2-001 | full | 上場有無・証券コードの記載はない。 |
| R-TOBU_REAL_ESTATE-E2-002 | S-TOBU_REAL_ESTATE-E2-002 | partial | 143頁中、上記以外の財務諸表・ガバナンス等は未精読。7/15付の訂正報告書は未確認。東武不動産個社のエネルギー・GHGデータは有報に無い。 |
| R-TOBU_REAL_ESTATE-E2-003 | S-TOBU_REAL_ESTATE-E2-003 | partial | 全体は未精読。 |
| R-TOBU_REAL_ESTATE-E2-004 | S-TOBU_REAL_ESTATE-E2-004 | full | 建設業許可の業種（建築/管工事等）は記載なく不明。(特-7)は許可回数の表記で業種数ではないと解されるが原本で未確認。 |
| R-TOBU_REAL_ESTATE-E2-005 | S-TOBU_REAL_ESTATE-E2-005 | full | 断熱等級、UA値、一次エネ削減率、耐震等級、換気方式、空調機の有無・容量の数値表示は画像内にも無かった。画像のOCRではなく目視。 |
| R-TOBU_REAL_ESTATE-E2-006 | S-TOBU_REAL_ESTATE-E2-006 | full | 東武不動産ではなく東武鉄道100%子会社の事例であり、東武不動産との契約関係は記載なし。 |
| R-TOBU_REAL_ESTATE-E2-007 | S-TOBU_REAL_ESTATE-E2-007 | partial | HTML全体取得は成功したが、人数は集計時点・定義が不明。0件は『gBizINFO上の0件』であり存在しないことの証明ではない。 |
| R-TOBU_REAL_ESTATE-E2-008 | S-TOBU_REAL_ESTATE-E2-008 | full | 10年分のみ、法人番号特定データのみ。 |
| R-TOBU_REAL_ESTATE-E2-009 | S-TOBU_REAL_ESTATE-E2-009 | partial | 受賞一覧全体を精読したわけではなく、文字列検索による確認が中心。 |
| R-TOBU_REAL_ESTATE-E2-010 | S-TOBU_REAL_ESTATE-E2-010 | metadata | 公式サイト内容は未取得。代替として東京都PDFと有報を使用。 |
| R-TOBU_REAL_ESTATE-E2-011 | S-TOBU_REAL_ESTATE-E2-011 | full | 設備系国家資格は一覧に無いが、一覧は主要資格の抜粋の可能性があり欠測≠ゼロ。 |
| R-TOBU_REAL_ESTATE-E2-012 | S-TOBU_REAL_ESTATE-E2-012 | full | 設備管理の担当法人名・契約形態の詳細は無い。 |
| R-TOBU_REAL_ESTATE-E2-013 | S-TOBU_REAL_ESTATE-E2-013 | full | 性能仕様は各物件ページ側にあり本ページでは未確認。 |
| R-TOBU_REAL_ESTATE-E2-014 | S-TOBU_REAL_ESTATE-E2-014 | metadata | 事業所別データで東武不動産を検索できていない。 |
| R-RED-E-007 | S-RED-E-007 | full | 自社発信。図版内の文字は未確認。 |
| R-RED-E-008 | S-RED-E-008 | full | PR TIMES側の詳細本文は未取得。 |
| R-RED-E-009 | S-RED-E-009 | full | 業界メディアの二次記事で、原典は事業者発表と推定。 |

## 主張（66）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-TOBU_REAL_ESTATE-E-001 | fact | 2026-06-22時点 | connections | 法人名は東武不動産株式会社、本社は東京都墨田区業平3-14-4、資本金1億円、設立は2009年10月16日と自社サイトに記載されている。 | S-TOBU_REAL_ESTATE-E-001@会社概要(support) | 法人番号は未確認。設立日は会社概要の記載のみで登記事項は未照合。 |
| C-TOBU_REAL_ESTATE-E-002 | fact | 2026-06-22時点 | connections | 株主は東武鉄道(株)100%と会社概要に記載され、ごあいさつでも東武鉄道100%出資と述べられ、非常勤取締役に東武鉄道の高村晃氏が名を連ねる。 | S-TOBU_REAL_ESTATE-E-001@株主・取締役欄(support); S-TOBU_REAL_ESTATE-E-003@ごあいさつ冒頭(support) | 持株の登記・有報上の確認は未実施。親会社名義の独立資料での株主記載は未確認。 |
| C-TOBU_REAL_ESTATE-E-003 | fact | 2009〜2018 | connections | 現法人は旧東武不動産の不動産事業と東武グループ内の不動産事業を引き継ぎ『東武プロパティーズ』として発足し、2018年2月に東武不動産へ商号変更したと自社サイトにある（設立日は2009-10-16）。 | S-TOBU_REAL_ESTATE-E-003@ごあいさつ(support) | 旧東武不動産の法的承継形態（合併・事業譲渡等）と日付は未確認。2009年設立日と2018年商号変更の整合は登記で未照合。 |
| C-TOBU_REAL_ESTATE-E-004 | inference | 1980 | connections | 1980年の国会会議録に、会津若松市のバイパス用地買収で農地を取得した不動産業者の一つとして『東武不動産』の名が出るが、現行法人（2009設立）と同一かは判断できない。 | S-TOBU_REAL_ESTATE-E-020@農林水産委員会 第11号 発言197(support) | 同名別法人／旧法人の可能性があり、本研究の対象企業に帰属させない。 |
| C-TOBU_REAL_ESTATE-E-005 | fact | FY2025 | connections | 東武鉄道の統合報告書は、不動産事業を東武鉄道・東武不動産・東武タウンソラマチ等で構成されると記し、東武不動産は不動産仲介、不動産コンサルタント、駐車場・駐輪場の運営管理、T-home等を担うと説明する。 | S-TOBU_REAL_ESTATE-E-018@p.23 不動産事業 事業概況(support) | 役割分担の契約・資産所有の線引きは未確認。 |
| C-TOBU_REAL_ESTATE-E-006 | fact | 2026-03-31 | connections | 東武グループ会社一覧（2026-03-31現在）では不動産事業3社は日本パーキングビルサービス、東武不動産、東武タウンソラマチで、東武ビルマネジメントは『その他事業』に分類されている。 | S-TOBU_REAL_ESTATE-E-018@p.48 グループ会社一覧(support) | 一覧は主要会社のみで全関係会社でない可能性。 |
| C-TOBU_REAL_ESTATE-E-007 | fact | FY2025 | connections,hvac_air,energy | 親会社グループ内では、大型ビル・マンションの設備管理・清掃・防犯防災警備は東武ビルマネジメント、建築・土木は東武建設・東武谷内田建設、電気設備工事は東武電設工業が担うと報告書にあり、これらは東武不動産ではない別法人である。 | S-TOBU_REAL_ESTATE-E-018@p.25 その他事業(support) | これら別法人と東武不動産の取引関係（発注・受託）は未確認。 |
| C-TOBU_REAL_ESTATE-E-008 | fact | FY2025 | connections,thermal,energy | 地域エネルギー供給は東武エネルギーマネジメント（東京スカイツリー地区）、熱供給は西池袋熱供給・錦糸町熱供給が担うと報告書にあり、東武不動産が地域冷暖房を運営する記載は確認できない。 | S-TOBU_REAL_ESTATE-E-018@p.25 その他事業(support); S-TOBU_REAL_ESTATE-E-021@トップページ(support) | 東武不動産との契約・受熱関係は未確認。地域冷暖房への接続は『未確認』（非関連と断定しない）。 |
| C-TOBU_REAL_ESTATE-E-009 | fact | 2026-06-22時点 | connections,people_roles | 東武不動産は宅建業、賃貸住宅管理業、建設業（東京都知事 特-7・般-7）、一級建築士事務所登録、警備業認定、第二種金融商品取引業を登録し、営業種目に建築・補修・改良工事の施工請負と駐車場等の経営管理を含む。 | S-TOBU_REAL_ESTATE-E-001@許認可欄・営業種目(support) | 建設業許可の業種区分（設備工事業の有無）は未確認。実際に施工を自社で行うかは未確認。 |
| C-TOBU_REAL_ESTATE-E-010 | fact | 2026年 | connections | 東武不動産の事業は、リイカス、街づくり、デベロップメント、プロパティマネジメント、パーキング、不動産流通の6事業として案内されている。 | S-TOBU_REAL_ESTATE-E-004@事業案内(support) | 2026年4月にバリューアップと新規開発を統合した開発事業部が発足しており分類は変更され得る。 |
| C-TOBU_REAL_ESTATE-E-011 | fact | 2026-03末 | connections,energy | プロパティマネジメント事業では、首都圏のオフィスビル25棟と東武線沿線を中心とするレジデンス45棟（1,200室）を管理運営し（2026年3月末）、一括借上げ（マスターリース）と管理受託の2形態をとる。 | S-TOBU_REAL_ESTATE-E-005@事業説明(support) | 棟数の定義（所有・受託の別）は不明。 |
| C-TOBU_REAL_ESTATE-E-012 | fact | 2026年 | connections,hvac_air,energy,people_roles | 管理受託では、テナントリーシングから修繕工事請負、施設管理までを東武グループで請負うと説明され、保守・修繕・維持管理と改装・リノベ提案を行うとされる。 | S-TOBU_REAL_ESTATE-E-005@2つのサービス(support) | 修繕工事・設備保守の実施者（自社／東武ビルマネジメント／外部）は未確認。 |
| C-TOBU_REAL_ESTATE-E-013 | fact | 2020〜2026 | connections,wlc | デベロップメント事業は、新規開発（第1号ミュプレ住吉は2022年10月竣工、第2号ヴィスタコート幡ヶ谷は2026年7月竣工）と、既存賃貸物件を買取り改装して外部投資家へ再販するバリューアップ（30棟以上）で構成される。 | S-TOBU_REAL_ESTATE-E-006@事業説明(support); S-TOBU_REAL_ESTATE-E-002@2020年4月/2026年4月(support) | 設備仕様・環境認証・施工会社の記載は確認できない。 |
| C-TOBU_REAL_ESTATE-E-014 | fact | FY2025 | connections,wlc,energy | 東武グループ統合報告書は、東武不動産が短期投資回転型不動産事業の強化により早期の資金回収と再投資サイクルを加速させ、収益力と資産効率性を高めると記す（幡ヶ谷、中野坂上、東長崎等）。 | S-TOBU_REAL_ESTATE-E-018@p.23(support) | 保有期間・売却先・NOI等の数値は未確認。 |
| C-TOBU_REAL_ESTATE-E-015 | inference | FY2025 | connections,energy,wlc | 売却を前提に短期で回転させる事業では、運用段階のエネルギー費や設備更新費の大半は購入した投資家が負担するため、東武不動産が設備性能に投資する誘因は売却価格・流動性への反映の程度に依存すると考えられる（公開資料に認証取得や省エネ仕様の記載がないため検証できていない）。 | S-TOBU_REAL_ESTATE-E-018@p.23(support); S-TOBU_REAL_ESTATE-E-006@再販の記述(support) | 推論。購入者の評価基準・取引価格への環境性能の影響は未確認。 |
| C-TOBU_REAL_ESTATE-E-016 | fact | 2016〜 | connections,energy,hvac_air | 2016年開始のバリューアップ事業では、既存設備の更新に加え共用インターネット・シェアカー・宅配ロッカー・間取り変更・水回り設備更新などを行うと説明され、空調・断熱・省エネ改修への言及は確認できない。 | S-TOBU_REAL_ESTATE-E-002@2016年(support) | 言及がないことは実施がないことを意味しない。 |
| C-TOBU_REAL_ESTATE-E-017 | fact | 2026-02 | connections,thermal,hvac_air,wlc | T-home景は墨田区押上の病院跡地に2026年2月開業した木造二階建29室・最大200名の宿泊施設で、T-homeはキッチン・洗濯機・冷蔵庫等を備えるアパートメントホテル型である。 | S-TOBU_REAL_ESTATE-E-007@T-home(support); S-TOBU_REAL_ESTATE-E-018@p.23-24(support) | 空調方式・熱源・断熱性能・換気の記載は確認できない。 |
| C-TOBU_REAL_ESTATE-E-018 | fact | 2024-10〜 | thermal,hvac_air,wlc,connections | PCF『ヴィラリエ』は2024年10月に事業開始した平屋建売住宅で、建坪20〜24坪、天井高最大約4.7m（一部4.6m）、勾配天井と天窓を特徴とし、野田市・春日部市で展開された。 | S-TOBU_REAL_ESTATE-E-010@コンセプト・設計思想(support); S-TOBU_REAL_ESTATE-E-002@2024年(support) | 『性能・品質』節は画像で内容未確認。 |
| C-TOBU_REAL_ESTATE-E-019 | fact | 2026-11-04時点 | thermal,hvac_air,energy,wlc | ヴィラリエ公式ページの本文テキストからは、断熱性能等級・UA値・省エネ等級・冷暖房方式・換気方式・ZEH適合・LCA情報を確認できなかった（『性能・品質』節は画像）。 | S-TOBU_REAL_ESTATE-E-010@本文全体(support) | 画像内の表記有無は未確認のため『記載なし』と断定しない。 |
| C-TOBU_REAL_ESTATE-E-020 | interpretation | 2024-10〜 | thermal,hvac_air | 天井高4.7m・勾配天井・天窓という設計は、室気積の大きさ、日射取得、温度成層（上下温度差）、冷暖房負荷に影響し得る設計要素だが、実際の性能への影響や対策は公開資料から判断できない。 | S-TOBU_REAL_ESTATE-E-010@設計思想(support) | 一般的な建築環境工学上の解釈。実測・仕様の裏付けなし。 |
| C-TOBU_REAL_ESTATE-E-021 | fact | 2026-11-04時点 | energy | PCFの物件概要では主たる設備等として上水道は公営水道、下水道は本下水、ガスは野田ガス（都市ガス）、電気は東京電力と記され、設備はインフラ接続形態としてのみ示される。 | S-TOBU_REAL_ESTATE-E-010@物件概要(support) | 給湯・暖房機器の種別は未確認。 |
| C-TOBU_REAL_ESTATE-E-022 | fact | 2026年 | connections,people_roles | PCFは引渡し後6か月・1年・2年・10年前後の4回の定期アフターサービスを行い、窓口は各建物施工会社で、木造住宅保証基準に基づくと記される。 | S-TOBU_REAL_ESTATE-E-010@アフターサービス(support) | 保証対象に設備機器が含まれる範囲は未確認。 |
| C-TOBU_REAL_ESTATE-E-023 | fact | 2021〜 | connections,wlc,thermal | リイカス事業は空き家・古家を買取り、リノベーションまたは更地化して宅地分譲し、東武グループが過去に開発した団地の再生（3つの高齢化）を背景にPCF建売を展開する。 | S-TOBU_REAL_ESTATE-E-009@事業説明(support); S-TOBU_REAL_ESTATE-E-002@2021年・2024年(support) | 改修の性能向上（断熱・設備更新）に関する記載は確認できない。 |
| C-TOBU_REAL_ESTATE-E-024 | fact | 2026-12-06取得時 | energy,wlc,thermal,hvac_air | 東武不動産の公式サイトのメニュー・事業ページ・沿革を通読した範囲では、環境・サステナビリティ・省エネ・脱炭素・ZEH・BELS等を扱う専用ページや項目は見当たらず、/sustainability/ は取得時にHTTP404だった。 | S-TOBU_REAL_ESTATE-E-004@メニュー(support); S-TOBU_REAL_ESTATE-E-002@沿革全体(support) | 未確認事項。親会社サイト側での扱いを別途確認。非掲載は未実施を意味しない。 |
| C-TOBU_REAL_ESTATE-E-025 | fact | FY2025〜2030 | energy,wlc | 東武グループは2030年度にCO2排出量を2022年度比30%削減、2050年度にゼロを目標とし、2026年4月1日から東武線の電車・駅施設の使用電力相当を再エネ由来電力に置き換えたと報告する。 | S-TOBU_REAL_ESTATE-E-018@p.36 指標と目標(support) | 東武不動産個社への目標配分は未確認。 |
| C-TOBU_REAL_ESTATE-E-026 | fact | FY2025 | energy,wlc | 東武グループ連結のGHG排出量（Scope1+2マーケット基準）はFY2025で467,199t-CO2（Scope1 122,358、Scope2 344,841）、Scope3合計は1,077,974t-CO2で、LRQAの第三者保証を受けると環境データページに記載される。 | S-TOBU_REAL_ESTATE-E-019@GHG表(support); S-TOBU_REAL_ESTATE-E-018@p.47 非財務データ(support) | 東武不動産単体の内訳・Scope3カテゴリ別（販売物件の使用段階等）は確認できない。 |
| C-TOBU_REAL_ESTATE-E-027 | fact | FY2025 | energy,thermal | 東武グループのエネルギー使用量はFY2025で電気757,844千kWh（うち再エネ・CO2フリー電力等66,642千kWh）、熱（蒸気・温水・冷水）212,971GJと記載される。 | S-TOBU_REAL_ESTATE-E-019@エネルギー使用量表(support) | 鉄道が大半と推察されるが事業別内訳は未確認。 |
| C-TOBU_REAL_ESTATE-E-028 | fact | 2025-10〜 | energy | 東武商事は2025年10月から、出光興産が供給する『東武のでんき』をCO2フリーの『グリーンプラス』へ順次切り替え、東武グループの施設に供給すると報告される。 | S-TOBU_REAL_ESTATE-E-018@p.24(support) | 東武不動産が管理する施設が対象か未確認。 |
| C-TOBU_REAL_ESTATE-E-029 | interpretation | FY2025 | energy,wlc,connections | 東武不動産のGHG・エネルギー・熱環境データは、確認できた公開資料では親会社グループ連結集計に含まれる形で示され、東武不動産個社の目標・実績は見つからなかったため、親会社の数値で個社を代用してはならない。 | S-TOBU_REAL_ESTATE-E-019@全表(support); S-TOBU_REAL_ESTATE-E-004@公式サイトメニュー(support) | 他の公開先（東京都報告書、CDP等）は未検索。 |
| C-TOBU_REAL_ESTATE-E-030 | fact | 2022〜2024 | connections | 東武不動産は2022年10月に街づくり推進部（現エリアマネジメント部）を設け、東武鉄道とともに沿線開発を推進し、2023年11月にことまちカレッジ、2024年春にことまちベースを開設した。 | S-TOBU_REAL_ESTATE-E-002@2022〜2024年(support) | 都市計画・街区環境（微気候・エネルギー面的利用）に関する具体記載は確認できない。 |
| C-TOBU_REAL_ESTATE-E-031 | fact | 2026年 | people_roles,connections | 組織は開発事業本部（開発事業部・エリアマネジメント部・企画運営部・法人営業部・リイカス事業部）、都市事業本部（ビル事業部・住宅事業部・ソリューション事業部等）、パーキング事業本部、管理部、監査室で構成され、設備・環境・技術を冠した部署名は確認できない。 | S-TOBU_REAL_ESTATE-E-016@組織一覧(support); S-TOBU_REAL_ESTATE-E-001@執行役員欄(support); S-TOBU_REAL_ESTATE-E-005@問い合わせ先(support) | 部署内の職務分担や技術担当者の有無は不明。 |
| C-TOBU_REAL_ESTATE-E-032 | fact | 2026-06-22時点 | people_roles | 役員は代表取締役会長 平野通郎、代表取締役社長兼社長執行役員 田中浩、専務執行役員 鎌田康一（都市事業本部長）、同 太田道春（開発事業本部副本部長 兼 街づくり推進部長）等で、設備・技術担当を明示した役職は確認できない。 | S-TOBU_REAL_ESTATE-E-001@取締役・執行役員欄(support) | 公表の肩書に現れない技術判断権限は不明。公的役員のため氏名を記載。 |
| C-TOBU_REAL_ESTATE-E-033 | fact | 2026年度採用 | people_roles | 新卒の募集職種は基幹職（総合職）のみで、職務内容は法人営業・個人営業・不動産コンサル・新築住宅販売・市場調査分析・賃貸管理・宿泊施設運営管理・駐車駐輪場運営等であり、設備・技術職の別枠は記載されない。 | S-TOBU_REAL_ESTATE-E-013@募集要項(support) | 入社後の配属で設備関連業務が生じるかは未確認。 |
| C-TOBU_REAL_ESTATE-E-034 | fact | 2026-06-01 | people_roles | 社員226名（2026-06-01）の保有資格は宅建士116名、賃貸不動産経営管理士29名、一級建築士4名、不動産鑑定士1名等で、建築設備士・管工事施工管理技士・エネルギー管理士・建築物環境衛生管理技術者は一覧に現れない。 | S-TOBU_REAL_ESTATE-E-011@資格保有者数一覧(support) | 一覧は代表的資格のみの可能性。非掲載は保有ゼロを意味しない（欠測≠ゼロ）。 |
| C-TOBU_REAL_ESTATE-E-035 | fact | 2025年度 | people_roles | 人材育成では、東武不動産アカデミーに『建築に関する基礎知識』『賃貸住宅事業の変遷（設備や入居条件、管理方法の変遷）』等の科目があり、宅建取得支援、4人のメンターによるクワトロメンター制度、入社後の部署別3日間インターンが行われる。 | S-TOBU_REAL_ESTATE-E-012@研修全体像・2025年度プログラム(support) | 設備・環境の専門研修の有無は確認できない。 |
| C-TOBU_REAL_ESTATE-E-036 | fact | 2026年 | people_roles | キャリア採用の応募資格は『大学卒業、宅地建物取引士または一級建築士等』で、業務内容は新卒基幹職と同じ総合職分野である。 | S-TOBU_REAL_ESTATE-E-014@募集要項(support) | 一級建築士の活用先（意匠・開発・管理）は未確認。 |
| C-TOBU_REAL_ESTATE-E-037 | fact | 2026年 | people_roles | 社員の声は新卒・キャリア採用とも開発事業本部（企画運営部・法人営業部）、パーキング事業本部（営業企画部、CP運営管理グループ）、都市事業本部（ソリューション事業部）、管理部等の営業・企画・管理系の部署から掲載され、設備・技術専任の部署からの掲載は一覧上確認できない。 | S-TOBU_REAL_ESTATE-E-015@一覧ページ(support) | 個別の本文は未読。個人名は記録しない。 |
| C-TOBU_REAL_ESTATE-E-038 | fact | 2026-02末 | connections,hvac_air,energy | パーキング事業は首都圏で駐車場約590か所・駐輪場約220か所（計約810か所、2026年2月末、管理受託含む）を展開し、東京スカイツリータウン駐車場等の大型駐車場も管理する。 | S-TOBU_REAL_ESTATE-E-008@事業説明(support) | 駐車場の換気・EV充電・照明等の設備情報は確認できない。 |
| C-TOBU_REAL_ESTATE-E-039 | fact | 2026-11 | connections | 東武不動産は2026年11月、東京都の官民連携アフォーダブル住宅供給促進ファンドへの出資を発表し、子育て世帯の住環境向上支援を目的に挙げた。 | S-TOBU_REAL_ESTATE-E-017@本文冒頭(support) | 出資の設備・環境性能要件は未確認。 |
| C-TOBU_REAL_ESTATE-E-040 | fact | 取得時点 | people_roles,connections | CiNii Researchで『東武不動産』を検索した結果は0件で、学会・技報等で東武不動産名義の技術的公表物は確認できなかった（表記ゆれ・J-STAGE・特許は未検索）。 | S-TOBU_REAL_ESTATE-E-022@totalResults(support) | 検索語1種のみ。東武鉄道名義や共同研究は対象外。 |
| C-TOBU_REAL_ESTATE-E-041 | inference | 2026年 | connections,hvac_air,energy,people_roles | PM事業が『修繕工事請負、施設管理まで東武グループで請負う』と述べる一方、グループ内の設備管理は東武ビルマネジメント、建築は東武建設等が担うため、設備保守・修繕の実作業が東武グループ他社または外部へ委託されている可能性があるが、東武不動産との契約関係は公開資料で確認できない。 | S-TOBU_REAL_ESTATE-E-005@2つのサービス(support); S-TOBU_REAL_ESTATE-E-018@p.25(support) | 推論。実態は未確認。 |
| C-TOBU_REAL_ESTATE-E2-001 | fact | 2015〜2026 | connections | 東武不動産株式会社の法人番号は5010601038334で、2018年2月1日に東武プロパティーズ株式会社から商号変更した。 | S-TOBU_REAL_ESTATE-E2-001@変更履歴No.1/法人番号(support); S-TOBU_REAL_ESTATE-E2-007@基本情報(support) | 法人番号の公表情報であり、非上場の確認ではない。 |
| C-TOBU_REAL_ESTATE-E2-002 | fact | FY2025 | connections | 東武不動産は株主が東武鉄道100%で、東武鉄道の有価証券報告書上は不動産事業の連結子会社（資本金100百万円、議決権100.0%）として記載され、自社の有価証券報告書提出会社ではない（gBizINFOのEDINET欄も'-'）。 | S-TOBU_REAL_ESTATE-E2-004@株主(support); S-TOBU_REAL_ESTATE-E2-002@p.8 関係会社の状況(1)連結子会社(support); S-TOBU_REAL_ESTATE-E2-007@出典元 EDINET欄(context) | 証券コード無し・非上場は実質的推認であり、取引所上場一覧との照合は未実施。 |
| C-TOBU_REAL_ESTATE-E2-003 | fact | FY2025 | connections | 東武鉄道の有報の記載では不動産賃貸業を営む東武不動産は連結不動産事業(4社)の一社で、同社の土地9,193m2(うち連結外賃借41,768m2)、土地帳簿価額5,613百万円、建物帳簿価額2,634百万円(2026-03-31)。 | S-TOBU_REAL_ESTATE-E2-002@p.36 主要な設備(4)不動産事業(support) | 帳簿価額は連結会社外賃借を除く自社保有の簿価で、運用管理物件全体(PM受託・マスターリース)ではない。 |
| C-TOBU_REAL_ESTATE-E2-004 | fact | FY2024〜FY2025 | wlc | 東武不動産の建物帳簿価額は前期末1,073百万円から当期末2,634百万円へ約1,561百万円増加した。 | S-TOBU_REAL_ESTATE-E2-003@p.35 主要な設備(support); S-TOBU_REAL_ESTATE-E2-002@p.36 主要な設備(support) | 増加理由（新築・取得物件の内訳）は有報に記載がなく不明。土地も5,047→5,613百万円に増。 |
| C-TOBU_REAL_ESTATE-E2-005 | fact | FY2024〜FY2025 | hvac_air,energy | 東武鉄道有報の【研究開発活動】は運輸事業（自動運転、研究開発費47百万円）のみで、レジャー・不動産・流通・その他事業は『該当事項はありません』とされている。 | S-TOBU_REAL_ESTATE-E2-002@p.32 研究開発活動(support); S-TOBU_REAL_ESTATE-E2-003@p.31 研究開発活動(support) | 連結ベースの記載で、東武不動産個社の技術開発の不存在を直接証明するものではないが、開示としては空白。 |
| C-TOBU_REAL_ESTATE-E2-006 | fact | FY2025 | energy,connections | 東武鉄道の不動産事業の設備投資は当期28,111百万円(前期14,185百万円)で、内容は『EQUiA越谷』第Ⅱ期オープン、『草加ヴァリエ』リニューアル、賃貸施設の改修等と記載され、東武不動産個社の設備投資や省エネ設備は記載されていない。 | S-TOBU_REAL_ESTATE-E2-002@p.33 設備投資等の概要(support) | 東武不動産の投資額は分離されない。 |
| C-TOBU_REAL_ESTATE-E2-007 | fact | FY2024〜FY2025 | energy | 東武グループの2025年度GHG排出量は有報で Scope1が104千t-CO2、Scope2が364千t-CO2（第三者保証前の集計値）とされ、東武不動産個社の値は有報に記載されていない。前期はScope1 112、Scope2 385千t-CO2。 | S-TOBU_REAL_ESTATE-E2-002@p.15 気候変動に対する指標と目標(support); S-TOBU_REAL_ESTATE-E2-003@p.16(support) | Scope3(カテゴリ11含む)はこの節で確認できず、グループ値は鉄道事業が主体で不動産事業の比重は不明。 |
| C-TOBU_REAL_ESTATE-E2-008 | fact | FY2025 | hvac_air,thermal | 東武鉄道有報には東武不動産に関するZEB・CASBEE・BELS・熱供給事業(東武エネルギーマネジメント)の記載がなく、熱供給関連で出てくるのは設備表の西池袋熱供給(センタープラント)のみである。 | S-TOBU_REAL_ESTATE-E2-002@全文検索(p.36 その他事業の設備表)(support) | 否定的証拠(記載なし)であり、文書内の語彙検索に基づく。 |
| C-TOBU_REAL_ESTATE-E2-009 | fact | 2026-06-22現在 | people_roles,connections | 東武不動産は自社として建設業許可(特定・一般、東京都知事許可 134555号)、一級建築士事務所登録、賃貸住宅管理業登録、警備業認定を持ち、営業種目に『建物の建築、補修、修理及び改良工事の施工ならびに請負業』を掲げる。 | S-TOBU_REAL_ESTATE-E2-004@会社概要表(support) | 許可業種(管工事・電気工事等)の区分は記載がなく、設備工事を自社で行う根拠までは言えない。(特-7)の'7'は更新回数の表記と思われるが原本確認なし。 |
| C-TOBU_REAL_ESTATE-E2-010 | fact | 2026-01現在 | thermal,hvac_air,energy | 東京スカイツリー地域熱供給施設は東武エネルギーマネジメントが事業者・所有者・運営者で、供給対象延床面積182,563m2、蓄熱槽4槽・総容量約7,000m3・水深約15m、地中熱利用、高効率熱源(インバータターボ冷凍機・熱回収HP)を備え、年間使用電力の30%以上を夜間電力で賄うと東京都資料に記載される。 | S-TOBU_REAL_ESTATE-E2-006@全体(support) | 東武不動産ではなく東武鉄道100%子会社の事例。数値は事業者の自己申告に基づく。 |
| C-TOBU_REAL_ESTATE-E2-011 | fact | 2011〜2026 | connections,thermal | 東武エネルギーマネジメント(熱供給)は東武鉄道グループの別法人であり、東武鉄道100%子会社(2011年DBJ融資時点)として東京スカイツリー地区熱供給を事業化した。 | S-TOBU_REAL_ESTATE-E2-006@事業者欄(context); S-TOBU_REAL_ESTATE-E2-010@トップページ(context) | 100%子会社の根拠は検索結果で見たDBJ 2011年ニュース等であり、本回で原本未開封のため、法人関係は'東武グループ別法人'の範囲に限定。 |
| C-TOBU_REAL_ESTATE-E2-012 | fact | 2022 | thermal,hvac_air | 空気調和・衛生工学会の第60回(令和4年)技術賞・技術開発部門に、新菱冷熱工業の『設備機器・配管の長寿命化を目指した無薬注型防食システムの開発』が受賞し、検証・評価者に東武エネルギーマネジメントが記載されている（東武不動産名義の受賞は一覧で確認されず）。 | S-TOBU_REAL_ESTATE-E2-009@第60回 技術開発部門(support) | 受賞対象はグループ別法人であり、東武不動産の技術力を示すものではない。一覧の全件精読は未実施。 |
| C-TOBU_REAL_ESTATE-E2-013 | fact | 2013〜2022出願 | hvac_air,energy | gBizINFO上、東武不動産の特許・意匠は0件、商標14件（2013〜2022出願分）、補助金・調達・表彰は0件、届出認定は金融商品取引業者登録のみ。 | S-TOBU_REAL_ESTATE-E2-007@特許・届出認定欄(support); S-TOBU_REAL_ESTATE-E2-008@分類ごとの件数(support) | 過去10年分・法人番号特定分に限る。J-PlatPat原本は未確認。0件≠存在しない。 |
| C-TOBU_REAL_ESTATE-E2-014 | fact | 2026-11-04情報公開 | hvac_air,thermal | PCF『ヴィラリエ』の『性能・品質』節は画像12枚で、列挙設備は食器洗い乾燥機・浴室換気乾燥機・ガス衣類乾燥機『乾太くん』・ガス温水式床暖房・電動シャッター・アルミ樹脂複合サッシ・Low-E複層ガラス等であり、断熱等級・UA値・省エネ等級の数値表示は含まれない。 | S-TOBU_REAL_ESTATE-E2-005@「ヴィラリエ」の性能・品質（画像12枚の目視）(support) | 画像内に数値が無いことを確認したのであり、別資料(パンフ・重要事項説明書)に記載がある可能性は残る。 |
| C-TOBU_REAL_ESTATE-E2-015 | fact | 2024-08竣工(野田岩名) | thermal,energy,connections | PCF平屋はガス温水式床暖房、浴室換気乾燥機、ガス衣類乾燥機等のガス熱源設備を採用し、物件概要でガスは都市ガス（野田ガス）、電気は東京電力と記載され、施工会社はイトーピアホーム株式会社、構造は木造在来工法1階建である。 | S-TOBU_REAL_ESTATE-E2-005@性能・品質画像／物件概要(support) | 住戸ごとの設備構成であり、全ヴィラリエに共通かは未確認。 |
| C-TOBU_REAL_ESTATE-E2-016 | fact | 2026-11-04 | thermal,hvac_air | PCF平屋にはLow-E複層ガラスとアルミ樹脂複合サッシが記載されており、窓まわりの熱性能に配慮した仕様が部分的に確認できるが、開口部以外（壁・屋根・床断熱、気密、空調機）の仕様は公式ページ上で確認できない。 | S-TOBU_REAL_ESTATE-E2-005@性能・品質画像(support) | 最大約4.7m天井高に関する気積・空調負荷の評価は開示なし。 |
| C-TOBU_REAL_ESTATE-E2-017 | fact | 2026 | energy,wlc | 東武不動産のデベロップメント事業ページ（新規開発ミュプレ住吉・ヴィスタコート幡ヶ谷、バリューアップ30棟以上）には、ZEH・省エネ・環境認証への言及が無い。 | S-TOBU_REAL_ESTATE-E2-013@事業説明(support) | ページ文面に限った観察で、個別物件ページや他媒体に記載がある可能性は排除できない。 |
| C-TOBU_REAL_ESTATE-E2-018 | fact | 2026-03 | people_roles,connections | 東武不動産のPM事業は『一括借上げ(マスターリース)』と『管理受託(PBM)』の2サービスで、修繕工事請負・施設管理は『東武グループにて』請け負うと自社が記載しており、設備管理実務の担い手を特定する法人名は示されない。 | S-TOBU_REAL_ESTATE-E2-012@2つのサービス(support) | 設備管理を東武ビルマネジメント等が担うことは当該ページでは確認できない（W1の結論は他資料依存）。 |
| C-TOBU_REAL_ESTATE-E2-019 | fact | 2026 | people_roles | 東武不動産の従業員数は、自社採用ページで226名(2026-06-01)、gBizINFO(職場情報総合サイト)で144人（男108・女38）と数値が異なる。 | S-TOBU_REAL_ESTATE-E2-011@数字で知る(support); S-TOBU_REAL_ESTATE-E2-007@基本情報(support) | 定義（正社員のみ/出向・パート含む、基準日）が異なる可能性が高く、一方が誤りとは断定できない。有報の不動産事業従業員数も別集計。 |
| C-TOBU_REAL_ESTATE-E2-020 | fact | FY2025 | people_roles | 東武鉄道有報の女性活躍指標表で東武不動産の管理職女性比率5.9%、男性育休取得率100.0%、男女賃金差異(全労働者)78.1%、正規58.8%、パート有期81.8%が連結子会社として記載されている。 | S-TOBU_REAL_ESTATE-E2-002@p.78 連結子会社欄(support) | 設備・環境とは直接関係しない人材指標。列対応は抽出テキストの並びからの読み取り。 |
| C-TOBU_REAL_ESTATE-E2-021 | fact | 2024年度実績 | energy | 東京都の地球温暖化対策報告書制度(事業所別2024年度実績CSV)等の行政公表資料で東武不動産の個社管理物件のエネルギーデータを確認することは、今回は取得制限(403)のため実施できなかった。 | S-TOBU_REAL_ESTATE-E2-014@データセットページ(context) | 未確認であり、データが無いという主張ではない。 |
| C-RED-E-015 | fact | 2026 | 外部委託,設計施工 | ヴィスタコート幡ヶ谷（渋谷区、RC造地上6階・26戸、延床1,570.94㎡、2026-07-15竣工）は、設計・監理を外部の設計事務所、施工を外部の建設会社が担当しており、東武不動産の一級建築士事務所・建設業許可は当該案件の設計・施工者としては現れない。 | S-RED-E-009@概要欄(support); S-RED-E-008@本文(support) | 設備設計者・設備施工者は不明。1件のみ。 |
| C-RED-E-016 | fact | 2026-08 | 回転型,開示,売却 | 東武不動産はヴィスタコート幡ヶ谷について、PM部門がリーシングを行いながら売却を進める方針（第1弾ミュプレ住吉は完成後に全戸空室で売却）と自社コラムで説明し、天井高2,450〜2,540mm、食洗機、内廊下、エントランスの組子等の仕様を訴求する一方、コラム・ニュースリリースのいずれにも省エネ・ZEH・BELS・断熱・空調・換気の語は出現しない。 | S-RED-E-007@本文全体（語句出現の機械確認）(support); S-RED-E-008@本文全体(support) | 図版内の文字・物件パンフレット・PR TIMES本文は未確認。不記載は不存在の証明ではない。 |
| C-RED-E-018 | fact | FY2022〜FY2025 | Scope3,開示,親会社 | 東武鉄道の環境データ頁はScope3を合計値のみ（FY2022 839,568、FY2023 935,348、FY2024 1,058,166、FY2025 1,077,974 t-CO2）で示しカテゴリー別内訳を掲載せず、数値目標は「CO2排出量を2030年度において2022年度比30%削減、2050年脱炭素」である。 | S-TOBU_REAL_ESTATE-E-019@GHG排出量スコープ３表、冒頭の目標文(support) | 統合報告書等の別資料にカテゴリー内訳がある可能性は未確認。 |
| C-RED-E-019 | fact | 2026-12 | 欠測,建設業許可 | 東武不動産の建設業許可の許可業種（管工事・電気工事等の有無）は、国交省の建設業者検索が自動照会を拒否したため本タスクでは確認できず、自社会社概要も許可番号（特-7・般-7 第134555号）のみで業種を記載しない。 | S-RED-E-012@検索結果画面（拒否表示）(context); S-TOBU_REAL_ESTATE-E2-004@会社概要 許認可欄(support) | 欠測であり、設備工事業種を持たないことの証明ではない。 |

## 数値（53）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-077 | share_price_first_available_monthly_close_PARENT_TOBU_RAILWAY | 2000-01-31 | 1520.0 | JPY | listed share (ticker 9001.T) | S-CORE-020@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。親会社株価＝文脈のみ。 |
| M-CORE-078 | share_price_latest_monthly_close_PARENT_TOBU_RAILWAY | 2026-12-04 | 2840.5 | JPY | listed share (ticker 9001.T) | S-CORE-020@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。親会社株価＝文脈のみ。 |
| M-CORE-079 | share_price_max_drawdown_monthly_PARENT_TOBU_RAILWAY | 2006-02-28→2011-04-30 | -0.5024 | ratio | listed share (ticker 9001.T) | S-CORE-020@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。親会社株価＝文脈のみ。 |
| M-CORE-080 | share_price_cagr_ex_dividend_PARENT_TOBU_RAILWAY | 2000-01-31〜2026-12-04 | 0.0236 | ratio/yr | listed share (ticker 9001.T) | S-CORE-020@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。親会社株価＝文脈のみ。 |
| M-TOBU_REAL_ESTATE-E-001 | employees | 2026-06-01時点 | 226 | 人 | 単体 | S-TOBU_REAL_ESTATE-E-011@数字で知る 社員数 | 自社公表、正社員/非正規の区分は不明 |
| M-TOBU_REAL_ESTATE-E-002 | average_age_regular | 2026-06-01時点 | 38.5 | 歳 | 単体 | S-TOBU_REAL_ESTATE-E-011@数字で知る 平均年齢（正社員） | 自社公表 |
| M-TOBU_REAL_ESTATE-E-003 | average_age_regular | 2025-06-01時点 | 39.5 | 歳 | 単体 | S-TOBU_REAL_ESTATE-E-013@参考データ 平均年齢 | 自社公表 |
| M-TOBU_REAL_ESTATE-E-004 | sales_revenue | FY2025（2025年度） | 8200 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-E-011@数字で知る 売上約82億円 | 『約82億円』の丸め値。連結/単体・会計基準は記載なし |
| M-TOBU_REAL_ESTATE-E-005 | first_class_architect_holders | 2026-06-01時点 | 4 | 人 | 単体 | S-TOBU_REAL_ESTATE-E-011@資格保有者数一覧 | 自社公表、資格取得者数（延べ176名）の内数 |
| M-TOBU_REAL_ESTATE-E-006 | takken_holders | 2026-06-01時点 | 116 | 人 | 単体 | S-TOBU_REAL_ESTATE-E-011@資格保有者数一覧 | 自社公表 |
| M-TOBU_REAL_ESTATE-E-007 | qualification_holders_total | 2026-06-01時点 | 176 | 人 | 単体 | S-TOBU_REAL_ESTATE-E-011@資格取得人数 延べ | 延べ人数（重複あり） |
| M-TOBU_REAL_ESTATE-E-008 | managed_office_buildings | 2026-03末 | 25 | 件 | 単体 | S-TOBU_REAL_ESTATE-E-005@事業説明 | 棟数。所有/受託の別は不明 |
| M-TOBU_REAL_ESTATE-E-009 | managed_residence_buildings | 2026-03末 | 45 | 件 | 単体 | S-TOBU_REAL_ESTATE-E-005@事業説明 | 棟数。1,200室 |
| M-TOBU_REAL_ESTATE-E-010 | managed_residence_rooms | 2026-03末 | 1200 | 件 | 単体 | S-TOBU_REAL_ESTATE-E-005@事業説明 | 室数 |
| M-TOBU_REAL_ESTATE-E-011 | parking_lots | 2026-02末 | 590 | 件 | 単体 | S-TOBU_REAL_ESTATE-E-008@事業説明 | 約。管理受託含む |
| M-TOBU_REAL_ESTATE-E-012 | bicycle_parking_lots | 2026-02末 | 220 | 件 | 単体 | S-TOBU_REAL_ESTATE-E-008@事業説明 | 約。バイク含む |
| M-TOBU_REAL_ESTATE-E-013 | new_graduate_hires | 2024年度 | 10 | 人 | 単体 | S-TOBU_REAL_ESTATE-E-013@参考データ | 自社公表 |
| M-TOBU_REAL_ESTATE-E-014 | new_graduate_hires | 2025年度 | 7 | 人 | 単体 | S-TOBU_REAL_ESTATE-E-013@参考データ | 自社公表 |
| M-TOBU_REAL_ESTATE-E-015 | new_graduate_hires | 2026年度 | 8 | 人 | 単体 | S-TOBU_REAL_ESTATE-E-013@参考データ | 自社公表 |
| M-TOBU_REAL_ESTATE-E-016 | capital_stock | 2026-06-22時点 | 100 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-E-001@資本金1億円 | 自社公表 |
| M-TOBU_REAL_ESTATE-E-017 | thome_kei_rooms | 2026-02開業 | 29 | 件 | 単体 | S-TOBU_REAL_ESTATE-E-007@T-home | 室数、最大200名 |
| M-TOBU_REAL_ESTATE-E-018 | parent_group_scope1 | FY2025（2025-04〜2026-03） | 122358 | t-CO2e | グループ | S-TOBU_REAL_ESTATE-E-019@GHG排出量スコープ1 | 親会社連結。東武不動産単体ではない。LRQA保証 |
| M-TOBU_REAL_ESTATE-E-019 | parent_group_scope2_market | FY2025（2025-04〜2026-03） | 344841 | t-CO2e | グループ | S-TOBU_REAL_ESTATE-E-019@スコープ2マーケット基準 | 親会社連結。東武不動産単体ではない |
| M-TOBU_REAL_ESTATE-E-020 | parent_group_scope12_total | FY2025（2025-04〜2026-03） | 467199 | t-CO2e | グループ | S-TOBU_REAL_ESTATE-E-019@Scope1+2合計 | 親会社連結。FY2022は507,204 |
| M-TOBU_REAL_ESTATE-E-021 | parent_group_scope3_total | FY2025（2025-04〜2026-03） | 1077974 | t-CO2e | グループ | S-TOBU_REAL_ESTATE-E-019@スコープ3合計 | 親会社連結。カテゴリ別は未確認 |
| M-TOBU_REAL_ESTATE-E-022 | parent_group_electricity_use | FY2025（2025-04〜2026-03） | 757844 | MWh | グループ | S-TOBU_REAL_ESTATE-E-019@電気 757,844千kWh | 千kWhをMWhへ換算（同数値）。鉄道含む |
| M-TOBU_REAL_ESTATE-E-023 | parent_group_co2free_electricity | FY2025（2025-04〜2026-03） | 66642 | MWh | グループ | S-TOBU_REAL_ESTATE-E-019@電気（再エネ・CO2フリー電力等） | 千kWh→MWh |
| M-TOBU_REAL_ESTATE-E-024 | parent_group_heat_use | FY2025（2025-04〜2026-03） | 212971 | GJ | グループ | S-TOBU_REAL_ESTATE-E-019@熱（蒸気・温水・冷水） | 単位GJ（規定単位外） |
| M-TOBU_REAL_ESTATE-E-025 | parent_group_renewable_generation | FY2025（2025-04〜2026-03） | 14290 | MWh | グループ | S-TOBU_REAL_ESTATE-E-018@p.47 再生可能エネルギー創出量 | 千kWh→MWh。FY2021まではFIT売電含む |
| M-TOBU_REAL_ESTATE-E2-001 | subsidiary_land_area_tobu_real_estate | FY2025 (2025-04-01〜2026-03-31) | 9193 | m2 | 単体（連結子会社、連結会社外賃借を除く） | S-TOBU_REAL_ESTATE-E2-002@p.36 主要な設備 不動産事業 | 有報原値。外書き賃借面積41,768m2は別 |
| M-TOBU_REAL_ESTATE-E2-002 | subsidiary_land_book_value_tobu_real_estate | FY2025 (2025-04-01〜2026-03-31) | 5613 | 百万円 | 単体（連結子会社） | S-TOBU_REAL_ESTATE-E2-002@p.36 主要な設備 不動産事業 | 有報原値、日本基準 |
| M-TOBU_REAL_ESTATE-E2-003 | subsidiary_building_book_value_tobu_real_estate | FY2025 (2025-04-01〜2026-03-31) | 2634 | 百万円 | 単体（連結子会社） | S-TOBU_REAL_ESTATE-E2-002@p.36 主要な設備 不動産事業 | 有報原値、日本基準 |
| M-TOBU_REAL_ESTATE-E2-004 | subsidiary_building_book_value_tobu_real_estate | FY2024 (2024-04-01〜2025-03-31) | 1073 | 百万円 | 単体（連結子会社） | S-TOBU_REAL_ESTATE-E2-003@p.35 主要な設備 不動産事業 | 有報原値、日本基準 |
| M-TOBU_REAL_ESTATE-E2-005 | subsidiary_land_book_value_tobu_real_estate | FY2024 (2024-04-01〜2025-03-31) | 5047 | 百万円 | 単体（連結子会社） | S-TOBU_REAL_ESTATE-E2-003@p.35 主要な設備 不動産事業 | 有報原値、日本基準 |
| M-TOBU_REAL_ESTATE-E2-006 | capex_real_estate_segment_group | FY2025 (2025-04-01〜2026-03-31) | 28111 | 百万円 | 連結（東武鉄道グループ不動産事業セグメント） | S-TOBU_REAL_ESTATE-E2-002@p.33 設備投資等の概要 | 有報原値。有形・無形固定資産含む。東武不動産個社分は不明 |
| M-TOBU_REAL_ESTATE-E2-007 | capex_real_estate_segment_group | FY2024 (2024-04-01〜2025-03-31) | 14185 | 百万円 | 連結（東武鉄道グループ不動産事業セグメント） | S-TOBU_REAL_ESTATE-E2-002@p.33 設備投資等の概要 前連結会計年度欄 | 有報原値（第206期有報の前期比較欄） |
| M-TOBU_REAL_ESTATE-E2-008 | rd_expense_group_transport_segment | FY2025 (2025-04-01〜2026-03-31) | 47 | 百万円 | 連結（運輸事業） | S-TOBU_REAL_ESTATE-E2-002@p.32 研究開発活動 | 有報原値。不動産事業は該当なし |
| M-TOBU_REAL_ESTATE-E2-009 | ghg_scope1_group | FY2025 (2025-04-01〜2026-03-31) | 104000 | t-CO2e | 連結（東武鉄道グループ） | S-TOBU_REAL_ESTATE-E2-002@p.15 気候変動 指標と目標 | 千t-CO2を換算。第三者保証前の集計値 |
| M-TOBU_REAL_ESTATE-E2-010 | ghg_scope2_group | FY2025 (2025-04-01〜2026-03-31) | 364000 | t-CO2e | 連結（東武鉄道グループ） | S-TOBU_REAL_ESTATE-E2-002@p.15 気候変動 指標と目標 | 千t-CO2を換算。第三者保証前の集計値 |
| M-TOBU_REAL_ESTATE-E2-011 | ghg_scope1_group | FY2024 (2024-04-01〜2025-03-31) | 112000 | t-CO2e | 連結（東武鉄道グループ） | S-TOBU_REAL_ESTATE-E2-003@p.16 気候変動 指標と目標 | 千t-CO2を換算 |
| M-TOBU_REAL_ESTATE-E2-012 | ghg_scope2_group | FY2024 (2024-04-01〜2025-03-31) | 385000 | t-CO2e | 連結（東武鉄道グループ） | S-TOBU_REAL_ESTATE-E2-003@p.16 気候変動 指標と目標 | 千t-CO2を換算 |
| M-TOBU_REAL_ESTATE-E2-013 | female_manager_ratio_tobu_real_estate | FY2025 (2025-04-01〜2026-03-31) | 5.9 | % | 単体（連結子会社） | S-TOBU_REAL_ESTATE-E2-002@p.78 女性活躍指標表 | 有報原値 |
| M-TOBU_REAL_ESTATE-E2-014 | male_childcare_leave_rate_tobu_real_estate | FY2025 (2025-04-01〜2026-03-31) | 100.0 | % | 単体（連結子会社） | S-TOBU_REAL_ESTATE-E2-002@p.78 女性活躍指標表 | 有報原値 |
| M-TOBU_REAL_ESTATE-E2-015 | employees_tobu_real_estate_gbizinfo | 2026-04-26時点 | 144 | 人 | 単体（職場情報総合サイト由来） | S-TOBU_REAL_ESTATE-E2-007@基本情報 従業員数 | 行政集約値。定義不明 |
| M-TOBU_REAL_ESTATE-E2-016 | employees_tobu_real_estate_recruit_page | 2026-06-01時点 | 226 | 人 | 単体（自社公表） | S-TOBU_REAL_ESTATE-E2-011@数字で知る 社員数 | 自社公表値。定義不明 |
| M-TOBU_REAL_ESTATE-E2-017 | patents_tobu_real_estate | 出願2013〜2022 | 0 | 件 | 単体 | S-TOBU_REAL_ESTATE-E2-008@特許情報 特許(0件) | gBizINFO集約値。0はデータ上の件数で網羅性保証なし |
| M-TOBU_REAL_ESTATE-E2-018 | trademarks_tobu_real_estate | 出願2013〜2022 | 14 | 件 | 単体 | S-TOBU_REAL_ESTATE-E2-008@特許情報 商標(14件) | gBizINFO集約値 |
| M-TOBU_REAL_ESTATE-E2-019 | dhc_supply_floor_area_tokyo_skytree | 2026-01現在 | 182563 | m2 | 東武エネルギーマネジメント（東京スカイツリー地区、供給対象延 | S-TOBU_REAL_ESTATE-E2-006@建物諸元 | 東京都PDF、事業者提供値。東武不動産の値ではない |
| M-TOBU_REAL_ESTATE-E2-020 | dhc_thermal_storage_capacity_tokyo_skytree | 2026-01現在 | 7000 | m3 | 東武エネルギーマネジメント（4槽合計、約値） | S-TOBU_REAL_ESTATE-E2-006@蓄熱槽 | 『約7,000m3』の約値。東武不動産の値ではない |
| M-RED-E-027 | parent_group_scope3_total | FY2022（2022-04〜2023-03） | 839568 | t-CO2e | 東武グループ連結（親会社値、東武不動産個社値ではない） | S-TOBU_REAL_ESTATE-E-019@GHG排出量スコープ３表 | 親会社開示 |
| M-RED-E-028 | parent_group_scope3_total | FY2023（2023-04〜2024-03） | 935348 | t-CO2e | 東武グループ連結（親会社値、東武不動産個社値ではない） | S-TOBU_REAL_ESTATE-E-019@GHG排出量スコープ３表 | 親会社開示 |
| M-RED-E-029 | parent_group_scope3_total | FY2024（2024-04〜2025-03） | 1058166 | t-CO2e | 東武グループ連結（親会社値、東武不動産個社値ではない） | S-TOBU_REAL_ESTATE-E-019@GHG排出量スコープ３表 | 親会社開示 |
| M-RED-E-030 | vista_court_hatagaya_floor_area | 2026-07竣工 | 1570.94 | m2 | ヴィスタコート幡ヶ谷 | S-RED-E-009@概要欄 | 業界メディア記事 |

## 仮説（全版・全状態 11）

- **H-TOBU_REAL_ESTATE-E-01** v1 状態=candidate 置換元=- 作成=TOBU_REAL_ESTATE-equipment-W1 企業=TOBU_REAL_ESTATE
  - 主張：東武不動産単体では設備・環境の技術判断と実務が内製されておらず、実作業は東武グループ他社（東武ビルマネジメント・東武建設等）または外部施工会社・管理会社に分散し、技術需要と社員の担当可能性は一致しない。
  - 予測：今後の公開資料でも建築設備士・エネルギー管理士等の保有や設備専任部署は現れない; 物件・事業資料の設備仕様は『施工会社』『管理会社』名義で示される; PM管理受託の保守・修繕は東武ビルマネジメント等の関与が確認される ／ 反証条件：東武不動産名義で設備・環境の専任部署、設備系国家資格保有者の公表、または設備設計・保守を自社で実施する記載（建設業許可の設備工事業・実績）が確認されること
- **H-TOBU_REAL_ESTATE-E-02** v1 状態=candidate 置換元=- 作成=TOBU_REAL_ESTATE-equipment-W1 企業=TOBU_REAL_ESTATE
  - 主張：短期投資回転型（取得→改装/開発→外部投資家へ売却）では運用段階のエネルギー便益・設備更新負担が買い手に帰属するため、環境性能への投資と開示は売却価格・流動性に反映される範囲に限定される。
  - 予測：回転型物件（ヴィスタコート幡ヶ谷等）の販売資料では省エネ認証・仕様の記載が少ない; PM受託・マスターリース等の保有・運用型では運用性能への言及が相対的に増える; 購入者側（投資家）の資料に環境認証要件が現れた場合のみ当社資料も追随する ／ 反証条件：回転型物件で省エネ認証（BELS等）・設備仕様が一貫して開示される、または売却価格と環境性能の連動が確認されること
- **H-TOBU_REAL_ESTATE-E-03** v1 状態=candidate 置換元=- 作成=TOBU_REAL_ESTATE-equipment-W1 企業=TOBU_REAL_ESTATE
  - 主張：東武グループの脱炭素目標・GHG実績は親会社連結で管理され、東武不動産個社には目標・実績が公開されないため、東武不動産の設備・エネルギー実態は公開資料から親会社値で代用できない。
  - 予測：今後の親会社報告・東京都報告書等でも個社別内訳は出ない; 東武不動産の自社サイトに環境ページが新設されるまで個社目標は存在しない; Scope3内訳に販売物件使用段階が含まれるかは親会社も未開示のまま ／ 反証条件：東武不動産個社のGHG・エネルギー・環境目標の公開資料（自社サイト、東京都報告書、CDP等）が見つかること
- **H-TOBU_REAL_ESTATE-E-04** v1 状態=candidate 置換元=- 作成=TOBU_REAL_ESTATE-equipment-W1 企業=TOBU_REAL_ESTATE
  - 主張：PCF平屋（天井高最大4.7m・勾配天井・天窓）は気積と日射取得が大きく温度成層と冷暖房負荷のリスクを持つため、価値成立には断熱・気密・換気・空調計画が前提となるが、現時点の公開情報にその性能指標は開示されていない。
  - 予測：物件仕様書（図面・性能表示）に外皮・空調・換気仕様が存在するなら、高天井プランでは暖房負荷対策（天井ファン・床暖房・高断熱）が併記される; 購入者向け資料では体感価値（開放感）が中心で数値性能は限定的 ／ 反証条件：仕様書・性能評価で外皮性能が上位等級かつ冷暖房設備が負荷増を吸収する設計が確認される、または実測で室内温度分布に問題が確認されないこと
- **H-RED-E-06** v2 状態=registered 置換元=H-TOBU_REAL_ESTATE-E-01 作成=XFER-equipment-RED-W2 企業=TOBU_REAL_ESTATE
  - 主張：東武不動産は建設業許可（特定・一般）と一級建築士事務所登録を持つが、自社開発物件の設計・監理・施工および設備の技術判断は外部の設計事務所・施工会社・グループ管理会社に委ね、設備の技術判断は社内で内製されない（許認可上の能力と実際の業務分担が一致しない）。
  - 予測：今後の新規開発物件（第3号以降）でも設計・監理者は外部事務所、施工は外部建設会社と表示される; PCF・リイカス物件の施工・アフターサービス窓口は施工会社で、東武不動産名義の設備設計は現れない; 建設業許可の許可業種を確認できれば、建築一式等が中心で管工事・電気工事の実績公表は無い ／ 反証条件：東武不動産の一級建築士事務所名義で設計・監理した開発物件、または同社が管工事・電気工事業の許可を持ち設備工事を自ら施工した実績が公表されること。
  - 改訂理由：V-RED-E-009：自社の建設業許可・一級建築士事務所登録と「建物の建築、補修…工事の施工ならびに請負業」（K-RED-E-007）により原仮説の反証条件の文言（設備工事の自社実施の基盤）に一部触れる一方、ヴィスタコート幡ヶ谷は外部設計事務所が設計・監理、外部建設会社が施工、PCFは施工会社がアフター窓口で、実務の外部委託は支持された。許認可と実務の乖離を明示する形に修正。
- **H-RED-E-07** v2 状態=registered 置換元=H-TOBU_REAL_ESTATE-E-02 作成=XFER-equipment-RED-W2 企業=TOBU_REAL_ESTATE,MEC
  - 主張：販売・回転型の不動産事業で売主が環境性能（ZEH・BELS等）に投資し開示するかは、保有期間（運用便益の帰属）だけでは決まらず、売主グループが販売物件の使用段階排出（Scope3カテゴリー11等）を数値目標の対象として算定しているかで分岐する。算定対象のグループ（三菱地所）では販売・賃貸物件にZEH-M Orientedを標準化し、算定しないグループ（東武：Scope3は合計値のみで目標対象外）では回転型物件の資料に環境性能が現れない。
  - 予測：東武グループがScope3カテゴリー内訳と目標を開示しない間は、東武不動産の新規開発・バリューアップ物件の公式資料にZEH-M/BELSの記載は現れない; 東武グループがScope3カテゴリー11を目標対象に含めた場合、その2年以内に東武不動産の新規開発物件でZEH-M等の採用が公表される; 三菱地所レジデンスはカテゴリー11を含む目標を維持する限りZEH-M標準化を撤回しない ／ 反証条件：東武グループがカテゴリー11の目標を持たないまま東武不動産が新規開発物件でZEH-M/BELSを標準化・開示する、または三菱地所レジデンスがカテゴリー11目標を維持しながらZEH-M標準化を撤回すること。
  - 改訂理由：V-RED-E-010・V-RED-E-014：東武不動産内では予測1（回転型物件の資料に省エネ認証・仕様が現れない）がヴィスタコート幡ヶ谷で支持された。一方、同クラスタの三菱地所レジデンスは販売・賃貸の回転型でも2025年以降ZEH-M Orientedを標準化しており（K-RED-E-003）、「運用便益が買い手に帰属するので投資は価格反映範囲に限定」という機構は一般化できない。分岐変数として売主グループの排出算定境界を加えて書き直した。
- **H-RED-E-08** v2 状態=registered 置換元=H-TOBU_REAL_ESTATE-E-04 作成=XFER-equipment-RED-W2 企業=TOBU_REAL_ESTATE
  - 主張：PCF平屋（天井高最大約4.7m）の公開情報は、高天井の温度成層・暖房負荷への対策を設備名（ガス温水式床暖房、Low-E複層ガラス、樹脂複合サッシ）で示すにとどまり、断熱等性能等級・UA値・一次エネルギー等級などの数値は、法令・制度上の表示義務または補助要件がない限り開示されない。
  - 予測：2025年4月以降に建築確認を受けたPCF新規分譲の公式ページでも、断熱等級・UA値・BEIの数値は表示されない; 数値が表示されるのは、住宅性能評価書・BELS取得や子育てグリーン住宅等の補助対象として訴求する場合に限られる; 高天井対策としての設備名（床暖房・シーリングファン等）の列挙は継続する ／ 反証条件：PCFの公式資料が補助要件と無関係に断熱等級5以上・UA値・一次エネルギー削減率を一貫して表示する、または公表された実測・シミュレーションで上下温度差が示されること。
  - 改訂理由：V-RED-E-012：予測1（高天井では暖房負荷対策が併記される）はガス温水式床暖房・Low-E複層ガラスの列挙で支持、予測2（数値性能は限定的）も支持。しかし原仮説の「熱負荷リスクを持つ」は公開データでは反証不能で、2025年4月の省エネ基準適合義務という制度変化で最低水準が法定化された。反証可能な開示の仮説に絞った。
- **H-RED-E-09** v1 状態=registered 置換元=- 作成=XFER-equipment-RED-W2 企業=MEC,MJD,TOBU_REAL_ESTATE
  - 主張：不動産・設計クラスタでは、設備・熱の技術成果（空調特許・設備技術論文・DHC運転データ）は資本を保有するデベロッパー本体ではなく、設計子会社・熱供給子会社など専門子会社の名義に現れ、本体の技術職務は発注・調整・テナント工事・資産技術支援に寄る。親会社の規模や環境目標の強さは、本体名義の技術成果の有無を変えない。
  - 予測：他クラスタ・他社の大手デベロッパー（例：電鉄系・総合不動産）でも、本体名義のF24特許は設計子会社・熱供給子会社より少ない; 東武グループでは東武不動産・東武鉄道の不動産部門に空調特許・設備論文が現れず、熱・設備の技術記録は東武エネルギーマネジメント等の別法人名義に現れる; 三菱地所本体の設備系求人はテナント工事・PM/AM技術支援であり続ける ／ 反証条件：本体名義の空調特許件数が自社の設計子会社を上回るデベロッパーがクラスタ外で複数確認される、または三菱地所・東武不動産の本体が設備技術の研究開発部門を設置すること。
- **H-RED-E-10** v1 状態=registered 置換元=- 作成=XFER-equipment-RED-W2 企業=TOBU_REAL_ESTATE,MEC
  - 主張：親会社グループが電力の再エネ調達を開始すると、グループScope2はエネルギー消費量の変化と無関係に急減し、運用排出の残余はScope1（熱供給・ガス燃焼）へ移る。東武グループでは2026年4月の東武線使用電力の再エネ置換と東武のでんきのCO2フリー化が三菱地所のFY2021〜FY2025と同じ型の変化を生む。
  - 予測：東武グループのFY2026 Scope2（マーケット基準）はFY2025の344,841tから30%以上減少する一方、電力使用量（757,844MWh）の変化は±5%以内; FY2027までにScope1がScope1+2に占める比率はFY2025の26%から40%以上に上がる; 削減の説明は再エネ電力への切替が中心で、建物設備の効率改善の定量寄与は示されない ／ 反証条件：FY2026・FY2027に東武グループの電力使用量が10%以上減少しScope2減少の過半を占める、または再エネ置換にもかかわらずScope2が20%未満しか減らないこと。
- **H-XE-01** v1 状態=registered 置換元=- 作成=XFER-equipment-CROSS-W4 企業=TEPCO,KEPCO,CHUBU,JPOWER,SOJITZ,MARUBENI,KANEMATSU,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,MISI,TOBU_REAL_ESTATE,MEC,MJD,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SHINRYO,SANKI,KANDENKO,EXEO
  - 主張：【層横断・知識所在】設備（空調・熱）の技術知識が法人本体の名義に現れるかは、業種や需要側事業の有無ではなく、その法人本体が設計・施工・運転（技術判断）の役割を担うかで決まる。資本保有体（総合商社本体、デベロッパー本体、持株会社）では技術成果は設計・施工・運転子会社の名義に現れる。
  - 予測：クラスタ外の資本保有型デベロッパー・商社の本体所属の空調論文は、同グループの設計・熱供給・設備子会社より少ない; 本体が設計・運転を内製するデベロッパー（森ビル型）では本体所属の論文・特許が専門子会社と同等以上; 需要側事業を新設しても本体の役割が資本保有にとどまる場合、本体所属の設備研究は増えない ／ 反証条件：資本保有型の本体が設計・運転子会社を持ちながら自ら設備研究を継続的に発表する例が複数、または技術者・運転者型の本体（電力・ガス・総合建設）で設備研究が途絶し子会社のみに移る例が複数見つかる場合。
- **H-XE-03** v1 状態=registered 置換元=- 作成=XFER-equipment-CROSS-W4 企業=TEPCO,KEPCO,CHUBU,JPOWER,SOJITZ,MARUBENI,KANEMATSU,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,MISI,TOBU_REAL_ESTATE,MEC,MJD,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SHINRYO,SANKI,KANDENKO,EXEO
  - 主張：【層横断・運用炭素の会計回路】建物設備の運用排出は算定境界で所在が決まり（自社Scope1+2／Scope3カテゴリ11・13・14）、自社Scope1+2の変化は ΔE ≒ 資産イベント＋算定定義変更＋電力調達属性＋運用効率 で、運用効率項は年数%以下にとどまる。カテゴリ11の変動様式は業種ではなく算定アルゴリズム（竣工コホート×供用年数／金額原単位／自社原単位連動）で決まる。
  - 予測：どのクラスタでも年5%超のScope1+2変化の大半に、資産イベント・定義変更・調達属性変更のいずれかが同年度に開示される; 竣工コホート型のカテゴリ11は売上の5倍以上変動し、金額原単位型は売上並み以下; 建築物LCA制度化後、カテゴリ11の算定アルゴリズムが収斂すると社間の変動様式差が縮小する ／ 反証条件：同一境界・同一係数で運用効率のみによる年5%超の削減が複数社で定量開示される、または同じアルゴリズムのカテゴリ11で変動様式が大きく異なる場合。

## 検証（10）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|
| V-RED-E-009 | H-TOBU_REAL_ESTATE-E-01 | mixed | True | 2024〜2026 | XFER-equipment-RED-W2 (opus/high) | 反証条件（設備専任部署・設備系資格・設備工事の自社実施）を、自社会社概要の許認可、W1凍結後に竣工した開発物件（ヴィスタコート幡ヶ谷）の設計監理者・施工者、PCFの施工・アフター体制で点検。許可業種は国交省検索で照会を試みた。 | 外部委託は支持：ヴィスタコート幡ヶ谷は外部設計事務所が設計・監理、外部建設会社が施工。PCFも施工会社（イトーピアホーム）が施工・アフター窓口。一方、自社は建設業許可（特定・一般）・一級建築士事務所登録を持ち「建物の建築、補修…工事の施工ならびに請負業」を営業種目とし（K-RED-E-007）、許認可上の基盤は存在する。許可業種は国交省検索が自動照会を拒否し未確認。判定：revise（H-RED-E-06：許認可と実務の乖離を明示）。 | K-RED-E-007 |
| V-RED-E-010 | H-TOBU_REAL_ESTATE-E-02 | mixed | True | 2022〜2026 | XFER-equipment-RED-W2 (opus/high) | 予測1（回転型物件の資料に省エネ認証・仕様が少ない）を、W1凍結後に竣工した売却前提の新規開発物件（ヴィスタコート幡ヶ谷）の自社資料で判定。競合仮説・機構の一般性を同クラスタ他社（三菱地所レジデンス）の販売・賃貸物件で点検（V-RED-E-014と併用）。 | 東武不動産内では支持：ヴィスタコート幡ヶ谷は売却を前提にPMがリーシングし、自社コラム・リリースは天井高・食洗機・内廊下等を訴求するが省エネ・ZEH・BELS・断熱・空調・換気の語は無い。しかし同クラスタの三菱地所レジデンスは販売・賃貸という同じく運用便益が買い手・入居者に帰属する事業で2025年以降ZEH-M Orientedを標準化（K-RED-E-003）しており、「運用便益が買い手に帰属するので投資は価格反映範囲に限定」という機構は一般化できない。分岐要因は売主グループのScope3カテゴリー11の算定・目標（三菱地所は算定、東武グループはScope3合計のみ）と考えられる。判定：re | K-RED-E-003 |
| V-RED-E-011 | H-TOBU_REAL_ESTATE-E-03 | supports | True | FY2022〜FY2025, 2026-08〜12 | XFER-equipment-RED-W2 (opus/high) | 反証条件（個社の目標・実績が他系統で見つかる）を、親会社の環境データ再読（Scope3内訳の有無）、東京都の公表データ検索の試行で点検。同型の構造を三菱地所設計へ転用（V-RED-E-013）。 | 親会社環境データはScope1・2の連結値とScope3合計のみで個社値・カテゴリー内訳は無い。新規開発物件の自社資料にも環境データは無い。東京都の地球温暖化対策報告書（中小規模事業所）公表データ検索はJavaScript描画で取得できず（不存在の主張ではない）。反証条件は不成立。判定：register（原文のまま登録）。 |  |
| V-RED-E-012 | H-TOBU_REAL_ESTATE-E-04 | mixed | True | 2024-10〜2026 | XFER-equipment-RED-W2 (opus/high) | W1凍結後に取得されたPCF性能節の画像確認結果（W1B）で予測1・2を判定し、反証可能性と制度変化（2025年4月 省エネ基準適合義務）を点検。 | 予測1（高天井プランで暖房負荷対策が併記）：ガス温水式床暖房・Low-E複層ガラス・アルミ樹脂複合サッシの列挙で支持。予測2（数値性能は限定的）：断熱等級・UA値は表示なしで支持。反証条件（上位等級の確認、実測で温度分布問題なし）は不成立。ただし原仮説の主文「熱負荷リスクを持つ」は公開データでは反証不能で、2025年4月以降の新築は省エネ基準適合が義務となり最低水準が制度で決まる。判定：revise（H-RED-E-08：開示の仮説へ縮約）。 |  |
| V-RED-E-013 | H-TOBU_REAL_ESTATE-E-03 | supports | True | FY2024〜FY2025 | XFER-equipment-RED-W2 (opus/high) | 転用検証：「非上場100%子会社の環境データは親会社連結に吸収され個社値が公開されない」を三菱地所設計に適用し、親会社有報・当社サイトの開示を点検。 | 三菱地所設計についても、親会社有報の気候変動指標はグループ全体値のみで当社単独のScope1〜3は無い一方、人的資本指標（女性管理職10.7%等）は当社名で親会社有報に個社開示されている。環境は連結吸収・人的資本は個社開示という非対称は東武不動産（女性管理職5.9%等が親会社有報に個社記載）と同型。転用は支持。 |  |
| V-RED-E-014 | H-TOBU_REAL_ESTATE-E-02 | contradicts | True | 2022〜2025 | XFER-equipment-RED-W2 (opus/high) | 転用検証：回転型（販売・賃貸）では環境性能投資が価格反映範囲に限定されるという機構を、三菱地所グループの住宅事業（三菱地所レジデンス）に適用。 | 三菱地所レジデンスは2025年以降の全分譲販売・賃貸募集物件でZEH-M Oriented（またはZEH Oriented）を標準とし、入居後CO2の見える化を施策に掲げる。三菱地所のScope3カテゴリー11は売却床面積×前年度m2当たりScope1+2×50年で算定され、販売物件の使用段階排出が売主の目標に入る。運用便益が買い手に帰属する構造は同じでも環境投資は標準化されており、転用は反証された（K-RED-E-003）。 | K-RED-E-003 |
| V-RED-E-015 | H-MEC-E-01 | mixed | True | FY2024〜FY2026 | XFER-equipment-RED-W2 (opus/high) | 転用検証：「技術知識は法人境界で専門子会社に分散し、本体は発注者・調整者」を東武グループ（東武不動産・東武鉄道）に適用。 | 東武鉄道有報の研究開発は運輸のみ（不動産は該当なし）、東武不動産の特許0件。設備管理は東武ビルマネジメント、熱供給は東武エネルギーマネジメント等の別法人で、SHASE技術賞の検証・評価者として現れるのも東武エネルギーマネジメント。技術記録が専門子会社に現れる点は同型。ただし東武不動産自身は親会社ではなく子会社で、グループ内に三菱地所設計に相当する設計子会社は確認されず、技術の担い手の一部はグループ外の設計事務所・施工会社。部分的に支持。 |  |
| V-RED-E-016 | H-MEC-E-04 | mixed | True | 2011〜2026 | XFER-equipment-RED-W2 (opus/high) | 転用検証：DHCの計画—設計—運転—需要の内部化を東武グループ（東京スカイツリー地区）に適用。 | 東武グループでも熱供給（東武エネルギーマネジメント：スカイツリー地区、延床182,563m2、蓄熱槽約7,000m3）は親会社100%子会社が所有・運営し、グループ施設が需要家となる内部化が見られる。ただし東武不動産と熱供給会社の関係を示す記述は無く、設計を担うグループ設計子会社も確認されないため、内部化はグループ水準で部分的に成立し、東武不動産という法人には適用されない。部分的に支持。 |  |
| V-RED-E-017 | H-TOBU_REAL_ESTATE-E-01 | mixed | True | 2026 | XFER-equipment-RED-W2 (opus/high) | 転用検証：「設備の技術判断と実務は内製されず、技術需要と社員の担当可能性は一致しない」を三菱地所本体に適用。 | 三菱地所本体は設備・技術を冠した部署が組織図に無く空調特許も0件だが、ビル営業部WPS室で電気・機械設備のテナント入居工事の設計監理・CMを担う技術者を経験者採用しており、設備の発注者側技術判断（B工事の設計監理、見積査定、A工事との調整）は本体で内製されている。東武不動産（設備系資格の記載なし、総合職のみ）とは異なり、規模と保有ポートフォリオに応じて発注者側の設備技術が本体に置かれる。部分的に支持（設計・開発は子会社、発注者側技術は本体）。 |  |
| V-XE-021 | H-RED-E-09 | mixed | True | 2015〜2025 | XFER-equipment-CROSS-W4 (opus/high) | 予測1（クラスタ外の大手デベロッパーでも本体名義の技術成果は専門子会社より少ない）をJ-STAGE所属件数で検定 | 三井不動産11・東急不動産5・住友不動産0と本体は少なく、三菱地所本体も三菱地所設計を除くと最大5件で予測と整合。ただし森ビルは本体所属の空調論文65件（蓄熱46件）で、自社に設計・運転機能を持つデベロッパーでは本体に技術成果が現れる。反証条件（特許で設計子会社を上回るデベロッパーが複数）は未検定だが、規模や環境目標ではなく本体の役割（設計・運転の内製）が分岐を決める可能性が高い。 | K-XE-004 |

## 転用（8）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|
| X-RED-E-001 | H-MEC-E-01 | MEC | TOBU_REAL_ESTATE | partially_supported | V-RED-E-015 | 適用条件：設備・熱の専門子会社をグループ内に持つこと。差分：東武不動産は親会社ではなく子会社で、グループに設計子会社が無く、設計・施工は外部の事務所・建設会社にも分散。 |
| X-RED-E-003 | H-TOBU_REAL_ESTATE-E-03 | TOBU_REAL_ESTATE | MJD | supported | V-RED-E-013 | 環境データは親会社連結に吸収、人的資本指標は親会社有報に個社記載という非対称が両社で同型。適用条件：非上場100%子会社で親会社が有報提出会社。 |
| X-RED-E-004 | H-TOBU_REAL_ESTATE-E-03 | TOBU_REAL_ESTATE | MEC | not_applicable | V-RED-E-011 | 三菱地所は連結の開示主体であり、吸収される側ではない。 |
| X-RED-E-005 | H-TOBU_REAL_ESTATE-E-02 | TOBU_REAL_ESTATE | MEC | refuted | V-RED-E-014 | 三菱地所レジデンスは販売・賃貸の回転型でもZEH-M Orientedを標準化。差分：売主グループがScope3カテゴリー11（販売物件の使用段階）を目標対象として算定。改訂版H-RED-E-07で分岐変数として採用。 |
| X-RED-E-006 | H-TOBU_REAL_ESTATE-E-01 | TOBU_REAL_ESTATE | MEC | partially_supported | V-RED-E-017 | 設計・技術開発の非内製は同型だが、三菱地所本体はテナント工事の設備設計監理を担う技術者を内製しており、発注者側技術判断の内製度が異なる。 |
| X-RED-E-007 | H-MEC-E-04 | MEC | TOBU_REAL_ESTATE | partially_supported | V-RED-E-016 | 東武グループ水準では熱供給の内部化（東武エネルギーマネジメント）が成立するが、東武不動産という法人との接続は未確認で、法人単位には適用できない。 |
| X-RED-E-008 | H-MEC-E-02 | MEC | TOBU_REAL_ESTATE | proposed |  | 事前登録（H-RED-E-10）：東武グループの2026年4月からの再エネ電力置換で、FY2026のScope2が電力使用量と無関係に30%以上減ると予測。判定は2027年公表の東武鉄道環境データで行う。親会社値であり東武不動産の個社値ではない点に注意。 |
| X-XE-021 | H-RED-E-09 | RED | クラスタ外デベロッパー（森ビル・三井不動産・東急不動産・住友不動産） | partially_supported | V-XE-021 | 森ビルが例外候補（設計・運転の内製）。 |

## 反例（3）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-RED-E-003 | H-TOBU_REAL_ESTATE-E-02 | MEC | TOBU_REAL_ESTATE,MEC | returned | TOBU_REAL_ESTATE-equipment-validation,MEC-equipment-validation | 三菱地所レジデンスは販売・賃貸という運用便益が買い手・入居者に帰属する事業で、2025年以降の全物件にZEH-M Orientedを標準採用。「回転型では環境投資は価格反映範囲に限定」の機構に対する同クラスタ内の反例。 |
| K-RED-E-007 | H-TOBU_REAL_ESTATE-E-01 | TOBU_REAL_ESTATE | TOBU_REAL_ESTATE | returned | TOBU_REAL_ESTATE-equipment-validation | 東武不動産は建設業許可（特定・一般）と一級建築士事務所登録を持ち、建物の建築・補修・改良工事の施工・請負を営業種目とする。反証条件「設備工事の自社実施の記載」の基盤に当たる（許可業種は未確認）。 |
| K-XE-004 | H-RED-E-09 | J-STAGE所属：森ビル（クラスタ外デベロッパー） | MEC,MJD,TOBU_REAL_ESTATE | returned | MEC-equipment-validation,MJD-equipment-validation,TOBU_REAL_ESTATE-equipment-validation | 森ビル所属の空調論文65件（蓄熱46件）。設計・運転を内製するデベロッパーでは本体に技術成果が現れ、「デベロッパー本体ではなく専門子会社」という一般化の境界条件（本体の役割）を示す。特許での再検定が必要。 |
