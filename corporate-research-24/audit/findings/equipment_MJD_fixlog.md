# 修正記録｜MJD｜equipment

- 対象：reports/equipment/14_MJD.md（W5草稿 → W7修正版）
- 修正タスク：MJD-equipment-W7FIX（opus/high、名前空間 MJD-EF）・2026-12-06
- 根拠：独立監査記録 audit/reviews/equipment_MJD.md（AUDIT-equipment-B4-W7、needs_fix）、audit/issues.csv（owner=MJD-equipment-W5）
- W6V（shared/models/equipment_w6_validation.md）：H-MJD-ER-01 の V-VAL-E-038（inconclusive）と H-TOBU_REAL_ESTATE-ER-01 の V-VAL-E-011（mixed）を本文に反映。shared/record_corrections.md に本報告の引用記録に関わる訂正はなかった。本報告に回付された反例（W6V）はない。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-EQU-MJD-01 | major | 親会社依存の「低下（どの指標でも方向は同じ）」を4時点（FY2016・19・24・25）だけで主張し、年次系列という否定証拠を検討していなかった | 歴史的全期間に10期の年次表（親会社向け売上・比率(a)(c)・CMS・出向者賞与負担）を追加。事業価値「親会社依存の水準」、知見4、仮説表（H-MJD-E-04・H-RED-E-05・H-RED-E-12）、検証結果K-RED-E-002、限界、構造モデル（パラメータ・結合）、将来像5、結論5を、非単調・端点依存・水準の幅（21〜32%／25〜54%）を明示した記述に改めた。K-RED-E-002の再検証を年次系列でやり直した | 決算公告10期のPDFを当社サイトから再取得（20170630〜20260626.pdf、pdftotext -layout）：貸借対照表 売掛金・預け金、関連当事者注記（1）親会社。新規記録 M-MJD-EF-001〜030、C-MJD-EF-001〜003、R-MJD-EF-001〜006、V-MJD-EF-001（H-MJD-E-04、K-RED-E-002、mixed）、V-MJD-EF-002（H-RED-E-12、mixed）。分母は C-RED-E-010 | fixed |
| AUD-EQU-MJD-02 | major | 結論4「知的財産は当社に集中しない」は、作成者自身が未検証とする H-MJD-ER-01（n=4）の断定だった | 結論4を「確認した4件では名義が分散」という観測に限定し、50件（F24 23件）の名義構成が未照合で一般化は未検定の仮説と明記。知見3、検証結果（K-RED-E-005・H-MJD-ER-01の検証状態）、仮説表、構造モデル（R3・知財の分配）を修正。W6Vの V-VAL-E-038（inconclusive）を引用 | C-MJD-ER-008、C-MJD-E2-007、C-RED-E-012、V-VAL-E-038。gBizINFO・J-PlatPatでの出願人構成の照合は本タスクでも未実施（予測1・2は未検定のまま） | fixed |
| AUD-EQU-MJD-03 | minor | 特許第6453951号で、出願人に当社がない点だけを記し、発明者欄に当社所属と推定される者が含まれる点を書いていなかった。知見3が特許情報の一部と整合しない可能性 | 歴史的全期間・空調章・知見3・検証結果・限界・結論4で、名義（出願人）と寄与（発明者）を区別し、同姓による推定であることを明記。知見3の「寄与は特許より役割に現れる」を仮説命題に格下げ | Google Patents JP6453951B1 を再閲覧（出願人3者・発明者10名）、空調学会第30報（S-MJD-E2-004）の著者・所属欄と照合：当社所属著者3名の姓が発明者欄に現れることを確認。氏名の完全一致は文字抽出の制約で機械照合できず（監査は同姓同名と記録）。C-MJD-EF-004、R-MJD-EF-007 | fixed |
| AUD-EQU-MJD-04 | minor | 「全期間で見ると件数と単価がともに増えた」は件数の長期系列がない一般化で、FY2019は件数増・単価減だった | 最新年度・現況の考察を「全期間の件数・単価の推移は未確認」に改め、FY2019・FY2021の増減理由が一様でないことを記載 | C-RED-E-010（FY2019・FY2021の増減理由）、C-MJD-ER-006 | fixed |
| AUD-EQU-MJD-05 | minor | BEI比「約22%」に丸め幅の明示がなく、等価モデルの容量「技術者の集団（892名）」は全社員数だった | 熱環境章の考察2と結論3に丸め幅（約1.11〜1.35倍＝約11〜35%）を追記。構造モデルの容量を「社員数892名（定義未確認、技術者数は未確認）」に修正（model.mdも同様） | M-MJD-E2-025、C-MJD-E2-025、C-MJD-E-001、M-MJD-E-026 | fixed |
