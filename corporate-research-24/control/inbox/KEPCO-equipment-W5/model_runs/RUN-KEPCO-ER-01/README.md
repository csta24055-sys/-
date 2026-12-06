# RUN-KEPCO-ER-01｜関西電力グループ内の空調・蓄熱知識の所在（J-STAGE所属件数）
作成 KEPCO-equipment-W5・2026-12-06。資料 S-KEPCO-ER-001。
- query_jstage.py：J-STAGE検索API（service=3）を所属10名義×全文語7種×期間（2015〜2025、2026）で照会し totalResults を記録（input_jstage_counts.csv）。選択した5組の題名一覧（著者名は保存しない）を input_jstage_titles.csv に保存。
- run.py：所属別の空調比率、蓄熱論文に占める「需給調整」比率、題名の年別件数を output.json に出力。
- 限界：所属は文字列一致（「関西電力」は子会社名を一部含み得るが「関西電力送配電」の空調は0件）。共著・出向の区別不可。2026年は学会大会論文の収録遅れがあり暫定値。題名のみで本文は未読。件数は規模で正規化していない。
