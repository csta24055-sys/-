# 変更履歴
## 1.0
24社・二層・50本の初期構造を生成。企業の事実・研究結論は未入力。
## 1.1（2026-12-06）W0 独立監査に基づく基盤修正
- 理由：独立監査（2体）で critical 4・major 21・minor 9 の欠陥を検出（`audit/scaffold_review.md`、`audit/issues.csv` W0-*）。
- タスクグラフ：凍結→仮説→クラスタ転用→異業種横断→検証→モデル→報告→監査→統合の工程タスク213件を追加（554→767）。既存タスクは削除せず、報告タスクに依存を追加。`config/clusters.json` 新設。
- ツール：`tools/common.py`（語彙・型・ID規則の単一定義）、`tools/merge_inbox.py`（受け箱→正本の all-or-nothing マージ、重複原典 duplicate_of、凍結sha256、出所付与）、`tools/check.py` 拡張（型安全、語彙、参照、凍結改変、転用の凍結前記録拒否、検証の独立性、報告書ID解決、必須見出し、自己査読、identity完全性、未マージ受け箱、秘密情報検出）。
- 台帳：`shared/counterexamples.jsonl`（K-ID）新設、sources.storage_permission と hypotheses.registered_at を必須化、任意項目を定義。`control/freeze_log.csv`、`control/merge_log.jsonl` 新設。reports.csv に author 列。
- 規約：docs/01・docs/04 に v1.1 追補（書込み権限、ID名前空間、受け箱manifest、凍結、版管理、個人情報最小化、プロンプト注入、原本非コミット）。CLAUDE.md に2行追加。`config/report_sections.json` に必須見出し。
- テスト：`tests/test_tools.py` 6件追加（計12件）。
- データ：RUN-CORE-MARKET-001（上場19社＋親会社文脈1社の2000年以降月次株価の派生指標）を CORE 名前空間で登録。

## 1.2（2026-12-06）実行中の統括ツール修正
- `tools/check.py`：final 検査の「旧版仮説の引用」判定を、後継版（supersedes 先）を同じ報告書で併記していない場合に限定（棄却・改訂の経緯を正直に記述する報告書を誤って不合格にしないため）。未査読の受理資料を警告。
- `tools/common.py` `layer_of_id`、`tools/build_data_pack.py`・`tools/build_company_pack.py`：層の判定を ID 規則で行い他層の記録を除外（層独立性）。
- `tools/reconcile_identity.py`：注記付き名称・番号の正規化、単一資料項目と補充候補（W1B）の取込み。
- `tools/usage_proxy.py`：サブエージェント記録からの代理指標集計（`control/usage_proxy.csv`）。
- `tests/test_tools.py`：研究進行（台帳・凍結・同定・報告書）に依存しないよう一時複製をひな型状態へ戻す。

## 1.3（2026-12-06）W7 の監査・修正・最終化のための統括ツールと規則
- 新設ツール（統括専用）：
  - `tools/append_audit_status.py`：報告末尾の「独立監査の状況」ブロックと 2 行目の状態行を監査台帳から生成する。
  - `tools/audit_summary.py`：層ごとの個別監査の集計を作る。
  - `tools/apply_issue_updates.py`：修正の fixes.json と再検証の rechecks.json を issues.csv に反映する。
  - `tools/render_record_corrections.py`：`control/record_corrections.json` から `shared/record_corrections.md` を作る。
  - `tools/insert_successor_check.py`：後継版確認（W7S）の記録を報告の仮説節の末尾に挿入する。
  - `tools/successor_summary.py`：W7S の集約 `shared/models/<layer>_successor_check.md` を作る。
  - `tools/finalize_tasks.py`：根拠を確認できた行だけ done に進める（plan §5i）。
  - `tools/update_report_registry.py`：報告の登録簿（著者＝最終執筆タスク、evidence_ids、査読者・done）を同期する。反例（K）は、発見元以外による V 記録がマージされると revalidated に進める。発見タスク自身の V と、統合タスク（ALL-<layer>-W7）の反例に対する同じ系統（ALL-<layer>-W7FIX*）の V は数えない（plan §5g・§5i）。
- `tools/append_source_table.py`、`tools/build_company_pack.py`、`tools/reconcile_identity.py`：W5〜W7 の運用に合わせて修正した。
- 台帳：
  - `control/record_corrections.json`：誤りのある記録と訂正記録の対応。
  - `control/redaction_log.jsonl`：非役員の個人名を削除した記録。
  - `control/ledger_metadata_log.jsonl`：duplicate_of・access_status のメタデータ修正。
  - `control/k_revalidation_targets.json` を新設した。
- 規則：plan §5f（修正範囲と minor の開示）、§5g（反例の自己再検証の是正）、§5h（統合の修正と後継版確認）、§5i（最終化）を追加した。
- `tools/check.py`：改訂済み（superseded）仮説の引用検査を、本文（`<!-- AUTO-SOURCES-START -->` より前）に限った。自動の出典表は、反例・検証記録が引用する ID をそのまま転記するためである。後継版を併記していない本文の引用は、従来どおりエラーとする。
- `tools/append_audit_status.py`：
  - 監査記録の判定は、記録自身の「判定」見出し、または「判定：」「verdict:」で始まる行から読むことにした。従来は最初に現れた「判定」の語の後ろを読んでいたため、元の監査の判定を引いて誤ることがあった。
  - 反例の独立再検証の一覧からは、発見元の系統の V 記録を除いた。訂正済みの V 記録には印を付ける。
- `control/workflows/`：W7 の実行スクリプトを保存した（w7_successor.js、w7_fix_succ.js、w7k2_revalidate.js、w7k3_revalidate.js、w7_final_audit.js、succ_pairs.py）。
- 最終監査を受けた変更（2026-12-06）：
  - `tools/check.py`：revalidated/resolved の反例には、発見タスク以外で、統合の同一系統でもない V 記録が要る（AUD-FIN-GEN-01）。
  - `tools/finalize_tasks.py`：
    - 第 3 回の再検証（recheck3）を査読者として読む。
    - coordinator 所有の未解決 critical/major の target に挙がる報告は、done にしない。AUDIT-final も同様（AUD-FIN-ALL-05）。
    - AUDIT-final の artifact を audit/reviews/final_audit.md に改めた（AUD-FIN-ALL-06）。
  - `tools/append_audit_status.py`・`tools/audit_summary.py`：最終監査（final_<layer>.md）と、その指摘への修正（fixlog3／recheck3）を表示する。状態行は修正の各回から一般的に組み立てる。
  - `docs/02_hypotheses.md`：v1.3 追補として is_out_of_sample の定義を加えた（AUD-FIN-EQU-09）。
- 最終状態：報告 50 本とタスク 767 件が done。`tools/check.py --mode final` は errors 0。未解決の minor 67 件は各報告に開示した。
