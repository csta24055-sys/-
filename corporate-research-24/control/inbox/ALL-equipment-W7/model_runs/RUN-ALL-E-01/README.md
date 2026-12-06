# RUN-ALL-E-01 台帳スナップショットと会社×変数・クラスタ×構造の行列、検証の重みづけ感度

- 作成：ALL-equipment-W7（2026-12-06）。設備層（equipment）の24社横断統合用。
- 目的：(1) 正本台帳から設備層の記録を抽出して凍結し、(2) 会社×変数の行列（引用資料数・独立原典系統数・読める資料比・一次資料比・索引/メタ資料比・主張数・事実比・タグ別主張数・検証判定・反例数）とクラスタ×構造の行列を作り、(3) 横断仮説の検証判定を証拠の重みづけ方式6種で再集計して方向の安定性を確かめる。

## 入力（来歴）
- `snapshot.py <repo_root>` が正本 `evidence/sources.jsonl`・`evidence/claims.jsonl`・`evidence/metrics.jsonl`・`evidence/hypotheses.jsonl`・`evidence/validations.jsonl`・`shared/counterexamples.jsonl` から設備層の記録（設備主張とその参照先、設備名前空間の指標）を抽出し、`input_*.jsonl` に保存する。スナップショット時点の件数：資料1,399、主張1,716、指標2,402、仮説233、検証449、反例90（並行マージ中のため、統括マージ時点の正本とは件数が異なりうる）。
- 主張の `tags` が文字列の記録はカンマで分割して扱う。

## 実行
```
python3 snapshot.py /home/user/-/corporate-research-24   # 入力の再取得（任意）
python3 run.py                                            # input_*.jsonl から output.* を生成
```

## 技術×会社の行列（第2部）
```
python3 tech_matrix.py --snapshot /home/user/-/corporate-research-24   # 主張本文の再取得（任意）
python3 tech_matrix.py                                                  # input_claim_statements.jsonl から生成
```
設備層の主張（layer=equipment）の本文に技術群の語（蓄熱、地域冷暖房・熱供給、エネルギーサービス、ヒートポンプ・熱源、BEMS・EMS、ZEB・BEI、データセンター冷却、クリーンルーム・生産施設、LCA・カテゴリ11、冷媒、再エネ・調達属性、保守・維持管理）が現れる件数を会社別に数え、`output_tech_matrix.csv` と例示IDつきの `output_tech_matrix.json` に出力する。語の出現は主張の主題の粗い代理で、記述の多寡は各社担当の収集方針にも依存する（技術の重要度ではない）。

## 出力
- `output_company_matrix.csv`：24社×20列の会社×変数行列。
- `output.json` / `output.txt`：クラスタ平均、仮説別・方式別の支持比率。
- `output_tech_matrix.csv` / `.json`：技術×会社の主張件数（第2部）。

## 感度の方式
支持=1、混合=0.5、反証=0、未決は分母から除外。S0 全検証、S1 標本外のみ、S2 独立原典（読める・重複でない・独立性2以上）を参照する検証のみ、S3 読める一次資料を参照する検証のみ、S4 参照資料の信頼性×独立性で重みづけ、S5 読めない資料のみに依拠する検証を除外。

## 主な結果
- 一次資料比のクラスタ平均：PWR 0.61、TRG 0.39、TRS 0.34、RED 0.45、GCN 0.56、HVC 0.64、EIC 0.60。索引/メタ資料比はPWR 0.17、TRS 0.15、他は0.07〜0.09。
- 横断仮説の支持比率（6方式の範囲）：H-XE-01 0.92〜0.94（n=19）、H-XE-02 0.58〜0.61、H-XE-03 0.50〜0.71（独立原典のみn=3で0.50）、H-XE-04 0.75〜0.83（n=3）、H-XE-05 0.64〜0.69。全仮説で方式による方向の反転はない。H-XE-01の検証20件中18件は各社担当による自社への当てはめ。

## 限界
- 支持比率は「反証条件を生き延びた割合」で、真偽の確率ではない。検証記録の独立性（同一担当・同一資料）は資料の属性からしか評価していない。
- 一次資料・読める資料の判定は sources.jsonl の `kind`・`access_status` に依存する。
