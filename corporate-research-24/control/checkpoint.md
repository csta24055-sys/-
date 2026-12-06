# チェックポイント（最終）
更新：2026-12-06T21:45Z（UTC）

## 状態
W0〜W7 を完了した。
- 正式報告書 50 本（第一層 24＋統合 1、設備層 24＋統合 1）は、すべて done。
- タスク 767 件は、すべて done。各行の notes に根拠を記した（`tools/finalize_tasks.py`）。
- `tools/check.py --mode final` の結果は errors 0・warnings 0。

## 監査の経過（要約。詳細は audit/reviews/ と audit/issues.csv）
- **個別 48 本・統合 2 本**：独立監査を行い、critical/major は修正したうえで、別担当が再検証した（W7・W7FIX）。
- **後継版確認**：W7S を行い、結論に影響のあった対は修正して再検証した（W7FIX2）。
- **反例**：独立再検証は W7K・W7K2・W7K3 で行った。196 件すべてが、発見元以外の V 記録で revalidated。status は処理の段階を表し、真偽は表さない。
- **最終独立監査**：
  - 層別の判定は、FINAL-general-W7 が needs_fix、FINAL-equipment-W7 が pass_with_minor。
  - AUDIT-final の判定は needs_fix で、根拠は未解決の major 2 件だった。
  - その後、修正を W7FIX3 で行い、再検証（AUDIT-<layer>-RSF-W7）で全件 confirmed になった。
  - 最終監査そのものは再実施していない（audit/reviews/final_audit.md 末尾の統括による事後記録）。
- **指摘の状態**：
  - critical 4 件と major 88 件は、すべて resolved。
  - minor は resolved 187、open 67、fixed 7（修正済みで再検証なし）、wontfix 1。open は各報告の「独立監査の状況」に開示した。

## 正本の件数（tools/stats.py、2026-12-06T21:45Z）
| 記録 | 件数・内訳 |
|---|---|
| 資料 | 1,434 件（異なる原典 1,236）。full 496・partial 791・not_retrieved 60・metadata_only 87 |
| 査読 | 1,628 件（full 400） |
| 主張 | 3,993 件（第一層 2,165・設備 1,828） |
| 指標 | 7,070 件 |
| 仮説 | 473 件（registered 282・candidate 171・rejected 13・untestable 7。改訂で置き換えられた旧版 203） |
| 検証 | 945 件（mixed 365・contradicts 199・inconclusive 194・supports 187。is_out_of_sample=true 777。二値で、混在標本を区別しない） |
| 転用 | 267 件 |
| 反例 | 196 件（revalidated） |
| モデル実行 | 105 件 |

## 資源
- 週次の利用枠の割合は観測できない。
- 代理指標（control/resource_log.csv、control/usage_proxy.csv）の累計は 304.3M（cost_weighted）。ワークフローのサブエージェント 234 体の分で、統括自身の分を含まない。plan §5i の見込み 305〜315M の範囲内。

## 残る未完了・限界（記録に基づく）
- **統合の仮説の検証**：H-ALL-G-01〜06 は独立の検証がない。H-ALL-E-* は、現行 8 件のうち 6 件が未検証。
- **予測窓**：予測窓が 2026〜2028 年に到来する仮説は、判定できていない（W6V の inconclusive）。
- **個別の改訂版**：H-TAKENAKA-GR-01（総合）には定義上の問題が残る（V-KRV3-G-002）。
- **未決の反例候補**：H-ALL-EF-05 の候補（JFS、McClure）は判定していない。H-ALL-EF-03 の代理指標と閾値は未固定。
- **未取得の資料**：not_retrieved 60・metadata_only 87 の資料に依る記述は、未確認として限定してある。
- **アクセス拒否のホスト**：tepco.co.jp、kepco.co.jp、chuden.co.jp、takasago.co.jp、jftc.go.jp、meti.go.jp は直接取得できなかった。迂回はしていない。
- **会社同定**：一部の会社で、法人番号などの項目が未取得のまま null である（companies/<CID>/identity.json。欠測はゼロとして扱っていない）。
- **git 履歴**：非役員の個人名を報告から除去した記録は control/redaction_log.jsonl にある。過去のコミット履歴には残っている（履歴の書き換えはしていない）。

## 再開する場合
- 追加の検証は、予測窓の到来（2026〜2028 年の有報・統合報告）に合わせて、W6V と同じ手順（`control/workflows/w6_validate.js`）で行う。
- 新しい記録は受け箱（`control/inbox/<task_id>/`）を経てマージする（`tools/merge_inbox.py`）。そのあと `tools/update_report_registry.py` と `tools/check.py --mode final` を実行する。
