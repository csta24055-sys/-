# 証拠パック｜OBAYASHI｜general（正本台帳からの自動生成・引用は各レコードIDで行う）

## 法人同定

```json
{
 "status": "unverified",
 "legal_name": null,
 "legal_name_en": null,
 "corporate_number": null,
 "securities_code": null,
 "listed": null,
 "established": null,
 "headquarters": null,
 "boundaries": [],
 "consolidation_notes": null,
 "single_source_fields": null,
 "verification_issues": null,
 "source_ids": []
}
```

## 資料（1）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-015 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 1802.T (Obayashi Corporation) | https://query1.finance.yahoo.com/v8/finance/chart/1802.T?range=max&interval=1mo&events=div,split |

## 査読記録の範囲と限界（0）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|

## 主張（0）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|

## 数値（4）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-057 | share_price_first_available_monthly_close | 2000-01-31 | 312.0 | JPY | listed share (ticker 1802.T) | S-CORE-015@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-058 | share_price_latest_monthly_close | 2026-12-04 | 3459.0 | JPY | listed share (ticker 1802.T) | S-CORE-015@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-059 | share_price_max_drawdown_monthly | 2006-02-28→2009-10-31 | -0.6994 | ratio | listed share (ticker 1802.T) | S-CORE-015@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-060 | share_price_cagr_ex_dividend | 2000-01-31〜2026-12-04 | 0.0938 | ratio/yr | listed share (ticker 1802.T) | S-CORE-015@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |

## 仮説（全版・全状態 0）


## 検証（0）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|

## 転用（0）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|

## 反例（0）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
