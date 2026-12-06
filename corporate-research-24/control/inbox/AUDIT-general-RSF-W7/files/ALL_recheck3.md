# 再検証記録（最終監査の指摘への修正）｜ALL｜general

- 再検証タスク：AUDIT-general-RSF-W7（opus/xhigh）、2026-12-06。本タスクは報告書・最終監査・後継版確認・修正のいずれにも関与していない。
- 対象：修正版 control/inbox/ALL-general-W7FIX3/files/report.md（→ reports/general/25_ALL.md）、fixlog.md・fixes.json、新規記録 claims.jsonl（C-ALL-GF3-001）、モデルラン RUN-ALL-GF3-01、置換用 RUN-ALL-GF2-03 README。比較対象：現行の reports/general/25_ALL.md（diff 336行）。audit/findings/general_ALL_successor.md は存在しない（統合報告は後継版確認の対象外）。
- 再実行：RUN-ALL-GF3-01 をスクラッチ（/tmp/claude-0/s/525046745842/scratchpad/raw/AUDIT-general-RSF-W7/run1）に複製し run.py を実行。output.txt と完全一致。RUN-ALL-GF-02 の output.txt との差は、住友商事FY2005→FY2006局面の行と、資本事象なしの回復一覧・分母膨張一覧の該当要素だけ。
- 台帳照合：M-SUMITOMO_CORP-GR-035（FY2006総資産8,430,477百万円、total_assets_usgaap）、C-SUMITOMO_CORP-GR-003、C-SUMITOMO_CORP-GR-010、C-KRV-G-011、V-KRV-G-008、validations.jsonl（H-XG-01の9件）、shared/counterexamples.jsonl（総合105件）、audit/issues.csv（AUD-GEN-CHUBU-01・AUD-GEN-EXEO-S-01）、RUN-ALL-GF2-01 output.txt、RUN-ALL-GF2-03 input/・output.txt。

| issue | fixer status | recheck result | evidence checked |
|---|---|---|---|
| AUD-FIN-GEN-02 | fixed | confirmed | RUN-ALL-GF3-01 再実行一致。分母膨張の局面7件・回復3件（伊藤忠FY2017 1.84、鹿島FY2023 1.18、住友商事FY2005 0.82）、資本事象のない回復7件のうち3件が分母膨張。l.196・l.211・l.236・l.244・l.438・l.504・l.588 が出力と一致し、「6件・2件」は残っていない。C-ALL-GF3-001（corrects C-ALL-GF-001）は受け箱にあり、記録訂正の登録は統括への依頼。結論の向きは不変 |
| AUD-FIN-GEN-03 | fixed | confirmed | (a) l.625 の03_CHUBU：AUD-GEN-CHUBU-01 resolved。(b) l.441・l.640：AUD-GEN-EXEO-S-01 resolved。(c) l.647：AUDIT-general-RS-W7 pass_with_minor（general_ALL_recheck2.md あり）。(d) l.26：総合105件（G 67・GR 27・XG 11）すべて revalidated、K-SANKI-GR-002・K-TAKENAKA-GR-001 の独立V（V-KRV3-G-001 mixed、V-KRV3-G-002 contradicts）は status_history と一致。旧値は作成時点と明記 |
| AUD-FIN-GEN-04 | fixed | confirmed | H-XG-01 の検証9件（supports 1・mixed 4・inconclusive 3・contradicts 1）は台帳と一致（l.404）。l.448・l.492・l.503 に V-KRV-G-008 とエクシオ都市インフラの例外（8.47%→6.23%→6.23%→5.93%→6.63%、C-KRV-G-011）を追加。H-ALL-G-05 は未検証のまま |
| AUD-GEN-ALL-RS-01 | fixed | confirmed | 結論5（l.590）：RUN-ALL-GF2-01 linkage の avg_salary×rev_per_emp 残差(a) ρ=+0.20・p=0.3948 と一致し、C-ALL-GF-007→C-ALL-GF2-003 を併記。結論6（l.591）：最大約0.10、C-ALL-GF2-002。【限界】小標本（l.569）は RUN-ALL-GF2-01。README の入力行（validations.csv 442行、is_correction 11件、原記録431件、訂正の対10件）と主結果行（417件、欠損10件、最大0.10、正本のまま0.075）は input/・output.txt と一致 |

## 差分の抜き取り確認（3件以上）
1. l.503（【限界】専門工事の反発k=2の例外）：都市インフラの利益率の推移、「連結の回復は主に通信キャリア」、V-KRV-G-008 の判定（contradicts、K-EXEO-GR-001 は真の反例）は C-KRV-G-011・V-KRV-G-008 と一致。新たな誤りなし。
2. l.404（H-XG-01 の集計）：W4〜W6 の7件（V-TAISEI-GR-008・V-KANDENKO-GR-010・V-TAKASAGO-GR-010 inconclusive、V-SHINRYO-GR-008・V-SANKI-GR-011・V-EXEO-GR-009 mixed、V-KAJIMA-GR-009 supports）に V-ALL-G-011・V-KRV-G-008 を加えて9件。一致。
3. l.26（台帳の規模）：反例105件の内訳とすべて revalidated は 2026-12-06 時点の shared/counterexamples.jsonl と一致。25_ALL は K-SANKI-GR-002・K-TAKENAKA-GR-001 を引用していない（「結論の根拠に使っていない」は正しい）。
4. l.196（表の住友商事行）：+25.6%、6兆7,119億円→8兆4,305億円は C-SUMITOMO_CORP-GR-003・M-SUMITOMO_CORP-GR-035 と一致。ただし「翌FY2007の回復の約91%が総資産の縮小」は C-SUMITOMO_CORP-GR-010 にあり、引用された2記録には91%の記載がない（下記 AUD-GEN-ALL-RSF-01）。

## 新たに見つけた問題
- **AUD-GEN-ALL-RSF-01（minor）**：「約91%」の典拠の誤り。l.196 と C-ALL-GF3-001 は91%を C-SUMITOMO_CORP-GR-003・M-SUMITOMO_CORP-GR-035 に帰属させるが、91%は C-SUMITOMO_CORP-GR-010（推論、RUN-SUMITOMO_CORP-GR-01）にある。l.84・l.367 の既存の記述も同じ帰属。値は台帳で裏付けられ、結論は変わらない。
- **AUD-GEN-ALL-RSF-02（minor）**：l.523 の「訂正記録10件」は、RUN-ALL-GF2-03 の入力（訂正記録11件、訂正の対10件）および今回書き直した README と食い違う。結果の値には影響しない。

## その他の確認
- 必須見出し（config/report_sections.json general_ALL の9個）は順序どおり存在する。
- 登録のみで未検証の仮説（H-ALL-G-01〜06）は、未検証または登録のみと明示されている。確立した事実として述べる箇所はない（H-ALL-G-01：結論3「登録のみで未検証」、H-ALL-G-05：l.404・l.448「未検証」）。
- AUTO-SOURCES ブロックの削除は、tools/append_source_table.py による再生成を前提としたもので問題ない。AUDIT-STATUS ブロックは残っている。
- 冒頭の状態行は「再検証待ち」で、本再検証の結果は統括が反映する事項である。

判定：**pass_with_minor**
