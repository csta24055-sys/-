# 修正記録｜TOYOTA_TSUSHO｜equipment

- 対象：reports/equipment/08_TOYOTA_TSUSHO.md（W5草稿 → W7修正版）
- 監査記録：audit/reviews/equipment_TOYOTA_TSUSHO.md（AUDIT-equipment-B1-W7、判定 needs_fix）
- 修正タスク：TOYOTA_TSUSHO-equipment-W7FIX（opus/high）・2026-12-06・名前空間 TOYOTA_TSUSHO-EF
- 再取得した原典：S100YD8J（第105期有報、S-TOYOTA_TSUSHO-E-001）、S1007UEV（第95期有報、S-TOYOTA_TSUSHO-ER-001）。どちらもEDINET原本PDFを pdftotext -layout で読んだ（R-TOYOTA_TSUSHO-EF-001、R-TOYOTA_TSUSHO-EF-002）。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-EQU-TOYOTA_TSUSHO-01 | major | 必須見出しが「事業価値・都市/施設への接続」に改名され、契約上は欠落扱いになっていた | 見出しを契約どおり「## 事業価値・都市/施設との接続」に戻した。本文は変更していない。必須14見出しを config/report_sections.json の順に照合した | config/report_sections.json equipment_individual | fixed |
| AUD-EQU-TOYOTA_TSUSHO-02 | minor | 「Scope1+2約−2.5%横ばい」「Scope3約−27%」を、基準不明の丸め値のまま無条件の事実として使っていた | §最新年度・現況【考察】・【限界】、§知見と考察 知見3と「公式発信と実際の行動」、§仮説・検証・反例 検証結果2、§結論5、§出典 主な限界。「統合報告書の丸め値（基準不明）では」の条件を付けた。有報確定値との比較（Scope1+2はマーケット約−6.4%〜ロケーション約+10.5%で符号未確定、Scope3は約−24.7%で2030年予想を約4.7%上回る、2030年予想までの必要削減率は約47〜55%）を併記した | S-TOYOTA_TSUSHO-E-001 p.19（再取得で確定値を再確認）、S-TOYOTA_TSUSHO-ER-006 PDF p.2。新規 C-TOYOTA_TSUSHO-EF-002（estimate）、R-TOYOTA_TSUSHO-EF-001 | fixed |
| AUD-EQU-TOYOTA_TSUSHO-03 | minor | 提出会社の「保有建物から賃借オフィスへの移行」の根拠に、連結の投資不動産の1年間の変動を使っていた（単体／連結・期間の不一致） | §歴史的全期間に「観測事実：提出会社（単体）の保有不動産」を新設し、単体貸借対照表の建物・土地・有形固定資産合計の3時点値を記載した。【考察】変化①を書き直し、減少の大部分がFY2025の賃貸マンション9棟売却という単年の資産圧縮によることを示した。共同住宅5棟との同一性は未確認とした。連結の投資不動産は範囲が異なると明記した。【限界】にも追記した | S1007UEV p.100（単体BS：建物20,554・土地21,106・有形固定資産45,120百万円）、p.89（連結の賃貸等不動産、日本基準）。S100YD8J p.163（単体BS：建物16,232→7,223、土地13,105→7,933、合計35,086→21,682）、p.109 注記8（当社ライフスタイル本部の賃貸マンション9棟売却）、p.39。新規 C-TOYOTA_TSUSHO-EF-001、M-TOYOTA_TSUSHO-EF-001〜006、R-TOYOTA_TSUSHO-EF-001〜002 | fixed |
| AUD-EQU-TOYOTA_TSUSHO-04 | minor | 研究者算定の仮想値（炭素価格の名目額約265億円、設備投資比約1割）を「観測事実」の箇条に置いていた | §WLC・LCA・LCC：観測事実から削除し、【考察】の冒頭へ移した。課金範囲（スコープ・基準・連結範囲）と反映額が未開示であること、実際の課金額ではない仮想値であることを箇条内で明記した。マーケット基準の約225億円も併記した | C-TOYOTA_TSUSHO-ER-014（kind=estimate）、C-TOYOTA_TSUSHO-ER-010（限界欄） | fixed |
| AUD-EQU-TOYOTA_TSUSHO-05 | minor | 「約10年間一貫して」「研究開発欄も一貫して」を3時点の観測から一般化していた。2020年代の制度（CN推進部、炭素価格）も「一貫」に含めていた | §歴史的全期間【考察】、§知見と考察 知見1、§結論1。観測時点（FY2015・FY2020・FY2025）を明示し、中間年度は未読と記した。会計境界管理の装置（CN推進部2022年4月、部長評価2025年度、炭素価格・投資助成）は2020年代の制度として区別した | C-TOYOTA_TSUSHO-ER-001、C-TOYOTA_TSUSHO-E-011、C-TOYOTA_TSUSHO-E-015、C-TOYOTA_TSUSHO-E-016、C-TOYOTA_TSUSHO-ER-010 | fixed |
| （W6V反映） | — | H-TOYOTA_TSUSHO-ER-01・ER-02を「未検証」とだけ記載し、W6Vの独立検証と統合仮説を反映していなかった | §仮説・検証・反例の表と、新設の「W6V独立検証と分岐整理の反映」、§条件付き将来像2、§結論5。V-VAL-E-006・V-VAL-E-007（ともに inconclusive）と統合仮説H-VAL-E-004（v3、未検証、豊田通商はs2 0.25〜0.4の群）を引用した。contradicts・mixed の判定はない | shared/models/equipment_w6_validation.md、shared/dependencies/equipment_hypothesis_branches.md | fixed（監査指摘外） |

- 記録訂正（shared/record_corrections.md）：本報告が引用する記録に該当する項目はなかった。
- 返却された反例（W6V経由）：なし。V記録は作成していない。
- 構造モデル（companies/TOYOTA_TSUSHO/equipment/models/README.md）は変更していない。
