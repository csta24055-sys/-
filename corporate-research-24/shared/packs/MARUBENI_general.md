# 証拠パック｜MARUBENI｜general（正本台帳からの自動生成・引用は各レコードIDで行う）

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
 "single_source_fields": [
  "corporate_number (MARUBENI-general-W1B)"
 ],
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

## 資料（19）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-006 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 8002.T (Marubeni Corporation) | https://query1.finance.yahoo.com/v8/finance/chart/8002.T?range=max&interval=1mo&events=div,split |
| S-MARUBENI-G-001 | securities_report | 丸紅株式会社 / EDINET | 2026-06-12 | FY2025 (2025-04〜2026-03) | partial |  | 丸紅株式会社 有価証券報告書 第102期（2025年度） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YAY4.pdf |
| S-MARUBENI-G-002 | securities_report | 丸紅株式会社 / EDINET | 2015-06-19 | FY2014 (2014-04〜2015-03) | partial | S-MARUBENI-E-002 | 丸紅株式会社 有価証券報告書 第91期（平成26年度） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S1004YP4.pdf |
| S-MARUBENI-G-003 | corporate_history | CiNii Research（国立情報学研究所） | 2026-12-06 | 1858〜2008（社史の対象期） | metadata_only |  | CiNii Research 検索「丸紅 社史」書誌記録（丸紅社史1974、丸紅本史1984、丸紅通史2008 ほか） | https://cir.nii.ac.jp/opensearch/all?q=%E4%B8%B8%E7%B4%85%20%E7%A4%BE%E5%8F%B2&format=json&count=16 |
| S-MARUBENI-G-004 | diet_record | 国立国会図書館 国会会議録検索システム | 2000-11-20 | 1976年ロッキード事件への言及 | partial |  | 第150回国会 参議院 政治倫理の確立及び選挙制度に関する特別委員会 2000年11月20日 林紀子発言（ロッキード事件・丸紅への言及） | https://kokkai.ndl.go.jp/txt/115014578X01020001120/179 |
| S-MARUBENI-G-005 | diet_record | 国立国会図書館 国会会議録検索システム | 2006-04-21 | 1970年代ロッキード事件丸紅ルート裁判への言及 | partial |  | 衆議院 外務委員会 2006年4月21日 谷本龍哉発言（ロッキード事件丸紅ルート裁判への言及） | https://kokkai.ndl.go.jp/txt/116403968X01120060421/29 |
| S-MARUBENI-G-006 | government | U.S. Department of Justice | 2014-05-15 | 2014（FCPA事件、インドネシア・タラハン発電事業） | metadata_only |  | U.S. Department of Justice, Marubeni Corporation Sentenced for Foreign Bribery V | https://www.justice.gov/opa/pr/marubeni-corporation-sentenced-foreign-bribery-violations |
| S-MARUBENI-G2-001 | securities_report | 丸紅株式会社 / EDINET | 2016-06-24 | FY2015 (2015-04-01〜2016-03-31) | partial |  | 丸紅株式会社 有価証券報告書 第92期（平成27年度） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S1007V9S.pdf |
| S-MARUBENI-G2-002 | securities_report | 丸紅株式会社（EDINET提出書類の第三者ミラー: 株主プロ） | 2006-06-23 | FY2005 (2005-04-01〜2006-03-31) | partial |  | 丸紅株式会社 有価証券報告書 第82期（平成17年度）（EDINET提出書類 2006/06/23、第三者サイトkabupro.jpがPDFを配信） | http://www.kabupro.jp/edp/20060623/0060DGMT.pdf |
| S-MARUBENI-G2-003 | government | 国税庁 | 2021-06-04 | 最終更新 令和3年6月4日（2026-12-07 2:45時点表示） | full |  | 国税庁法人番号公表サイト 丸紅株式会社の情報（法人番号9010001008776） | https://www.houjin-bangou.nta.go.jp/henkorireki-johoto.html?selHouzinNo=9010001008776 |
| S-MARUBENI-G2-004 | government | 経済産業省 gBizINFO（国税庁・特許庁・EDINET等の集約） | 2026-12-06 | データ更新日 法人番号2025-12-05／EDINET 2026-06-13／ | partial |  | Gビズインフォ 丸紅株式会社（法人番号9010001008776）基本情報・特許・認定 | https://info.gbiz.go.jp/hojin/ichiran?hojinBango=9010001008776 |
| S-MARUBENI-G2-005 | diet_record | 国立国会図書館 国会会議録検索システム | 2014-05-22 | 2014（丸紅FCPA事件に伴う新規ODA排除措置） | partial |  | 第186回国会 参議院 外交防衛委員会 2014年5月22日 牧野たかお大臣政務官答弁（丸紅・JICA・外務省のODA排除措置） | https://kokkai.ndl.go.jp/txt/118613950X01720140522/175 |
| S-MARUBENI-G2-006 | recruitment | 丸紅株式会社 | 2026-12-06 | 2027年度入社新卒採用 | full |  | 丸紅 新卒・キャリア採用 オープン採用情報（2027年度入社） | https://www.marubeni-recruit.com/new-graduate/open |
| S-MARUBENI-G2-007 | recruitment | 丸紅株式会社 | 2026-12-06 | 2027年度入社新卒採用 | full |  | 丸紅 新卒・キャリア採用 Career Vision採用情報（2027年度入社） | https://www.marubeni-recruit.com/new-graduate/career-vision |
| S-MARUBENI-G2-008 | recruitment | 丸紅株式会社 | 2026-12-06 | 2026年12月時点掲載 | partial |  | 丸紅 採用FAQ（新卒・キャリア共通／新卒採用） | https://www.marubeni-recruit.com/recruit-info/faq |
| S-MARUBENI-G2-009 | company_web | 丸紅株式会社 | 2026-12-06 | FY2025（2026年3月期）中心 | full |  | 丸紅 人財マネジメント（GC2027グループ人財戦略・人財開発・健康経営） | https://www.marubeni-recruit.com/culture/hr-management |
| S-MARUBENI-G2-010 | recruitment | 丸紅株式会社 | 2026-12-06 | 2025年3月時点ほか（項目別に注記） | full |  | 丸紅 数字で知る丸紅（社員・働き方・事業の数値） | https://www.marubeni-recruit.com/company/data |
| S-MARUBENI-G2-011 | government | U.S. Department of Justice | 2014-05-15 | 2014 | not_retrieved | S-MARUBENI-G-006 | U.S. Department of Justice, Marubeni Corporation Sentenced for Foreign Bribery V | https://www.justice.gov/opa/pr/marubeni-corporation-sentenced-foreign-bribery-violations |
| S-TRG-G-001 | statutory_filing | 丸紅株式会社（EDINET提出） | 2021-06 | FY2020（2017年3月期〜2021年3月期の5年推移を含む） | partial |  | 丸紅株式会社 有価証券報告書 第97期（2020年4月1日〜2021年3月31日） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100LO78.pdf |

## 査読記録の範囲と限界（19）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-MARUBENI-G-001 | S-MARUBENI-G-001 | partial | 248頁中、財務諸表注記・内部統制・報酬詳細・サステナビリティ個別章の大半は未読。画像（グラフ）内の数値は抽出不能。文書内に指示的文言は認めず。 |
| R-MARUBENI-G-002 | S-MARUBENI-G-002 | partial | 159頁中、財務諸表注記・リスク・ガバナンス詳細は未読。 |
| R-MARUBENI-G-003 | S-MARUBENI-G-003 | metadata | 社史本文は未読のため、創業期〜高度成長期の叙述は有報沿革の範囲に限られる。 |
| R-MARUBENI-G-004 | S-MARUBENI-G-004 | excerpt | 議員の質問発言であり事実認定の一次資料ではない。前後の答弁は未読。丸紅側の見解を示さない。 |
| R-MARUBENI-G-005 | S-MARUBENI-G-005 | excerpt | 議員の記憶に基づく言及で、法的評価の一次資料ではない。 |
| R-MARUBENI-G-006 | S-MARUBENI-G-006 | metadata | ページ本体の取得を試み（curl）たが本文を抽出できなかった。本文は未読。数値・日付は検索要約に基づく暫定情報。 |
| R-TRG-G-001 | S-TRG-G-001 | partial | 全頁精読ではない。セグメント別一過性損益の年次系列は未取得。 |
| R-MARUBENI-G2-001 | S-MARUBENI-G2-001 | partial | 152頁中、財務諸表・注記・コーポレートガバナンス詳細・リスク本文の大半は未読。図表の画像内数値は抽出不能。文書内に指示的文言は認めず。役員個人の詳細略歴は一部のみ。 |
| R-MARUBENI-G2-002 | S-MARUBENI-G2-002 | partial | EDINET本体の同一DOCID入手は不能（404、EDINETは約10年超を保持しない）。第三者ミラー（kabupro.jp）配信のPDFであり、配信元による加工の有無は未検証。156頁中、財務諸表・注記・リスク本文詳細は未読。ページ番号は文書内表記に基づく概算。 |
| R-MARUBENI-G2-003 | S-MARUBENI-G2-003 | full | 法人種別・設立日等は同ページに無く未確認。 |
| R-MARUBENI-G2-004 | S-MARUBENI-G2-004 | partial | 二次集約サイト。特許の内容（分野・出願人名義の範囲・連結子会社分）は未確認。個別特許公報は未取得。 |
| R-MARUBENI-G2-005 | S-MARUBENI-G2-005 | excerpt | 政府側の答弁であり、司法省文書の直接確認ではない。質問部分・前後の議事は未読。丸紅側の見解は含まない。 |
| R-MARUBENI-G2-006 | S-MARUBENI-G2-006 | full | 『教育制度』の詳細（OJT/OffJT内訳）は折りたたみ・別ページで本文未取得。職種別配属先は非公表。 |
| R-MARUBENI-G2-007 | S-MARUBENI-G2-007 | partial | 募集ポジション一覧は動的表示で本文未取得。 |
| R-MARUBENI-G2-008 | S-MARUBENI-G2-008 | partial | 新卒採用Q5以降は未読。 |
| R-MARUBENI-G2-009 | S-MARUBENI-G2-009 | full | 会社自身の発信であり自己評価色が強い。スコア算定の詳細は外部委託（リンクアンドモチベーション）で未確認。 |
| R-MARUBENI-G2-010 | S-MARUBENI-G2-010 | full | 算定範囲（単体／グループ）が項目ごとに不明瞭。会社広報であり有報と範囲が異なる可能性。 |
| R-MARUBENI-G2-011 | S-MARUBENI-G2-011 | metadata | 本文未読。数値・日付は本資料からは主張に使っていない（国会会議録S-MARUBENI-G2-005を代替の独立記録として使用）。 |
| R-MARUBENI-G2-012 | S-MARUBENI-G-001 | partial | 248頁中の追加読了は上記箇所のみ。財務諸表注記25（偶発負債）は未読。 |

## 主張（83）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-MARUBENI-G-001 | fact | 1858〜1949 | history | 丸紅の前身は1858年（安政5年）の創業に始まり、株式会社丸紅商店、三興、大建産業を経て、過度経済力集中排除法の適用を受けた大建産業の商事部門を継承する第二会社として1949年12月1日に設立された（本店・大阪市、資本金150百万円）。 | S-MARUBENI-G-001@【沿革】p.4(support); S-MARUBENI-G-002@【沿革】p.5(support) | 有報の要約的記述。創業期の詳細は社史本文（未読）が必要。 |
| C-MARUBENI-G-002 | fact | 1955〜1973 | history | 1955年に髙島屋飯田を合併し丸紅飯田へ商号変更、1966年に東通を合併、1972年に丸紅へ商号変更、1973年に南洋物産を合併した。 | S-MARUBENI-G-001@【沿革】p.4(support) | 合併の背景・条件は有報沿革に記載なし。 |
| C-MARUBENI-G-003 | fact | 2001-10 | history,business | 2001年10月に伊藤忠商事と共同して設立した伊藤忠丸紅鉄鋼へ鉄鋼製品に関する営業を新設分割で承継させた。 | S-MARUBENI-G-001@【沿革】p.4(support) | 分割の経緯・対価は未確認。 |
| C-MARUBENI-G-004 | fact | 2026-03-31 | business,history | FY2025有報の関係会社一覧で伊藤忠丸紅鉄鋼（東京都中央区、鉄鋼製品等の輸出入・販売・加工）は丸紅の議決権所有割合50.00%であり、金属セグメントの関連会社等として記載されている。 | S-MARUBENI-G-001@【関係会社の状況】／【事業の内容】金属セグメント(support) | 連結・持分法のどちらで扱われるかは本節の記載のみでは断定せず、関連会社等の欄に記載されている事実に限る。 |
| C-MARUBENI-G-005 | fact | FY2025 | business | FY2025末の連結対象会社は連結子会社324社・関連会社等153社の計477社で、事業はライフスタイル、食料・アグリ、金属、エネルギー・化学品、電力・インフラサービス、金融・リース・不動産、エアロスペース・モビリティ、情報ソリューション、次世代事業開発、次世代コーポレートディベロップメントの10セグメントで構成される。 | S-MARUBENI-G-001@【事業の内容】pp.5-7(support) | FY2025よりセグメントを再編しており、過年度と単純比較できない。 |
| C-MARUBENI-G-006 | fact | FY2014 | business | FY2014有報では連結子会社303社・関連会社等149社で、事業は9つの商品別セグメントと海外支店・現地法人で構成されていた。 | S-MARUBENI-G-002@【事業の内容】(support) | セグメント定義が現在と異なる。 |
| C-MARUBENI-G-007 | fact | 2025-04〜2026-04 | governance,business | 2025年4月に営業本部16を10の営業部門に再編し、各営業部門に成長投資マネジメント室を設置した。2026年4月には社長直轄のバリュークリエーションオフィスを設立し、グループ会社管理機能を集約した。 | S-MARUBENI-G-001@【従業員の状況等】(1)人材戦略 pp.135-136(support) | 設置の実効性・人員規模は未確認。 |
| C-MARUBENI-G-008 | fact | FY2025〜FY2027 | finance,business | 中期経営戦略GC2027（2025〜2027年度）は、連結純利益6,200億円以上（2027年度、CAGR約10%）、基礎営業CF3か年累計2兆円、総還元性向40%程度（累進配当）、ROE15%を定量目標とし、成長ドライバーとして既存事業の磨き込み・拡張、成長への資本配分、Global crossvalue platformを掲げる。 | S-MARUBENI-G-001@【経営方針、経営環境及び対処すべき課題等】pp.19-21(support) | 目標であり達成実績ではない。 |
| C-MARUBENI-G-009 | fact | 2026-02 | market,finance | 有報は、GC2027で掲げた時価総額目標10兆円を2026年2月に達成したと記載し、時価総額で世界100位圏内を長期的に目指すとしている。 | S-MARUBENI-G-001@【経営方針…】p.19(support) | 時価総額の算定基準日・値は有報中に具体数値の記載を確認していない。 |
| C-MARUBENI-G-010 | fact | FY2025 | finance | FY2025の資本配分は、基礎営業CF5,751億円、投資回収等の収入を合わせた収入合計8,662億円、新規投資・CAPEX等の支出4,092億円、配当・自己株式取得2,353億円で、株主還元後フリーCF（営業資金増減等を除く）は2,218億円の収入であった。 | S-MARUBENI-G-001@【経営者による分析】pp.49-51(support) | 「基礎営業CF」は会社独自の定義指標。 |
| C-MARUBENI-G-011 | fact | FY2021〜FY2026見通し | finance,market | FY2025の年間配当は1株107.5円、自己株式取得は550億円（資本配分ベース）、2026年度見通しは配当115円・自己株式取得450億円である。単体の配当性向は46.4%（FY2025）で、FY2021の257.4%から低下した。 | S-MARUBENI-G-001@【経営方針】p.21／【主要な経営指標】p.3(support) | FY2021の単体配当性向は単体純利益が小さい年の値で、連結基準ではない。 |
| C-MARUBENI-G-012 | fact | FY2025 | finance,business | FY2025の親会社の所有者に帰属する当期利益は5,439億円（前年5,030億円）で、セグメント別には金融・リース・不動産1,620億円（前年591億円。国内不動産事業統合に伴う評価益、北米貨車リース事業の売却益を含む）、金属1,343億円、食料・アグリ815億円、電力・インフラサービス536億円、エアロスペース・モビリティ478億円、ライフスタイル259億円、エネルギー・化学品232億円、次世代事業開発196億円、情報ソリューション54億円。 | S-MARUBENI-G-001@【経営者による分析】セグメント別業績表 p.45付近(support) | セグメント別の一過性要因の総額は表からは分離できない。 |
| C-MARUBENI-G-013 | fact | FY2025 | finance,business | FY2025のエネルギー・化学品の当期利益は232億円で前年862億円から630億円減少し、有報は石油・ガス開発事業の有形固定資産の減損、石油化学品取引の減益等を挙げている。 | S-MARUBENI-G-001@【経営者による分析】セグメント別業績表(support) | 減損額の個別開示は表中に限られる。 |
| C-MARUBENI-G-014 | fact | FY2014 | finance,history | FY2014の親会社の所有者に帰属する当期利益は1,056億円で前年比1,053億円（49.9%）減益となり、有報は固定資産の減損損失を主因とした一過性の損失を理由に挙げている。 | S-MARUBENI-G-002@【業績等の概要】(support) | 減損の内訳総額は未集計。 |
| C-MARUBENI-G-015 | fact | FY2014 | history,finance,business | FY2014の食料セグメント当期利益は111億円で前年183億円から減益となり、有報はGavilonにおけるのれん減損損失の計上と事業計画の見直しを理由に挙げている。 | S-MARUBENI-G-002@【業績等の概要】食料(support) | Gavilon取得の金額・時期は本文確認の範囲外（未確認）。 |
| C-MARUBENI-G-016 | fact | FY2014 | finance,business | FY2014の設備投資等の概要に記載された主な増加は、Marubeni Oil & Gas (USA)による米国メキシコ湾の原油・ガス権益、およびMarubeni North Seaによる英国領北海の原油・ガス資源への追加投資であった。 | S-MARUBENI-G-002@【設備投資等の概要】(support) | 金額は抽出で一部欠落したため記録しない。 |
| C-MARUBENI-G-017 | fact | 2026-03-31 | employment,business | FY2025末の連結従業員数は52,658人（臨時7,171人）で、ライフスタイル16,231人、食料・アグリ15,636人、エアロスペース・モビリティ6,897人、情報ソリューション3,472人、電力・インフラサービス2,372人、エネルギー・化学品1,867人、金属528人、金融・リース・不動産404人である。 | S-MARUBENI-G-001@【従業員の状況】① 連結会社の状況 p.138(support) | 連結人員は子会社の現地従業員を含み、本体社員像とは異なる。 |
| C-MARUBENI-G-018 | fact | 2015-03-31 | employment | FY2014末の連結従業員数は38,830人（臨時9,095人）、提出会社は4,379人（平均41.5歳、平均勤続16.7年、平均年間給与13,063,880円）であった。 | S-MARUBENI-G-002@【従業員の状況】(support) | 年間給与は賞与・基準外賃金を含む。 |
| C-MARUBENI-G-019 | fact | 2026-03-31 | employment,mid,senior | FY2025末の提出会社従業員数は4,225人、平均年齢42.5歳、平均勤続年数17.8年、平均年間給与17,843,699円（前年度比+4.4%）である。他社への出向者1,349人を除く人員は3,279人で、海外現地社員306人と他社からの出向者97人を含む。 | S-MARUBENI-G-001@【従業員の状況】② 提出会社の状況 p.139(support) | 出向者の出向先・職務内容は本節にない。 |
| C-MARUBENI-G-020 | fact | 2026-03-31 | employment,governance | FY2025末の提出会社従業員4,225人のセグメント別内訳は、電力・インフラサービス497人、食料・アグリ441人、エネルギー・化学品439人、ライフスタイル334人、金融・リース・不動産283人、エアロスペース・モビリティ277人、金属276人、次世代事業開発162人、情報ソリューション160人、次世代コーポレートディベロップメント16人、本部・管理等1,340人である。 | S-MARUBENI-G-001@【従業員の状況】② p.139(support) | 出向者の所属集計方法は注記に依存。 |
| C-MARUBENI-G-021 | fact | FY2025 | employment,culture | FY2025の提出会社の人的資本指標は、女性管理職比率10.4%（目標15%以上、2031年3月期まで）、自己都合離職率1.3%、女性正社員比率31.0%、新卒採用の女性比率42.3%、エンゲージメントサーベイスコア63.1、会社法上の役員に占める女性比率31.3%である。 | S-MARUBENI-G-001@【サステナビリティ】④指標及び目標 p.34(support) | 離職率は自己都合のみで会社都合・出向・転籍を含まない可能性がある。 |
| C-MARUBENI-G-022 | fact | 2024-07〜 | employment,young,mid | 2024年7月から総合職と一般職の職掌区分を廃止し、ミッションレーティング（期待役割と目標の大きさに応じた時価的処遇）を非管理職を含む全社員へ拡大した。 | S-MARUBENI-G-001@【サステナビリティ】(b)「活きる」施策 p.29(support) | 制度運用の実態・処遇分布は未確認。 |
| C-MARUBENI-G-023 | fact | 2026-04 | young,employment,business | 事業会社等へ出向している入社10年以内の社員数は2026年4月時点で前年比+24%と記載され、若手世代を中心に事業現場・事業会社への配置を推進している。 | S-MARUBENI-G-001@【従業員の状況等】(1)(a) p.135(support) | 絶対数は未開示。 |
| C-MARUBENI-G-024 | fact | 2021〜2026-03 | employment,culture,market | 従業員持株会加入率は2021年度の50.1%から2026年3月現在97.0%に上昇し、業績連動の特別奨励金制度を継続している。 | S-MARUBENI-G-001@【従業員の状況等】(1)(c) p.136(support) | 提出会社ベースかグループ全体かは本文の対象範囲注記に従う。 |
| C-MARUBENI-G-025 | fact | FY2025〜2026-04 | governance,employment | 人財戦略の重要議題は、社長・CHRO・CAO・CSO（2026年4月以降はCDIOを加える）を主要メンバーとするタレントマネジメントコミッティまたは経営会議で審議される。 | S-MARUBENI-G-001@【従業員の状況等】(1)(d) p.136(support) | 会議体の開催頻度は未確認。 |
| C-MARUBENI-G-026 | fact | 2015-06〜2026-06 | governance | 2026年6月12日現在の役員は15名（男性10名・女性5名、女性比率33.3%）で、FY2014の17名（男性16名・女性1名、5.88%）から女性比率が上昇した。 | S-MARUBENI-G-001@【役員の状況】p.95(support); S-MARUBENI-G-002@【役員の状況】(support) | 役員の定義は取締役・監査役の範囲で、執行役員は含まない。 |
| C-MARUBENI-G-027 | fact | 2008〜2025 | leaders | 社長の就任は、朝田照男（2008年4月）、國分文也（2013年4月）、柿木真澄（2019年4月）、大本晶之（2025年4月）の順で、いずれも有報の役員略歴から確認できる。 | S-MARUBENI-G-001@【役員の状況】p.95(support); S-MARUBENI-G-002@【役員の状況】(support) | 2008年4月は朝田氏略歴「平成20年4月 取締役社長」による。2008年以前の社長は未調査。 |
| C-MARUBENI-G-028 | fact | 2008〜2025 | leaders,governance | 歴代社長の公開略歴の主な出身部門は、朝田氏が金融・物流部門長補佐から財務・経理担当役員、國分氏が中国副総代表を経て社長補佐CIO・エネルギー第二部門管掌、柿木氏が電力・インフラ部門長から北中米統括、電力・プラントグループCEO、大本氏が次世代事業開発本部長・CDIOである。 | S-MARUBENI-G-001@【役員の状況】p.95(support); S-MARUBENI-G-002@【役員の状況】(support) | 略歴は公式役員表の要約で、実際の判断・権限分担の証拠ではない。 |
| C-MARUBENI-G-029 | fact | 1992〜2025 | leaders | 現社長の大本晶之氏は1992年入社、2006年にマッキンゼー・アンド・カンパニーへ移り2007年10月に当社へ再入社した経歴を有し、2020年に次世代事業開発本部長、2022年にCDIO、2025年4月に社長に就任した。 | S-MARUBENI-G-001@【役員の状況】p.95(support) | 公開略歴のみ。 |
| C-MARUBENI-G-030 | fact | FY2025 | governance,finance | FY2025有報で、重要な事業・投資等の個別案件は職務権限規程・稟議規程に基づき投融資委員会で審議され、経営会議・取締役会へ上程される構造が記載されている。役員報酬の短期インセンティブは連結純利益と基礎営業CFを評価指標とし、純利益の業績レンジは1,700〜8,500億円とされる。 | S-MARUBENI-G-001@【コーポレート・ガバナンスの状況】／【役員報酬】(support) | 報酬額の分布・投融資委の構成員は未読。 |
| C-MARUBENI-G-031 | fact | 2026-03-31 | market | FY2025末の大株主上位は、日本マスタートラスト信託銀行（信託口）14.56%、ステート ストリート バンク アンド トラスト カンパニー505104が9.83%、日本カストディ銀行（信託口）6.35%、チェース マンハッタン バンク ロンドン2.78%、明治安田生命2.30%である。 | S-MARUBENI-G-001@【大株主の状況】(support) | 信託口の背後の実質株主は本表から判別できない。 |
| C-MARUBENI-G-032 | fact | 2015-03-31 | market | FY2014末の大株主上位は、日本トラスティ・サービス信託銀行4.32%、日本マスタートラスト信託銀行3.83%、損害保険ジャパン日本興亜2.42%、明治安田生命2.41%であり、上位に事業会社の持株は含まれていない。 | S-MARUBENI-G-002@【大株主の状況】(support) | 上位5位以下は未読。 |
| C-MARUBENI-G-033 | fact | FY2021〜FY2025 | market | FY2025の連結PER（会社算定）は17.00倍で、前年7.86倍、FY2021 5.87倍から上昇した。単体の最高株価は6,328円、最低株価は1,878円（FY2025）である。 | S-MARUBENI-G-001@【主要な経営指標等の推移】pp.2-3(support) | PERは期末株価ベース。 |
| C-MARUBENI-G-034 | fact | 2011〜2026 | finance | 親会社所有者帰属持分比率は、IFRS移行日（2011年4月）16.29%、FY2014 19.79%、FY2025 41.43%と上昇し、親会社の所有者に帰属する持分合計はFY2014 1.52兆円からFY2025 4.36兆円へ拡大した。 | S-MARUBENI-G-001@【主要な経営指標】p.2(support); S-MARUBENI-G-002@【主要な経営指標】p.2(support) | 移行日・会計基準はIFRSで統一。 |
| C-MARUBENI-G-035 | fact | FY2025 | finance | ネット有利子負債はFY2024末19,655億円からFY2025末18,587億円へ減少し、総資産は9.20兆円から10.53兆円に増加した。 | S-MARUBENI-G-001@【経営者による分析】p.50付近(support) | ネット有利子負債の定義は会社の注記による。 |
| C-MARUBENI-G-036 | fact | FY2014・FY2025 | finance | 営業CFと投資CFは、FY2014が+1,709億円と△3,314億円、FY2025が+5,354億円と△1,180億円であった。 | S-MARUBENI-G-001@【主要な経営指標】p.2(support); S-MARUBENI-G-002@【主要な経営指標】p.2(support) | 投資CFは売却収入を含む純額。 |
| C-MARUBENI-G-037 | fact | FY2025 | technology,business | FY2025有報の【研究開発活動】は「特に記載すべき事項はありません」、【設備投資等の概要】も「特に記載すべき事項はありません」であり、有報には研究開発・設備投資の定量記載がない。主要設備の記載は製紙（興亜工業）、パルプ工場・植林（インドネシア）、インスタントコーヒー工場（ブラジル）、食肉工場（米国）等の子会社設備である。 | S-MARUBENI-G-001@【研究開発活動】【設備投資等の概要】【主要な設備の状況】p.55付近(support) | 研究開発の欠如ではなく開示がない事実。 |
| C-MARUBENI-G-038 | fact | FY2025 | business,external | FY2025の電力・インフラサービスは、電力卸売・小売（丸紅新電力、英国SmartestEnergy）、再エネ・蓄電池、洋上風力（丸紅洋上風力開発、秋田洋上風力発電）、水力（三峰川電力）、水・鉄道運営保守、新エネ（アンモニア・SAF）、インフラファンド運営等から成り、当期利益536億円（前年611億円）である。 | S-MARUBENI-G-001@【事業の内容】p.6／【経営者による分析】(support) | 電力事業の発電容量・持分比率は本節に抽出していない。 |
| C-MARUBENI-G-039 | fact | 1976〜2006 | history,supplement,external | 国会会議録にロッキード事件への言及があり、2000年の参議院特別委員会では議員が「ロッキード社と丸紅という特定の者が利益を受けた」と述べ、2006年の衆議院外務委員会では議員が丸紅ルート裁判の証言の証拠能力に言及している。 | S-MARUBENI-G-004@発言ID …_179(context); S-MARUBENI-G-005@発言ID …_029(context) | 事件自体（1976年）の事実認定・判決内容は本資料からは確認していない。 |
| C-MARUBENI-G-040 | fact | 2014 | supplement,external,governance | 米国司法省の公表（検索結果要約で確認）によれば、丸紅は2014年3月にインドネシアのタラハン発電事業に関連する海外腐敗行為防止法（FCPA）違反で有罪答弁し、罰金88百万ドルを課され、強化した全社的な腐敗防止コンプライアンスの維持が条件とされた。 | S-MARUBENI-G-006@検索結果要約(support) | 本文未読のため金額・日付は暫定。有報のリスク記載との突合は未実施。 |
| C-MARUBENI-G-041 | fact | 2011〜2026 | supplement,external,history | FY2025有報の事業等のリスクは、インドネシアのSugar Groupとの長期訴訟（旧訴訟で2011年に丸紅勝訴確定後に別訴が提起され、2017年に一旦敗訴確定、その後の司法審査の経緯）を重要な訴訟として記載している。 | S-MARUBENI-G-001@【事業等のリスク】⑧重要な訴訟について(support) | 請求額・現時点の最終結果は未精読。 |
| C-MARUBENI-G-042 | fact | FY2025 | external | FY2025有報は中東情勢について、人員の安全確保を最優先事項とし、資源価格・海上物流・建設操業保守の遅延等の影響可能性と、代替輸送ルートや安定的エネルギー供給等の新たな機会の双方を記載している。 | S-MARUBENI-G-001@【経営方針…】(2)中東情勢の影響について p.19(support) | 影響額の定量記載はない。 |
| C-MARUBENI-G-043 | fact | 2000〜2026 | market | 8002.Tの分割・配当調整済み月次終値は2000年1月447円、2026年12月4日4,781円、配当を除く年率換算成長率9.23%、月次最大ドローダウンは2000年1月〜2001年11月の△82.3%である（Yahoo集約データ、二次情報）。 | S-CORE-006@M-CORE-021〜024(support) | 株価は市場評価であり企業の実力指標ではない。 |
| C-MARUBENI-G-044 | fact | 2003〜2021 | history | 本店は2003年6月に東京都千代田区へ、2016年9月に東京都中央区へ、2021年5月に東京都千代田区へ移転した。 | S-MARUBENI-G-001@【沿革】p.4(support) | 移転理由は未確認。 |
| C-MARUBENI-G-045 | fact | 2009〜2026-03 | employment,culture | 障がい者雇用の特例子会社丸紅オフィスサポートを2009年3月期に設立し、2026年3月現在で当社と合わせ108名、雇用率3.07%（法定を上回る）である。 | S-MARUBENI-G-001@【サステナビリティ】(a) p.28(support) | 提出会社単体か合算かは本文に従う。 |
| C-MARUBENI-G-046 | fact | FY2025 | young,employment | 有報は2020年から新卒の女性採用強化に取り組み、新卒・キャリア採用共通メディア、インターンシップ、Career Vision採用、リファラル採用を実施していると記載する。 | S-MARUBENI-G-001@【サステナビリティ】(a) p.28(support) | 採用ページの職種・初期配属・研修内容は未取得（検索結果の要約のみ）。 |
| C-MARUBENI-G-047 | inference | FY2014〜FY2025 | employment,governance | 提出会社の従業員数はFY2014の4,379人からFY2025の4,225人へ約4%減少した一方、連結従業員数は38,830人から52,658人へ約36%増加しており、人員増加は連結子会社側で生じている。 | S-MARUBENI-G-001@比較：【従業員の状況】FY2025 pp.138-139(support); S-MARUBENI-G-002@比較：【従業員の状況】FY2014(support) | 期間中の連結範囲変更・M&A寄与は未分解。 |
| C-MARUBENI-G-048 | inference | FY2025 | business,employment,finance | FY2025末の連結従業員の約61%（ライフスタイル＋食料・アグリ31,867人/52,658人）は2セグメントに所在するのに対し、当期利益に占める両セグメントの割合は約20%（1,074億円/5,439億円）であり、人員分布と利益分布は一致しない。 | S-MARUBENI-G-001@【従業員の状況】p.138／セグメント別業績表(support) | 小売・加工・製造子会社の人員を含み、利益には一過性要因・持分利益の扱いが異なる。 |
| C-MARUBENI-G-049 | inference | FY2014・FY2025 | finance,business,history | FY2014（減損）、FY2025（エネルギー・化学品の減損、金融・リース・不動産の売却益・評価益）のいずれも、当期利益の増減が少数の大型案件の一過性損益で説明されており、セグメント別利益の年変動は事業の定常収益だけでは説明できない。 | S-MARUBENI-G-001@セグメント別業績表(support); S-MARUBENI-G-002@【業績等の概要】(support) | 2時点のみの観察で一般化は不可。 |
| C-MARUBENI-G-050 | inference | FY2025 | finance | 公式発信では「規律ある資本配分」と株主還元後FCF黒字維持を掲げ、FY2025実績では還元後FCFが2,218億円の黒字、自己資本比率は41%へ上昇しており、発信と実績は整合して見える。ただし目標の期間は3か年累計で、単年度の整合は結論に至らない。 | S-MARUBENI-G-001@【経営方針】p.20／【経営者による分析】pp.49-51(support) | FY2026以降の実績は未確認。投資回収に含まれる売却益の寄与が大きく、定常的CFと区別が必要。 |
| C-MARUBENI-G-051 | inference | 2008〜2025 | leaders,governance | 直近4代の社長の公開略歴は、財務・経理系（朝田）、エネルギー・中国（國分）、電力・プラント（柿木）、次世代事業開発・戦略（大本）と出身が分散しており、特定の商品部門が連続して社長を輩出する構造は確認できない。 | S-MARUBENI-G-001@【役員の状況】p.95(support); S-MARUBENI-G-002@【役員の状況】(support) | 標本4名。2008年以前、副社長・専務層は未調査。 |
| C-MARUBENI-G-052 | inference | 2001〜2026 | business,history,governance | 鉄鋼営業は2001年に伊藤忠丸紅鉄鋼へ新設分割で移し、FY2025の金属セグメントの提出会社人員は276人、連結528人にとどまる。鉄鋼製品事業を共同出資会社へ切り出す選択が、現在の金属セグメントを資源・リサイクル中心とする構造に寄与している可能性があるが、因果は本資料からは特定できない。 | S-MARUBENI-G-001@【沿革】／【従業員の状況】(support) | 金属セグメントの利益構成の内訳は未読。 |
| C-TRG-G-007 | fact | FY2014-FY2025 |  | 提出会社の他社への出向者は2015年3月期1,235人（従業員4,379人）、2021年3月期1,361人（4,389人）、2026年3月期1,349人（4,225人）で、出向比率は28.2%→31.0%→31.9%へ上昇した。 | S-MARUBENI-G-002@【従業員の状況】(2)提出会社 注1 p.19(support); S-TRG-G-001@【従業員の状況】(2)提出会社 注1 p.18(support); S-MARUBENI-G-001@【従業員の状況】(2)提出会社 注1 p.139(support) | 比率は本タスクの計算。 |
| C-TRG-G-013 | fact | FY2019-FY2022 |  | 2020年3月期は親会社帰属当期損失△1,975億円で、主にエネルギー（石油・ガス開発）156,917百万円、アグリ事業（米国穀物）83,753百万円などの減損を計上し、翌期の説明ではチリ銅事業投資・米国航空機リース事業投資・米国西海岸穀物輸出事業投資・Gavilon穀物事業の減損の反動が挙げられた。持分比率は29.05%→23.98%に低下し、2021年3月期26.22%、2022年3月期27.16%、2023年3月期36.18%となった。 | S-TRG-G-001@p.2 主要な経営指標等の推移; p.34 経営成績の分析; p.139, p.141 注記（減損損失）(support); S-MARUBENI-G-001@p.2 主要な経営指標等の推移(support) | 案件別の取得時期は本資料から全件は特定していない（Gavilonは2013年取得と一般に知られるが本タスクでは一次確認せず）。 |
| C-MARUBENI-G2-001 | fact | 2015-10〜2026-12 | supplement,history | 丸紅株式会社の法人番号は9010001008776、本店所在地は東京都千代田区大手町1丁目4番2号で、2021年5月28日に東京都中央区日本橋2丁目7番1号から移転した旨が国税庁法人番号公表サイトの変更履歴に記載されている。 | S-MARUBENI-G2-003@基本情報・変更履歴No.1(support); S-MARUBENI-G2-004@基本情報(support) | 法人種別・設立年等は同ページに記載なし。 |
| C-MARUBENI-G2-002 | fact | FY2015・FY2025 | business,supplement,finance | FY2025有報（第102期）は伊藤忠丸紅鉄鋼（東京都中央区、鉄鋼製品等の輸出入・販売・加工、議決権所有割合50.00%）を『関連会社等（持分法を適用していない関連会社を除く）』の項に掲載しており、連結子会社ではなく持分法適用の関連会社等として扱われている。FY2015有報（第92期）でも同様に50.00%の関連会社等の項に掲載されている。 | S-MARUBENI-G-001@p.16 【関係会社の状況】（3）関連会社等(support); S-MARUBENI-G2-001@p.13-14 【関係会社の状況】（3）関連会社等(support) | 持分法投資損益の個別額や会計上の判断根拠（共同支配か重要な影響力か）は財務諸表注記を読んでおらず未確認。 |
| C-MARUBENI-G2-003 | fact | FY2005 | business,history | 2001年10月の伊藤忠丸紅鉄鋼への鉄鋼製品営業の承継（新設分割）後、FY2005有報（2006年6月提出）の連結従業員内訳で『鉄鋼製品』セグメントの従業員は2人にとどまり、同社は関係会社一覧で議決権50.00%と記載されている。 | S-MARUBENI-G2-002@p.17 関係会社（鉄鋼製品）、p.18 従業員の状況(support) | EDINET本体ではなくミラー配信のPDF。『2人』は連結セグメント別従業員数表の値。 |
| C-MARUBENI-G2-004 | fact | FY2013〜FY2015 | finance,history | FY2015有報（第92期）の連結（IFRS）は、収益7兆3,003億円、親会社の所有者に帰属する当期利益622億円で、前期（FY2014）の1,056億円からさらに41%減、FY2013の2,109億円からは約3割の水準となり、親会社所有者帰属持分は1.52兆円から1.32兆円へ減少、当期包括利益合計は△1,446億円であった。 | S-MARUBENI-G2-001@p.2 主要な経営指標等の推移（連結）(support) | 減益要因の詳細（MD&A）は読了範囲外。 |
| C-MARUBENI-G2-005 | interpretation | FY2013〜FY2015 | finance,history | FY2014の約1,053億円の減益（既存主張C-MARUBENI-G-014）は単発の落ち込みではなく、FY2013 2,109億円→FY2014 1,056億円→FY2015 622億円と2年続けて減益となる過程の一部であり、FY2015には親会社所有者帰属持分も約2,000億円減少した。初期考察で『FY2014前後の大型減損』を転換点とした枠組みは、期間をFY2015まで広げて捉える必要がある。 | S-MARUBENI-G2-001@p.2 主要な経営指標等の推移（連結）(support); S-MARUBENI-G-002@p.2（既存S-MARUBENI-G-002のFY2014値）(context) | FY2015の減益要因（資源価格、減損等）は本収集で未確認のため、因果は示さない。 |
| C-MARUBENI-G2-006 | fact | FY2001〜FY2005 | finance,history | FY2005有報（米国会計基準、2006年6月提出）の連結は、収益3兆1,398億円、当期純利益738億円、総資産4兆5,871億円、自己資本比率14.47%、ROE13.33%で、前期の純利益412億円から増加した。FY2001（2002年3月期）の当期純損益は△1,164億円の赤字であった。 | S-MARUBENI-G2-002@p.2 主要な経営指標等の推移（連結）(support) | 米国会計基準でありIFRSの現在値と直接比較できない（収益認識・会計処理が異なる）。 |
| C-MARUBENI-G2-007 | fact | FY2005〜FY2015 | finance | 丸紅の連結財務諸表の会計基準は、FY2005は米国会計基準、FY2015（第92期）はIFRS（有報は第89期＝FY2012からIFRSで作成と注記）である。 | S-MARUBENI-G2-002@p.2 注記１(support); S-MARUBENI-G2-001@p.2 注記１(support) | IFRS移行日はFY2025有報側の記載（既存C-MARUBENI-G-034は2011年4月）と整合。 |
| C-MARUBENI-G2-008 | fact | FY2005〜FY2025 | employment | 連結従業員数は、FY2005末27,377人（臨時5,453人）、FY2015末39,914人（臨時7,973人）、FY2025末52,658人（既存）と推移し、提出会社の従業員数はFY2005 3,562人、FY2015 4,437人、FY2025 4,225人（既存）であった。 | S-MARUBENI-G2-002@p.18-19 【従業員の状況】(support); S-MARUBENI-G2-001@p.16 【従業員の状況】(support) | 連結と提出会社で従業員の定義（臨時含む／他社出向者の扱い）が異なる。FY2015〜FY2025の途中年は未取得。 |
| C-MARUBENI-G2-009 | interpretation | FY2005〜FY2025 | employment,business | 提出会社の従業員数はFY2005→FY2015で約24%増（3,562→4,437人）の後、FY2015→FY2025で約4.8%減（4,437→4,225人）で、既存主張C-MARUBENI-G-047が置いたFY2014 4,379人→FY2025 4,225人の約4%減という見方は、ピークがFY2015付近にあることを含めて補う必要がある。一方、連結従業員は一貫して増加し、2005→2025年で約1.9倍となった。 | S-MARUBENI-G2-001@p.16(support); S-MARUBENI-G2-002@p.18-19(support) | 3時点の比較で途中年のピークは未確認。提出会社の定義（出向者を含む）が時期で同一かは未検証。 |
| C-MARUBENI-G2-010 | fact | FY2005〜FY2025 | employment,mid,senior | 提出会社の平均年間給与はFY2005 10,674,527円（平均年齢41.8歳・平均勤続18.7年）、FY2015 12,260,067円（41.4歳・16.7年）で、既存のFY2025値17,843,699円（42.5歳・17.8年）と比べると、平均年齢はほぼ横ばいのまま給与はFY2015→FY2025で約45%上昇している。 | S-MARUBENI-G2-002@p.18-19 【従業員の状況】（2）提出会社の状況(support); S-MARUBENI-G2-001@p.16 【従業員の状況】（2）(support) | 賞与・基準外賃金を含む平均値で職位構成や出向者の扱いは未補正。45%は17,843,699/12,260,067から算出。 |
| C-MARUBENI-G2-011 | fact | FY2005〜FY2015 | employment,business | 提出会社の従業員数の内訳で、他社への出向者はFY2005 1,322人、FY2015 1,260人（提出会社の従業員4,437人に含まれ、これを除くと3,726人）で、FY2025の1,349人（既存）まで20年間おおむね1,200〜1,350人台である。 | S-MARUBENI-G2-002@p.18-19 注記１(support); S-MARUBENI-G2-001@p.16 注記１(support) | FY2005の『除いた人員2,673人』は海外現地社員433人を含む記載。途中年は未取得。 |
| C-MARUBENI-G2-012 | fact | FY2005〜FY2015 | business,history | 事業区分は、FY2005が12の商品別セグメントと国内支社・支店・海外支店・現地法人等、FY2015が生活産業・素材・エネルギー・金属・電力・プラント・輸送機の5つのオペレーティング・セグメント、FY2025が既存主張C-MARUBENI-G-005・007の営業部門構成であり、有報上の区分は20年間で再編を繰り返している。 | S-MARUBENI-G2-002@p.4-5 【事業の内容】(support); S-MARUBENI-G2-001@p.6 【事業の内容】(support) | FY2025区分は既存C-MARUBENI-G-005/007に依拠。区分変更の理由は未読。 |
| C-MARUBENI-G2-013 | fact | FY2005〜FY2015 | business | FY2015有報の連結対象会社は連結子会社299社・関連会社等149社の計448社、FY2005有報は連結子会社388社・持分法適用関連会社167社の計555社で、FY2025の計477社（既存）と合わせると、連結対象会社数は555→448→477社と推移している。 | S-MARUBENI-G2-001@p.6 【事業の内容】(support); S-MARUBENI-G2-002@p.4 【事業の内容】(support) | 『関連会社等』の範囲（共同支配企業等）がFY2015では注記で拡張され、FY2005の『持分法適用関連会社』と範囲が同一とは限らない。 |
| C-MARUBENI-G2-014 | fact | FY2005・FY2015・FY2025 | business,finance,technology | FY2015有報の設備投資等の概要には、Marubeni Oil & Gas (USA)による米国メキシコ湾の油ガス権益への追加投資（増加額約857億円）とMarubeni North Seaによる英国領北海の油ガス権益への追加投資（約286億円）が記載され、FY2005有報およびFY2025有報の同欄は『特に記載すべき事項はありません』である。 | S-MARUBENI-G2-001@p.30 【設備投資等の概要】(support); S-MARUBENI-G2-002@p.32 【設備投資等の概要】(context); S-MARUBENI-G-001@p.56 【設備投資等の概要】(context) | 3時点のみ。FY2015にはほかに日本洋上風力の洋上風力据付船建造の追加投資が記載されるが金額は未読。 |
| C-MARUBENI-G2-015 | fact | FY2025 | technology | FY2025有報の【研究開発活動】は『特に記載すべき事項はありません』であり、既存C-MARUBENI-G-037の記載内容を原文で確認した。 | S-MARUBENI-G-001@p.55 【研究開発活動】(support) | 有報に記載がないことは、グループ会社等が研究開発を行っていないことを意味しない。 |
| C-MARUBENI-G2-016 | fact | 2026-12 | technology,supplement | gBizINFOには丸紅株式会社の特許9件・意匠0件・商標365件（計374件）が特許庁情報に基づき表示され、DX認定（2023年7月1日）の届出・認定が掲載されている。 | S-MARUBENI-G2-004@特許／届出・認定(support) | 特許の技術分野・名義・連結子会社分は未確認。単一の二次集約表示で独立の裏付けは未取得。 |
| C-MARUBENI-G2-017 | fact | FY2015・FY2025 | external,governance,supplement | FY2015有報の事業等のリスク(9)『重要な訴訟について』は特定の訴訟名を挙げない一般的記載にとどまる一方、FY2025有報の同項は、インドネシアのSugar Groupとの一連の訴訟の経過（2011年の旧訴訟勝訴確定、2017年の別訴敗訴確定、南ジャカルタ訴訟での再審理認容、2022年11月8日の最高裁判決を取り消す決定書を2026年1月19日に受領 等）を具体的に記載している。 | S-MARUBENI-G2-001@p.23 事業等のリスク(9) 重要な訴訟について(support); S-MARUBENI-G-001@p.40 事業等のリスク⑧ 重要な訴訟について(support) | FY2015の巻末注記（偶発債務）で個別訴訟が開示されていたかは未読。FY2025の損失見込額は有報本文に示されていない（注記25は未読）。 |
| C-MARUBENI-G2-018 | fact | 2014 | external,governance,supplement | 2014年5月22日の参議院外交防衛委員会で、外務省の大臣政務官は、丸紅がインドネシアのタラハン石炭火力発電計画（1997年度円借款）に関する米国連邦海外腐敗行為防止法違反を2014年3月20日に認めて司法取引を行い、同年5月15日に米コネチカット連邦地方裁判所で有罪判決が出たこと、および外務省とJICAが同年3月26日に丸紅を新規ODA事業から9か月間排除する措置をとったことを答弁した。 | S-MARUBENI-G2-005@牧野たかお大臣政務官の答弁(support) | 政府側の答弁で、司法省文書の本文（S-MARUBENI-G2-011）は取得できていない。質問側と丸紅側の見解は未確認。排除措置の延長有無は本資料では確認できない。 |
| C-MARUBENI-G2-019 | fact | 2027年度入社 | young,employment | 丸紅の2027年度入社新卒オープン採用は、内定後の配属面談を通して初期配属が決定する方式で、3月・6月の計2回募集し（6月選考の締切は2026年5月8日）、初任給は大卒350,000円・院卒385,000円、試用期間6か月、雇入れ直後の勤務地は東京本社もしくは国内の支社・支店・関係会社など、変更の範囲は国内・海外全般と記載されている。 | S-MARUBENI-G2-006@募集コース／募集要項(support) | 会社の募集情報で、実際の配属・選考通過者数は未確認。職種（総合職／一般職の区分廃止、既存C-MARUBENI-G-022）との関係は採用ページに記載なし。 |
| C-MARUBENI-G2-020 | fact | 2027年度入社 | young | オープン採用の選考は、エントリー（エントリーシート・履修履歴書・適性検査）、書類選考、AIによるケース面接と一次面接（面接員2名・約25分・WEB）、二次面接（面接員2名・約25分）、最終面接（面接員3名・約25分）の順に記載されている。 | S-MARUBENI-G2-006@選考ステップ(support) | 選考基準・評価項目・通過率は未記載。 |
| C-MARUBENI-G2-021 | fact | 2027年度入社 | young,employment | 丸紅の新卒採用には、オープン採用に加えて、入社後の初期配属を明示して募集する『Career Vision採用』（配属先決め型）が併設され、1回のみ複数ポストで募集し、海外大生採用またはオープン採用いずれかとの併願が可能と記載されている。採用FAQは、理系・大学院出身者向けにこの枠で学業・研究経験を活かせると案内している。 | S-MARUBENI-G2-007@募集コース(support); S-MARUBENI-G2-008@新卒採用Q4(support) | 募集ポスト一覧と人数は動的表示で未取得。 |
| C-MARUBENI-G2-022 | fact | 2026-12 | young,mid,employment | 採用FAQは、国内外の拠点への転勤や事業会社への出向の機会があること、キャリア・ディベロップメント・プログラム（CDP）により希望を表明できること、国籍に関係なく同一プロセスで採用することを記載している。 | S-MARUBENI-G2-008@共通Q1,Q4,Q9(support) | 運用実態（CDP希望の充足率、出向期間）は未確認。 |
| C-MARUBENI-G2-023 | fact | FY2025 | employment,culture,mid,senior | 人財マネジメントのページは、2024年3月期にCHROを新設したこと、各営業部門に部門人事担当者（HRBP）を置くこと、エンゲージメントスコアが2026年3月期63.1（前回62.4）で2019年3月期の測定開始以来毎年上昇していること、『ミッションレーティング』による時価的処遇、次世代経営者育成プログラム・MBAプログラム・学習基盤MLP・社内公募（クロスケット）・退職者コミュニティM-Alumni（2023年11月開始）などの制度を記載している。 | S-MARUBENI-G2-009@GC2027グループ人財戦略／人財開発／繋がる(support) | 制度の利用者数・効果は多くが未記載。エンゲージメントスコアは外部委託先の偏差値で、第三者による検証はない。 |
| C-MARUBENI-G2-024 | fact | 2025-03 | employment,culture,young | 会社の『数字で知る丸紅』は、2025年3月時点でグループ従業員51,834人、全従業員の男女比率は男性70.4%・女性29.6%、新入社員の男女比率は男性57.1%・女性42.9%、新卒とキャリア採用の比率は62.1%対37.9%、年次有給休暇の平均取得日数14.9日、平均月間残業時間15.8時間、育児休業取得者163人（うち男性99人）、海外駐在員767人（2025年4月）と記載している。 | S-MARUBENI-G2-010@社員について／働き方について(support) | 集計範囲が単体かグループかが項目ごとに不明瞭。『グループ従業員51,834人』はFY2024末連結従業員数と整合するとみられるが有報との突合は未実施。 |
| C-MARUBENI-G2-025 | fact | 2026 | culture,external | 人財マネジメントのページは、丸紅が『健康経営銘柄2026』に4年連続5度目で選定され、卸売業では当社のみの選定であると記載している。 | S-MARUBENI-G2-009@健康経営／外部評価(support) | 外部評価の一次発表は未確認。 |
| C-MARUBENI-G2-026 | fact | FY2005・FY2015 | leaders,governance | FY2015有報の役員は15名（男性14名・女性1名、女性比率6.67%）、FY2005有報の取締役会長は辻亨氏、取締役社長は勝俣宣夫氏、専務執行役員に朝田照男氏が記載され、朝田氏は2008年4月に社長となった（既存C-MARUBENI-G-027）。 | S-MARUBENI-G2-001@p.41 【役員の状況】(support); S-MARUBENI-G2-002@p.43 【役員の状況】(support) | FY2005の役員総数・女性比率は未集計。 |
| C-MARUBENI-G2-027 | fact | 1858〜2015 | history | FY2015有報の沿革（2015年4月まで）は、1949年設立、1955年の髙島屋飯田合併、1972年の商号変更、2001年10月の鉄鋼営業の新設分割、2003年の本店移転、2013年の中国支社設立、2015年の浜松支店設立までを記載し、FY2025有報の沿革の同期間の項目（1949〜2003年、既存C-MARUBENI-G-001〜003・044）とは項目の内容が共通している（逐語照合は未実施）。2016年9月の本店移転予定はFY2015有報の表紙の注記に記載されている。 | S-MARUBENI-G2-001@p.5 【沿革】、表紙注記(support); S-MARUBENI-G-001@【沿革】(context) | FY2016〜FY2023の有報の沿革（2016年・2021年の本店移転以外の追加項目）は未取得。 |
| C-MARUBENI-G2-028 | fact | 2015〜2021 | history,supplement | 国税庁法人番号公表サイトの変更履歴は2021年5月28日の本店移転のみを記載し、FY2025有報と既存C-MARUBENI-G-044に記載された2021年5月の東京都千代田区への移転と整合する。 | S-MARUBENI-G2-003@変更履歴(support) | 2015年の法人番号付番以前の移転履歴は含まれない。 |
| C-MARUBENI-G2-029 | fact | 2026-12 | supplement | DOJ（米国司法省）のプレスリリースページは、curlによる取得でボット検証ページが返り、本文を取得できなかった。 | S-MARUBENI-G2-011@HTTP応答(context) | 検証回避は行っていない。 |

## 数値（97）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-021 | share_price_first_available_monthly_close | 2000-01-31 | 447.0 | JPY | listed share (ticker 8002.T) | S-CORE-006@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-022 | share_price_latest_monthly_close | 2026-12-04 | 4781.0 | JPY | listed share (ticker 8002.T) | S-CORE-006@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-023 | share_price_max_drawdown_monthly | 2000-01-31→2001-11-30 | -0.8233 | ratio | listed share (ticker 8002.T) | S-CORE-006@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-024 | share_price_cagr_ex_dividend | 2000-01-31〜2026-12-04 | 0.0923 | ratio/yr | listed share (ticker 8002.T) | S-CORE-006@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-MARUBENI-G-001 | revenue | FY2025 (2025-04-01〜2026-03-31) | 8265841 | 百万円 | 連結 | S-MARUBENI-G-001@p.2 経営指標表 | IFRS、原値、名目 |
| M-MARUBENI-G-002 | revenue | FY2024 (2024-04-01〜2025-03-31) | 7790168 | 百万円 | 連結 | S-MARUBENI-G-001@p.2 | IFRS、原値、名目 |
| M-MARUBENI-G-003 | revenue | FY2014 (2014-04-01〜2015-03-31) | 7834295 | 百万円 | 連結 | S-MARUBENI-G-002@p.2 | IFRS、原値、名目 |
| M-MARUBENI-G-004 | profit_before_tax | FY2025 (2025-04-01〜2026-03-31) | 664457 | 百万円 | 連結 | S-MARUBENI-G-001@p.2 | IFRS、原値、名目 |
| M-MARUBENI-G-005 | net_income_parent | FY2025 (2025-04-01〜2026-03-31) | 543852 | 百万円 | 連結 | S-MARUBENI-G-001@p.2 | IFRS、原値、名目 |
| M-MARUBENI-G-006 | net_income_parent | FY2024 (2024-04-01〜2025-03-31) | 502965 | 百万円 | 連結 | S-MARUBENI-G-001@p.2 | IFRS、原値、名目 |
| M-MARUBENI-G-007 | net_income_parent | FY2014 (2014-04-01〜2015-03-31) | 105604 | 百万円 | 連結 | S-MARUBENI-G-002@p.2 | IFRS、原値、名目 |
| M-MARUBENI-G-008 | net_income_parent | FY2013 (2013-04-01〜2014-03-31) | 210945 | 百万円 | 連結 | S-MARUBENI-G-002@p.2 | IFRS、原値、名目 |
| M-MARUBENI-G-009 | total_assets | FY2025 (2025-04-01〜2026-03-31) | 10531764 | 百万円 | 連結 | S-MARUBENI-G-001@p.2 | IFRS、原値、名目 |
| M-MARUBENI-G-010 | total_assets | FY2014 (2014-04-01〜2015-03-31) | 7673064 | 百万円 | 連結 | S-MARUBENI-G-002@p.2 | IFRS、原値、名目 |
| M-MARUBENI-G-011 | equity_parent | FY2025 (2025-04-01〜2026-03-31) | 4363719 | 百万円 | 連結 | S-MARUBENI-G-001@p.2 | IFRS、原値、名目 |
| M-MARUBENI-G-012 | equity_parent | FY2014 (2014-04-01〜2015-03-31) | 1518515 | 百万円 | 連結 | S-MARUBENI-G-002@p.2 | IFRS、原値、名目 |
| M-MARUBENI-G-013 | equity_ratio_parent | FY2025 (2025-04-01〜2026-03-31) | 41.43 | % | 連結 | S-MARUBENI-G-001@p.2 | IFRS、原値、名目 |
| M-MARUBENI-G-014 | equity_ratio_parent | FY2014 (2014-04-01〜2015-03-31) | 19.79 | % | 連結 | S-MARUBENI-G-002@p.2 | IFRS、原値、名目 |
| M-MARUBENI-G-015 | roe_parent | FY2025 (2025-04-01〜2026-03-31) | 13.61 | % | 連結 | S-MARUBENI-G-001@p.2 | IFRS、会社算定 |
| M-MARUBENI-G-016 | roe_parent | FY2014 (2014-04-01〜2015-03-31) | 7.28 | % | 連結 | S-MARUBENI-G-002@p.2 | IFRS、会社算定 |
| M-MARUBENI-G-017 | operating_cf | FY2025 (2025-04-01〜2026-03-31) | 535398 | 百万円 | 連結 | S-MARUBENI-G-001@p.2 | IFRS、原値、名目 |
| M-MARUBENI-G-018 | operating_cf | FY2014 (2014-04-01〜2015-03-31) | 170943 | 百万円 | 連結 | S-MARUBENI-G-002@p.2 | IFRS、原値、名目 |
| M-MARUBENI-G-019 | investing_cf | FY2025 (2025-04-01〜2026-03-31) | -117992 | 百万円 | 連結 | S-MARUBENI-G-001@p.2 | IFRS、原値、名目 |
| M-MARUBENI-G-020 | investing_cf | FY2014 (2014-04-01〜2015-03-31) | -331411 | 百万円 | 連結 | S-MARUBENI-G-002@p.2 | IFRS、原値、名目 |
| M-MARUBENI-G-021 | employees_consolidated | FY2025 (2025-04-01〜2026-03-31) | 52658 | 人 | 連結 | S-MARUBENI-G-001@p.2／p.138 | 期末 |
| M-MARUBENI-G-022 | employees_consolidated | FY2014 (2014-04-01〜2015-03-31) | 38830 | 人 | 連結 | S-MARUBENI-G-002@p.2／【従業員の状況】 | 期末 |
| M-MARUBENI-G-023 | employees_parent_company | FY2025 (2025-04-01〜2026-03-31) | 4225 | 人 | 単体 | S-MARUBENI-G-001@p.139 | 期末 |
| M-MARUBENI-G-024 | employees_parent_company | FY2014 (2014-04-01〜2015-03-31) | 4379 | 人 | 単体 | S-MARUBENI-G-002@【従業員の状況】 | 期末 |
| M-MARUBENI-G-025 | average_age | FY2025 (2025-04-01〜2026-03-31) | 42.5 | 歳 | 単体 | S-MARUBENI-G-001@p.139 | 期末 |
| M-MARUBENI-G-026 | average_age | FY2014 (2014-04-01〜2015-03-31) | 41.5 | 歳 | 単体 | S-MARUBENI-G-002@【従業員の状況】 | 期末 |
| M-MARUBENI-G-027 | average_tenure | FY2025 (2025-04-01〜2026-03-31) | 17.8 | 年 | 単体 | S-MARUBENI-G-001@p.139 | 期末 |
| M-MARUBENI-G-028 | average_tenure | FY2014 (2014-04-01〜2015-03-31) | 16.7 | 年 | 単体 | S-MARUBENI-G-002@【従業員の状況】 | 期末 |
| M-MARUBENI-G-029 | average_annual_salary | FY2025 (2025-04-01〜2026-03-31) | 17843.699 | 千円 | 単体 | S-MARUBENI-G-001@p.139 | 賞与・基準外賃金を含む |
| M-MARUBENI-G-030 | average_annual_salary | FY2014 (2014-04-01〜2015-03-31) | 13063.88 | 千円 | 単体 | S-MARUBENI-G-002@【従業員の状況】 | 賞与・基準外賃金を含む |
| M-MARUBENI-G-031 | female_manager_ratio | FY2025 (2025-04-01〜2026-03-31) | 10.4 | % | 単体 | S-MARUBENI-G-001@p.34 指標及び目標 | 提出会社 |
| M-MARUBENI-G-032 | voluntary_turnover_rate | FY2025 (2025-04-01〜2026-03-31) | 1.3 | % | 単体 | S-MARUBENI-G-001@p.34 | 自己都合離職率 |
| M-MARUBENI-G-033 | engagement_score | FY2025 (2025-04-01〜2026-03-31) | 63.1 | % | 単体 | S-MARUBENI-G-001@p.34 | 偏差値スコア（単位は無次元） |
| M-MARUBENI-G-034 | capex_and_new_investment | FY2025 (2025-04-01〜2026-03-31) | 409200 | 百万円 | 連結 | S-MARUBENI-G-001@pp.49-50 新規投資・CAPEX | 会社定義（貸付・株式取得・定期預金増減を含む） |
| M-MARUBENI-G-035 | shareholder_return_cash | FY2025 (2025-04-01〜2026-03-31) | 235300 | 百万円 | 連結 | S-MARUBENI-G-001@p.50 資本配分 | 配当＋自己株式取得 |
| M-MARUBENI-G-036 | dividend_per_share_parent | FY2025 (2025-04-01〜2026-03-31) | 107.5 | 円 | 単体 | S-MARUBENI-G-001@p.3 | 1株当たり配当額 |
| M-MARUBENI-G-037 | dividend_per_share_parent | FY2021 (2021-04-01〜2022-03-31) | 62.0 | 円 | 単体 | S-MARUBENI-G-001@p.3 | 1株当たり配当額 |
| M-MARUBENI-G-038 | net_debt | FY2025 (2025-04-01〜2026-03-31) | 1858700 | 百万円 | 連結 | S-MARUBENI-G-001@p.50 | ネット有利子負債（会社定義） |
| M-MARUBENI-G-039 | segment_net_income_financial_lease_realestate | FY2025 (2025-04-01〜2026-03-31) | 162000 | 百万円 | セグメント | S-MARUBENI-G-001@セグメント別業績表 | 億円表記1,620を百万円換算、一過性益を含む |
| M-MARUBENI-G-040 | segment_net_income_metals | FY2025 (2025-04-01〜2026-03-31) | 134300 | 百万円 | セグメント | S-MARUBENI-G-001@セグメント別業績表 | 億円表記より換算 |
| M-MARUBENI-G-041 | segment_net_income_energy_chemicals | FY2025 (2025-04-01〜2026-03-31) | 23200 | 百万円 | セグメント | S-MARUBENI-G-001@セグメント別業績表 | 億円表記より換算、減損を含む |
| M-MARUBENI-G-042 | share_price_high | FY2025 (2025-04-01〜2026-03-31) | 6328.0 | 円 | 単体 | S-MARUBENI-G-001@p.3 | 東証プライム、会社掲載 |
| M-MARUBENI-G-043 | large_holder_top_ratio | FY2025 (2025-04-01〜2026-03-31) | 14.56 | % | グループ | S-MARUBENI-G-001@【大株主の状況】 | 信託口（日本マスタートラスト信託銀行） |
| M-TRG-G-005 | employees_seconded_out_parent | FY2014 (2015-03-31) | 1235 | 人 | 提出会社（他社への出向者） | S-MARUBENI-G-002@p.19 従業員の状況(2)注1 | 有報記載値 |
| M-TRG-G-006 | employees_seconded_out_parent | FY2020 (2021-03-31) | 1361 | 人 | 提出会社 | S-TRG-G-001@p.18 従業員の状況(2)注1 | 有報記載値 |
| M-TRG-G-007 | employees_seconded_out_parent | FY2025 (2026-03-31) | 1349 | 人 | 提出会社 | S-MARUBENI-G-001@p.139 従業員の状況(2)注1 | 有報記載値 |
| M-TRG-G-015 | net_income_attributable | FY2019 (2019-04-01〜2020-03-31) | -197450 | 百万円 | 連結IFRS | S-TRG-G-001@p.1-2 主要な経営指標等の推移 | 有報記載値 |
| M-MARUBENI-G2-001 | revenue | FY2015 (2015-04-01〜2016-03-31) | 7300299 | 百万円 | 連結 | S-MARUBENI-G2-001@p.2 主要な経営指標等の推移 | IFRS、原値、名目 |
| M-MARUBENI-G2-002 | net_income_parent | FY2015 (2015-04-01〜2016-03-31) | 62264 | 百万円 | 連結 | S-MARUBENI-G2-001@p.2 主要な経営指標等の推移 | IFRS、原値、名目 |
| M-MARUBENI-G2-003 | total_assets | FY2015 (2015-04-01〜2016-03-31) | 7117686 | 百万円 | 連結 | S-MARUBENI-G2-001@p.2 主要な経営指標等の推移 | IFRS、原値、名目 |
| M-MARUBENI-G2-004 | equity_parent | FY2015 (2015-04-01〜2016-03-31) | 1317052 | 百万円 | 連結 | S-MARUBENI-G2-001@p.2 主要な経営指標等の推移 | IFRS、原値、名目 |
| M-MARUBENI-G2-005 | equity_ratio_parent | FY2015 (2015-04-01〜2016-03-31) | 18.5 | % | 連結 | S-MARUBENI-G2-001@p.2 主要な経営指標等の推移 | IFRS、原値、名目 |
| M-MARUBENI-G2-006 | roe_parent | FY2015 (2015-04-01〜2016-03-31) | 4.39 | % | 連結 | S-MARUBENI-G2-001@p.2 主要な経営指標等の推移 | IFRS、原値、名目 |
| M-MARUBENI-G2-007 | operating_cf | FY2015 (2015-04-01〜2016-03-31) | 359132 | 百万円 | 連結 | S-MARUBENI-G2-001@p.2 主要な経営指標等の推移 | IFRS、原値、名目 |
| M-MARUBENI-G2-008 | investing_cf | FY2015 (2015-04-01〜2016-03-31) | -174596 | 百万円 | 連結 | S-MARUBENI-G2-001@p.2 主要な経営指標等の推移 | IFRS、原値、名目 |
| M-MARUBENI-G2-009 | comprehensive_income_parent | FY2015 (2015-04-01〜2016-03-31) | -144593 | 百万円 | 連結 | S-MARUBENI-G2-001@p.2 主要な経営指標等の推移 | IFRS、原値、名目 |
| M-MARUBENI-G2-010 | employees_consolidated | FY2015 (2015-04-01〜2016-03-31) | 39914 | 人 | 連結 | S-MARUBENI-G2-001@p.16 従業員の状況（1） | 期末、臨時雇用者7,973人は外数 |
| M-MARUBENI-G2-011 | employees_temporary_consolidated | FY2015 (2015-04-01〜2016-03-31) | 7973 | 人 | 連結 | S-MARUBENI-G2-001@p.16 従業員の状況（1） | 年間平均人員 |
| M-MARUBENI-G2-012 | employees_parent_company | FY2015 (2015-04-01〜2016-03-31) | 4437 | 人 | 単体 | S-MARUBENI-G2-001@p.16 従業員の状況（2） | 期末、他社への出向者1,260人を含む |
| M-MARUBENI-G2-013 | average_age | FY2015 (2015-04-01〜2016-03-31) | 41.4 | 歳 | 単体 | S-MARUBENI-G2-001@p.16 | 期末 |
| M-MARUBENI-G2-014 | average_tenure | FY2015 (2015-04-01〜2016-03-31) | 16.7 | 年 | 単体 | S-MARUBENI-G2-001@p.16 | 期末 |
| M-MARUBENI-G2-015 | average_annual_salary | FY2015 (2015-04-01〜2016-03-31) | 12260.067 | 千円 | 単体 | S-MARUBENI-G2-001@p.16 | 賞与・基準外賃金を含む、原値12,260,067円 |
| M-MARUBENI-G2-016 | employees_seconded_out_parent | FY2015 (2015-04-01〜2016-03-31) | 1260 | 人 | 単体 | S-MARUBENI-G2-001@p.16 注記１ | 他社への出向者 |
| M-MARUBENI-G2-017 | consolidated_entities_total | FY2015 (2015-04-01〜2016-03-31) | 448 | 件 | 連結 | S-MARUBENI-G2-001@p.6 事業の内容 | 連結子会社299社＋関連会社等149社 |
| M-MARUBENI-G2-018 | capex_marubeni_oil_gas_usa | FY2015 (2015-04-01〜2016-03-31) | 85652 | 百万円 | 連結子会社 | S-MARUBENI-G2-001@p.30 設備投資等の概要 | 油ガス田権益の増加額（その他投下資本の帳簿価額） |
| M-MARUBENI-G2-019 | capex_marubeni_north_sea | FY2015 (2015-04-01〜2016-03-31) | 28552 | 百万円 | 連結子会社 | S-MARUBENI-G2-001@p.30 設備投資等の概要 | 油ガス田権益の増加額（その他投下資本の帳簿価額） |
| M-MARUBENI-G2-020 | net_income_parent_company_standalone | FY2015 (2015-04-01〜2016-03-31) | 196212 | 百万円 | 単体 | S-MARUBENI-G2-001@p.4 提出会社の経営指標等 | 日本基準、当期純利益 |
| M-MARUBENI-G2-021 | revenue | FY2005 (2005-04-01〜2006-03-31) | 3139845 | 百万円 | 連結 | S-MARUBENI-G2-002@p.2 主要な経営指標等の推移 | 米国会計基準、原値 |
| M-MARUBENI-G2-022 | net_income | FY2005 (2005-04-01〜2006-03-31) | 73801 | 百万円 | 連結 | S-MARUBENI-G2-002@p.2 主要な経営指標等の推移 | 米国会計基準、当期純損益 |
| M-MARUBENI-G2-023 | total_assets | FY2005 (2005-04-01〜2006-03-31) | 4587072 | 百万円 | 連結 | S-MARUBENI-G2-002@p.2 主要な経営指標等の推移 | 米国会計基準、原値 |
| M-MARUBENI-G2-024 | equity_ratio | FY2005 (2005-04-01〜2006-03-31) | 14.47 | % | 連結 | S-MARUBENI-G2-002@p.2 主要な経営指標等の推移 | 米国会計基準、自己資本比率 |
| M-MARUBENI-G2-025 | roe | FY2005 (2005-04-01〜2006-03-31) | 13.33 | % | 連結 | S-MARUBENI-G2-002@p.2 主要な経営指標等の推移 | 米国会計基準、自己資本利益率 |
| M-MARUBENI-G2-026 | operating_cf | FY2005 (2005-04-01〜2006-03-31) | 133408 | 百万円 | 連結 | S-MARUBENI-G2-002@p.2 主要な経営指標等の推移 | 米国会計基準 |
| M-MARUBENI-G2-027 | investing_cf | FY2005 (2005-04-01〜2006-03-31) | -193781 | 百万円 | 連結 | S-MARUBENI-G2-002@p.2 主要な経営指標等の推移 | 米国会計基準 |
| M-MARUBENI-G2-028 | net_income | FY2001 (2001-04-01〜2002-03-31) | -116418 | 百万円 | 連結 | S-MARUBENI-G2-002@p.2 主要な経営指標等の推移 | 米国会計基準、当期純損失 |
| M-MARUBENI-G2-029 | employees_consolidated | FY2005 (2005-04-01〜2006-03-31) | 27377 | 人 | 連結 | S-MARUBENI-G2-002@p.18 従業員の状況（1） | 期末、臨時雇用者5,453人は外数 |
| M-MARUBENI-G2-030 | employees_parent_company | FY2005 (2005-04-01〜2006-03-31) | 3562 | 人 | 単体 | S-MARUBENI-G2-002@p.18-19 従業員の状況（2） | 期末、臨時461人は外数 |
| M-MARUBENI-G2-031 | average_age | FY2005 (2005-04-01〜2006-03-31) | 41.8 | 歳 | 単体 | S-MARUBENI-G2-002@p.18-19 | 期末 |
| M-MARUBENI-G2-032 | average_tenure | FY2005 (2005-04-01〜2006-03-31) | 18.7 | 年 | 単体 | S-MARUBENI-G2-002@p.18-19 | 期末 |
| M-MARUBENI-G2-033 | average_annual_salary | FY2005 (2005-04-01〜2006-03-31) | 10674.527 | 千円 | 単体 | S-MARUBENI-G2-002@p.18-19 | 賞与・基準外賃金を含む、原値10,674,527円 |
| M-MARUBENI-G2-034 | employees_seconded_out_parent | FY2005 (2005-04-01〜2006-03-31) | 1322 | 人 | 単体 | S-MARUBENI-G2-002@p.18-19 注記１ | 他社への出向者 |
| M-MARUBENI-G2-035 | consolidated_entities_total | FY2005 (2005-04-01〜2006-03-31) | 555 | 件 | 連結 | S-MARUBENI-G2-002@p.4 事業の内容 | 連結子会社388社＋持分法適用関連会社167社 |
| M-MARUBENI-G2-036 | employees_group_recruit_site | 2025-03 | 51834 | 人 | グループ | S-MARUBENI-G2-010@社員について | 会社広報、範囲の詳細不明 |
| M-MARUBENI-G2-037 | average_overtime_monthly | 2025-03 | 15.8 | 時間 | 会社広報（範囲不明） | S-MARUBENI-G2-010@働き方について | 月間平均 |
| M-MARUBENI-G2-038 | paid_leave_days_average | 2025-03 | 14.9 | 日 | 会社広報（範囲不明） | S-MARUBENI-G2-010@働き方について | 年次有給休暇の平均取得日数 |
| M-MARUBENI-G2-039 | childcare_leave_takers | 2025-03 | 163 | 人 | 会社広報（範囲不明） | S-MARUBENI-G2-010@働き方について | うち男性99人 |
| M-MARUBENI-G2-040 | new_hire_female_ratio | 2025-03 | 42.9 | % | 会社広報（範囲不明） | S-MARUBENI-G2-010@社員について | 新入社員の男女比率 |
| M-MARUBENI-G2-041 | new_grad_share_of_hires | 2025-03 | 62.1 | % | 会社広報（範囲不明） | S-MARUBENI-G2-010@社員について | 新卒:キャリア採用比率、キャリアは37.9% |
| M-MARUBENI-G2-042 | engagement_score | FY2025 (2025-04-01〜2026-03-31) | 63.1 | 偏差値 | 会社全社 | S-MARUBENI-G2-009@人財開発 エンゲージメントサーベイ | リンクアンドモチベーション算出の偏差値、50が平均、前回62.4 |
| M-MARUBENI-G2-043 | starting_salary_university_graduate | 2027年度入社 | 350000 | 円 | 新卒（大卒） | S-MARUBENI-G2-006@募集要項 初任給 | 月額と推定されるが原文は『初任給』のみ |
| M-MARUBENI-G2-044 | starting_salary_graduate_school | 2027年度入社 | 385000 | 円 | 新卒（院卒） | S-MARUBENI-G2-006@募集要項 初任給 | 月額と推定されるが原文は『初任給』のみ |
| M-MARUBENI-G2-045 | patents_count | 2026-12 | 9 | 件 | gBizINFO表示 | S-MARUBENI-G2-004@特許 | 特許庁情報の二次集約、意匠0件・商標365件 |
| M-MARUBENI-G2-046 | trademarks_count | 2026-12 | 365 | 件 | gBizINFO表示 | S-MARUBENI-G2-004@特許 | 特許庁情報の二次集約 |

## 仮説（全版・全状態 11）

- **H-MARUBENI-G-01** v1 状態=candidate 置換元=- 作成=MARUBENI-general-W1 企業=MARUBENI
  - 主張：丸紅の連結利益の年変動は、少数の大型事業投資（資源・穀物・不動産・リース等）の評価損益・売却益・減損が主導し、定常的な商品取引収益ではない。GC2027期は資本配分規律（還元後FCF黒字）で変動を吸収する設計へ移行している。
  - 予測：FY2026〜FY2027でもセグメント別純利益の前年差の大半が上位1〜2案件の一過性損益で説明される; 還元後FCF（3か年累計）が黒字を維持し、持分比率が低下しない ／ 反証条件：一過性要因を除いた実態純利益の前年差が、報告純利益の前年差の過半を説明する（一過性が主因でない）場合、棄却。
- **H-MARUBENI-G-02** v1 状態=candidate 置換元=- 作成=MARUBENI-general-W1 企業=MARUBENI
  - 主張：提出会社（本体）の人員は約4,200〜4,400人で固定的に管理され、連結人員の増加（M&A・事業会社拡大）は子会社が吸収する。本体は投資管理・グループ機能へ移り、若手は出向・事業会社経験を通じて現場知識を得る。
  - 予測：本体従業員数がFY2026以降も±5%以内にとどまる; 入社10年以内の事業会社出向者数が増加を続ける ／ 反証条件：本体従業員数が連結従業員の増加に比例して10%以上増える、または出向者比率が低下に転じた場合、棄却。
- **H-MARUBENI-G-03** v1 状態=candidate 置換元=- 作成=MARUBENI-general-W1 企業=MARUBENI
  - 主張：社長の出身部門は、その時点の経営課題（財務健全化→エネルギー資源の再編→電力・グリーン→次世代事業・投資管理）に対応して移り変わり、特定の商品部門が定着的に社長を輩出する構造ではない。
  - 予測：次期社長候補の公開略歴は、成長投資マネジメント・バリュークリエーション領域に関与した経験を含む; 過去の社長就任前の役職が当時の主要リスクと関連する ／ 反証条件：2008年以前および次代の社長の出身部門が、特定の1商品部門に偏る（例：4代中3代以上が同一部門）場合、棄却。
- **H-MARUBENI-G-04** v1 状態=candidate 置換元=- 作成=MARUBENI-general-W1 企業=MARUBENI
  - 主張：共同出資会社への営業切り出し（鉄鋼：2001年伊藤忠丸紅鉄鋼）は、低粗利・商品取引型事業の人員と資本を軽くし、残る金属セグメントを資源・リサイクル中心へ寄せる効果を持つが、利益構成への効果は個別に検証が必要。
  - 予測：金属セグメントの提出会社人員・連結人員が小規模にとどまる; 鉄鋼事業関連の利益は持分法利益として小さく安定 ／ 反証条件：金属セグメント利益の過半が鉄鋼製品事業（伊藤忠丸紅鉄鋼）に由来することが示された場合、棄却。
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
- **H-TRG-G-11** v2 状態=registered 置換元=H-MARUBENI-G-03 作成=XFER-general-TRG-W2 企業=MARUBENI,SOJITZ,TOYOTA_TSUSHO
  - 主張：総合商社の社長は、単一商品部門の長としての経歴だけでなく、全社横断機能（経営企画・財務/CFO・デジタル/次世代事業・海外地域統括・海外事業会社トップ）の経験を就任前に経る。
  - 予測：丸紅・双日・豊田通商の次の社長交代で、新社長の略歴に上記の全社横断機能のいずれかが含まれる; 同一商品部門出身の社長が2代連続する例は3社とも生じない ／ 反証条件：次の社長交代のうち2社以上で、全社横断機能の経験を持たない単一部門長が社長となる場合。
  - 改訂理由：原仮説の「社長出身部門はその時点の経営課題に対応して移る」は課題の事後的な割当で任意に解釈でき反証不能。反証可能な部分（全社横断機能経由）を抽出し、双日の過去社長（2007・2012年就任、C-TRG-G-003）と豊田通商（CFAO・CDTO経由）へ広げた。丸紅2019年就任社長は電力・プラント部門長経験が中心で北中米統括を兼ねた点で境界例。
- **H-XG-02** v1 状態=registered 置換元=- 作成=XFER-general-CROSS-W4 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SANKI,KANDENKO,EXEO,MEC,KEPCO,CHUBU,JPOWER,TEPCO
  - 主張：本体（提出会社）人員の連結人員に対する弾性は業種ではなく成長経路で決まる：グループ外からの取り込み（M&A）による連結増加には本体がほぼ反応せず（弾性≈0）、本体が施工・運営を担う内部成長には0.4〜1.2で反応する。グループ内の分社では連結が保存され本体が段差で減る。総合商社・エクシオの非弾性（<0.2）は、成長の大半が子会社層・M&Aで起きることの帰結である。
  - 予測：FY2026〜FY2028に連結+10%以上のM&Aがあった年は、業種を問わず本体人員の変化が±5%以内; 総合建設・空調設備・関電工の長期弾性（境界変更を除く5年以上の窓）は0.3以上を維持; グループ内分社では連結人員の変化が±3%以内（電力・不動産以外の業種を含む） ／ 反証条件：M&A年に本体人員が+10%以上増える例が2件以上出る、または内部成長が主の企業（総合建設・関電工）で長期弾性が0.2未満となる場合。
- **H-XG-04** v1 状態=registered 置換元=- 作成=XFER-general-CROSS-W4 企業=TEPCO,CHUBU,KEPCO,JPOWER,SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU
  - 主張：自己資本比率がショック後に戻る時定数は業種に固有ではなく、ショック後の利益率（内部留保の速度）と外部資本の注入で決まる。利益が数期続けて負の規制業種では、1〜3年での回復は公的資本の注入なしには起きず、注入後の回復は利益の回復と規制上の料金改定に依存する。
  - 予測：次に電力会社で自己資本比率が3pt以上低下した場合、増資なしで3年以内に戻るのは低下後に経常利益が黒字の社に限られる; 総合商社で回復が3年を超える例は、損失が2期以上続いた場合に限られる ／ 反証条件：損失が2期以上続いたのに増資なしで3年以内に自己資本比率が戻る例、または黒字が続いたのに4年以上戻らない例が出る場合。

## 検証（11）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|
| V-TRG-G-005 | H-MARUBENI-G-01 | mixed | True | FY2016-FY2025 | XFER-general-TRG-W2 (opus/high) | 丸紅2020年3月期（未使用期）の損失要因を有報で確認し、伊藤忠FY2016〜FY2025の一過性損益系列へ転用して純利益前年差を一過性/実態に分解（RUN-TRG-G-03）。 | 丸紅2020年3月期の損失は複数の大型投資の減損主導で原仮説と整合。伊藤忠では一過性の前年差が純利益前年差の二乗和の65%を説明するが、一過性主導の年は10年中4年で、反証条件（実態が過半を説明）に該当する年が多数。減益年（FY2020・FY2022）はともに一過性主導で、非対称形なら整合。 | K-TRG-G-09 |
| V-TRG-G-006 | H-MARUBENI-G-02 | supports | True | FY2010-FY2025 | XFER-general-TRG-W2 (opus/high) | 未使用期間（FY2010〜FY2013、FY2016〜FY2020）の提出会社・連結従業員と、3時点の出向者数で検証（RUN-TRG-G-01）。 | 提出会社従業員は4,020〜4,458人（CV 3.0%）、連結変化に対する弾性0.14、Gavilon取得年（連結+17.4%）でも+3.0%。出向比率は28.2%→31.0%→31.9%と上昇。予測・反証条件とも支持側。 |  |
| V-TRG-G-007 | H-MARUBENI-G-03 | inconclusive | False | 2008-2025 | XFER-general-TRG-W2 (opus/high) | 原仮説の反証可能性を点検し、双日・豊田通商の社長経歴と比較。 | 「経営課題に対応して出身部門が移る」は課題を事後に割り当てられるため反証不能。反証条件（4代中3代が同一部門）は満たされず「特定部門の定着なし」は記述として成立するが、n=4で偶然と区別できない。 |  |
| V-TRG-G-008 | H-MARUBENI-G-04 | inconclusive | False | FY2025 | XFER-general-TRG-W2 (opus/high) | 反証条件（金属セグメント利益の過半が伊藤忠丸紅鉄鋼由来か）に必要なデータの有無を点検。 | 金属セグメント利益の持分法内訳（伊藤忠丸紅鉄鋼の取込額）は本タスクで取得できず、判定不能。人員面（金属の提出会社276人・連結528人）は予測と整合するが反証力が低い。 |  |
| V-TRG-G-019 | H-MARUBENI-G-02 | mixed | True | FY2004-FY2025 | XFER-general-TRG-W2 (opus/high) | 転用検証：丸紅の「本体人員固定・連結は子会社が吸収・出向増」を双日・住友商事・豊田通商・伊藤忠へ適用（RUN-TRG-G-01）。 | 弾性<0.2と取得年の本体安定は5社すべてで成立。長期水準は伊藤忠+3.3%・住友商事−5.2%で丸紅と同型、双日+21.0%・豊田通商−10.2%は±5%の固定予測から外れる。出向比率の上昇は丸紅のみで、双日・住友商事・伊藤忠は低下。共通なのは「非弾性」であり「出向拡大」は丸紅固有。 | K-TRG-G-07 |
| V-XG-001 | H-TRG-G-10 | mixed | False | FY2004〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 推定法の感度：RUN-TRG-G-01と同じ5社パネルで、年次回帰の弾性に加え、境界変更を含まない最長窓の長期差分弾性を計算（RUN-XG-01 [A][B]）。 | 年次回帰の傾きは−0.02〜+0.12で登録版の予測（<0.2）と一致し、連結+10%超の年の本体変化は±3%以内。一方、長期差分では丸紅0.26、双日0.39と0.2を超え、伊藤忠0.03、住友商事0.16、豊田通商−0.12。本体人員の長期の伸び（双日+21%）は連結の伸びと一部同方向で、反証条件の判定が推定法に依存する。 | K-XG-003 |
| V-XG-002 | H-TRG-G-10 | contradicts | True | FY2007〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：総合建設5社・空調設備2社・電気通信工事2社・三菱地所・MISIの有報人員（他クラスタの入力と台帳の数値）で、境界変更を含まない窓の長期弾性とM&A年の反応を計算（RUN-XG-01）。 | 非弾性（<0.2）が成り立ったのはエクシオ（0.07、年次0.11）のみ。総合建設0.43〜0.74、空調設備0.56・0.58、関電工1.03（年次0.68）、三菱地所1.16、MISI（2022→2026年4月）約1.8。ただしM&A年（エクシオFY2018、高砂FY2025）は本体の反応がほぼゼロ（0.03・0.20）で、非弾性は業種ではなく成長経路（M&A・子会社層）の性質とみられる（H-XG-02）。 | K-XG-003 |
| V-XG-011 | H-TRG-G-04 | mixed | True | FY2010〜FY2015 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：電力の自己資本比率ショック（東京電力FY2011、中部電力FY2013）と回復を、新規取得の東京電力第91期有報（S-XG-002）と台帳値で検定（RUN-XG-03 [B]）。 | 中部電力は−2.6ptのショックから2年で利益により回復し、時定数1〜3年と整合。東京電力は5.1%から2年でFY2010水準（10.5%）に戻ったが、FY2012の回復は当期純損失△6,853億円の下での機構の1兆円出資によるもので、仮説の反証条件（回復が増資でしか達成されない例）に当たる型。時定数は業種でなく利益の符号と外部資本で決まる（H-XG-04）。 | K-XG-004 |
| V-XG-012 | H-TRG-G-03 | contradicts | True | FY2011〜FY2022 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：電力の損失・大幅減益年（FY2011〜FY2014、FY2021〜FY2022）と回復年（FY2015）の主因を、PWR-W2の記録とRUN-PWR-G-01で点検。 | 電力の損失・回復は燃料費・期ずれ・調整力費用という経常費用の変化で生じ（関電FY2015の回復は経常費用−5,131億円、順位相関−0.56〜−0.65）、一過性損益が主導していない。損失年の一過性主導という非対称性は電力に転用できない。 | K-XG-005 |
| V-XG-013 | H-TRG-G-05 | mixed | True | FY2011〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：外部ショック期の損失の同期性を、電力（燃料・原子力停止）と総合建設（資材・労務費）で点検。 | 電力ではFY2011〜FY2012に東電・関電・中部が同時に経常損失（外部ショックへの同期）で同期性は成立。総合建設のトラフはFY2021〜FY2024に分散（大林FY2021、竹中FY2022、清水・大成FY2023、鹿島FY2024）し、同じコスト局面でも時期は社で1〜3年ずれた。同期性は外部ショックの種類（価格の即時転嫁か固定価格の消化か）で変わる。 |  |
| V-XG-022 | H-TRG-G-11 | supports | True | 2005〜2026 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：社長が就任前に全社横断機能（経営企画・財務・デジタル・海外統括）を経るかを、三菱地所（RED）と三機（HVC）の社長経歴で点検。 | 三菱地所の歴代社長は海外事業部門担当（木村）、経理・総務・経営企画（杉山）、ロックフェラーグループ社（中島）と全社横断・海外統括の経歴を持つ。三機の2026年社長は三井物産出身で当社のデジタル改革推進副本部長を経た。少数事例で予測と整合。 |  |

## 転用（19）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|
| X-TRG-G-001 | H-MARUBENI-G-01 | MARUBENI | ITOCHU | partially_supported | V-TRG-G-005 | 伊藤忠は一過性損益を会社定義で開示しており分解可能。一過性主導は10年中4年（減益年は2/2で一過性主導）。非対称形（H-TRG-G-03）としてのみ転用可能。 |
| X-TRG-G-003 | H-SUMITOMO_CORP-G-01 | SUMITOMO_CORP | MARUBENI | partially_supported | V-TRG-G-013 | 丸紅FY2019の低下（−5.1pt）は当期損失・包括損益マイナスが原因で、投資ではない。回復は3年。 |
| X-TRG-G-006 | H-MARUBENI-G-02 | MARUBENI | ITOCHU | supported | V-TRG-G-019 | 本体非弾性・取得年安定は成立。出向比率は29.2→27.2%で低下し、出向増の部分は不適用。 |
| X-TRG-G-007 | H-MARUBENI-G-02 | MARUBENI | SUMITOMO_CORP | partially_supported | V-TRG-G-019 | 本体非弾性は成立、出向比率は35.8→33.2%で低下。連結人員の伸び自体が小さい（+9%）ため検定力が低い。 |
| X-TRG-G-008 | H-MARUBENI-G-02 | MARUBENI | TOYOTA_TSUSHO | partially_supported | V-TRG-G-019 | 非弾性は成立。本体は−10.2%で「固定」より減少寄り。人員が出向者除く就業人員で定義が異なる。 |
| X-TRG-G-009 | H-MARUBENI-G-02 | MARUBENI | SOJITZ | partially_supported | V-TRG-G-019 | 非弾性は成立するが本体就業人員は+21%（2011→2026）と増加、出向比率は30.1→21.5%に低下。再建後の採用回復という固有要因。 |
| X-TRG-G-011 | H-SUMITOMO_CORP-G-02 | SUMITOMO_CORP | MARUBENI | partially_supported | V-TRG-G-014 | 丸紅FY2019の減損は2010年代の大型投資で形は一致。ただし市況ショック年への同期が強く、遅れの独立性は未確認。 |
| X-TRG-G-013 | H-SOJITZ-G-03 | SOJITZ | MARUBENI | partially_supported | V-TRG-G-007 | 丸紅の社長も財務・CDIO等の全社横断機能経由が多いが、2019年就任社長は電力部門長中心。H-TRG-G-11として再定式化。 |
| X-XG-001 | H-TRG-G-10 | TRG | GCN | refuted | V-XG-002 | 総合建設5社の長期弾性0.43〜0.74。本体が施工主体で、内部成長に本体人員が追随する。 |
| X-XG-002 | H-TRG-G-10 | TRG | HVC | refuted | V-XG-002 | 三機0.56、高砂0.58。ただし高砂のM&A年（FY2025）は0.20で、M&A分には非弾性。 |
| X-XG-003 | H-TRG-G-10 | TRG | EIC | partially_supported | V-XG-002 | エクシオ0.07（M&A・子会社層成長）は成立、関電工1.03（本体主導の内部成長）は不成立。 |
| X-XG-004 | H-TRG-G-10 | TRG | RED | refuted | V-XG-002 | 三菱地所FY2007→FY2025で1.16（本体就業人員の伸びが連結を上回る）。 |
| X-XG-005 | H-TRG-G-10 | TRG | TRS | refuted | V-XG-002 | MISIは2022→2026年4月で連結+7.5%、単体+13.6%（約1.8）。兼松は連結がほぼ横ばいで判定不能。 |
| X-XG-024 | H-TRG-G-04 | TRG | PWR | partially_supported | V-XG-011 | 中部は成立、東京電力は公的資本注入による回復。 |
| X-XG-025 | H-TRG-G-03 | TRG | PWR | refuted | V-XG-012 | 損失は経常費用（燃料）主導。 |
| X-XG-026 | H-TRG-G-05 | TRG | PWR | partially_supported | V-XG-013 | 同期性は成立、減損主導ではない。 |
| X-XG-027 | H-TRG-G-05 | TRG | GCN | partially_supported | V-XG-013 | 同一局面だが時期は1〜3年分散。 |
| X-XG-040 | H-TRG-G-11 | TRG | RED | supported | V-XG-022 | 三菱地所の社長は全社横断機能を経る。 |
| X-XG-041 | H-TRG-G-11 | TRG | HVC | supported | V-XG-022 | 三機の現社長はデジタル改革推進を経由。 |

## 反例（5）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-TRG-G-07 | H-MARUBENI-G-02 | SOJITZ | MARUBENI,SOJITZ | returned | MARUBENI-general-validation,SOJITZ-general-validation | 双日の本体就業人員は2011→2026年に+21%と増加し、出向比率は30.1%→21.5%へ低下。丸紅型の「本体固定・出向拡大」はクラスタ共通ではない（非弾性のみ共通）。 |
| K-TRG-G-09 | H-MARUBENI-G-01 | ITOCHU | MARUBENI | returned | MARUBENI-general-validation | 伊藤忠FY2016〜FY2025で、一過性損益の変化が実態の変化を上回った年は10年中4年で、増益年の多くは実態主導。 |
| K-XG-003 | H-TRG-G-10 | 丸紅・双日の長期差分（RUN-XG-01）と他クラスタ | SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU | returned | SOJITZ-general-validation,MARUBENI-general-validation,TOYOTA_TSUSHO-general-validation,SUMITOMO_CORP-general-validation,ITOCHU-general-validation | 年次回帰の弾性は5社とも0.2未満だが、長期差分（FY2005→FY2025、FY2010→FY2025）では丸紅0.26、双日0.39と0.2を超える。登録版の反証条件「弾性値が0.2以上となる社が出る」は推定法（年次か長期か）で結論が変わる。加えて、総合建設・空調設備・関電工・三菱地所では弾性0.43〜1.16で、非弾性は商社に固有の成長経路（M&A・子会社層）の帰結である。反証条件の推定法を固定し、M&A年と内部成長年を分けて再検定すること。 |
| K-XG-004 | H-TRG-G-04 | 東京電力FY2010〜FY2013（S-XG-002） | SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU | returned | SOJITZ-general-validation,MARUBENI-general-validation,TOYOTA_TSUSHO-general-validation,SUMITOMO_CORP-general-validation,ITOCHU-general-validation | 東京電力の連結自己資本比率は10.5%→5.1%（FY2011）から2年でFY2010水準に戻ったが、FY2012の純資産増加は当期純損失△6,853億円の下で機構の1兆円出資（増資）により生じた。「回復は主に利益蓄積」という機構は、損失が続く規制業種では成り立たず、回復の時定数は業種固有ではなく利益の符号と外部資本で決まる（H-XG-04）。商社の回復事例でも、回復期の市況（利益率）を条件として明示すること。 |
| K-XG-005 | H-TRG-G-03 | 旧一電の損失・回復年（FY2011〜FY2015、FY2021〜FY2022） | SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU | returned | SOJITZ-general-validation,MARUBENI-general-validation,TOYOTA_TSUSHO-general-validation,SUMITOMO_CORP-general-validation,ITOCHU-general-validation | 電力の大幅減益・損失年は燃料費・期ずれ・調整力費用という経常費用の変化で生じ、一過性損益が主導していない（関電FY2015の回復は経常費用−5,131億円）。損失の一過性主導という非対称性は、資産（出資）の評価損が損益変動の主経路である業態に限られる適用条件付きの仮説であることを明示すること。 |
