# 証拠パック｜JPOWER｜equipment（正本台帳からの自動生成・引用は各レコードIDで行う）

## 法人同定

```json
{
 "status": "verified",
 "legal_name": "電源開発株式会社",
 "legal_name_en": "Electric Power Development Co., Ltd.",
 "corporate_number": "6010001050764",
 "securities_code": "9513",
 "listed": true,
 "established": "1952-09（電源開発促進法に基づく政府出資の株式会社）",
 "headquarters": "東京都中央区銀座六丁目15番1号",
 "boundaries": [
  {
   "period": "1952-09〜2004-10",
   "entity": "電源開発株式会社（政府出資・特殊会社）",
   "relation": "self",
   "scope_note": "上場前。株式は政府保有→民営化ファンド",
   "source_ids": [
    "S-JPOWER-G-001",
    "S-JPOWER-G-003"
   ]
  },
  {
   "period": "2004-10〜",
   "entity": "電源開発株式会社（上場）",
   "relation": "self",
   "scope_note": "連結（子会社109〜113社・関連会社93〜107社）と単体で数値が大きく異なる",
   "source_ids": [
    "S-JPOWER-G-001",
    "S-JPOWER-G-002",
    "S-JPOWER-G-006"
   ]
  },
  {
   "period": "2019-04〜",
   "entity": "電源開発送変電ネットワーク㈱（J-POWER送変電）",
   "relation": "subsidiary",
   "scope_note": "2019-04に準備会社として設立、2020-04の法的分離後に送変電事業を担う（分割形式は未確認）。提出会社従業員がFY2019→FY2020で2,449→1,722人",
   "source_ids": [
    "S-JPOWER-G-001",
    "S-JPOWER-G-005"
   ]
  },
  {
   "period": "2024-07〜",
   "entity": "GENEX POWER PTY LTD（豪州）ほか",
   "relation": "subsidiary",
   "scope_note": "買収により海外事業セグメントに連結",
   "source_ids": [
    "S-JPOWER-G-001",
    "S-JPOWER-G-002"
   ]
  }
 ],
 "consolidation_notes": "連結と提出会社の従業員数・売上が大きく異なる（FY2024連結7,127人／単体1,899人）。FY2024にセグメント区分を電気事業から発電・送変電に変更。提出会社の従業員数は出向人員を含まない。",
 "single_source_fields": [
  "corporate_number"
 ],
 "verification_issues": [],
 "source_ids": [
  "S-JPOWER-G-001",
  "S-JPOWER-G-002",
  "S-JPOWER-G-003",
  "S-JPOWER-G-005",
  "S-JPOWER-E-001",
  "S-JPOWER-E-017",
  "S-JPOWER-E-018",
  "S-CORE-004"
 ]
}
```

## 資料（23）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-004 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2004-10-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 9513.T (Electric Power Development Co., Ltd.) | https://query1.finance.yahoo.com/v8/finance/chart/9513.T?range=max&interval=1mo&events=div,split |
| S-JPOWER-E-001 | securities_report | 電源開発株式会社（EDINET提出） | 2025-06-25 | FY2024 (2024-04〜2025-03) | partial | S-JPOWER-G-001 | 電源開発 有価証券報告書 第73期（2024年4月〜2025年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100W4NR.pdf |
| S-JPOWER-E-002 | company_web | 電源開発株式会社 | None | FY2023〜FY2025 (2023-04〜2026-03) | full |  | J-POWER ESGデータ（環境負荷データ・GHG排出量・人財データ） | https://www.jpower.co.jp/sustainability/esg_data/other/ |
| S-JPOWER-E-003 | integrated_report | 電源開発株式会社 | None | FY2025 (2025-04〜2026-03) | full |  | J-POWERグループ統合報告書2026 ESG補足資料 国内事業に伴うINPUT/OUTPUT【2025年度】 | https://www.jpower.co.jp/ir/pdf/rep2026/26_e1-1.pdf |
| S-JPOWER-E-004 | integrated_report | 電源開発株式会社 | None | FY2025 (2025-04〜2026-03) | full |  | J-POWERグループ統合報告書2026 ESG補足資料 循環型社会形成の推進 | https://www.jpower.co.jp/ir/pdf/rep2026/26_e3-2.pdf |
| S-JPOWER-E-005 | integrated_report | 電源開発株式会社 | None | FY2022〜2023頃 | full |  | J-POWERグループ統合報告書2023 補足資料〈E〉環境負荷への対策 | https://www.jpower.co.jp/ir/pdf/rep2023/23_e3-1.pdf |
| S-JPOWER-E-006 | integrated_report | 電源開発株式会社 | 2024 | FY2023 (2023-04〜2024-03) | partial |  | J-POWERグループ統合報告書2024 補足資料〈E：環境編〉カーボンニュートラルに向けた取り組み | https://www.jpower.co.jp/ir/pdf/rep2024/24_e2-1.pdf |
| S-JPOWER-E-007 | company_web | 電源開発株式会社 | None | 2025〜2026時点 | full |  | J-POWER 火力発電事業について | https://www.jpower.co.jp/bs/karyoku/kar00100.html |
| S-JPOWER-E-008 | company_web | 電源開発株式会社 | None | 2025-04-01時点 | full |  | J-POWER 火力発電所一覧（2025年4月1日現在） | https://www.jpower.co.jp/bs/karyoku/ichiran.html |
| S-JPOWER-E-009 | company_web | 電源開発株式会社 | None | 2022〜2026時点 | partial |  | J-POWER 化石電源のゼロエミッション化への取り組み | https://www.jpower.co.jp/bs/karyoku/rd/ |
| S-JPOWER-E-010 | recruitment | 電源開発株式会社 | None | 2026-11時点 | partial |  | J-POWER 新卒採用 部門を知る | https://www.jpower.co.jp/recruit/new/jobfield/ |
| S-JPOWER-E-011 | recruitment | 電源開発株式会社 | None | 2026-11時点（2025年度実績記載） | partial |  | J-POWER 新卒採用 人財育成（CDP・研修制度） | https://www.jpower.co.jp/recruit/new/environment/development/ |
| S-JPOWER-E-012 | recruitment | 電源開発株式会社 | 2026-11-10 | 2026-11時点 | partial |  | J-POWER 新卒採用トップ（人を知る・プロジェクト一覧） | https://www.jpower.co.jp/recruit/new/ |
| S-JPOWER-E-013 | company_web | 電源開発株式会社 | None | 2026時点 | full |  | J-POWER エンジニアリングテクノロジー | https://www.jpower.co.jp/bs/tec10000.html |
| S-JPOWER-E-014 | company_web | 電源開発株式会社 | None | 2026時点 | full |  | J-POWER エンジニアリングソリューション | https://www.jpower.co.jp/bs/sol10000.html |
| S-JPOWER-E-015 | company_web | 電源開発株式会社 | None | 2026時点 | partial |  | J-POWER 地熱発電事業 | https://www.jpower.co.jp/bs/renewable_energy/geothermal/ |
| S-JPOWER-E-016 | company_web | 電源開発株式会社 | None | 2026時点 | full |  | J-POWER 多様なビジネス展開（卸供給・VPP等） | https://www.jpower.co.jp/bs/other/oth00100.html |
| S-JPOWER-E-017 | government | 国税庁 | None | 法人番号指定2015〜 | partial |  | 国税庁 法人番号公表サイト 電源開発株式会社 変更履歴 | https://www.houjin-bangou.nta.go.jp/henkorireki-johoto.html?selHouzinNo=6010001050764 |
| S-JPOWER-E-018 | government | 経済産業省 gBizINFO | None |  | not_retrieved |  | gBizINFO API 電源開発株式会社 検索（取得不能） | https://info.gbiz.go.jp/api/v1/hojin?name=電源開発株式会社 |
| S-PWR-E-001 | bibliographic_database | 科学技術振興機構 J-STAGE | None | 1960〜2026（収録論文の発行年） | metadata_only |  | J-STAGE 検索API（service=3）所属機関=東京電力／関西電力／中部電力／電源開発、全文語=空調／全件 の検索結果集合 | https://api.jstage.jst.go.jp/searchapi/do?service=3&affil=<社名>&text=空調 |
| S-PWR-E-010 | securities_report | 電源開発株式会社（会社IR掲載PDF、EDINET提出書類の印刷版） | 2026-06 | FY2025 (2025-04〜2026-03) | partial |  | 電源開発 有価証券報告書 第74期（2025年4月〜2026年3月） | https://www.jpower.co.jp/ir/pdf/houkoku74q4.pdf |
| S-PWR-E-011 | securities_report | 電源開発株式会社（会社IR掲載PDF、EDINET提出書類の印刷版） | 2024-06 | FY2023 (2023-04〜2024-03) | partial |  | 電源開発 有価証券報告書 第72期（2023年4月〜2024年3月） | https://www.jpower.co.jp/ir/pdf/houkoku72q4.pdf |
| S-PWR-E-012 | integrated_report | 電源開発株式会社 | 2023 | FY2022 (2022-04〜2023-03) | full |  | J-POWERグループ統合報告書2023 補足資料〈E〉国内事業に伴うINPUT/OUTPUT【2022年度】 | https://www.jpower.co.jp/ir/pdf/rep2023/23_e1-1.pdf |

## 査読記録の範囲と限界（22）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-JPOWER-E-001 | S-JPOWER-E-001 | partial | 158頁中の約3割を通読。財務諸表注記、役員の状況、ガバナンス節の大半は未通読。電気集塵・空調・換気・熱供給・LCAに関する語はgrep上ほぼ未出現（石炭灰肥料の子会社記載等のみ）。PDF抽出でページ番号は目視推定を含む。 |
| R-JPOWER-E-002 | S-JPOWER-E-002 | full | 社会・ガバナンス表の後半は通読していない。HTML変換テキストで表の行列対応を目視復元しており、数値は他資料と照合した範囲のみ確認。第三者保証対象（★）はFY2025列のみ。 |
| R-JPOWER-E-003 | S-JPOWER-E-003 | full | 図表レイアウトのため行列対応は推定を含む。石炭灰量がESGデータ表（142万t）と異なる（132万t）。集計範囲注記（国内連結子会社の出資比率相当分）。取水量の桁表記（河川水4,780,000万m3）は原文のまま転記し検証できていない。 |
| R-JPOWER-E-004 | S-JPOWER-E-004 | full | 図の数値は一部読み取りが難しい。 |
| R-JPOWER-E-005 | S-JPOWER-E-005 | full | 大気汚染防止欄の設備名が文字化けで一部欠落（電気集じん器の明示は石炭灰節の記述のみ確認）。2023年版であり最新版の同等資料は取得できなかった（26_e2-1/26_e3-1はHTMLエラー）。 |
| R-JPOWER-E-006 | S-JPOWER-E-006 | partial | 74KB中の限定箇所のみ。図中の文字が分断され文脈を一部推定。 |
| R-JPOWER-E-007 | S-JPOWER-E-007 | full | 企業自身の広報文であり、比較条件（LHV/発電端）以外の第三者検証は未確認。 |
| R-JPOWER-E-008 | S-JPOWER-E-008 | full | 運転年は表の行列対応を目視復元。 |
| R-JPOWER-E-009 | S-JPOWER-E-009 | partial | ページ後半（カーボンリサイクル、アンモニア等）は未通読。 |
| R-JPOWER-E-010 | S-JPOWER-E-010 | partial | 水力・風力部門は冒頭のみ。採用広報文であり代表性は限定的。建築設備（空調）に関する記載は確認できなかった（不在確認は当該ページ範囲内のみ）。 |
| R-JPOWER-E-011 | S-JPOWER-E-011 | partial | 個人の声（経験者の声）は職種・経歴の一般化に使わず個人記録は残さない。資格の具体名は非公開で未確認。 |
| R-JPOWER-E-012 | S-JPOWER-E-012 | partial | 個別社員ページ(member/01-19)は未通読。個人名・写真は記録しない。 |
| R-JPOWER-E-013 | S-JPOWER-E-013 | full | 提供主体（本体か子会社か）がページ上で明示されていない。 |
| R-JPOWER-E-014 | S-JPOWER-E-014 | full | リンク先詳細は未取得。外販実績・件数は未確認。 |
| R-JPOWER-E-015 | S-JPOWER-E-015 | partial | 後半未通読。 |
| R-JPOWER-E-016 | S-JPOWER-E-016 | full | 事業規模の数値なし。 |
| R-JPOWER-E-017 | S-JPOWER-E-017 | partial | 指定日・設立日は本ページからは抽出していない。 |
| R-JPOWER-E-018 | S-JPOWER-E-018 | metadata | gBizINFO情報は未確認。法人番号は国税庁ページで確認した。 |
| R-PWR-E-001 | S-PWR-E-001 | metadata | 所属の照合は文字列一致で子会社・共著者を区別できない。収録範囲の変化は3社共通の交絡。 |
| R-PWR-E-010 | S-PWR-E-010 | partial | 他節は未読。 |
| R-PWR-E-011 | S-PWR-E-011 | partial | 他節は未読。 |
| R-PWR-E-012 | S-PWR-E-012 | full | FY2023以降のESGデータ表と定義（Scope1国内発電事業 vs 燃料燃焼CO2）が完全には一致しない。 |

## 主張（50）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-JPOWER-E-001 | fact | 1952 | connections | 電源開発は1952年9月、電源開発促進法（昭和27年法律第283号）に基づく政府出資の株式会社として設立された。 | S-JPOWER-E-001@【沿革】p.4(support) | 設立後の電源開発促進法廃止や政府持株処分の経緯は本資料のみでは未確認。 |
| C-JPOWER-E-002 | fact | 2003-2004 | connections,people_roles | 2003年11月にJ-POWER民営化ファンド㈱が政府保有株を譲り受けて親会社となり、2004年10月に東証一部へ上場、同ファンドは上場時に全株を売却し親会社に該当しなくなった。 | S-JPOWER-E-001@【沿革】p.4(support) | 民営化の制度的過程（法改正、売出価格等）は国会資料等で未確認。 |
| C-JPOWER-E-003 | fact | 2004 | connections,people_roles | 2004年4月に主要子会社再編が実施され、施工・保守・事業支援系の子会社がJ-POWERビジネスサービス、J-POWERハイテック、J-POWERジェネレーションサービスの3社に集約された。 | S-JPOWER-E-001@【沿革】p.4(support) | 再編前の各社の機能分担と人員移動は未確認。 |
| C-JPOWER-E-004 | fact | 2019-2025 | connections,people_roles | 送電事業は2019年4月設立の電源開発送電事業分割準備㈱（現 電源開発送変電ネットワーク㈱、資本金160億円、議決権100%）が担い、提出会社自身は送変電事業・電力周辺関連事業を行っていない。 | S-JPOWER-E-001@【沿革】p.5、【関係会社の状況】、【従業員の状況】(2)注4(support) | 分割の法的手続・移転資産範囲は未確認。 |
| C-JPOWER-E-005 | fact | FY2024 | connections | 2025年3月末のグループは当社、子会社109社、関連会社107社で、報告セグメントは発電・送変電・電力周辺関連・海外・その他の5区分。 | S-JPOWER-E-001@【事業の内容】p.6(support) | セグメント変更（当期から）により過去期との連続比較は不可。 |
| C-JPOWER-E-006 | fact | FY2024 | energy,connections | FY2024の設備投資総額は132,475百万円（発電77,995、送変電28,837、海外22,243、電力周辺4,545）で、発電・送変電の既存設備改良工事費は71,023百万円。 | S-JPOWER-E-001@【設備投資等の概要】p.44(support) | 改良工事費の内訳（環境対策設備・空調等の別）は非開示。 |
| C-JPOWER-E-007 | fact | FY2024 | energy | FY2024の研究開発費は70億円（うち発電事業60億円）で、新たな事業機会創出・トランジション推進・既存事業強化の3区分で整理される。保守運用コスト低減、診断、信頼性向上が既存事業強化に含まれる。 | S-JPOWER-E-001@【研究開発活動】p.43(support) | 研究開発の建築設備・空調分野の記載は確認できない。 |
| C-JPOWER-E-008 | fact | 2025-03 | energy,connections | 2025年3月末の提出会社の発電設備は水力61ヶ所8,582,419kW、汽力7ヶ所8,412,000kW（石炭火力が中心）、新エネ等1ヶ所14,900kW。 | S-JPOWER-E-001@【主要な設備の状況】(1)①p.46(support) | 汽力の一部（松島）は2024年度末に停止済で出力表に含まれる。 |
| C-JPOWER-E-009 | fact | 2009〜2026 | hvac_air | 公式説明では、2009年に設備を一括更新した磯子火力発電所は主要先進国の火力と比較して大気汚染物質を一桁低いレベルに抑えているとされる。 | S-JPOWER-E-007@本文(support) | 比較対象・指標・期間は明示されず検証不能。数値の独立裏付けは未確認。 |
| C-JPOWER-E-010 | fact | 2020〜2026 | thermal,energy | 公式説明では竹原火力新1号機（2020年6月運開）は発電端効率（LHV）約48%で、発電電力量当たりCO2排出を約2割削減し、バイオマスを約10%混焼している。 | S-JPOWER-E-007@本文(support); S-JPOWER-E-008@火力発電所一覧 竹原 新1号機 2020.06.30(context) | 約2割の削減の比較基準（旧機との比較か）が不明。 |
| C-JPOWER-E-011 | fact | 〜FY2022 | thermal,energy | 公式説明では大崎クールジェン（中国電力と共同）の酸素吹IGCC実証で17万kW級として発電効率51.9%（発電端LHV）を達成し、CO2回収率90%以上・純度99%以上を確認、2022年度末に3段階の実証を完遂した。 | S-JPOWER-E-009@大崎クールジェン節(support) | 商用機での再現性、経済性（LCC）は未確認。 |
| C-JPOWER-E-012 | fact | FY2022-2023頃 | hvac_air,wlc | 石炭灰にはボイラ底部のクリンカ灰と電気集じん器で回収されるフライアッシュがあり、セメント原料や混和材、肥料に有効利用される。排煙脱硫で生じる石こうは建材としてほぼ全量売却されると説明される。 | S-JPOWER-E-005@石炭灰等の有効利用(support) | 2023年版資料で設備仕様（集じん効率、台数）は非記載。 |
| C-JPOWER-E-013 | fact | FY2022-2023頃 | hvac_air | 粉じん対策として密閉式コンベヤ・貯蔵サイロ・遮風散水等を設置し、騒音・振動は設備の屋内収納・防音壁で対策し、排煙脱硝のアンモニア漏洩防止や敷地境界での悪臭・騒音測定を行うと説明される。 | S-JPOWER-E-005@環境負荷への対策各欄(support) | 実測値の公表は本資料では確認できない。 |
| C-JPOWER-E-014 | fact | FY2025 | thermal | 火力発電所は蒸気冷却のため海水を取放水し、温排水温度を常時監視して環境保全協定の基準値以下であることを確認していると説明される。 | S-JPOWER-E-005@温排水管理(support); S-JPOWER-E-003@p.7 海水 813,000万m3、河川水 4,780,000万m3(context) | 基準値・実測温度差は未確認。取水量の桁は未検証。 |
| C-JPOWER-E-015 | fact | FY2023-2025 | hvac_air,energy | FY2025の国内事業の大気排出はNOx 14.8千t（0.34g/kWh）、SOx 6.8千t（0.15g/kWh）、ばいじん0.4千t（0.01g/kWh）で、FY2024（NOx0.47、SOx0.21）より低下した。 | S-JPOWER-E-002@環境負荷データ表 大気への排出(support); S-JPOWER-E-003@p.7 OUTPUT(support) | 低下要因（稼働・設備更新・松島停止・炭種）は未分解。 |
| C-JPOWER-E-016 | fact | FY2025 | hvac_air,wlc,connections | FY2025の産業廃棄物発生量は176万tで、うち石炭灰は142万t（有効利用率93%）、石こう26万t（99.8%）、全体の有効利用率は94%。 | S-JPOWER-E-002@廃棄物(support); S-JPOWER-E-004@p.10(support) | 集計範囲が国内連結子会社の出資比率相当を含むかで他表と差がある可能性。 |
| C-JPOWER-E-017 | fact | FY2025 | hvac_air | 同じ年度の石炭灰量について、INPUT/OUTPUT図は132万t（有効利用率93.2%）、ESGデータ表は142万t（93%）と数値が一致しない。 | S-JPOWER-E-003@p.7 資源の有効利用 石炭灰(contradict); S-JPOWER-E-002@廃棄物 うち石炭灰(support) | 集計範囲差（産廃処分量内訳か、発生量か）の可能性があり原因未確認。 |
| C-JPOWER-E-018 | fact | FY2025 | energy,wlc | FY2025のGHG排出量はScope1が4,332万t-CO2（国内発電3,578、海外発電726）、Scope2はロケーション基準107万t・マーケット基準116万t、Scope3は1,307万tで、販売電力量当たり原単位は国内外0.63、国内0.68 kg-CO2/kWh。 | S-JPOWER-E-002@温室効果ガス排出量表(support) | 保証範囲・算定境界は自社定義。 |
| C-JPOWER-E-019 | fact | FY2025 | energy | 2025年度から省エネ法定期報告の取扱い変更に合わせ、揚水発電所の揚水動力用電力を全量購入電力としてScope2に計上した。揚水動力分は97万t-CO2（ロケーション基準）／105万t-CO2（マーケット基準）で、Scope2が前年の14万tから107万tへ増加した主因である。 | S-JPOWER-E-002@注記※3(support); S-JPOWER-E-003@p.7 ※2※3(support) | 揚水動力の省エネ法上の扱いの変更内容は規制原文で未確認。 |
| C-JPOWER-E-020 | fact | FY2025 | energy | FY2025の国内発電電力量は553億kWh（うち再エネ115億kWh）、販売電力量507億kWh（うち再エネ97億kWh）、石炭使用量1,368万t（原単位334t/百万kWh）、バイオマス14.6万t。 | S-JPOWER-E-003@p.7(support); S-JPOWER-E-002@エネルギー消費量(support) | 集計範囲は国内事業。 |
| C-JPOWER-E-021 | fact | FY2025 | energy,wlc | Scope3のカテゴリ11（販売した製品の使用）は773万t（FY2025）で、算定方法は石炭販売量に排出原単位を乗じるものとされ、売電した電力ではなく販売した石炭の使用が対象である。 | S-JPOWER-E-002@Scope3 カテゴリー算出方法 ⑪(support) | 顧客側の石炭用途の内訳は未確認。 |
| C-JPOWER-E-022 | fact | FY2023-2025 | wlc | Scope3カテゴリ2（資本財）は設備投資額に排出原単位を乗じて算定され、FY2023 40万t、FY2024 44万t、FY2025 62万tと増加している。 | S-JPOWER-E-002@Scope3表 ②資本財・算出方法(support) | 建設時の体化炭素を資材別・LCAで算定した開示は確認できない。 |
| C-JPOWER-E-023 | inference | FY2024-2025 | wlc | 構造物・設備のホールライフカーボン（資材製造〜解体）やLCA、LCCの数値を体系的に開示した資料は、今回通読した範囲（有報・環境補足資料・ESGデータ）では確認できなかった（未確認であり実施の否定ではない）。 | S-JPOWER-E-002@Scope3算定方法（金額ベース）(context); S-JPOWER-E-001@研究開発・設備投資節(context) | 不在は通読範囲の制約による。統合報告書本編やLCA個別資料は未取得。 |
| C-JPOWER-E-024 | fact | 2024〜2026 | wlc,connections | 低炭素コンクリート代替素材「Jブルーコンクリート」を開発して現場適用し、藻場造成等によるブルーカーボンの「Jブルークレジット」を民間企業で初めて認証取得したと説明される。採用ページでも土木・建築・地質部門の研究開発として言及される。 | S-JPOWER-E-006@脱炭素技術欄(support); S-JPOWER-E-010@土木・建築・地質部門 新規再エネ・脱炭素に関する技術開発(support) | 素材の組成・低減率・適用量は未確認。 |
| C-JPOWER-E-025 | fact | 2026 | wlc,people_roles,connections | 採用ページでは土木・建築・地質部門が、ダム・発電所建屋等の健全性をリスクとライフサイクルコストに基づき評価して長寿命化計画を策定し、設計コンサルタントやゼネコンと連携して地点選定から設計・発注・施工監理を担うと説明される。 | S-JPOWER-E-010@土木・建築・地質部門 主な仕事内容(support) | LCC算定の手法・基準の公表資料は未確認。 |
| C-JPOWER-E-026 | fact | 2026 | thermal,people_roles,energy | 採用ページでは火力・地熱・バイオマス部門の仕事として、運転センターでの監視・点検（多くの社員の初期配属）、汽力発電の高度化（最低出力引下げ、出力変更迅速化、炭種拡大）、バイオマス・水素・アンモニア等の脱炭素化検討と事業性評価が挙げられる。 | S-JPOWER-E-010@火力・地熱・バイオマス部門(support) | 配属比率など定量情報なし。 |
| C-JPOWER-E-027 | fact | 2026 | people_roles,hvac_air | 採用ページの部門区分は水力・風力、火力・地熱・バイオマス、原子力、送電・変電、土木・建築・地質、情報通信、事務の7部門であり、建築設備・空調を独立の部門・職務として示す記載は今回の通読範囲では確認できなかった。 | S-JPOWER-E-010@部門一覧・各部門詳細(support) | 不在は通読範囲内の確認。組織図（企業情報）は未取得。 |
| C-JPOWER-E-028 | fact | 2025-03 | hvac_air,connections | 子会社ジェイパワー・エンテック㈱（議決権100%）は大気・水質汚染物質除去設備のエンジニアリング事業等を行い、火力発電所の環境対策設備等の施工・保守を担う。JM活性コークス㈱（90%）は乾式脱硫・脱硝装置向け活性コークスを製造・供給する。 | S-JPOWER-E-001@【関係会社の状況】pp.8-10(support) | 電気集じん器そのものの設計・製造主体（メーカー）は未確認。 |
| C-JPOWER-E-029 | fact | 2025-03 | hvac_air,connections,wlc | J-POWERジェネレーションサービス㈱は火力発電所の運営、フライアッシュ販売、石炭燃料の海上輸送等を、開発肥料㈱は石炭灰を利用した肥料の生産・販売を行う（いずれも連結子会社）。 | S-JPOWER-E-001@【関係会社の状況】pp.8-10(support) | 売上規模・利益は未確認。 |
| C-JPOWER-E-030 | fact | 2025-03 | connections,people_roles,hvac_air | J-POWERハイテック㈱は土木・建築・電気・機械設備の施工・保守、J-POWER設計コンサルタント㈱は電力施設・一般建築施設の設計・監理・調査、J-POWERビジネスサービス㈱は厚生施設等の運営・ビル管理、J-POWERテレコミュニケーションサービス㈱は電子応用設備・通信設備の施工・保守を担う。 | S-JPOWER-E-001@【関係会社の状況】pp.8-10(support) | 一般建築の設備（空調等）設計・施工の実担当範囲は未確認。 |
| C-JPOWER-E-031 | fact | FY2024 | people_roles | 2025年3月末の連結従業員は7,127人（発電4,795、送変電280、電力周辺1,266、海外668、その他118）、提出会社は1,899人（平均年齢41.4歳、平均勤続18.6年、出向人員1,153人を含まない）である。 | S-JPOWER-E-001@【従業員の状況】p.11(support) | 職種別（機電・土木建築別）の人員は非開示。 |
| C-JPOWER-E-032 | fact | FY2025 | people_roles | FY2025の連結従業員は7,202人、新卒採用は99人（男77・女22）、経験者採用19人で、中途採用比率は17%。 | S-JPOWER-E-002@人財データ(support) | 技術系・事務系別、専攻別の内訳は非開示。 |
| C-JPOWER-E-033 | fact | FY2024-2026 | people_roles | 人財育成はCDP（人財要件・ローテーション・キャリア形成支援）で運営され、人財要件には推奨される資格や研修が明示され、キャリアは基礎知識・技術習得期、エキスパート期、プロフェッショナル期に区分され、資格取得奨励金とOJTトレーナー・メンター制度がある。 | S-JPOWER-E-001@人的資本 人財育成 p.24-25(support); S-JPOWER-E-011@CDPの概要・自己研鑽の奨励(support) | 推奨資格の具体名（建築設備士、管工事施工管理技士、エネルギー管理士等）は非公開で未確認。 |
| C-JPOWER-E-034 | fact | 2026-11 | people_roles,hvac_air | 新卒採用サイトの職務紹介は専攻タグ（機械、電気・電子、土木・環境、原子力、地球科学等）と業務タグ（火力発電所運転保守、火力脱炭素設計、鋼構造設計、地熱資源開発、資材調達等）で整理され、建築設備・空調を示すタグは確認できなかった。 | S-JPOWER-E-012@人を知る一覧(support) | 一覧は広報選別であり職種分布を代表しない。 |
| C-JPOWER-E-035 | fact | 2026 | connections,energy | J-POWERは外部向けにエンジニアリングソリューション（調査・計画・設計・調達・建設・運用・維持管理、環境対策）とエンジニアリングテクノロジー（石炭火力・水力のコンサルティング、地熱解析、系統技術、環境・リサイクル）を提供するとしている。 | S-JPOWER-E-014@本文(support); S-JPOWER-E-013@本文(support) | 提供主体が本体か子会社か、外販規模は未確認。 |
| C-JPOWER-E-036 | fact | 2019-2026 | thermal,energy,connections | 地熱では山葵沢（秋田、46,199kW、2019年5月、三菱マテリアル・三菱ガス化学と湯沢地熱㈱を設立）、鬼首（宮城、1975年以降運転、最新設備へ更新）、安比（岩手、14,900kW、2024年3月運開）を運営・出資する。 | S-JPOWER-E-015@各発電所節(support) | 地熱の熱利用（地域熱供給等）は確認できない。 |
| C-JPOWER-E-037 | fact | FY2024 | thermal,energy,connections | 松島火力発電所は2024年度末に稼働停止し、1号機は廃止、2号機は石炭ガス化設備を付加するGENESIS松島計画に向け休止中である。 | S-JPOWER-E-001@【沿革】注・事業の内容 pp.9頃、主要な設備の状況(support); S-JPOWER-E-008@松島注記(support) | GENESIS計画の投資額・時期は未確認。 |
| C-JPOWER-E-038 | fact | FY2024 | energy,connections | 事業等のリスクとして、長期脱炭素電源オークション（2023年度導入）、GX-ETS（2026年度本格稼働予定）、非効率石炭火力の発電量低減方針（第7次エネルギー基本計画）が挙げられている。 | S-JPOWER-E-001@【事業等のリスク】(1)気候変動問題について(support) | 財務影響額の定量記載は確認していない。 |
| C-JPOWER-E-039 | fact | 2026 | connections,thermal,hvac_air | 卸電力取引市場への卸供給、VPP構築への参画、小売・DR・オンサイトPPAをメニューとして掲げる。地域冷暖房・熱供給事業や建築設備（空調）事業の記載は有報・公式事業ページの通読範囲では確認できなかった。 | S-JPOWER-E-016@本文(support); S-JPOWER-E-001@【事業の内容】p.6(context) | 不在は通読範囲内の確認であり、グループ会社レベルの熱供給有無は未確認。 |
| C-JPOWER-E-040 | fact | 2025-03 | connections,energy | 国内子会社区分の送変電設備は、送電亘長2,410.3km、変電所4ヶ所（3,623,000kVA）、周波数変換所1ヶ所、交直変換設備4ヶ所（2,000,000kW）で、従業員は237人（業務設備等を含む区分計）と記載される。 | S-JPOWER-E-001@【主要な設備の状況】(1)② pp.46-47(support) | 送電損失・変換損失など熱・電力損失の指標は未確認。表の区分読取りは目視による。 |
| C-JPOWER-E-041 | fact | 2004-2026 | connections | 上場銘柄は東証（現プライム）で、Yahoo月次データのティッカーは9513.T、2004年10月の初回月次終値は1,979.17円（分割調整後）、2026年12月の月次終値は4,150円で、期間内最大下落は-76.5%（2007年1月〜2020年10月）。 | S-CORE-004@evidence/model_runs/RUN-CORE-MARKET-001/summary.csv(support); S-JPOWER-E-001@【沿革】2004年10月・2022年4月(context) | 証券コードは有報表紙から直接確認できず、ティッカー表記による。株価は設備工学的因果の証拠ではない。 |
| C-JPOWER-E-042 | fact | FY2024 | people_roles,connections | 提出会社1,899人のうち発電事業が1,808人、海外事業89人で、送変電・電力周辺関連は提出会社で行っておらず、送変電280人・電力周辺関連1,266人は連結子会社に属する。 | S-JPOWER-E-001@【従業員の状況】(1)(2) p.11(support) | 子会社との出向関係の詳細は未確認。 |
| C-JPOWER-E-043 | inference | 2025-2026 | people_roles,hvac_air,connections | 公開資料の範囲では、設備関連の技術判断が「発電所設備（機電）」「土木・建築」「環境対策設備」「施工・保守・設計の子会社」に分散し、建築設備（空調・換気）は独立した責任主体として可視化されていない。 | S-JPOWER-E-010@部門区分(support); S-JPOWER-E-001@【関係会社の状況】(support) | 非開示と不存在の区別がつかない。組織図・設備管理規程は未取得。 |
| C-JPOWER-E-044 | inference | FY2025 | energy | FY2025のScope2急増は、揚水発電の動力電力を算定境界に取り込んだ境界変更が主因であり、揚水動力（97〜105万t）を除けば10〜11万t程度で前年水準（14万t）と同程度とみられる。 | S-JPOWER-E-002@Scope2表と注記(support) | 揚水動力の除外後値は端数・基準差を含む試算。 |
| C-JPOWER-E-045 | inference | FY2023-2025 | energy,thermal | 国内発電の販売電力量当たりCO2原単位は0.67→0.68→0.68 kg-CO2/kWh（FY2023-2025）とほぼ横ばいで、Scope1は国内3,368→3,584→3,578万tと推移しており、公式の高効率機導入にもかかわらず短期の原単位低下は観察できない。 | S-JPOWER-E-002@原単位表・Scope1内訳(support) | 稼働率・炭種・揚水との構成差は未調整。3年は短期。 |
| C-PWR-E-006 | estimate | 全期間 | hvac_air,people_roles | J-STAGEで所属=電源開発の文献は全件1,140件、うち本文語=空調は15件（1.3%）で、東京電力（867/5,794＝15.0%）、関西電力（541/3,627＝14.9%）、中部電力（420/2,338＝18.0%）より一桁低い。 | S-PWR-E-001@検索API totalResults（2026-12-06）(support) | 総件数は表記ゆれ（J-POWER等）を含まない可能性。空調の語は発電所建屋換気等も含みうる。 |
| C-PWR-E-013 | estimate | FY2023〜FY2025 | wlc | J-POWERのScope3カテゴリ2（資本財）を連結設備投資額で割った比は、FY2023 3.339、FY2024 3.321、FY2025 3.288 t-CO2/百万円（変動係数0.6%）でほぼ一定であり、設備投資額に単一原単位を乗じる金額按分と整合する。 | S-JPOWER-E-002@Scope3 ②資本財・算出方法注記(support); S-PWR-E-011@第72期 設備投資等の概要(support); S-JPOWER-E-001@第73期 設備投資等の概要(support); S-PWR-E-010@第74期 設備投資等の概要(support) | Scope3は出資比率相当の範囲で連結設備投資と範囲が完全一致しない可能性。3年のみ。 |
| C-PWR-E-014 | estimate | FY2022〜FY2025 | energy,hvac_air | J-POWERの国内CO2（FY2022は燃料燃焼CO2、FY2023以降はScope1国内発電事業）を石炭使用量で割った比は2.684、2.640、2.659、2.616 t/t（FY2022〜FY2025、変動係数0.95%）で一定である一方、NOx・SOxの石炭1t当たり排出はFY2024の1.51・0.66 kg/tからFY2025に1.08・0.50 kg/tへ約28%・25%低下し、NOx・SOx原単位（g/kWh）も0.47→0.34、0.21→0.15と約28%・29%低下した。 | S-JPOWER-E-002@環境負荷データ・GHG表(support); S-PWR-E-012@INPUT/OUTPUT【2022年度】(support) | FY2022とFY2023以降でCO2の定義が完全一致しない。低下要因（松島停止、炭種、設備運用）は未分解。 |
| C-PWR-E-015 | fact | FY2022〜FY2025 | wlc | J-POWERのFY2022の国内石炭灰は157万tで有効利用率95.8%、石こう28万tで100%であり、石炭灰有効利用率はFY2022〜FY2025に95.8、95、92、93%と推移した。 | S-PWR-E-012@INPUT/OUTPUT【2022年度】資源の有効利用(support); S-JPOWER-E-002@廃棄物 石炭灰(support) | 自社集計。FY2022は第三者保証の有無未確認。 |
| C-PWR-E-016 | estimate | FY2024〜FY2025 | energy | J-POWERのFY2025のScope2（ロケーション基準107万t）から揚水動力分97万tを除くと10万tで、FY2024の14万tから約29%減であり、購入電力量は1.7億kWhから24.6億kWhへ増加した。 | S-JPOWER-E-002@GHG表・注記※3・購入電力量(support) | マーケット基準では116-105=11万tで約21%減。 |

## 数値（30）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-013 | share_price_first_available_monthly_close | 2004-10-31 | 1979.17 | JPY | listed share (ticker 9513.T) | S-CORE-004@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-014 | share_price_latest_monthly_close | 2026-12-04 | 4150.0 | JPY | listed share (ticker 9513.T) | S-CORE-004@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-015 | share_price_max_drawdown_monthly | 2007-01-31→2020-10-31 | -0.7648 | ratio | listed share (ticker 9513.T) | S-CORE-004@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-016 | share_price_cagr_ex_dividend | 2004-10-31〜2026-12-04 | 0.0341 | ratio/yr | listed share (ticker 9513.T) | S-CORE-004@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-JPOWER-E-001 | revenue | FY2024 (2024-04-01〜2025-03-31) | 1316674 | 百万円 | 連結 | S-JPOWER-E-001@p.3 主要な経営指標 | J-GAAP、原値、名目 |
| M-JPOWER-E-002 | net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 92469 | 百万円 | 連結 | S-JPOWER-E-001@p.3 主要な経営指標 | J-GAAP、原値 |
| M-JPOWER-E-003 | total_assets | FY2024 (2024-04-01〜2025-03-31) | 3668740 | 百万円 | 連結 | S-JPOWER-E-001@p.3 主要な経営指標 | J-GAAP、原値 |
| M-JPOWER-E-004 | employees | FY2024 (2024-04-01〜2025-03-31) | 7127 | 人 | 連結 | S-JPOWER-E-001@p.11 | 就業人員、期末 |
| M-JPOWER-E-005 | employees_parent | FY2024 (2024-04-01〜2025-03-31) | 1899 | 人 | 単体 | S-JPOWER-E-001@p.11 | 就業人員、出向1,153人除く |
| M-JPOWER-E-006 | capex_total | FY2024 (2024-04-01〜2025-03-31) | 132475 | 百万円 | 連結 | S-JPOWER-E-001@p.44 | セグメント消去後 |
| M-JPOWER-E-007 | capex_existing_facility_improvement | FY2024 (2024-04-01〜2025-03-31) | 71023 | 百万円 | 発電・送変電 | S-JPOWER-E-001@p.44 注1 | 既存設備の改良工事費 |
| M-JPOWER-E-008 | rd_expense | FY2024 (2024-04-01〜2025-03-31) | 7000 | 百万円 | グループ | S-JPOWER-E-001@p.43 | 「70億円」の記載を換算 |
| M-JPOWER-E-009 | scope1_ghg | FY2025 (2025-04-01〜2026-03-31) | 43320000 | t-CO2e | グループ(出資比率按分) | S-JPOWER-E-002@GHG排出量表 | 4,332万t-CO2を換算、第三者保証対象 |
| M-JPOWER-E-010 | scope2_ghg_market_based | FY2025 (2025-04-01〜2026-03-31) | 1160000 | t-CO2e | グループ | S-JPOWER-E-002@GHG排出量表 | 116万t、揚水動力105万tを含む(FY2025から) |
| M-JPOWER-E-011 | scope3_ghg | FY2025 (2025-04-01〜2026-03-31) | 13070000 | t-CO2e | グループ | S-JPOWER-E-002@GHG排出量表 | 1,307万t |
| M-JPOWER-E-012 | pumped_storage_power_scope2_market | FY2025 (2025-04-01〜2026-03-31) | 1050000 | t-CO2e | 国内 | S-JPOWER-E-002@注記※3 | 105万t |
| M-JPOWER-E-013 | electricity_generated | FY2025 (2025-04-01〜2026-03-31) | 55300000 | MWh | 国内事業 | S-JPOWER-E-003@p.7 OUTPUT | 553億kWhを換算 |
| M-JPOWER-E-014 | coal_ash_generated | FY2025 (2025-04-01〜2026-03-31) | 1420000 | t | 国内連結 | S-JPOWER-E-002@廃棄物 うち石炭灰 | 142万t（INPUT/OUTPUT図では132万t） |
| M-JPOWER-E-015 | coal_ash_recycling_rate | FY2025 (2025-04-01〜2026-03-31) | 93 | % | 国内連結 | S-JPOWER-E-002@廃棄物 うち石炭灰 | 整数%表記（図では93.2%） |
| M-JPOWER-E-016 | nox_emission_intensity | FY2025 (2025-04-01〜2026-03-31) | 0.34 | g/kWh | 国内火力 | S-JPOWER-E-002@大気への排出 | 発電電力量基準 |
| M-JPOWER-E-017 | particulate_emission_intensity | FY2025 (2025-04-01〜2026-03-31) | 0.01 | g/kWh | 国内火力 | S-JPOWER-E-002@大気への排出 | ばいじん、桁数が小さく丸め誤差が大きい |
| M-JPOWER-E-018 | thermal_efficiency_takehara_new_unit1_lhv | FY2025 (2025-04-01〜2026-03-31) | 48 | % | 竹原新1号機 | S-JPOWER-E-007@本文 | 発電端LHV、自社公表、約値 |
| M-JPOWER-E-019 | industrial_water_use | FY2025 (2025-04-01〜2026-03-31) | 8180000 | m3 | 国内事業 | S-JPOWER-E-002@水資源 | 818万m3を換算 |
| M-JPOWER-E-020 | new_graduate_hires | FY2025 (2025-04-01〜2026-03-31) | 99 | 人 | 連結 | S-JPOWER-E-002@人財データ | 男77・女22 |
| M-PWR-E-008 | capex_td_share | FY2025 (2025-04-01〜2026-03-31) | 23.5 | % | 連結 | S-PWR-E-010@第74期 設備投資等の概要 | 44,394/188,576（筆者算出） |
| M-PWR-E-009 | capex_total | FY2025 (2025-04-01〜2026-03-31) | 188576 | 百万円 | 連結 | S-PWR-E-010@第74期 設備投資等の概要 | 会社記載値 |
| M-PWR-E-010 | scope3_cat2_per_capex | FY2023〜FY2025 | 3.32 | t-CO2/百万円 | Scope3カテゴリ2/連結設備投資（3年平均、変動係数0. | S-JPOWER-E-002@Scope3表②資本財とRUN-PWR-E-05 | 40・44・62万t÷119,808・132,475・188,576百万円（筆者算出） |
| M-PWR-E-011 | nox_per_coal | FY2025 (2025-04-01〜2026-03-31) | 1.08 | kg/t-coal | 国内事業 | S-JPOWER-E-002@環境負荷データ | 14.8千t/1,368万t（筆者算出、FY2024は1.51） |
| M-PWR-E-012 | coal_ash_recycling_rate | FY2022 (2022-04-01〜2023-03-31) | 95.8 | % | 国内事業（出資比率相当） | S-PWR-E-012@INPUT/OUTPUT【2022年度】 | 会社記載値 |
| M-PWR-E-013 | capex_total | FY2023 (2023-04-01〜2024-03-31) | 119808 | 百万円 | 連結 | S-PWR-E-011@第72期 設備投資等の概要 | 会社記載値 |

## 仮説（全版・全状態 10）

- **H-JPOWER-E-01** v1 状態=candidate 置換元=- 作成=JPOWER-equipment-W1 企業=JPOWER
  - 主張：石炭火力の大気・灰環境設備（脱硫脱硝・集じん・灰処理）の性能指標（ばいじん・NOx・SOx原単位、灰有効利用率）は、設備更新と運用管理で安定して保たれ、その責任は発電所運用と環境系子会社（エンテック・ジェネレーションサービス・開発肥料）に分担される一方、石炭灰の有効利用率は需要側（セメント・土地造成）に上限づけられる。
  - 予測：ばいじん原単位は発電量変動に関わらず0.01g/kWh近傍で推移し、NOx・SOx原単位は稼働低下年でも0.2倍を超えて増減しない; 石炭灰有効利用率は92〜95%の範囲に留まり、利用先拡大（土地造成）があっても97%超は短期に達しない ／ 反証条件：ばいじん原単位が連続2年で2倍以上悪化する、または灰有効利用率が97%を超えて持続すれば棄却。環境対策設備の責任が子会社でなく本体のみとする資料が出ても弱まる。
- **H-JPOWER-E-02** v1 状態=candidate 置換元=- 作成=JPOWER-equipment-W1 企業=JPOWER
  - 主張：J-POWERのGHG排出は石炭消費量に強く連動し、高効率機導入やバイオマス混焼の公式発信にもかかわらず、移行期間の短期では発電量当たり原単位がほぼ一定で、削減は稼働抑制や設備停止（松島）に依存する。資本配分は既存設備改良と移行投資（GENESIS松島、CCS、アンモニア）の二重構造になる。
  - 予測：国内Scope1は石炭使用量にほぼ比例し、原単位の年次変動は±3%内; GX-ETS本格稼働後（FY2026以降）に既存設備改良費または移行投資比率が上昇する ／ 反証条件：稼働量を一定にしても原単位が3年で5%以上低下する、または規制導入後も設備投資配分が不変であれば棄却。
- **H-JPOWER-E-03** v1 状態=candidate 置換元=- 作成=JPOWER-equipment-W1 企業=JPOWER
  - 主張：FY2025のScope2急増は揚水動力の算定境界変更による見かけの変化であり、揚水動力を除いた購入電力起因排出は前年水準と同等である。これは揚水（ポンプ電力）という「運転エネルギー」が排出算定上どの主体・境界に置かれるかで見え方が変わることを示す。
  - 予測：ロケーション基準Scope2から揚水動力97万tを除いた値は前年の14万tと±30%内（実績10万t）; 揚水動力電力量は発電電力量に対し一定比率（揚水効率の逆数に近い）で推移する ／ 反証条件：揚水動力を除いた購入電力起因排出が前年から±50%超変化した、または境界変更が揚水動力を含まないことを示す注記が現れれば棄却。
- **H-JPOWER-E-04** v1 状態=candidate 置換元=- 作成=JPOWER-equipment-W1 企業=JPOWER
  - 主張：建築設備（空調・換気・BEMS）の専門職務は、J-POWERでは独立の部門・外部開示対象として可視化されず、発電所設備（機電）・土木建築部門・施工設計子会社に埋め込まれており、設備関連人材は「プラント一体型」ローテーションで形成される。
  - 予測：新卒・経験者の募集職種に建築設備・空調系の独立名称が現れない; 設備の設計・施工・保守は子会社（設計コンサルタント・ハイテック・ビジネスサービス）経由の記載が増える ／ 反証条件：募集要項、組織図、技報で建築設備系の独立部署・職種・資格要件（建築設備士等）が確認されれば棄却。
- **H-PWR-E-07** v1 状態=registered 置換元=- 作成=XFER-equipment-PWR-W2 企業=KEPCO,JPOWER,TEPCO,CHUBU
  - 主張：電力会社のScope3カテゴリ2（資本財）は『設備投資額×単一の金額原単位』の按分で算定されるため、資本財排出/設備投資の比は年次で一定（変動2%未満）となり、低炭素コンクリート等の資材・設計選択による内包炭素の差は開示値に現れない。したがって有報・ESGデータの資本財排出は建物・設備のWLC判断に接続しない。
  - 予測：関西電力のFY2022〜FY2025のカテゴリ2/連結設備投資比の変動係数は2%未満; 東京電力・中部電力のESGデータにカテゴリ2があれば同様に一定比; J-POWERのFY2026のカテゴリ2/設備投資比は3.2〜3.4 t/百万円の範囲 ／ 反証条件：いずれかの社でカテゴリ2/設備投資比が年次で10%以上変動し、その理由として資材別・LCAベースの算定が注記される場合。
- **H-PWR-E-09** v2 状態=registered 置換元=H-CHUBU-E-03 作成=XFER-equipment-PWR-W2 企業=TEPCO,KEPCO,CHUBU,JPOWER
  - 主張：電力会社の連結設備投資に占める送配電（ネットワーク）比率は、規制ネットワーク事業一般の性質ではなく、火力発電の連結外化（JERA移管）の有無で決まる：JERA移管済の東京電力・中部電力は50%以上、火力を連結内に持つ関西電力・電源開発は40%未満。
  - 予測：中部電力のJERA既存火力承継前（FY2015〜FY2018）の送配電比率は移管後（FY2024〜FY2025の60〜69%）より低い; 東京電力のFY2016（第93期）の送配電比率はFY2024の52.7%以下; 関西電力・電源開発の比率はFY2026も40%未満 ／ 反証条件：中部電力のFY2015〜FY2018の送配電比率が既に60%以上、または関西電力の比率が火力を保有したまま50%を超える場合。
  - 改訂理由：元仮説は設備投資比率・課徴金の法人帰属・WLCの潜在という独立した3主張を束ね最小でない。V-PWR-E-011で設備投資比率の予測はFY2024（60.8%、分母により59.2%）で辛うじて維持、競合仮説『規制料金制度の一般的現象』は転用先（関西30.3%、電源開発21.8〜23.5%）で否定された。課徴金の帰属は設備層の仮説ではないため除外、WLC部分はH-PWR-E-07へ移す。
- **H-PWR-E-10** v2 状態=registered 置換元=H-JPOWER-E-01 作成=XFER-equipment-PWR-W2 企業=JPOWER
  - 主張：J-POWERの大気排出原単位（NOx・SOx）は『安定』ではなく設備群の構成（高経年機の停止・休止）で段階的に変化し、石炭1t当たりCO2は炭素含有で決まり一定である。石炭灰有効利用率は外部需要に上限づけられ90〜97%の範囲に留まる。
  - 予測：FY2026のNOx排出/石炭使用量は1.25 kg/t以下に留まる（FY2025の1.08から段差が持続）; FY2026の石炭灰有効利用率は90〜97%; 石炭1t当たり国内CO2は2.55〜2.75 t/tの範囲 ／ 反証条件：FY2026のNOx/石炭が1.40 kg/t以上に戻る（FY2025の低下が一時的要因だったことを示す）、または石炭灰有効利用率が97%超で2年続く場合。
  - 改訂理由：V-PWR-E-012：元仮説の予測『NOx・SOx原単位は0.2倍を超えて増減しない』は自らの引用年度でFY2025に-28%・-29%（C-PWR-E-014）となり不成立。FY2022の石炭灰有効利用率95.8%（C-PWR-E-015）も予測範囲92〜95%の外。
- **H-PWR-E-12** v1 状態=registered 置換元=- 作成=XFER-equipment-PWR-W2 企業=TEPCO,KEPCO,CHUBU,JPOWER
  - 主張：電力会社の建築設備（空調・蓄熱・ZEB）に関わる知識は『研究＝本体（HD・研究所）／事業実装＝子会社・持分法関連会社／施工＝電力系設備工事会社（一般民間市場依存）』の三層に分かれ、有報の開示区分はこのうち事業実装の法人名しか映さない。電源開発は需要側事業を持たず本体の研究層も薄い（空調関連文献比率1.3%）ため、この三層構造の例外である。
  - 予測：需要側事業を持つ3社では本体所属の空調研究発表と子会社の設備事業が併存し続ける; 電源開発の空調関連文献比率は2026〜2028年も5%未満; 新たな需要側事業の開始（例：電源開発の小売拡大）は2〜3年遅れで本体所属の需要側研究を増やす ／ 反証条件：需要側事業を持つ社で本体所属の空調研究が途絶する、または電源開発が需要側事業なしに空調研究比率を10%超に高める場合。
- **H-XE-01** v1 状態=registered 置換元=- 作成=XFER-equipment-CROSS-W4 企業=TEPCO,KEPCO,CHUBU,JPOWER,SOJITZ,MARUBENI,KANEMATSU,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,MISI,TOBU_REAL_ESTATE,MEC,MJD,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SHINRYO,SANKI,KANDENKO,EXEO
  - 主張：【層横断・知識所在】設備（空調・熱）の技術知識が法人本体の名義に現れるかは、業種や需要側事業の有無ではなく、その法人本体が設計・施工・運転（技術判断）の役割を担うかで決まる。資本保有体（総合商社本体、デベロッパー本体、持株会社）では技術成果は設計・施工・運転子会社の名義に現れる。
  - 予測：クラスタ外の資本保有型デベロッパー・商社の本体所属の空調論文は、同グループの設計・熱供給・設備子会社より少ない; 本体が設計・運転を内製するデベロッパー（森ビル型）では本体所属の論文・特許が専門子会社と同等以上; 需要側事業を新設しても本体の役割が資本保有にとどまる場合、本体所属の設備研究は増えない ／ 反証条件：資本保有型の本体が設計・運転子会社を持ちながら自ら設備研究を継続的に発表する例が複数、または技術者・運転者型の本体（電力・ガス・総合建設）で設備研究が途絶し子会社のみに移る例が複数見つかる場合。
- **H-XE-03** v1 状態=registered 置換元=- 作成=XFER-equipment-CROSS-W4 企業=TEPCO,KEPCO,CHUBU,JPOWER,SOJITZ,MARUBENI,KANEMATSU,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,MISI,TOBU_REAL_ESTATE,MEC,MJD,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SHINRYO,SANKI,KANDENKO,EXEO
  - 主張：【層横断・運用炭素の会計回路】建物設備の運用排出は算定境界で所在が決まり（自社Scope1+2／Scope3カテゴリ11・13・14）、自社Scope1+2の変化は ΔE ≒ 資産イベント＋算定定義変更＋電力調達属性＋運用効率 で、運用効率項は年数%以下にとどまる。カテゴリ11の変動様式は業種ではなく算定アルゴリズム（竣工コホート×供用年数／金額原単位／自社原単位連動）で決まる。
  - 予測：どのクラスタでも年5%超のScope1+2変化の大半に、資産イベント・定義変更・調達属性変更のいずれかが同年度に開示される; 竣工コホート型のカテゴリ11は売上の5倍以上変動し、金額原単位型は売上並み以下; 建築物LCA制度化後、カテゴリ11の算定アルゴリズムが収斂すると社間の変動様式差が縮小する ／ 反証条件：同一境界・同一係数で運用効率のみによる年5%超の削減が複数社で定量開示される、または同じアルゴリズムのカテゴリ11で変動様式が大きく異なる場合。

## 検証（7）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|
| V-PWR-E-007 | H-KEPCO-E-03 | supports | True | FY2023〜FY2025 | XFER-equipment-PWR-W2 (opus/high) | 同業転用：J-POWERの資本財/設備投資比の時系列で金額按分の帰結（比の一定性）を検定、関西電力有報の算定注記を再確認 | 関西電力の資本財は『Σ設備投資額×排出原単位』（第101期注記※6）、不動産販売は『売却量×原単位×残存法定耐用年数』（※12）で、建物の設計・資材に依存しない按分であることを再確認。同じ方式の電源開発では資本財/設備投資が3.339、3.321、3.288 t/百万円（変動係数0.6%）で、低炭素コンクリート（Jブルーコンクリート、C-JPOWER-E-024）の開発・適用が開示値に反映されない構造が数量的に確認された。反証媒体（統合報告書・ESGレポート、関電不動産開発の物件）は403で未確認。 |  |
| V-PWR-E-012 | H-JPOWER-E-01 | contradicts | True | FY2022〜FY2025 | XFER-equipment-PWR-W2 (opus/high) | 事前予測の自己整合検査（引用年度での数値照合）と未使用期間FY2022（統合報告書2023補足）での予測範囲の検定 | 予測1の後段『NOx・SOx原単位は稼働低下年でも0.2倍を超えて増減しない』は、引用元のFY2025でNOx 0.47→0.34（-28%）、SOx 0.21→0.15（-29%）となり不成立。石炭1t当たりでもNOx -28%、SOx -25%で、稼働量（石炭使用量+1.5%）では説明できない段差。ばいじん0.01 g/kWhは成立。予測2（灰有効利用率92〜95%）はFY2022の95.8%で範囲外（反証条件の97%は超えない）。 | K-PWR-E-008 |
| V-PWR-E-013 | H-JPOWER-E-02 | supports | True | FY2022〜FY2025 | XFER-equipment-PWR-W2 (opus/high) | 未使用期間FY2022を加えたCO2/石炭比の一定性検定 | 国内CO2/石炭使用量は2.684（FY2022、未使用期間）、2.640、2.659、2.616で変動係数0.95%、『Scope1は石炭使用量にほぼ比例』は支持。ただしこれは石炭の炭素含有による物理的恒等式に近く情報量は小さい。原単位±3%の予測は国内販売電力量当たり0.67〜0.68（FY2023〜25）で成立するが、FY2022の比較可能な原単位は開示定義が異なり検証できない。GX-ETS後の投資配分の予測はFY2026以降のため未検証（FY2025の設備投資は188,576百万円へ増加）。 |  |
| V-PWR-E-014 | H-JPOWER-E-03 | supports | False | FY2024〜FY2025 | XFER-equipment-PWR-W2 (opus/high) | 算術検定（予測1の数値照合）と同業転用（揚水を持つ関西電力の扱い） | ロケーション基準の揚水除外値10万tは前年14万tから-28.6%で予測範囲（±30%）の内側、マーケット基準では-21%。反証条件（±50%超）は満たされない。ただし境界ぎりぎりで、購入電力の実減少（-29%）の理由は未説明。転用：関西電力は揚水用電力量（FY2024 3,128百万kWh）を自社発受電の控除項目として扱い、揚水動力は自社供給の内部量でScope2（他社からの購入電力）に入らない構造で、卸電気事業者（揚水動力を購入する）固有の現象であることが示された。 |  |
| V-PWR-E-015 | H-JPOWER-E-04 | supports | True | 全期間（J-STAGE収録） | XFER-equipment-PWR-W2 (opus/high) | 他媒体（J-STAGE所属検索）での同業比較 | 電源開発所属の文献に占める空調の比率は1.3%（15/1,140）で、東京電力15.0%、関西電力14.9%、中部電力18.0%より一桁低く、建築設備が独立の研究・職務領域として可視化されていないという主張と整合する。比較対象の3社は需要側事業を持つ点が異なり、差は職務設計よりも事業構成の差で説明できる（競合説明）。『プラント一体型ローテーション』の部分は未検証。 |  |
| V-XE-002 | H-PWR-E-12 | mixed | True | 2015〜2025発行 | XFER-equipment-CROSS-W4 (opus/high) | 三層構造の駆動差（需要側事業の有無）を他業種（ガス・総合商社・不動産・建設）のJ-STAGE所属件数で検定（RUN-XE-02） | 電力3社と同じく本体が技術者・運転者のガス3社では本体所属の空調研究が存在（東京ガス134件）し、三層のうち「研究＝本体」は電力外にも成立する。しかし需要側事業（店舗・DC・賃貸ビル）を持つ総合商社5社・東武は本体所属0件で、需要側事業の有無は本体研究の有無を説明しない（中央値：あり5件、なし90件）。電源開発の例外（4/239件）は電力内では維持。駆動差は「需要側事業」より「本体が設計・施工・運転を担うか」で表す方が他業種まで説明できる。 | K-XE-002 |
| V-XE-005 | H-PWR-E-07 | inconclusive | True | FY2019〜FY2025 | XFER-equipment-CROSS-W4 (opus/high) | 資本財（カテゴリ2）/設備投資の一定比を不動産（三菱地所）に転用（RUN-XE-03） | 三菱地所の比は3.42→1.43（変動係数0.30、前年比最大27%）で一定比にならず、電源開発の3.32（変動係数<1%）型の金額按分は業種横断の性質ではない。電力会社についての予測（FY2022〜2025のCV<2%等）は本データでは検定できない。 |  |

## 転用（11）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|
| X-PWR-E-003 | H-CHUBU-E-01 | CHUBU | JPOWER | not_applicable | V-PWR-E-009 | 電源開発には配電網と上場の系列設備工事会社が無く、施工はJ-POWERハイテック（連結子会社）。比較構造が成立しない。 |
| X-PWR-E-006 | H-KEPCO-E-02 | KEPCO | JPOWER | partially_supported | V-PWR-E-015 | 電源開発は空調関連文献比率1.3%で本体の研究機能が薄く、元仮説の『親会社に空調研究なし』に近いが、需要側事業が無いという前提条件の差がある。 |
| X-PWR-E-009 | H-JPOWER-E-03 | JPOWER | KEPCO | not_applicable | V-PWR-E-014 | 関西電力は揚水動力を自社発受電の控除として内部処理（C-PWR-E-017）。揚水動力を購入する卸電気事業者固有の境界問題。 |
| X-PWR-E-010 | H-JPOWER-E-01 | JPOWER | TEPCO | not_applicable | V-PWR-E-012 | 東京電力の火力はJERA（持分法）へ承継済で、石炭火力の環境設備・灰は連結外。JERAはクラスタ外。 |
| X-PWR-E-011 | H-JPOWER-E-01 | JPOWER | CHUBU | not_applicable | V-PWR-E-012 | 中部電力の火力もJERAへ承継済（C-CHUBU-E-002）。 |
| X-PWR-E-012 | H-JPOWER-E-01 | JPOWER | KEPCO | proposed | V-PWR-E-012 | 関西電力は舞鶴等の石炭火力を連結内に保有。ESGデータ（kepco.co.jp 403）が得られず未検定。転用する場合は改訂版H-PWR-E-10を用いること。 |
| X-PWR-E-013 | H-KEPCO-E-03 | KEPCO | JPOWER | supported | V-PWR-E-007 | 電源開発も資本財を設備投資額×原単位で算定し、比が3.29〜3.34 t/百万円で一定（C-PWR-E-013）。 |
| X-PWR-E-016 | H-CHUBU-E-03 | CHUBU | JPOWER | refuted | V-PWR-E-011 | 送変電比率21.8〜23.5%。 |
| X-PWR-E-021 | H-JPOWER-E-04 | JPOWER | TEPCO | refuted | V-PWR-E-001,V-PWR-E-015 | 東京電力では建築設備の研究・職務がHD・PG・JFS・東電設計で可視化されており、『建築設備職務は独立に可視化されない』は電力一般ではない。 |
| X-XE-002 | H-PWR-E-12 | PWR | ガス（クラスタ外）・TRG・RED・GCN | partially_supported | V-XE-002 | 「研究＝本体」はガス会社に転用可。駆動差を「需要側事業の有無」とする部分は商社・東武で不成立（需要側事業があっても本体研究なし）。 |
| X-XE-005 | H-PWR-E-07 | PWR | RED（三菱地所） | refuted | V-XE-005 | 三菱地所のカテゴリ2/設備投資は変動係数0.30。金額按分一定比は電力（電源開発・関西電力）の算定慣行で、業種横断の性質ではない。 |

## 反例（2）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-PWR-E-008 | H-JPOWER-E-01 | S-JPOWER-E-002／S-PWR-E-012 | JPOWER | returned | JPOWER-equipment-validation | FY2025のNOx・SOx原単位が-28%・-29%（石炭1t当たりでも-28%・-25%）で予測『0.2倍を超えて増減しない』に反し、FY2022の石炭灰有効利用率95.8%は予測範囲92〜95%の外。 |
| K-XE-002 | H-PWR-E-12 | J-STAGE所属：総合商社5社・東武（TRG/RED） | TEPCO,KEPCO,CHUBU,JPOWER | returned | TEPCO-equipment-validation,KEPCO-equipment-validation,CHUBU-equipment-validation,JPOWER-equipment-validation | 需要側事業（店舗・DC・賃貸ビル）を持つ総合商社・東武の本体所属の空調研究は0件で、三層構造の駆動差を「需要側事業の有無」とすると他業種で破綻する。本体が設計・施工・運転を担うかで書き直すべき。 |
