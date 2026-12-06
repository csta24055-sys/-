# 修正記録｜ITOCHU｜general

- 対象：reports/general/10_ITOCHU.md（W5草稿）→ W7修正版
- 修正タスク：ITOCHU-general-W7FIX（opus/high、作成・監査に関与していない担当）・2026-12-06
- 監査記録：audit/reviews/general_ITOCHU.md（AUDIT-general-B2-W7、needs_fix：major 1／minor 4）
- 再取得した原本：会社サイト掲載の有報 第94期（security_94.pdf）・第95期（security_95.pdf）・第96期（security_96.pdf）・第97期（security_97.pdf）、AR2005（ir_ar2005j.pdf）。pdftotext -layoutで全文抽出して読んだ。AR1998〜2001（ir_ar1998j.pdf〜ir_ar2001j.pdf）は会社サイトで404。
- W6V（shared/models/general_w6_validation.md）：H-ITOCHU-GR-01はV-VAL-G-026でinconclusive。報告の仮説表と構造モデルに反映した。当社報告が依拠する仮説でcontradicts/mixedと判定されたものはない。shared/dependencies/general_hypothesis_branches.mdに当社関連の記載はない。record_corrections.mdの当社関連項目（identity.jsonの伊藤忠丸紅鉄鋼の区分→C-ITOCHU-G2-012）は報告に反映済みだった。
- 本報告に回された反例（W6V）：なし。V記録は作成していない。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-GEN-ITOCHU-01 | major | 「公取委の2018年の排除措置命令に関する公表資料はアクセスできず」という記述が、403ページと検索スニペットしか根拠のない処分の存在を事実として前提していた（UNVERIFIED RULE） | §技術・文化・外部環境（観測事実：文化）で、処分の存在と内容を会社の有報により確認したうえで書き直した（2018年1・2月JR西日本・NTT東日本向け、7月ANA向け制服の排除措置命令、10月NTTドコモ向けの排除措置命令・課徴金429万円）。公取委原資料は未取得（403、迂回していない）で、違反の態様は未確認と明記。§考察：公式発信と経営行動に不一致の観測例として追記（考察と明示）。§出典 限界④を修正 | C-ITOCHU-GF-001、M-ITOCHU-GF-001、S-ITOCHU-GF-001（第94期PDF p.42 事業等のリスク（9））、S-ITOCHU-GF-002（第95期PDF p.39 事業等のリスク（9））、R-ITOCHU-GF-001・002、C-ITOCHU-G2-042 | fixed |
| AUD-GEN-ITOCHU-02 | minor | 「前期純利益の2倍を超える単一案件はCITIC/CPのみ」は6,000/3,006≒2.0倍で「超える」が不正確。閾値R≈1.2倍は境界上の1件と反証不在に基づくのに「支持」と記載。モデルの「単一案件はR≤1.2で制約」も同様 | §知見と考察 知見2を「約2倍に達する単一案件（約2.0倍）」に修正し、単一案件額の多くが未観測・全数抽出未実施と明記。§仮説・検証・反例の表でH-TRG-G-06を「反証不在・整合（支持とはしない）」に変更。§構造モデル（閾値R、文字図、パラメータの読み方、適用限界）と§結論 検証の結論を同様に限定。model.md（関係2、文字図、検証状況、適用限界）も同じく修正 | C-ITOCHU-G-012、C-ITOCHU-GR-002、V-ITOCHU-GR-006（LIM：個別出資額未確認・全数抽出未実施） | fixed |
| AUD-GEN-ITOCHU-03 | minor | 全期間考察の「安宅合併と1998年ファミリーマート取得はいずれも財務的余裕の乏しい局面」のうち、1977年の財務状態の証拠がない。1998年事例も二次資料のみ | §歴史的全期間 考察から安宅合併を財務余裕の乏しい局面とした記述を削除し、「1977年時点の財務状態は未確認」と明記。1998年事例は「二次資料によれば」「一次資料未照合」に限定。観測事実節に、AR1998〜2001が会社サイトで404であったこと、AR2005（一次）で2005年3月期にファミリーコーポレーション経由のファミリーマート株式のれん減損（税引前451億円・税引後266億円）を確認し保有経路は二次資料と整合することを追記。1998年の取得額・調達・損失額の一次照合は未了（限界③に明記） | C-ITOCHU-GF-003、M-ITOCHU-GF-002・003、S-ITOCHU-G-004（PDF p.9、p.74）、R-ITOCHU-GF-005、C-TRG-G-011、C-ITOCHU-G-004 | partial（1998年当時の有報・ARは会社サイト・EDINETで取得できず、取得額・調達方法の一次照合は不能） |
| AUD-GEN-ITOCHU-04 | minor | 出典節の「有報第102期・第92期・…第98期」に7つのIDが並び、第102期（S-ITOCHU-G2-001とS-TRG-G-004）が二重に数えられうる | §出典・証拠ID・独立監査の証拠の基礎を原典単位（9期分）に書き直し、第102期の2記録は同一原典の重複登録として明記。重複の連結（duplicate_of）は統括作業として manifest の blockers に記載 | S-ITOCHU-G2-001、S-TRG-G-004（duplicate_of=S-ITOCHU-E-002） | partial（台帳の連結は統括のみ実施可能） |
| AUD-GEN-ITOCHU-05 | minor | 2018〜2021年の社長が未確認のまま残っていた | §歴史的全期間（2015〜2023）、§経営者・組織・事業（歴代社長・考察）に鈴木善久（2018年4月社長COO、2020年4月兼CDO・CIO、2021年4月副会長、1979年入社・航空宇宙・電子部門長・伊藤忠インターナショナル社長・ジャムコ社長・情報・金融カンパニープレジデント）と、2018年4月1日付の会長CEO・社長COO体制を追記。§結論 限界と§出典 限界⑦から「2018〜2021年の社長未確認」を削除 | C-ITOCHU-GF-002、S-TRG-E-008（第97期PDF p.59）、S-ITOCHU-E-005（第96期PDF p.59）、S-ITOCHU-GF-002（第95期PDF p.50）、R-ITOCHU-GF-002〜004 | fixed |

## その他の変更
- 2行目の状態表示をW7修正版に変更。自動生成の出典表ブロック（AUTO-SOURCES）を削除（統括が再生成）。
- §企業境界と研究方法にW7修正で読んだ資料と記録IDを追記。§出典・証拠ID・独立監査の独立監査行を監査結果と対応の要約に置換。
- §仮説・検証・反例の表でH-ITOCHU-GR-01にW6Vの独立検証V-VAL-G-026（inconclusive）を記入。
- 新規記録：S-ITOCHU-GF-001〜002、R-ITOCHU-GF-001〜005、C-ITOCHU-GF-001〜003、M-ITOCHU-GF-001〜003。
