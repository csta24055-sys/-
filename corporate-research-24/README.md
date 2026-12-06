# 24社・二層企業構造研究基盤
**状態：研究開始前。実証データ・企業結論は未収集。**

第一層は企業を制約なく研究し、第二層は建築設備・環境工学を起点として独立再調査する。個別24×2、横断統合2＝正式50報告書。調査範囲と証拠の評価は別であり、結論を先に決めない。

## Claudeの開始手順
1. `CLAUDE.md`、`RUNBOOK.md`、`docs/`を読む。`config/companies.json` と `registry/tasks.csv` を確認する。
2. `python3 tools/check.py --mode scaffold` と `python3 -m unittest discover -s tests` を実行する。
3. 法人同定、利用可能な検索・モデル・並列数・残量の確認、予算配分、計画を `control/` に保存する。
4. 収集→独立査読→事実→考察→仮説→反証→モデル→報告。`registry/tasks.csv` を更新し、作業単位でコミットする。
5. `python3 tools/check.py --mode final` は未完成なら失敗する。機械監査だけで研究品質を保証しない。

## 基準パス
- `companies/<ID>/identity.json`：法人同定、時期別境界
- `companies/<ID>/general/` と `equipment/`：分野別調査・知見・仮説・検証・独立考察
- `evidence/`：共通出典索引・参照・主張・仮説・検証・定量データの正本
- `shared/`：知見の相互転用、業界比較、反例、共通構造、依存関係
- `reports/general/` と `reports/equipment/`：正式50本のひな型
- `audit/`：独立監査、指摘、修正、限界
- `registry/`：作業・報告書の状態管理
- `templates/`：記録形式・報告書構成

対象法人は暫定名称。特に東武不動産は正式法人・事業主体を確認し、親会社を無断で代用しない。空調サブコン3社は高砂熱学工業、新菱冷熱工業、三機工業を正式対象とし、大気社・ダイダン等は必要に応じて比較資料のみ。対象変更は変更履歴を残す。
