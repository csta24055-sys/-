# 証拠パック｜TOYOTA_TSUSHO｜equipment（正本台帳からの自動生成・引用は各レコードIDで行う）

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

## 資料（10）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-008 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 8015.T (Toyota Tsusho Corporation) | https://query1.finance.yahoo.com/v8/finance/chart/8015.T?range=max&interval=1mo&events=div,split |
| S-TOYOTA_TSUSHO-E-001 | securities_report | 豊田通商株式会社（EDINET） | 2026-06-18 | FY2025 (2025-04〜2026-03) | partial |  | 豊田通商 有価証券報告書 第105期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YD8J.pdf |
| S-TOYOTA_TSUSHO-E-002 | securities_report | 豊田通商株式会社（EDINET） | None | FY2020 (2020-04〜2021-03) | partial |  | 豊田通商 有価証券報告書 第100期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100LJ65.pdf |
| S-TOYOTA_TSUSHO-E-003 | securities_report | 豊田通商株式会社（EDINET） | 2026-11-12 | FY2026中間 (2026-04〜2026-09) | partial |  | 豊田通商 半期報告書 第106期中 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100ZFDD.pdf |
| S-TOYOTA_TSUSHO-E-004 | integrated_report | 豊田通商株式会社 | 2026 | FY2025 (2025-04〜2026-03) | partial |  | 豊田通商 統合報告書 2026（Integrated Report 2026） | https://www.toyota-tsusho.com/ir/library/integrated-report/pdf/ar2026_all.pdf |
| S-TOYOTA_TSUSHO-E-005 | recruitment | 豊田通商グループ（HRMOS掲載） | None | 2026-12時点の募集 | full |  | 豊田通商グループ 求人：【エネ・ビジョン】プラントエンジニア（名古屋／千種区） | https://hrmos.co/pages/toyota-tsusho-grp/jobs/ENV_001 |
| S-TOYOTA_TSUSHO-E-006 | recruitment | 豊田通商株式会社（HRMOS掲載） | None | 2026-12時点の募集 | full |  | 豊田通商 求人：グリーンインフラ本部 ボデー機械部 接合・工場営業グループ | https://hrmos.co/pages/toyota-tsusho/jobs/4025 |
| S-TOYOTA_TSUSHO-E-007 | company_web | 豊田通商株式会社 | 2017-11-06 | 2017-11時点 | full |  | 愛媛県初の木質バイオマス発電所を竣工（プレスリリース） | https://www.toyota-tsusho.com/press/detail/171106_004049.html |
| S-TOYOTA_TSUSHO-E-008 | corporate_history | 豊田通商株式会社 | None | 1920〜2006（トーメン沿革） | full |  | Tomen's History (Toyota Tsusho English site) | https://www.toyota-tsusho.com/english/company/history_tomen.html |
| S-TOYOTA_TSUSHO-E-009 | other | the-shashi.com | None | 2000〜2006 | metadata_only |  | 経営再建中のトーメンとの統合——資本提携から吸収合併への総合商社化（解説記事） | https://the-shashi.com/tse/8015/decisions/tomen-merger-2006/ |

## 査読記録の範囲と限界（9）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-TOYOTA_TSUSHO-E-001 | S-TOYOTA_TSUSHO-E-001 | partial | 全文は未読（財務諸表注記の大部分、役員経歴の詳細、リスク全項目は未精読）。空調・換気・熱供給等のキーワードgrepは0件（抽出テキスト範囲）。会社自己開示で独立性は低い。 |
| R-TOYOTA_TSUSHO-E-002 | S-TOYOTA_TSUSHO-E-002 | partial | 全体は読んでいない。気候変動・主要設備等は未精読。ページ番号は未確定のため節名で記録。 |
| R-TOYOTA_TSUSHO-E-003 | S-TOYOTA_TSUSHO-E-003 | partial | 30頁のうち該当箇所のみ。財務情報は未精読。 |
| R-TOYOTA_TSUSHO-E-004 | S-TOYOTA_TSUSHO-E-004 | partial | PDFが多段組で抽出テキストが崩れ、頁番号を確定できない。全文精読ではない。空調・換気・熱供給・ZEB・ホールライフカーボン・電気集塵のgrepは0件。 |
| R-TOYOTA_TSUSHO-E-005 | S-TOYOTA_TSUSHO-E-005 | full | 求人票であり実態を代表しない。募集背景は会社側の主張。募集時点は2026-12。 |
| R-TOYOTA_TSUSHO-E-006 | S-TOYOTA_TSUSHO-E-006 | full | 求人票であり実態を代表しない。対象は車両工場向け生産設備で建築設備ではない。 |
| R-TOYOTA_TSUSHO-E-007 | S-TOYOTA_TSUSHO-E-007 | full | 2017年時点で古い。現在の株主構成・規模は未確認。 |
| R-TOYOTA_TSUSHO-E-008 | S-TOYOTA_TSUSHO-E-008 | full | 英語版沿革の要約表で詳細背景は不明。 |
| R-TOYOTA_TSUSHO-E-009 | S-TOYOTA_TSUSHO-E-009 | metadata | 本体未取得のため主張の根拠には採用しない（参考）。 |

## 主張（40）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-TOYOTA_TSUSHO-E-001 | fact | 1936〜1956 | connections | 豊田通商は1948年7月に日新通商株式会社として設立され（豐田産業の商事部門を継承）、1956年7月に商号を豐田通商に変更した。 | S-TOYOTA_TSUSHO-E-001@p.4 【沿革】(support) | 創業前史（豊田産業・トヨタ金融）は有報の要約記載のみ。 |
| C-TOYOTA_TSUSHO-E-002 | fact | 2000〜2006 | connections,people_roles | 豊田通商は2000年4月に加商㈱と合併、2000年11月にトーメン及び同社子会社の鉄鋼部門営業の一部を譲り受け、2006年4月にトーメンと合併した。 | S-TOYOTA_TSUSHO-E-001@p.4 【沿革】(support); S-TOYOTA_TSUSHO-E-008@沿革表 2000/2003/2006(support) | 合併後に旧トーメンのどの事業が設備関連事業を担ったかは本研究では未確認。 |
| C-TOYOTA_TSUSHO-E-003 | fact | 2012〜2016 | connections | 2012年12月にCFAO SASの株式を買収し、2016年12月に完全子会社化した。CFAOはアフリカ本部の主要関係会社として記載される。 | S-TOYOTA_TSUSHO-E-001@p.4 【沿革】 / p.5 事業の内容(support) | CFAOの建築設備・施設関連事業の有無は未確認。 |
| C-TOYOTA_TSUSHO-E-004 | fact | 2026-03-31 | connections | トヨタ自動車㈱は「その他の関係会社」で、議決権の被所有割合は21.8%（うち間接0.1%）、大株主第1位（21.69%）である。連結子会社ではない。 | S-TOYOTA_TSUSHO-E-001@p.8 関係会社の状況 / p.42 大株主の状況(support) | 実質支配の有無の判断は会計上の記載に依存。他の大株主（豊田自動織機等）の比率は未転記。 |
| C-TOYOTA_TSUSHO-E-005 | fact | FY2025 | connections | 豊田通商グループの収益のうちトヨタ自動車㈱グループへの収益比率は20.0%で、同社グループへの依存が事業等のリスクとして開示されている。 | S-TOYOTA_TSUSHO-E-001@p.29 事業等のリスク④特定の販売先への依存(support) | FY2025の比率のみ。長期推移は未取得。 |
| C-TOYOTA_TSUSHO-E-006 | fact | 2026-03-31 | connections,people_roles | 当社グループは当社及び連結子会社815社・持分法適用会社227社で構成され、メタル＋、サーキュラーエコノミー、サプライチェーン、モビリティ、グリーンインフラ、デジタルソリューション、ライフスタイル、アフリカの8営業本部で事業を区分している。 | S-TOYOTA_TSUSHO-E-001@p.5 【事業の内容】(support) | 区分は営業本部単位で建築設備に専業の本部はない。 |
| C-TOYOTA_TSUSHO-E-007 | inference | FY2025 | connections,hvac_air,thermal | 有報の事業区分・主な関係会社欄および統合報告書の抽出テキストに、空調・換気・熱供給・ZEB・ホールライフカーボン・電気集塵・地域冷暖房を事業として掲げる記載は確認できなかった（グリーンインフラ本部は製造・物流設備、建設機械、再エネ発電等、サプライチェーン本部に「環境ソリューション」、ライフスタイル本部に「建築・住宅資材、オフィス家具」）。 | S-TOYOTA_TSUSHO-E-001@pp.5-6 事業の内容 / 全文キーワード検索0件(context); S-TOYOTA_TSUSHO-E-004@全文キーワード検索0件（多段組で抽出欠落の可能性）(context) | 未検出は不存在を意味しない。子会社内の個別案件は有報に現れない可能性。 |
| C-TOYOTA_TSUSHO-E-008 | fact | FY2025 | connections,energy | グリーンインフラ本部は自動車産業を中心とした製造・物流設備、部品・工具類、建設機械等、風力・太陽光・水力・地熱・バイオマス等の再エネ発電、バイオ燃料・水素・LNG、カーボンクレジット、電力・空港・港湾等のインフラ事業を扱い、主な関係会社に㈱ユーラスエナジーホールディングス、㈱豊通マシナリー、豊田通商マリンフューエル㈱が記載される。 | S-TOYOTA_TSUSHO-E-001@p.5 【事業の内容】(support) | 従業員3,081人（FY2025）で連結の約4%。 |
| C-TOYOTA_TSUSHO-E-009 | fact | FY2025 | connections | サプライチェーン本部の事業内容には「テクノパーク、空港運営、環境ソリューション」等が含まれる。具体的な環境ソリューションの内容（空気・熱・水等）は有報から特定できない。 | S-TOYOTA_TSUSHO-E-001@p.5 【事業の内容】(support) | 「環境ソリューション」の定義が不明で設備工学上の意味は未確認。 |
| C-TOYOTA_TSUSHO-E-010 | fact | FY2025 | connections | ライフスタイル本部の事業内容には建築・住宅資材、オフィス家具、ホテルレジデンス事業、総合病院事業が含まれ、関係会社にPT. Toyota Tsusho Real Estate Cikarang（インドネシア）が挙がる。 | S-TOYOTA_TSUSHO-E-001@p.5 【事業の内容】(support) | これらの施設の空調・設備仕様や所有・運営形態は未確認。 |
| C-TOYOTA_TSUSHO-E-011 | fact | FY2020, FY2025 | hvac_air,people_roles,energy | 有報の【研究開発活動】は第105期（FY2025）・第100期（FY2020）ともに「特記すべき事項はありません」であり、設備・環境技術の自社研究開発組織・研究所報は有報上は確認されない。 | S-TOYOTA_TSUSHO-E-001@p.38 【研究開発活動】(support); S-TOYOTA_TSUSHO-E-002@【研究開発活動】(support) | 有報の記載であり、事業部門・子会社の技術検討や外部委託は含まれない。 |
| C-TOYOTA_TSUSHO-E-012 | fact | FY2020, FY2025 | energy,connections | 設備投資額（使用権資産含む）はFY2025が224,934百万円、FY2020が143,970百万円で、いずれも主に風力発電関連施設への投資とされる。 | S-TOYOTA_TSUSHO-E-001@p.39 【設備投資等の概要】(support); S-TOYOTA_TSUSHO-E-002@設備投資等の概要(support) | 投資のうち建築設備相当（空調・熱源等）の内訳は開示されない。 |
| C-TOYOTA_TSUSHO-E-013 | fact | 2026-03-31 | connections,thermal | 提出会社の主要設備は本社（名古屋）、東京本社、シンフォニー豊田ビルのオフィスビルで、いずれも賃借であり、年間賃借料はそれぞれ1,678百万円、2,715百万円、1,119百万円である。 | S-TOYOTA_TSUSHO-E-001@p.39 【主要な設備の状況】（１）提出会社(support) | 賃貸人（ビル所有者）の特定や建物の環境性能は未確認。 |
| C-TOYOTA_TSUSHO-E-014 | fact | 2026-03-31 | energy,connections | 国内子会社の主要設備の上位は風力・太陽光発電設備及び風力送電設備（合同会社道北風力の機械装置帳簿価額81,840百万円等）で、建築物ではなく発電・送電設備が資産の中心である。 | S-TOYOTA_TSUSHO-E-001@p.39 【主要な設備の状況】（２）国内子会社(support) | 一部のみ抽出。他の子会社の工場・倉庫設備は海外子会社欄にも記載。 |
| C-TOYOTA_TSUSHO-E-015 | fact | 2026-03 | energy,people_roles | 気候変動のガバナンスとして、社長を議長とするカーボンニュートラル推進会議が毎月開催され、事務局はカーボンニュートラル推進部（2022年4月設置）である。省エネ目標達成状況・法令対応は副社長が議長の安全・環境会議（年1回）で審議される。 | S-TOYOTA_TSUSHO-E-001@p.13 気候変動（a）ガバナンス(support) | 会議体の存在を示すのみで議論内容・実効性は不明。 |
| C-TOYOTA_TSUSHO-E-016 | fact | FY2025 | energy,people_roles,wlc | 社内カーボンプライシング制度を導入し、GHG削減の進捗を各営業本部の業績に反映し、取締役（社外除く）及び営業本部CEOの報酬に反映している。2025年度からCN／CE関連の取組をライン部長の人事評価指標にも反映した。 | S-TOYOTA_TSUSHO-E-001@p.13 / p.18 気候変動(support) | 価格水準・反映比率は有報では確認できない。 |
| C-TOYOTA_TSUSHO-E-017 | fact | 2026-03 | wlc,energy | 投融資委員会等に上げられた一定要件以上の案件はカーボンニュートラルに関する事前評価が必須で、投資に伴うScope1・2排出量の増加とその削減方法、Scope3の削減効果、社会のGHG削減貢献が確認される。 | S-TOYOTA_TSUSHO-E-001@p.18 リスク管理（投融資案件）(support) | 「一定要件」の閾値と、評価にLCA/WLC手法が使われるかは未確認。 |
| C-TOYOTA_TSUSHO-E-018 | fact | 2019〜2050 | energy,wlc | 2030年までに2019年比でScope1・2を50%、Scope3を27.5%削減し、2050年にバリューチェーン全体（Scope1+2+3）の実質ネットゼロを目指す。 | S-TOYOTA_TSUSHO-E-001@p.18 指標及び目標(support) | 目標は会社の意図の表明であり達成を意味しない。2019年基準値は本研究で未取得。 |
| C-TOYOTA_TSUSHO-E-019 | fact | FY2025 | energy,thermal | FY2025のScope1は499千t-CO2、Scope2はロケーション基準385千t-CO2・マーケット基準250千t-CO2で、Scope1+2はロケーション基準884千t-CO2、マーケット基準749千t-CO2（第三者保証取得済みの確定値と記載）。 | S-TOYOTA_TSUSHO-E-001@p.19 GHG排出量データ(support) | 電力・燃料別内訳、拠点別（オフィス/工場/発電/物流）内訳は未取得。 |
| C-TOYOTA_TSUSHO-E-020 | fact | FY2025 | wlc,energy,connections | FY2025のScope3合計は113,024千t-CO2で、カテゴリー1（購入した製品・サービス）70,832千、カテゴリー11（販売した製品の使用）35,038千、カテゴリー2（資本財）538千、カテゴリー15（投資）903千t-CO2。 | S-TOYOTA_TSUSHO-E-001@p.19 Scope3排出量(support) | カテゴリー別の商品内訳（鋼材・化学品・燃料等）は未取得。カテゴリー11の対象製品は未確認。 |
| C-TOYOTA_TSUSHO-E-021 | inference | FY2025 | wlc,energy | Scope3合計（113,024千t）はScope1+2（884千t、ロケーション基準）の約128倍であり、排出の大半は自社の設備運用ではなく取り扱い商品・購入品・販売製品の使用側にある。 | S-TOYOTA_TSUSHO-E-001@p.19（比の算出は研究者）(support) | Scope3は算定境界・原単位の不確実性が大きく、比率は目安。 |
| C-TOYOTA_TSUSHO-E-022 | fact | 2026-03 | energy,people_roles | ISO14001を取得し、3年に1度、国内外の連結子会社を対象に本社による環境内部監査を実施している。 | S-TOYOTA_TSUSHO-E-001@p.18 リスク管理(support) | 認証範囲と監査結果は未確認。 |
| C-TOYOTA_TSUSHO-E-023 | fact | 2026〜2027 | connections,energy,hvac_air,thermal | 北海道稚内市で風力発電由来のグリーンデータセンター事業「宗谷グリーンデータセンターI」を、ユーラスエナジーグループの樺岡ウインドファームに隣接して建設し、直結の「生グリーン電力」を供給する計画で、2026年4月着工・2027年中の本格稼働を目指す（半期報告書では2026年7月に立柱式、2027年度中の稼働開始）。 | S-TOYOTA_TSUSHO-E-001@pp.34-35 事業の状況（Ⅵ）デジタルソリューション(support); S-TOYOTA_TSUSHO-E-003@p.4/30 （Ⅵ）デジタルソリューション(support) | 冷却方式、受電容量（MW）、PUE、顧客・テナント、投資額は取得資料に記載がない。 |
| C-TOYOTA_TSUSHO-E-024 | fact | FY2025〜FY2027 | connections,people_roles | 統合報告書は、風力発電所とデータセンターを直結し、グリーン電力のみでサーバーを稼働させる国内初の取り組みで、デジタルソリューション本部とグリーンインフラ本部に属するグループ会社（ユーラスエナジーHD）の共創で進めていると述べ、部門横断ビジネスの創出を課題とする。 | S-TOYOTA_TSUSHO-E-004@社長メッセージ/事業戦略（頁未確定）(support) | 発言の主体（役員名）は本研究では特定していない。 |
| C-TOYOTA_TSUSHO-E-025 | inference | 2026 | hvac_air,thermal,connections | 取得した有報・半期報告書・統合報告書の抽出テキストには、宗谷グリーンデータセンターIの冷却・空調方式、PUE、排熱利用に関する記述は確認できなかった。 | S-TOYOTA_TSUSHO-E-001@pp.34-35 / キーワード検索(context); S-TOYOTA_TSUSHO-E-004@キーワード検索(context) | 未公表か、取得範囲外の資料（プレスリリース等）にある可能性がある。 |
| C-TOYOTA_TSUSHO-E-026 | fact | FY2025 | energy,connections | グリーンインフラ本部は再エネを「つくる」機能と蓄電所・エネルギーマネジメントによる「集め、整え、届ける」機能の一体強化を掲げ、㈱ユーラスエナジーホールディングスは2025年4月にテラスエナジー㈱と統合して国内で風力・太陽光の発電容量No.1の事業者になったと有報が記載する。 | S-TOYOTA_TSUSHO-E-001@p.34 事業の状況（Ⅴ）グリーンインフラ(support); S-TOYOTA_TSUSHO-E-004@グリーンインフラ本部ページ(support) | 発電容量値（GW）や蓄電所規模は本研究で未確認。 |
| C-TOYOTA_TSUSHO-E-027 | fact | 1987〜2022 | connections,energy | トーメンは1987年に電力供給事業と米国での風力発電を開始し、2001年に電力事業の一部をTomen Power Holdings（現ユーラスエナジーホールディングス）に分割した。豊田通商は2012年1月にユーラスの株式を追加取得し、2022年8月に完全子会社化した。 | S-TOYOTA_TSUSHO-E-008@沿革表 1987/2001(support); S-TOYOTA_TSUSHO-E-001@p.4 【沿革】2012年1月・2022年8月(support) | 2006年合併とユーラスの関係（合併による承継の直接証拠）は本研究では未確認。 |
| C-TOYOTA_TSUSHO-E-028 | fact | 2017 | connections,hvac_air,thermal,energy,people_roles | 株式会社エネ・ビジョン（2002年3月設立、名古屋市）は豊田通商グループ会社として、コージェネレーション設備及び省エネルギー設備の提案・設計・施工・メンテナンスを事業とする。2017年時点の株主は豊田通商56.5%、ヤンマー26.1%、㈱豊通マシナリー8.7%、東邦瓦斯8.7%、従業員32名。 | S-TOYOTA_TSUSHO-E-007@エネ・ビジョンの概要(support) | 現在の資本構成・連結範囲・規模は未確認。有報の主な関係会社欄にはエネ・ビジョンは出てこない。 |
| C-TOYOTA_TSUSHO-E-029 | fact | 2026-12 | people_roles,hvac_air,energy | エネ・ビジョンの求人（2026年12月時点）は、省エネプラント設備の施工管理（設計・積算・書類作成から現場の施工管理、顧客協議、進捗・安全・品質管理）を担う技術部配属のプラントエンジニアで、技術部は18人（管理職5、建築士1、CADオペレーター1、現場担当30〜40代10人等）と記載される。 | S-TOYOTA_TSUSHO-E-005@募集背景・職務・組織構成(support) | 求人は特定時点・特定職種のみ。事業の収益規模や設備種別（空調か熱源か）は不明。 |
| C-TOYOTA_TSUSHO-E-030 | fact | 2026-12 | people_roles,hvac_air | 同求人は業界未経験・第2新卒を歓迎し、歓迎資格に電気工事施工管理技士または管工事施工管理技士（2級以上）を挙げ、入社後はOJTリーダー同行で4〜5件の案件を経験した後に専任担当となる。1案件は半年〜1年で複数並行しないと記載される。 | S-TOYOTA_TSUSHO-E-005@求める人物像・入社後の流れ(support) | 「管工事施工管理技士」は空調衛生設備工事に関わる国家資格だが、実際の担当設備は求人から特定できない。 |
| C-TOYOTA_TSUSHO-E-031 | fact | 2026 | people_roles | 同求人は予定年収400〜700万円、モデル年収は32〜35歳で約600〜750万円、37〜46歳で約850〜950万円と記載する。本体の提出会社平均年間給与は14,213,845円（平均43.0歳・勤続16.7年）である。 | S-TOYOTA_TSUSHO-E-005@給与(support); S-TOYOTA_TSUSHO-E-001@p.81 従業員の状況(support) | 子会社と提出会社は法人・職種・年齢構成が異なり単純比較不可。 |
| C-TOYOTA_TSUSHO-E-032 | fact | 2017 | energy,thermal,connections | エネ・ビジョンの100%出資子会社である合同会社えひめ森林発電が愛媛県松山市で松山バイオマス発電所（12.5MW、年間予定電力量約87,000MWh、受電会社は小売電気事業者）を2017年11月に竣工した。 | S-TOYOTA_TSUSHO-E-007@発電所の概要(support) | 稼働実績（利用率・熱利用の有無）は未確認。排熱の利用記載はなし。 |
| C-TOYOTA_TSUSHO-E-033 | fact | FY2025, 2017 | connections,people_roles | ㈱豊通マシナリーは有報上グリーンインフラ本部の主な関係会社（100%子会社）で、取引内容は「機械器具の販売、仕入及びエンジニアリング業務委託」と記載され、エネ・ビジョンの株主の一つ（2017年時点8.7%）でもある。 | S-TOYOTA_TSUSHO-E-001@p.6 【関係会社の状況】(support); S-TOYOTA_TSUSHO-E-007@株主構成(support) | 豊通マシナリーの扱う機械が建築設備に及ぶかは未確認。 |
| C-TOYOTA_TSUSHO-E-034 | fact | 2026-12 | people_roles,connections | グリーンインフラ本部ボデー機械部の求人は、国内外の車両工場向け生産設備の調達・物流・据付（SV派遣）と技術者派遣を扱い、キャリアパス例は豊田支店で海外向け営業を3〜4年、海外現法またはエンジニアリング会社へ出向（3〜5年）、帰国後グループリーダーとされる。対象は車両生産設備であり、建築設備ではない。 | S-TOYOTA_TSUSHO-E-006@仕事内容・キャリアパス(support) | この職種を設備工学的な空調・熱環境の担当とみなす根拠はなく、非関連と整理する。 |
| C-TOYOTA_TSUSHO-E-035 | fact | FY2020, FY2025 | people_roles,connections | FY2025の連結従業員数は74,927人（アフリカ20,879、サプライチェーン13,961、モビリティ12,264、グリーンインフラ3,081、デジタルソリューション4,835、ライフスタイル4,043、サーキュラーエコノミー8,435、メタル＋4,437、その他2,992）で、提出会社は2,466人（平均43.0歳、勤続16.7年）である。FY2020は連結64,402人、うち旧「機械・エネルギー・プラントプロジェクト」2,945人、提出会社2,692人。 | S-TOYOTA_TSUSHO-E-001@p.81 従業員の状況(support); S-TOYOTA_TSUSHO-E-002@従業員の状況（セグメント別）(support) | セグメント名称が変更されており（FY2020とFY2025）単純連続比較は不可。 |
| C-TOYOTA_TSUSHO-E-036 | inference | 2026 | people_roles | 取得した有報・統合報告書・求人票の範囲では、建築設備士・エネルギー管理士等を本体の採用・配置要件や育成制度として明示した記載は確認できず、管工事・電気工事施工管理技士の記載はグループ会社エネ・ビジョンの求人に限られる。 | S-TOYOTA_TSUSHO-E-001@キーワード検索(context); S-TOYOTA_TSUSHO-E-005@求める人物像(support) | 本体の採用ページ・研修制度・資格補助の全体は未取得。 |
| C-TOYOTA_TSUSHO-E-037 | fact | FY2024〜FY2025 | connections | 豊田通商はトヨタ不動産㈱の株式をその他の包括利益を通じて公正価値で測定する資本性金融商品として保有し（2026年3月末56,550百万円、2025年3月末55,361百万円）、投資不動産の帳簿価額は2025年3月末23,974百万円から2026年3月末9,851百万円に減少した（13,733百万円を売却目的資産へ振替）。 | S-TOYOTA_TSUSHO-E-001@p.115 資本性金融商品 / p.133 投資不動産(support) | 取引関係維持目的の保有とされ、トヨタ不動産の開発物件の設備仕様への関与は確認できない。 |
| C-TOYOTA_TSUSHO-E-038 | fact | FY2025 | connections | ライフスタイル本部の当期利益（親会社所有者帰属）は国内不動産事業における一過性利益等により前期を54億円（34.6%）上回る207億円となった。 | S-TOYOTA_TSUSHO-E-001@p.36 業績（Ⅶ）ライフスタイル(support) | 対象不動産の種類・設備性能は不明。一過性利益で恒常的価値ではない。 |
| C-TOYOTA_TSUSHO-E-039 | fact | FY2020, FY2025 | connections | 連結収益はFY2020の6,309,303百万円からFY2025の11,561,935百万円へ増加し、連結総資産はFY2025で8,523,667百万円である（IFRS）。 | S-TOYOTA_TSUSHO-E-001@p.2 主要な経営指標等(support); S-TOYOTA_TSUSHO-E-002@主要な経営指標等(support) | 収益の大半は取引・販売で、設備関連収益の内訳は取得できない。 |
| C-TOYOTA_TSUSHO-E-040 | inference | 2026-12 | hvac_air,connections | 「豊田通商 ESCO／ZEB／空調」等の公開検索（WebSearch）では、豊田通商本体による空調・ZEB・ESCO事例はヒットせず、エネ・ビジョン（省エネ設備施工）の記載のみが出現した。 | S-TOYOTA_TSUSHO-E-005@求人・プレスリリース(context) | 検索エンジンの網羅性限界。社内・子会社の事例は未収集。 |

## 数値（30）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-029 | share_price_first_available_monthly_close | 2000-01-31 | 107.0 | JPY | listed share (ticker 8015.T) | S-CORE-008@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-030 | share_price_latest_monthly_close | 2026-12-04 | 6300.0 | JPY | listed share (ticker 8015.T) | S-CORE-008@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-031 | share_price_max_drawdown_monthly | 2006-09-30→2009-01-31 | -0.766 | ratio | listed share (ticker 8015.T) | S-CORE-008@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-032 | share_price_cagr_ex_dividend | 2000-01-31〜2026-12-04 | 0.164 | ratio/yr | listed share (ticker 8015.T) | S-CORE-008@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-TOYOTA_TSUSHO-E-001 | revenue | FY2025 (2025-04-01〜2026-03-31) | 11561935 | 百万円 | 連結 | S-TOYOTA_TSUSHO-E-001@p.2 主要な経営指標等 | IFRS 原値 名目 |
| M-TOYOTA_TSUSHO-E-002 | revenue | FY2020 (2020-04-01〜2021-03-31) | 6309303 | 百万円 | 連結 | S-TOYOTA_TSUSHO-E-002@主要な経営指標等 | IFRS 原値 名目 |
| M-TOYOTA_TSUSHO-E-003 | total_assets | FY2025 (2025-04-01〜2026-03-31) | 8523667 | 百万円 | 連結 | S-TOYOTA_TSUSHO-E-001@p.2 | IFRS 原値 |
| M-TOYOTA_TSUSHO-E-004 | employees | FY2025 (2025-04-01〜2026-03-31) | 74927 | 人 | 連結 | S-TOYOTA_TSUSHO-E-001@p.81 従業員の状況 | 就業人員（臨時雇用者除く） |
| M-TOYOTA_TSUSHO-E-005 | employees | FY2020 (2020-04-01〜2021-03-31) | 64402 | 人 | 連結 | S-TOYOTA_TSUSHO-E-002@従業員の状況 | 就業人員 |
| M-TOYOTA_TSUSHO-E-006 | employees | FY2025 (2025-04-01〜2026-03-31) | 2466 | 人 | 単体 | S-TOYOTA_TSUSHO-E-001@p.81 | 提出会社 |
| M-TOYOTA_TSUSHO-E-007 | employees_green_infra | FY2025 (2025-04-01〜2026-03-31) | 3081 | 人 | グリーンインフラ | S-TOYOTA_TSUSHO-E-001@p.81 | 就業人員 |
| M-TOYOTA_TSUSHO-E-008 | employees_machinery_energy_plant | FY2020 (2020-04-01〜2021-03-31) | 2945 | 人 | 機械・エネルギー・プラントプロジェクト | S-TOYOTA_TSUSHO-E-002@従業員の状況 | FY2020旧セグメント |
| M-TOYOTA_TSUSHO-E-009 | capex | FY2025 (2025-04-01〜2026-03-31) | 224934 | 百万円 | 連結 | S-TOYOTA_TSUSHO-E-001@p.39 設備投資等の概要 | 使用権資産含む |
| M-TOYOTA_TSUSHO-E-010 | capex | FY2020 (2020-04-01〜2021-03-31) | 143970 | 百万円 | 連結 | S-TOYOTA_TSUSHO-E-002@設備投資等の概要 | 使用権資産含む |
| M-TOYOTA_TSUSHO-E-011 | ghg_scope1 | FY2025 (2025-04-01〜2026-03-31) | 499000 | t-CO2e | グループ | S-TOYOTA_TSUSHO-E-001@p.19 | 有報は千t-CO2表記をt換算 |
| M-TOYOTA_TSUSHO-E-012 | ghg_scope2_location | FY2025 (2025-04-01〜2026-03-31) | 385000 | t-CO2e | グループ | S-TOYOTA_TSUSHO-E-001@p.19 | 有報は千t表記をt換算、ロケーション基準 |
| M-TOYOTA_TSUSHO-E-013 | ghg_scope2_market | FY2025 (2025-04-01〜2026-03-31) | 250000 | t-CO2e | グループ | S-TOYOTA_TSUSHO-E-001@p.19 | 有報は千t表記をt換算、マーケット基準 |
| M-TOYOTA_TSUSHO-E-014 | ghg_scope3_total | FY2025 (2025-04-01〜2026-03-31) | 113024000 | t-CO2e | グループ | S-TOYOTA_TSUSHO-E-001@p.19 | 有報は千t表記をt換算 |
| M-TOYOTA_TSUSHO-E-015 | ghg_scope3_cat1 | FY2025 (2025-04-01〜2026-03-31) | 70832000 | t-CO2e | グループ | S-TOYOTA_TSUSHO-E-001@p.19 | 有報は千t表記をt換算、購入した製品・サービス |
| M-TOYOTA_TSUSHO-E-016 | ghg_scope3_cat11 | FY2025 (2025-04-01〜2026-03-31) | 35038000 | t-CO2e | グループ | S-TOYOTA_TSUSHO-E-001@p.19 | 有報は千t表記をt換算、販売した製品の使用 |
| M-TOYOTA_TSUSHO-E-017 | toyota_group_revenue_share | FY2025 (2025-04-01〜2026-03-31) | 20.0 | % | 連結 | S-TOYOTA_TSUSHO-E-001@p.29 事業等のリスク④ | 収益比率 |
| M-TOYOTA_TSUSHO-E-018 | toyota_motor_voting_ratio | FY2025 (2025-04-01〜2026-03-31) | 21.8 | % | 提出会社 | S-TOYOTA_TSUSHO-E-001@p.8 関係会社の状況 | 被所有割合（間接0.1含む） |
| M-TOYOTA_TSUSHO-E-019 | investment_property_carrying | FY2025 (2025-04-01〜2026-03-31) | 9851 | 百万円 | 連結 | S-TOYOTA_TSUSHO-E-001@p.133 投資不動産 | IFRS 2026-03-31 |
| M-TOYOTA_TSUSHO-E-020 | ppe_machinery_domu_wind_fy25 | FY2025 (2025-04-01〜2026-03-31) | 81840 | 百万円 | 合同会社道北風力 | S-TOYOTA_TSUSHO-E-001@p.39 国内子会社の設備 | 機械装置帳簿価額 |
| M-TOYOTA_TSUSHO-E-021 | avg_age_parent | FY2025 (2025-04-01〜2026-03-31) | 43.0 | 歳 | 単体 | S-TOYOTA_TSUSHO-E-001@p.81 | 提出会社 |
| M-TOYOTA_TSUSHO-E-022 | avg_tenure_parent | FY2025 (2025-04-01〜2026-03-31) | 16.7 | 年 | 単体 | S-TOYOTA_TSUSHO-E-001@p.81 | 提出会社 |
| M-TOYOTA_TSUSHO-E-023 | enevision_employees | 2017-10 | 32 | 人 | エネ・ビジョン | S-TOYOTA_TSUSHO-E-007@エネ・ビジョンの概要 | 2017年10月現在 |
| M-TOYOTA_TSUSHO-E-024 | target_scope12_reduction_2030_vs_2019 | 2030目標 | 50 | % | グループ | S-TOYOTA_TSUSHO-E-001@p.18 | 2019年比目標値 |
| M-TOYOTA_TSUSHO-E-025 | target_scope3_reduction_2030_vs_2019 | 2030目標 | 27.5 | % | グループ | S-TOYOTA_TSUSHO-E-001@p.18 | 2019年比目標値 |
| M-TOYOTA_TSUSHO-E-026 | subsidiaries_count | FY2025 (2025-04-01〜2026-03-31) | 815 | 件 | 連結子会社 | S-TOYOTA_TSUSHO-E-001@p.5 | 社数 |

## 仮説（全版・全状態 4）

- **H-TOYOTA_TSUSHO-E-01** v1 状態=candidate 置換元=- 作成=TOYOTA_TSUSHO-equipment-W1 企業=TOYOTA_TSUSHO
  - 主張：豊田通商では設備・環境工学的価値は建築設備（空調・熱環境）ではなく、電力供給側（再エネ発電・蓄電・EMS）と製造設備調達に配置され、建築設備に近い技能（施工管理・コージェネ・省エネ設備）は小規模子会社に局在する。本体は資金・調達・仲介が主機能で、設備の設計・施工・運転責任は顧客または子会社にある。
  - 予測：設備投資の内訳開示では発電設備が建築設備相当を桁で上回る（FY2026以降も同様）; 設備関連の専門資格・求人はグループ会社に偏る; 本体の有報に空調・熱供給事業の記載が新規に現れない ／ 反証条件：本体または主要子会社が建築設備（空調・熱供給・ZEB改修）の受注・所有・運営を継続的事業として開示し、その収益・資産が発電設備投資と同程度の規模になること。
- **H-TOYOTA_TSUSHO-E-02** v1 状態=candidate 置換元=- 作成=TOYOTA_TSUSHO-equipment-W1 企業=TOYOTA_TSUSHO
  - 主張：豊田通商のGHGはScope3が自社運用（Scope1+2）の約128倍で、ホールライフカーボン／LCA的な意思決定の実効経路は自社設備の運用ではなく、取扱商品の調達・販売（鋼材・資材等）と投融資審査・社内カーボンプライシングにある。
  - 予測：鋼材・建材等の低炭素材（グリーンスチール等）の取扱KPIがScope3削減策として開示される; Scope3削減の進捗がScope1+2より取扱商品構成の変化で説明される; 投融資事前評価の対象案件でScope3効果が定量開示される ／ 反証条件：低炭素材・資材の取扱いや建築LCAが開示されず、Scope3の主要削減がサプライヤー電力や物流改善等の自社近傍要因のみで説明される場合、または比率が数倍〜数十倍に収まる場合。
- **H-TOYOTA_TSUSHO-E-03** v1 状態=candidate 置換元=- 作成=TOYOTA_TSUSHO-equipment-W1 企業=TOYOTA_TSUSHO
  - 主張：宗谷グリーンデータセンターIでは、事業価値の中心変数は電力（風力直結による再エネ供給・立地・稼働）であり、空調・冷却・排熱（熱環境）は公表変数として現れにくい。熱環境の公表が始まるのは顧客誘致・稼働段階以降である。
  - 予測：2027年稼働前後のリリースで電力契約・再エネ・顧客誘致が先に出て、PUE・冷却方式・排熱利用は出ない; 熱環境が出る場合は顧客仕様または寒冷地外気利用として部分的に出る ／ 反証条件：稼働前に冷却方式・PUE・排熱利用が事業KPIとして公表され、投資判断の説明に含まれること。
- **H-TOYOTA_TSUSHO-E-04** v1 状態=candidate 置換元=- 作成=TOYOTA_TSUSHO-equipment-W1 企業=TOYOTA_TSUSHO
  - 主張：豊田通商グループ内の設備工学系の職務（施工管理・省エネプラント）は小規模子会社に集約され、新入社員の初期配置は営業・調達中心の本体と分離している。専門資格（管工事施工管理技士等）の要求は子会社求人に現れ、本体の採用・人事評価はCN/CE指標等の非技術的指標が中心である。
  - 予測：本体の求人・社員紹介で建築設備資格の要求がほとんどない; 設備工学系求人は子会社名義が多い; 人事評価にCN/CE指標が入る（2025年度〜） ／ 反証条件：本体の採用・配置で建築設備士・エネルギー管理士等が明示的要件・育成目標として確認される、または子会社の技術職が本体の営業本部へ体系的にローテーションされると確認される。

## 検証（0）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|

## 転用（0）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|

## 反例（0）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
