# 証拠パック｜SOJITZ｜equipment（正本台帳からの自動生成・引用は各レコードIDで行う）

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

## 資料（11）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-005 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 2768.T (Sojitz Corporation) | https://query1.finance.yahoo.com/v8/finance/chart/2768.T?range=max&interval=1mo&events=div,split |
| S-SOJITZ-E-001 | securities_report | 双日株式会社 | 2015-06-23 | FY2014 第12期 (2014-04〜2015-03) | full |  | 双日株式会社 有価証券報告書 FY2014 第12期 (2014-04〜2015-03) | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S1005380.pdf |
| S-SOJITZ-E-002 | securities_report | 双日株式会社 | 2019-06-20 | FY2018 第16期 (2018-04〜2019-03) | partial |  | 双日株式会社 有価証券報告書 FY2018 第16期 (2018-04〜2019-03) | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100G2FC.pdf |
| S-SOJITZ-E-003 | securities_report | 双日株式会社 | 2020-06-18 | FY2019 第17期 (2019-04〜2020-03) | partial |  | 双日株式会社 有価証券報告書 FY2019 第17期 (2019-04〜2020-03) | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100ISNN.pdf |
| S-SOJITZ-E-004 | securities_report | 双日株式会社 | 2021-06-18 | FY2020 第18期 (2020-04〜2021-03) | partial |  | 双日株式会社 有価証券報告書 FY2020 第18期 (2020-04〜2021-03) | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100LJNH.pdf |
| S-SOJITZ-E-005 | securities_report | 双日株式会社 | 2022-06-17 | FY2021 第19期 (2021-04〜2022-03) | partial |  | 双日株式会社 有価証券報告書 FY2021 第19期 (2021-04〜2022-03) | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100O6U4.pdf |
| S-SOJITZ-E-006 | securities_report | 双日株式会社 | 2023-06-20 | FY2022 第20期 (2022-04〜2023-03) | partial |  | 双日株式会社 有価証券報告書 FY2022 第20期 (2022-04〜2023-03) | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100QYMO.pdf |
| S-SOJITZ-E-007 | securities_report | 双日株式会社 | 2024-06-18 | FY2023 第21期 (2023-04〜2024-03) | partial |  | 双日株式会社 有価証券報告書 FY2023 第21期 (2023-04〜2024-03) | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100TMUB.pdf |
| S-SOJITZ-E-008 | securities_report | 双日株式会社 | 2025-06-16 | FY2024 第22期 (2024-04〜2025-03) | full |  | 双日株式会社 有価証券報告書 FY2024 第22期 (2024-04〜2025-03) | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100VY7S.pdf |
| S-SOJITZ-E-009 | securities_report | 双日株式会社 | 2026-06-09 | FY2025 第23期 (2025-04〜2026-03) | full |  | 双日株式会社 有価証券報告書 FY2025 第23期 (2025-04〜2026-03) | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100Y9EI.pdf |
| S-SOJITZ-E-010 | company_web | 双日株式会社 | 2026 | FY2025 | metadata_only |  | 双日 サステナビリティ 環境データ案内ページ（数値本体は別PDF「環境データサマリ」で未取得） | https://www.sojitz.com/jp/sustainability/sojitz_esg/e/data/ |

## 査読記録の範囲と限界（10）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-SOJITZ-E-001 | S-SOJITZ-E-001 | partial | 全261頁相当のうち上記節のみ。連結財務諸表注記・役員の状況は未読。pypdfでテキスト抽出（pdftotextは日本語フォント不足で不可）。表の段組みが崩れる箇所があり数値は原表で目視対応付けした。取得文書内の指示的文言は確認されなかった。 |
| R-SOJITZ-E-002 | S-SOJITZ-E-002 | excerpt | 本文は未精読。pypdfでテキスト抽出（pdftotextは日本語フォント不足で不可）。表の段組みが崩れる箇所があり数値は原表で目視対応付けした。取得文書内の指示的文言は確認されなかった。 |
| R-SOJITZ-E-003 | S-SOJITZ-E-003 | excerpt | 上記抜粋のみ。pypdfでテキスト抽出（pdftotextは日本語フォント不足で不可）。表の段組みが崩れる箇所があり数値は原表で目視対応付けした。取得文書内の指示的文言は確認されなかった。 |
| R-SOJITZ-E-004 | S-SOJITZ-E-004 | excerpt | 本文未精読。pypdfでテキスト抽出（pdftotextは日本語フォント不足で不可）。表の段組みが崩れる箇所があり数値は原表で目視対応付けした。取得文書内の指示的文言は確認されなかった。 |
| R-SOJITZ-E-005 | S-SOJITZ-E-005 | excerpt | 表の事業本部列と項目の対応は抽出テキストから推定（段組み崩れ）。pypdfでテキスト抽出（pdftotextは日本語フォント不足で不可）。表の段組みが崩れる箇所があり数値は原表で目視対応付けした。取得文書内の指示的文言は確認されなかった。 |
| R-SOJITZ-E-006 | S-SOJITZ-E-006 | excerpt | 本文未精読。pypdfでテキスト抽出（pdftotextは日本語フォント不足で不可）。表の段組みが崩れる箇所があり数値は原表で目視対応付けした。取得文書内の指示的文言は確認されなかった。 |
| R-SOJITZ-E-007 | S-SOJITZ-E-007 | excerpt | 本文未精読。pypdfでテキスト抽出（pdftotextは日本語フォント不足で不可）。表の段組みが崩れる箇所があり数値は原表で目視対応付けした。取得文書内の指示的文言は確認されなかった。 |
| R-SOJITZ-E-008 | S-SOJITZ-E-008 | partial | 全261頁中の上記節。役員の状況・ガバナンス・財務諸表の他注記は未読。pypdfでテキスト抽出（pdftotextは日本語フォント不足で不可）。表の段組みが崩れる箇所があり数値は原表で目視対応付けした。取得文書内の指示的文言は確認されなかった。 |
| R-SOJITZ-E-009 | S-SOJITZ-E-009 | partial | 全体のうち上記節。FY2025のScope1/2は速報値で第三者保証前。pypdfでテキスト抽出（pdftotextは日本語フォント不足で不可）。表の段組みが崩れる箇所があり数値は原表で目視対応付けした。取得文書内の指示的文言は確認されなかった。 |
| R-SOJITZ-E-010 | S-SOJITZ-E-010 | metadata | 数値PDFは未取得。Scope3カテゴリ11・エネルギー使用量・施設認証は欠測。 |

## 主張（36）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-SOJITZ-E-001 | fact | 2003〜2005 | connections | 双日の前身持株会社は2003年4月にニチメンと日商岩井が株式移転で設立したニチメン・日商岩井ホールディングスであり、2004年4月に両子会社が合併して「双日株式会社」となり、2005年10月に旧双日を合併して現商号の双日株式会社となった。 | S-SOJITZ-E-008@PDF p.4 【沿革】(support) | 沿革は有報の要約記載。統合後の技術・設備部門の継承内容は本資料からは不明。 |
| C-SOJITZ-E-002 | fact | 1862〜1968 | connections | 前身の系譜は、ニチメンが日本綿花（1892年設立）、日商岩井が日商（鈴木商店系、1928年設立）と岩井産業（岩井商店系）の1968年合併に由来すると有報に記載されている。 | S-SOJITZ-E-008@PDF p.4 【沿革】注1・2(support) | 有報の注記による。鈴木商店の再建・破綻期の設備関連事業内容は未調査。 |
| C-SOJITZ-E-003 | fact | 2006〜2015 | connections | 2006年8月に双日都市開発を、2015年4月に双日プラネット・ホールディングスを双日本体が合併しており、不動産開発や生活関連の機能は子会社から本体事業へ取り込まれた時期がある。 | S-SOJITZ-E-008@PDF p.4 【沿革】(support) | 合併後の事業が現在どの部署に位置するかは未確認。法人境界は変化している。 |
| C-SOJITZ-E-004 | fact | FY2014 | connections,energy | FY2014有報の機械セグメントは取扱商品に設備機器、電力関連設備（発電・変電・送電設備等）、産業用プラント設備機器全般等を挙げており、設備は自社製造でなく商社の取扱商品・事業として位置づけられている。 | S-SOJITZ-E-001@PDF p.6 【事業の内容】機械(support) | 「設備機器」が建築設備（空調等）を含むかは記載なし。 |
| C-SOJITZ-E-005 | fact | FY2014,FY2024,FY2025 | people_roles,connections | 研究開発活動の欄は、FY2014・FY2024・FY2025の有報のいずれも「特記事項はありません」であり、連結ベースで開示されるR&D費用は確認されない。 | S-SOJITZ-E-001@PDF p.19 【研究開発活動】(support); S-SOJITZ-E-008@PDF p.63 【研究開発活動】(support); S-SOJITZ-E-009@PDF p.56 【研究開発活動】(support) | 特記事項なしはR&Dゼロの証明ではない（事業会社内の技術活動は開示対象外の可能性）。中間年度は未確認。 |
| C-SOJITZ-E-006 | fact | FY2014 | connections | FY2014時点でデータセンター・ホスティングを手がけるさくらインターネットが双日の連結子会社として機械セグメントに記載されていた。 | S-SOJITZ-E-001@PDF p.6 【事業の内容】機械セグメント(support) | 当該社の設備（空調・電力）の実態や保有割合は未確認。現在の持分は未調査。 |
| C-SOJITZ-E-007 | fact | FY2014 | energy,connections | FY2014有報は国内で総事業費約350億円のメガソーラー建設を進め、小清水・球磨錦町の太陽光発電所が完工し商業運転に入ったと記載している。 | S-SOJITZ-E-001@PDF p.28 【経営成績】等(support) | 発電設備の仕様・効率は未取得。商社が出資・事業主体となる発電資産の例。 |
| C-SOJITZ-E-008 | fact | FY2019 | connections,hvac_air | FY2019有報は、国内で大規模データセンターを運営していると記述し、通信タワー事業と併せて情報通信インフラの拡大を目指すとしている。 | S-SOJITZ-E-003@PDF p.17 【事業環境】情報通信分野(support) | 運営主体の法人・規模・空調/電力効率指標は未記載。 |
| C-SOJITZ-E-009 | fact | FY2019 | connections,energy | FY2019有報は産業基盤・都市開発の方針として、工業団地入居企業向けに電気・上下水道など基幹インフラの安定供給や物流・ITサポートのサービス拡充、J-REIT運用や収益不動産の開発・保有を挙げている。 | S-SOJITZ-E-003@PDF p.18 【事業環境】産業基盤・都市開発(support) | 電力・熱の供給方式（自家発・購入）、空調等の建築設備は記述なし。 |
| C-SOJITZ-E-010 | fact | FY2021 | thermal,energy,connections | FY2021有報のTCFDシナリオ分析表には、不動産運営事業の機会として「省エネビル、ZEB・ZEH」、生活産業・アグリビジネス分野の機会として「廃熱利用」が列挙されているが、具体的な物件・数値は示されていない。 | S-SOJITZ-E-005@PDF p.18 TCFD機会表(support) | ZEBの語はFY2018〜FY2025の9文書中この1文書のみで確認（キーワード走査）。方針的列挙であり実施実績ではない。 |
| C-SOJITZ-E-011 | fact | FY2024-FY2025 | connections | FY2024有報の事業の内容では、航空・社会インフラ本部が産業・都市インフラ事業として工業団地、住宅、オフィス、スマートシティ、データセンターを扱うと記載されている。 | S-SOJITZ-E-008@PDF p.5 【事業の内容】(support); S-SOJITZ-E-009@PDF p.5 【事業の内容】(support) | 扱いの形態（開発・出資・運営）や物件数は記載なし。 |
| C-SOJITZ-E-012 | fact | FY2024 | energy,connections | FY2024の増益要因として、米国省エネルギーサービス事業会社の取引増加と米国電気設備工事事業会社の取得が有報に挙げられ、省エネ・ESCO事業の収益拡大が当期純利益増の説明に用いられた。 | S-SOJITZ-E-008@PDF p.57 【経営成績】(support); S-SOJITZ-E-008@PDF p.60 セグメント別増減(support) | 事業単独の収益・利益額は開示されておらず、寄与度は定量化できない。 |
| C-SOJITZ-E-013 | fact | 2024-10 | energy,connections | 双日は2024年10月11日に米国の電気設備工事・保守点検会社Freestate Electricの持分90%を取得し、取得理由を電化・脱炭素ニーズの多様化と省エネルギーサービスとの連携による一貫提供体制の構築としている。 | S-SOJITZ-E-008@PDF p.231 企業結合注記(support); S-SOJITZ-E-009@PDF p.147 企業結合注記(support) | 取得額・のれん額はここでは未抽出。受注先や設備の種類（空調含むか）は不明。 |
| C-SOJITZ-E-014 | fact | FY2025 | connections,hvac_air,energy | FY2025有報はエネルギーソリューション事業として、米国でMcClure社を買収して参入しFreestate社を追加し、豪州ではEllisAir社・Climatech社の買収により省エネやデータセンター関連サービスを含む事業を展開し、米国・豪州で「カタマリ化」を図ると記載している。 | S-SOJITZ-E-009@PDF p.14 【経営方針】(support) | 各社の事業内容（空調工事か電気工事か等）は有報本文では特定できない。社名から空調業務を推測しない。 |
| C-SOJITZ-E-015 | fact | FY2025 | energy,wlc | 双日は2050年までのScope1・2ネットゼロを掲げ、2019年度事業対象でエネルギー起源CO2を2030年までに6割削減（うちScope2は2030年ネットゼロ）、2024年度事業対象でGHGを2035年までに4割削減（うちScope2はネットインパクトゼロ）とする目標を示し、2030年目標の進捗は4割程度削減としている。 | S-SOJITZ-E-009@PDF p.23 【指標および目標】(support) | 目標の対象事業は固定（2019年度/2024年度時点）で、新規取得事業の扱いが異なる。 |
| C-SOJITZ-E-016 | fact | FY2021-FY2025 | energy,wlc | FY2025有報の排出量表（ロケーション基準）はScope1+2を2021年度94万t→2022年度96万t→2023年度78万t→2024年度80万t→2025年度（速報）82万t-CO2eとし、2025年度はScope1が55万t、Scope2が27万tである。 | S-SOJITZ-E-009@PDF p.24 排出量表(support) | 2025年度は速報。マーケット基準は2023〜2025年度のみ（78,78,81万t）。 |
| C-SOJITZ-E-017 | fact | FY2025 | energy,connections | 排出量の算定範囲は双日単体（オフィス以外の拠点を含む）、国内外の全連結子会社、および経営支配力アプローチで報告対象となるUnincorporated Joint Ventureである。 | S-SOJITZ-E-009@PDF p.24 排出量表注記(support) | 建物種別・所在別の内訳（空調エネルギー分）は非開示。 |
| C-SOJITZ-E-018 | fact | FY2024 | energy,wlc | 2024年度のScope1+2合計は、FY2024有報では71万t（速報値、過年度は範囲見直しでリステート）と記載されたが、FY2025有報では80万t（ロケーション基準）と記載されており、約9万tの差がある。 | S-SOJITZ-E-009@PDF p.24 2024年度=80万t(support); S-SOJITZ-E-008@PDF p.27 2024年度=71万t（速報）(context) | 差の原因（算定範囲拡大・速報から確定への更新・リステート）は有報本文から特定できない。 |
| C-SOJITZ-E-019 | inference | FY2025 | energy,thermal | Scope1（燃料の直接排出）がScope1+2の約3分の2を占め、Scope2（購入電力・熱）は2025年度速報で約27万t（約33%）であり、双日グループ排出の主体は建物の空調電力ではなく事業会社の燃料使用（発電等）側にあるとみられる。 | S-SOJITZ-E-009@PDF p.24 排出量表の内訳から算出(support) | Scope1の内訳（発電事業・船舶・工場等）が非開示のため、オフィス・施設空調由来の寄与は未確認。 |
| C-SOJITZ-E-020 | fact | FY2024 | energy | 双日の脱炭素ロードマップは、再エネの不安定さを補完するトランジション期間を想定し、高効率ガス火力発電と省エネルギーサービス事業の推進をトランジション事業と位置づけている。 | S-SOJITZ-E-008@PDF p.24 【サステナビリティ】(support); S-SOJITZ-E-008@PDF p.25 【サステナビリティ】(support) | ロードマップの技術前提は定性的。 |
| C-SOJITZ-E-021 | fact | FY2024 | energy,wlc | 双日はScope3の全セクター計測を完了したとし、削減貢献量（Scope4）を「（IEA 2023年世界火力発電原単位843g/kWh－当社発電原単位）×発電量」等で定義している。 | S-SOJITZ-E-008@PDF p.26 【指標と目標】(support) | Scope3カテゴリ別（特にカテゴリ11：販売製品の使用）の数値はEDINET本文になく、ESGデータ集PDFは未取得。 |
| C-SOJITZ-E-022 | fact | FY2024 | thermal,energy | 物理リスク分析では、WRI Aqueductで水リスクが「Extremely High」「High」の地点にある非オフィス資産（製造・加工工場等）の有形固定資産を財務影響額とし、約290億円と算定している。 | S-SOJITZ-E-008@PDF p.25 【気候変動】物理リスク(support) | 熱環境（猛暑）や設備の熱負荷への影響分析は確認されない。洪水・水リスクが中心。 |
| C-SOJITZ-E-023 | fact | FY2025 | wlc,connections | 木材調達では、認証材（FSC・PEFC等）をレベルAとするトレーサビリティ区分で調達を管理しており、指標は認証・トレーサビリティ基準であって、建材の炭素排出量（体化炭素）の算定指標ではない。 | S-SOJITZ-E-009@PDF p.27 【木材調達】(support) | 有報のみの確認。双日建材など建材取扱会社の個別環境データ（EPD等）は未調査。 |
| C-SOJITZ-E-024 | inference | FY2014-FY2025 | hvac_air,thermal,people_roles,wlc | FY2014〜FY2025の有報9文書の全文走査で、空調・換気・熱供給・地域冷暖房・建築設備士・管工事・エネルギー管理士・電気集塵・クリーンルーム・冷凍機の語は一度も検出されず、ZEBは1文書（FY2021）、「ライフサイクル」は2文書（航空機関連の文脈）にのみ現れた。 | S-SOJITZ-E-008@走査結果（全9文書）(context) | 有報に記載がないことは事業が存在しないことの証明ではない（重要性基準による非開示）。 |
| C-SOJITZ-E-025 | fact | FY2014-FY2025 | people_roles | 提出会社の従業員数は2,246名（FY2014、平均年齢42.3歳）から2,519名（FY2025、平均年齢40.5歳）へ増え、平均年間給与は約1,068万円から約1,257万円へ上昇した。 | S-SOJITZ-E-001@PDF p.11 【従業員の状況】(support); S-SOJITZ-E-009@PDF p.117 【従業員の状況】(support) | 提出会社単体。連結は別。給与は賞与・残業を含む平均で職種別ではない。 |
| C-SOJITZ-E-026 | fact | FY2024 | people_roles,connections | FY2024末の連結従業員は25,118名で、提出会社の就業人員2,049名のうち「その他」（全社・管理部門等）が986名、航空・社会インフラ143名、エネルギー・ヘルスケア169名であり、連結人員の大半（約92%以上）は事業会社が占める。 | S-SOJITZ-E-008@PDF p.10 【従業員の状況】(support) | 「その他」の職種内訳は非開示。事業会社人員の職種（施工・保守等）は不明。 |
| C-SOJITZ-E-027 | fact | FY2025 | people_roles | FY2025有報は配置・育成のリスクと施策として、営業/職能間・本部跨ぎの異動や計画的なジョブローテーション、指導員・メンター制度、次世代リーダーの早期登用、役割等級別の研修を挙げている。 | S-SOJITZ-E-009@PDF p.37 【人的資本】(support) | 技術職・設備専門職に限定した制度の記述はない。 |
| C-SOJITZ-E-028 | fact | FY2025 | people_roles | FY2025（2025年度）に人材育成の研修体系を見直し、必修研修を減らして個々の特性に合わせた機会を提供する方向へ変更したと有報に記載されている。 | S-SOJITZ-E-009@PDF p.32 【人的資本】(support) | 設備・技術系研修の有無は不明。 |
| C-SOJITZ-E-029 | inference | FY2014-FY2025 | people_roles | 建築設備士・管工事施工管理技士・エネルギー管理士等の設備系資格や、設備・環境工学の専門職位・部署を示す記述は、有報9文書の範囲では確認されなかった。 | S-SOJITZ-E-009@走査結果（資格語ゼロ）(context) | 採用・社員紹介ページ（recruitment）は今回取得できておらず、本体や事業会社での配置は未確認。 |
| C-SOJITZ-E-030 | fact | FY2024 | connections,wlc | 投資不動産は原価モデルで会計処理され、公正価値は社外不動産鑑定士の鑑定評価書等に基づきレベル3に区分されており、開示される資産評価の指標は賃料・鑑定価格であって建物の設備性能指標（ZEB、BELS等）ではない。 | S-SOJITZ-E-008@PDF p.169 注記10 投資不動産(support) | 個別物件の性能認証の有無は別資料（物件プレス等）で未確認。 |
| C-SOJITZ-E-031 | fact | FY2024-FY2026 | connections,energy | ベトナムの工業団地インフラ設備を保有するLong Duc Investment（ドンナイ省）が主要設備に掲載され、2026年4月1日付で社名がSOJITZ INFRASTRUCTURE VIETNAM COMPANYへ変更されると注記されている。 | S-SOJITZ-E-008@PDF p.5 【設備の状況】(support); S-SOJITZ-E-009@PDF p.9 【事業の内容】注(support) | 団地内の電力・給排水・熱供給の仕様は非記載。 |
| C-SOJITZ-E-032 | fact | FY2024 | energy,connections | FY2024有報の主要設備には国内外の太陽光発電所（例：福岡県飯塚市、チリ・タラパカ州）が事業会社の設備として掲載されている。 | S-SOJITZ-E-008@PDF p.65 【設備の状況】(support) | 数値列は列名が抽出で崩れ未確定のため帳簿額としては使わない。 |
| C-SOJITZ-E-033 | fact | FY2023-FY2024 | energy,connections | エネルギー・ヘルスケアセグメントの「海外省エネルギーサービス事業」には資金生成単位としてのれんが配分され、帳簿価額は2024年3月末12,513百万円、2025年3月末12,356百万円で、減損テストの割引率は9.7〜15.8％（前期）、8.8〜15.2％（当期）である。 | S-SOJITZ-E-008@PDF p.165 注記 のれん(support) | のれん額は事業規模の代理指標にすぎず、設備資産の運用成果ではない。 |
| C-SOJITZ-E-034 | fact | FY2025 | wlc,connections | 連結子会社の双日建材は住宅建材・木材製品等を扱う商社機能を持つ子会社として、生活産業・アグリビジネスに属して記載されている。 | S-SOJITZ-E-009@PDF p.6 【事業の内容】関係会社(support) | 取扱品目の炭素データ・調達仕様は未確認。 |
| C-SOJITZ-E-035 | fact | FY2014,FY2025 | connections | 連結業績は、FY2014の収益1兆8,097億円・当期純利益331億円（親会社帰属）から、FY2025の収益2兆7,574億円・当期純利益1,036億円へ拡大した。 | S-SOJITZ-E-001@PDF p.2 【主要な経営指標等】(support); S-SOJITZ-E-009@PDF p.2 【主要な経営指標等】(support) | いずれもIFRS。FY2014側は指標開始年度の比較。 |
| C-SOJITZ-E-036 | interpretation | FY2024-FY2025 | connections,people_roles | 設備・環境工学との接続は、(a)ESCO・電気設備工事（米豪の事業会社、直接）、(b)工業団地・データセンター・不動産（間接）、(c)建材・木材調達（潜在）、(d)空調機器・換気・空気清浄・熱供給（確認されず＝未確認〜非関連）に分類でき、実際の設計・施工・運転・保守の担い手は双日本体ではなく事業会社・投資先である。 | S-SOJITZ-E-009@PDF p.14 【経営方針】(support) | 分類は有報記述のみから。事業会社の個別開示（Freestate等）は未取得。 |

## 数値（34）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-017 | share_price_first_available_monthly_close | 2000-01-31 | 3750.0 | JPY | listed share (ticker 2768.T) | S-CORE-005@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-018 | share_price_latest_monthly_close | 2026-12-04 | 5017.0 | JPY | listed share (ticker 2768.T) | S-CORE-005@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-019 | share_price_max_drawdown_monthly | 2001-05-31→2012-09-30 | -0.9497 | ratio | listed share (ticker 2768.T) | S-CORE-005@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-020 | share_price_cagr_ex_dividend | 2000-01-31〜2026-12-04 | 0.0109 | ratio/yr | listed share (ticker 2768.T) | S-CORE-005@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-SOJITZ-E-001 | revenue | FY2014 (2014-04-01〜2015-03-31) | 1809701 | 百万円 | 連結 | S-SOJITZ-E-001@PDF p.2 主要な経営指標等 | IFRS、原値、名目 |
| M-SOJITZ-E-002 | net_income_parent | FY2014 (2014-04-01〜2015-03-31) | 33075 | 百万円 | 連結 | S-SOJITZ-E-001@PDF p.2 主要な経営指標等 | IFRS、原値、名目（親会社所有者帰属） |
| M-SOJITZ-E-003 | revenue | FY2025 (2025-04-01〜2026-03-31) | 2757350 | 百万円 | 連結 | S-SOJITZ-E-009@PDF p.2 主要な経営指標等 | IFRS、原値、名目 |
| M-SOJITZ-E-004 | net_income_parent | FY2025 (2025-04-01〜2026-03-31) | 103611 | 百万円 | 連結 | S-SOJITZ-E-009@PDF p.2 主要な経営指標等 | IFRS、原値、名目（親会社所有者帰属） |
| M-SOJITZ-E-005 | total_assets | FY2025 (2026-03-31時点) | 3648023 | 百万円 | 連結 | S-SOJITZ-E-009@PDF p.2 主要な経営指標等 | IFRS、原値、名目 |
| M-SOJITZ-E-006 | employees_parent_company | FY2014 (2015-03-31時点) | 2246 | 人 | 単体（提出会社） | S-SOJITZ-E-001@PDF p.11 【従業員の状況】(2) | 就業人員ではなく提出会社の従業員数（出向者等の扱いは有報注記） |
| M-SOJITZ-E-007 | employees_parent_company | FY2018 (2019-03-31時点) | 2410 | 人 | 単体（提出会社） | S-SOJITZ-E-002@PDF p.10 【従業員の状況】(2) | 就業人員ではなく提出会社の従業員数（出向者等の扱いは有報注記） |
| M-SOJITZ-E-008 | employees_parent_company | FY2019 (2020-03-31時点) | 2460 | 人 | 単体（提出会社） | S-SOJITZ-E-003@PDF p.10 【従業員の状況】(2) | 就業人員ではなく提出会社の従業員数（出向者等の扱いは有報注記） |
| M-SOJITZ-E-009 | employees_parent_company | FY2020 (2021-03-31時点) | 2551 | 人 | 単体（提出会社） | S-SOJITZ-E-004@PDF p.10 【従業員の状況】(2) | 就業人員ではなく提出会社の従業員数（出向者等の扱いは有報注記） |
| M-SOJITZ-E-010 | employees_parent_company | FY2021 (2022-03-31時点) | 2558 | 人 | 単体（提出会社） | S-SOJITZ-E-005@PDF p.9 【従業員の状況】(2) | 就業人員ではなく提出会社の従業員数（出向者等の扱いは有報注記） |
| M-SOJITZ-E-011 | employees_parent_company | FY2022 (2023-03-31時点) | 2523 | 人 | 単体（提出会社） | S-SOJITZ-E-006@PDF p.10 【従業員の状況】(2) | 就業人員ではなく提出会社の従業員数（出向者等の扱いは有報注記） |
| M-SOJITZ-E-012 | employees_parent_company | FY2023 (2024-03-31時点) | 2513 | 人 | 単体（提出会社） | S-SOJITZ-E-007@PDF p.10 【従業員の状況】(2) | 就業人員ではなく提出会社の従業員数（出向者等の扱いは有報注記） |
| M-SOJITZ-E-013 | employees_parent_company | FY2024 (2025-03-31時点) | 2486 | 人 | 単体（提出会社） | S-SOJITZ-E-008@PDF p.10 【従業員の状況】(2) | 就業人員ではなく提出会社の従業員数（出向者等の扱いは有報注記） |
| M-SOJITZ-E-014 | employees_parent_company | FY2025 (2026-03-31時点) | 2519 | 人 | 単体（提出会社） | S-SOJITZ-E-009@PDF p.117 【従業員の状況】(2) | 就業人員ではなく提出会社の従業員数（出向者等の扱いは有報注記） |
| M-SOJITZ-E-015 | average_age_parent | FY2014 (2015-03-31時点) | 42.3 | 歳 | 単体（提出会社） | S-SOJITZ-E-001@PDF p.11 【従業員の状況】(2) | 原値 |
| M-SOJITZ-E-016 | average_age_parent | FY2025 (2026-03-31時点) | 40.5 | 歳 | 単体（提出会社） | S-SOJITZ-E-009@PDF p.117 【従業員の状況】(2) | 原値 |
| M-SOJITZ-E-017 | consolidated_employees | FY2024 (2025-03-31時点) | 25118 | 人 | 連結 | S-SOJITZ-E-008@PDF p.2 【従業員の状況】(1) | 臨時従業員は別掲[5,547] |
| M-SOJITZ-E-018 | ghg_scope1_plus2_location_based | FY2021 | 940000 | t-CO2e | グループ（単体・連結子会社・UJV） | S-SOJITZ-E-009@PDF p.24 排出量表（万t表記を換算） | ロケーション基準、有報表の万t値×10,000 |
| M-SOJITZ-E-019 | ghg_scope1_plus2_location_based | FY2023 | 780000 | t-CO2e | グループ（単体・連結子会社・UJV） | S-SOJITZ-E-009@PDF p.24 排出量表（万t表記を換算） | ロケーション基準、万t値×10,000 |
| M-SOJITZ-E-020 | ghg_scope1_plus2_location_based | FY2024 (FY2025有報の値) | 800000 | t-CO2e | グループ（単体・連結子会社・UJV） | S-SOJITZ-E-009@PDF p.24 排出量表（万t表記を換算） | ロケーション基準、改訂後と思われる値 |
| M-SOJITZ-E-021 | ghg_scope1_plus2_location_based | FY2024 (FY2024有報の速報値) | 710000 | t-CO2e | グループ | S-SOJITZ-E-008@PDF p.27 Scope1/2推移表（万t表記を換算） | 速報値、2020年度以降の新規事業を含む総量、後に改訂 |
| M-SOJITZ-E-022 | ghg_scope1_plus2_location_based | FY2025 (速報) | 820000 | t-CO2e | グループ（単体・連結子会社・UJV） | S-SOJITZ-E-009@PDF p.24 排出量表（万t表記を換算） | 速報値・第三者保証前 |
| M-SOJITZ-E-023 | ghg_scope1 | FY2025 (速報) | 550000 | t-CO2e | グループ（単体・連結子会社・UJV） | S-SOJITZ-E-009@PDF p.24 排出量表（万t表記を換算） | 速報値 |
| M-SOJITZ-E-024 | ghg_scope2_location_based | FY2025 (速報) | 270000 | t-CO2e | グループ（単体・連結子会社・UJV） | S-SOJITZ-E-009@PDF p.24 排出量表（万t表記を換算） | ロケーション基準、速報値 |
| M-SOJITZ-E-025 | ghg_scope1_plus2_market_based | FY2025 (速報) | 810000 | t-CO2e | グループ（単体・連結子会社・UJV） | S-SOJITZ-E-009@PDF p.24 排出量表（万t表記を換算） | マーケット基準、速報値 |
| M-SOJITZ-E-026 | water_risk_exposed_ppe | FY2024 (2025-03-31時点) | 290 | 億円 | 連結（非オフィス資産） | S-SOJITZ-E-008@PDF p.25 物理リスク分析 | 有形固定資産（リース除く）の帳簿額ベース、WRI Aqueduct High以上地点 |
| M-SOJITZ-E-027 | goodwill_overseas_energy_saving_service | FY2024 (2025-03-31時点) | 12356 | 百万円 | セグメント（エネルギー・ヘルスケア） | S-SOJITZ-E-008@PDF p.165 注記 のれん配分 | IFRS、資金生成単位別のれん帳簿価額 |
| M-SOJITZ-E-028 | goodwill_overseas_energy_saving_service | FY2023 (2024-03-31時点) | 12513 | 百万円 | セグメント（エネルギー・ヘルスケア） | S-SOJITZ-E-008@PDF p.165 注記 のれん配分 | IFRS、資金生成単位別のれん帳簿価額 |
| M-SOJITZ-E-029 | ppe_intangible_investment_property | FY2024 (2025-03-31時点) | 3818 | 億円 | 連結 | S-SOJITZ-E-008@PDF p.59 資産増減表 | 有形・無形資産・投資不動産の合算（億円表記） |
| M-SOJITZ-E-030 | ppe_intangible_investment_property | FY2025 (2026-03-31時点) | 4206 | 億円 | 連結 | S-SOJITZ-E-009@PDF p.50 資産増減表 | 有形・無形資産・投資不動産の合算（億円表記） |

## 仮説（全版・全状態 3）

- **H-SOJITZ-E-01** v1 状態=candidate 置換元=- 作成=SOJITZ-equipment-W1 企業=SOJITZ
  - 主張：双日における設備・環境工学上の価値は、本体の技術保有ではなく、買収・出資した海外の省エネ・電気設備事業会社（ESCO、電気工事）を通じて資本として取り込まれ、観測可能な指標はのれん・収益寄与・買収事例に現れる。
  - 予測：今後の有報でもR&D欄は特記事項なしが続く（符号：不変）; 省エネ・エネルギーソリューション事業の買収事例と収益寄与の言及は増加する（FY2023→FY2025で増加方向）; 本体の設備専門職・資格の開示は出現しない ／ 反証条件：双日本体に設備技術の研究部門・専門職制度・R&D費用が開示される、または省エネ・電気設備事業が売却・縮小されて資本取込の増加傾向が止まる。
- **H-SOJITZ-E-02** v1 状態=candidate 置換元=- 作成=SOJITZ-equipment-W1 企業=SOJITZ
  - 主張：双日のScope1+2の年次変動は、設備の運用改善よりも事業ポートフォリオの入替（資産売却・取得・算定範囲変更）に支配され、同一年度の値が後続報告書で改訂される。
  - 予測：年度値が速報と確定で数万t規模で改訂される（FY2024で71万t→80万t）; 大型の取得・売却年度にScope1+2が同方向へ変動する; like-for-like（同一境界）の削減開示は少ない ／ 反証条件：同一境界で運用改善（高効率化等）により削減したと定量的に示す開示が現れる、または年次改訂幅が数％以内に収まる。
- **H-SOJITZ-E-03** v1 状態=candidate 置換元=- 作成=SOJITZ-equipment-W1 企業=SOJITZ
  - 主張：双日の都市・施設系事業（工業団地、データセンター、不動産）では、評価・開示の指標が土地・賃料・インフラ供給の安定性に置かれ、空調・換気・熱環境・WLCといった建築設備性能は事業価値の開示指標になっていない。
  - 予測：有報・TCFD表で施設性能指標の数値開示は引き続き出ない（走査でZEB 1/9文書、空調0/9文書）; 個別物件プレスでは認証への言及が一部ある可能性（要確認）; 性能の運用責任は入居者または運営事業会社が負い、双日本体の開示対象外となる ／ 反証条件：双日の工業団地・データセンター・不動産開発でPUE、BELS、ZEB、LCAなどの性能指標が経営指標または目標として開示される。

## 検証（0）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|

## 転用（0）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|

## 反例（0）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
