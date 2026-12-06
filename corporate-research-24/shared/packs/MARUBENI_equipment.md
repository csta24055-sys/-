# 証拠パック｜MARUBENI｜equipment（正本台帳からの自動生成・引用は各レコードIDで行う）

## 法人同定

```json
{
 "status": "verified",
 "legal_name": "丸紅株式会社",
 "legal_name_en": "Marubeni Corporation",
 "corporate_number": "9010001008776",
 "securities_code": "8002",
 "listed": true,
 "established": "1949-12-01（前身1858年創業）",
 "headquarters": "東京都千代田区（有報の記載。FY2014時点は東京都千代田区大手町）",
 "boundaries": [
  {
   "period": "FY2014〜FY2025",
   "entity": "丸紅株式会社連結",
   "relation": "self",
   "scope_note": "IFRS連結。連結子会社324社・関連会社等153社（FY2025）",
   "source_ids": [
    "S-MARUBENI-G-001",
    "S-MARUBENI-G-002"
   ]
  },
  {
   "period": "2001-10〜",
   "entity": "伊藤忠丸紅鉄鋼",
   "relation": "subsidiary",
   "scope_note": "伊藤忠商事と共同設立、議決権50.00%、関連会社等欄に記載。連結／持分法の区分は要確認",
   "source_ids": [
    "S-MARUBENI-G-001"
   ]
  },
  {
   "period": "FY2025",
   "entity": "丸紅新電力・三峰川電力・丸紅洋上風力開発・SmartestEnergy",
   "relation": "subsidiary",
   "scope_note": "電力事業の主要関係会社（有報の記載による）",
   "source_ids": [
    "S-MARUBENI-G-001"
   ]
  }
 ],
 "consolidation_notes": "本層は連結（IFRS）を主とし、人事は提出会社（単体）を区別する。法人番号は取得できず未記入。FY2025よりセグメント再編のため過年度と非連続。",
 "single_source_fields": [],
 "verification_issues": [],
 "source_ids": [
  "S-MARUBENI-G-001",
  "S-MARUBENI-G-002",
  "S-MARUBENI-E-001",
  "S-MARUBENI-E-003",
  "S-MARUBENI-G2-003",
  "S-MARUBENI-G2-004"
 ]
}
```

## 資料（12）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-006 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 8002.T (Marubeni Corporation) | https://query1.finance.yahoo.com/v8/finance/chart/8002.T?range=max&interval=1mo&events=div,split |
| S-MARUBENI-E-001 | securities_report | 丸紅株式会社（EDINET提出） | 2025-06-17 | FY2024 (2024-04〜2025-03) | partial |  | EDINET 有価証券報告書 第101期（2024年4月〜2025年3月）丸紅株式会社 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100VYGC.pdf |
| S-MARUBENI-E-002 | securities_report | 丸紅株式会社（EDINET提出） | 2015-06-19 | FY2014 (2014-04〜2015-03) | partial |  | EDINET 有価証券報告書 第91期（平成26年4月〜平成27年3月）丸紅株式会社 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S1004YP4.pdf |
| S-MARUBENI-E-003 | securities_report | 丸紅株式会社（EDINET提出） | 2025-11-10 | FY2025中間 (2025-04〜2025-09) | partial |  | EDINET 半期報告書 第102期中（2025年4月〜9月）丸紅株式会社 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100X01N.pdf |
| S-MARUBENI-E-004 | company_web | 丸紅株式会社 | 2026 | 2021年度〜2026年3月期 | partial |  | 丸紅 環境データ（GHG排出量・エネルギー消費量ほか） | https://www.marubeni.com/jp/sustainability/environment/env_data/ |
| S-MARUBENI-E-005 | company_web | 丸紅株式会社 | 2026 | FY2025〜2026年3月期 | partial |  | 丸紅 気候変動対策への貢献（TCFD提言に基づく情報開示） | https://www.marubeni.com/jp/sustainability/environment/tcfd/ |
| S-MARUBENI-E-006 | company_web | 丸紅株式会社 | 2020-09-08 | 2020〜2021年度 | partial |  | 丸紅グループの購入電力のCO2フリー化推進ならびに温室効果ガス排出削減目標について（2020-09-08） | https://www.marubeni.com/jp/news/2020/release/00020.html |
| S-MARUBENI-E-007 | company_web | 丸紅株式会社 | 2023-01-23 | 2023 | full |  | サウジアラビア・地域冷房事業参画を目的とした合弁会社の設立に関する契約の締結について（2023-01-23） | https://www.marubeni.com/jp/news/2023/release/00009.html |
| S-MARUBENI-E-008 | company_web | 三菱地所／丸紅／丸の内ダイレクトアクセス | 2022-02-07 | 2022 | full |  | 全てのデータセンターの電力を再生可能エネルギー由来に（三菱地所・丸紅・丸の内ダイレクトアクセス、2022-02-07） | https://www.marubeni.com/jp/news/2022/release/20220207J.pdf |
| S-MARUBENI-E-009 | company_web | 丸紅株式会社 | 2024-02-15 | 2024 | full |  | Yondr Groupとのハイパースケールデータセンター開発に関するパートナーシップ契約の締結について（2024-02-15） | https://www.marubeni.com/jp/news/2024/info/00009.html |
| S-MARUBENI-E-010 | integrated_report | 丸紅株式会社 | 2025 | FY2024 (2024-04〜2025-03) | partial |  | 丸紅 統合報告書2025 SECTION4 事業ポートフォリオ | https://www.marubeni.com/jp/ir/reports/integrated_report/pdf/2025_jp_04.pdf |
| S-MARUBENI-E-011 | recruitment | 丸紅株式会社 | 2026 | 2026 | partial |  | 丸紅 採用情報トップページ | https://www.marubeni.com/jp/recruit/ |

## 査読記録の範囲と限界（12）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-MARUBENI-E-001 | S-MARUBENI-E-001 | partial | 約244頁のうち上記範囲のみ。財務諸表注記、役員の状況、リスク全文は未読。全文語検索（grep）で建築設備士等の資格語の不在のみ確認。 |
| R-MARUBENI-E-002 | S-MARUBENI-E-002 | partial | 旧基準（IFRS初期）時点の一部のみ。全文は未読。 |
| R-MARUBENI-E-003 | S-MARUBENI-E-003 | partial | 半期報告書の財務注記は未読。 |
| R-MARUBENI-E-004 | S-MARUBENI-E-004 | partial | ☆印の意味はページ抜粋内で確認できず（速報／第三者保証の区別等は未確認）。水・廃棄物等は未精読。 |
| R-MARUBENI-E-005 | S-MARUBENI-E-005 | partial | シナリオ分析詳細・リスク機会表は未精読。 |
| R-MARUBENI-E-006 | S-MARUBENI-E-006 | partial | 本文後半（目標詳細・脚注）は未精読。 |
| R-MARUBENI-E-007 | S-MARUBENI-E-007 | full | 出資比率・容量・COP等の技術仕様は記載なし。 |
| R-MARUBENI-E-008 | S-MARUBENI-E-008 | full | 丸紅の出資比率、PUE、空調方式の記載なし。 |
| R-MARUBENI-E-009 | S-MARUBENI-E-009 | full | 冷却方式・PUE・投資額の記載なし。 |
| R-MARUBENI-E-010 | S-MARUBENI-E-010 | excerpt | 全体は約280KBのテキスト中、キーワード周辺のみ。数値の根拠としては使用しない。 |
| R-MARUBENI-E-011 | S-MARUBENI-E-011 | metadata | 該当語は検出されず。個別の職種ページ・社員紹介は未取得。 |
| R-TRG-E-013 | S-MARUBENI-E-004 | partial | ウェブページのHTMLをテキスト化。☆★の保証区分以外の値は未保証。 |

## 主張（47）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-MARUBENI-E-001 | fact | 2025-03時点 | connections | 丸紅株式会社は東京都千代田区大手町一丁目4番2号を本店とし、東京証券取引所プライム市場に上場している（EDINETコードE02498）。有価証券報告書上の親会社は「該当ありません」。 | S-MARUBENI-E-001@表紙・【株式等の状況】・【親会社】(support) | 証券コードと法人番号は本タスクの確認範囲で資料上確認できず未確認。 |
| C-MARUBENI-E-002 | fact | 2025-03-31 | connections | 大株主上位は日本マスタートラスト信託銀行（信託口）16.55%、BNY Mellon系名義10.14%、日本カストディ銀行（信託口）6.56%、明治安田生命2.27%で、特定の事業会社親会社は存在しない。 | S-MARUBENI-E-001@【大株主の状況】(support) | 信託名義の実質株主は不明。 |
| C-MARUBENI-E-003 | fact | 1858〜2025 | connections | 丸紅は1858年の創業を前身とし1949年に設立、1955年に高島屋飯田と合併して丸紅飯田、1972年に丸紅へ商号変更、2001年10月に伊藤忠商事と共同設立した伊藤忠丸紅鉄鋼へ鉄鋼製品営業を承継させた。 | S-MARUBENI-E-001@p.4 【沿革】(support) | 沿革は抜粋。1858年以降の詳細は有報では簡略。 |
| C-MARUBENI-E-004 | fact | 2025-03-31 | connections,wlc | 伊藤忠丸紅鉄鋼は丸紅の持分50.00%の関連会社等であり、鉄鋼製品等の輸出入・販売・加工を行う。連結子会社ではなく丸紅単独の支配下にない共同出資会社である。 | S-MARUBENI-E-001@【関係会社の状況】関連会社等一覧(support) | 持分法適用か否かの会計区分の細部は未確認。同社の鉄鋼調達量・CO2データは本資料群に無い。 |
| C-MARUBENI-E-005 | fact | 2025-03-31 | connections,wlc | 丸紅建材リースは丸紅の持分37.11%の関連会社等で、鋼材の賃貸・販売・修理・加工を事業とする。 | S-MARUBENI-E-001@【関係会社の状況】関連会社等一覧(support) | 仮設鋼材リースの建設現場での具体的利用や再利用率は未確認。 |
| C-MARUBENI-E-006 | fact | 2025-03-31 | connections | 当社グループは連結子会社338社・関連会社等160社で構成され、17のオペレーティング・セグメント（金属、エネルギー、電力、インフラプロジェクト、金融・リース・不動産等）で事業を展開する。 | S-MARUBENI-E-001@p.5-7 【事業の内容】(support) | セグメント名は2025年度中に再編（半期報告書では「電力・インフラサービス」等）されている。 |
| C-MARUBENI-E-007 | fact | 2025-03-31 | connections,energy | 電力セグメントは発電事業と電力サービス事業（小売、分散型電源、蓄電池・需給調整等）の開発・投資・保守・運営・資産維持管理に加え、発電・送変電機器の納入・工事請負を行い、主要会社に丸紅新電力、三峰川電力、丸紅洋上風力開発、SmartestEnergy、秋田洋上風力発電がある。 | S-MARUBENI-E-001@p.6 【事業の内容】電力(support) | 各社の設備容量・運転保守体制は有報本文では不明。 |
| C-MARUBENI-E-008 | fact | 2026-03末 | energy,connections | 丸紅の持分ベース電源構成（2026年3月期末）は石炭火力約1.4GW、再生可能エネルギー約2.6GW、ガス火力・その他約7.6GWである。 | S-MARUBENI-E-005@電源構成注記（2026年3月期末時点）(support) | 持分ベースかネットかの定義、国内外内訳は未確認。 |
| C-MARUBENI-E-009 | fact | 2019〜2050 | energy | 丸紅は2019年3月期末約3GWの石炭火力ネット発電容量を2025年までに半減、2030年までに約1.3GW、2050年までにゼロとする目標を掲げ、2026年3月期末は約1.4GWである。 | S-MARUBENI-E-001@p.29 気候変動指標・目標(support); S-MARUBENI-E-005@2030目標・石炭火力ネット発電容量(support) | 2025年末の達成判定は2026年3月期実績表記に依存。 |
| C-MARUBENI-E-010 | fact | 2020〜2050 | energy,wlc | 丸紅は2050年までにGHG排出ネットゼロ（Scope1・2およびScope3カテゴリ15）を掲げ、2030年までにScope1・2を2020年3月期（約1百万t）比50%削減、Scope3カテゴリ15を同約36百万t比20%削減する。 | S-MARUBENI-E-001@p.29 気候変動対策 指標及び目標(support) | 基準年排出量の再計算方針（M&A・清算反映）の詳細は未確認。 |
| C-MARUBENI-E-011 | fact | FY2021〜FY2025 | energy | 2025年3月期のScope1は939,015t-CO2e、Scope2（マーケット基準）は214,727t-CO2e、合計1,153,741t-CO2eで、2022年3月期の合計1,239,046tから約7%低下した。2026年3月期は合計1,039,700t（☆付）。 | S-MARUBENI-E-004@GHG排出量表（Scope1・2）(support) | 連結範囲は清算・売却方針決定済み子会社を除く等、年度で変動。☆の意味は未確認。 |
| C-MARUBENI-E-012 | fact | FY2024(2025-03) | energy,wlc | Scope1の約86%（2025年3月期、803,839t）はエネルギー起源CO2で、残り135,175tは生石灰製造等に由来するエネルギー起源以外のGHGである。 | S-MARUBENI-E-004@Scope1排出量内訳(support) | 事業別（発電・製造・オフィス）の配分は未開示。 |
| C-MARUBENI-E-013 | fact | FY2025(2025-04〜2026-03) | wlc,energy | グループScope3は2026年3月期でカテゴリ1が37百万t（肥料・穀物・化学品等）、カテゴリ11が15百万t（化石燃料等）、カテゴリ15が23百万t（発電事業等）、合計87百万tで、建築物の使用段階や建材を主とする区分は主要カテゴリに現れない。 | S-MARUBENI-E-005@Scope3合計表・カテゴリ注記(support) | 建材・不動産開発の寄与がカテゴリ1/2/11/13の内数にどれだけ含まれるかは未確認。 |
| C-MARUBENI-E-014 | fact | FY2021〜FY2025 | energy | エネルギー消費量は2025年3月期15,906千GJ、購入電力は704,353千kWhでうち再生可能エネルギー比率は22%（2026年3月期は721,924千kWh、20%）で、連結全体では再エネ比率はほぼ横ばいである。 | S-MARUBENI-E-004@エネルギー・電力消費量表(support) | 対象は丸紅単体および連結子会社。電力のうち事務所・工場・発電所の内訳は不明。 |
| C-MARUBENI-E-015 | fact | FY2021〜 | energy,connections | 丸紅単体の国内主要拠点（東京本社、各支社・支店）の購入電力は2022年3月期から再生可能エネルギー100%としており、連結全体の再エネ比率（約20%）との間に境界差がある。 | S-MARUBENI-E-004@エネルギー・電力消費量 注記(support); S-MARUBENI-E-006@本文冒頭(support) | 100%の調達手段（証書・RE電力）の比率は未確認。 |
| C-MARUBENI-E-016 | fact | 2020-09 | energy,connections | 丸紅は2020年9月に、国内全単体事業所の購入電力を2021年度から実質CO2フリー化し、国内連結子会社へも推進する方針を発表、電力小売の100%子会社丸紅新電力を活用する構図が示されている。 | S-MARUBENI-E-006@本文冒頭(support) | 手段詳細は後半未精読。 |
| C-MARUBENI-E-017 | fact | 2023-01 | connections,thermal,hvac_air | 丸紅は2023年1月にAjlan & Bros Holding Group、United District Energy International（UDEI）とサウジアラビアでの地域冷房事業参画を目的とする合弁会社設立契約を締結し、地域冷房を冷水の一括製造・導管供給で個別建物の冷房設備より効率化できるプラントシステムと説明している。 | S-MARUBENI-E-007@本文全体(support) | 出資比率、容量、COP、運営主体は未記載。 |
| C-MARUBENI-E-018 | fact | 2023-01 | connections,people_roles | 同リリースは丸紅の役割をサウジでのインフラ事業開発・運営ノウハウとし、冷却技術・運営経験はUDEI、現地網はAjlan & Brosが担う分担を示し、「地域密着型・ユーティリティサービス事業」の拡張と位置付ける。 | S-MARUBENI-E-007@本文 事業説明部(support) | プラント設計・EPC・運転保守の担当企業は未記載。 |
| C-MARUBENI-E-019 | fact | 2022-02 | energy,connections | 三菱地所と丸紅が出資する丸の内ダイレクトアクセスは、2022年2月に保有する3データセンターの全消費電力をトラッキング付FIT非化石証書により再生可能エネルギー由来へ切り替え、年間約9,800tのCO2削減を見込むと発表した。 | S-MARUBENI-E-008@本文全体(support) | 丸紅の出資比率、PUE、冷却方式の記載なし。証書による環境価値であり物理的な電力消費削減ではない。 |
| C-MARUBENI-E-020 | fact | 2024-02 | connections,energy | 丸紅は2024年2月にYondr Groupと西東京でのハイパースケールデータセンター（約20MW以上と定義）開発のパートナーシップ契約を締結し、再エネ供給のプランニングを主導する役割を明記している。 | S-MARUBENI-E-009@本文全体(support) | 開発規模、冷却方式、PUE、投資額は未記載。契約後の進捗は未確認。 |
| C-MARUBENI-E-021 | inference | 2022-2024 | hvac_air,thermal,energy | データセンターに関する2件の丸紅公表資料（丸の内DA、Yondr）では、電力・再エネ調達が主題で、冷却方式、PUE、排熱利用への言及は確認できなかった。 | S-MARUBENI-E-008@本文全体(context); S-MARUBENI-E-009@本文全体(context) | 他資料に記載がある可能性を排除できない。不在は証拠の不在であって不存在の証明ではない。 |
| C-MARUBENI-E-022 | fact | FY2014・FY2024 | people_roles,hvac_air | 有価証券報告書の【研究開発活動】は2024年度、2014年度とも「特に記載すべき事項はありません」であり、技術研究所等の研究開発組織は有報上確認できない。 | S-MARUBENI-E-001@p.60 【研究開発活動】(support); S-MARUBENI-E-002@【研究開発活動】(support) | 研究開発費を会計上計上していないだけで、個別事業での技術評価体制は別に存在し得る。 |
| C-MARUBENI-E-023 | fact | 2025-03-31 | energy,connections | 2025年3月期の【設備投資等の概要】は「特に記載すべき事項はありません」で、提出会社の主要設備は本社オフィスビル（土地19,462百万円、建物及び構築物10,755百万円、従業員2,792人）である。 | S-MARUBENI-E-001@pp.61-62 【設備の状況】(support) | 本社ビルの空調方式・省エネ性能は有報に無い。所有形態（使用権資産含む）の区分は未確認。 |
| C-MARUBENI-E-024 | fact | 2025-03-31 | thermal,energy,connections | 在外子会社の主要設備は、パルプ製造工場、植林、インスタントコーヒー工場、食肉工場、油ガス田権益、アルミ製錬、鉱山、上下水道・水処理施設で、建築物の設備よりプロセス・資源系資産が中心である。 | S-MARUBENI-E-001@p.62 在外子会社の設備の状況(support) | 設備の省エネ・熱管理実態は未確認。 |
| C-MARUBENI-E-025 | fact | 2025-03-31 | people_roles | 提出会社の従業員は4,304人（平均年齢42.5歳、平均勤続17.9年、平均年間給与約17.09百万円）で、連結従業員は51,834人（臨時7,310人）であり、電力セグメントは連結2,024人・単体299人である。 | S-MARUBENI-E-001@pp.19-20 【従業員の状況】(support) | 職種区分（技術系・事務系）や資格保有者数は有報に無い。 |
| C-MARUBENI-E-026 | fact | FY2014(2015-03) | people_roles | 2015年3月期の提出会社の従業員は4,379人（平均年齢41.5歳、平均勤続16.7年、平均年間給与約13.06百万円）で、電力・インフラ319人、プラント291人であった。 | S-MARUBENI-E-002@【従業員の状況】(support) | セグメント定義が現行と異なり単純比較不可。 |
| C-MARUBENI-E-027 | inference | FY2014-FY2024 | people_roles | 平均年間給与は2015年3月期の約13.06百万円から2025年3月期の約17.09百万円へ約31%上昇し、平均年齢は41.5歳から42.5歳へ1.0歳上昇した。 | S-MARUBENI-E-001@p.20 【従業員の状況】(support); S-MARUBENI-E-002@【従業員の状況】(support) | 賞与含む名目値。職種構成・人員入替の影響は未補正。 |
| C-MARUBENI-E-028 | fact | FY2014 | thermal,energy | 2014年度（2015年3月期）の有報は、プラント分野で欧州の工場向け熱電併給（コージェネレーション）事業の拡大、電力・インフラで国内メガソーラー3件稼働・海外火力発電参画を記載している。 | S-MARUBENI-E-002@経営成績 電力・インフラ／プラント(support) | CHPの規模・熱利用先は未確認。 |
| C-MARUBENI-E-029 | fact | FY2023-FY2024 | connections,energy | 2025年3月期の電力セグメント利益は660億円（前年473億円）で、増益要因に前年の台湾発電所EPC案件の工事損失引当金の反動が挙げられており、EPC（建設請負）の工事損失リスクを丸紅が負担した例である。 | S-MARUBENI-E-001@【経営成績】セグメント別 電力(support) | 引当額は本資料では未取得。 |
| C-MARUBENI-E-030 | fact | FY2024 | connections | 連結業績（IFRS）は2025年3月期に収益7兆7,902億円、親会社所有者帰属当期利益5,030億円、親会社所有者帰属持分比率39.44%であり、設備関連事業は連結全体の中で特定開示される単独区分ではない。 | S-MARUBENI-E-001@主要な経営指標等の推移(support) | 設備関連売上は区分開示なし。 |
| C-MARUBENI-E-031 | fact | 2025-07 | connections | 丸紅都市開発（100%連結子会社）などの国内不動産事業は、2025年7月1日に第一生命ホールディングスと50%ずつ出資する持株会社「第一ライフ丸紅リアルエステート」へ統合され、丸紅都市開発等は丸紅の連結子会社でなくなり支配喪失益76,455百万円が認識された。 | S-MARUBENI-E-001@【関係会社の状況】丸紅都市開発(support); S-MARUBENI-E-003@後発事象・事業統合(support) | 統合後の開発物件の設備仕様・ZEB等は未確認。 |
| C-MARUBENI-E-032 | fact | FY2024 | connections | 丸紅は総事業費50億円超かつ開発期間2年超の大型不動産開発事業の支払利息を取得原価に算入する会計方針を採っており、不動産開発が資本集約的・長期事業として扱われている。 | S-MARUBENI-E-001@会計方針 大型不動産開発事業(support) | 当該案件の具体物件・規模は未確認。 |
| C-MARUBENI-E-033 | fact | 2025-03-31 | connections,hvac_air | 丸紅プロテックス（100%）は製鉄・産業機器の販売、環境関連事業・機器販売、海外での工場建設及び機械設備の物流を行う連結子会社で、インフラプロジェクトに区分される。 | S-MARUBENI-E-001@【関係会社の状況】丸紅プロテックス(support) | 空調・集塵設備の取扱有無は本資料からは未確認。 |
| C-MARUBENI-E-034 | fact | FY2024 | connections,energy | 気候関連リスクの高い事業領域は、IEA等のシナリオ分析と脱炭素計画・長期ビジョンとの整合を考慮して投融資委員会等の意思決定に反映するとしており、気候配慮は投融資審査の意思決定プロセスに組み込まれている。 | S-MARUBENI-E-001@サステナビリティ 気候変動 リスク管理(support) | 審査での定量基準（内部炭素価格等）は未確認。 |
| C-MARUBENI-E-035 | fact | FY2024 | energy,connections | 三峰川電力（100%）による中小水力発電が国内事業に含まれ、同社が運用を担う三峰川伊那蓄電所が運転を開始して系統の調整力供給に貢献していると記載されている。 | S-MARUBENI-E-001@経営成績 電力 概況(support); S-MARUBENI-E-004@水使用量注記（三峰川電力の流れ込み式水力）(support) | 蓄電所の容量・運転開始日は未取得。 |
| C-MARUBENI-E-036 | fact | FY2024 | energy,connections | 丸紅グループは水処理・海水淡水化事業（チリAguas Decima、Codelco向け海水淡水化・送水等）に参画し、ポンプ・水処理設備を伴う資産を保有・建設している。 | S-MARUBENI-E-001@p.62 Aguas Decima／経営成績 インフラ(support) | ポンプ動力・エネルギー原単位は未確認。 |
| C-MARUBENI-E-037 | inference | 2025-03 | people_roles | 有価証券報告書本文には、建築設備士、管工事施工管理技士、エネルギー管理士等の設備系資格語は検出されず、設備技術者の公開人員区分は確認できない。 | S-MARUBENI-E-001@全文語検索（grep）(support) | PDFテキスト抽出に基づく語検索の不在確認。サステナビリティ報告や採用ページ個別職種の語は別資料の可能性。 |
| C-MARUBENI-E-038 | inference | 2026 | people_roles | 丸紅の採用情報トップページの見出し語検索では、設備・建築・エンジニア等の職種語は検出されず、設備系専門職の採用像は本資料の範囲では確認できない。 | S-MARUBENI-E-011@トップページ（語検索）(support) | 職種別ページ・社員紹介は未取得。非役員個人は記録しない。 |
| C-MARUBENI-E-039 | fact | FY2025 | energy,connections | 丸紅は2026年3月期に、SmartestEnergyと丸紅新電力の共同出資で丸紅パワートレーディングを設立し、国内電力トレーディングを開始したとTCFDページに記載している。 | S-MARUBENI-E-005@電力トレーディング記述(support) | 設立日・資本構成の詳細は未取得。 |
| C-MARUBENI-E-040 | fact | FY2022-FY2025 | wlc,energy | Scope3カテゴリ8（リース資産・上流）はScope1・2に含めて算定されており、リース事務所等のエネルギー使用は主にScope1・2に計上される。 | S-MARUBENI-E-004@Scope3表 カテゴリ8(support) | 算定対象となるリース資産の中身は未確認。 |
| C-MARUBENI-E-041 | inference | FY2024 | energy,hvac_air | 丸紅のScope1・2約1.0〜1.2百万tはエネルギー起源Scope1が最大要素で、発電・製造・資源系子会社に由来すると推定され、本社オフィス等の建築設備起因の排出は小さい可能性が高い。 | S-MARUBENI-E-004@Scope1内訳(support); S-MARUBENI-E-001@pp.61-62 設備の状況(support) | 排出の事業別内訳が非公開のため推定。事務所起因の実数は未確認。 |
| C-MARUBENI-E-042 | inference | FY2014-FY2024 | people_roles,connections | 丸紅グループの連結従業員は2015年3月期38,830人から2025年3月期51,834人へ約33%増加した一方、提出会社単体は4,379人から4,304人へ微減しており、人員増は主に連結子会社に偏る。 | S-MARUBENI-E-002@主要な経営指標等の推移（従業員数）(support); S-MARUBENI-E-001@主要な経営指標等の推移・従業員数(support) | M&A（連結範囲拡大）による増加が含まれる。 |
| C-TRG-E-013 | fact | FY2019〜FY2025 | energy | 丸紅グループのScope1は2022年3月期1,016,487→2023年3月期1,000,124→2024年3月期948,825→2025年3月期939,015→2026年3月期830,162t、Scope2（マーケット）は222,559→221,821→254,928→214,727→209,539tである。2030年アクションプラン対象（エネルギー起源）では2020年3月期基準のScope1 773,198t・Scope2 310,500tが2026年3月期725,755t・209,539tとなった。2025年3月期までは清算・売却方針決定済みの子会社を集計対象に含まない。 | S-MARUBENI-E-004@Scope1・2排出量表、アクションプラン対象表、注記(support) | Scope2のマーケット基準係数は2025年3月期から変更されている。 |
| C-TRG-E-014 | fact | FY2019〜FY2025 | energy | 丸紅のScope3カテゴリ15（持分法適用関連投資先のScope1・2×持分比率、清算・売却方針決定済み・再エネ・オフィス業務中心の事業を除く）のうち発電事業は2020年3月期22→2023年3月期19→2024年3月期23→2025年3月期21→2026年3月期20百万t-CO2eである。 | S-MARUBENI-E-004@Scope3表 カテゴリ15内訳と算定注記(support) | 百万t単位・整数表記。 |
| C-TRG-E-015 | inference | FY2019〜FY2025 | energy | 2019→2025年度に石炭火力ネット容量は約3GW→約1.4GW（−53%）だが、Cat15の発電事業排出は−9%（弾性約0.17）、アクションプラン対象Scope1は−6%にとどまり、Scope1+2の減少148ktの68%はScope2（−32%）による。石炭容量は主にScope1+2ではなくCat15側の変数であり、Scope1+2の減少の主因とは言えない。 | S-MARUBENI-E-004@アクションプラン対象表・Cat15内訳(support); S-MARUBENI-E-005@石炭火力ネット発電容量（C-MARUBENI-E-009）(support) | 容量は年度末値、排出は年間値。Cat15には石炭以外の火力も含む。Scope2低下は係数変更と再エネ調達の混合。RUN-TRG-E-02参照。 |
| C-TRG-E-022 | fact | FY2021〜FY2025 | energy | 丸紅（単体および連結子会社）のエネルギー消費量は2022年3月期17,515千GJから2026年3月期14,445千GJへ約18%減少したが、購入電力の再エネ比率は23%→20%と上昇していない。 | S-MARUBENI-E-004@エネルギー・電力消費量表(support) | 購入電力量は628→722百万kWhに増加しており、消費構成の変化（燃料→電力）を含む。 |
| C-TRG-E-023 | fact | FY2023〜FY2025 | connections | 丸紅の環境データでは「気候変動リスク回避のための研究開発費」（森林保全、GHG削減等）が2024年3月期11,204千円、2025年3月期9,655千円、2026年3月期6,952千円と開示され、設備・建築技術の研究開発費に当たる項目は見当たらない。 | S-MARUBENI-E-004@気候変動に関するコスト表(support) | 費用区分の定義は簡略で、子会社の技術開発費を含むかは不明。 |

## 数値（38）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-021 | share_price_first_available_monthly_close | 2000-01-31 | 447.0 | JPY | listed share (ticker 8002.T) | S-CORE-006@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-022 | share_price_latest_monthly_close | 2026-12-04 | 4781.0 | JPY | listed share (ticker 8002.T) | S-CORE-006@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-023 | share_price_max_drawdown_monthly | 2000-01-31→2001-11-30 | -0.8233 | ratio | listed share (ticker 8002.T) | S-CORE-006@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-024 | share_price_cagr_ex_dividend | 2000-01-31〜2026-12-04 | 0.0923 | ratio/yr | listed share (ticker 8002.T) | S-CORE-006@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-MARUBENI-E-001 | revenue | FY2024 (2024-04-01〜2025-03-31) | 7790168 | 百万円 | 連結 | S-MARUBENI-E-001@主要な経営指標等の推移 | IFRS、収益、名目 |
| M-MARUBENI-E-002 | net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 502965 | 百万円 | 連結 | S-MARUBENI-E-001@主要な経営指標等の推移 | IFRS、親会社の所有者に帰属する当期利益、名目 |
| M-MARUBENI-E-003 | employees_consolidated | 2025-03-31 | 51834 | 人 | 連結 | S-MARUBENI-E-001@【従業員の状況】（1） | 臨時7,310人は外数 |
| M-MARUBENI-E-004 | employees_consolidated | 2015-03-31 | 38830 | 人 | 連結 | S-MARUBENI-E-002@主要な経営指標等の推移 | IFRS列、旧セグメント体系 |
| M-MARUBENI-E-005 | employees_parent | 2025-03-31 | 4304 | 人 | 単体 | S-MARUBENI-E-001@【従業員の状況】（2） | 出向者除外等の注記あり |
| M-MARUBENI-E-006 | employees_parent | 2015-03-31 | 4379 | 人 | 単体 | S-MARUBENI-E-002@【従業員の状況】 | 同上 |
| M-MARUBENI-E-007 | employees_power_segment_consolidated | 2025-03-31 | 2024 | 人 | セグメント：電力 | S-MARUBENI-E-001@【従業員の状況】（1） | 新エネルギー開発推進部の人員を含む |
| M-MARUBENI-E-008 | employees_power_segment_parent | 2025-03-31 | 299 | 人 | セグメント：電力（単体） | S-MARUBENI-E-001@【従業員の状況】（2） | 同上 |
| M-MARUBENI-E-009 | average_age_parent | 2025-03-31 | 42.5 | 歳 | 単体 | S-MARUBENI-E-001@【従業員の状況】（2） | 原値 |
| M-MARUBENI-E-010 | average_tenure_parent | 2025-03-31 | 17.9 | 年 | 単体 | S-MARUBENI-E-001@【従業員の状況】（2） | 原値 |
| M-MARUBENI-E-011 | average_annual_salary_parent | 2025-03-31 | 17087.936 | 千円 | 単体 | S-MARUBENI-E-001@【従業員の状況】（2） | 賞与・基準外賃金含む、名目 |
| M-MARUBENI-E-012 | average_annual_salary_parent | 2015-03-31 | 13063.88 | 千円 | 単体 | S-MARUBENI-E-002@【従業員の状況】 | 名目 |
| M-MARUBENI-E-013 | scope1_emissions | FY2024 (2024-04-01〜2025-03-31) | 939015 | t-CO2e | 連結子会社を含むグループ | S-MARUBENI-E-004@GHG排出量表 | GWPはAR6（2025年3月期から）。清算・売却決定済み子会社除外 |
| M-MARUBENI-E-014 | scope2_market_based_emissions | FY2024 (2024-04-01〜2025-03-31) | 214727 | t-CO2e | 連結子会社を含むグループ | S-MARUBENI-E-004@GHG排出量表 | マーケット基準 |
| M-MARUBENI-E-015 | scope1_emissions | FY2025 (2025-04-01〜2026-03-31) | 830162 | t-CO2e | 連結子会社を含むグループ | S-MARUBENI-E-004@GHG排出量表（☆付） | ☆の意味未確認。速報の可能性 |
| M-MARUBENI-E-016 | energy_consumption | FY2024 (2024-04-01〜2025-03-31) | 15906 | 千GJ | 丸紅単体および連結子会社 | S-MARUBENI-E-004@エネルギー・電力消費量表 | 電力は3.6GJ/MWh換算、バイオマス除く。単位は千GJ |
| M-MARUBENI-E-017 | purchased_electricity | FY2024 (2024-04-01〜2025-03-31) | 704353 | MWh | 丸紅単体および連結子会社 | S-MARUBENI-E-004@エネルギー・電力消費量表 | 千kWhをMWhに換算（数値同一） |
| M-MARUBENI-E-018 | purchased_electricity_renewable_share | FY2024 (2024-04-01〜2025-03-31) | 22 | % | 丸紅単体および連結子会社 | S-MARUBENI-E-004@エネルギー・電力消費量表 | 原値 |
| M-MARUBENI-E-019 | scope3_category11_use_of_sold_products | FY2025 (2025-04-01〜2026-03-31) | 15000000 | t-CO2e | グループ | S-MARUBENI-E-005@Scope3合計表 | 百万t単位で四捨五入表記（15百万t） |
| M-MARUBENI-E-020 | equity_coal_power_capacity | 2026-03-31 | 1400 | MW | 持分ベース電源構成 | S-MARUBENI-E-005@電源構成注記 | 約1.4GW、概数 |
| M-MARUBENI-E-021 | equity_renewable_power_capacity | 2026-03-31 | 2600 | MW | 持分ベース電源構成 | S-MARUBENI-E-005@電源構成注記 | 約2.6GW、概数 |
| M-MARUBENI-E-022 | data_center_renewable_switch_co2_reduction_planned | 2022 (予定年間値) | 9800 | t-CO2e | 丸の内ダイレクトアクセス保有3DC | S-MARUBENI-E-008@本文 | 約9,800トン/年の予定値。証書ベース |
| M-TRG-E-007 | scope1_energy_co2_actionplan | FY2019 (2019-04〜2020-03, 基準年) | 773198 | t-CO2 | 2030年アクションプラン対象 | S-MARUBENI-E-004@アクションプラン対象Scope1・2表 | エネルギー起源CO2のみ |
| M-TRG-E-008 | scope1_energy_co2_actionplan | FY2025 (2025-04〜2026-03) | 725755 | t-CO2 | 2030年アクションプラン対象 | S-MARUBENI-E-004@アクションプラン対象Scope1・2表 | ☆保証 |
| M-TRG-E-009 | scope2_market_actionplan | FY2019 (2019-04〜2020-03, 基準年) | 310500 | t-CO2 | 2030年アクションプラン対象 | S-MARUBENI-E-004@アクションプラン対象Scope1・2表 | マーケット基準 |
| M-TRG-E-010 | scope1_total | FY2021 (2021-04〜2022-03) | 1016487 | t-CO2e | 連結子会社を含むグループ | S-MARUBENI-E-004@Scope1・2排出量表 | 清算・売却方針決定済み子会社を除く |
| M-TRG-E-011 | scope2_market | FY2025 (2025-04〜2026-03) | 209539 | t-CO2e | 連結子会社を含むグループ | S-MARUBENI-E-004@Scope1・2排出量表 | ☆保証 |
| M-TRG-E-012 | scope2_location | FY2025 (2025-04〜2026-03) | 273894 | t-CO2e | 連結子会社を含むグループ | S-MARUBENI-E-004@Scope1・2排出量表（参考） | IEA国別係数 |
| M-TRG-E-013 | scope3_cat15_power | FY2019 (2019-04〜2020-03, 基準年) | 22000000 | t-CO2e | 持分法適用関連投資先の発電事業×持分 | S-MARUBENI-E-004@Scope3表 カテゴリ15内訳 | 百万t整数表記 |
| M-TRG-E-014 | scope3_cat15_power | FY2025 (2025-04〜2026-03) | 20000000 | t-CO2e | 持分法適用関連投資先の発電事業×持分 | S-MARUBENI-E-004@Scope3表 カテゴリ15内訳 | 百万t整数表記 |
| M-TRG-E-015 | energy_consumption | FY2025 (2025-04〜2026-03) | 14445 | 千GJ | 丸紅単体および連結子会社 | S-MARUBENI-E-004@エネルギー・電力消費量表 | ☆保証 |
| M-TRG-E-026 | energy_consumption | FY2021 (2021-04〜2022-03) | 17515 | 千GJ | 丸紅単体および連結子会社 | S-MARUBENI-E-004@エネルギー・電力消費量表 | — |
| M-TRG-E-027 | purchased_electricity_renewable_share | FY2021 (2021-04〜2022-03) | 23 | % | 丸紅単体および連結子会社 | S-MARUBENI-E-004@エネルギー・電力消費量表 | — |
| M-TRG-E-028 | purchased_electricity_renewable_share | FY2025 (2025-04〜2026-03) | 20 | % | 丸紅単体および連結子会社 | S-MARUBENI-E-004@エネルギー・電力消費量表 | — |

## 仮説（全版・全状態 10）

- **H-MARUBENI-E-01** v1 状態=candidate 置換元=- 作成=MARUBENI-equipment-W1 企業=MARUBENI
  - 主張：丸紅における設備・環境工学上の価値は、建築設備の自社設計・運用ではなく、海外ユーティリティ（地域冷房等）や発電・データセンターへの出資・事業開発とエネルギー属性（再エネ・証書）調達を通じて実現され、技術判断は提携先・EPC・運営会社に所在する。
  - 予測：有報【研究開発活動】は今後の期でも『記載すべき事項なし』が続く; 新規ユーティリティ/DC案件の公表で技術担当役割が提携先として明記される; 設備系資格語・自社技術部門の公開が増えない ／ 反証条件：丸紅が地域冷房・DC案件で設計・運転保守を直接担う、または自社の設備系技術部門・研究所が公開された場合に棄却。
- **H-MARUBENI-E-02** v1 状態=candidate 置換元=- 作成=MARUBENI-equipment-W1 企業=MARUBENI
  - 主張：データセンター関連で丸紅が公表する価値指標は、冷却効率（PUE等）ではなく電力・再エネ調達量・環境価値（証書）であり、エネルギー属性の調達が物理的な省エネ・熱管理の代替指標として扱われる。
  - 予測：今後のDC案件公表でMW・再エネ比率・証書の記載はあるがPUE・冷却方式の記載は乏しい; 環境データの再エネ比率は証書調達で上昇し、エネルギー消費量（GJ）の低下とは連動しない ／ 反証条件：丸紅公表のDC案件でPUE・冷却方式・排熱利用の定量記載が複数確認された場合、またはエネルギー消費量が再エネ比率と同期して改善した場合に棄却。
- **H-MARUBENI-E-03** v1 状態=candidate 置換元=- 作成=MARUBENI-equipment-W1 企業=MARUBENI
  - 主張：丸紅グループのScope1・2の減少は、事務所・建物の設備効率改善よりも、石炭火力のネット容量削減や資産の入替・売却（ポートフォリオ変更）に主として駆動される。
  - 予測：石炭持分容量の減少年度にScope1排出量が低下する; 事務所のエネルギー消費原単位は排出変動を説明しない; 連結範囲変更年度に排出量が段差状に変化する ／ 反証条件：Scope1の減少が保持資産の原単位改善（省エネ・運転効率）で説明できると示された場合、または事務所起因の排出がScope1・2の大部分と判明した場合に棄却。
- **H-TRG-E-02** v2 状態=registered 置換元=H-MARUBENI-E-03 作成=XFER-equipment-TRG-W2 企業=MARUBENI
  - 主張：丸紅のScope1+2の変化は、(a) 連結子会社の入替と境界規則（清算・売却方針決定済み子会社の除外）によるScope1の変化と、(b) 購入電力の属性（再エネ調達とマーケット基準係数）によるScope2の変化で説明され、石炭火力ネット容量の削減はScope1+2ではなく主にScope3カテゴリ15側に現れる。Cat15の発電排出は容量削減に対して弾性が小さい（容量−53%に対しCat15−9%）。
  - 予測：今後の石炭持分容量の削減（例：2030年約1.3GW）はScope1を有意に動かさず、Cat15の発電排出を動かす; Scope1の年度間変化が5%を超える年度には、連結子会社の売却・清算方針決定または新規連結が開示される; Scope2の変化は購入電力量の変化より属性（再エネ比率・係数）の変化と強く対応する ／ 反証条件：Scope1の変化が連結範囲の変更なしに石炭容量の変化と同じ年度・同じ方向に動く、またはCat15の発電排出が容量削減に比例（弾性0.7以上）して減ると示される場合に棄却。
  - 改訂理由：形成に未使用の5か年表・アクションプラン表・Cat15内訳で検証した結果（V-TRG-E-006、RUN-TRG-E-02）、石炭容量の削減とScope1・2の減少の結びつきは確認できず、減少の68%はScope2で、石炭容量はCat15の変数だった。旧版の機構（石炭容量→Scope1・2）を修正した。
- **H-TRG-E-06** v2 状態=registered 置換元=H-MARUBENI-E-02 作成=XFER-equipment-TRG-W2 企業=MARUBENI
  - 主張：丸紅が公表するデータセンター関連の価値指標が電力・再エネ調達・環境価値に偏るのは、丸紅がDCの設備運転責任を持たず（再エネ供給計画・事業開発を担当）、冷却・PUEの判断が運転主体（Yondr、丸の内ダイレクトアクセスの運営者）にあるためである。運転主体の開示には冷却・PUE指標が現れる。
  - 予測：Yondr Groupまたは丸の内ダイレクトアクセスの自社開示（サステナビリティ報告、施設紹介）にはPUE・冷却方式が記載される; 丸紅が設備運転責任を持つDC案件が出た場合、その公表には冷却・PUE指標が含まれる; 丸紅単体・連結の再エネ比率と消費エネルギー量は同期しない（属性と物理量は別変数） ／ 反証条件：運転主体（Yondr、丸の内DA運営者）の開示にもPUE・冷却指標がない、または丸紅が運転責任を持つDCでも冷却・PUEが開示されない場合に棄却。
  - 改訂理由：検証（V-TRG-E-005）では、エネルギー消費量（−18%）と再エネ比率（23→20%）は同期せず旧版の第2予測の前半（再エネ比率の上昇）は外れた。同クラスタの運転主体子会社（さくらインターネット、SCSK）では冷却・PUEが開示されており、「証書が物理指標の代替として扱われる」という解釈より、運転責任の所在による説明の方が反例と整合する。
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

## 検証（11）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|
| V-TRG-E-004 | H-MARUBENI-E-01 | inconclusive | True | FY2023〜FY2025（環境データ） | XFER-equipment-TRG-W2 (opus/high) | 未使用の丸紅環境データ（気候変動に関するコスト）で本体の技術開発費の規模を確認し、技術判断の所在について同クラスタの役割分担の公表例（豊田通商・ユーラスの宗谷DC）を対照に用いた。丸紅自身の新規案件（2026年度以降）の役割記載は取得できなかった。 | 判定：登録（原文のまま）。丸紅の気候関連の研究開発費は年1千万円前後（森林保全・GHG削減等）で、設備技術の研究開発組織を示す費目はない。サウジ地域冷房の分担（冷却技術はUDEI）は形成データで、未使用の丸紅案件では検証できていない。反証条件（丸紅が設計・運転保守を直接担う案件）は見つからない。 |  |
| V-TRG-E-005 | H-MARUBENI-E-02 | mixed | True | FY2021〜FY2025（丸紅）、2011・2014（他社 | XFER-equipment-TRG-W2 (opus/high) | 予測2（再エネ比率は証書で上昇し、エネルギー消費量の低下と連動しない）を未使用の5か年表で判定。予測1の一般性を、同クラスタでDCの運転責任を持つ子会社（さくらインターネット、SCSK）の開示と比較（競合仮説：運転主体側が開示する役割分担）。 | 判定：改訂（H-TRG-E-06へ）。エネルギー消費量は17,515→14,445千GJ（−18%）、再エネ比率は23→20%で、両者は同期しない（反証条件は発動しない）が、「再エネ比率は証書調達で上昇する」という予測前半は外れた。同クラスタでDCを運転する子会社は冷却方式・PUEを開所前後に公表しており（石狩1.11、netXDC千葉第2の目標1.3）、「環境属性が物理指標の代替として扱われる」より「丸紅が運転主体でないため物理指標を持たない」という競合仮説の方が反例と整合する。 | K-TRG-E-005 |
| V-TRG-E-006 | H-MARUBENI-E-03 | contradicts | True | FY2019〜FY2025 | XFER-equipment-TRG-W2 (opus/high) | 未使用のアクションプラン対象表（2020年3月期基準）、5か年のScope1内訳、Cat15発電内訳を用い、石炭容量（約3→1.4GW）とScope1・Cat15・Scope2の変化率を比較（RUN-TRG-E-02）。競合仮説（燃料転換・稼働、オフィス再エネ化）を同時に点検。 | 判定：改訂（H-TRG-E-02へ）。予測1（石炭持分容量の減少年度にScope1が低下）は不成立：2019→2025年度で容量−53%に対しScope1エネルギー起源CO2は−6%、Cat15発電は−9%（弾性0.17）。Scope1+2の減少148ktの68%はScope2（−32%）。石炭容量は持分法のCat15側の変数で、Scope1・2の駆動因という機構は誤り。予測3（連結範囲変更年度の段差）は、2025年3月期まで清算・売却方針決定済み子会社を除外する境界規則があり整合しうるが、事象は特定できていない。 | K-TRG-E-002 |
| V-TRG-E-008 | H-TOYOTA_TSUSHO-E-02 | mixed | True | FY2024〜FY2025（5社横断） | XFER-equipment-TRG-W2 (opus/high) | 競合仮説「商社全体でScope3比は同程度で固有性なし」を、5社の同一基準比較（最新年度、ロケーション/マーケット両基準、RUN-TRG-E-01）で検定。目標境界（住友商事・丸紅）を確認し、取扱商品経由の意思決定経路が他社でも成り立つかを点検。 | 判定：改訂（H-TRG-E-07へ）。比は双日76、丸紅79、伊藤忠92、豊田通商128（マーケット基準151）で同じ桁、住友商事は大型火力の連結で約5倍（下限）。比の大きさは会計境界の産物で、豊田通商固有の構造を示さない（競合仮説を支持）。旧版の反証条件は「比が数倍〜数十倍」で、他社に移すと双日・丸紅で発動してしまい、機構の検定になっていない。住友商事・丸紅は目標からカテゴリ1・11を除外しており、取扱商品経由の意思決定経路はクラスタ共通ではない。豊田通商の低炭素材KPI（予測1）は未確認。 | K-TRG-E-008 |
| V-TRG-E-021 | H-MARUBENI-E-03 | supports | True | FY2019〜FY2024 | XFER-equipment-TRG-W2 (opus/high) | 転用（丸紅→住友商事）：Scope1+2の変化がポートフォリオ（資産の出入り）に駆動されるか。 | 住友商事のScope1+2は2019年度1.5→2024年度7.2百万tで、増加約6百万tはVan Phong火力（100%）の稼働開始という単一資産で説明され、50%譲渡後はCat15へ移る予定。2023年度の経営支配力基準適用で2,081→5,102千tの境界変更もあった。ポートフォリオ（と境界）駆動は強く支持されるが、丸紅版の「石炭容量」の機構ではなく「連結燃焼資産の出入り」の機構である。 |  |
| V-TRG-E-022 | H-MARUBENI-E-03 | mixed | True | FY2019〜FY2025 | XFER-equipment-TRG-W2 (opus/high) | 転用（丸紅→双日）：排出の段差と資産売却の対応。 | 双日の最大段差（2022→2023年度−173kt）は米国ガス火力売却の年度と一致するが、同一年度値の改訂は算定定義に起因した。入替駆動は段差について部分的に成立。 |  |
| V-TRG-E-023 | H-MARUBENI-E-03 | inconclusive | True | FY2021〜FY2025 | XFER-equipment-TRG-W2 (opus/high) | 転用（丸紅→伊藤忠）：伊藤忠のScope1+2の変化（2024→2025年度1,726→1,861千t）の駆動因。 | 伊藤忠の増加135ktは海外グループ会社（587→726千t）が主で、海外電力使用量の増加（C-ITOCHU-E-037）と同方向だが、新規連結・資産事象は特定できていない。2025年度は一部子会社で推計値を使用している。 |  |
| V-TRG-E-026 | H-TOYOTA_TSUSHO-E-03 | supports | False | 2022〜2024 | XFER-equipment-TRG-W2 (opus/high) | 転用（豊田通商→丸紅）：DC案件の公表変数が電力中心か。 | 丸紅のDC関連公表（丸の内DA 2022、Yondr 2024）は再エネ電力・証書が主題で、冷却・PUEの記載はない。転用は支持されるが、丸紅は両案件で運転主体ではない。 |  |
| V-XE-018 | H-TRG-E-09 | supports | True | 2015〜2025 | XFER-equipment-CROSS-W4 (opus/high) | 運転責任＝性能指標の開示所在を、J-STAGE所属（本体と運転法人）で別媒体検定し、不動産・電力に転用 | 総合商社5社本体の空調研究は0〜1件（有報以外の媒体でも本体に技術成果なし）。不動産では運転法人の丸の内熱供給12件に対し三菱地所本体は最大5件、電力では熱源の保有・運転を担うKenes等の事業実装層と本体研究層が併存。運転責任を持つ法人に性能の記録が現れるという型は不動産・電力でも整合。 |  |
| V-XE-019 | H-TRG-E-10 | mixed | True | FY2019〜FY2025 | XFER-equipment-CROSS-W4 (opus/high) | ΔE≒資産イベント＋定義変更＋運用効率 を不動産・専門商社に転用（RUN-XE-03） | 三菱地所のFY2025のScope2−79%は資産イベント・定義変更ではなく電力調達属性（再エネ証書・契約）の切替で生じ、丸紅でもScope2減少の68%が属性要因。分解式には「調達属性項」が別に必要で、それを欠くと前2項が支配的とはいえない。兼松は数%規模の変動で3項いずれとも識別困難。 | K-XE-010 |
| V-XE-020 | H-TRG-E-11 | supports | True | FY2023〜FY2025 | XFER-equipment-CROSS-W4 (opus/high) | 建物設備排出の境界外化を不動産・総合建設・通信工事に転用 | 三菱地所FY2025はカテゴリ11 405,802t がScope1+2 124,635t の3.3倍、鹿島カテゴリ11 8.3百万t がScope1+2 0.43百万t の約19倍、エクシオはScope3の72%がカテゴリ11、関電工単体はScope3が97%。建物の空調・設備の運用排出が自社Scope1+2の外（カテゴリ11/13/14）に置かれる構造は建物に関わる全クラスタで成立。 |  |

## 転用（8）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|
| X-TRS-E-010 | H-TRS-E-009 | MISI | MARUBENI | proposed |  | 同上（もう一方の50%株主）。両親会社の方針差がMISIの目標型にどう反映されるか。 |
| X-TRG-E-004 | H-MARUBENI-E-03 | MARUBENI | SUMITOMO_CORP | supported | V-TRG-E-021 | ポートフォリオ駆動は単一資産（Van Phong）で強く成立。ただし機構は「連結燃焼資産の出入り」であり、丸紅版の石炭容量機構ではない（H-TRG-E-02・H-TRG-E-10へ）。 |
| X-TRG-E-005 | H-MARUBENI-E-03 | MARUBENI | SOJITZ | partially_supported | V-TRG-E-022 | 段差は売却年度と一致、改訂は定義変更。 |
| X-TRG-E-006 | H-MARUBENI-E-03 | MARUBENI | ITOCHU | testing | V-TRG-E-023 | 2025年度の増加は海外グループ会社が主だが事象未特定。次年度の関係会社異動で判定。 |
| X-TRG-E-009 | H-TOYOTA_TSUSHO-E-03 | TOYOTA_TSUSHO | MARUBENI | supported | V-TRG-E-026 | 丸紅は運転主体でなく、公表は電力中心。転用元と同じ条件（開発・電力供給側の役割）で成立。独立証拠ではない。 |
| X-XE-018 | H-TRG-E-09 | TRG | RED・PWR | supported | V-XE-018 | 運転法人に性能記録、本体には資本・調達指標。 |
| X-XE-019 | H-TRG-E-10 | TRG | RED（三菱地所）・TRS（兼松） | partially_supported | V-XE-019 | 調達属性項の追加が必要。 |
| X-XE-020 | H-TRG-E-11 | TRG | RED・GCN・EIC | supported | V-XE-020 | 建物設備の運用排出は全クラスタでScope3側に置かれる。 |

## 反例（4）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-TRG-E-002 | H-MARUBENI-E-03 | MARUBENI（環境データ5か年表・Cat15内訳 S-MARUBENI-E-004） | MARUBENI | returned | MARUBENI-equipment-validation | 石炭ネット容量が2019→2025年度で−53%でもScope1エネルギー起源CO2は−6%、Cat15発電は−9%で、Scope1+2減少の68%はScope2。石炭容量はScope1+2の駆動因ではない。 |
| K-TRG-E-004 | H-SOJITZ-E-03 | SOJITZ（さくらインターネット石狩DC、2011） | SOJITZ,TOYOTA_TSUSHO,MARUBENI | returned | SOJITZ-equipment-validation,TOYOTA_TSUSHO-equipment-validation,MARUBENI-equipment-validation | 双日が親会社だった施設運営子会社が、外気冷房・PUE1.11を開所時の事業価値の中心として公表。双日の施設事業で性能指標が開示されないという一般化、および豊田通商・丸紅のDC仮説（熱環境は電力に従属・稼働後まで出ない）に対する反例。 |
| K-TRG-E-005 | H-TOYOTA_TSUSHO-E-03 | SUMITOMO_CORP（SCSK netXDC千葉第2、2014） | TOYOTA_TSUSHO,MARUBENI | returned | TOYOTA_TSUSHO-equipment-validation,MARUBENI-equipment-validation | 総合商社の連結子会社が開設前に外気冷却・PUE目標1.3を公表。「熱環境の公表は稼働段階以降」「DC価値は電力・環境属性で代替される」の一般性に反する。 |
| K-XE-010 | H-TRG-E-10 | 三菱地所FY2019〜2025のScope1・2（RED）、丸紅のScope2（既存C-TRG-E-015） | SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU | returned | SOJITZ-equipment-validation,MARUBENI-equipment-validation,TOYOTA_TSUSHO-equipment-validation,SUMITOMO_CORP-equipment-validation,ITOCHU-equipment-validation | Scope1+2の大きな段差（三菱地所FY2025のScope2−79%）が資産イベント・定義変更なしに電力調達属性の切替で生じる。分解式に調達属性項を追加しない限り「前2項が支配的」は成立しない。 |
