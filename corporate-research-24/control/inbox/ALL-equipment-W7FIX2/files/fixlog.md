# 修正記録（後継版確認）｜ALL｜equipment

- 対象：reports/equipment/25_ALL.md（W7修正版 ALL-equipment-W7FIX → 本版 ALL-equipment-W7FIX2）
- 契機：再検証 AUDIT-ALL-equipment-R-W7（audit/reviews/equipment_ALL_recheck.md、pass_with_minor）の未解消1件・新規minor 3件。あわせて独立再検証W7K2（shared/models/equipment_k_revalidation_2.md、V-KRV2-E-001〜005）と後継版確認（shared/models/equipment_successor_check.md）の結果を反映した。
- 方法：台帳（evidence/claims・hypotheses・validations、shared/counterexamples、shared/record_corrections.md）との照合のみ。新規の資料・主張・検証・計算はない。数値はRUN-ALL-EF-04の出力と台帳の値を転記し、竹中の営業利益率（929/16,147＝5.75%）だけを本稿で計算した。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs | status |
|---|---|---|---|---|---|
| AUD-ALL-EQU-10 | minor | 竹中FY2025を比較に含めない理由を「利益率が設備層の台帳に無い」としていた。台帳にはFY2025の連結営業利益がある | §歴史的全期間と最新年度「最新年度」：竹中のFY2022→2024（+1.57pt、パネル内）を示した。FY2025はパネル定義の連結経常利益率が台帳に無いこと、台帳にある連結営業利益929億円（+75.0%）・売上16,147億円（+0.9%）と営業利益率約5.8%を、定義が違うため比0.32・0.54の比較に含めない旨の注記つきで併記した。§統合モデル・限界・感度「限界」の未確認事項を「連結経常利益率は台帳に無い（営業利益はC-TAKENAKA-E-037）」に改めた | C-TAKENAKA-E-037、RUN-ALL-EF-04、C-ALL-EF-003 | fixed |
| AUD-ALL-EQU-R-01 | minor | 棄却仮説表のH-RED-E-05の根拠（29.1%→23.3%の低下）が、訂正記録C-MJD-EF-001・002で端点依存とされていることを反映していなかった。照合表にAUD-EQU-MJD-01がなかった | §横断仮説・検証・反例「棄却・検定不能の仮説」表のH-RED-E-05行：低下は端点依存で、年次系列は非単調（有報分母21.4〜31.3%、売掛金ベース24.6〜53.9%）。残る根拠は水準だけ（V-MJD-EF-001）で、棄却の妥当性は再確認が必要と注記した。§研究範囲と方法の照合表にAUD-EQU-MJD-01の行を追加した | C-MJD-EF-001、C-MJD-EF-002、V-MJD-EF-001、V-RED-E-008、H-RED-E-05 | fixed |
| AUD-ALL-EQU-R-02 | minor | (a)「登録した統合仮説はすべて未検証」としていたが、H-ALL-E-06にはV-OBAYASHI-EF-001（弱い支持）がある。(b) K-ALL-E-001を「状態open」としていた。台帳は revalidated だった | (a) 見出しを「予測の検定はまだ行われていない」に改め、H-ALL-E-06の項にV-OBAYASHI-EF-001（自社への当てはめ、弱い支持、予測窓は未到来）を記載した。W7FIXの仮説の見出しにはV-KRV2-E-004（未決）を記載した。(b) K-ALL-E-001の台帳の状態履歴を記載した。W7FIXのrevalidated（V-ALL-EF-006）は発見元系列の訂正で、独立の再検証ではない。統括が returned に差し戻したあと、独立再検証V-KRV2-E-001で revalidated となり、真の反例ではない（未決）とされた。会社仮説を格下げする根拠はない。§統合モデル・限界・感度「限界」の該当行と、V-ALL-EF-006の段落も同旨に改めた。統括による状態の見直しは台帳上で既に実施済みのため、新たな依頼はしない | V-OBAYASHI-EF-001、H-ALL-E-06、K-ALL-E-001、V-ALL-EF-006、V-KRV2-E-001、V-KRV2-E-004 | fixed |
| AUD-ALL-EQU-R-03 | minor | M5′(a)と価値連鎖の節で、Kenesにも「長期の定額料金」を帰していた。結論2は未検証のH-ALL-EF-05を事実として述べていた | §共通構造と固有構造 M5′(a)と§価値連鎖「運用便益と料金」：定額料金は鹿島ESだけとし、成果連動条項の有無は未確認とした。Kenesは「15年のサービス料」だけで、料金形態は未確認とした。H-ALL-EF-05の項にも「定額」は予測であると注記した。§結論2：観測で言えるのは顧客調達型の2例で便益が顧客に帰属することまでで、契約形態による帰属の分岐は未検証の仮説（H-ALL-EF-05）であり、類型(b)は未検定であると改めた。後継版確認が挙げるJFSの効果保証型ESCOは、料金が連動すれば反例候補、定額なら(a)型の事例として併記し、判定はしていない | C-KEPCO-ER-010、C-KEPCO-ER-011、C-KAJIMA-EF-003、C-TEPCO-E-024、H-ALL-EF-05 | fixed |
| （統括の指示：W7K2・後継版確認の反映） | － | V-KRV-E-009・012を「同じ限定が当てはまる」とだけ記していた。H-TRG-E-04の棄却は「再確認が必要」のまま、H-ALL-EF-03の在標本の当てはまりへの独立再検証も未反映だった。後継版確認のCHUBU（H-ALL-E-01）とTEPCO（H-ALL-EF-05）の候補も記載がなかった | V-ALL-E-002の段落と結論3：V-KRV2-E-002（竹中は真の反例、欠ける項は燃料原単位）とV-KRV2-E-003（鹿島はFY2022のみ）を反映した。H-ALL-EF-03の項と結論2：V-KRV2-E-004（未決。在標本は代理の選び方に依存し、連結売上では33〜50%で閾値3割に届く。代理と閾値を検定前に固定する）を反映した。H-TRG-E-04の行：V-KRV2-E-005で、前提は置き換わったが棄却は維持とした。H-ALL-E-01（M1′、仮説の項、結論2）：中部電力本体の空調研究（V-CHUBU-ER-008）、H-VAL-E-001との役割の範囲の違い、関西電力本体・住友商事（V-ALL-EF-003）を、未決の反例候補として判定せずに記載した | V-KRV2-E-001〜005、V-KRV-E-009、V-KRV-E-012、V-TRG-E-016、V-CHUBU-ER-008、H-VAL-E-001、V-ALL-EF-003 | fixed |

## 変えていないもの
- 中心的な結論（接続区分の一致が符号化の整合の確認であること、5モデルの改訂版が未検証であること、採算の分岐の機構が識別できないこと）は変わらない。
- 自動出典ブロック（AUTO-SOURCES）は統括が再生成するため削除した。
