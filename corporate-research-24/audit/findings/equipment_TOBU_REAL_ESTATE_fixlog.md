# 修正記録｜TOBU_REAL_ESTATE｜equipment

- 対象：reports/equipment/12_TOBU_REAL_ESTATE.md（W5草稿）→ W7修正版
- 修正：TOBU_REAL_ESTATE-equipment-W7FIX（opus/high）・2026-12-06。名前空間 TOBU_REAL_ESTATE-EF
- 監査記録：audit/reviews/equipment_TOBU_REAL_ESTATE.md（AUDIT-equipment-B3-W7、needs_fix：critical 0／major 1／minor 4）
- 再取得した原典：東武鉄道 有価証券報告書第206期（S-TOBU_REAL_ESTATE-E2-002、自社掲載PDF、143頁、pdftotext -layout）p.6・p.36、東京都環境局 東京スカイツリー地域熱供給施設 事例PDF（S-TOBU_REAL_ESTATE-E2-006、1頁）全体

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-EQU-TOBU_REAL_ESTATE-01 | major | 必須見出し「事業価値・都市/施設との接続」が「への接続」に改名されていた | 見出し文字列を契約どおり「## 事業価値・都市/施設との接続」に修正（本文は維持）。14見出しの順序を確認 | config/report_sections.json equipment_individual | fixed |
| AUD-EQU-TOBU_REAL_ESTATE-02 | minor | 保有容量Kを自社保有簿価だけで表し「通過者」と特徴づけ、同じ表の賃借土地［41,768m²］・賃借建物（四街道Ｍ２プラザ年200百万円）と「不動産賃貸業」区分を扱っていなかった | 最新年度・現況（賃借して運営する資産）、WLC（時間スケールの但し書き）、事業価値（資本配分の賃借・運営資産、価値連鎖の運営経路、抵抗の但し書き）、知見6、構造モデル（変数K_l追加・関係図・主要関係・M5「通過者」を回転経路に限定・適用範囲）、結論・未確認事項。model.mdも同様に改訂 | C-TOBU_REAL_ESTATE-EF-001（fact）、C-TOBU_REAL_ESTATE-EF-002（inference）、M-TOBU_REAL_ESTATE-EF-001・002、R-TOBU_REAL_ESTATE-EF-001／有報第206期 p.36 主要な設備 連結子会社 注1・注2、p.6 事業の内容(3)不動産事業 | fixed |
| AUD-EQU-TOBU_REAL_ESTATE-03 | minor | 「2011年前後に事業化」は未開封のDBJニュース（検索結果）由来で、典拠C-TOBU_REAL_ESTATE-E2-011はrelation=contextのみ | 歴史的全期間「親会社グループ側」を、一次資料の竣工年月（サブプラント2009-10・メインプラント2012-02）と事業者・所有者・運営者＝東武エネルギーマネジメントに置換。時期の典拠からC-TOBU_REAL_ESTATE-E2-011を外し、事業許可・供給開始年月と資本関係は未確認と明記。考察の「2011年以降」も修正。relation=supportの新記録を作成（C-TOBU_REAL_ESTATE-E2-011自体のrelation修正は統括へ申し送り） | C-TOBU_REAL_ESTATE-EF-003（relation support）、R-TOBU_REAL_ESTATE-EF-002／東京都事例PDF 建物諸元欄（竣工年月・事業者・所有者・運営者） | fixed |
| AUD-EQU-TOBU_REAL_ESTATE-04 | minor | 識別力のない照合（条件「なし」のセルのみ）を「supports（弱い）」と判定し、結論で「弱く支持された」と記述 | 仮説表・未検証仮説の検定・結論・主な限界で判定をinconclusiveに変更し「整合するが識別できない」と記述。新データを用いない再評価としてV記録を作成し、V-TOBU_REAL_ESTATE-ER-005の判定欄見直しを統括へ申し送り | V-TOBU_REAL_ESTATE-EF-001（H-RED-E-07、inconclusive、is_out_of_sample=false）、V-TOBU_REAL_ESTATE-ER-005 | fixed |
| AUD-EQU-TOBU_REAL_ESTATE-05 | minor | 変数表のτ_e（15〜35年）が証拠IDなしの「共通モデルの値」、R_bの「グループ別法人の設備管理」が推論なのに観測と同列 | 構造モデル変数表：τ_eを「仮定値（証拠IDなし、shared/models/equipment_cross_industry.md §3容量欄から借用）」と明記、R_bを観測部分と推論部分（C-TOBU_REAL_ESTATE-E-041）に分離。当てはまらない点・主な限界6にも記載。model.mdも同様 | C-TOBU_REAL_ESTATE-E-041、shared/models/equipment_cross_industry.md §3 | fixed |

## 共有記録の反映（1c）
| 対象 | 内容 | 反映箇所 |
|---|---|---|
| V-VAL-E-011（W6V、H-TOBU_REAL_ESTATE-ER-01 mixed、外部標本） | 報告書は「未検証」としていた。W6V判定mixed（野村不動産が中央熱源以外の経路で本体名義10件）を反映 | 仮説表、未検証仮説の検定（W6V独立検証の結果）、結論、主な限界、model.md §5 |
| K-OBAYASHI-ER-001（H-XE-03、作成元へ返却済み） | 活動量項の欠如。東武の読み（効率寄与は識別不能）は不変と注記 | 仮説表、H-XE-03の検定、model.md §5 |
| shared/record_corrections.md：C-XE-011・V-XE-011 → C-TOBU_REAL_ESTATE-ER-006 | 報告書は既に訂正側を引用（W6Vも対応不要と判定）。出典節に訂正記録の所在を明記 | 他社への転用と訂正（既存）、出典・証拠ID |
| 本報告に経路指定されたW6V反例 | なし | — |
