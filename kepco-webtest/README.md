# 関西電力 Webテスト模擬（28卒・技術系建築）

日本語UIの軽量な模擬試験アプリ。外部CDN・フレームワークなし、`dist/index.html` 単一ファイルを
ブラウザ（file:// 可・スマホ可）で開くだけで動きます。仕様は `docs/exam_spec.json`（仮定を含む）。

## 使い方
- 模擬試験：本番想定（言語20問15分＋非言語20問25分）／代替（SPI Webテスティング相当・1問ごと制限）。
  問数・時間は設定画面で変更可、短縮版（半分）あり。時間切れで自動終了。
- 分野別練習：分野・難易度・問数を選択。即時解説あり。非言語は「毎回新しい数値で生成」か静的DB抽出を選択。
- 復習：誤答を記録し、正解すると外れる。成績画面でカテゴリ別正答率・弱点・推移を確認。
- 履歴は localStorage に保存（使えない場合はメモリ保存と表示）。JSONのコピー／ダウンロード、貼り付け／ファイルでのインポート、リセット可。確認はページ内ダイアログ（alert/confirm不使用）。制限付きiframe（Claudeアーティファクト）でも動作。
- 電卓は使用可と仮定（推定）。「電卓なし練習」の表示切替あり。

## ビルド・検証
```
node scripts/gen_db.js          # data/nonverbal.json を生成（program 200問）
python3 scripts/verify.py       # 独立解法で機械検証＋文言の機械検査（連続反復・undefined/NaN混入・空欄）＋各1000問ストレス。不合格はDBから除外、docs/verification_report.md 出力
python3 scripts/build.py        # dist/index.html を生成（data/verbal.json が無い/空でも可。作成後に再ビルド）
node scripts/smoke_test.js      # Playwrightでスモークテスト（375x812 / 1280x800）
```

## 構成
```
docs/    exam_spec.json（仕様）, format_decision.md, verification_report.md, audit_report.md, research_raw.md（REPORT.md は統合報告書）
data/    nonverbal.json（生成物）, verbal.json（手書き言語問題）
src/     generators.js（問題ジェネレータ・ブラウザ/Node両用）, app.js, style.css, index.template.html
scripts/ gen_db.js, stress.js, verify.py, build.py, smoke_test.js
dist/    index.html（単一ファイル成果物）
```
言語問題（handwritten）は別担当が `data/verbal.json` に作成。共通スキーマはリポジトリ内の仕様依頼に従う。
