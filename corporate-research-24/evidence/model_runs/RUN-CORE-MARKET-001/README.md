# RUN-CORE-MARKET-001 長期株価（2000年〜）
- 目的：上場19社の長期市場評価の共通データ（株価・最大下落率・価格CAGR）。親会社文脈として東武鉄道(9001)を別ラベルで保持（東武不動産の株価代用ではない）。
- 実行：`python3 evidence/model_runs/RUN-CORE-MARKET-001/fetch_market.py`（リポジトリ直下）。取得日は summary.csv の retrieved_at。
- 出力：`annual_close.csv`（年次最終月の終値・調整後終値）、`summary.csv`、`unlisted.json`。原JSONは evidence/raw/market（コミット対象外）。
- 正本登録：sources S-CORE-001〜020、metrics M-CORE-001〜080（CORE-market-W0 でマージ）。
- 限界：二次集約データで取引所公式値と未照合。終値は分割調整済みだが配当は含まない（adjclose列は配当調整を含む場合あり）。2000年以前の長期株価は対象外。上場期間の途中開始（J-POWER 2004年上場等）に注意。株価は会社構造の結果指標であり、因果解釈には財務・外部環境の調整が必要。
