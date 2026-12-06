# 証拠パック｜TOBU_REAL_ESTATE｜equipment（正本台帳からの自動生成・引用は各レコードIDで行う）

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
| S-CORE-020 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 9001.T (Tobu Railway Co., Ltd.) | https://query1.finance.yahoo.com/v8/finance/chart/9001.T?range=max&interval=1mo&events=div,split |

## 査読記録の範囲と限界（0）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|

## 主張（0）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|

## 数値（4）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-077 | share_price_first_available_monthly_close_PARENT_TOBU_RAILWAY | 2000-01-31 | 1520.0 | JPY | listed share (ticker 9001.T) | S-CORE-020@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。親会社株価＝文脈のみ。 |
| M-CORE-078 | share_price_latest_monthly_close_PARENT_TOBU_RAILWAY | 2026-12-04 | 2840.5 | JPY | listed share (ticker 9001.T) | S-CORE-020@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。親会社株価＝文脈のみ。 |
| M-CORE-079 | share_price_max_drawdown_monthly_PARENT_TOBU_RAILWAY | 2006-02-28→2011-04-30 | -0.5024 | ratio | listed share (ticker 9001.T) | S-CORE-020@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。親会社株価＝文脈のみ。 |
| M-CORE-080 | share_price_cagr_ex_dividend_PARENT_TOBU_RAILWAY | 2000-01-31〜2026-12-04 | 0.0236 | ratio/yr | listed share (ticker 9001.T) | S-CORE-020@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。親会社株価＝文脈のみ。 |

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
