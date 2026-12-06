# 再検証記録（最終監査の指摘への修正）｜SHINRYO｜equipment

再検証担当：AUDIT-equipment-RSF-W7（opus/xhigh）・2026-12-06。本担当は報告本文・修正・後継版確認のいずれの作成者でもない。照合対象：修正版 control/inbox/SHINRYO-equipment-W7FIX3/files/report.md、修正記録 fixlog.md・fixes.json、新規記録 *.jsonl、後継版確認 audit/findings/equipment_SHINRYO_successor.md、現行 reports/equipment/21_SHINRYO.md、正本台帳 evidence/*.jsonl・shared/counterexamples.jsonl・shared/transfers.jsonl。

| issue | fixer status | recheck result | evidence checked |
|---|---|---|---|
| AUD-FIN-ALL-04 | fixed | confirmed | 設備層の査読記録R-SHINRYO-EF3-001（S-SHINRYO-G-027、coverage full、節単位の所在、図は未読と明記）を追加し、21_SHINRYOの出典節（l.469）に総合層登録資料を設備層で査読した旨・範囲・結果を開示。本再検証でhttps://www.shinryo.com/news/20261111.html を直接再取得（HTTP 200）し、所在地四谷2-4・施主新菱ホールディングス・施工体制・延床18,139.71㎡・工期2024年4月〜2026年11月・CASBEE-WO S/BELS★6/LEED GOLD予備・画像解析型センサーの一体制御・Corro-Guardを確認、LCA・WLCの語はなし。C-SHINRYO-ER-013・014・EF-003の事実部分と一致し、資本関係・移転は推論・未確認のまま。別途、記録外の付随変更（l.249のJV名『城口』を城口研究所と同定）を新規指摘AUD-EQU-SHINRYO-RSF-01（minor）とした。 |

## 必須見出しと仮説の扱い

- 必須見出し（config/report_sections.json equipment_individual）：欠落なし。
- 必須見出し14節はすべて残存。新規記録 reviews.jsonl 1件（R-SHINRYO-EF3-001、coverage full）。新規資料の登録はない。修正担当の manifest の blockers（新菱ホールディングスの資本関係は METI 資料が取得禁止ホストのため未確認）は本指摘の範囲外で、報告の限界に記載されている。新規指摘 AUD-EQU-SHINRYO-RSF-01（minor）。

## 変更箇所の抜き取り確認（現行版との差分から3件）

1. l.469：『当初の査読記録は総合層の R-SHINRYO-G-027（本文冒頭〜主要段落、部分）だけ』は reviews.jsonl（R-SHINRYO-G-027、SHINRYO-general-W1、partial、locations『ニュース本文冒頭〜主要段落』）と一致。
2. l.469：再取得した原文（施主・所在地・認証・制御方式・施工体制・規模・工期、LCA/WLC の語なし）は R-SHINRYO-EF3-001 の summary と C-SHINRYO-ER-013・014・EF-003 の事実部分に一致。資本関係・移転は引き続き未確認と書かれている。
3. l.249（付随変更）：JV名『新菱・城口特定建設工事共同企業体』の『城口』を城口研究所と同定して事実として記述。原文・主張記録に正式社名はなく、修正記録にも記載がない（→ AUD-EQU-SHINRYO-RSF-01）。

判定（verdict）：pass_with_minor
