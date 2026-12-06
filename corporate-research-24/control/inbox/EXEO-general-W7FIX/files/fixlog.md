# 修正記録｜EXEO｜general

- 修正タスク：EXEO-general-W7FIX（opus/high、報告書作成・監査に関与していない）、2026-12-06
- 対象：reports/general/24_EXEO.md（W5草稿）→ W7修正版
- 監査記録：audit/reviews/general_EXEO.md（AUDIT-general-B6-W7、needs_fix：major 1、minor 5）
- 再取得した原典：S-EXEO-G-001（第72期有報、会社サイトPDF yuuhou202603.pdf、MD&A p.37・p.40）、S-EIC-G-022（第71期有報、yuuhou202503.pdf、沿革p.3-4・連結範囲の変更p.89・企業結合等関係p.116）。pdftotext -layoutで照合。
- 併せて反映：W6V独立検証（shared/models/general_w6_validation.md）でH-EXEO-GR-01/02はinconclusive（V-VAL-G-047/048）。shared/record_corrections.mdに本報告の引用記録に関わる訂正はない。W6Vから本報告へ還元された反例はない。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-GEN-EXEO-01 | major | 結論の「検証結果」に、未検証の機構（社長人事は取引依存で維持される）を、持分仮説の不成立を示すV-EIC-G-012を根拠に記述していた | §経営者・組織・事業 考察を「観測事実（社長4代・NTT系上位株主なし、持分仮説の不成立）」と「機構（仮説・未検証）」に分割。§結論の検証結果から削除し、観測事実の項と「仮説（未検証）」の項（H-EIC-G-010、V-XG-017判定不能、競合仮説未排除）へ移した。§構造モデル（共通モデルとの差）と§条件付き将来像5の「取引依存」の断定も仮説表現に改めた | V-EIC-G-012（対象H-KANDENKO-G-04、contradicts）、H-EIC-G-010（registered、予測未到来、competing_hypotheses）、V-XG-017（inconclusive）、C-EXEO-G-011〜015、C-EXEO-G-037、C-EXEO-G2-015（台帳照合。社長経歴は監査人が原典で一致確認済み） | fixed |
| AUD-GEN-EXEO-02 | minor | アクセス拒否ホスト（snk.jftc.go.jp）を第三者抽出で読んだ資料の内容詳細（入札対象・違反類型・課徴金・判決の帰結）を⑥等で再掲していた。台帳access_status=partialも実態と不一致 | §歴史的全期間⑥、§企業境界と研究方法（研究方法・矛盾対応4）、§歴史的全期間 考察（C-EXEO-G2-026の内容）、§結論 限界、§出典から内容詳細を削除し、「記録の存在を発見したが原典は直接取得不能、内容は未確認」の記載にとどめた。access_statusのnot_retrievedへの訂正を統括に依頼（§出典・manifest blockers） | S-EXEO-G2-009/010（access_status partial、C-EXEO-G2-024 limitations「curl不可のためExa抽出テキストで読んだ」）。規約により再取得は試みていない | fixed（台帳訂正は統括待ち） |
| AUD-GEN-EXEO-03 | minor | 新中計の2030年目標である「三セグメントの利益均等化」のFY2025未達を発信と行動の「不一致」に数え、旧目標（2030年度に各セグメント売上を同等程度）の概ね達成を記載していなかった | §知見と考察5：利益均等化を「不一致に数えない点（目標の出発点）」へ移し、旧目標の概ね達成（255,693／248,455／283,566百万円、最大/最小約1.14倍）を「一致」に追加。セグメント範囲の同一性は未確認と明記 | C-EXEO-G-027、C-EXEO-G2-032（S-EXEO-G2-004 事業等のリスク(1)）、C-EXEO-G-025、C-EXEO-G2-011 | fixed |
| AUD-GEN-EXEO-04 | minor | システム+41.3%・子会社側増収について、会社が挙げる主因（Next GIGA案件）を明記せず、FY2024取得子会社の通年寄与という交絡も検討していなかった | §最新年度・現況（前期比の伸び）にMD&Aの増収要因（Next GIGA案件・大型手持工事・容量対策工事）と、FY2024取得3社の取得日非開示による通年寄与の交絡を追記。§知見と考察1を観測・交絡・考察に分け、V-EXEO-GR-006のsupportsは交絡を限界に含む判定と明記。§出典の主な限界に追加 | 新規C-EXEO-GF-001（S-EXEO-G-001 MD&A(1)①ア p.37、システムソリューション事業の概況 p.40）、新規C-EXEO-GF-002（S-EIC-G-022 連結範囲の変更p.89、企業結合等関係p.116「重要性が乏しいため記載を省略」、沿革p.3-4に取得日記載なし）、査読R-EXEO-GF-001/002 | fixed（通年寄与の大きさは原典に開示がなく未確認として残る） |
| AUD-GEN-EXEO-05 | minor | K-EXEO-GR-001の状態を「open」と記していたが台帳はrevalidated。しかもその遷移は反例作成タスク自身（V-EXEO-GR-009）による記録で、返却先の独立再検証ではない | §仮説・検証・反例（H-XG-01の検証結果と系譜表）、§結論：台帳上revalidatedであること、その遷移が作成者自身の点検によること、返却先の独立再検証が未了であることを明記し、「返却済み・独立再検証待ち」と表記。台帳状態のreturnedへの差し戻しを統括に依頼。同じH-XG-01への別反例K-SHINRYO-GR-001（W6Vで有効、ALL-general-W7へ還元）を併記 | shared/counterexamples.jsonl K-EXEO-GR-001（status_history：returned→revalidated by EXEO-general-W5, ref V-EXEO-GR-009）、shared/models/general_w6_validation.md §3 | fixed（台帳訂正は統括待ち） |
| AUD-GEN-EXEO-06 | minor | 知見3の見出し「NTT向けの縮小は利益率を下げる方向に働く」が因果表現で、根拠（小標本の順位相関、2時点の区分利益率）を超えていた | §知見と考察3の見出しを「NTT向け比率の低下は、利益率の上昇を伴っていない（構成効果は未分離）」に改め、本文に因果未検証・構成効果と採算変化の未分離を明記 | C-EIC-G-028（ρ=+0.49、n=13、limitations「因果は未検証」）、C-EXEO-GR-011（ρ=+0.35）、V-EXEO-GR-004 | fixed |
| （W6V反映） | — | H-EXEO-GR-01/02を「未検証」とだけ記していた | §仮説・検証・反例（系譜表・未検証として残る仮説）、§結論、§出典：W6V独立検証V-VAL-G-047/048（いずれもinconclusive、予測窓未到来、判定期日）を引用 | V-VAL-G-047、V-VAL-G-048 | fixed |
