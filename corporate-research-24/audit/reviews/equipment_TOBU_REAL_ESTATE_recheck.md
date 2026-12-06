# 再検証記録｜TOBU_REAL_ESTATE｜equipment

- 対象：reports/equipment/12_TOBU_REAL_ESTATE.md（W7修正版、TOBU_REAL_ESTATE-equipment-W7FIX）、model.md、fixlog.md、新規 C-TOBU_REAL_ESTATE-EF-001〜003、M-TOBU_REAL_ESTATE-EF-001・002、V-TOBU_REAL_ESTATE-EF-001、R-TOBU_REAL_ESTATE-EF-001・002
- 元の監査：audit/reviews/equipment_TOBU_REAL_ESTATE.md（major 1／minor 4）
- 再検証タスク：AUDIT-equipment-R2-W7（独立再検証者、opus/xhigh 指定）・2026-12-06。修正版・監査・修正のいずれも作成していない。
- 原典の再取得（2026-12-06）：S-TOBU_REAL_ESTATE-E2-002（東武鉄道有報第206期 report20260622.pdf）p.6・p.8・p.36、S-TOBU_REAL_ESTATE-E2-006（東京都事例PDF）を再取得し pdftotext -layout。

## 判定（verdict）
**pass**

- major 1件（必須見出しの改名）・minor 4件はすべて解消している。見出しは契約どおりに戻り、賃借して運営する経路（K_l）が推論として加わり、熱供給施設の時期は一次資料の竣工年月に置き換わり、H-RED-E-07 は inconclusive に再評価された。変更箇所の抜き取り3点に新しい誤りはない。新規指摘なし。

## 指摘ごとの再検証
| issue | fixer status | recheck result | evidence/location checked |
|---|---|---|---|
| AUD-EQU-TOBU_REAL_ESTATE-01（major） | fixed | confirmed | 177行の見出しが『## 事業価値・都市/施設との接続』に戻っている。config/report_sections.json equipment_individual の14見出しを機械照合し、欠落・改名・順序違いなし。 |
| AUD-EQU-TOBU_REAL_ESTATE-02（minor） | fixed | confirmed | §最新年度76行・§事業価値183・188行・知見6（269行）・構造モデル K_l（356・370・380・398行）・結論431行に賃借土地41,768m²・賃借建物（四街道Ｍ２プラザ年200百万円）・不動産賃貸業区分を追加し、『通過者』は回転経路に限定（396行）。賃借経路の設備責任は推論・未確認と明記（C-TOBU_REAL_ESTATE-EF-002 kind=inference）。東武鉄道有報第206期（report20260622.pdf）を再取得し p.36『9,193 … [41,768]』注1（外数で連結会社以外からの賃借中の面積）・注2（四街道Ｍ２プラザ 年間賃借料200百万円）、p.6『不動産賃貸業 当社、東武不動産㈱』を確認。41,768/9,193＝4.54で『約4.5倍』一致。 |
| AUD-EQU-TOBU_REAL_ESTATE-03（minor） | fixed | confirmed | 『2011年前後に事業化』は本文から消え、55・61行が竣工年月（サブ2009年10月・メイン2012年2月）と事業者・所有者・運営者＝東武エネルギーマネジメントに置換、C-TOBU_REAL_ESTATE-EF-003（relation=support）を引用。東京都事例PDF（r7_Tokyoskytree_Chiikinetsukyokyushisetsu）を再取得し『竣工年月 サブプラント2009年10月 メインプラント2012年2月』『事業者・所有者 株式会社東武エネルギーマネジメント』『運営者 同』『10.2 ha』を確認。 |
| AUD-EQU-TOBU_REAL_ESTATE-04（minor） | fixed | confirmed | 新記録 V-TOBU_REAL_ESTATE-EF-001（verdict=inconclusive、条件『あり』のセルを欠き競合説明と識別できない旨）を確認。仮説表296行・検証欄322〜325行・結論437行・限界461行が inconclusive／『整合するが識別できない』に改まり、『弱く支持された』は残っていない。V-TOBU_REAL_ESTATE-ER-005 判定欄の見直しは統括へ申し送り。 |
| AUD-EQU-TOBU_REAL_ESTATE-05（minor） | fixed | confirmed | 変数表358行 τ_e は『仮定値（証拠IDなし）、shared/models/equipment_cross_industry.md §3 の一般値を借用』と明記（同ファイル80行に『更新周期15〜35年』があることを確認）。359行 R_b は外部設計施工＝観測、グループ別法人の設備管理＝推論（C-TOBU_REAL_ESTATE-E-041、未確認）と分離。適用限界391行・限界462行も同旨。 |

## 変更箇所の抜き取り（新しい誤りの有無）
1. M-TOBU_REAL_ESTATE-EF-001・002：p.36『9,193 東武不動産㈱ … 5,613 2,634 [41,768]』注1・注2（四街道Ｍ２プラザ 年間賃借料200百万円）を確認。41,768/9,193＝4.54（本文『約4.5倍』）。
2. C-TOBU_REAL_ESTATE-EF-001 の区分：p.6『(3) 不動産事業(４社) 不動産賃貸業 当社、東武不動産㈱』、p.8 関係会社の状況『東武不動産㈱ 東京都墨田区 100 不動産賃貸業 100.0』を確認。
3. C-TOBU_REAL_ESTATE-EF-003：東京都事例PDF『竣工年月 サブプラント2009年10月／メインプラント2012年2月』『事業者・所有者 株式会社東武エネルギーマネジメント』『運営者 同』『供給地域内10.2ha』を確認し一致。

## 新規指摘
- なし

## 共通の確認
- 必須見出し：config/report_sections.json の equipment_individual 14見出しを修正版 report.md で機械照合し、欠落・改名・順序違いはない。
- 引用IDの解決：修正版本文の引用ID（S/C/M/R/V/H/K）を evidence/*.jsonl・shared/*.jsonl・修正者の新規 jsonl で解決し、未解決0件（RUN-は実行記録）。
- 未確認の扱い：metadata_only／not_retrieved の S-RED-E-012・013、S-TOBU_REAL_ESTATE-E-021・023・E2-014 は144・145・451行で『未取得・メタデータのみ（内容を事実として用いない）』と明記。賃借経路の設備責任は C-TOBU_REAL_ESTATE-EF-002（inference）として推論・未確認と記されている。
- 新規資料の査読：新規の資料（S）登録はない。既存資料の再読は R-TOBU_REAL_ESTATE-EF-001・002 に記録されている。
- アクセス：再取得はいずれも原典ホストへの直接取得（curl＋pdftotext、HTML）。第三者の抽出サービス・キャッシュ・ミラーは使っていない。S-EXEO-G2-009/010 の引用はない。
- 修正版は reports/equipment/ に既に反映済みで、inbox の report.md との差は自動生成の出典表のみであることを確認した。
