# 修正記録（最終監査）｜TAKENAKA｜general

- 修正タスク：TAKENAKA-general-W7FIX3（opus/high）、2026-12-06
- 対象：reports/general/19_TAKENAKA.md
- 根拠：audit/issues.csv AUD-FIN-GEN-K3-01、V-KRV3-G-002（XFER-general-K3-W7K、contradicts）、C-KRV3-G-004・005、shared/models/general_k_revalidation_3.md §4・§6。新しい資料・主張・仮説・検証記録は登録していない。改訂版H-TAKENAKA-GR-01の再検証は行っていない。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs | status |
|---|---|---|---|---|---|
| AUD-FIN-GEN-K3-01 | major | 反例K-TAKENAKA-GR-001を「改訂版で吸収済み（revalidated）」とし、発見者の判定（mixed）だけに依拠していた。独立再検証V-KRV3-G-002はH-GCN-G-014をcontradictsと判定し、改訂版H-TAKENAKA-GR-01にもFY2014（3.33%で50円）の履歴と「増益」の利益指標の未定義が残る。配当の局面記述にFY2014がなく、結論の「配当は同じ年度の利益に連動」にFY2009（連結純利益の増益年の減配）の例外がなかった | 仮説・検証・反例：反例の記述を書き換え（真の反例、独立判定contradicts、改訂版で吸収済みとはいえない）。H-GCN-G-014の検証の後にV-KRV3-G-002の結果（7年の60円未満、FY2014、FY2009の定義依存、第2項不成立）と改訂版への含意（履歴・増益の定義・予測3判定不能・V-VAL-G-041 inconclusive、確立していない）を追加。系譜表のH-TAKENAKA-G-02・H-TAKENAKA-GR-01の行を更新（旧版→後継の履歴を明記）。歴史・株価・財務：FY2014の50円を追加。知見と考察2：FY2008は50円に訂正、FY2014と段階的回復を追加。構造モデル：配当下限の段階的回復とθ表・検証状況に未解決の問題を注記。条件付き将来像1・3：改訂版が未検証で確立していないこと、FY2014の段階的回復を追記。結論4・5・6：全期間では成り立たないこと、FY2009の例外、FY2014、独立判定contradicts、改訂版の未解決問題を明記し、欠測をFY2007以前に訂正。出典：独立再検証の記録IDを追加 | V-KRV3-G-002、C-KRV3-G-004、C-KRV3-G-005、V-TAKENAKA-GR-005、V-VAL-G-041、K-TAKENAKA-GR-001、H-GCN-G-014、H-TAKENAKA-GR-01 | fixed |
| AUD-GEN-TAKENAKA-05 | minor | 知見2が「FY2008〜2013には配当が40円台に下がり」とし、FY2008の50円と不整合だった | 知見と考察2：「50円（FY2008）・40円（FY2009〜2013）」に訂正（AUD-FIN-GEN-K3-01の修正と同時） | C-TAKENAKA-G-019、C-KRV3-G-004 | fixed |
| AUD-GEN-TAKENAKA-01 | minor | 2007年事案を「確認済み事案」と書き、他節の「二次報道に依存・一次未確認」と不整合だった | 仮説・検証・反例（H-GCN-G-012の検証）：「二次報道で確認、一次資料は未確認」に統一 | V-TAKENAKA-GR-007 | fixed |
| AUD-GEN-TAKENAKA-03 | minor | 中堅層の推論で、2008〜2012年入社世代の年齢（2025年に30代半ば〜40歳前後）の向きが合っていなかった | 若手・中堅・ベテラン・人事・雇用（中堅）：世代の年齢を明記し、縮小期の採用抑制だけでは説明しにくいこと、40代減少・30代増加の別の読みを推測として併記 | （本文の年齢構成の記述。新規IDなし） | fixed |
| AUD-GEN-TAKENAKA-04 | minor | 知見7が「創業家以外で初めて」の社長交代を、一次未確認の限定なしに区切りとして使っていた | 知見と考察7：根拠がWikipediaのみで一次未確認であることを明記。FY2018有報（S-TAKENAKA-G2-005）の役員略歴による確認は本修正では行っていない | C-TAKENAKA-G-009、C-TAKENAKA-G-010 | partial |
| AUD-GEN-TAKENAKA-02 | minor | 131億円の一時要因が連結の経常利益率と5社比較で未調整 | 変更なし（5社の比較値の再計算が必要で局所的でないため） | — | wontfix（本修正の範囲外） |

## 付記
- 数値（経常利益率3.33%・5.35%等）はC-KRV3-G-004の連結経常利益と連結売上から再計算して一致を確認した（1.97・1.57・2.14・1.12・1.26・2.13・3.33・5.35%）。
- 反例台帳上のK-TAKENAKA-GR-001の状態は、本文では「反例台帳による」とし、状態語を本文で固定していない（統括が台帳と監査状況ブロックを更新する）。
- AUDIT-STATUS・SUCCESSOR-CHECKの各ブロックは変更していない。AUTO-SOURCESブロックは削除した（統括が再生成）。
