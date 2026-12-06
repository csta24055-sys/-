# ワークフロー定義と統括補助スクリプト（記録用の写し）

- 本ディレクトリは、各ワーカー（サブエージェント）に与えた指示（Workflow スクリプト）と統括の補助スクリプトの写しである。再現・再開のために保存する。実行時の正本はセッションの作業領域（`/tmp/claude-0/s/525046745842/scratchpad/`）にあり、スクリプト内のパスはその領域を指す。再開時はパスを置き換えて使う。
- 主な対応：`w1_*.js`（W1 収集）、`w2_*.js`（W2 クラスタ検証）、`w4_cross.js`（W4 異業種横断）、`w5_report.js`（W5 報告書）、`w6_validate.js`（W6V 独立検証）、`w7_audit.js`（W7 個別監査）、`w7_fix.js`（W7 修正＋独立再検証）、`w7_integrate.js`（W7 統合＋統合監査）、`w7k_revalidate.js`（W7K 反例の独立再検証、plan §5g）、`w7_fix_all.js`（統合報告の修正＋独立再検証、§5h）、`w7_successor.js`（W7S 後継版確認、§5h）、`w7_fix_succ.js`（W7FIX2 後継版確認・統合再検証の指摘への修正＋独立再検証、§5i）、`w7k2_revalidate.js`（W7K2 統合タスクの反例と記録の独立再検証、§5i）、`w7_final_audit.js`（最終独立監査、§5i）、`w7k3_revalidate.js`（W7K3 独立 V を欠いた反例の再検証、AUD-FIN-GEN-01）。`w7_fix_succ.js` は args.round・args.why で、最終監査の指摘への修正（W7FIX3）にも使った。
- 補助：`merge_done.sh`／`w5_post.sh`（完了ワーカーのマージ・出典表・台帳同期・検査・コミット）、`next_audit.py`（監査バッチ編成）、`plan_fix.py`（修正対象の抽出、plan §5f）、`apply_k_routing.py`（W6V の反例還元の適用）、`succ_pairs.py`（後継版確認の対の計算）、`watch_all.sh`／`autocommit.sh`（監視・定期チェックポイント）。
- 秘密情報は含まない。スクリプトは更新のたびに統括が写しを上書きする。
