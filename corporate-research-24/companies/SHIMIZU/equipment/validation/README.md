# 清水建設｜設備・環境工学｜独立検証記録（総合建設クラスタ）

作成：XFER-equipment-GCN-W2（opus/high）・2026-12-06。独立初期考察（snapshot_v1、凍結済み）を読んだ後の共有後検証であり、初期考察とは別記録。

## 1. 検証結果

| 検証ID | 対象仮説 | 判定 | 方法（要約） | 未使用データ | データ期間 |
|---|---|---|---|---|---|
| V-GCN-E-001 | H-SHIMIZU-E-01 | inconclusive | 反証条件の照合（清水FY2024有報のセグメント区分）と同業転用：鹿島・大林・大成・竹中で建物熱・エネルギーサービス収益の独立開示の有無を確認（定性的プロセスト… | あり | FY2024〜FY2025 |
| V-GCN-E-002 | H-SHIMIZU-E-02 | mixed | 説明変数の変動確認（5社のカテゴリ11目標の有無）、竹中への転用、清水の有報【研究開発活動】主題比率の算出（RUN-GCN-E-04）。… | あり | FY2014〜FY2025（竹中）、FY2022〜FY2024（清水） |
| V-GCN-E-003 | H-SHIMIZU-E-03 | mixed | 同業4社への転用：Scope3・カテゴリ11の基準年・範囲の再定義と遡及修正の有無を各社の環境データ注記で確認。… | あり | FY2017〜FY2025 |
| V-GCN-E-004 | H-SHIMIZU-E-04 | mixed | 規模比較：第一設備工業の売上と清水建設の国内建築売上の比率、同業4社の設備子会社比率との比較（転用）。… | あり | FY2024〜FY2025 |

### V-GCN-E-001（H-SHIMIZU-E-01、inconclusive）
- 結果：5社とも建物の熱供給・設備運転収益を独立セグメントで開示していない（反証条件は不成立）。ただし鹿島はES（熱源設備を自ら所有し15年定額で運転）を提供しており、所有・運転主体と技術開発主体の分離はクラスタ普遍ではない（K-GCN-E-011）。規模はどの社も非開示で、「限定的」かどうかは量的に判定できない。判定：register（原文のまま登録）。
- 参照：C-SHIMIZU-E-005, C-KAJIMA-E-025, C-KAJIMA-E-050, C-OBAYASHI-E-016, C-OBAYASHI-E-007, C-TAKENAKA-E-043
- 限界：ES・熱融通の売上・資産規模が非開示。不在の確認は読了範囲に限る。

### V-GCN-E-002（H-SHIMIZU-E-02、mixed）
- 結果：カテゴリ11を目標に含む点は5社共通で説明変数に変動がない。竹中は2022年12月以降Scope3（カテゴリ11含む）目標を持つが研究開発費は2019〜2024年に横ばい（K-GCN-E-008）。一方、清水の研究開発記述に占める空調エネルギー系語の比率は0.136→0.204→0.213と上昇し、予測1の「脱炭素関連テーマ比率上昇」とは整合。総額との連結は検証不能、主題配分は弱い支持。判定：revise→H-GCN-E-11。
- 参照：C-SHIMIZU-E-019, C-KAJIMA-E-037, C-TAISEI-E-041, C-OBAYASHI-E-036, C-TAKENAKA-E-039, C-GCN-E-008, C-GCN-E-018, RUN-GCN-E-04
- 限界：主題比率は語の計数で研究費配分ではない。清水は3時点のみ。

### V-GCN-E-003（H-SHIMIZU-E-03、mixed）
- 結果：鹿島（カテゴリ13のダブルカウント見直し、カテゴリ15の2023年度からの追加）、竹中（遡及修正・2022年の目標再設定）、大林組（設計延べ面積当たりカテゴリ11が5.5倍となる不連続から範囲・方法変更を推定）でも再定義が確認・推定され、清水固有の現象ではない（K-GCN-E-009）。予測1（2026〜2027年の再修正）は将来値で未検証。判定：revise→H-GCN-E-05（クラスタ共通構造へ一般化）。
- 参照：C-SHIMIZU-E-021, C-SHIMIZU-E-022, C-GCN-E-003, C-GCN-E-021, C-TAKENAKA-E-039, C-GCN-E-007
- 限界：大林組の範囲変更は推定で、算定方法注記の現行版は未取得。大成の再定義有無は未確認。

### V-GCN-E-004（H-SHIMIZU-E-04、mixed）
- 結果：第一設備工業の売上約147億円は清水建設の国内建築売上（1兆436億円）の約1.4%で、設備工事が建築費の1割と仮定しても清水の設備工事の大半はグループ外業者が施工する計算になる。原予測「施工は第一設備工業の関与となる」は過大（K-GCN-E-007）。設備見積職が専門工事業者から見積を徴収する（C-SHIMIZU-E-036）こととも整合。技術判断の本体帰属は否定されない。鹿島2.4%、大成3.9%、竹中1.2%と共通。判定：revise→H-GCN-E-10。
- 参照：C-GCN-E-011, C-GCN-E-010, C-GCN-E-012, C-GCN-E-013, C-SHIMIZU-E-003, C-SHIMIZU-E-036, M-GCN-E-021
- 限界：子会社売上は求人媒体の企業提供値。建築費に占める設備比率は仮定。子会社売上の清水向け比率は不明。

## 2. 転用（transfers）

### 当社から他社へ（転出）
- X-GCN-E-003：H-SHIMIZU-E-04 → KAJIMA（supported；V-GCN-E-004, V-GCN-E-005）クリマテック売上は鹿島建築売上の約2.4%。設計・設備技術系は本体、施工図は設備専門会社と協働（C-KAJIMA-E-029）。
- X-GCN-E-004：H-SHIMIZU-E-04 → TAISEI（supported；V-GCN-E-004）大成設備は大成建築売上の約3.9%で5社中最大比率だが、施工の大半はグループ外。
- X-GCN-E-005：H-SHIMIZU-E-04 → TAKENAKA（supported；V-GCN-E-004, V-GCN-E-019）TAKイーヴァックは約1.2%。設計・積算の周辺機能も子会社化（C-TAKENAKA-E-007）。
- X-GCN-E-006：H-SHIMIZU-E-04 → OBAYASHI（partially_supported；V-GCN-E-004）オーク設備工業の売上は未取得（従業員277名、2024年3月）。外部サブコン（三機工業）施工の公開事例あり（C-OBAYASHI-E-006）。M&Aで設備子会社を拡充している点は他社と異なる（H-OBAYASHI-E-04）。
- X-GCN-E-011：H-SHIMIZU-E-03 → KAJIMA（supported；V-GCN-E-003）カテゴリ13の遡及見直し、カテゴリ15の2023年度追加。現象の転用は成立し、清水固有解釈を弱める。
- X-GCN-E-012：H-SHIMIZU-E-03 → TAKENAKA（supported；V-GCN-E-003）遡及修正注記と2022年の目標再設定（2018年基準→2019年基準、範囲変更）。
- X-GCN-E-013：H-SHIMIZU-E-03 → OBAYASHI（partially_supported；V-GCN-E-003, V-GCN-E-011）範囲・方法変更は面積当たりの不連続からの推定で、注記による確認は未了。
- X-GCN-E-022：H-SHIMIZU-E-01 → KAJIMA（testing；V-GCN-E-001）鹿島ESは所有・運転型で分離の例外。規模非開示のため「限定的」か判定不能。
- X-GCN-E-023：H-SHIMIZU-E-02 → TAKENAKA（refuted；V-GCN-E-002, V-GCN-E-017）竹中はScope3（カテゴリ11含む）目標を持つが研究開発費は横ばい。目標の存在は研究開発費増を説明しない。

### 他社から当社へ（転入）
- X-GCN-E-001：H-TAISEI-E-04（TAISEI発）→ 当社（refuted；V-GCN-E-009）清水FY2023の監査上の主要な検討事項が「資材・設備工事価格の高騰」を明記。設備工事価格が損失構成要因に現れないという予測は清水では不成立。適用条件：固定価格・契約〜調達ラグの長い国内大型建築。
- X-GCN-E-015：H-KAJIMA-E-02（KAJIMA発）→ 当社（partially_supported；V-GCN-E-006, V-GCN-E-002）清水は空調エネルギー系比率が0.14→0.21と上昇しており、偏りの程度は鹿島より小さい。

## 3. 反例（counterexamples）

- K-GCN-E-005（H-TAISEI-E-04、発見元 SHIMIZU、影響 TAISEI, SHIMIZU、open）：同時期（FY2023）の清水建設の監査上の主要な検討事項が国内大型建築の損失見積に「資材・設備工事価格の高騰」を明記。損失が設備と無関係とする解釈は開示粒度の産物の可能性。 根拠 C-GCN-E-014。返却先 TAISEI-equipment-validation, SHIMIZU-equipment-validation
- K-GCN-E-007（H-SHIMIZU-E-04、発見元 SHIMIZU、影響 SHIMIZU、open）：第一設備工業の売上は清水の国内建築売上の約1.4%で、「設備施工は第一設備工業の関与」は量的に過大。大半はグループ外業者。 根拠 C-GCN-E-011。返却先 SHIMIZU-equipment-validation
- K-GCN-E-008（H-SHIMIZU-E-02、発見元 TAKENAKA、影響 SHIMIZU、open）：竹中はカテゴリ11を含むScope3目標を持つが研究開発費は2019〜2024年に横ばい。カテゴリ11目標→研究開発配分の連結に反する事例。 根拠 C-GCN-E-008, C-TAKENAKA-E-039。返却先 SHIMIZU-equipment-validation
- K-GCN-E-009（H-SHIMIZU-E-03、発見元 KAJIMA、影響 SHIMIZU、open）：鹿島・竹中でもScope3の遡及修正・範囲追加・目標再設定があり、再定義頻度は清水固有の未成熟指標ではない。 根拠 C-GCN-E-003, C-GCN-E-021。返却先 SHIMIZU-equipment-validation
- K-GCN-E-011（H-SHIMIZU-E-01、発見元 KAJIMA、影響 SHIMIZU、open）：鹿島ES：ゼネコンが熱源設備を所有し15年定額で運転する所有型サービス。所有・運転主体と技術開発主体の分離はクラスタ普遍ではない（清水自身への反証ではなく一般化への反例）。 根拠 C-KAJIMA-E-025, C-KAJIMA-E-050。返却先 SHIMIZU-equipment-validation

## 4. 未検証・残課題

- H-SHIMIZU-E-01：ES・熱融通の収益/資産規模（非開示）
- H-SHIMIZU-E-02：研究開発費の主題別配分額
- H-SHIMIZU-E-03：2026〜2027年の再定義（将来値）
- H-SHIMIZU-E-04：第一設備工業の清水向け売上比率、設備施工者別の案件データ
- 改訂版・クラスタ仮説（H-GCN-E-01, H-GCN-E-05, H-GCN-E-07, H-GCN-E-09, H-GCN-E-10, H-GCN-E-11）は本タスクでは未検証（独立性規則）。
