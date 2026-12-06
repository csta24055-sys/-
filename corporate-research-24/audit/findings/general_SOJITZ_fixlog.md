# 修正記録｜SOJITZ｜general

- 修正タスク：SOJITZ-general-W7FIX（opus/high）、2026-12-06。対象：reports/general/05_SOJITZ.md（W5草稿）。根拠：独立監査記録 audit/reviews/general_SOJITZ.md（AUDIT-general-B3-W7）。
- 原本の再取得：S-SOJITZ-GR-001（2007年有報、同社管理ストレージの原本PDF）、S-TRG-G-003（EDINET S100LJNH）、S-SOJITZ-G-001（EDINET S100Y9EI）。新規の資料は登録していない。再読箇所はR-SOJITZ-GF-001〜003に記録した。
- W6V（shared/models/general_w6_validation.md、shared/dependencies/general_hypothesis_branches.md）の判定を反映した。H-SOJITZ-GR-01 supports（V-VAL-G-004）、GR-02 supports（V-VAL-G-008）、GR-03 mixed（V-VAL-G-011）、GR-04/05 inconclusive（V-VAL-G-032/033）。統合版はH-VAL-G-01〜03。shared/record_corrections.md に本報告の引用記録に関する項目はなかった。本報告に回付された反例（W6V）はない。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-GEN-SOJITZ-01 | major | FY2020の「実態主導」判定（V-SOJITZ-GR-006 contradicts）と反例K-SOJITZ-GR-01を確定的に扱い、結論にも置いていた。持分法△101億円のうち92億円以上が一過性なら判定は逆転する | 歴史・株価・財務（持分法の内訳を追加）、知見3、仮説・検証・反例（再検証表の注記、W7再評価表、返却反例の記述）、構造モデル（図・共通モデルとの差）、条件付き将来像（シナリオ2）、結論、限界。判定を条件付き（inconclusive）に改めた | S-TRG-G-003 p.129 注記11、pp.117-118 セグメント情報、pp.144-145 注記23（投資者段階の持分法投資の減損は当期ゼロ）、p.34。C-SOJITZ-GF-003、C-SOJITZ-GF-004、V-SOJITZ-GF-001（inconclusive、K-SOJITZ-GR-01） | partial（投資先段階の内訳は未開示で確定できない。返却先4社への通知は統括の作業） |
| AUD-GEN-SOJITZ-02 | major | 「2006年以降は利益の積み上げ」と書いていたが、2005年7月〜2007年3月にCB・優先株の転換で資本金・準備金が約2,800億円増えていた | 歴史的全期間（観測事実に転換・優先株買入を追加、時期区分の考察）、歴史・株価・財務（考察）、知見1（三つの経路）、仮説表（H-SOJITZ-GR-02の注記）、構造モデル（外部注入の行と第三の経路）、結論（観測事実）を修正した | S-SOJITZ-GR-001 印刷p.58-59（推移表・注記8/12/13/15/17）、p.38（CB 3,000億円と優先株買入の方針）、p.92-93（連結剰余金計算書・株主資本等変動計算書）、p.2。C-SOJITZ-GF-001、C-SOJITZ-GF-002 | fixed |
| AUD-GEN-SOJITZ-03 | minor | 株価の△95%・年率1.09%が上場（2003年4月）前を起点にしており、下落を統合期の資本毀損に結び付けていた | 歴史・株価・財務：上場後の値（△86.4%、2006年3月→2012年9月、年率約6.1%）を本文の基準とし、全系列は参考に格下げした。考察を、上場後の山の位置とCB転換・金融危機との時期の重なりに書き換えた | evidence/raw/market/2768.T.json（S-CORE-005）をRUN-SOJITZ-GF-01で再計算。M-SOJITZ-GF-001、M-SOJITZ-GF-002、C-SOJITZ-GF-006 | fixed |
| AUD-GEN-SOJITZ-04 | minor | 執行役員の兼任者を8名としており、欧州総支配人兼双日欧州会社社長が漏れていた | 経営者・組織・事業（9名に訂正、地域列挙に欧州を追加）、知見4、仮説表（H-SOJITZ-GR-05の閾値への影響なし）、モデルの変数O | S-SOJITZ-G-001 pp.88-89（ご参考）執行役員。C-SOJITZ-GF-005、M-SOJITZ-GF-003（C-SOJITZ-GR-013・M-SOJITZ-GR-020の8名は台帳上残るため、統括による注記が望ましい） | fixed |
| AUD-GEN-SOJITZ-05 | minor | FY2023を「需要ショックを伴わない急落」と観測事実のように書いていた（実際は本タスクの分類〈estimate〉で、一般炭は原料炭の代理）。結論で、標本外n=1から「緩衝される」と一般化していた | 技術・文化・外部環境（分類であることと代理指標であることを明記、考察にn=1と一過性を併記）、知見2、結論（構造）を限定した。モデルの検証状態も修正した | C-SOJITZ-GR-011（kind=estimate、限界欄）、C-SOJITZ-GR-010（限界欄：非資源増益の一過性）、V-SOJITZ-GR-009 | fixed |
