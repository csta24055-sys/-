# 再検証記録｜SHIMIZU｜general

- **タスク**：AUDIT-general-R3-W7（opus/xhigh）、2026-12-06。再検証者は、報告・監査・修正のいずれにも関与していない。
- **対象**：
  - 修正版報告：control/inbox/SHIMIZU-general-W7FIX/files/report.md（reports/general/15_SHIMIZU.md へ統合予定）
  - 修正記録：fixlog.md・fixes.json
  - 新規記録：claims・metrics・reviews・sources・validations の各 jsonl
- **原監査**：audit/reviews/general_SHIMIZU.md。対象の指摘は owner=SHIMIZU-general-W5 の7件（major 1、minor 6）。
- **方法**：
  - **ID解決**：修正版が引用するID 208件を、evidence/*.jsonl・shared/*.jsonl・修正者の受信箱 jsonl で全件解決した（未解決0）。
  - **見出し**：必須見出し13節（config/report_sections.json）はそろっている。
  - **原典の再取得**（pdftotext -layout）：
    - EDINET S100YDXD（第124期有報、173頁）の p.20・101・106・113・130・131・161
    - 決算短信 S-SHIMIZU-GF-001（2027年3月期 第2四半期、irpocket 配信の公式PDF）
- **未確認扱いの点検**：metadata_only・not_retrieved の資料（社史 S-SHIMIZU-G-009、公取委 S-SHIMIZU-G-011/012）は、本文でいずれも**未確認**と明記されており、内容を事実として書いていない。

| issue | fixer status | recheck result | evidence/location checked |
|---|---|---|---|
| AUD-GEN-SHIMIZU-01（major） | fixed | confirmed | 知見4、歴史・株価・財務の考察と限界、構造モデル（資本循環の行・還元式）、結論3で、断定は未検証仮説 H-SHIMIZU-GR-02 の記述に改められた。作成者外の照合 V-SHIMIZU-GF-001 は mixed。S100YDXD p.106 の連結CF（売却収入 59,917／109,544、自己株式 △34,520／△10,014、配当 △16,856／△28,872、営業CF 159,094／41,639 百万円）と、短信の中間CF（25,773／△13,719／△33,960／66,948）は一致した。仮説節に限定のない（事実）行が1行残っており、R-01 に記録した。 |
| AUD-GEN-SHIMIZU-02（minor） | fixed | confirmed | p.101 の連結BS（103,999／64,536）、p.113 注記※3（1,822／5,448）、p.161 引当金明細（目的使用 42,990、その他 1,206）、短信の中間BS（40,630）。いずれも知見1・放出Q・将来像1に反映されている。 |
| AUD-GEN-SHIMIZU-03（minor） | fixed | confirmed | p.20 の「2024年11月12日開催の取締役会において設定」「2027年度及び2028年度にかけて行う」。最新年度・財務の限界・将来像3に反映されている。 |
| AUD-GEN-SHIMIZU-04（minor） | fixed | confirmed | 知見3と構造モデル。位置 s は層の差に限定され、清水固有の深さは u・L に分離された。C-XG-002・V-SHIMIZU-GR-004・H-VAL-G-04 は解決した。 |
| AUD-GEN-SHIMIZU-05（minor） | fixed | confirmed | 知見5の見出しが「効果は未識別」に改められ、掲載期間・対象の限界と2027年度の判定が本文と結論に入った。 |
| AUD-GEN-SHIMIZU-06（minor） | fixed | confirmed | 最新年度・外部環境の節で、鹿島建設・大成建設は営業停止（2026-10-23）、大林組は指示と区別された。結論の「ただし」の重複も解消した。 |
| AUD-GEN-SHIMIZU-07（minor） | fixed | confirmed | FY2026上期の小節を短信で照合した。売上 1,061,632、営業利益 88,073、中間純利益 107,938、セグメント利益、個別建築受注 654,496（−26.7%）、自己株式取得決議（上限200億円）が一致した。新規資料の査読 R-SHIMIZU-GF-001 もある。 |

## 修正で新たな誤りが入っていないかの点検（変更箇所3点）
1. FY2024・FY2025 の連結CF（売却収入・自己株式取得・配当）：p.106 と一致した。
2. 工事損失引当金の推移（1,258→1,040→645→406億円）と目的使用430億円・その他12億円：p.101・113・161 と短信 p.5 に一致した。
3. 「日本道路の完全子会社化（554億円）」：554億円は CF の科目全体（△55,439）の値である。日本道路の取得対価は p.131 で 55,246百万円で、修正者自身の C-SHIMIZU-GF-009 も552億円と書いている。軽微な不一致として R-02 に記録した。

## 新規の指摘
- **AUD-GEN-SHIMIZU-R-01（minor）**：仮説節の「改訂」項に、「（事実）自己株式取得は売却の大きい年に生じた」が期間の限定なしに残っている。FY2025（売却最大・取得100億円）と矛盾するので、FY2022〜FY2023 に限定すること。
- **AUD-GEN-SHIMIZU-R-02（minor）**：日本道路の完全子会社化の額が、CF科目全体の554億円と取得対価の552億円で混同されている。両者を区別すること。

## 判定
**pass_with_minor**。major 1件と minor 6件は、すべて解消を確認した。新規の minor 2件は、いずれも論証の結論を変えない。
