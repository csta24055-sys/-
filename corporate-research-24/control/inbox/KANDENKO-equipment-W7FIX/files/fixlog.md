# 修正記録｜KANDENKO｜equipment

- 対象：reports/equipment/23_KANDENKO.md（W5草稿）→ W7修正版
- 監査：AUDIT-equipment-B6-W7（audit/reviews/equipment_KANDENKO.md、needs_fix：critical 0／major 1／minor 3）
- 修正：KANDENKO-equipment-W7FIX（opus/high）・2026-12-06。報告書はW5草稿の写しへの局所的な編集で、正しかった記述は維持した。自動出典表は統括が再生成するため削除した。
- 新規の台帳記録：なし（名前空間 KANDENKO-EF の記録は作成していない）。W6Vから本報告へ回送された反例はなく、V記録も作成していない。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-EQU-KANDENKO-01 | major | 必須見出し「事業価値・都市/施設との接続」が「…への接続」に改名されていた（契約上は章の欠落） | 見出しを契約どおり「## 事業価値・都市/施設との接続」に戻した（本文は変更なし）。必須見出し14件の順序を config/report_sections.json と機械照合し一致 | config/report_sections.json equipment_individual | fixed |
| AUD-EQU-KANDENKO-02 | minor | 売出し後の半期1回分（連結・季節性あり）だけで V-KANDENKO-ER-010 を「支持」とし「取引構造は不変」と断定。返却反例 K-CHUBU-ER-001 が未記載 | §最新年度・現況（配電線工事側）に観測の限界を追記。§仮説・検証・反例の検証表で「台帳上 supports／本稿の読み：予備的に整合（本検定は第113期有報）」とし「不変」の断定を削除。K-CHUBU-ER-001（トーエネック空調管 8.4〜12.5%、V-CHUBU-ER-009 mixed）の小節を追加。§構造モデル（k の行、検証状態表のアンカー行、M4）と §結論（資本関係の影響）、§出典（判定の読み替え）を整合させた。model.md も同様に修正 | S-EIC-G-018（監査で再取得・一致）、V-KANDENKO-ER-010 の限界欄、C-KANDENKO-ER-011、K-CHUBU-ER-001、C-PWR-E-010、C-CHUBU-E-011、V-CHUBU-ER-009 | fixed |
| AUD-EQU-KANDENKO-03 | minor | 返却反例 K-EXEO-ER-001（H-EIC-E-07）と K-EXEO-ER-002（H-XE-02）が未記載。「電気型」が業種区分のように書かれていた | §仮説・検証・反例に2件の小節を追加（関電工への含意つき）。V-KANDENKO-ER-009 行に K-EXEO-ER-002 を付記。§知見と考察（主要な知見3）、§構造モデル（共通モデルとの違い M2、検証状態表）、§条件付き将来像（シナリオ2の反証）、§結論で「電気型」を関電工の系列の型として限定し、W6Vの統合仮説 H-VAL-E-007（未検証）を引用 | K-EXEO-ER-001、V-EXEO-ER-013、C-EXEO-ER-013、C-EXEO-ER-014、K-EXEO-ER-002、C-EXEO-ER-012、C-EXEO-ER-017、H-VAL-E-007、C-KANDENKO-E-022、M-EIC-E-006 | fixed |
| AUD-EQU-KANDENKO-04 | minor | 研究の場の移行を「2010年代以降」としていたが、2015〜2017年の発表は東京電力の施設（多摩支店・技術開発センター）が対象 | §歴史的全期間 考察2を「2020年代以降」に修正し、2015〜2017年の東京電力施設の発表を明記。「研修施設（自社）」は題名から自社施設と特定できないため留保を付けた（書誌・題名の範囲の所見である点は維持） | C-EIC-E-010（題名・年の列挙）。J-STAGE API（affil=関電工、text=空調、2010〜2021年、23件）を2026-12-06に再照会し、2015「東京電力多摩支店における省エネルギー改修と空調運転の最適化」、2016・2017「東京電力技術開発センターの省エネルギーシステム（第17報・第18報）」、2020「大規模研修施設のZEB化改修に関する研究（第1報・第2報）」を確認（S-EIC-E-017と同じ索引、metadata_only のため新規登録なし） | fixed |
| （W6V反映） | — | 改訂仮説 H-KANDENKO-ER-01〜03 を「未検証」と記載していたが、W6Vが独立検証済み。H-EIC-E-09・H-EIC-E-11 の分岐は統合仮説へ再整理済み | §仮説・検証・反例（改訂仮説）、§構造モデル、§結論に V-VAL-E-046〜048 の判定と H-VAL-E-006・007 を反映 | shared/models/equipment_w6_validation.md §1・§2、shared/dependencies/equipment_hypothesis_branches.md | fixed |
| （記録訂正） | — | H-EIC-E-07 の判定行が V-XE-011 を引用するが、訂正記録 C-TOBU_REAL_ESTATE-ER-006 の併記がなかった（W6V §4） | §仮説・検証・反例（他タスクによる既存検証）に訂正を併記 | shared/record_corrections.md、C-TOBU_REAL_ESTATE-ER-006 | fixed |
