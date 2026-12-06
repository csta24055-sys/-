# 修正記録（後継版確認）｜EXEO｜general

修正タスク：EXEO-general-W7FIX2（opus/high）・2026-12-06。対象：reports/general/24_EXEO.md。根拠：audit/findings/general_EXEO_successor.md（XFER-general-W7S1）、evidence/hypotheses.jsonl（H-XG-01、H-ALL-G-05）、evidence/validations.jsonl（V-EXEO-GR-009、V-ALL-G-011、V-KRV-G-008）、shared/counterexamples.jsonl（K-EXEO-GR-001のstatus_history）、shared/models/general_k_revalidation.md §3.8・§5。新規の資料・主張・検証記録は作成していない。後継版H-ALL-G-05の再検証は行っていない。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs | status |
|---|---|---|---|---|---|
| AUD-GEN-EXEO-S-01 | major | FY2022の同年低下を旧版H-XG-01の層構造の例外候補とし、キャリア投資との交絡で判定保留、独立再検証は未了と記していた。後継版H-ALL-G-05では初期の圧縮は予測内で、例外となりうるのはk=2の反発の欠如。独立再検証V-KRV-G-008（contradicts）は反映されていなかった | §知見と考察 競合する説明と点検（交絡をセグメント分解の結果に更新：▲1.77pt／▲0.17pt、都市インフラ8.47%→6.23%）／§仮説・検証・反例 仮説の系譜（H-XG-01の置換とH-ALL-G-05の行を追加）・検証結果の要点（「旧版H-XG-01はH-ALL-G-05に改訂」、変更点、読み替え、V-KRV-G-008の判定、後継版は未検証と明記）／§構造モデル 共通モデルとの差（k=2の反発の欠如に改訂）／§条件付き将来像 4（観察点を都市インフラの反発に）／§結論（例外候補→旧版はEXEOへの適用部分が反証、後継版の下では初期圧縮は予測内、例外はk=2反発の欠如） | H-XG-01、H-ALL-G-05、V-ALL-G-011、C-ALL-G-005、V-KRV-G-008、C-KRV-G-011、K-EXEO-GR-001、V-EXEO-GR-009、K-SHINRYO-GR-001 | fixed |
| AUD-GEN-EXEO-R-01 | minor | 本文が台帳状態を「revalidatedだが…returnedへ差し戻すよう統括に依頼」と記し、統括の差し戻し後の状態と食い違っていた。指摘後さらにV-KRV-G-008によりrevalidatedへ遷移しており、指摘文の推奨文言（returned・独立再検証待ち）も現状と異なる | §仮説・検証・反例 検証結果の要点（台帳の状態：統括の差し戻し後、独立再検証V-KRV-G-008でrevalidated、と現状に一致させた）／§出典・証拠ID・独立監査（統括への依頼のK項を「完了」とした） | K-EXEO-GR-001（status_history）、V-EXEO-GR-009、V-KRV-G-008 | fixed |
| （後継版確認の「限定」項目、issue未登録） | — | 人員の粘着性H-HVC-G-002の例外記述が後継版H-ALL-G-06を参照していなかった | §仮説・検証・反例 棄却・不成立の記録（後継版H-ALL-G-06は境界変更を除くため、例外かは未確定と注記） | H-HVC-G-002、H-ALL-G-06、X-XG-020、K-XG-010 | fixed（任意の付随修正） |

その他：状態行を「W7修正版（後継版確認の指摘対応・再検証待ち）・修正 EXEO-general-W7FIX2・2026-12-06」に更新。AUTO-SOURCES ブロックを削除（統括が再生成）。必須の##見出し13個は順序どおり維持。
