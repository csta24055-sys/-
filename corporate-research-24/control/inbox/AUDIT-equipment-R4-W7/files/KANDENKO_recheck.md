# 再検証記録｜KANDENKO｜equipment

- 対象：reports/equipment/23_KANDENKO.md（W7修正版、KANDENKO-equipment-W7FIX）、model.md、fixlog.md（新規台帳記録なし）
- 元の監査：audit/reviews/equipment_KANDENKO.md（AUDIT-equipment-B6-W7、major 1／minor 3）
- 再検証タスク：AUDIT-equipment-R4-W7（独立再検証者、opus/xhigh 指定）・2026-12-06。修正版・監査・修正のいずれも作成していない。
- 原典の再取得（2026-12-06）：J-STAGE WebAPI（service=3、affil=関電工、text=空調、pubyear 2010〜2021）を2026-12-06に再照会（totalResults=23、題名と発行年を確認）。索引の書誌メタデータであり、論文本文は読んでいない。数値の照合は台帳（C-PWR-E-010、C-CHUBU-E-011、C-KANDENKO-E-022、M-EIC-E-006）で行った。

## 判定（verdict）
**pass**

- major 1件（見出し）・minor 3件はすべて解消している。必須見出しは契約どおりに戻り、V-KANDENKO-ER-010 は『予備的に整合』に読み替えられ、返却反例3件（K-CHUBU-ER-001、K-EXEO-ER-001・002）が関電工への含意つきで記載された。変更箇所の抜き取り3点に新しい誤りはない。新規指摘なし。

## 指摘ごとの再検証
| issue | fixer status | recheck result | evidence/location checked |
|---|---|---|---|
| AUD-EQU-KANDENKO-01（major） | fixed | confirmed | 必須14見出しを config と機械照合：欠落なし・順序一致・空節なし。『## 事業価値・都市/施設との接続』に復元。 |
| AUD-EQU-KANDENKO-02（minor） | fixed | confirmed | V-KANDENKO-ER-010 行（319行）を『台帳上は supports。本稿の読みは予備的に整合（本検定は第113期有報）』とし、382・394・444・474行も整合。『取引構造は不変』の断定は残っていない。K-CHUBU-ER-001 の小節（343〜347行）の値（FY2024 8.4%、FY2025 12.5%、配電線90.8%・94.6%）は C-PWR-E-010・C-CHUBU-E-011・shared/counterexamples.jsonl と一致。 |
| AUD-EQU-KANDENKO-03（minor） | fixed | confirmed | K-EXEO-ER-001（348〜350行）と K-EXEO-ER-002（351〜353行）を関電工への含意つきで記載。『電気型』は407行で『業種区分ではなく関電工の系列の型』と限定、H-VAL-E-007（未検証）を引用。含意中の関電工Scope3 732,902t（C-KANDENKO-E-022）→758,800t（M-EIC-E-006、metric=ghg_scope3_total）で+3.5% を再計算で確認。 |
| AUD-EQU-KANDENKO-04（minor） | fixed | confirmed | §歴史的全期間 考察2（58行）を『2020年代』に修正し、2015〜2017年の東京電力施設の発表を明記、研修施設の自社性に留保。J-STAGE API（service=3、affil=関電工、text=空調、2010〜2021年）を2026-12-06に再照会：totalResults=23。2015『東京電力多摩支店における省エネルギー改修と空調運転の最適化』、2016『…技術開発センターの省エネルギーシステム（第17報）21年間の運用実績…』、2017『（第18報）22年間の運用実績…』、2020『大規模研修施設のZEB化改修に関する研究（第1報・第2報）』を確認。書誌・題名の範囲の所見である旨も維持。 |

## 変更箇所の抜き取り（新しい誤りの有無）
1. 研究の場の移行時期：J-STAGE 再照会で2015・2016・2017年の東京電力施設の題名、2020年の大規模研修施設（第1報・第2報）を確認
2. K-CHUBU-ER-001 の値（空調管 8.4%・12.5%、配電線 90.8%・94.6%）：C-PWR-E-010・C-CHUBU-E-011・counterexamples と一致
3. K-EXEO-ER-001 の含意中の関電工Scope3 732,902t→758,800t（+3.5%）：C-KANDENKO-E-022 と M-EIC-E-006（metric=ghg_scope3_total）で再計算一致

## 新規指摘
- なし

## 共通の確認
- 必須見出し：config/report_sections.json の equipment_individual 14見出しを機械照合し、欠落・改名・順序違い・空節はない。
- 引用IDの解決：修正版本文の全ID（S/C/M/R/V/H/K）を evidence/*.jsonl・shared/*.jsonl・修正者の新規 jsonl で解決し、未解決0件。
- 未確認の扱い：metadata_only／not_retrieved の資料を引く箇所は、いずれも『未確認』『発見用』と明記されており、内容を事実として述べていない。S-EXEO-G2-009/010 の引用はない。
- アクセス：遮断ホスト（meti.go.jp ほか）には触れていない。第三者の抽出サービス・キャッシュ・ミラーは使っていない。新規の出典は登録していない（査読記録の追加対象なし）。
