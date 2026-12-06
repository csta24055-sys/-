# 再検証記録（後継版確認の修正）｜EXEO｜general

- 再検証タスク：AUDIT-general-RS-W7（opus/xhigh）、2026-12-06。本タスクは報告書・後継版確認・修正のいずれにも関与していない。
- 対象：修正版 control/inbox/EXEO-general-W7FIX2/files/report.md（→ reports/general/24_EXEO.md）、修正記録 fixlog.md・fixes.json（新規の記録jsonlなし）。比較対象：現行の reports/general/24_EXEO.md、後継版確認 audit/findings/general_EXEO_successor.md。
- 照合した記録：evidence/hypotheses.jsonl（H-XG-01 v1、H-ALL-G-05 v2 supersedes H-XG-01、H-HVC-G-002、H-ALL-G-06）、evidence/validations.jsonl（V-EXEO-GR-009、V-ALL-G-011、V-KRV-G-008）、evidence/claims.jsonl（C-ALL-G-005、C-KRV-G-011）、shared/counterexamples.jsonl（K-EXEO-GR-001のstatus_history、K-SHINRYO-GR-001、K-XG-010）、shared/transfers.jsonl（X-XG-020）。H-ALL-G-05・H-ALL-G-06を対象とする検証記録は正本にない（未検証）。

| issue | fixer status | recheck result | evidence checked |
|---|---|---|---|
| AUD-GEN-EXEO-S-01（major） | fixed | confirmed | 交絡の項（l.326）はV-KRV-G-008・C-KRV-G-011のセグメント分解（セグメント内▲1.77pt・構成▲0.17pt、SS比率26.0→30.4%、都市インフラ8.47→6.23%）で更新、数値は台帳と一致。仮説の系譜にH-ALL-G-05（未検証）を追加。検証結果の要点は「初期の圧縮は後継版の予測内、例外となりうるのはk=2反発の欠如」と読み替え、都市インフラ6.23/6.23/5.93/6.63%・通信キャリア8.36/9.13%がC-KRV-G-011と一致。V-KRV-G-008の指摘は後継版予測3の判定ではなく後継版は未検証、と明記。構造モデル・将来像4・結論も同じ読み。「例外候補」「独立再検証は未了」の残存なし |
| AUD-GEN-EXEO-R-01（minor） | fixed | confirmed | K-EXEO-GR-001：returned（統括、19:48:52）→revalidated（XFER-general-W7K、V-KRV-G-008、20:01:42）。本文l.358の台帳状態の記述は現状と一致し、出典節の依頼項は「完了」（l.482）。指摘の推奨文言（returned）は指摘後の遷移で古くなったため、採用しなかった判断は妥当 |

## 差分の抜き取り確認（3件以上）
1. l.357：都市インフラFY2022〜FY2025の利益率と通信キャリアFY2024〜25の利益率、「発見者のmixedより強い不成立」→C-KRV-G-011・V-KRV-G-008と一致。新たな誤りなし。
2. l.355：後継版は予測1を「2年累計低下の中央値：総合建設5社＞専門工事5社」と「単体の低下≥連結」に置き換えた→H-ALL-G-05の予測1・2と一致。EXEO −1.20pt（C-ALL-G-005：6.39→5.19%）、新菱単体−2.66ptも一致。
3. l.363（付随修正）：H-HVC-G-002→H-ALL-G-06、反証条件から境界変更を除外、対象は空調3社→H-ALL-G-06の記録と一致。K-XG-010（単体売上−5.1%・単体人員−8.2%、理由未開示）に照らし「境界変更によらない場合に限って例外、未確定」は正しい。
4. l.402（共通モデルとの差）：「改定力rは顧客の価格決定力と契約単位の残余リスクに依存するとみられるが推論」と明示され、仮説を確立した事実として述べていない。

## その他の確認
- 必須見出し（config/report_sections.json general_individual の13個）は順序どおり存在。
- 登録のみで未検証の仮説（H-ALL-G-05、H-ALL-G-06）は、いずれも「未検証」と併記され、確立した事実として述べられていない。旧版H-XG-01の「EXEOへの適用部分は反証」は独立再検証V-KRV-G-008（contradicts）の判定の引用である。
- AUTO-SOURCES ブロックの削除は tools/append_source_table.py による再生成を前提としたもので問題なし。
- 新規の問題：なし。

## 判定：pass
