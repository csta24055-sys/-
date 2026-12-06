# 修正記録｜SHINRYO｜equipment

修正：SHINRYO-equipment-W7FIX（opus/high）・2026-12-06。対象：reports/equipment/21_SHINRYO.md（W5草稿）と companies/SHINRYO/equipment/models/README.md。独立監査 audit/reviews/equipment_SHINRYO.md と audit/issues.csv の6件に対応した。W6V（shared/models/equipment_w6_validation.md）の判定 V-VAL-E-054〜056、反例 K-EXEO-ER-002・K-OBAYASHI-ER-001・K-SANKI-ER-001、shared/record_corrections.md の C-HVC-E-023→C-TAKASAGO-ER-007 を反映した。本報告に回付された新規反例（W6V経由）はなく、V記録は作成していない。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| COORD-EQU-SHINRYO-01 | major | 高砂の保守比率「12年間7.8〜8.4%」を誤記録 C-HVC-E-023 単独で記載 | 事業価値・都市/施設との接続（観測事実：採算、同業との比較）：全13期の範囲7.39%（FY2018）〜8.79%（FY2020）に改め、C-TAKASAGO-ER-007 を根拠とし訂正済みである旨を注記。結論「横ばい」は不変 | C-TAKASAGO-ER-007、shared/record_corrections.md | fixed |
| AUD-EQU-SHINRYO-01 | major | 「不動産を持株会社側へ移転」「資産保有の持株会社」を観測事実・知見・結論で断定。直接の根拠は not_retrieved のMETI資料の検索要約だけ | 企業境界と研究方法（法人境界）、歴史的全期間（年表・考察）、事業価値（資本配分・同業比較・考察）、責任主体（考察）、知見1（観測／推論／未確認に分割）、知見6、仮説表（H-XE-01・H-SHINRYO-E-04）、構造モデル（境界A＝推論の変数）、条件付き将来像E、結論（財務・境界）、出典の限界。「持株会社」を事実として使わず「新菱ホールディングス（資本関係未確認）」に統一 | 新規 C-SHINRYO-EF-003。再読：S-SHINRYO-G-027（news/20261111.html、2026-12-06取得。施主＝新菱ホールディングス、資本関係・持株会社の記載なし）。S-SHINRYO-E-024 は not_retrieved のまま（meti.go.jp は取得禁止ホスト） | fixed |
| AUD-EQU-SHINRYO-02 | major | 結論の「検証の結果」に未検証仮説H-SHINRYO-ER-01（Scope3は受注連動）を事実形で記載。全期間CV（対受注0.349＞対売上0.320）と集計期間6か月のずれを未記載。「受注3,000万円以上」の注記をScope3固有の条件に読み替え | WLC・LCA・LCC（注記を表全体の施工現場の境界として書き直し、全期間CV・段差・期間ずれを併記、考察を「仮説、未検証」に改題し反対証拠を列挙）、知見4・知見6、仮説節（W6VのV-VAL-E-054を追記）、構造モデル（E_corp＝k×Q_inを仮説関係と明示）、結論（「検証の結果」から外し「仮説（未検証）」として記載） | 新規 C-SHINRYO-EF-002。再読：S-SHINRYO-ER-001 p.30 表見出し「2024年度のスコープ1、2、3の算定結果＊1（施工現場は受注3,000万円以上の物件を対象）」、注記＊1〜＊3、p.73-74 データ表。RUN-SHINRYO-ER-01/output.txt | fixed |
| AUD-EQU-SHINRYO-03 | minor | 相関に標本数がなく、モデルの関係を「B/Q_out→m（1〜2期、弱い支持）」と記述（1期遅れは負、同期が最大） | 仮説・検証・反例（V-SHINRYO-ER-003にn=4〜5と不安定性を追記、V-SHINRYO-ER-005を「supports（弱、留保付き）」とし留保とK-EXEO-ER-002／H-VAL-E-007を追記）、構造モデル（関係を「同期が最も強い。遅れは未確定」に改訂）、条件付き将来像A | RUN-SHINRYO-ER-01/output.txt（−0.403 n=5、0.748 n=4、0.945 n=5）、V-SHINRYO-ER-003、K-EXEO-ER-002、H-VAL-E-007 | fixed |
| AUD-EQU-SHINRYO-04 | minor | (1) 63,459百万円が単体であることの記載なし (2) 平均残業31.3時間の集計期間（4〜3月）の注記なし (3)「業界で先行する定量開示」に比較根拠なし | 最新年度・現況（単体と算式を明記、31.3時間を2024-04〜2025-03集計と注記）、知見3（「業界で先行する」を削除し、比較していない旨を明記）、モデル（新菱固有の要素の「先行開示」を「公表」に） | 新規 C-SHINRYO-EF-001。再読：S-SHINRYO-ER-001 p.52「2024年度 31.3時間」注記「年度：4月〜翌年3月」、p.73-74 データ表「2025年度」列31.3。C-HVC-E-017 | fixed |
| AUD-EQU-SHINRYO-05 | minor | 返却反例K-SANKI-ER-001がH-HVC-E-05の行に未記載 | 仮説・検証・反例（H-HVC-E-05／V-SHINRYO-ER-008の行に反例の内容と扱い、「年−19〜−28%」は絶対量の前年比で原単位の前年比は−15〜−37%である点を併記） | K-SANKI-ER-001、V-SHINRYO-ER-008、audit/issues.csv AUD-EQU-SANKI-02 | fixed |

その他の反映（issue外）
- W6Vの判定：H-SHINRYO-ER-01〜03 は inconclusive（V-VAL-E-054〜056）。H-SHINRYO-ER-02 は事後的な対象の絞り込みのため新しいデータだけで検定すべきという指摘を仮説節とモデルに追記。
- K-OBAYASHI-ER-001（H-XE-03、有効）：V-SHINRYO-ER-007 の行に活動量項の識別の限界を追記。
- 状態行を「W7修正版（独立監査指摘対応・再検証待ち）」に改め、自動出典表（AUTO-SOURCES）ブロックを削除した（統括が再生成）。

未解消の限界：新菱ホールディングスの資本関係・持株会社であるか、不動産移転の相手方・方式は、METI資料の原本・登記・同社の開示が未取得のため確認できず、報告書の限界と条件付き将来像Eに残した。
