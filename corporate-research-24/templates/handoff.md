# エージェント引継ぎ
タスクID、担当、モデル実測値、実行範囲、状態、開始/終了、出典ID、変更ファイル、未解決、反例、次の担当、独立性の制約。正本変更は統括に提案。

## manifest.json（受け箱・最後に書く）
```json
{"task_id":"TEPCO-general-W1","namespace":"TEPCO-G","extra_namespaces":[],"company_id":"TEPCO","layer":"general",
 "role":"collector","model_requested":"sonnet/medium","completes_tasks":["TEPCO-general-history"],
 "task_status_after_merge":"reviewed","outputs":[{"src":"files/x.md","dest":"shared/industry/x.md","replace":false}],
 "read_shared":false,"complete":true,"blockers":["TEPCO公式サイトはアクセス拒否(403)"]}
```
