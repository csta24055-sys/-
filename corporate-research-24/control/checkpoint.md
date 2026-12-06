# チェックポイント
更新：2026-12-06T20:50Z（UTC）
状態：W7（独立監査・修正・統合・最終化）の途中。W0〜W6 は完了。正式報告書 50 本はすべて執筆済み。個別 48 本は独立監査・修正・独立再検証を済ませた。
実測利用枠：週次割合は観測不能。代理指標は `control/resource_log.csv` と `control/usage_proxy.csv` に記録する。

## 実行中（この時点）
- W7S 総合（個別報告の後継版確認、run wf_53b6620a-2ca）：バッチ 1・2 はマージ済み。バッチ 3・4 は実行中。
- 総合の統合報告の独立再検証（AUDIT-ALL-general-R-W7、run wf_bf1f609c-54a の後段）。修正（ALL-general-W7FIX）はマージ済み。
- 設備の統合報告の修正と独立再検証（ALL-equipment-W7FIX → AUDIT-ALL-equipment-R-W7、run wf_f822c617-a70）。

## 残工程（順序）
1. 完了した受け箱をマージする：`/tmp/…/w5_post.sh` 相当で、`python3 tools/merge_inbox.py <TASK>` → `tools/update_report_registry.py` → `tools/append_source_table.py` → `tools/check.py`。続けて `python3 tools/apply_issue_updates.py <FIX> <RECHECK>` を実行する。
2. W7S 総合の結論影響（AUD-GEN-*-S-NN、major）は W7FIX2 で修正し、独立再検証する（`control/workflows/w7_fix_succ.js`）。
3. 設備の統合修正の確定後：W7S 設備（`control/workflows/succ_pairs.py equipment ALL` で対を計算）→ 結論影響の W7FIX2。K-ALL-E-001 など統合タスクの反例は W7K2 で独立再検証する（`control/workflows/w7k2_revalidate.js`）。
4. 注記を自動付与する：`tools/insert_successor_check.py`、`tools/append_audit_status.py`（全 50 本）、`tools/append_source_table.py --all`、`tools/audit_summary.py general|equipment`。
5. 最終独立監査（`control/workflows/w7_final_audit.js`）：FINAL-<layer>-W7 → AUDIT-final。
6. `python3 tools/finalize_tasks.py`（dry run）で確認し、`--apply` で適用してから `python3 tools/check.py --mode final` を実行する。残エラーはそのまま報告する（plan §5i）。
7. 集計：`tools/stats.py`、`tools/usage_proxy.py`、resource_log。CHANGELOG 1.3、この checkpoint を最終版に更新し、commit・push。

## 再開時の確認
- 未マージの受け箱：`python3 tools/merge_inbox.py --all --dry-run`。エラーの無いものからマージする。
- 未解決の critical/major：`python3 -c "import csv;[print(r['id'],r['owner']) for r in csv.DictReader(open('audit/issues.csv')) if r['severity'] in ('critical','major') and r['status']!='resolved']"`
- 反例の状態：`shared/counterexamples.jsonl` のうち、status が returned のもの。
