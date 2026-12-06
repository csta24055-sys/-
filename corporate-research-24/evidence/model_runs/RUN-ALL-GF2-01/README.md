# RUN-ALL-GF2-01（RUN-ALL-GF-01の訂正版） 最新年度マトリクス・クラスタ中央値・財務×人材×組織の連関（RUN-ALL-G-01／RUN-ALL-G-02の訂正版）
- タスク：ALL-general-W7FIX2（opus/high）、2026-12-06。対応する指摘：AUD-ALL-GEN-R-02。元のラン RUN-ALL-GF-01（ALL-general-W7FIX、AUD-ALL-GEN-02・06・10・16）を複製し、run.py の年度関数 fy() だけを変えた。
- 変更点：4月1日・4月時点の値（例 '2026-04'、'2026-04-01時点'）を前年度末の状態として前年度に帰属させる。RUN-ALL-GF-01 は fy('2026-04')=2026 となり、FY2026の中間・予想を除く「年度≥2026を除外」の規則で三機の女性管理職比率 M-SANKI-G-077（2026年4月の実績2.3%、S-SANKI-G-001 p.19）を落としていた。MJDの人員（2026-04-01時点）は連結でないため従来どおり除外、東武不動産（2026-06-01）は年度末直後ではないため除外のまま。
- 変更の影響：HVCの女性管理職比率の中央値 3.5（1社）→2.9（2社）。女性管理職比率×本体人員シェア 全体−0.68（n=19）→−0.71（n=20、p=0.001、q=0.044）、クラスタ内−0.09→−0.19（p=0.42）。平均給与×女性管理職比率 全体+0.67→+0.62（n=20、q=0.066）。置換の乱数列が変わるため、他の対のp・qも小さく動く（ROE×株価CAGR p=0.0018・q=0.044 等）。Bonferroniを通る対（クラスタ内の平均給与×最大下落率）とFDR q<0.10の対の集合は不変。以下の「主結果」は元のランの記述で、数値は本ランの output.txt を正とする。
- 再現手順（標準ライブラリのみ）：
  1. `python3 extract.py`（正本台帳 evidence/metrics.jsonl から input/metrics_snapshot.csv と input/companies.csv を再生成。マージ前は `--extra control/inbox/ALL-general-W7FIX/metrics.jsonl` でM-ALL-GF-001を加える）
  2. `python3 run.py > output.txt`
- 入力：
  - `input/metrics_snapshot.csv`：extract.py の同義語表（RUN-ALL-G-01の同義語＋取りこぼしの補完：roe_parent・roe_owners・roe_attributable_to_owners、average_annual_salary_non_consolidated・avg_annual_salary・avg_annual_salary_holding_company、female_management_ratio・female_manager_ratio_parent／_standalone／_holding_company 等）で抽出した1,943行。
  - `input/leader_origin_coding.csv`：社長の出自と、会長・社長が主要取引先・親会社の出身か（yes/no/unconfirmed）の手作業の符号化。根拠の主張IDつき。旧版からの変更：TEPCO・MISI・TOBU_REAL_ESTATE・MJDのcounterparty_topを unconfirmed、ITOCHU（会長CEOで符号化していた）とMISIのleader_classを NA。
- 方法：
  - 同一(社,変数)の複数系列を年ごとに統合（年数最多の系列を優先し、欠ける年を他系列で補う）。派生値（利益率・売上/人・本体人員シェア）は統合系列の共通年で計算。
  - 最新年度の下限FY2023。下限より古い値は「旧年度」として最新値・中央値・相関から除外（年度は表に残す）。
  - Spearman順位相関、置換p（10,000回、seed=7）。66対の全体にBonferroniとBenjamini–Hochberg（FDR）。クラスタ内残差は(a)全社、(b)当該変数の値が2社以上ある群のみ（単社の群は残差0のため除外）。
  - 出自（社長基準）×財務変数のクラスタ内層別置換（10,000回）。
- 主結果：
  - 旧年度で除外：兼松の自己資本比率（FY2014）、エクシオの自己資本比率（FY2020）。新たに入った現行値：丸紅・豊田通商・住友商事・関電のROE、住友商事の給与（FY2025）・本体人員、豊田通商・三菱地所・中部の女性管理職比率、高砂・東電の給与、関電工の本体人員シェア（FY2024、0.74）、三菱地所（0.11）。
  - クラスタ中央値：TRGのROE 12.9（5社）、TRGの給与17,844千円（5社）。本体人員シェアはGCN 0.51（5社）、HVC 0.34/0.79、EIC 0.21/0.74。
  - 平均給与×1人当たり売上のクラスタ内：+0.20（p=0.38）。旧版の+0.75（p=0.0004）は再現しない。ROE×株価CAGRは全体+0.71（q=0.054）、クラスタ内+0.51（p=0.037）。利益率×株価CAGRのクラスタ内+0.80（q=0.0495）。Bonferroniを通るのはクラスタ内の平均給与×最大下落率（+0.74、p=0.0003）のみ。
  - 出自を符号化できたのは19社（L1 11、L2 6、L3 2）。クラスタ内置換で p=0.09〜1.0。counterparty_top=yes は3社（TOYOTA_TSUSHO、KANDENKO、EXEO）、unconfirmed 4社。
- 限界：n=12〜21の探索的な相関で因果を示さない。株価の変数（M-CORE）は2000年以降の月次で年度が揃わない。同義語の補完は監査で判明した名前と本タスクの走査による（網羅は保証しない）。指標の定義（就業人員か在籍者か、単体か持株会社か）は社で異なる。
