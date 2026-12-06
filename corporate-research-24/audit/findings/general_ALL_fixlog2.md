# 修正記録（後継版確認）｜ALL｜general

- 修正タスク：ALL-general-W7FIX2（opus/high）、2026-12-06。対象：reports/general/25_ALL.md（W7修正版）。根拠の指摘：独立の再検証 AUDIT-ALL-general-R-W7（audit/reviews/general_ALL_recheck.md、pass_with_minor）が起票した minor 6件（owner ALL-general-W7FIX）。
- 本タスクは報告書の作成・監査・再検証・後継版確認のいずれにも関わっていない。新規の資料・指標は登録していない（reviews.jsonl の追加は不要）。原典の再取得はしていない（数値はすべて正本台帳と正本のモデルランから再計算した）。
- 追加記録：C-ALL-GF2-001〜003、V-ALL-GF2-001（H-HVC-G-002。作成は XFER-general-HVC-W2 で本タスクは独立）、RUN-ALL-GF2-01〜03。後継仮説 H-ALL-G-01〜06 は検証していない（登録のみ・未検証の扱いを維持）。
- 後継版確認：本稿の仮説に関する個別の後継版確認（audit/findings/general_ALL_successor.md）はない。集約 shared/models/general_successor_check.md の結果（63対・影響なし25・限定37・結論に影響1）を、本稿の依存関係の節と限界6に事実として追記した。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs | status |
|---|---|---|---|---|---|
| AUD-ALL-GEN-R-01 | minor | 三機FY2024の期首受注残/売上を「台帳になし」とし（正本 RUN-SANKI-GR-01 [1] に0.79）、受注残の厚い年を3年として「予測2は3局面中1つで成立」とした。FY2021（0.73）の扱いがなかった | 共通構造と固有構造（共通構造4【考察】：FY2021〜FY2025の5年とも厚い年、FY2023・FY2024は量と価格がともに上昇、FY2021・FY2025は価格のみ、FY2022は両方低下。FY2021はFY2020基準で計算し収益認識基準の変更年と明記）；横断仮説・検証・反例（還元反例表 K-SANKI-GR-001 行を「5年中2年」に、H-ALL-G-06 の形成時の不備を2年に。反証条件は発動しないことを明記）；訂正した記録の表；統合モデル（人員） | RUN-ALL-GF2-02、RUN-SANKI-GR-01、C-ALL-GF2-001（C-ALL-GF-005 の訂正）、V-ALL-GF2-001（V-ALL-GF-005 の訂正、mixed 不変）、M-HVC-G-023、M-HVC-E-087、M-HVC-G-082、M-SANKI-G-013、M-SANKI-G-014、C-SANKI-GR-015 | fixed |
| AUD-ALL-GEN-R-02 | minor | 年度関数 fy('2026-04')=2026 と「年度≥2026を除外」の規則で、三機の女性管理職比率 M-SANKI-G-077（2026年4月の実績2.3%）を落とし、マトリクスを「台帳になし」、HVC中央値を3.5（1社）としていた | 企業別・業界別マトリクス（三機の女性管理職比率 2.3、時点の注記、HVC中央値2.9〈2社〉）；価値連鎖と組織・人材（連関：女性管理職比率×本体人員シェア 全体−0.71〈n=20、q=0.044〉・クラスタ内−0.19、給与×女性管理職比率 +0.62〈q=0.066〉、他の対のp・qの更新。Bonferroni・FDRの集合は不変） | RUN-ALL-GF2-01（fy() のみ変更、4月1日・4月時点の値を前年度に帰属）、M-SANKI-G-077、M-TAKASAGO-G-092、C-ALL-GF2-003（C-ALL-GF-007 の訂正） | fixed |
| AUD-ALL-GEN-R-03 | minor | 「支持指数の変化は最大約0.13」はランの出力で裏付けがない（RUN-ALL-GF-03 で最大0.101）。マージ後に README の手順で再生成すると訂正記録と原記録を二重に数える | 統合モデル・限界・感度（【検証】重みの代替スキーム：原記録431件・417件、訂正の対10件の自動抽出、MC4行を9件・+0.22/+0.12/+0.12 に更新、考察1を「最大約0.10（訂正後MC4・W1）、正本のままで0.075」に訂正） | RUN-ALL-GF2-03（extract.py が shared/record_corrections.md と method「corrects V-…」から訂正の対を抽出、run.py が訂正記録を集計から外す）、C-ALL-GF2-002（C-ALL-GF-008 の訂正）、V-SOJITZ-GF-001 | fixed |
| AUD-ALL-GEN-R-04 | minor | 見通し1が「調整後の比率が40.5%以上なら支持とは数えない」という条件付きの規則を残し、新規の反例節・V-ALL-GF-002・旧fixlogの「どちらにも数えない」と食い違っていた | 統合モデル・限界・感度（【条件付き見通し】1：結果がどちらでも、調整後の比率がどちらでも、H-KEPCO-GR-02 予測2の支持例・反例に数えない。比率と調整後の比率は観測として併記するのみ）。新規の反例節・V-ALL-GF-002 の記述と一致 | V-ALL-GF-002、C-ALL-GF-002、C-KAJIMA-GR-008 | fixed |
| AUD-ALL-GEN-R-05 | minor | 検証の要点3が兼松（K-KANEMATSU-GR-002）を定義由来の3件に数え、考察4・結論4（H-XG-03・H-HVC-G-009・H-XG-01）と食い違っていた | 横断仮説・検証・反例（【検証の要点】3：定義由来は K-TAKASAGO-GR-001・002 の2件と、考察4では新菱 K-SHINRYO-GR-001 を加えた3件。兼松は投資的支出と営業CFの比較〈予測2〉で生じたもので定義の不一致ではないと明記） | K-TAKASAGO-GR-001、K-TAKASAGO-GR-002、K-SHINRYO-GR-001、K-KANEMATSU-GR-002、V-ALL-G-001 | fixed |
| AUD-ALL-GEN-R-06 | minor | 大成の自己株式取得を「FY2022・FY2024」と要約し、FY2023（約200億円）・FY2025（約780億円）の取得を落としていた | 歴史的全期間と最新年度（低下局面の表の大成行：毎期の取得、局面内の計約2,301億円、純資産が減ったのはFY2022・FY2024）；横断仮説・検証・反例（新規の反例：大成、年次の支出額を列挙し、戻す額を局面内の全額に）；統合モデル・限界・感度（限界〈低下の経路〉、見通し2：分母膨張をFY2023・FY2025に、毎期の取得を明記） | C-ALL-GF-003（S-TAISEI-G-001 連結CF：50,007／20,010／82,071／77,968百万円、計230,056百万円） | fixed |

## 付記
- RUN-ALL-GF2-01 は置換検定の乱数列が変わるため、女性管理職比率を含まない対の p・q も小さく動く（例：ROE×株価CAGR p=0.0018・q=0.044）。本文は本ランの値に揃え、集合（Bonferroni 1対、FDR q<0.10 の7対）が不変であることを明記した。
- RUN-ALL-GF2-03 の入力スナップショットは `--extra control/inbox/ALL-general-W7FIX2/validations.jsonl` で V-ALL-GF2-001 を含めて生成した（判定 mixed のため出力は --extra なしと同一であることを確認）。
- 記録訂正の依頼（統括）：C-ALL-GF-005→C-ALL-GF2-001、V-ALL-GF-005→V-ALL-GF2-001、C-ALL-GF-007→C-ALL-GF2-003、C-ALL-GF-008→C-ALL-GF2-002 を shared/record_corrections.md に追記すること。V-ALL-GF-005 の行が一覧に入ると、RUN-ALL-GF2-03 の抽出は連鎖 V-ALL-G-010→V-ALL-GF-005→V-ALL-GF2-001 を最後の訂正記録に解決する。
