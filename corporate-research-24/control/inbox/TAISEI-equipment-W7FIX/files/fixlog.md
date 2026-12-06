# 修正記録｜TAISEI｜equipment

- 対象：reports/equipment/17_TAISEI.md（W5草稿 → W7修正版）
- 修正タスク：TAISEI-equipment-W7FIX（opus/high）・2026-12-06、名前空間 TAISEI-EF
- 監査記録：audit/reviews/equipment_TAISEI.md（AUDIT-equipment-B4-W7、needs_fix）

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-EQU-TAISEI-01 | major | 大成設備の売上÷外注費（全工種）＝6.4%から「設備施工の9割超がグループ外」と転用し、V-TAISEI-ER-008は「φの仮定なしで成立」とした | 「施工」行と考察（責任主体・実務・組織・人材形成）、層横断表のH-GCN-E-10行と未検証リスト（仮説・検証・反例）、抵抗R1・R-2・図式・共通点・適用限界（構造モデル）、結論1、知見5、主な限界。「9割超」は全工種の外注に限定し、設備工事は上限6.4%/φo（φo=0.10で約64%）、建築売上分母では3.9%/φb（φb=0.10で約39%）の条件つきに改めた。V-TAISEI-ER-008をV-TAISEI-EF-002（inconclusive）で置き換え、model.mdも改訂 | C-TAISEI-EF-005、V-TAISEI-EF-002、R-TAISEI-EF-001。S-TAISEI-E-001（S100YBGF）を再取得：完成工事原価報告書（外注費756,419百万円、原価計1,203,439百万円）、セグメント情報（建築外部顧客売上1,248,588百万円）、事業の内容・関係会社の状況（大成設備）。大成設備の自社サイトは接続不能（期間確認できず、限界に記載） | fixed |
| AUD-EQU-TAISEI-02 | minor | 「2019→2023年度の利益率低下−7.7ptは総合建設4社で最大」を固有点としたが、4社は清水を含まず、清水は−9.1pt | 知見4（知見と考察）、「大成の固有点」第3項（構造モデル）、model.md 5章。比較対象（鹿島・大成・大林組・竹中）を明記し、清水−9.1ptを併記して、5社では最大でないとした | C-XE-010、RUN-XE-01、C-SHIMIZU-ER-006 | fixed |
| AUD-EQU-TAISEI-03 | minor | 「グループ設備子会社比率が5社中最大（3.9%）」は大林組を含まない4社比較で、分母も社ごとに異なる | 「大成の固有点」第1項（構造モデル）、model.md 5章。「売上を取得できた4社中」（清水1.4%・鹿島2.4%・大成3.9%・竹中1.2%）とし、分母の違いを注記 | C-GCN-E-013、shared/industry/equipment_GCN.md | fixed |
| AUD-EQU-TAISEI-04 | minor | 自動生成の出典表で、S-TAISEI-E-013・014の題名を経由して非役員の著者個人名が表示される | AUTO-SOURCES ブロックを削除（統括が再生成）。本文に個人名はない。独立監査の項に、台帳題名の正規化を統括に依頼したことを記載。台帳（sources.jsonl）の修正はワーカー権限外 | S-TAISEI-E-013、S-TAISEI-E-014（台帳） | partial |
| AUD-EQU-TAISEI-05 | minor | 引用したC-TAISEI-E-011が連結の−3.0%を建築事業に帰属させる誤記を含む。横浜支店ビルのBEI 0.39が創エネ込みである注記がない | 最新年度・現況の連結業績と建築事業の項、事業価値の項の引用をC-TAISEI-EF-001に替えた。歴史的全期間の横浜BEIに「0.39は創エネ込み、除くと0.43」を付記。出典節に記録訂正の依頼を記載 | C-TAISEI-EF-001、R-TAISEI-EF-001（S-TAISEI-E-001 経営成績表・②建築事業・中計数値目標表・主要な経営指標等の推移を再取得）、C-TAISEI-EF-002、M-TAISEI-EF-001、R-TAISEI-EF-002（S-TAISEI-ER-002 2.1を再取得） | fixed |
| K-TAISEI-ER-001（W6V還元） | 反例 | H-TAISEI-E-02に対する反例の再検証が必要 | 仮説・検証・反例に「反例K-TAISEI-ER-001の再検証」節を新設。熱環境の表の生産施設行に実績BEI（0.10、2年目0.06）と運用管理者の記載を追加 | V-TAISEI-EF-001（contradicts）、C-TAISEI-EF-003、M-TAISEI-EF-002・003、R-TAISEI-EF-003・004。S-TAISEI-ER-003（はじめに、1.1、3章、4.3、おわりに）とS-TAISEI-ER-004（はじめに、表-3）を再取得 | fixed |
| W6V反映（1c） | — | W6Vの判定（V-VAL-E-039・040、K-EXEO-ER-002→H-VAL-E-007、K-OBAYASHI-ER-001、V-ALL-E-005→H-ALL-E-06）が本文に未反映 | 仮説・検証・反例（W1仮説の再検証、層横断表のH-XE-02・H-XE-03行、未検証リスト）、知見4、model.md 3章 | shared/models/equipment_w6_validation.md | fixed |
| 追加（任意） | — | 「空気清浄度の数値は皆無」としていたが、再取得した生産施設の論文4.3節にクリーンルームのクラスとエネルギー比率がある | 空調・換気・空気清浄度（観測事実・限界）、結論6、model.md（E_cr） | C-TAISEI-EF-004、M-TAISEI-EF-004、R-TAISEI-EF-003 | fixed |

record_corrections.mdへの依頼（統括）：C-TAISEI-E-011 → C-TAISEI-EF-001、V-TAISEI-ER-008 → V-TAISEI-EF-002、S-TAISEI-E-013・014 の題名から個人名を除く正規化。
