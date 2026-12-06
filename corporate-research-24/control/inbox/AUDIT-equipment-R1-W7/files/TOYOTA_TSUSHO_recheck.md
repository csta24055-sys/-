# 再検証記録｜TOYOTA_TSUSHO｜equipment

- 対象：reports/equipment/08_TOYOTA_TSUSHO.md（W7修正版、TOYOTA_TSUSHO-equipment-W7FIX）、model.md（ある場合）、fixlog.md・fixes.json、新規記録 C-TOYOTA_TSUSHO-EF-001〜002、M-TOYOTA_TSUSHO-EF-001〜006、R-TOYOTA_TSUSHO-EF-001〜002
- 元の監査：audit/reviews/equipment_TOYOTA_TSUSHO.md（AUDIT-equipment-B1-W7、major 1／minor 4）
- 再検証タスク：AUDIT-equipment-R1-W7（独立再検証者、opus/xhigh 指定）・2026-12-06。報告・監査・修正のいずれも作成していない。報告と台帳は編集していない。
- 原典の再取得（2026-12-06）：EDINET S100YD8J（第105期、S-TOYOTA_TSUSHO-E-001）p.19 GHG表・p.109 注記8・p.163 単体BS・有形固定資産等明細表、S1007UEV（第95期、S-TOYOTA_TSUSHO-ER-001）単体BSを再取得し pdftotext -layout で確認。

## 判定（verdict）
**pass_with_minor**

- major 1件・minor 4件はすべて解消している。必須見出しは機械照合で14件そろい、GHG確定値と単体BSの数値は原典と一致した。ただし新設の考察①に「10年をかけた漸進的な移行ではない」とあり、単体BSの3時点値（有形固定資産の減少の約43%、土地では約61%がFY2016〜FY2024）と整合しない。新規 minor（AUD-EQU-TOYOTA_TSUSHO-R-01）として登録した。

## 指摘ごとの再検証
| issue | fixer status | recheck result | evidence/location checked |
|---|---|---|---|
| AUD-EQU-TOYOTA_TSUSHO-01（major） | fixed | confirmed | config/report_sections.json equipment_individual の必須14見出しと修正版の ## 見出しを機械照合：欠落なし・順序一致・空節なし・追加見出しなし。156行『## 事業価値・都市/施設との接続』。 |
| AUD-EQU-TOYOTA_TSUSHO-02（minor） | fixed | confirmed | EDINET S100YD8J を再取得：p.19 Scope1＋2 ロケーション884・マーケット749（第三者保証取得済みの確定値）、Scope3合計113,024を確認。C-TOYOTA_TSUSHO-EF-002（estimate）の約−6.4%〜+10.5%、約−24.7%、必要削減率約47〜55%を再計算で確認。§最新年度考察（67・70行）・知見3（211行）・検証結果（237・262行）・限界（387行）がいずれも『統合報告書の丸め値（基準不明）では』の条件付きで、確定値との幅を併記。 |
| AUD-EQU-TOYOTA_TSUSHO-03（minor） | fixed | confirmed | S100YD8J p.163（単体BS）建物16,232→7,223・土地13,105→7,933・有形固定資産合計35,086→21,682、p.109注記8（当社ライフスタイル本部の賃貸マンション計９棟を売却）を再取得で確認。S1007UEV（第95期）を再取得し単体BS 建物20,554・土地21,106・有形固定資産合計45,120（2016年3月末）を確認。§歴史に単体の観測事実（42〜44行）が新設され、連結の投資不動産は範囲が異なると明記、単体／連結の混同は解消。ただし考察①（49行）の『10年をかけた漸進的な移行ではない』は新規 minor（AUD-EQU-TOYOTA_TSUSHO-R-01）として別記。 |
| AUD-EQU-TOYOTA_TSUSHO-04（minor） | fixed | confirmed | §WLC・LCA・LCC の『観測事実』から削除され、『考察』冒頭（123行）に『研究者算定の仮想値』として移動。課金範囲・基準・連結範囲・反映額が未開示で実際の課金額ではない旨、マーケット基準約225億円（749×30,000）の併記を確認。 |
| AUD-EQU-TOYOTA_TSUSHO-05（minor） | fixed | confirmed | §歴史考察（48行）・知見1（205行）・結論1が『観測した3時点（FY2015・FY2020・FY2025）』に限定し中間年度未読を明記。『一貫』は報告本文に残っていない（grep）。CN推進部（2022年4月）・社内炭素価格等は2020年代の制度として区別。 |

## 変更箇所の抜き取り（新しい誤りの有無）
1. Scope1+2 ロケーション884・マーケット749千t、Scope3 113,024千t（S100YD8J p.19、一致）。−6.4%〜+10.5%、−24.7%、必要削減率47〜55%（再計算、一致）
2. 単体BS 建物20,554→16,232→7,223・土地21,106→13,105→7,933・合計45,120→35,086→21,682（S1007UEV・S100YD8J、一致）、賃貸マンション9棟売却（p.109注記8、一致）
3. 炭素価格の仮想値 884千t×30,000円＝約265億円・749千t×30,000円＝約225億円（再計算、一致、考察へ移動済み）。考察①の「10年をかけた漸進的な移行ではない」は数値と整合しない（AUD-EQU-TOYOTA_TSUSHO-R-01）

## 新規指摘
- AUD-EQU-TOYOTA_TSUSHO-R-01（minor、owner TOYOTA_TSUSHO-equipment-W7FIX、open）：考察①（49行）の「減少の大きな部分はFY2025の9棟売却で生じており、10年をかけた漸進的な移行ではない」は、有形固定資産合計の減少−23,438百万円のうち約43%（土地では約61%）がFY2016〜FY2024に生じている単体BSの値と整合しない。FY2025減少の9棟売却への帰属も明細表に注記がなく推論である。数値どおりの表現に改めること。

## 共通の確認
- 必須見出し：config/report_sections.json の equipment_individual 14見出しと修正版の ## 見出しを機械照合し、欠落・改名・順序の乱れ・空節がないことを確認した。
- 未確認事項の扱い：修正で触れた箇所（原因・経緯・帰属が開示されない項目）は「未確認」「未検定」「推定」と明記され、metadata_only・索引検索のみを根拠とする内容を事実として述べている箇所は、抜き取りの範囲では見つからなかった。
- 新規資料：本再検証では資料を新規登録していない。修正タスクが登録した新規資料（access full/partial）はレビュー記録を持つ。
