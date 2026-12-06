# 修正記録（最終監査）｜SANKI｜general

- 修正タスク：SANKI-general-W7FIX3（opus/high）、2026-12-06。対象：reports/general/22_SANKI.md
- 方法：台帳（shared/counterexamples.jsonl、evidence/validations.jsonl、evidence/claims.jsonl、evidence/hypotheses.jsonl）と shared/models/general_k_revalidation_3.md §3・§6 に照合した。RUN-SANKI-GR-01 をスナップショットから作業領域で再実行し、output.txt と完全一致を確認した（受注/売上(t)と売上成長率(t+1) r=+0.62 n=14、t+2 +0.55 n=13）。新しい資料・主張・検証記録は登録していない。仮説の再検証は行っていない。
- 自動生成ブロック（AUDIT-STATUS、SUCCESSOR-CHECK）は変更していない。AUTO-SOURCES ブロックは指示に従い削除した（統括が再生成）。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs | status |
|---|---|---|---|---|---|
| AUD-FIN-GEN-06 | minor | 「新しい反例K-SANKI-GR-001（open）」と書き、台帳の現在の状態（revalidated）と異なっていた | 仮説・検証・反例：V-SANKI-GR-002項で「執筆時点の状態は open」と時点を明記し、発見元以外の再検証の経緯（V-ALL-G-010→訂正V-ALL-GF-005→V-ALL-GF2-001、mixed）と現在の状態 revalidated（2026-12-06時点）を追記。V-ALL-GF2-001の要点（受注残の厚い5年のうち売上/人の上昇は2年、粘着性は支持、後継H-ALL-G-06は未検証で形成データとも合わない）を併記。系譜表のH-HVC-G-002行に後継版と独立再検証を追記 | K-SANKI-GR-001、V-ALL-G-010、V-ALL-GF-005、V-ALL-GF2-001、C-ALL-GF2-001、RUN-ALL-GF2-02、H-ALL-G-06 | fixed |
| AUD-FIN-GEN-K3-02 | minor | 受注/売上比→翌年売上の遅れの記述に、独立再検証V-KRV3-G-001の限定（高砂での1年遅れの再現、2年遅れの不再現、多重比較補正後の非有意、近年への偏り、共通需要循環の未排除）がなく、K-SANKI-GR-002の状態表記が登録時のまま（発見者自身による revalidated）だった | 企業境界と研究方法（追補3）、知見と考察（知見2）、仮説・検証・反例（系譜表、V-SANKI-GR-003・009項、未検証として残るもの、交絡・多重比較の点検）、構造モデル・適用限界（流出の記述、適用限界の推計の注記）、条件付き将来像2、結論（検証結果・結論）。K-SANKI-GR-002の状態は「returned→V-KRV3-G-001→revalidated（2026-12-06時点）」の経緯付きで記載 | K-SANKI-GR-002、V-KRV3-G-001、C-KRV3-G-001、C-KRV3-G-002、C-KRV3-G-003、V-SANKI-GR-009、V-VAL-G-040、RUN-SANKI-GR-01 | fixed |
| AUD-GEN-SANKI-02 | minor | 結論の「受注残を介した1〜2年の遅れは、受注/売上比で検出された」が探索的な標本内相関であることを示していなかった（K3-02と同じ箇所） | 結論の検証結果を「探索的な標本内相関」と明記し、V-KRV3-G-001の4点の限定と共通需要循環の未排除を併記。H-SANKI-GR-01は未確定（V-VAL-G-040 inconclusive）と系譜表に明記。なお「FY2019以前の受注残推計」は受注/売上比の相関には当たらない旨を適用限界に注記（C-KRV3-G-003） | V-KRV3-G-001、C-KRV3-G-003、V-VAL-G-040 | fixed |

## 対応しなかった事項
- AUD-GEN-SANKI-01（還元目標の表現と自己株式取得の未達）・AUD-GEN-SANKI-03（三井系「不成立」の判定語）は、本タスクの指定外で、新たな数値の台帳照合を要するため手を付けていない（open のまま）。
- 条件付き将来像1・6の後継版H-ALL-G-06による読み替えは、SUCCESSOR-CHECK ブロック（XFER-general-W7S2）に記載済みで、本文は変更していない。
