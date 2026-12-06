# 再検証記録｜SHINRYO｜equipment

- 対象：reports/equipment/21_SHINRYO.md（W7修正版、SHINRYO-equipment-W7FIX）、model.md、fixlog.md、新規 C-SHINRYO-EF-001〜003
- 元の監査：audit/reviews/equipment_SHINRYO.md（major 2／minor 3）と調整指摘 COORD-EQU-SHINRYO-01（major）
- 再検証タスク：AUDIT-equipment-R4-W7（独立再検証者、opus/xhigh 指定）・2026-12-06。修正版・監査・修正のいずれも作成していない。
- 原典の再取得（2026-12-06）：SHINRYO Report 2026（S-SHINRYO-ER-001、shinryo.com PDF）を再取得し pdftotext -layout：p.30 算定結果表の見出しと注記＊1〜＊3、p.52 平均残業の図と注記『（年度：4 月〜翌年 3 月）』、p.73-74 財務・非財務データ表。evidence/model_runs/RUN-SHINRYO-ER-01/output.txt。METI資料 S-SHINRYO-E-024 は取得禁止ホストのため再取得していない。

## 判定（verdict）
**pass**

- major 3件（調整指摘を含む）・minor 3件はすべて解消している。新菱ホールディングスの資本関係・不動産移転先は全章で推論・未確認として書かれ、not_retrieved の METI 資料は context 扱いに留まる。Scope3 の受注連動は結論の『検証の結果』から外れ、反対証拠が併記された。変更箇所の抜き取り3点に新しい誤りはない。新規指摘なし。

## 指摘ごとの再検証
| issue | fixer status | recheck result | evidence/location checked |
|---|---|---|---|
| COORD-EQU-SHINRYO-01（major） | fixed | confirmed | §事業価値（236行）で高砂の保守比率を『FY2013〜FY2025の13期で7.39%（FY2018）〜8.79%（FY2020）』とし C-TAKASAGO-ER-007 を根拠、C-HVC-E-023 は訂正済みと注記。C-TAKASAGO-ER-007 の台帳文言（23,632/319,834、24,194/275,181）と一致。C-HVC-E-023 を単独根拠とする箇所は残っていない（grep）。 |
| AUD-EQU-SHINRYO-01（major） | fixed | confirmed | 『持株会社』を grep：13・318・435・464行のみで、いずれも『未確認』『確認されれば』の文脈。観測事実表38行は『移転先が新菱ホールディングスであることは推論で、資本関係は未確認』、知見1は観測／推論／未確認に分割（316〜318行）、境界A（390行）は推論の変数、結論（440行）も推論と明記。C-SHINRYO-EF-003 は S-SHINRYO-E-024（not_retrieved）を relation=context に置き、support は S-SHINRYO-G-027（full）と S-SHINRYO-E-008 のみ。METI 資料の内容を事実として述べる箇所はない（UNVERIFIED規則に適合）。meti.go.jp は取得禁止ホストのため再取得していない。 |
| AUD-EQU-SHINRYO-02（major） | fixed | confirmed | 結論444行は『仮説（未検証）』として H-SHINRYO-ER-01 を記し、『検証の結果』から外れた。§WLC 158・167・194〜196行に全期間CV（対受注0.349＞対売上0.320）、段差後3点の選択、6か月の集計期間ずれ、3,000万円注記の正しい範囲を併記。SHINRYO Report 2026（shinryo.com PDF）を再取得：p.30 表見出し『2024年度のスコープ1、2、3の算定結果＊1（施工現場は受注3,000万円以上の物件を対象）』は表全体の注記、p.73 受注266,342〜502,592・売上233,297〜341,475・スコープ3 10,714,814〜8,434,420。5点で再計算するとCV 対受注0.386＞対売上0.354、2023〜25年の3点は0.020／0.128で RUN-SHINRYO-ER-01 output.txt（6点0.349／0.320）と方向が一致。 |
| AUD-EQU-SHINRYO-03（minor） | fixed | confirmed | V-SHINRYO-ER-003（345行）に −0.40（n=5）、+0.75（n=4）、+0.95（n=5）と不安定性を明記。構造モデル396行は『同期の相関が最も強い…遅れ構造は未確定』に改訂、V-SHINRYO-ER-005行（352行）は『supports（弱、留保付き）』。RUN-SHINRYO-ER-01/output.txt の corr 値・n と一致。 |
| AUD-EQU-SHINRYO-04（minor） | fixed | confirmed | (1) 57行で63,459百万円を単体と算式つきで明記。(2) 61行で31.3時間を2024-04〜2025-03集計と注記（C-SHINRYO-EF-001）。Report 2026 再取得で本文『2024 年度 31.3 時間（前年度比− 3.2 時間）』と注記『（年度：4 月〜翌年 3 月）』、p.73-74 データ表の平均残業 41.8／40.4／38.0／34.5／31.3 を確認。(3) 知見3（324行）から『業界で先行する』が消え、比較していない旨を明記。 |
| AUD-EQU-SHINRYO-05（minor） | fixed | confirmed | H-HVC-E-05／V-SHINRYO-ER-008 の行（355行）に返却反例 K-SANKI-ER-001 の内容と扱い（新菱では非単調が成立し mixed と両立）、および『年−19〜−28%』が絶対量の前年比で原単位は−15〜−37%である旨を併記。shared/counterexamples.jsonl の K-SANKI-ER-001 と整合。 |

## 変更箇所の抜き取り（新しい誤りの有無）
1. 平均残業31.3時間＝2024-04〜2025-03集計：本文『2024 年度 31.3 時間』、注記『年度：4 月〜翌年 3 月』、データ表の2025年度列31.3 と一致（C-SHINRYO-EF-001）
2. Scope3/受注・Scope3/売上の変動係数：p.73 の5点で再計算すると 0.386＞0.354、2023〜25年の3点は0.020／0.128 で RUN-SHINRYO-ER-01 の値と方向・数値が整合（C-SHINRYO-EF-002）
3. 高砂の保守比率 7.39%（FY2018）〜8.79%（FY2020）：C-TAKASAGO-ER-007 の台帳値と一致

## 新規指摘
- なし

## 共通の確認
- 必須見出し：config/report_sections.json の equipment_individual 14見出しを機械照合し、欠落・改名・順序違い・空節はない。
- 引用IDの解決：修正版本文の全ID（S/C/M/R/V/H/K）を evidence/*.jsonl・shared/*.jsonl・修正者の新規 jsonl で解決し、未解決0件。
- 未確認の扱い：metadata_only／not_retrieved の資料を引く箇所は、いずれも『未確認』『発見用』と明記されており、内容を事実として述べていない。S-EXEO-G2-009/010 の引用はない。
- アクセス：遮断ホスト（meti.go.jp ほか）には触れていない。第三者の抽出サービス・キャッシュ・ミラーは使っていない。新規の出典は登録していない（査読記録の追加対象なし）。
