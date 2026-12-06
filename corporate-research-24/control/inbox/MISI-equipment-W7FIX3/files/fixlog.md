# 修正記録（最終監査）｜MISI｜equipment

修正タスク：MISI-equipment-W7FIX3（2026-12-06）。対象：reports/equipment/11_MISI.md。指摘の出典：audit/reviews/final_audit.md（AUDIT-final）、audit/issues.csv。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs | status |
|---|---|---|---|---|---|
| AUD-FIN-ALL-03 | minor | 「企業境界と研究方法」の研究方法（旧 l.21）は、総合層が登録した原典 S-MISI-G-001・S-MISI-G-008・S-MISI-G-017 の「いずれも」本研究のタスクが再読したと書いていたが、挙げた査読記録 R-MISI-ER-008・R-MISI-ER-009 はそれぞれ S-MISI-G-008・S-MISI-G-017 のもので、S-MISI-G-001 の査読は総合層の R-MISI-G-001 しかなかった。 | 企業境界と研究方法：再読の記述を S-MISI-G-008（R-MISI-ER-008）と S-MISI-G-017（R-MISI-ER-009）に限定した。S-MISI-G-001 には設備層の再読記録がないこと、会社同定の照合記録（companies/MISI/identity.json）が境界の根拠として挙げる資料としてだけ参照し、考察・仮説・検証の根拠には用いないことを明記した。歴史的全期間（旧 l.64・l.84）：S-MISI-G-001 の引用に、設備層では未再読で境界記録としてのみ参照する旨の限定を付けた。出典・証拠ID・独立監査：証拠の基盤に identity.json（根拠 S-MISI-G-001、査読は R-MISI-G-001 のみ）の項を追加し、監査の経過に本修正を追記した。自動出典表は統括の再生成のため削除した。 | S-MISI-G-001、R-MISI-G-001、S-MISI-G-008、R-MISI-ER-008、S-MISI-G-017、R-MISI-ER-009、C-MISI-E-002 | fixed |

補足
- 方針：統括の指示が示す二案のうち、原典を再読して査読記録を作る案ではなく、記述を記録のある範囲に限定する案を採った。本タスクでは S-MISI-G-001 を取得・閲読しておらず、新しい資料・査読記録は登録していない。
- 本文の事実記述（分社型共同新設分割による発足、2013年4月以降のIFRS連結境界、2016年1月の統合）は変更していない。いずれも identity.json の記録として引用し、発足の事実は設備層の主張 C-MISI-E-002（S-MISI-E-001 p.49）でも裏づけている。
- 後継版確認（audit/findings/equipment_MISI_successor.md）は影響なし2件で、本修正と無関係のため本文の該当ブロックは変更していない。総合層の報告書は読んでいない。
