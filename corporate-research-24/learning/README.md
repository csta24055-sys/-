# 24社・50研究報告書　完全理解教材

研究報告書 50 本（固定コミット 3ec7222）を教材にしたもの。

- 対象：24 社 × 2 層（一般層＝総合企業構造、設備層＝建築設備・環境工学）と、各層の 24 社統合報告書。
- 新しい研究は含まない。
- 教材のどの文も、〔単位ID〕から原本の行まで逆にたどれる。
- 原本（reports/・evidence/・shared/・audit/）は変更していない。確認は `python3 -B learning/code/manifest.py --check` で行う。

## 読む順序

1. まず `02_learning_design/研究理解資料.md`（成果物⑤）で、研究の進め方と証拠・仮説の読み方を知る。
2. 各社の教材（成果物①）を読む。どの章も 18 節で構成し、節の水準は次のとおり。
   - 1〜6 節：初級
   - 7〜13 節：中級
   - 14〜16 節：上級
3. 章末の確認問題と、問題集（成果物④）を教材だけで解く。そのあとで解答集を見る。解答集は別の文書である。
4. 統合の章と 24 社横断問題で、企業の間の共通構造と固有構造を確かめる。
5. 見直しには要点シート（成果物②）と、構造・導出・企業間接続資料（成果物③）を使う。

## 成果物と配置

| 成果物 | 原稿（Markdown） | 出力（13_exports：md・pdf・docx・html） |
|---|---|---|
| ① 完全理解教材（24 社＋統合、層別） | 03_general・04_equipment・05_integrated_general・06_integrated_equipment | 企業別（`<層>/<ID>_<会社>/<ID>_教材`）、層別の合本 |
| ② 重要事項・原理シート／暗記カード | 09_flashcards/sheets（層別）・09_flashcards/<ID>.tsv | 層別 |
| ③ 構造・導出・企業間接続資料 | 10_figures | 全体 |
| ④ 問題集・模擬試験・解答集（別文書） | 07_questions（問題）・08_answers（解答）・mock | 企業別・層別 |
| ⑤ 研究理解資料 | 02_learning_design/研究理解資料.md | 全体 |
| ⑥ 網羅・問題対応監査表 | 11_coverage（機械可読）・12_audit | 全体 |

HTML の索引は `13_exports/html/index.html` にある（スマートフォン向け）。

## 設計と管理

| 場所 | 内容 |
|---|---|
| `00_management/plan.md` | 工程・モデル・指標の定義、既存コード調査（lastdance のツリー A5・分類・役割） |
| `00_management/reuse_ledger.csv` | 再利用したコードの役割 ID・元ファイル・移植先・変更・理由 |
| `00_management/workflow_runs.csv` | エージェント工程の実行記録 |
| `01_original_manifest/` | 原本 1,025 ファイルの SHA-256・blob |
| `02_learning_design/units.jsonl` | 50 本の完全分解。10,283 単位で、各単位に位置・本文・種類・引用 ID・証拠の強さ・仮説の現状を持つ |
| `02_learning_design/importance/<ID>.tsv` | 重要度 S/A/B/C と理由・水準・教材の節・扱い。重要度は証拠の強さとは別の列 |
| `02_learning_design/hypotheses_inventory.csv` | 全 473 仮説の版・状態・後継・検証・反例 |
| `02_learning_design/執筆規約.md` | 教材・問題・解答の規約 |
| `11_coverage/correspondence.csv` | 原本 → 論点 → 節 → 問題 → 解答 → 検証（1 行 1 単位） |
| `11_coverage/diff_table.csv` | 教材本文で引用していない単位と、その理由・誤解の恐れ |
| `11_coverage/coverage_summary.json` | 網羅率・対応率・問題確認率（別々の指標） |
| `11_coverage/learning_data/` | lessons・questions・evidence map・prioritization・curriculum |
| `12_audit/rounds/` | 独立の解き手の解答（solve）と照合の判定（judge） |
| `12_audit/fixes/` | 指摘と修正の記録 |

## 再生成

```
python3 -B learning/code/manifest.py --check   # 原本の不変の確認
python3 -B learning/code/decompose.py          # 完全分解・仮説目録
python3 -B learning/code/packets.py            # 執筆者・照合者に渡す分解済み原本
python3 -B learning/code/validate.py --all     # 教材・重要度表・問題・解答の機械検査
python3 -B learning/code/questions_io.py       # 問題集・解答集の Markdown
python3 -B learning/code/connections.py        # ③
python3 -B learning/code/sheets.py             # ②・模擬試験
python3 -B learning/code/coverage.py           # 網羅・対応表
python3 -B learning/code/export.py --at=<UTC> --reviewer=<確認者>   # 学習設計台帳・学習データ
python3 -B learning/code/make_audit.py         # ⑥
python3 -B learning/code/build.py --layers --global   # Markdown・PDF・Word・HTML と品質検査
```

教材本文・問題・解答はエージェントが書き、検査・照合を経て保存したものである。手順は `code/workflows/` と `00_management/plan.md` にある。
