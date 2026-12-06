# 再検証記録｜SANKI｜equipment

- 対象：reports/equipment/22_SANKI.md（W7修正版、SANKI-equipment-W7FIX）、model.md、fixlog.md、新規 C-SANKI-EF-001〜003・M-SANKI-EF-001〜006・R-SANKI-EF-001〜002・V-SANKI-EF-001
- 元の監査：audit/reviews/equipment_SANKI.md（AUDIT-equipment-B6-W7、major 2／minor 3）
- 再検証タスク：AUDIT-equipment-R4-W7（独立再検証者、opus/xhigh 指定）・2026-12-06。修正版・監査・修正のいずれも作成していない。
- 原典の再取得（2026-12-06）：ESGデータ2026 環境（S-SANKI-ER-006、sanki.co.jp PDF）p.1 温室効果ガス排出量表、EDINET S100YH3A（第102期有報、S-HVC-E-027）PDF p.2 主要な経営指標・p.8 注記（※３）・p.30〜31 提出会社の受注高・売上高・繰越高の表を再取得して確認。

## 判定（verdict）
**pass_with_minor**

- major 2件・minor 3件はすべて解消している。原単位の前年比の訂正は原典から再計算して一致した。ただし2024年度原単位の表示値『10.2』は正しくは約10.1 t/百万円で、W7の新規訂正記録 C-SANKI-EF-001 にも同じ丸め誤りがある。結論には影響しないため新規 minor（AUD-EQU-SANKI-R-01）として登録した。

## 指摘ごとの再検証
| issue | fixer status | recheck result | evidence/location checked |
|---|---|---|---|
| AUD-EQU-SANKI-01（major） | fixed | confirmed | config/report_sections.json の equipment_individual 必須14見出しと修正版の ## 見出しを機械照合：欠落なし・順序一致・空節なし。192行『## 事業価値・都市/施設との接続』。 |
| AUD-EQU-SANKI-02（major） | fixed | confirmed | ESGデータ2026 環境（sanki.co.jp PDF）を再取得：カテゴリ11 6,027,209／4,862,448／3,621,085／3,584,779／2,568,384／1,911,064 t。S100YH3A 再取得で連結売上193,189／190,865／221,920／253,136／254,674、FY2020は M-HVC-E-086 の190,067。再計算の原単位前年比 −20.6／−24.6／−14.9／−37.2／−26.0%、絶対量 −19.3／−25.5／−1.0／−28.4／−25.6% で C-SANKI-EF-001・M-SANKI-EF-001〜005 と一致。§WLC 162・184行は『単調減少』に限定、知見4（258行）・結論（406行）は『識別できない』で整合。K-SANKI-ER-001 と台帳記述の訂正は統括への回付として記載。なお2024年度原単位の表示値に丸めの誤りがある（新規 AUD-EQU-SANKI-R-01）。 |
| AUD-EQU-SANKI-03（minor） | fixed | confirmed | 最新年度考察（84行）、知見1（253〜255行）、事業価値の考察（211行）、構造モデル（333・356・366行）がいずれも『最も整合する候補（H-SANKI-ER-01、未検証、V-VAL-E-052 inconclusive）』に弱められ、相関0.38／0.34・n=12・有意でない・識別困難を明記、契約条項・原価低減・繰越構成（H-VAL-E-007）の代替説明を同じ節に併記している。 |
| AUD-EQU-SANKI-04（minor） | fixed | confirmed | 仮説表283行で H-HVC-E-03 を『v2・反証済』とし K-SHINRYO-ER-001 を記載、改訂版 H-SHINRYO-ER-02 の行（284行）と三機の中間判定 V-SANKI-EF-001（inconclusive）を新設。将来像3（389行）は『生きた予測としては使わない』、WLC考察186行も反証済と整合。K-SHINRYO-ER-001 の台帳記述（新菱 WLC 61.8kg-CO2e/m²・年、2026-04・2026-06-26 公表）と一致。 |
| AUD-EQU-SANKI-05（minor） | fixed | confirmed | (1) 9行に2013年3月末の三井生命9.00%筆頭・明治安田8.06%・日本生命7.84%・三機共栄会3.68%を併記（C-HVC-E-020 と一致）。(2) 67行で工事のみ260,921、不動産事業2,590、合計263,512 と明記。S100YH3A 再取得で PDF p.30『計 … 260,921』『不動産事業 … 2,590』『合計 … 263,512』、繰越229,956 を確認。(3) 78行の株式分割に有報注記（※３）を典拠追加。PDF p.8『（※３）当社は、2026年5月1日付で普通株式１株につき３株の割合で株式分割』を確認。 |

## 変更箇所の抜き取り（新しい誤りの有無）
1. カテゴリ11原単位の前年比 −20.6／−24.6／−14.9／−37.2／−26.0%、絶対量 −19.3／−25.5／−1.0／−28.4／−25.6%、2020→2025 −76.3%：再計算で一致。2024年度の原単位の表示値10.2は10.146の丸め誤り（AUD-EQU-SANKI-R-01）
2. 受注高 工事計260,921＋不動産事業2,590＝合計263,512、繰越229,956：S100YH3A PDF p.30 と一致（C-SANKI-EF-002、M-SANKI-EF-006）
3. 2013年3月末 三井生命9.00%筆頭ほか：C-HVC-E-020 と一致。株式分割の注記（※３）：PDF p.8 と一致（C-SANKI-EF-003）

## 新規指摘
- AUD-EQU-SANKI-R-01（minor、owner SANKI-equipment-W7FIX、open）：2024年度カテゴリ11売上原単位の表示値『10.2』は 2,568,384÷253,136＝10.146 で約10.1 t/百万円。報告161行と C-SANKI-EF-001 の statement に同じ丸め誤り。前年比と結論は不変。

## 共通の確認
- 必須見出し：config/report_sections.json の equipment_individual 14見出しを機械照合し、欠落・改名・順序違い・空節はない。
- 引用IDの解決：修正版本文の全ID（S/C/M/R/V/H/K）を evidence/*.jsonl・shared/*.jsonl・修正者の新規 jsonl で解決し、未解決0件。
- 未確認の扱い：metadata_only／not_retrieved の資料を引く箇所は、いずれも『未確認』『発見用』と明記されており、内容を事実として述べていない。S-EXEO-G2-009/010 の引用はない。
- アクセス：遮断ホスト（meti.go.jp ほか）には触れていない。第三者の抽出サービス・キャッシュ・ミラーは使っていない。新規の出典は登録していない（査読記録の追加対象なし）。
