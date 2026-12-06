# チェックポイント
更新：2026-12-06T21:01Z（UTC）
状態：W7 の最終段。W0〜W6 は完了。正式報告書は 50 本すべて執筆済みで、個別 48 本と統合 2 本は、独立監査、critical/major の修正、独立再検証を済ませた。後継版確認（W7S）と、結論影響の修正（W7FIX2）とその再検証も終えた。反例（K）は全件 revalidated。最終独立監査を実行中。
実測利用枠：週次割合は観測できない。代理指標は `control/resource_log.csv` と `control/usage_proxy.csv` に記録している。

## 実行中（この時点）
- 最終独立監査（run wf_9d49af7f-865、`control/workflows/w7_final_audit.js`）：FINAL-general-W7 と FINAL-equipment-W7 を並列で実行し、続けて AUDIT-final を実行する。

## 残工程（順序）
1. 最終監査の受け箱をマージする：`python3 tools/merge_inbox.py FINAL-general-W7`、`… FINAL-equipment-W7`、`… AUDIT-final`。その後 `tools/update_report_registry.py` → `tools/check.py`。
2. 新しい critical/major があれば、修正と独立再検証を 1 回だけ行う（`control/workflows/w7_fix_succ.js`。args に新しい tag と issues を指定。ALL は nn 25）。minor は開示する。
3. 注記を再生成する：`tools/append_source_table.py --all`、`tools/insert_successor_check.py`、`tools/append_audit_status.py`、`tools/audit_summary.py general|equipment`（--note で未了事項を記す）。
4. `python3 tools/finalize_tasks.py`（dry run）で確認し、`--apply` で適用する。次に `python3 tools/check.py --mode final` を実行し、残エラーはそのまま報告する（plan §5i）。
5. 集計：`tools/stats.py`、`tools/usage_proxy.py`、resource_log を更新する。この checkpoint を最終版に更新し、テスト、commit、push。

## 再開時の確認
- 未マージの受け箱：`python3 tools/merge_inbox.py --all --dry-run`。
- 未解決の critical/major：`python3 -c "import csv;[print(r['id'],r['owner']) for r in csv.DictReader(open('audit/issues.csv')) if r['severity'] in ('critical','major') and r['status']!='resolved']"`
- 反例の状態：`shared/counterexamples.jsonl` で status が returned のもの（現時点では 0 件）。
