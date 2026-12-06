# 再検証記録｜EXEO｜general

- **タスク**：AUDIT-general-R3-W7（opus/xhigh）、2026-12-06。再検証者は、報告・監査・修正のいずれにも関与していない。
- **対象**：
  - 修正版報告：control/inbox/EXEO-general-W7FIX/files/report.md（reports/general/24_EXEO.md へ統合予定）
  - 修正記録：fixlog.md・fixes.json
  - 新規記録：claims・reviews の各 jsonl
- **原監査**：audit/reviews/general_EXEO.md（AUDIT-general-B6-W7）。対象の指摘は owner=EXEO-general-W5 の6件（major 1、minor 5）。
- **方法**：
  - **ID解決**：修正版が引用するID 201件を全件解決した（未解決0）。
  - **見出し**：必須見出し13節はそろっている。
  - **原典の再取得**（exeo.co.jp、pdftotext -layout）：
    - 第72期有報（S-EXEO-G-001、yuuhou202603.pdf）
    - 第71期有報（S-EIC-G-022、yuuhou202503.pdf）
- **取得規約**：S-EXEO-G2-009/010（snk.jftc.go.jp）の再取得は、規約に従って試みていない。
- **未確認扱いの点検**：
  - ⑥の公取委・東京高裁の記録は「存在の発見、内容は未確認」にとどめられている。課徴金額などの数値も本文にない。
  - 社史 S-EXEO-G-011/012（metadata_only）は、本文未入手と明記されている。

| issue | fixer status | recheck result | evidence/location checked |
|---|---|---|---|
| AUD-GEN-EXEO-01（major） | fixed | confirmed | 経営者・組織・事業の考察は、観測事実（社長4代、NTT系上位株主なし、V-EIC-G-012 の持分仮説不成立）と機構（H-EIC-G-010、未検証）に分けられている。結論では、検証結果の項から外れて観測事実の項と仮説（未検証）の項に移った。V-XG-017（判定不能）と競合仮説の未排除も併記されている。構造モデルと将来像5も、仮説表現になっている。 |
| AUD-GEN-EXEO-02（minor） | fixed | confirmed | ⑥、方法節、考察、結論の限界、出典から、事案内容の詳細が削除されている。台帳の access_status はなお partial で、本文に明記のうえ、統括に訂正を依頼済み。 |
| AUD-GEN-EXEO-03（minor） | fixed | confirmed | 知見5で、利益均等化は「不一致に数えない点」へ移り、旧目標の概ね達成が「一致」に入った。第72期のセグメント売上 255,693／248,455／283,566 は一致し、最大/最小の比 1.141 を再現した。 |
| AUD-GEN-EXEO-04（minor） | fixed | confirmed | 第72期 MD&A の「Next GIGA案件が好調」「1,168億９千３百万円増加…17.4％増」と、第71期の「増加11社、減少14社」、ICD・共栄電業・共栄テレコム、「重要性が乏しいため記載を省略」がいずれも一致した。最新年度と知見1に、交絡が明記されている。 |
| AUD-GEN-EXEO-05（minor） | fixed | confirmed | K-EXEO-GR-001 は、作成者自身の点検による遷移であることを明記したうえで、「返却済み・独立再検証待ち」と表記されている。その後、統括が台帳を returned へ差し戻した（19:48:52）ため、本文の台帳状態の記述が古くなった。R-01 に記録した。 |
| AUD-GEN-EXEO-06（minor） | fixed | confirmed | 知見3の見出しは「利益率の上昇を伴っていない（構成効果は未分離）」に改められ、本文に因果未検証であることが明記された。 |

## 修正で新たな誤りが入っていないかの点検（変更箇所3点）
1. Next GIGA を第一の増収要因とする会社説明（C-EXEO-GF-001）：第72期 MD&A と一致した。
2. FY2024 の連結範囲の変更と注記の省略（C-EXEO-GF-002）：第71期と一致した。
3. 台帳状態の記述「台帳上の状態は revalidated」：shared/counterexamples.jsonl の現状（returned）と一致しない。修正版の提出後に台帳が変わったことによるもので、R-01 に記録した。

## 新規の指摘
- **AUD-GEN-EXEO-R-01（minor）**：K-EXEO-GR-001 の台帳状態の記述が古い。台帳はすでに returned へ差し戻されている。本文を「差し戻し済み・独立再検証待ち」に改め、出典節の依頼項を完了扱いにすること。

## 判定
**pass_with_minor**。major 1件と minor 5件は、すべて解消を確認した。新規の minor 1件は、台帳との表記の同期だけである。
