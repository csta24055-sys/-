# 大成建設｜設備・環境工学｜独立検証記録（総合建設クラスタ）

作成：XFER-equipment-GCN-W2（opus/high）・2026-12-06。独立初期考察（snapshot_v1、凍結済み）を読んだ後の共有後検証であり、初期考察とは別記録。

## 1. 検証結果

| 検証ID | 対象仮説 | 判定 | 方法（要約） | 未使用データ | データ期間 |
|---|---|---|---|---|---|
| V-GCN-E-008 | H-TAISEI-E-01 | inconclusive | 同業比較：ZEB化率の定義（面積比/件数比、ZEB相当の算入）と自社実証建物の有無を大林組・竹中と比較し、実証建物が識別変数になり得るかを点検。… | あり | FY2019〜FY2025 |
| V-GCN-E-009 | H-TAISEI-E-04 | mixed | 大成の損失期（FY2022〜FY2023）の経営成績と監査上の主要な検討事項の語の確認、同時期の清水（FY2023）・大林組（FY2021）の損失説明への転用。… | あり | FY2021〜FY2024 |
| V-GCN-E-010 | H-TAISEI-E-02 | supports | 同業転用：鹿島・大林組・竹中の性能・排出指標が設計値ベースか運用実測かを各社データで確認。… | あり | FY2019〜FY2025 |
| V-GCN-E-013 | H-TAISEI-E-03 | inconclusive | 同業転用：大林組・竹中の「実質ゼロ／削減」が環境価値（証書・再エネ電力調達）に依存する度合いを確認（建物LCAではなく企業Scope2での類推）。… | あり | FY2021〜FY2025 |

### V-GCN-E-008（H-TAISEI-E-01、inconclusive）
- 結果：大成（81%、面積比・単体）と大林組（69%、ZEB認証なしのZEB水準を含む）はZEB化率の定義が異なり直接比較できない。竹中はZEB件数（計画値、Oriented含む）が2025年に31→21件へ減少した。自社実証建物は5社とも保有しており、実証建物の有無は社間の識別変数にならない。反証条件（実証技術の採用実績が非公表で規制標準のみ）を判定する案件別データは未取得。判定：register（原文のまま登録、ただし競合仮説「規制追随」との識別には案件別の技術採用データが必須）。
- 参照：C-TAISEI-E-042, C-OBAYASHI-E-030, C-TAKENAKA-E-021, C-GCN-E-001
- 限界：案件別の技術採用データなし。各社の自社実証建物の網羅確認は未実施。

### V-GCN-E-009（H-TAISEI-E-04、mixed）
- 結果：大成の開示には設備要因の記載がなく予測1と整合。大林組FY2021も資材・労務のみ。しかし清水FY2023の監査人は「資材・設備工事価格の高騰」を明記しており（K-GCN-E-005）、設備工事価格は同時期の損失の構成要因として現れる。原予測2（工事損失引当金と建築損益の同方向）は会計上ほぼ同義反復で検定力がない。判定：revise→H-GCN-E-09。
- 参照：C-TAISEI-E-012, C-TAISEI-E-013, C-TAISEI-E-014, C-GCN-E-014, C-GCN-E-015
- 限界：KAM・MD&Aの語の検索（pdftotext）で、決算説明資料は未確認。寄与額は不明。

### V-GCN-E-010（H-TAISEI-E-02、supports）
- 結果：竹中の運用時CO2はCASBEEの設計値、鹿島の省エネ削減量は設計値×20年、大林組の運用時CO2削減量・削減率も設計施工案件の評価値で、顧客建物の複数年実測対設計の公表は取得資料に見られない。鹿島はEF Detector等の運用データ解析を提供するが結果の公表はない。予測1は同業にも成立し、運用実測の希少性はクラスタ共通の構造と判断。判定：register（原文のまま登録）。
- 参照：C-GCN-E-001, C-GCN-E-005, C-GCN-E-006, C-KAJIMA-E-020, C-TAISEI-E-024, C-TAISEI-E-026
- 限界：不在の確認は取得資料の範囲。学会論文（J-STAGE）での実測公表は未探索。

### V-GCN-E-013（H-TAISEI-E-03、inconclusive）
- 結果：大林組のScope2は電力使用量が増える中で証書調達により0となり、竹中もマーケット基準がロケーション基準より約42%小さい。会計上のゼロ・削減が物理的削減と乖離する構造は同業にも存在する。ただし大成のZCB（建物単位）の相殺内訳そのものは未取得で、反証条件は判定できない。判定：register（原文のまま登録）。
- 参照：C-OBAYASHI-E-035, C-GCN-E-020, C-TAISEI-E-036, C-TAISEI-E-040
- 限界：企業Scope2と建物LCAは算定対象が異なり類推にとどまる。

## 2. 転用（transfers）

### 当社から他社へ（転出）
- X-GCN-E-001：H-TAISEI-E-04 → SHIMIZU（refuted；V-GCN-E-009）清水FY2023の監査上の主要な検討事項が「資材・設備工事価格の高騰」を明記。設備工事価格が損失構成要因に現れないという予測は清水では不成立。適用条件：固定価格・契約〜調達ラグの長い国内大型建築。
- X-GCN-E-002：H-TAISEI-E-04 → OBAYASHI（partially_supported；V-GCN-E-009）大林組FY2021の損失説明・KAMは資材・労務価格のみで設備への言及なし。ただし開示粒度の問題で設備寄与の否定にはならない。
- X-GCN-E-016：H-TAISEI-E-02 → TAKENAKA（supported；V-GCN-E-010）竹中の運用時CO2はCASBEE設計値で実測の公表なし。
- X-GCN-E-017：H-TAISEI-E-02 → OBAYASHI（supported；V-GCN-E-010）運用時CO2削減量・削減率は設計施工案件の評価値。
- X-GCN-E-018：H-TAISEI-E-02 → KAJIMA（partially_supported；V-GCN-E-010）省エネ削減量は設計値×20年。運用データ解析サービス（EF Detector）はあるが結果の公表はない。
- X-GCN-E-019：H-TAISEI-E-03 → OBAYASHI（partially_supported；V-GCN-E-013）Scope2実質ゼロは証書調達（電力使用量は増加）。建物LCAではなく企業排出での類推。
- X-GCN-E-020：H-TAISEI-E-03 → TAKENAKA（partially_supported；V-GCN-E-013）マーケット基準がロケーション基準より約42%小（2025）。同上の類推。

### 他社から当社へ（転入）
- X-GCN-E-004：H-SHIMIZU-E-04（SHIMIZU発）→ 当社（supported；V-GCN-E-004）大成設備は大成建築売上の約3.9%で5社中最大比率だが、施工の大半はグループ外。
- X-GCN-E-014：H-KAJIMA-E-02（KAJIMA発）→ 当社（supported；V-GCN-E-006）大成FY2025の研究開発記述の空調エネルギー系比率0.012（材料17・構造施工65）。R&D開示の材料・構造偏重は共通。
- X-GCN-E-021：H-OBAYASHI-E-03（OBAYASHI発）→ 当社（partially_supported；V-GCN-E-014）設備資材の低炭素調達は自社研究施設（幸手）で先行。顧客負担案件の比較データはない。
- X-GCN-E-024：H-TAKENAKA-E-03（TAKENAKA発）→ 当社（not_applicable；V-GCN-E-017）非上場性に関する仮説のため上場社へは転用不可。上場4社は対照群として使用（大成・大林・清水は利益急減年も研究開発費増）。
- X-GCN-E-025：H-TAKENAKA-E-04（TAKENAKA発）→ 当社（supported；V-GCN-E-019, V-GCN-E-004）大成設備は大成建築売上の約3.9%。技術判断は本体（設計本部・技術センター）、施工は大成設備と外部業者。

## 3. 反例（counterexamples）

- K-GCN-E-005（H-TAISEI-E-04、発見元 SHIMIZU、影響 TAISEI, SHIMIZU、open）：同時期（FY2023）の清水建設の監査上の主要な検討事項が国内大型建築の損失見積に「資材・設備工事価格の高騰」を明記。損失が設備と無関係とする解釈は開示粒度の産物の可能性。 根拠 C-GCN-E-014。返却先 TAISEI-equipment-validation, SHIMIZU-equipment-validation

## 4. 未検証・残課題

- H-TAISEI-E-01：案件別の実証技術採用データ（規制追随仮説との識別）
- H-TAISEI-E-02：J-STAGE等での実測公表の探索
- H-TAISEI-E-03：T-ZCBの相殺内訳（建物単位）
- H-TAISEI-E-04：決算説明資料での設備工事価格の言及、寄与額
- 改訂版・クラスタ仮説（H-GCN-E-01, H-GCN-E-05, H-GCN-E-07, H-GCN-E-09, H-GCN-E-10）は本タスクでは未検証（独立性規則）。
