# 修正記録（最終監査）｜MARUBENI｜equipment

修正担当：MARUBENI-equipment-W7FIX3（opus/high）・2026-12-06。対象：reports/equipment/06_MARUBENI.md。本修正担当は本文の執筆・監査・再確認・後継版確認のいずれにも関与していない。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs | status |
|---|---|---|---|---|---|
| AUD-FIN-EQU-07 | minor | §最新年度・現況の見出し「財務・組織（有価証券報告書で確認できる最新はFY2024）」が不正確。FY2025（第102期）の有報は2026年6月12日に提出済みで、共有の資料台帳に S-MARUBENI-G-001（EDINET S100YAY4、総合層が登録）として存在するが、設備層には査読記録がなかった（統括訂正 AUD-FIN-ALL-01）。 | 対応(a)を採用。原典PDF（S100YAY4、248頁）を本層が自ら取得し、該当節を実読して査読記録を作成。§最新年度・現況：見出しを「本層で読んだ有価証券報告書の最新はFY2025＝第102期」に改め、収益・当期利益・電力・インフラサービスの利益・設備・研究開発・従業員・連結会社数をFY2025値に更新し、FY2024値を併記（セグメント再編で旧電力区分と比較できない旨を明記）。【限界】を読んだ範囲と、半期報告書の支配喪失益との対応が未確認である旨に置換。§冒頭：FY2025有報は総合層が登録した資料記録の原典を本層が自ら読んだ旨を付記。§歴史的全期間：単体・連結従業員にFY2025末を追記。§責任主体・実務・組織・人材形成：単体従業員と電力単体人員にFY2025末を併記。§出典・証拠ID：有報一覧にS-MARUBENI-G-001を追加、主張範囲にC-MARUBENI-EF3-001〜005を追加、限界4を「一部の節のみ読んだ」に改めた。 | S-MARUBENI-G-001、R-MARUBENI-EF3-001、C-MARUBENI-EF3-001〜005、M-MARUBENI-EF3-001〜010（FY2024値：S-MARUBENI-E-001、C-MARUBENI-E-023・025・029・030、M-MARUBENI-E-001・002・005・007〜011） | fixed |

補足
- 新規資料の登録はない（S-MARUBENI-G-001 は共有台帳の既存資料）。査読記録 R-MARUBENI-EF3-001（coverage partial）を本層の名前空間で作成した。総合層の主張・報告は読んでいない。
- 自動生成ブロック（AUDIT-STATUS、SUCCESSOR-CHECK）は変更していない。AUTO-SOURCES ブロックは指示どおり削除した（統括が再生成）。
- 他の未解決の指摘（AUD-EQU-MARUBENI-01〜08）は本タスクの対象外で、変更していない。
