# 証拠パック｜KANEMATSU｜equipment（正本台帳からの自動生成・引用は各レコードIDで行う）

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

## 資料（5）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-007 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2001-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 8020.T (Kanematsu Corporation) | https://query1.finance.yahoo.com/v8/finance/chart/8020.T?range=max&interval=1mo&events=div,split |
| S-KANEMATSU-E-001 | securities_report | 兼松株式会社（EDINET E02506） | 2025-06-26 | FY2024 (2024-04〜2025-03) | partial |  | 兼松株式会社 有価証券報告書 第131期（2024-04-01〜2025-03-31） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100W7BP.pdf |
| S-KANEMATSU-E-002 | securities_report | 兼松株式会社（EDINET E02506） | 2015 | FY2014 (2014-04〜2015-03) | partial |  | 兼松株式会社 有価証券報告書 第117期〜（2014-04〜2015-03、平成27年3月期） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100531W.pdf |
| S-KANEMATSU-E-003 | company_web | 兼松株式会社 | None | 2026-12時点の公開ページ | partial |  | 兼松株式会社 事業紹介ページ | https://www.kanematsu.co.jp/business/ |
| S-KANEMATSU-E-004 | other | edinetdb.jp | None | 1971-2024 | metadata_only |  | 兼松エンジニアリング株式会社 の沿革（EDINET DB、検索結果の要約のみ） | https://edinetdb.jp/company/E01721/history |

## 査読記録の範囲と限界（4）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-KANEMATSU-E-001 | S-KANEMATSU-E-001 | partial | 約185頁のうち未読が多い（財務諸表注記、ガバナンス、役員経歴詳細、リスク全文）。空調・換気等の語は全文grepで0件だが、画像化文字や表記揺れの漏れは排除できない。設備担当部署・資格者数の記載は確認できず。 |
| R-KANEMATSU-E-002 | S-KANEMATSU-E-002 | partial | 1990年代の事業再構築の詳細（撤退・売却の個別案件）は沿革に1999年5月『構造改革計画』の一行のみで、内容は未確認。それ以前の年次の有報は未取得。 |
| R-KANEMATSU-E-003 | S-KANEMATSU-E-003 | excerpt | 各事業部の個別ページ、サステナビリティ・ESGデータ、組織図、採用ページは未取得。kanematsu-sustech.comは接続不能（HTTP 000）。 |
| R-KANEMATSU-E-004 | S-KANEMATSU-E-004 | metadata | ページ自体は開いていない。兼松株式会社との資本関係は未確認。名称の類似による混同防止のための記録。 |

## 主張（31）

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

## 数値（19）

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

## 仮説（全版・全状態 4）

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

## 検証（0）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|

## 転用（0）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|

## 反例（0）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
