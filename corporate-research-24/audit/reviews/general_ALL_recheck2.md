# 再検証記録（後継版確認の修正）｜ALL｜general

- 再検証タスク：AUDIT-general-RS-W7（opus/xhigh）、2026-12-06。本タスクは報告書・監査・修正のいずれにも関与していない。
- 対象：修正版 control/inbox/ALL-general-W7FIX2/files/report.md（→ reports/general/25_ALL.md）、fixlog.md・fixes.json、新規記録 claims.jsonl（C-ALL-GF2-001〜003）・validations.jsonl（V-ALL-GF2-001）、モデルラン RUN-ALL-GF2-01〜03。比較対象：現行の reports/general/25_ALL.md。audit/findings/general_ALL_successor.md は存在しない（本稿個別の後継版確認はなく、修正記録もその旨を記す）。
- 再実行：RUN-ALL-GF2-01〜03をスクラッチ（/tmp/claude-0/s/525046745842/scratchpad/raw/AUDIT-general-RS-W7/model_runs）に複製し、各extract.pyで正本台帳から入力を再生成（RUN-ALL-GF2-03は--extra V-ALL-GF2-001）→run.py。3本とも入力・output.txt（RUN-ALL-GF2-03はsensitivity.csvも）が提出物と一致。

| issue | fixer status | recheck result | evidence checked |
|---|---|---|---|
| AUD-ALL-GEN-R-01 | fixed | confirmed | RUN-ALL-GF2-02再実行一致。受注残比FY2020〜FY2025はRUN-SANKI-GR-01 [1]（0.72/0.73/0.79/0.85/0.79/0.83、平均0.69）と一致。FY2020入力M-HVC-G-023・M-HVC-E-087・M-HVC-G-082は台帳と一致。量と価格がともに上昇はFY2023・FY2024の2年、予測2は5年中2年。FY2021は収益認識基準の変更年と明記。H-ALL-G-06は反証条件不発動・未検証と明記。「台帳になし」「3局面」の残存なし |
| AUD-ALL-GEN-R-02 | fixed | confirmed | RUN-ALL-GF2-01再実行一致。旧ランとの差はSANKI女性管理職比率2.3（M-SANKI-G-077）の1セルとHVC中央値3.5（1）→2.9（2）のみ。連関−0.71（n=20、q=0.044）、クラスタ内−0.19（p=0.42）、+0.62（n=20、q=0.066）、FDR・Bonferroniの集合不変を linkage.csv で確認 |
| AUD-ALL-GEN-R-03 | fixed | confirmed | RUN-ALL-GF2-03再実行一致。sensitivity.csvからW1〜W3とW0の差の最大を再計算：訂正後0.102（MC4、W1）、正本のまま0.075（MC4、W2）で本文と一致。訂正の対10件を自動抽出し訂正記録を集計から外す規則を確認（原記録431件）。表のMC1〜MC8の値は出力（判定=corr）と一致 |
| AUD-ALL-GEN-R-04 | fixed | confirmed | 見通し1は「結果・調整後比率がどちらでも支持例・反例に数えない」に一本化され、新規の反例節・V-ALL-GF-002と一致 |
| AUD-ALL-GEN-R-05 | fixed | confirmed | 要点3は定義由来をK-TAKASAGO-GR-001・002の2件とし、兼松（K-KANEMATSU-GR-002、H-TRS-G-07）は予測2の比較による反例と明記。考察4（H-XG-03・H-HVC-G-009・H-XG-01）・結論4と一致 |
| AUD-ALL-GEN-R-06 | fixed | confirmed | C-ALL-GF-003：50,007＋20,010＋82,071＋77,968＝230,056百万円（約2,301億円）、純資産減はFY2022・FY2024、総資産増FY2023 +28.1%・FY2025 +11.8%。表・新規の反例・限界・見通し2が一致 |

## 差分の抜き取り確認（3件以上）
1. l.254（共通構造4【考察】）：FY2021前年比（売上/人−0.7%、経常利益率+0.77pt）はRUN-ALL-GF2-02出力と一致。新たな誤りなし。
2. l.307〜311（連関）：ROE×株価CAGR p=0.002・q=0.044、クラスタ内+0.51（p=0.034）、利益率×株価CAGR クラスタ内p=0.0014・q=0.046、(b) p=0.004・q=0.12、Bonferroni通過対 p=0.0005 は RUN-ALL-GF2-01 の linkage.csv と一致（丸め）。
3. l.540（考察1）：「最大約0.10（訂正後のMC4、W1。正本のままでは0.075）」「MC4 9件・W0 +0.22（旧10件・+0.10）」は出力と一致。
4. l.411（新規の反例・大成）：年次の自己株式取得額と合計はC-ALL-GF-003と一致。

## 新たに見つけた問題
- **AUD-GEN-ALL-RS-01（minor）**：結論5（l.586）・結論6（l.587）が、本稿の訂正記録表で訂正済みとしたC-ALL-GF-007・C-ALL-GF-008をそのまま引用している（C-ALL-GF-008のstatementには誤りの「最大約0.13」が残る）。【限界】小標本（l.565）は「RUN-ALL-GF-01の連関」のまま。RUN-ALL-GF2-03 READMEの入力行（「抽出時点432件」「本タスクの訂正記録V-ALL-GF-002・004・006・007・008」）は本ランの入力と異なり、旧主結果の「最大約0.13」が但し書きつきで残る。結論の文言は新ランの出力と矛盾しないため結論は変わらない。

## その他の確認
- 必須見出し（config/report_sections.json general_ALL の9個）は順序どおり存在。
- 登録のみで未検証の仮説（H-ALL-G-01〜06）は結論冒頭で仮説と明示され、H-ALL-G-06・H-ALL-G-05は本文・見通しで未検証または条件付きの見通しとして述べられている。確立した事実として述べる箇所は見当たらない。
- 観察（起票せず、既存の扱い）：V-ALL-GF2-001は原記録V-ALL-G-010・V-ALL-GF-005と同じくis_out_of_sample=trueだが、データ期間FY2020〜FY2025のうちFY2021〜FY2022はH-HVC-G-002 v2の形成（RUN-HVC-G-03）に使われ、予測2の対象はFY2026〜である。MC6の「標本外のみ」列の解釈には注意が要る。
- AUTO-SOURCES ブロックの削除は tools/append_source_table.py による再生成を前提としたもので問題なし。

## 判定：pass_with_minor
