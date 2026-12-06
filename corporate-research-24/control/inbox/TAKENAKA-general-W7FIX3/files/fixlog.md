# 修正記録（最終監査）｜TAKENAKA｜general

- 修正タスク：TAKENAKA-general-W7FIX3（opus/high）、2026-12-06
- 対象：reports/general/19_TAKENAKA.md
- 根拠：audit/issues.csv AUD-FIN-GEN-K3-01、V-KRV3-G-002（XFER-general-K3-W7K、contradicts）、C-KRV3-G-004・005、shared/models/general_k_revalidation_3.md §4・§6。新しい資料・主張・仮説・検証記録は登録していない。改訂版H-TAKENAKA-GR-01の再検証は行っていない。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs | status |
|---|---|---|---|---|---|
| AUD-FIN-GEN-K3-01 | major | 反例K-TAKENAKA-GR-001を「改訂版で吸収済み（revalidated）」とし、発見者の判定（mixed）だけに依拠していた。独立再検証V-KRV3-G-002はH-GCN-G-014をcontradictsと判定し、改訂版H-TAKENAKA-GR-01にもFY2014（3.33%で50円）の履歴と「増益」の利益指標の未定義が残る。配当の局面記述にFY2014がなく、結論の「配当は同じ年度の利益に連動」にFY2009（連結純利益の増益年の減配）の例外がなかった | 仮説・検証・反例：反例の記述を書き換え（真の反例、独立判定contradicts、改訂版で吸収済みとはいえない）。H-GCN-G-014の検証の後にV-KRV3-G-002の結果（7年の60円未満、FY2014、FY2009の定義依存、第2項不成立）と改訂版への含意（履歴・増益の定義・予測3判定不能・V-VAL-G-041 inconclusive、確立していない）を追加。系譜表のH-TAKENAKA-G-02・H-TAKENAKA-GR-01の行を更新（旧版→後継の履歴を明記）。歴史・株価・財務：FY2014の50円を追加。知見と考察2：FY2008は50円に訂正、FY2014と段階的回復を追加。構造モデル：配当下限の段階的回復とθ表・検証状況に未解決の問題を注記。条件付き将来像1・3：改訂版が未検証で確立していないこと、FY2014の段階的回復を追記。結論4・5・6：全期間では成り立たないこと、FY2009の例外、FY2014、独立判定contradicts、改訂版の未解決問題を明記し、欠測をFY2007以前に訂正。出典：独立再検証の記録IDを追加 | V-KRV3-G-002、C-KRV3-G-004、C-KRV3-G-005、V-TAKENAKA-GR-005、V-VAL-G-041、K-TAKENAKA-GR-001、H-GCN-G-014、H-TAKENAKA-GR-01 | fixed |

## 付記
- 数値（経常利益率3.33%・5.35%等）はC-KRV3-G-004の連結経常利益と連結売上から再計算して一致を確認した（1.97・1.57・2.14・1.12・1.26・2.13・3.33・5.35%）。
- 反例台帳上のK-TAKENAKA-GR-001の状態は、本文では「反例台帳による」とし、状態語を本文で固定していない（統括が台帳と監査状況ブロックを更新する）。
- AUDIT-STATUS・SUCCESSOR-CHECKの各ブロックは変更していない。AUTO-SOURCESブロックは削除した（統括が再生成）。
