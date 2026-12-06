# 修正記録｜JPOWER｜general

- 対象：reports/general/04_JPOWER.md（W5草稿）→ W7修正版
- 修正タスク：JPOWER-general-W7FIX（opus/high）・2026-12-06。名前空間 JPOWER-GF
- 根拠とした監査：audit/reviews/general_JPOWER.md（AUDIT-general-B2-W7、needs_fix：major 2／minor 3）
- 再取得した原本：S-JPOWER-G-002（EDINET S100YISC、163頁）を2026-12-06に再取得し、pdftotext -layoutで p.35-36・39-40・51・85・92・98・128・137 を再読（査読記録 R-JPOWER-GF-001）
- W6V参照：shared/models/general_w6_validation.md で H-JPOWER-GR-01 は inconclusive（V-VAL-G-027）。shared/dependencies/general_hypothesis_branches.md に JPOWER の再調整IDはなし。shared/record_corrections.md に本報告の引用記録に関わる訂正はなし。回付された反例（K）はなし。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-GEN-JPOWER-01 | major | 全文取得済みの最新有報に明記された FY2025 の主要因（海外利益＝米国火力の持分譲渡による持分法投資利益、純利益減少＝GENEX・高砂火力の減損と大間機器の除却損）と、大間の工程延伸・工程未定・差止め訴訟係属を「未確認」または不記載のまま残していた | 最新年度・現況（観測事実FY2025・2026年12月時点・限界）、歴史・株価・財務（限界）、経営者・組織・事業（価値連鎖・考察）、技術・文化・外部環境（技術・外部環境に司法を追加）、知見1・知見4（限定的・否定的材料を追加）、仮説・検証・反例（W7で確認した材料と含意）、構造モデル（P_ovsの正負パルス、Lの工程延伸、適用限界に特別損失）、条件付き将来像1・2・4（現状・観測指標・反対の条件）、結論、主な限界、独立監査欄。中計目標超過に一過性の持分法利益を含むことを付記し、全額除外の感度計算を併記 | S-JPOWER-G-002 p.35-36・p.39-40・p.51・p.85・p.92・p.98・p.128・p.137。C-JPOWER-GF-001〜004、M-JPOWER-GF-001〜009、R-JPOWER-GF-001 | fixed |
| AUD-GEN-JPOWER-02 | major | 知見1見出しとモデルP_genが、未検証仮説の機構（制度改革→国内発電利益の変動拡大）を確立した因果として断定していた（改革前n=3、FY2024以降の区分変更、FY2021〜23の燃料価格ショックの交絡） | 知見1の見出しを「制度改革の後に変動幅は大きくなった（因果は未検証の仮説）」に改め、観測（記述統計）と仮説を分離。歴史・株価・財務に制約(a)〜(c)と同一定義系列の感度（FY2016〜23：0.45、FY2016〜20：0.39）を追加。構造モデルP_genとmodel.mdで機構を「仮定」と明記し、H-JPOWER-GR-01のW6V判定（V-VAL-G-027 inconclusive）を引用。結論・主な限界にも反映 | RUN-JPOWER-GR-01 input/jpower_series.csv から再計算（C-JPOWER-GF-005）。V-VAL-G-027 | fixed |
| AUD-GEN-JPOWER-03 | minor | 「ショックのない単調な資本蓄積」「単調に上昇」が自社系列（FY2011・FY2018・FY2020の小幅低下）と矛盾 | 歴史・株価・財務の考察と知見3を「3pt以上の低下なく概ね上昇」に改め、小幅低下の3年度（−0.5・−0.9・−0.3pt）を明記 | C-JPOWER-GR-009 | fixed |
| AUD-GEN-JPOWER-04 | minor | 燃料価格相関+0.19の指標（IMFアジアLNG）を明示せず、石炭火力中心の当社には代理変数の妥当性が低い | 歴史・株価・財務に指標名を明記し、同じ年次差分で豪州炭指標（S-PWR-G-008）に替えた感度（Pearson 0.53、Spearman 0.38、符号逆行8/15）と限界を追加。model.mdの表も更新。主な限界6を追加 | RUN-PWR-G-01 output/deltas.csv（d_coal_pct）から再計算（C-JPOWER-GF-006） | fixed |
| AUD-GEN-JPOWER-05 | minor | 知見2「本体の人員は…出向・復帰の区分で動く」が、分社後の就業増の約6割が在籍合計そのものの増加である点と整合しない一般化 | 知見2で区分移動の説明を分離年の段差に限定し、FY2021→FY2025の就業+209人のうち在籍合計増+128人（+4.2%）、出向人員等減−81人を併記 | C-JPOWER-GR-007、C-JPOWER-GR-008、C-JPOWER-GR-010（算出） | fixed |

## 残る限界（修正で解消できなかった点）
- 持分譲渡に起因する利益額は区分開示がなく、譲渡案件の名称・時期も原本の読んだ範囲では特定できない（C-JPOWER-GF-001・004の限界に記載）。
- 大間の延伸後の工程・見積工事費、除却機器の内容、差止め訴訟の争点は未確認。裁判所資料・報道は取得していない。
- P_genの変動拡大の因果は識別していない（記述統計の感度のみ）。
