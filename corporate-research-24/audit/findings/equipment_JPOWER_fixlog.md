# 修正記録｜JPOWER｜equipment

- 対象：reports/equipment/04_JPOWER.md（W5草稿 → W7修正版）。修正 JPOWER-equipment-W7FIX（opus/high）・2026-12-06。名前空間 JPOWER-EF。
- 監査記録：audit/reviews/equipment_JPOWER.md（AUDIT-equipment-B2-W7、needs_fix：critical 0／major 1／minor 3）。
- 再取得した原典：会社IR掲載PDF houkoku72q4.pdf（S-PWR-E-011、第72期【設備投資等の概要】p.45）、houkoku74q4.pdf（S-PWR-E-010、第74期【設備投資等の概要】p.44）。pdftotext -layout で表と表直下の注を確認（R-JPOWER-EF-001、R-JPOWER-EF-002）。
- 追加反映：W6Vの独立検証 V-VAL-E-012（H-JPOWER-ER-001、mixed）・V-VAL-E-013（H-JPOWER-ER-002、mixed）と分岐統合 H-VAL-E-001（shared/models/equipment_w6_validation.md、shared/dependencies/equipment_hypothesis_branches.md）。shared/record_corrections.md に本報告の引用記録に関わる訂正はない。W6Vから回付された反例（K）はない。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-EQU-JPOWER-01 | major | FY2025の既存設備改良工事費を「未確認」とし、H-JPOWER-ER-002の予測1を「第74期の注記を未読のまま事前登録した」としていたが、値（79,922百万円）は本稿がFY2025設備投資の典拠とした同じ節の表直下の注にあった。予測1は in-sample。 | §歴史的全期間（表に改良工事費列を追加、年率6.2%）、§最新年度・現況（観測事実に注記値を記載、限界を訂正）、§知見4（検証状態）、§仮説・検証・反例（一覧表、検証できなかった仮説の記述を訂正し in-sample を明記、W7改訂 H-JPOWER-EF-001 を登録：予測はFY2026以降に限定、3年平均で判定）、§構造モデル（I_r の行）、§条件付き将来像2、§結論 | S-PWR-E-010 第74期【設備投資等の概要】p.44 表直下の注（R-JPOWER-EF-002）→ C-JPOWER-EF-002、M-JPOWER-EF-002、M-JPOWER-EF-006、RUN-JPOWER-EF-01。EDINET版の同値 C-VAL-E-001・M-VAL-E-005。改訂仮説 H-JPOWER-EF-001（supersedes H-JPOWER-ER-002）。W6V判定 V-VAL-E-013 | fixed |
| AUD-EQU-JPOWER-02 | minor | FY2023の改良工事費を「欠測」としていたが既引用の第72期に記載（63,586百万円）。変動係数の比較が異なる窓（改良工事費6年対総額8年）だった。 | §歴史的全期間（表・本文に63,586を補完、同一窓CV：FY2018〜2024 0.094対0.159、FY2018〜2025 0.131対0.188、W5の0.10対0.19を置換）、§最新年度・現況 考察（比率47〜54%の注記にFY2025 42.4%を追加）、§知見4、§構造モデル、§出典（主な限界4を訂正）、§企業境界（FY2023も旧区分と明記） | S-PWR-E-011 第72期【設備投資等の概要】p.45 表直下の注（R-JPOWER-EF-001）→ C-JPOWER-EF-001、M-JPOWER-EF-001、C-JPOWER-EF-003、RUN-JPOWER-EF-01 | fixed |
| AUD-EQU-JPOWER-03 | minor | 最新年度の設備投資を総額と送変電比率のみで示し、FY2025の総額増の主因（海外・送変電）を示さず、シナリオ2「移行投資の顕在化」と混同されうる。 | §最新年度・現況（区分別内訳と前年差：海外+37,983＝増加分の67.7%、送変電+15,557＝27.7%、発電+2,789＝5.0%）、同考察（移行投資によるかは未確認と明記）、§条件付き将来像2（FY2025の総額増はシナリオの引き金の観測とみなさないと明記し、観測指標を発電事業設備投資・移行案件の工事費に変更） | S-PWR-E-010 第74期 p.44 表（R-JPOWER-EF-002）→ C-JPOWER-EF-002、M-JPOWER-EF-003〜005、C-JPOWER-EF-003、RUN-JPOWER-EF-01 | fixed |
| AUD-EQU-JPOWER-04 | minor | 知見1・結論が、FY2025の石炭当たり排出の段差を「構成の離散変化として現れている」と強く書き、代替説明を列挙していなかった。 | §最新年度・現況 考察、§知見1（見出しと本文を「同期」の水準に修正し、炭種・負荷配分・他所の環境設備更新・保証/算定取扱いの変更・丸め誤差を列挙）、§仮説・検証・反例（K-PWR-E-008の限界）、§構造モデル（NOxの行）、§結論第2項、§出典（主な限界6を追加） | S-JPOWER-E-002 環境負荷データ表（石炭使用量+1.5%、石炭灰/石炭 9.6%→10.4%は筆者算出）、R-JPOWER-E-002（第三者保証はFY2025列のみ）、C-JPOWER-E-019（省エネ法定期報告の取扱い変更）→ C-JPOWER-EF-004、RUN-JPOWER-EF-01 | fixed |
| （監査所見・issue外） | — | 知見3の見出し「グループの技術判断の対象外にある」は索引件数と不在観察からの推論で、表現が強い。 | §知見3の見出しと本文、§空調・換気・空気清浄度 考察を「通読範囲で確認できない」水準に修正し、W6V（V-VAL-E-012）と統合版 H-VAL-E-001 を反映 | V-VAL-E-012、C-VAL-E-002、H-VAL-E-001 | fixed |

## 構造モデルの変更
companies/JPOWER/equipment/models/README.md を全置換：I_r（全8期・同一窓CV・FY2014〜FY2017）、I_n（FY2025の区分別）、段差の因果の留保、検証状態（V-VAL-E-012・V-VAL-E-013・H-VAL-E-001・H-JPOWER-EF-001）、適用限界（注記範囲の表記変更）を更新。

## 残る課題
- 注記範囲（電気事業→発電事業及び送変電事業）の同一性は第75期以降で確認する（W6V未決事項8）。
- H-JPOWER-EF-001 の検定は第75〜77期の注記で、本名前空間以外のタスクが行う。
- 排出段差の帰属には発電所別の排出・燃料データが必要である。
