# 再検証記録｜SUMITOMO_CORP｜equipment

- 対象：reports/equipment/09_SUMITOMO_CORP.md（W7修正版、SUMITOMO_CORP-equipment-W7FIX）、model.md（ある場合）、fixlog.md・fixes.json、新規記録 S-SUMITOMO_CORP-EF-001、C-SUMITOMO_CORP-EF-001〜004、V-SUMITOMO_CORP-EF-001〜002、R-SUMITOMO_CORP-EF-001〜003
- 元の監査：audit/reviews/equipment_SUMITOMO_CORP.md（AUDIT-equipment-B1-W7、major 1／minor 3）
- 再検証タスク：AUDIT-equipment-R1-W7（独立再検証者、opus/xhigh 指定）・2026-12-06。報告・監査・修正のいずれも作成していない。報告と台帳は編集していない。
- 原典の再取得（2026-12-06）：sumitomocorp.disclosure.site/ja/themes/18（S-SUMITOMO_CORP-E2-004）をHTMLで再取得し、電力使用量の表と2025年度減少要因の注記をテキスト抽出で確認。

## 判定（verdict）
**pass**

- major 1件・minor 3件はすべて解消している。DC電力の再分類は原文どおり「利用者が管理権原を持つ機器」に限定され、H-XE-03 は予測1のみの弱い支持、H-TRG-E-11 は inconclusive に改められ、知見・構造モデル・結論まで一貫している。新規資料（e-Gov法令）にはレビュー記録がある。新たな誤りは見つからなかった。

## 指摘ごとの再検証
| issue | fixer status | recheck result | evidence/location checked |
|---|---|---|---|
| AUD-EQU-SUMITOMO_CORP-01（major） | fixed | confirmed | sumitomocorp.disclosure.site/ja/themes/18（S-SUMITOMO_CORP-E2-004）を再取得：注記『データセンター利用者がエネルギー管理権原を有する機器（ハウジング／コロケーション）に係る電力使用量を、当社グループの集計対象外…Scope 3カテゴリー13として新たに計上』、旧算定1,391,418MWh、電力1,444,035→1,297,936MWhを確認、冷却・空調の語なし。修正版の固有変化（45行）・熱環境（67・95行）・WLC（107行）・知見3（194行、見出し『建物設備への適用は未確認』）・仮説系譜（241行）・再評価（258・268行、V-SUMITOMO_CORP-EF-001 supports＝予測1のみ・V-SUMITOMO_CORP-EF-002 inconclusive）・構造モデル（332行）・結論（354行）が原文どおりに限定。『冷却・空調電力』『建物設備の電力の一部』『直接確認（撤回注記以外）』は本文・model.mdに残っていない（grep）。 |
| AUD-EQU-SUMITOMO_CORP-02（minor） | fixed | confirmed | §空調・換気・空気清浄度（78・81行）が『グループに維持管理・測定としての間接接続がある、本体は未確認』に修正され、否定側根拠（索引検索のみ）の限界を明記。新規S-SUMITOMO_CORP-EF-001（e-Gov法令API、access full）にR-SUMITOMO_CORP-EF-001（第2条第1号イ、浮遊粉じん0.15mg/m3以下等）があり、レビュー規則を満たす。 |
| AUD-EQU-SUMITOMO_CORP-03（minor） | fixed | confirmed | 知見1（192行）が『観測した4時点（FY2001・FY2010・FY2023・FY2025）のいずれも特記事項なし、FY2002〜FY2009・FY2011〜FY2022・FY2024は未読で連続性は未確認』に限定され、限界（378行）も同じ未読期間に訂正。『FY2001からFY2025まで…続いている』は残っていない（grep）。 |
| AUD-EQU-SUMITOMO_CORP-04（minor） | fixed | confirmed | §歴史2014年（30行）・DC冷却（77行）・事業価値DC行（138行）・責任主体（170行）・出典（368行）が『業界誌記事本文で確認、目標値で実績ではない、SCSK一次資料未取得』に更新。R-SUMITOMO_CORP-EF-003（記事本文の直接取得）あり、元監査の再取得結果と一致。『要約抜粋のみで未確認』は残っていない（grep）。 |

## 変更箇所の抜き取り（新しい誤りの有無）
1. 旧算定1,391,418MWh、電力1,444,035→1,297,936MWh（−10.1%）、再分類分93,482MWh（themes/18 再取得値から再計算、一致）
2. 知見3の見出し「電力の計上先は算定規則で移る（建物設備への適用は未確認）」と結論（354行）が原文の範囲内であることを確認
3. PUE1.3（目標値）を業界誌記事本文で確認済みとする記述（30・77・368行）が R-SUMITOMO_CORP-EF-003 と元監査の再取得結果に一致し、目標値・一次資料未取得の限定を保持

## 新規指摘
- なし

## 共通の確認
- 必須見出し：config/report_sections.json の equipment_individual 14見出しと修正版の ## 見出しを機械照合し、欠落・改名・順序の乱れ・空節がないことを確認した。
- 未確認事項の扱い：修正で触れた箇所（原因・経緯・帰属が開示されない項目）は「未確認」「未検定」「推定」と明記され、metadata_only・索引検索のみを根拠とする内容を事実として述べている箇所は、抜き取りの範囲では見つからなかった。
- 新規資料：本再検証では資料を新規登録していない。修正タスクが登録した新規資料（access full/partial）はレビュー記録を持つ。
- 補足：熱環境95行の「効率改善ではなく、管理権原の規則による再分類が主因」は、旧算定ベースでも−3.6%の減少が残るため「ではなく」はやや強いが、W5草稿からの記述で「主因」の判断自体は数値（再分類分は減少の約64%）と整合するため、新規指摘にはしない。
