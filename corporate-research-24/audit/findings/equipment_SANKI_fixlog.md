# 修正記録｜SANKI｜equipment

- 対象：reports/equipment/22_SANKI.md（W5草稿）→ W7修正版
- 修正：SANKI-equipment-W7FIX（opus/high）、2026-12-06。名前空間 SANKI-EF。
- 根拠：独立監査 audit/reviews/equipment_SANKI.md（AUDIT-equipment-B6-W7、needs_fix：major 2／minor 3）、audit/issues.csv（owner SANKI-equipment-W5）、shared/models/equipment_w6_validation.md、shared/dependencies/equipment_hypothesis_branches.md、shared/record_corrections.md。
- 原典の再取得：S-SANKI-ER-006（ESGデータ2026 環境、PDF）、S-HVC-E-027（第102期有報 S100YH3A、EDINET PDF）。いずれもpdftotext -layoutで照合（R-SANKI-EF-001・002）。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-EQU-SANKI-01 | major | 必須見出しが「事業価値・都市/施設への接続」に改名されていた | 見出しを「## 事業価値・都市/施設との接続」に戻した。必須14見出しの順序一致をconfig/report_sections.jsonで確認 | config/report_sections.json equipment_individual | fixed |
| AUD-EQU-SANKI-02 | major | カテゴリ11「原単位」の前年比として絶対量の前年比（−19〜−28%、2023年度のみ−1%）を記載し、それを根拠に「滑らか＝構成要因でない」と論じ、知見4で「物理的な排出の減少ではない」と断定していた | §WLC・LCA・LCC：原単位の前年比（−20.6／−24.6／−14.9／−37.2／−26.0%）と絶対量の前年比（−19.3／−25.5／−1.0／−28.4／−25.6%）を併記。考察「原単位の減り方」を単調減少に限定し、構成要因とも算定要因とも両立と改めた。§知見と考察 知見4を「物理的削減か算定要因か構成変化かは識別できない」に改め結論と整合させた。§仮説・検証・反例のV-SANKI-ER-002要約・K-SANKI-ER-001に訂正注記、H-SANKI-ER-02の「−15%以上」との関係を注記。§構造モデル・§結論・§出典の限界も修正。台帳記述（C-SANKI-ER-004括弧内、C-SANKI-ER-021、K-SANKI-ER-001）の訂正は統括へ回付（下記） | C-SANKI-EF-001、M-SANKI-EF-001〜005、R-SANKI-EF-001・002；S-SANKI-ER-006 p.1 温室効果ガス排出量表、S-HVC-E-027 PDF p.2 連結売上高（FY2020はM-HVC-E-086） | fixed |
| AUD-EQU-SANKI-03 | minor | 知見1・最新年度の考察・構造モデルが「受注時に決まった価格が遅れて現れる」機構を断定。相関の非有意、代替説明が同じ節にない | §最新年度・現況 考察、§事業価値 考察、§知見と考察 知見1・2、§構造モデル（図注・パラメータ表・代替機構の段落）、§条件付き将来像1、§結論を「最も整合する候補（H-SANKI-ER-01、未検証、V-VAL-E-052 inconclusive）」に弱め、相関（0.38／0.34、n=12、有意でない、識別困難）を本文に明記。契約条項・原価低減・繰越工事の構成（H-VAL-E-007）の代替説明を同じ節に併記 | C-SANKI-ER-018、V-VAL-E-052、H-VAL-E-007 | fixed |
| AUD-EQU-SANKI-04 | minor | 3社対象のH-HVC-E-03を「整合、期限前」とし将来像3で生きた予測として使用。三機に返却されたK-SHINRYO-ER-001が未記載 | §仮説・検証・反例：H-HVC-E-03を反証済とし、H-SHINRYO-ER-02行を追加。新節「W7で反映した反例・独立検証」でK-SHINRYO-ER-001を記載。三機の中間判定を改訂命題に対する記録V-SANKI-EF-001（inconclusive）として新設。§WLC 考察「LCAの現状」、§条件付き将来像3、§結論を修正 | K-SHINRYO-ER-001、V-SHINRYO-ER-004、C-SHINRYO-ER-010、V-VAL-E-055、V-SANKI-EF-001 | fixed |
| AUD-EQU-SANKI-05 | minor | (1)2013年の筆頭株主（三井生命9.00%）の省略、(2)受注高263,512が兼業込みであることの未記載、(3)株式分割の典拠が株価二次データのみ | (1)§企業境界：2013年・2026年の上位株主と三井生命9.00%を併記（資本支配でない判断は不変）。(2)§最新年度：工事のみ260,921、不動産事業2,590を含む合計263,512と明記。(3)§最新年度：有報注記（※３）を典拠に追加 | C-HVC-E-020；C-SANKI-EF-002、M-SANKI-EF-006（S-HVC-E-027 PDF p.30〜31）；C-SANKI-EF-003（S-HVC-E-027 PDF p.8 注記※３） | fixed |

## W6V・記録訂正の反映（1c）
- W6V（equipment_w6_validation.md）：H-SANKI-ER-01（V-VAL-E-052）・H-SANKI-ER-02（V-VAL-E-053）はinconclusive → 仮説表・本文で「未検証の候補」と明記。K-SHINRYO-ER-001（H-HVC-E-03、有効）、K-OBAYASHI-ER-001（H-XE-03、有効）、K-EXEO-ER-002（H-XE-02、有効（弱））とH-VAL-E-007を仮説表・考察に反映。分岐整理（branches.md）でH-HVC-E-01→H-SANKI-ER-01は単独改訂で対象外。
- record_corrections.md：本報告が引用する記録のうち該当はC-SANKI-ER-005（M-HVC-E-293ほかの訂正記録）で、本文は既に訂正記録C-SANKI-ER-005を引用しており変更不要。M-HVC-E-293等・C-HVC-E-023・C-XE-011・V-XE-011は本文で引用していない。
- 1b：本報告に回付された反例はない（V記録V-SANKI-EF-001はK-SHINRYO-ER-001を回付先として処理したものではなく、counterexample_idsは空にした。K-SHINRYO-ER-001の回付先はALL-equipment-W7）。

## 統括への回付（正本台帳の訂正依頼）
| 対象記録 | 誤り | 訂正記録 |
|---|---|---|
| C-SANKI-ER-004（括弧内の前年比） | 「前年比−19%,−26%,−1%,−28%,−26%」はカテゴリ11絶対量の前年比。原単位の前年比は−20.6／−24.6／−14.9／−37.2／−26.0% | C-SANKI-EF-001 |
| C-SANKI-ER-021 | 「年率で−19〜−28%（2023年度のみ−1%）と滑らか」は絶対量の前年比。原単位は−15〜−37%で、「滑らか」の根拠にならない（単調減少のみ成立） | C-SANKI-EF-001 |
| K-SANKI-ER-001（description） | 同上。単調減少という反例の核心は不変 | C-SANKI-EF-001 |

## 未解決・注意
- RUN-SANKI-ER-01〜03は検証記録のmodel_run欄として台帳に存在するが、evidence/model_runs/ にディレクトリがない（W5以前からの状態）。本修正では新規RUNを作っていない。
- H-SANKI-ER-02の命題中「年−15%以上の滑らかな減少」は、2023年度の原単位前年比−14.9%がわずかに下回る。過去値の記述で予測1（2026年度−10%以上）には影響しない。改訂は作成者の名前空間に属するため本タスクでは行わず、本文に注記した。
