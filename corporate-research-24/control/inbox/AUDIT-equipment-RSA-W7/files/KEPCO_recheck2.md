# 再検証記録（後継版確認の修正）｜KEPCO｜equipment

- 再検証タスク：AUDIT-equipment-RSA-W7（opus/xhigh）、2026-12-06。本タスクは報告書・後継版確認・修正のいずれにも関与していない。新しい資料の取得・登録は行っていない。
- 対象：修正版 control/inbox/KEPCO-equipment-W7FIX2/files/report.md（→ reports/equipment/02_KEPCO.md）、修正記録 fixlog.md・fixes.json（新規の記録jsonlなし）。比較対象：現行の reports/equipment/02_KEPCO.md、後継版確認 audit/findings/equipment_KEPCO_successor.md。
- 照合した記録：evidence/hypotheses.jsonl（H-XE-05 v1、H-ALL-E-05 v2 supersedes H-XE-05、H-ALL-EF-05 v3 supersedes H-ALL-E-05。H-ALL-EF-05を置き換える版はない）、evidence/validations.jsonl（V-KEPCO-ER-013 supports、V-ALL-E-008 mixed、V-ALL-EF-005 mixed、V-KRV-E-008 mixed、V-KRV-E-015 inconclusive。hypothesis_id が H-ALL-E-05・H-ALL-EF-05 の検証記録は正本にない＝後継版は未検証）、evidence/claims.jsonl（C-KEPCO-ER-010、C-KEPCO-ER-011、C-KAJIMA-EF-003）、evidence/sources.jsonl（S-KEPCO-ER-002・003：full）、shared/counterexamples.jsonl（K-SOJITZ-ER-001、K-MEC-ER-003）。

| issue | fixer status | recheck result | evidence checked |
|---|---|---|---|
| AUD-EQU-KEPCO-S-01（major） | fixed | confirmed | 事業価値の考察（l.240〜245）：旧文「運用段階の便益は…Kenesに、15年のサービス料という形で帰属する」は W5草稿の記述として引用されるだけになり、運用便益（エネルギー費の削減）は顧客、Kenesにはサービス料（資本・保守・運転管理の対価）と保守・更新・故障の費用リスク、という H-ALL-EF-05 (a)型の読みに改められた。根拠の C-KEPCO-ER-010（電気・ガス等は原則お客さまが用意、削減率 約40%・約10%）と V-ALL-EF-005 の記載と一致し、観測事実表（便益：顧客＝光熱費、Kenes＝15年のサービス料）とも整合。検定結果（l.314〜318）：V-KEPCO-ER-013 の supports は旧版に限定され、中核命題への支持は引き継がないと明記。H-ALL-EF-05 は「登録のみ・後継版への直接の検証記録なし」で台帳と一致。モデル図（l.342〜350）：[COP・エネルギーコスト]→[サービス料] の経路は削除され、→[顧客の光熱費削減]、所有→[Kenesのサービス料]、保全→[Kenesの費用] に改められ、料金と効率の連動は未確認と注記。従属箇所（熱環境 考察1、責任主体 考察3、結論2）も同じ読みで、旧読みの残存は履歴としての引用のみ（grep） |

## 差分の抜き取り確認（3件以上）
1. l.168（熱環境・エネルギー・制御 考察1）：「電気・ガス等は原則として顧客が用意するため（C-KEPCO-ER-010）、運転改善によるエネルギー費の削減は顧客に帰属する（V-ALL-EF-005）」「削減率（約40%・約10%、販売主体の自己申告）」→ C-KEPCO-ER-010 の statement・limitations（販売訴求、算定条件非公開）と一致。W5草稿の「所有者として便益を得る」解釈は撤回され、R&D集中の説明は未確認とされている。新たな誤りなし。
2. l.318（検定結果の補足）：「K-SOJITZ-ER-001 は V-KRV-E-008 で mixed（McClureは所有せずに省エネ成果を保証する中間型）、K-MEC-ER-003 は V-KRV-E-015 で inconclusive（予測3の指標範囲が未確定）」→ 両V記録の verdict と result の要旨に一致。
3. l.314・l.317：「H-ALL-E-05（v2、V-ALL-E-008 mixed）」「後継版の予測1（(a)型ではエネルギー費は顧客負担、料金は定額、成果連動の収益は主要な料金要素として記載されない）」→ H-ALL-E-05 の change_reason と V-ALL-E-008 の verdict、H-ALL-EF-05 の predictions[0] の文言に一致。Kenesの記載は改訂根拠そのもの（標本内）で後継版の検定に数えない、という扱いも V-ALL-EF-005（is_out_of_sample: false）と整合。
4. l.242（参考）：「Kenesの料金体系の詳細と成果連動条項の有無は公開資料では確認していない（C-KEPCO-ER-011の限界と同じく契約書は非公開）」→ C-KEPCO-ER-011 の limitations「契約書は非公開」と一致。

## その他の確認
- 必須見出し（config/report_sections.json equipment_individual の14個）は順序どおり存在。
- 登録のみで未検証の後継版 H-ALL-EF-05 は、事業価値の考察・責任主体 考察3・結論2・構造モデル注記のいずれでも「登録のみ・未検証」と併記され、関西電力の事例で後継版が成立したとは言えないと明記されている。確立した事実としては述べられていない。H-KEPCO-ER-001〜004 の扱い（未検証）は変更されていない。
- 観察：Kenesに「保守・更新・故障の費用リスク」が残るという記述（l.242・l.273・l.385）は、Kenes自身の明示記載ではなく、熱源のKenes所有と運転・保守の提供（C-KEPCO-ER-010）および V-ALL-EF-005・H-ALL-EF-05 の記載（費用リスクの明示は鹿島ESの C-KAJIMA-EF-003）による読みである。台帳の検証記録と矛盾せず、指摘 S-01 が求めた文言どおりなので、指摘にはしない。
- 後継版確認で「限定」とされた H-XE-01（→H-ALL-E-01）・H-XE-03（→H-ALL-EF-03）は指摘行がなく、本文の判定は維持され、改訂の事実だけが「棄却・検証不能・未検証の仮説」に追記された（l.328）。本再検証の範囲外。
- AUTO-SOURCES ブロックの削除は tools/append_source_table.py による再生成を前提としたもので問題なし。
- 新規の問題：なし。

## 判定：pass
