# 修正記録｜SUMITOMO_CORP｜equipment

- 対象：reports/equipment/09_SUMITOMO_CORP.md（W5草稿）→ W7修正版
- 修正タスク：SUMITOMO_CORP-equipment-W7FIX（opus/high、2026-12-06）。報告書作成者・監査者とは別担当。
- 監査記録：audit/reviews/equipment_SUMITOMO_CORP.md（AUDIT-equipment-B1-W7、needs_fix）
- 還元反例（W6V→本報告）：なし。W6V判定（V-VAL-E-008〜010、H-VAL-E-004）と record_corrections（M-SUMITOMO_CORP-E-013→C-TRG-E-017、併記済み）を反映。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-EQU-SUMITOMO_CORP-01 | major | 2025年度のDC電力再分類を「冷却・空調電力」「建物設備の電力」と原文を超えて解釈し、H-XE-03の主命題「直接確認」、H-TRG-E-11の支持、結論「住友商事のデータで支持された」に使っていた | 最新年度・現況（固有変化）、熱環境（Scope2定義・電力変化の考察）、WLC（運用段階・考察）、事業価値（DC行）、責任主体（DC行）、知見3（全面書換え）、仮説・検証・反例（系譜表のH-XE-03・H-TRG-E-11行、V-SUMITOMO_CORP-ER-005・009の要旨に撤回注記、新節「W7修正での再評価」）、構造モデル（関係図・適用限界・共通モデルとの違い）、結論（検証結果・結論文・限界）、model.md（変数B、関係図、§3、§4検証表、§6） | S-SUMITOMO_CORP-E2-004（sumitomocorp.disclosure.site/ja/themes/18）を再取得し電力使用量注記を精読（R-SUMITOMO_CORP-EF-002）：対象は「データセンター利用者がエネルギー管理権原を有する機器（ハウジング／コロケーション）」で冷却・空調への言及なし、1,391,418MWhは一致。新規C-SUMITOMO_CORP-EF-001（事実）・C-SUMITOMO_CORP-EF-002（解釈）、再評価V-SUMITOMO_CORP-EF-001（H-XE-03、supports＝予測1のみの弱い支持、主命題は未確認）、V-SUMITOMO_CORP-EF-002（H-TRG-E-11、inconclusive） | fixed |
| AUD-EQU-SUMITOMO_CORP-02 | minor | 空気清浄度を索引検索のみで「未確認（非関連の可能性が高い）」とし、同節のグループBM会社による空気環境測定と矛盾 | 空調・換気・空気清浄度（観測事実の箇条を「グループに維持管理・測定としての間接接続あり、本体は未確認」に修正、否定側根拠の限界を明記、考察に浮遊粉じん等を追記）、主な限界、model.md §5 | 新規S-SUMITOMO_CORP-EF-001（e-Gov法令API、建築物衛生法施行令 第2条第1号イ：浮遊粉じんの量0.15mg/m3以下等、R-SUMITOMO_CORP-EF-001）、C-SUMITOMO_CORP-E2-007、新規C-SUMITOMO_CORP-EF-004 | fixed |
| AUD-EQU-SUMITOMO_CORP-03 | minor | 知見1「FY2001からFY2025まで『特記事項なし』が続いている」は4時点の観測を連続期間へ一般化 | 知見と考察（知見1を観測4時点に限定し、未読年度を明記）、出典・証拠ID・独立監査（主な限界の未読期間をFY2002〜FY2009・FY2011〜FY2022・FY2024に訂正） | C-SUMITOMO_CORP-E-010（FY2001・FY2010・FY2023）、C-SUMITOMO_CORP-E2-001（FY2025、S100YARD p.92は監査で再確認済み） | fixed |
| AUD-EQU-SUMITOMO_CORP-04 | minor | netXDCのPUE目標を「報道の要約抜粋のみで未確認」としていたが記事本文で確認可能 | 歴史的全期間（2014年）、空調・換気・空気清浄度（DC冷却）、事業価値（DC行）、責任主体（DC行）、出典（報道→業界誌、本文確認と限定を明記） | S-TRG-E-007（cloud.watch.impress.co.jp/docs/cdc/dcguide/1110965.html）を直接取得し本文「空調面では外気冷却を取り入れる…PUEは1.3を目標値としている」を確認（R-SUMITOMO_CORP-EF-003）、新規C-SUMITOMO_CORP-EF-003。目標値・SCSK担当者説明に基づく紹介記事・SCSK一次資料未取得の限定を保持 | fixed |

## 付随修正（W6V・共有記録の反映）
- 仮説の系譜表・未検証仮説の節・結論：H-SUMITOMO_CORP-ER-001〜003をW6V独立検証のinconclusive（V-VAL-E-008〜010、判定期日付き）に更新。H-SUMITOMO_CORP-ER-003（とH-TRG-E-10の並行改訂群）はW6Vの統合仮説H-VAL-E-004（v3、未検証）に統合されたことを記載。
- H-XE-03に対する有効な反例K-OBAYASHI-ER-001（ALL-equipment-W7へ還元済み）を系譜表と再評価節に注記。
- 状態行を差し替え、AUTO-SOURCES ブロックを削除（統括が再生成）。必須見出し14件は名称・順序を維持。
