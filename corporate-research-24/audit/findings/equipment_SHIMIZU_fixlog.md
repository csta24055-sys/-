# 修正記録｜SHIMIZU｜equipment

- 対象：reports/equipment/15_SHIMIZU.md（W5草稿 → W7修正版）
- 修正タスク：SHIMIZU-equipment-W7FIX（名前空間 SHIMIZU-EF）、2026-12-06
- 入力：独立監査記録 audit/reviews/equipment_SHIMIZU.md、audit/issues.csv（owner=SHIMIZU-equipment-W5の4件）、shared/models/equipment_w6_validation.md（V-VAL-E-034・035）、shared/record_corrections.md（C-SHIMIZU-E-031→C-SHIMIZU-ER-004、本文で既に併記済み）
- W6Vから回付された反例：なし

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-EQU-SHIMIZU-01 | major | FY2025の有報（2026-06-22提出）が公表済みなのに、最新年度をFY2024としていた。FY2025で検定できる予測を「未検証」としていた | 企業境界と研究方法（W7追加の入力）、歴史的全期間（FY2025の経常利益率）、最新年度・現況（FY2025の節を新設し、FY2024は直前年度に変更。限界を更新）、WLC（FY2025有報の基準値）、仮説・検証・反例（V-SHIMIZU-EF-001〜003を追加、H-GCN-E-11予測1を判定、未検証項目を更新）、構造モデル（π・引当金・本体比率）、条件付き将来像（シナリオA・C）、結論、主な限界 | S-SHIMIZU-G-001（EDINET S100YDXDを再取得し pdftotext で読んだ。p.2・p.5・p.26・p.35・p.44・p.47〜51・p.52・p.73・p.101・p.102・p.167〜168）、R-SHIMIZU-EF-010、C-SHIMIZU-EF-001〜006・013・014、M-SHIMIZU-EF-001〜009・013・014、V-SHIMIZU-EF-001〜003。比率計数はS100W7C5・S100R7BXの再計算でRUN-SHIMIZU-ER-01の入力値と一致することを確認 | fixed |
| AUD-EQU-SHIMIZU-02 | major | 「運用実績は自社ビル1件」「運用実績のある唯一の数値」「NOVAREの実運用値は未公表」を、学会経路を探さずに観測事実として書いていた。運用データの非開示を構造的理由とする考察も、この前提に立っていた | 空調（FFU制御の顧客施設とみられる運用実績、限界）、熱環境（有報範囲と学会経路に分け、NOVAREとみられる初年度実績・北陸支店の運用時『ZEB』・抄録レベルの報告を追加。考察に熱融通の搬送動力に関する反対証拠を追加。限界を更新）、事業価値（考察1）、知見6と考察（非開示仮説を撤回し、公表経路の分離に置換）、仮説・検証・反例（H-SHIMIZU-ER-02への影響をV-SHIMIZU-EF-003で判定）、構造モデル（抵抗・適用限界）、結論、主な限界 | J-STAGE WebAPI再照会（S-SHIMIZU-EF-001、R-SHIMIZU-EF-001）。本文PDF全文：S-SHIMIZU-EF-002（第12報、Sプロジェクト）、S-SHIMIZU-EF-003（北陸支店）、S-SHIMIZU-EF-004（FFU制御）。抄録・所属のみ：S-SHIMIZU-EF-005〜009。C-SHIMIZU-EF-008〜012、M-SHIMIZU-EF-010〜012 | fixed |
| AUD-EQU-SHIMIZU-03 | minor | 第一設備工業の比率1.4%に、年度ずれ（子会社FY2025・親FY2024）と別掲載値（約175億円）を付していなかった | 責任主体・実務・組織・人材形成（施工の所在に条件と幅1.4〜1.7%を追記）、構造モデル（S/Bを1.4〜1.7%の幅に変更）、model.md | C-GCN-E-011（限界欄）、M-GCN-E-021。175÷10,436≒1.7%は本タスクの計算 | fixed |
| AUD-EQU-SHIMIZU-04 | minor | 日本道路の連結化の典拠を内部ファイル名（identity.json）で示していた | 企業境界と研究方法（典拠を有報沿革と経営成績に置換し、2025年12月の完全子会社化を追記）、歴史的全期間 | S-SHIMIZU-G-001 p.5【沿革】、S-SHIMIZU-E-003 p.5【沿革】・p.34（EDINET S100R7BXを再取得して確認）、R-SHIMIZU-EF-011、C-SHIMIZU-EF-007 | fixed |

## 補足
- 学会論文の対象建物は、大半が匿名表記である。Sプロジェクト＝NOVAREの同定は、所在区・棟数・竣工時期・用途構成の一致による推定として扱った。顧客施設とみられる建物の所有者と当社の役割は、抄録レベルの5本で未確認である。
- 2次的に見つかった事実：FY2025有報はCO2基準値を公式サイトの値に揃えた。これにより、W5の「チャネル間の値の不一致（清水固有）」は解消した。代わりに、基準年値の約29%の遡及修正と、Scope3の2035年度目標（5,818,505t）と削減率表示（△38%）の不整合を記録した（C-SHIMIZU-EF-013）。
- 新たな反例（K）は登録していない。AUD-EQU-SHIMIZU-02の誤りは、仮説本文ではなく報告書の考察の前提にあったため、考察を訂正した。
