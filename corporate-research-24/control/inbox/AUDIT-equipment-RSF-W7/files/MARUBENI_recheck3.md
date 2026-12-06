# 再検証記録（最終監査の指摘への修正）｜MARUBENI｜equipment

再検証担当：AUDIT-equipment-RSF-W7（opus/xhigh）・2026-12-06。本担当は報告本文・修正・後継版確認のいずれの作成者でもない。照合対象：修正版 control/inbox/MARUBENI-equipment-W7FIX3/files/report.md、修正記録 fixlog.md・fixes.json、新規記録 *.jsonl、後継版確認 audit/findings/equipment_MARUBENI_successor.md、現行 reports/equipment/06_MARUBENI.md、正本台帳 evidence/*.jsonl・shared/counterexamples.jsonl・shared/transfers.jsonl。

| issue | fixer status | recheck result | evidence checked |
|---|---|---|---|
| AUD-FIN-EQU-07 | fixed | confirmed | 06_MARUBENI §最新年度・現況の見出しを『本層で読んだ有価証券報告書の最新はFY2025＝第102期』に改め、FY2025値に更新しFY2024値を併記。EDINET S100YAY4（S-MARUBENI-G-001）を本再検証で直接再取得（HTTP 200、248頁）して照合：提出日2026年6月12日、収益8,265,841百万円、当期利益543,852百万円、電力・インフラサービス611→536億円（△75）、単体4,225人・42.5歳・17.8年・17,843,699円、連結52,658人［7,171］、同セグメント連結2,372人・単体497人、連結子会社324社・関連会社等153社、16営業本部→10営業部門、本社ビル土地16,173・建物9,055百万円、研究開発・設備投資『特に記載すべき事項はありません』はすべて一致。査読記録R-MARUBENI-EF3-001（partial、所在つき）あり。別途、新規主張C-MARUBENI-EF3-003の注記の読み違いを新規指摘AUD-EQU-MARUBENI-RSF-01（minor、報告本文には不使用）とした。 |

## 必須見出しと仮説の扱い

- 必須見出し（config/report_sections.json equipment_individual）：欠落なし。
- 必須見出し14節はすべて残存。新規記録（claims 5件・metrics 10件・reviews 1件 R-MARUBENI-EF3-001）を確認。新規資料の登録はなく、S-MARUBENI-G-001 は共有台帳の既存資料で、設備層の査読記録（partial、所在つき）が追加された。新規指摘 AUD-EQU-MARUBENI-RSF-01（minor）：C-MARUBENI-EF3-003 が有報の注記（4,225人に306人・97人を加え1,349人を除くと3,279人）を『単体の人数は306人・97人を含み』と逆に読んでいる。報告本文には使われておらず結論への影響はない。

## 変更箇所の抜き取り確認（現行版との差分から3件）

1. §最新年度・現況の FY2025 値（収益8,265,841百万円、当期利益543,852百万円、前年度比409億円・8.1%、電力・インフラサービス611→536億円、連結子会社324社・関連会社等153社）を EDINET S100YAY4 の再取得版で照合し一致。
2. 従業員（単体4,225人・平均年齢42.5歳・勤続17.8年・年間給与17,843,699円・4.4%増、連結52,658人［臨時7,171］、電力・インフラサービス連結2,372人・単体497人）と本社ビル（土地16,173・建物9,055百万円）も原典と一致。
3. 【考察】の『人員増はセグメント範囲の拡大による』は考察として明示され、C-MARUBENI-EF3-002 の限界欄（旧電力区分と範囲が異なる）と整合。半期の支配喪失益76,455百万円と評価益765億円（税後）の対応を『確認していない』とした限定は保守的で誤りではない。

判定（verdict）：pass_with_minor
