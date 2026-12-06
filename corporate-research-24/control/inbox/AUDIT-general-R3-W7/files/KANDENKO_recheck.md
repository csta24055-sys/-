# 再検証記録｜KANDENKO｜general

- **タスク**：AUDIT-general-R3-W7（opus/xhigh）、2026-12-06。再検証者は、報告・監査・修正のいずれにも関与していない。
- **対象**：
  - 修正版報告：control/inbox/KANDENKO-general-W7FIX/files/report.md（reports/general/23_KANDENKO.md へ統合予定）
  - 修正記録：fixlog.md・fixes.json
  - 新規記録：claims・metrics・reviews の各 jsonl
- **原監査**：audit/reviews/general_KANDENKO.md（AUDIT-general-B4-W7）。対象の指摘は owner=KANDENKO-general-W5 の2件（major 1、minor 1）。
- **方法**：
  - **ID解決**：修正版が引用するID 234件を全件解決した（未解決0）。
  - **見出し**：必須見出し13節はそろっている。
  - **原典の再取得**（kandenko.co.jp、pdftotext -layout）：
    - 第100期有報（S-EIC-G-009、100_yukasyoken.pdf、95頁）
    - 第101期有報（S-EIC-G-010、101_yukasyoken.pdf、92頁）
- **未確認扱いの点検**：次の事項は、本文と限界節で**未確認**として扱われている。
  - 公取委の一次資料 S-KANDENKO-G-014（not_retrieved）と社史 S-KANDENKO-G-015（metadata_only）
  - 課徴金額、違反行為の期間と態様
  - 2017年国会発言の事案（C-KANDENKO-G-062）
- **第三者サイトの扱い**：第三者サイト S-KANDENKO-G-013 は、C-KANDENKO-GF-001 の補助として残るだけである。単独の根拠にはしていない。

| issue | fixer status | recheck result | evidence/location checked |
|---|---|---|---|
| AUD-GEN-KANDENKO-01（major） | fixed | confirmed | 第100期の【対処すべき課題】（「東京電力発注工事に関し…排除措置・課徴金納付命令」「本年４月10日…営業停止処分」）と後発事象（60日間・TLC 30日間、「工事の受注に影響があります」）を確認した。第101期では、「２ヶ月間の営業停止の影響もあり」、受注工事高（官公庁 19,593→12,812、東京電力 154,294→145,941、民間その他 259,087→250,213、計 432,975→408,968）、東電向け売上 165,452→155,986 を確認した。考察(A)の競合説明、(B)、文化・外部環境、知見2、結論6、限界2 は、一次記載に基づいて改められている。 |
| AUD-GEN-KANDENKO-02（minor） | fixed | confirmed | 長期財務系列の限界の節に、FY2024 終点（約12pt／約5.2pt）と FY2025 終点（12.6pt／約4.8pt）が併記されている。M-KANDENKO-G-047・M-KANDENKO-G-051・M-EIC-G-186 で算術を再現した。 |

## 修正で新たな誤りが入っていないかの点検（変更箇所3点）
1. 処分の日付・範囲・期間（2013-12-20 命令、2014-04-10 処分、民間工事 60日／TLC 30日）：第100期 p.15・p.69・p.84 に一致した。
2. FY2013→FY2014 の受注工事高の内訳：第101期 p.12 に一致した。官公庁の減少率は −34.6% で、本文の「約35%」を再現した。
3. 「減少49,097百万円のうち39,631百万円（約81%）は営業停止前」：205,083−155,986＝49,097、205,083−165,452＝39,631、39,631÷49,097＝80.7% で再現した。

## 新規の指摘
なし。

## 判定
**pass**。major 1件と minor 1件は、いずれも解消を確認した。課徴金額と、営業停止の影響額の分離不能は、限界として明記されている。
