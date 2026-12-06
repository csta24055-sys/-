# 並列実行・品質ゲート
統括は利用可能ツール・モデル・推論設定・残量を実測確認し、計画・資源・担当を記録。独立性が必要な査読・反証・監査を担当者から分離。並列数は環境上限・I/O・残量に合わせ、小さなバッチから増やす。全社の最低限カバレッジを先に確保し、残余は根拠不足・影響の大きさ・矛盾・情報価値に配分。資料の長さや件数を成果としない。

波0: 法人同定、初期計画、空白検出。波1: 各社独立収集/査読。波2: 初期知見と仮説の凍結。波3: 同業他社へ移植・独立検証。波4: 異業種/反例検証、元の研究へ還元。波5: 総合個別と設備個別の深掘り。波6: 構造モデルの更新と両層横断比較。波7: 独立監査、全報告書の依存関係更新、最終統合。

各ワーカーは自分のタスクIDで書く。`control/inbox/<task_id>/` に成果とマニフェストを置く。正本の直接同時編集禁止。統括は重複/ID/引用/単位/期間/依存関係を確認してマージし、完了・保留・再調査を記録する。コミットは検証可能な単位で行う。別ワーカーの結論を読まない独立初期段階を確保。

状態: planned → running → reviewed → verified → done、または blocked/stale。`verified` は根拠・反証・限界が確認済みであって仮説成立を意味しない。未取得はblocked、該当なしは理由と調査範囲を記録。仮説更新で依存する結論をstaleに戻す。最終報告は独立査読、出典、反例、適用限界、更新日を含む。

監査は全50本の構造・参照・主要結論の証拠鎖を確認し、重要主張は原資料まで遡る。監査結果は `audit/` に保存。重大指摘未解消の報告書を完成扱いしない。中断時は作業状態と再開手順を `control/checkpoint.md` に記録。機械監査は人間/独立モデルの実質審査の代用ではない。

## v1.1 追補：並列書込み・マージ・凍結の実装規約（独立監査 W0 の是正）
- **書込み権限**：`evidence/*.jsonl`、`shared/*.jsonl`、`registry/*.csv`、`control/*.csv|jsonl`、`audit/issues.csv` は統括のみが書く。ワーカーは `control/inbox/<task_id>/` 以外へ書かない（`git add/commit` も禁止）。統括は明示パスのみをステージし、`git add -A` を使わない。
- **ID名前空間**：`<種別>-<名前空間>-<連番>`。種別 S/R/C/M/H/V/X(転用)/K(反例)。名前空間は作業単位ごとに一意（例：`TEPCO-G`=TEPCO総合、`TEPCO-E`=TEPCO設備、`PWR-G`=電力クラスタ総合検証、`XG`=総合異業種横断、`CORE`=統括）。同一タスクの再実行は同じ名前空間で連番を振り直さず、新しいタスクID（例：`...-W1b`）と新名前空間を用いる。
- **インボックス**：`manifest.json`（task_id, namespace, extra_namespaces, company_id, layer, role, model_requested, completes_tasks, task_status_after_merge, outputs[{src,dest,replace}], read_shared, complete, blockers）を**最後に**書く。`complete:true` が無い受け箱はマージしない（クラッシュ・中断の識別）。
- **マージ**：`python3 tools/merge_inbox.py <task_id>`（`--dry-run` 可）。型・語彙・名前空間・参照整合を検査し、全件成功時のみ追記（all-or-nothing）。同一原典（正規化locator一致）は `duplicate_of` を付与し独立証拠として加算しない。各レコードに `provenance_task`・`merged_at` を付与。履歴は `control/merge_log.jsonl`。
- **凍結**：`independent_snapshot.md` はマージ時に `companies/<ID>/<layer>/independent_snapshot/snapshot_vN.md` へ複写し sha256 を `control/freeze_log.csv` に記録。`read_shared:false` 宣言が無ければ凍結しない。改変は `check.py` が検出。転用(X)は宛先の凍結前に記録できない。
- **仮説の版管理**：仮説は上書きしない。改訂は新ID＋`version`増分＋`supersedes`。旧版は `superseded`/`rejected` 等で残す（棄却仮説の保存）。報告書が旧版を引用していれば final 検査で失敗（stale 伝播）。
- **検証の独立性**：`validations.provenance_task` は仮説の作成タスクと異なること。`independent_reviewer` 必須。
- **語彙**：`tools/common.py` の VOCAB が正本（タスク状態、access_status、storage_permission、coverage、claim kind、relation、hypothesis/transfer/counterexample status、監査 severity/status）。
- **再開**：作業単位ごとにマージ→`check.py`→コミット。`control/checkpoint.md` に最終マージ task_id・コミット・未完了を記録。
