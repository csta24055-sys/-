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
