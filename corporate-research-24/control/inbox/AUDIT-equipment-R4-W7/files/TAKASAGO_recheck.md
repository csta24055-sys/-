# 再検証記録｜TAKASAGO｜equipment

- 対象：reports/equipment/20_TAKASAGO.md（W7修正版、TAKASAGO-equipment-W7FIX）、model.md、fixlog.md、新規 C-TAKASAGO-EF-001〜002・M-TAKASAGO-EF-001・R-TAKASAGO-EF-001
- 元の監査：audit/reviews/equipment_TAKASAGO.md（AUDIT-equipment-B5-W7、major 1／minor 3）
- 再検証タスク：AUDIT-equipment-R4-W7（独立再検証者、opus/xhigh 指定）・2026-12-06。修正版・監査・修正のいずれも作成していない。
- 原典の再取得（2026-12-06）：EDINET S100YDOU（第146期有報、S-TAKASAGO-E-001）を disclosure2dl.edinet-fsa.go.jp から再取得し pdftotext -layout：PDF p.20 気候関連の指標（千t-CO₂e、Scope3 5,402.5）、p.2 連結売上高、p.4 沿革、完成工事高10%以上の相手先。

## 判定（verdict）
**pass**

- major 1件・minor 3件はすべて解消している。原単位の訂正値は原典から再計算して一致し、沿革の年月も原典どおりである。変更箇所の抜き取り3点（Scope3原単位、日本ピーマック設立年月、完工時期の代替説明に使った相手先比率）に新しい誤りはない。新規指摘なし。

## 指摘ごとの再検証
| issue | fixer status | recheck result | evidence/location checked |
|---|---|---|---|
| AUD-EQU-TAKASAGO-01（major） | fixed | confirmed | 修正版§WLC・LCA・LCC 観測事実（Scope3の算定）と§構造モデル E3、model.md 変数表・§4が『連結売上百万円あたり約12.7t（1億円あたり約1,274t）』に改まり、『1億円あたり約12.7t』は残っていない（grep）。EDINET S100YDOU を2026-12-06に再取得しpdftotext：PDF p.20『（単位：千t-CO₂e）スコープ３温室効果ガス排出 5,402.5』（速報値・限定的保証実施中）、p.2 連結売上高423,923百万円。5,402,500÷423,923＝12.74t/百万円＝1,274t/億円で C-TAKASAGO-EF-001・M-TAKASAGO-EF-001 と一致。R-TAKASAGO-EF-001 あり。C-HVC-E-015 の訂正は統括への提案として blockers に記載（台帳は未変更で妥当）。 |
| AUD-EQU-TAKASAGO-02（minor） | fixed | confirmed | §企業境界と研究方法の資料範囲（24行）と手順（39行）が、S-HVC-G-014 は総合層タスク XFER-general-HVC-W2 の登録資料で本タスクが TDnet 原本を独立に再読した（R-TAKASAGO-ER-007）と明記し、『総合層の報告・考察・仮説は読んでいない』に整合。旧文言『総合層の資料と報告は読んでいない』は残っていない。 |
| AUD-EQU-TAKASAGO-03（minor） | fixed | confirmed | (a) §最新年度・現況 考察136〜139行で因果の断定を外し、大型半導体案件の完工時期の代替説明（FY2024 Rapidus 13.7%、FY2025 ソニーセミコンダクタ13.9%：S100YDOU 再取得で確認、C-TAKASAGO-E-017）と単体/連結の基準差を併記。構造モデル454・463行も『仮説的経路・未検定の仮置き値』。(b) 133・281・346・538行で売上総利益率と完成工事総利益率の定義差を明記し水準比較に使わないとした。(c) 知見5を『運転後の性能検証・LCCの知見は運転・保守子会社の名義にも現れる』に限定し本体211件を併記、WLC考察のLCC記述も書誌・本文未読の限定つき。 |
| AUD-EQU-TAKASAGO-04（minor） | fixed | confirmed | §歴史的全期間 第Ⅰ期53行に C-TAKASAGO-EF-002（S-TAKASAGO-E-001 p.4 沿革）が付いた。S100YDOU 再取得で p.4 沿革『1972年３月 日本開発興産株式会社を設立』『1972年４月 日本ピーマック株式会社を設立。（現・連結子会社）』『1972年９月 日本エスエフ株式会社を設立』『2008年10月 日本フレクト…子会社化（2009年１月日本フローダ…）（2019年２月清算結了）』を確認。原監査が挙げた日本エスエフは別会社という修正者の指摘も正しい。 |

## 変更箇所の抜き取り（新しい誤りの有無）
1. Scope3原単位 12.7t/百万円（1,274t/億円）：5,402,500÷423,923＝12.74 で一致（report 221・460行、model.md 28・61行）
2. 日本ピーマック 1972年4月設立・現連結子会社、日本開発興産1972年3月、日本エスエフ1972年9月→2008年10月子会社化→2019年2月清算結了：S100YDOU p.4 沿革と一致
3. 代替説明の相手先：FY2024 Rapidus 37,447百万円 13.7%、FY2025 ソニーセミコンダクタマニュファクチャリング 40,918百万円 13.9%：S100YDOU の主要顧客記載と一致（C-TAKASAGO-E-017）

## 新規指摘
- なし

## 共通の確認
- 必須見出し：config/report_sections.json の equipment_individual 14見出しを機械照合し、欠落・改名・順序違い・空節はない。
- 引用IDの解決：修正版本文の全ID（S/C/M/R/V/H/K）を evidence/*.jsonl・shared/*.jsonl・修正者の新規 jsonl で解決し、未解決0件。
- 未確認の扱い：metadata_only／not_retrieved の資料を引く箇所は、いずれも『未確認』『発見用』と明記されており、内容を事実として述べていない。S-EXEO-G2-009/010 の引用はない。
- アクセス：遮断ホスト（meti.go.jp ほか）には触れていない。第三者の抽出サービス・キャッシュ・ミラーは使っていない。新規の出典は登録していない（査読記録の追加対象なし）。
