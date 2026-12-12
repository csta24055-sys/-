# 検証レポート（scripts/verify.py）

ジェネレータとは独立の解法（fractions・全数列挙・総当たり）で params から正解を再計算し、answer_value と正解選択肢を照合。

| カテゴリ | 目標 | 生成 | 検証OK | 不合格 | stress生成 | stress不合格 |
|---|---|---|---|---|---|---|
| arithmetic | 15 | 15 | 15 | 0 | 1000 | 0 |
| ratio_percentage | 25 | 25 | 25 | 0 | 1000 | 0 |
| speed_distance_time | 20 | 20 | 20 | 0 | 1000 | 0 |
| profit_loss | 20 | 20 | 20 | 0 | 1000 | 0 |
| probability | 20 | 20 | 20 | 0 | 1000 | 0 |
| combinations | 20 | 20 | 20 | 0 | 1000 | 0 |
| inference | 20 | 20 | 20 | 0 | 1000 | 0 |
| table_graph | 25 | 25 | 25 | 0 | 1000 | 0 |
| sets | 15 | 15 | 15 | 0 | 1000 | 0 |
| work_rate | 10 | 10 | 10 | 0 | 1000 | 0 |
| concentration | 10 | 10 | 10 | 0 | 1000 | 0 |
| 合計 | 200 | 200 | 200 | 0 | 11000 | 0 |

## 言語（handwritten・構造検査のみ）
| カテゴリ | 問題数 | 不合格 |
|---|---|---|
| fill_blank | 10 | 0 |
| reading_comprehension | 30 | 0 |
| sentence_order | 15 | 0 |
| word_meaning | 25 | 0 |
| word_relation | 20 | 0 |

## 検査項目と除外理由
検査：選択肢重複なし／正解ちょうど1つ／answer範囲／必須フィールド／カテゴリID／ID重複／問題文重複(DBのみ)／paramsと本文の数値整合。
静的DB：200問を検査し、不合格0問を除外（残り200問）。除外理由：なし。
stress（各カテゴリ1000問、問題文の重複検査は除外）：不合格なし。

## 備考
- 目標数に満たないカテゴリがある場合は、不合格除外またはパターン空間の不足による（ジェネレータを修正して再生成）。
- 手順：node scripts/gen_db.js → python3 scripts/verify.py（stressを含む）。
