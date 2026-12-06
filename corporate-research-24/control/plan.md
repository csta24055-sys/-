# 統括計画 v1（2026-12-06 作成、実測に基づき更新）

## 1. 実行環境（実測）
| 項目 | 実測結果 |
|---|---|
| 統括 | Claude Code リモート環境、統括セッションモデル claude-opus-5-5（推論設定はセッション既定、ターン単位では変更不可） |
| ワーカー | Workflow サブエージェント（1ワークフローあたり同時2体、総数上限1000）。モデル指定 opus/sonnet/haiku、effort low〜max を個別指定可 |
| 検索・取得 | WebSearch・WebFetch（ワーカーで利用可を実測確認）、curl（プロキシ経由）、pdftotext、Python(bs4, pypdf, pdfminer, pandas) |
| 取得可 | EDINET書類PDF（disclosure2dl.edinet-fsa.go.jp）、JPX/TDnet PDF、国会会議録API、J-STAGE、CiNii Research、法人番号公表サイト、gBizINFO、e-Stat、多数の企業公式サイト、Yahoo Finance チャートAPI |
| 取得不可/不安定（実測） | 東京電力HD・関西電力（Akamai 403）、中部電力（接続不能）、高砂熱学工業（接続リセット/WebFetch 503）、EDINET閲覧画面（403）、EDINET API（要キー）、Wayback（curl不可）、Google Patents（503）、NDLサーチ（429） → EDINET PDF・JPX・報道・学術・行政資料で代替、取得不能は blockers として記録 |
| 利用枠 | 週次利用率（パーセントポイント）は本環境から**観測不能**。推定値は記録しない。代理指標としてワークフロー完了通知の `subagent_tokens` とエージェント数を `control/resource_log.csv` に記録 |

## 2. モデル・推論設定の割当（RUNBOOK §2 / run_policy.json）
| 工程 | 意図 | 実設定 |
|---|---|---|
| 初期統括・設計・マージ | Opus 5.5 Ultra High | 統括セッション（Opus 5.5、セッション既定） |
| 収集・全文査読・事実抽出・独立初期考察（W1） | 調査向け/Medium | Sonnet 5.5 / effort medium |
| 仮説構築・転用検証・反証（W2–W4）、個別報告書・構造モデル（W5–W6） | Opus 5.5 High | Opus 5.5 / effort high |
| 独立監査・横断統合・最終統括（W7） | Opus 5.5 Ultra High | Opus 5.5 / effort xhigh（"Ultra High" の正確な設定は存在しないため、予約扱いの max を除く最上位を採用） |
| W1初期仮説 | — | W1ワーカーが「candidate」として事前登録。正式登録・検証は W2–W4 の Opus high が実施（考察・仮説は High 方針を維持） |

## 3. 作業単位と波
- **W0**（完了）：取込み、独立監査（指摘34件→全件是正記録）、ツール整備（merge/freeze/check/tests）、市場データ共通取得（RUN-CORE-MARKET-001）。
- **W1**：会社×層 48単位（`<ID>-<layer>-W1`）。法人同定（総合＝提案、設備＝独立照合）、収集計画、資料収集・査読、主張・数値、領域記録（総合14・設備6）、独立初期考察（凍結）、候補仮説。受け箱→`merge_inbox.py`→凍結→コミット。各層は相互に読まない。
- **W2–W4**：クラスタ別転用検証（PWR, TRG, TRS, RED, GCN, HVC, EIC × 2層＝14単位）→ 層別異業種横断（2単位）。仮説の正式登録、事前予測と反証条件、未使用期間/他社データ検証、反例の発見元への還元（K-ID）、モデル実行（`evidence/model_runs/`）。
- **W5–W6**：個別報告書48本＋企業構造モデル（Opus high）。W1–W4の正本のみを使い、反例・棄却を反映。
- **W7**：独立監査（報告書作成者と別エージェント、Opus xhigh）→ 修正 → 横断統合2本（Opus xhigh）→ 統合監査 → final 検査・集計・チェックポイント。

## 4. 並列度
1ワークフロー同時2体の制約下で、W1は層×半数の4ワークフローを並行（最大8体同時）。小バッチ（最初の結果を確認してから全量）ではなく、W1は同型タスクのため一括起動し、最初の完了分のマージ検査で手順不良を検出したら残りを修正再投入する。

## 5. 資源配分（代理指標：subagent_tokens）
週次割合が観測不能なため、計画上の上限を代理指標で置く：全体約 250M subagent_tokens（キャッシュ読取含む総量）。
- W1 ≈ 45%、W2–W4 ≈ 12%、W5–W6 ≈ 18%、W7（監査・統合・最終統括）≥ 25%（留保）。
- W1 完了時点で実績を記録し、超過していれば W2–W6 の単位を統合・縮小して W7 留保を優先。利用量自体を目標にしない。
- 最低限の公平性：全48単位に同一の最低要件（下記）を課し、余力は矛盾・欠測・情報価値の高い箇所（非上場5社の境界、事故・不祥事、長期時系列、設備事業の実在性）に再配分。

## 6. 最低要件（W1）
総合：最新有価証券報告書（または非上場の場合は代替一次資料）＋約10年前の資料、沿革/社史、経営計画/統合報告、役員経歴、人的資本・採用資料、外部独立資料（国会・行政・学術・報道のいずれか）を含む。設備：技術資料（技報/学会論文/特許/事例）、エネルギー・排出・WLC関連開示、設備関連組織・職務資料、設備との接続が無い場合はその調査範囲と結論。

## 7. 停止条件・再開
予算超過の兆候（代理指標が計画上限の90%）、外部要因による反復失敗、重大な正本不整合で停止し、`control/checkpoint.md` に実績・未完了・再開コマンドを記録。各波の終わりにマージ→check→コミット→プッシュ。

## 実行中の環境修正（記録）
- 2026-12-06 W1中：pdftotext が日本語PDFで "Missing language pack for 'Adobe-Japan1'" となり抽出不能だったため、統括が `apt-get install -y poppler-data` を実施し解消（以後のワーカーは pdftotext -layout を利用可能）。それ以前のW1ワーカーは pypdf/pdfminer で代替抽出（表の列崩れの可能性を各 blockers に記録）。
- 共有スクラッチ領域の `gen/` を複数ワーカーが共用し生成スクリプトが上書きされた事例（TAKASAGO-general-W1 申告、成果物影響なし）。以後のワーカーは自タスクの raw ディレクトリのみを使用するよう指示。

## 5a. 資源配分の再基準化（W1実測後、2026-12-06）
- **代理指標の定義訂正**：ワークフロー完了通知の `subagent_tokens` は「入力＋出力＋キャッシュ書込」でありキャッシュ読取を含まない（照合：probe 通知 82,487 ／ 記録集計 83,903）。§5 の「約250M（キャッシュ読取含む）」は実測前の仮置きで単位が不整合だったため撤回する。
- 以後の代理指標は `tools/usage_proxy.py`（サブエージェント記録をAPIメッセージID単位で重複排除して集計）→ `control/usage_proxy.csv`。主指標 `cost_weighted = 入力 + 1.25×キャッシュ書込 + 0.1×キャッシュ読取 + 5×出力`（トークン単価の相対比のみ。モデル間の単価差は適用しないため Opus 工程は相対的に過小評価される点に留意）。週次パーセントポイントへの換算は観測不能のため行わない。
- W1実測（43/48体時点）：cost_weighted ≈ 34.2M、通知相当 7.6M、キャッシュ読取 179M。完了時見込み ≈ 39M。
- 改定エンベロープ（cost_weighted、合計 ≈110M）：W1 ≈ 39M（35%）／W2–W4 ≤ 14M（13%）／W5–W6 ≤ 30M（27%）／W7 ≥ 27M（25%、留保）。停止条件：累計が 99M（90%）に達した時点で新規起動を止め checkpoint を保存。
- 効率化：W5 前に統括が会社×層ごとの証拠パック（`shared/packs/<ID>_<layer>.md`、正本台帳からの機械生成）を作り、執筆者のツール呼出し回数を削減する。
- 薄い単位（資料数 < 10：MARUBENI-general 6、SUMITOMO_CORP-general 7、SUMITOMO_CORP-equipment 6、KANEMATSU-equipment 4、KEPCO-equipment 7、CHUBU-general 8、KANEMATSU-general 8、SOJITZ-general 9、SANKI-equipment 9、TOYOTA_TSUSHO-equipment 9）：独立した補充収集波は設けず、W2 クラスタ検証者の追加証拠と、W5 執筆時の限定補充（上限 25 呼出し、W1 の blockers を明示）で対応する。初期考察は凍結済みのため、補充証拠は凍結後の別記録として扱う。

## 5b. W1B 補充収集波（2026-12-06 追加）
- 原因：W1 後半で WebSearch の共有利用枠が枯渇し（ワーカー申告「200回/ターン」）、12単位で最新/約10年前の有報または外部独立資料が欠落（audit/issues.csv W1-ACC-01）。
- 対応：W1B（Sonnet/medium、`<ID>-<layer>-W1B`、名前空間 `<ID>-G2`/`<ID>-E2`）。凍結済み初期考察は変更せず、凍結後の証拠追加のみ。WebSearch は1体12回まで、Exa 検索を代替手段とし、検索要約は出典にしない（原本を開いて登録）。第三者の EDINET 索引（yuhodb 等）は書類ID探索にのみ使い、引用は EDINET 原本 PDF。
- 対象（第3バッチ TOBU_REAL_ESTATE-E/G、第4バッチ OBAYASHI-G/TAKENAKA-G を追加）：MISI-E, KANEMATSU-E, EXEO-G, TAISEI-G, SUMITOMO_CORP-E, KEPCO-E, ITOCHU-G, MEC-E, MJD-E, TAKENAKA-E, MARUBENI-G, SUMITOMO_CORP-G。W5 の限定補充（THIN）は W1B 対象外の薄い単位（CHUBU-G, KANEMATSU-G, SOJITZ-G, SANKI-E, TOYOTA_TSUSHO-E）に限定。
- W2 の順序：W1B 対象が属するクラスタ層（TRS-E, TRG-E, EIC-G, GCN-G, RED-E）は W1B マージ後に起動。既に起動済みの W2（PWR-E, TRG-G）が参照できなかった補充証拠は W4 横断検証と W5 の起点再検証で扱う。
- 層独立性の露出（正本台帳の全文grepで他層の表題行が表示された3件）は audit/issues.csv W1-IND-01〜03 に記録。以後は層別証拠パックで正本の全文grepを不要化。
