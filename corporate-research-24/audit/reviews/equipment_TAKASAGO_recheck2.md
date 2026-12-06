# 再検証記録（後継版確認の修正）｜TAKASAGO｜equipment

- 再検証タスク：AUDIT-equipment-RSA-W7（opus/xhigh）、2026-12-06。本タスクは報告書・後継版確認・修正のいずれにも関与していない。新しい資料の取得・登録は行っていない。
- 対象：修正版 control/inbox/TAKASAGO-equipment-W7FIX2/files/report.md（→ reports/equipment/20_TAKASAGO.md）、修正記録 fixlog.md・fixes.json（新規の記録jsonlなし）。比較対象：現行の reports/equipment/20_TAKASAGO.md、後継版確認 audit/findings/equipment_TAKASAGO_successor.md。
- 照合した記録：evidence/hypotheses.jsonl（H-HVC-E-03 v2、H-SHINRYO-ER-02 v3 supersedes H-HVC-E-03。H-SHINRYO-ER-02を置き換える版はない）、evidence/validations.jsonl（H-HVC-E-03 に対し V-TAKASAGO-ER-007 inconclusive・V-SANKI-ER-005 inconclusive・V-SHINRYO-ER-004 contradicts・V-ALL-E-004 contradicts、H-SHINRYO-ER-02 に対し V-VAL-E-055 inconclusive〈判定期日2028-06-30、2026-12以降の新データのみ〉・V-SANKI-EF-001 inconclusive）、evidence/claims.jsonl（C-SHINRYO-ER-010）、evidence/sources.jsonl（S-SHINRYO-ER-002 full、S-SHINRYO-ER-003 partial）、shared/counterexamples.jsonl（K-SHINRYO-ER-001）。

| issue | fixer status | recheck result | evidence checked |
|---|---|---|---|
| AUD-EQU-TAKASAGO-S-01（major） | fixed | confirmed | 「WLC・LCA・LCC」検証の状況（l.244〜249）：旧文「2026年11月時点で反証条件は成立していない」は削除され、旧版H-HVC-E-03は新菱イノベーションハブ本館のWLC段階別公表（61.8kg-CO2e/m²・年、J-CAT、60年、A1〜C4、2026-04応募資料・2026-06-26ニュース）で期限前に反証（V-SHINRYO-ER-004・V-ALL-E-004：contradicts、K-SHINRYO-ER-001）、H-SHINRYO-ER-02（registered・未確立、V-VAL-E-055 inconclusive、判定期日2028-06-30、2026-12以降の新データのみ）に置換、と改められた。C-SHINRYO-ER-010・各V記録と一致。高砂の観察（V-TAKASAGO-ER-007）は高砂の資料に限る範囲で維持され、後継版の支持には数えないと明記。系譜表（l.384〜385）：H-HVC-E-03 行は「反証済」、H-SHINRYO-ER-02 行を追加（registered・未確立）。シナリオE（l.501〜505）：引き金は後継版の反証条件（顧客の施工物件の段階別結果の公表、または統合報告書での建物WLCの定常KPI化）に読み替えられ、帰結はH-SHINRYO-ER-02の棄却、自社保有施設の表彰・ニュース経路の公表は引き金に当たらないと明記。H-SHINRYO-ER-02 の falsifier の文言と一致。旧読みの残存は履歴としての引用のみ（grep） |

## 差分の抜き取り確認（3件以上）
1. l.245：「新菱がイノベーションハブ本館（2023竣工の自社研究施設）のWLC 61.8kg-CO2e/m²・年をJ-CAT・評価期間60年・A1〜C4の段階別内訳とともに、建築設備技術者協会の公開応募資料（2026-04）と自社ニュース（2026-06-26）で公表」→ C-SHINRYO-ER-010（S-SHINRYO-ER-003 partial、S-SHINRYO-ER-002 full）と K-SHINRYO-ER-001 の記載に一致。新たな誤りなし。
2. l.248：「W6Vの判定は inconclusive（V-VAL-E-055：予測窓は2028年3月末まで未到来、判定期日2028-06-30）…検定には2026-12以降に公表される新しいデータだけを使う。三機についての中間点検も inconclusive（V-SANKI-EF-001）」→ V-VAL-E-055 の result・limitations、V-SANKI-EF-001 の verdict と一致。
3. l.503〜504：シナリオEの引き金「顧客の施工物件（自社・グループ保有でない建物）の段階別LCA/WLC結果を算定条件とともに公表する。または、統合報告書で建物WLCを定常KPIとして開示する」、帰結「H-SHINRYO-ER-02は棄却される（3社のいずれかで成立すれば足りる）」→ H-SHINRYO-ER-02 の falsifier（3社のいずれか、2028年3月末まで）と一致。資材調達への波及は「可能性がある（考察）」と弱められ、断定していない。
4. l.439（反例の一覧）：K-SHINRYO-ER-001 の発見元判定 V-SHINRYO-ER-004 と層横断統合 V-ALL-E-004 がいずれも contradicts、高砂分の経路点検は未実施（未確認）→ 台帳と一致。点検未実施を未確認と記しており、高砂について不在を事実として述べていない。

## その他の確認
- 必須見出し（config/report_sections.json equipment_individual の14個）は順序どおり存在。
- 登録のみで未検証の H-SHINRYO-ER-02 は「registered・未確立」と併記され（l.248、l.385、l.502、l.523、l.551）、確立した事実として述べられていない。H-TAKASAGO-ER-01 も inconclusive（V-VAL-E-051）の併記が維持されている。
- 観察：V-ALL-E-004 は、イノベーションハブ本館の施工主体が新菱自身である点は統合報告書の記載による推定と記す。本文は反証の成立を両V記録の判定として引いており、施工主体を別途断定してはいないので指摘にはしない。
- 後継版確認で「限定」とされた H-HVC-E-01→H-SANKI-ER-01（系譜表・シナリオB）、H-XE-02→H-ALL-E-02、H-XE-05→H-ALL-EF-05（シナリオD）は指摘行がなく、修正記録のとおり本文は変更されていない。本再検証の範囲外（後継版確認の記録で読み替えが示されている）。
- 状態行は「W7修正版（後継版確認の指摘対応・再検証待ち）」に更新。AUTO-SOURCES ブロック（出典表・記録訂正の注記）の削除は tools/append_source_table.py による再生成を前提としたもので問題なし。
- 新規の問題：なし。

## 判定：pass
