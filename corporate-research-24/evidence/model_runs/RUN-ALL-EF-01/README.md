# RUN-ALL-EF-01 台帳スナップショットの取り直しと、検証の重みづけ感度・自社当てはめ・棄却仮説の再集計

- 作成：ALL-equipment-W7FIX（2026-12-06）。統合監査 AUD-ALL-EQU-08・11・12 への対応。RUN-ALL-E-01 の後継（RUN-ALL-E-01 自体は変更しない）。
- 目的：(1) W7FIX の訂正記録がマージされた後の正本から設備層の記録を抽出し直す。(2) RUN-ALL-E-01 と同じ集計を再実行する。(3) 感度の方式が S0 と同一になる場合を明示し、検証者の独立性を変える方式 S6（当該社の担当タスク以外による検証のみ）を加える。(4) H-XE-01 の自社当てはめ件数、棄却・検定不能の仮説、会社固有仮説への反証判定のクラスタ×主題表、W7 スナップショットに無かった訂正記録を出力する。

## 入力の再構築（抽出スクリプト）
```
python3 snapshot.py /home/user/-/corporate-research-24      # RUN-ALL-E-01 と同一のコード。input_*.jsonl を正本から再生成
python3 tech_matrix.py --snapshot /home/user/-/corporate-research-24
python3 extract_fix.py /home/user/-/corporate-research-24  # input_hyp_text.jsonl・input_validation_text.jsonl・input_correction_claims.jsonl
```
- 取り直し時点（2026-12-06、本タスク実行時）の件数：資料1,434、主張1,814、指標2,521、仮説241、検証490、反例91。W7 時点（資料1,399、主張1,716、仮説233、検証449、反例90）との差は、W7FIX・W7K の訂正記録・再検証と W7 統合自身の記録（V-ALL-E-*、H-ALL-E-*、K-ALL-E-001）である。
- `input_correction_claims.jsonl` の `in_w7_snapshot` は、正本の RUN-ALL-E-01/input_claims.jsonl（W7 の凍結）に同じIDがあるか。

## 実行
```
python3 run.py        # RUN-ALL-E-01 と同一の集計（output.txt・output.json・output_company_matrix.csv）
python3 tech_matrix.py
python3 run_fix.py    # output_fix.txt・output_fix.json
```

## 主な結果（output_fix.txt）
- 感度：H-XE-01〜05 で S1（標本外のみ）と S5（読めない資料のみを除外）は、V-ALL-E-* を除いた集計で S0 と同一（H-XE-03 の S1 を除く）。実質的に異なる方式は S0・S2・S3・S4 の4つで、S3 も H-XE-02・04・05 では S0 と同一。
- S6（当該社の担当タスク以外の検証のみ）：H-XE-01 は V-ALL-E-* を除くと n=2・支持比率0.50（全検証 S0 は n=21・0.88）。H-XE-03 は n=4・0.25、H-XE-04・05 は n=1・0.50、H-XE-02 は n=0。
- H-XE-01 の検証23件のうち20件は当該社の設備層 W5 担当による自社への当てはめ（支持16・混合3・未決1）。残る3件（V-ALL-E-006、V-KRV-E-001、V-KRV-E-006）はいずれも混合。
- 棄却6件・検定不能3件の一覧、会社固有仮説への反証判定のクラスタ×主題表（主題は仮説本文の語による粗い符号化）。
- 設備層の訂正主張（*-EF-*）81件のうち78件は W7 スナップショットに無かった。

## 限界
- S6 の「当該社の担当タスク」は provenance_task の先頭の会社IDと仮説の company_ids の一致で判定した。会社担当が他社の記録だけを使った検証も自社タスクとして数える。
- 主題の符号化は語の出現順による機械的な割当てで、仮説の主命題を正確に表さない場合がある（other に落ちる仮説がある）。
- 取り直しは並行マージ中に行ったため、統括のマージ時点の正本とは件数が異なりうる。
