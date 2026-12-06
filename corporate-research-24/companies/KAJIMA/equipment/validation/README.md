# 鹿島建設｜設備・環境工学｜独立検証記録（総合建設クラスタ）

作成：XFER-equipment-GCN-W2（opus/high）・2026-12-06。独立初期考察（snapshot_v1、凍結済み）を読んだ後の共有後検証であり、初期考察とは別記録。

## 1. 検証結果

| 検証ID | 対象仮説 | 判定 | 方法（要約） | 未使用データ | データ期間 |
|---|---|---|---|---|---|
| V-GCN-E-005 | H-KAJIMA-E-01 | mixed | 規模比較（クリマテック売上÷鹿島建築売上）と他社比較、ES規模の開示確認。… | あり | FY2025 |
| V-GCN-E-006 | H-KAJIMA-E-02 | mixed | RUN-GCN-E-01：グループScope3・カテゴリ11・カテゴリ1（FY2021〜FY2025、新規取得の環境データ集2026）と連結売上の相関・変動比。… | あり | FY2017〜FY2025 |
| V-GCN-E-007 | H-KAJIMA-E-03 | inconclusive | 反証可能性の点検と、有報【研究開発活動】（FY2023〜FY2025）における空調・換気系語の有無の確認。… | あり | FY2023〜FY2025 |

### V-GCN-E-005（H-KAJIMA-E-01、mixed）
- 結果：クリマテックの売上286億円は鹿島の建築事業売上の約2.4%で、施工の大半はグループ外の専門会社への発注という請負型の記述と整合（予測2の「クリマテック等への発注比率が高い」は逆で、子会社比率は低い）。ES資産・収益は有報で識別できず、反証条件（ESが数百億円規模）は判定不能。判定：register（原文のまま登録。ただし予測2の「クリマテック等」は外部専門会社が主と読み替えが必要）。
- 参照：C-GCN-E-010, C-KAJIMA-E-008, C-KAJIMA-E-025, C-KAJIMA-E-029, M-GCN-E-020
- 限界：ES規模非開示。クリマテックの鹿島向け比率不明。

### V-GCN-E-006（H-KAJIMA-E-02、mixed）
- 結果：予測1（スコープ3の変動は売上と同方向）は不成立：カテゴリ11と売上の相関r≈0、FY2024は売上+9%に対しカテゴリ11−48%（K-GCN-E-003）。予測2（材料側の事例が設備側より多い）は成立（空調エネルギー系比率FY2017〜FY2025で0〜0.21、FY2023〜25は0）が、大成（FY2025 0.012）等にも共通。判定：revise→H-GCN-E-03。
- 参照：C-GCN-E-003, C-GCN-E-004, C-GCN-E-017, C-GCN-E-019, RUN-GCN-E-01, RUN-GCN-E-04
- 限界：n=5の排出系列。語の計数は粗い代理。

### V-GCN-E-007（H-KAJIMA-E-03、inconclusive）
- 結果：原反証条件は「移転がないこと」の確認に依存し期限がないため実質的に反証困難。FY2023〜FY2025の研究開発記述には空調系語がなく、国内移転の証拠は得られなかった（移転不存在の証明でもない）。判定：revise→H-GCN-E-12（期限・媒体を指定）。
- 参照：C-KAJIMA-E-014, C-KAJIMA-E-015, C-GCN-E-017, RUN-GCN-E-04
- 限界：ニュースリリース・技術ページの網羅検索は未実施。ASHRAE記事本文は取得不能のまま。

## 2. 転用（transfers）

### 当社から他社へ（転出）
- X-GCN-E-014：H-KAJIMA-E-02 → TAISEI（supported；V-GCN-E-006）大成FY2025の研究開発記述の空調エネルギー系比率0.012（材料17・構造施工65）。R&D開示の材料・構造偏重は共通。
- X-GCN-E-015：H-KAJIMA-E-02 → SHIMIZU（partially_supported；V-GCN-E-006, V-GCN-E-002）清水は空調エネルギー系比率が0.14→0.21と上昇しており、偏りの程度は鹿島より小さい。

### 他社から当社へ（転入）
- X-GCN-E-003：H-SHIMIZU-E-04（SHIMIZU発）→ 当社（supported；V-GCN-E-004, V-GCN-E-005）クリマテック売上は鹿島建築売上の約2.4%。設計・設備技術系は本体、施工図は設備専門会社と協働（C-KAJIMA-E-029）。
- X-GCN-E-007：H-TAKENAKA-E-02（TAKENAKA発）→ 当社（partially_supported；V-GCN-E-016, V-GCN-E-006）鹿島のカテゴリ11は売上と無相関で振幅は売上の約14.6倍＝竣工コホート要因が支配的という点は成立。面積・用途データがないため性能寄与の分解は不能。
- X-GCN-E-010：H-OBAYASHI-E-01（OBAYASHI発）→ 当社（testing；V-GCN-E-006）鹿島は竣工面積を非開示。カテゴリ11は売上と無相関。面積データ取得後に検証。
- X-GCN-E-011：H-SHIMIZU-E-03（SHIMIZU発）→ 当社（supported；V-GCN-E-003）カテゴリ13の遡及見直し、カテゴリ15の2023年度追加。現象の転用は成立し、清水固有解釈を弱める。
- X-GCN-E-018：H-TAISEI-E-02（TAISEI発）→ 当社（partially_supported；V-GCN-E-010）省エネ削減量は設計値×20年。運用データ解析サービス（EF Detector）はあるが結果の公表はない。
- X-GCN-E-022：H-SHIMIZU-E-01（SHIMIZU発）→ 当社（testing；V-GCN-E-001）鹿島ESは所有・運転型で分離の例外。規模非開示のため「限定的」か判定不能。

## 3. 反例（counterexamples）

- K-GCN-E-003（H-KAJIMA-E-02、発見元 KAJIMA、影響 KAJIMA、open）：FY2024に売上+9%に対しカテゴリ11−48%、Scope3−30%。カテゴリ11と売上の相関r≈0。 根拠 C-GCN-E-003, C-GCN-E-004。返却先 KAJIMA-equipment-validation
- K-GCN-E-009（H-SHIMIZU-E-03、発見元 KAJIMA、影響 SHIMIZU、open）：鹿島・竹中でもScope3の遡及修正・範囲追加・目標再設定があり、再定義頻度は清水固有の未成熟指標ではない。 根拠 C-GCN-E-003, C-GCN-E-021。返却先 SHIMIZU-equipment-validation
- K-GCN-E-010（H-OBAYASHI-E-03、発見元 KAJIMA、影響 OBAYASHI、open）：カテゴリ1は鹿島（FY2022）・竹中（2021）でも同時期にピーク後低下しており、大林組のカテゴリ1低下を自社の低炭素資材採用に帰属させる予測は識別力がない。 根拠 C-GCN-E-003, C-GCN-E-001, C-OBAYASHI-E-042。返却先 OBAYASHI-equipment-validation
- K-GCN-E-011（H-SHIMIZU-E-01、発見元 KAJIMA、影響 SHIMIZU、open）：鹿島ES：ゼネコンが熱源設備を所有し15年定額で運転する所有型サービス。所有・運転主体と技術開発主体の分離はクラスタ普遍ではない（清水自身への反証ではなく一般化への反例）。 根拠 C-KAJIMA-E-025, C-KAJIMA-E-050。返却先 SHIMIZU-equipment-validation
- K-GCN-E-012（H-TAKENAKA-E-01、発見元 KAJIMA、影響 TAKENAKA、open）：鹿島ESの存在は「設計段階ツールを通じた価値移転（自社所有・運転で稼がない）」型が総合建設で普遍ではないことを示す。竹中自身への反証ではない。 根拠 C-KAJIMA-E-025。返却先 TAKENAKA-equipment-validation

## 4. 未検証・残課題

- H-KAJIMA-E-01：ES資産・収益規模、クリマテックの鹿島向け比率
- H-KAJIMA-E-02：カテゴリ11の竣工面積・用途内訳
- H-KAJIMA-E-03：ニュースリリース・技術ページでの国内適用事例の網羅検索
- 改訂版・クラスタ仮説（H-GCN-E-01, H-GCN-E-03, H-GCN-E-05, H-GCN-E-07, H-GCN-E-09, H-GCN-E-10, H-GCN-E-12）は本タスクでは未検証（独立性規則）。
