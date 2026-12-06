# 最終独立監査｜第一層 総合

- タスク：FINAL-general-W7（最終独立監査者、opus/xhigh、2026-12-06）
- 対象：reports/general/01〜24（個別24本）と reports/general/25_ALL.md（総合統合）
- 独立性：本監査者は、対象報告書の執筆・監査・修正・再検証のいずれにも関わっていない。設備層の報告書は読んでいない（層の独立性）。
- 判定：**needs_fix**（major 2件・minor 5件。いずれも局所修正で足り、統合の結論1〜6の向きは変わらない。理由は「判定」の節）

## 範囲と方法

1. 先に読んだ規定：RUNBOOK §9（最終統括）、docs/05_report_contract.md、docs/02_hypotheses.md、audit/reviews/general_individual_audit.md、shared/record_corrections.md、control/plan.md §5f〜§5i。
2. 機械検査：`python3 tools/check.py --mode final` を実行した。既定の出力は誤りを200件で打ち切るため、`--max-errors 100000` でも再実行し、全818件を分類した（作業ファイル：/tmp/claude-0/s/525046745842/scratchpad/raw/FINAL-general-W7/check.json、check_full.json）。
3. 台帳は python で必要な行だけを抽出した（evidence/{sources,reviews,claims,metrics,hypotheses,validations}.jsonl、shared/counterexamples.jsonl、audit/issues.csv、registry/reports.csv）。全文の表示はしていない。
4. 原資料：EDINETの有価証券報告書・半期報告書7本（S100YISC、S100ZDXJ、S100YFXZ、S100YBLA、S100YH3A、S100YIHR、S100LJNH）と、伊藤忠丸紅鉄鋼の決算報告資料（benichu.com、20260501-ppt-final.pdf）を直接取得し、pdftotext -layout で読んだ。すべてHTTP 200で取得できた。アクセス拒否のホストは使っていない。第三者の抽出サービス・キャッシュは使っていない。
5. 既存の工程（個別監査・修正・再検証・統合監査・反例の独立再検証・後継版確認）はやり直していない。それらの結論が保たれているかを抜き取りで試し、見落としを探した。
6. 記録の規則：成立した点検も含め、すべての点検を下の表に記録した。「結果」の欄は、合格＝○、不合格＝×（指摘IDを付す）、合格だが注記あり＝△とした。

## 機械検査の結果（check.py、実質監査と区別）

`check.py --mode final`：error_count 818、warnings 0（全層）。record_counts（全層）：sources 1,434、reviews 1,613、claims 3,982、metrics 7,060、hypotheses 473、validations 943、transfers 267、counterexamples 196。

このうち本層（総合）に関わる誤りは493件で、すべて状態（登録簿・タスク台帳の進行段階）に関するものである。内容の整合に関する誤りは本層にはない。

| 区分 | 件数 | 内容 |
|---|---|---|
| unfinished/unreviewed general-<CID>／general-ALL | 25 | registry/reports.csv の総合25行はすべて status=reviewed（done ではない）。§5i の最終化（finalize_tasks.py）が未実行の段階に当たる |
| unfinished task <CID>-general-{history〜supplement の14領域} | 336 | 24社×14領域。§5i の規則で、報告書が done になるまで進めない |
| unfinished task <CID>-general-report | 25 | 個別24＋統合1 |
| unfinished task <CID>-general-{snapshot,hypotheses,validation,model} | 96 | 24社×4 |
| unfinished task XFER-general-{PWR,TRG,TRS,RED,GCN,HVC,EIC,CROSS} | 8 | 統合報告が done になるまで進めない（§5i） |
| unfinished task AUDIT-general-individual | 1 | 個別24本が done になるまで進めない |
| unfinished task AUDIT-final（層共通） | 1 | 最終監査記録の作成待ち |
| unmerged inbox FINAL-general-W7 | 1 | 本タスク自身（マージ前） |
| report cites superseded hypotheses（総合） | 0 | 該当は equipment-ALL の1件のみで、本層にはない。総合の後継版確認（W7S）の結果と整合する |

機械検査からの観察（指摘ではない）：registry/reports.csv の reviewer 列は総合25行すべて空である。§5i の「査読者が最終執筆者と異なる」の確認は、finalize_tasks.py の実行時に audit 台帳から行う設計と読めるが、登録簿の列が空のままであることは統括が確認すること。

## A. 48＋2 の整合（統合の主要結論 × 個別報告）

統合報告の主要結論と依拠する仮説：結論1（外乱の共通成分：C-GCN-G-006、C-XG-003）、結論2（労働の所在：C-XG-004〜006、H-XG-02）、結論3（資本の経路：C-ALL-GF-001、H-ALL-G-01は未検証）、結論4（定義の重要性：H-ALL-G-02・H-ALL-G-03・H-ALL-G-05は未検証）、結論5（組織と人材：経営者の出自、取引先出身3社、C-ALL-GF-010）、結論6（証拠の独立性）。ほかに、損失年の主導経路（H-VAL-G-03）、人員の粘着性（C-XG-013、H-ALL-G-06）、専門商社の離散的変換（H-ALL-G-04）、電力の固有構造（C-PWR-G-027、C-ALL-GF-006）、処分の経路（H-XG-05）、統合モデルの採算式（r·ΔP(t−τ)、H-ALL-G-05）。

13の結論について、依拠する個別報告2本ずつ（計26点検）を開いた。

| 対象 | 確認内容 | 根拠ID・原資料 | 結果 |
|---|---|---|---|
| A1 結論1 × 16_KAJIMA | 総合建設5社の利益率分散の年次共通成分79.2%・企業固定7.9%・残差12.9% | 16_KAJIMA l.150・234・275、C-GCN-G-006 | ○ 支持（同値。「改革の成果とは識別できない」も統合と同じ向き） |
| A1 結論1 × 18_OBAYASHI | 同上 | 18_OBAYASHI l.31・180・297、C-GCN-G-006 | ○ 支持 |
| A2 結論2 × 13_MEC | FY2001の分社で連結はほぼ不変・本体が段差で減る、弾性1.16 | 13_MEC l.50・223・224・308、C-RED-G-008、C-XG-005 | ○ 支持（本体−502人、−33%と整合） |
| A2 結論2 × 24_EXEO | M&A年に本体が反応しない、ε=0.07 | 24_EXEO l.251・417、C-XG-004、C-EIC-G-022 | ○ 支持 |
| A3 結論3 × 02_KEPCO | 黒字下で9年、FY2024の外部資本378,883百万円、+6.6ptのうち2.8〜4.0pt | 02_KEPCO l.72・114・116・169、C-KEPCO-GF-001・003、C-KEPCO-GR-007 | ○ 支持（同値） |
| A3 結論3 × 08_TOYOTA_TSUSHO | 日本基準期の自己資本増加約3,653億円のうち親会社帰属OCI約2,672億円（約73%） | 08_TOYOTA_TSUSHO l.68・71・82・187、C-TOYOTA_TSUSHO-GF-001 | ○ 支持（訂正記録と一致） |
| A4 結論3（最新年度）× 17_TAISEI | 44.4%→34.9%、資本政策と分母膨張（東洋建設取得）の混在 | 17_TAISEI l.122・141・260、C-TAISEI-G-054 | ○ 支持（「還元とM&Aの両方」は統合の「資本政策と分母の膨張が混在」と同じ向き） |
| A4 結論3（資本経路の表）× 09_SUMITOMO_CORP | FY2025の低下の約96%が分母、FY2006→FY2007の回復の約91%が総資産の縮小 | 09_SUMITOMO_CORP l.23・81・84、C-SUMITOMO_CORP-GR-003・010 | × 統合の結論は支持されるが、統合の「低下局面と回復」の表は住友商事FY2005→FY2006局面の分母欄を「なし」とし、分母膨張の局面を6件と数える。個別報告と台帳はFY2006の総資産+25.6%を記録している（AUD-FIN-GEN-02） |
| A5 結論4 × 20_TAKASAGO | 会社定義で経過按分0.86、H-ALL-G-02・03は未検証 | 20_TAKASAGO l.231・304・306、C-TAKASAGO-GR-002 | ○ 支持 |
| A5 結論4 × 22_SANKI | 三機は会社定義でも低実行（0.40） | 22_SANKI l.48・157・214、C-SANKI-GR-010 | △ 支持。構造モデル l.230 の「成長投資（約3割の実行）」は旧版H-HVC-G-009の表現だが、後継版確認ブロック（l.214）が読み替えを示しており、矛盾として扱わない |
| A6 結論4（H-ALL-G-05）× 21_SHINRYO | 単体−2.7pt・連結−0.7pt（約4倍） | 21_SHINRYO l.256・287・344、C-SHINRYO-GR-003 | ○ 支持（統合の−2.66／−0.65と丸めの差のみ。3年窓の問題は既存のopen minor AUD-GEN-SHINRYO-01で開示済み） |
| A6 結論4 × 23_KANDENKO | FY2020→FY2023に+1.4pt | 23_KANDENKO l.168・252、C-XG-002 | ○ 支持（後継版では適用範囲の確認として読む旨も記載） |
| A7 結論5 × 08_TOYOTA_TSUSHO | 会長はトヨタ自動車出身 | 08_TOYOTA_TSUSHO l.88〜96・112〜113、C-TOYOTA_TSUSHO-G-026 | ○ 支持（持分経路と取引経路は識別できないという限定も一致） |
| A7 結論5 × 23_KANDENKO | 会長はFY2004〜FY2025の各期とも東電出身、社長は2012年以降社内昇進、自己株式29,999百万円を東電PGとの取引で取得 | 23_KANDENKO l.37・56・108・114、C-EIC-G-009、C-EIC-G-007 | ○ 支持 |
| A7 結論5（除外の根拠）× 01_TEPCO | 会長は三菱ケミカルHD元社長で、親会社・主要取引先の出身ではない | 01_TEPCO l.95、C-TEPCO-G-033、C-TEPCO-GR-018 | ○ 支持（統合が旧版の7社から東電を外した根拠と一致） |
| A8 H-ALL-G-04 × 07_KANEMATSU | 上期の投資的支出が営業CFの65.4%、IDAJ取得原価39,504百万円（現金34,300百万円、取得現金控除前）、ネットDER 1.15倍→0.45倍 | 07_KANEMATSU l.39・50・57・71・153、C-KANEMATSU-GR-008・009、C-KANEMATSU-GF-003 | ○ 支持 |
| A8 H-ALL-G-04 × 11_MISI | ネットDER 0.68倍、自己資本比率37.7%、持分増加+527億円の約72%がOCI | 11_MISI l.131・160・169・182・449、C-MISI-G-023、C-MISI-GF-001 | ○ 支持 |
| A9 損失年の主導経路 × 06_MARUBENI | FY2015は資源下落2年目で前年差では実態主導（K-MARUBENI-GR-01） | 06_MARUBENI l.331・473 | ○ 支持（−672億円・+913億円の数値は個別報告に記載がなく沈黙。向きは一致） |
| A9 損失年の主導経路 × 05_SOJITZ | FY2020は持分法△101億円の内訳次第で逆転する条件付きの例 | 05_SOJITZ l.171〜173・341・378・389、V-SOJITZ-GF-001、C-SOJITZ-GF-004 | ○ 支持 |
| A10 人員の粘着性 × 24_EXEO | FY2022に提出会社人員4,194→3,851人、理由の記載なし | 24_EXEO l.31・487、C-EXEO-GR-009 | ○ 支持 |
| A10 人員の粘着性 × 22_SANKI | 期首受注残/売上 FY2022 0.79・FY2024 0.79、過去平均0.69、粘着性は支持 | 22_SANKI l.72〜79・128・184、RUN-SANKI-GR-01 | ○ 支持 |
| A11 電力の固有構造 × 04_JPOWER | 燃料価格との順位相関+0.19（他3社は−0.56〜−0.65）、卸・海外炭 | 04_JPOWER l.63・240・252、C-PWR-G-027、V-PWR-G-019 | ○ 支持 |
| A11 電力の固有構造 × 01_TEPCO | FY2025は経常黒字の下で災害特別損失9,138億円等により純損失4,542億円、比率21.8% | 01_TEPCO l.33・46・141・173、C-TEPCO-G-017、M-PWR-G-038 | ○ 支持 |
| A12 処分の経路・記録訂正 × 03_CHUBU | 2023年3月30日の命令（カルテル）。配当性向61.1%は提出会社の値 | 03_CHUBU l.61・86・133・277・415・445 | × カルテルの記述は支持。ただし統合の「記録の訂正の反映」は「03_CHUBUの本文は連結の値と読める記述のまま未訂正」と書くが、03_CHUBUはW7修正で提出会社61.1%・連結23.2%に訂正済み（AUD-FIN-GEN-03） |
| A12 処分の経路 × 02_KEPCO | 関電は減免で命令なし、H-XG-05は関電では識別不能 | 02_KEPCO l.69・300・336・449 | ○ 支持（公取委原文はnot_retrievedで、減免の経緯は未確認と明記） |
| A13 統合モデルの採算式（H-ALL-G-05、k=2の反発）× 24_EXEO | 後継版が維持する約2年の反発（k=2） | 24_EXEO l.345・357・418・449、V-KRV-G-008（contradicts）、C-KRV-G-011 | △ 矛盾あり・個別報告側が認識。EXEOの都市インフラではk=2の反発が観察されない（FY2021 8.47%→FY2025 6.63%）と24_EXEOが後継版の例外として明記している。統合は本文で触れず、自動生成の状況欄にだけ現れる（AUD-FIN-GEN-04） |
| A13 同上 × 23_KANDENKO | τは専門工事層で約2年とされるが当社では未確定 | 23_KANDENKO l.273・305 | ○ 矛盾なし（未確定と明記） |

集計：26点検のうち合格22（うち注記つき1）、矛盾を個別報告側が認識しているもの1（A13 EXEO、規則上は許容）、不合格2（A4 住友商事、A12 中部）。

## B. 原資料の再照合（8件・8報告）

選定：audit/issues.csv で resolved の major が最も多い個別報告は5本が同数（各2件：04_JPOWER、05_SOJITZ、11_MISI、13_MEC、24_EXEO）。報告書番号の順に4本（JPOWER・SOJITZ・MISI・MEC）を選び、EXEOは同数のため除いた。修正を一度も受けていない報告（9本）から 16_KAJIMA と 22_SANKI を選んだ。統合25_ALLから2件を選んだ。

| 対象 | 確認内容（報告の文 → 記録ID → 資料ID） | 根拠ID・原資料 | 結果 |
|---|---|---|---|
| B1 04_JPOWER l.37 | 「自己資本比率は37.6%」「ROEは4.3%」→ M-JPOWER-G-050・051（FY2025、連結、%）→ S-JPOWER-G-002 | EDINET S100YISC（第74期有報）「連結経営指標等」：自己資本比率 37.6、自己資本利益率 4.3。本文「前連結会計年度末の36.4％から37.6％」 | ○ 値・単位・期間（2026年3月期）・範囲（連結）一致 |
| B2 05_SOJITZ l.173 | 「持分法投資損益：△101億円」→ C-SOJITZ-GF-004 → S-TRG-G-003（p.97） | EDINET S100LJNH（第18期有報、2021年3月期）連結純損益計算書：持分法による投資損益 24,908→14,786百万円（差△10,122百万円） | ○ 値・期間・範囲一致 |
| B3 11_MISI l.169 | 「FY2025 持分の増加+527億円、OCI累計+382億円（約72%）」→ M-MISI-GF-001・003 → S-MISI-G-007 p.4 | benichu.com 2025年度決算報告資料：親会社の所有者に帰属する持分 573,805→626,501（+52,696）、その他の包括利益累計額 136,145→174,342（+38,197）百万円 | ○ 値・期間・範囲一致（資料は決算説明資料で、法定開示ではない点は個別報告の出典区分どおり） |
| B4 13_MEC l.107 | 「主要な設備の帳簿価額は土地3,098,383百万円…合計5,193,574百万円」→ C-MEC-GF-001 → S-MEC-G-001 p.37 | EDINET S100YBLA（第122期有報）【主要な設備の状況】合計行：土地3,098,383、建物及び構築物1,600,200、機械装置22,489、その他472,501、合計5,193,574 | ○ 一致（W7修正の訂正が原本で成り立つ） |
| B5 16_KAJIMA l.60 | 「9月末の自己資本比率は40.4%、上期の自己株式取得の支出は530億円」→ C-KAJIMA-GR-008 → S-KAJIMA-GR-001 | EDINET S100ZDXJ（第130期半期報告書）：自己資本比率40.4%（前期末39.0%）、「自己株式の取得による支出530億円及び配当金の支払額420億円」、CF表 △53,074百万円 | ○ 値・時点（2026年9月30日）・範囲一致 |
| B6 22_SANKI l.75 | 「FY2025 売上254,674・受注294,738・経常利益29,287・11.5%・期首受注残/売上0.83」→ M-SANKI-G-017・018・020、M-SANKI-GR-011 → S-SANKI-G-001 | EDINET S100YH3A（第102期有報）連結経営指標等：受注高294,738、売上高254,674、経常利益29,287。前期の次期繰越受注高210,731÷254,674＝0.827 | ○ 一致（比は本監査の算術で再現）。統合が用いる女性管理職比率2.3%（M-SANKI-G-077）も、同書p.19の「実績（2026年４月）2.3%」と女活法の表「当事業年度2.3」で確認 |
| B7 25_ALL l.80 | 「FY2024には…外部資本378,883百万円」→ C-KEPCO-GF-001、M-KEPCO-GF-004・005 → S-KEPCO-G-001 p.104 | EDINET S100YFXZ（第102期有報）連結株主資本等変動計算書（前連結会計年度）：新株の発行281,440、自己株式の処分97,443（計378,883百万円）。株式数148,286,600株・27,907,900株も一致 | ○ 値・期間（FY2024＝前連結会計年度）・範囲一致 |
| B8 25_ALL l.104 | 「東京電力：連結経常利益417,326百万円…親会社株主に帰属する当期純損失△454,263百万円」→ M-TEPCO-G-028・042 → S-TEPCO-G-001 | EDINET S100YIHR（第102期有報）主要な経営指標等の推移：経常利益417,326、親会社株主に帰属する当期純利益△454,263。損益計算書の災害特別損失913,893百万円 | ○ 一致（tepco.co.jpは使っていない。EDINETから取得） |

## C. 記録（棄却・後継・反例・検証）

### C-1 棄却・後継に置き換えられた仮説（報告が確立した事実として書いていないか）

| 対象 | 確認内容 | 根拠ID・原資料 | 結果 |
|---|---|---|---|
| H-TAISEI-G-01（棄却記録H-GCN-G-008）× 17_TAISEI | 受注急増→2〜3期後の採算悪化 | 17_TAISEI l.285・302・303・412 | ○ 「棄却を維持」と明記。l.317の転用記述も確立扱いではない |
| H-TAKENAKA-G-01（H-GCN-G-013）× 19_TAKENAKA | 特命比率の上昇が採算改善に先行 | 19_TAKENAKA l.226・241 | ○ 棄却と明記 |
| H-KANDENKO-G-01（H-EIC-G-001）× 23_KANDENKO | 東電比率の低下で利益率上昇 | 23_KANDENKO l.198・199・242 | ○ 棄却と明記し、結論の根拠に使わないと記載 |
| H-JPOWER-G-01（H-PWR-G-12）× 04_JPOWER | 制度改革以後に重心が海外・送変電へ移る | 04_JPOWER l.179・191・211 | ○ 棄却と明記 |
| H-TOYOTA_TSUSHO-G-04（H-TRG-G-09）× 08_TOYOTA_TSUSHO | 大型統合による階段状の拡大 | hypotheses.jsonl（rejected）、08_TOYOTA_TSUSHO の仮説表 | ○ 確立扱いの記述は見当たらない |
| 後継に置き換えられたH-KEPCO-GR-02（→H-ALL-G-01）× 02_KEPCO | 「回復時間≈低下幅÷上昇速度（0.5〜2倍）」 | 02_KEPCO l.299・313・345・385・433 | △ 規則として確立とは書いていない。l.299・l.458の「混合」「FY2024の検定は未実施」は旧版時点の記述で、後継版確認ブロック（l.345：最新V-ALL-GF-002 inconclusive）で読み替えが示されている |

### C-2 反例（台帳の状態と報告の扱い）

一般層の反例105件（K-GCN-E-*12件を含めると117件）は、台帳上すべて revalidated である。

| 対象 | 確認内容 | 根拠ID・原資料 | 結果 |
|---|---|---|---|
| K-EXEO-GR-001 × 24_EXEO | 独立再検証の判定（contradicts、発見者より強い）を本文が反映しているか | V-KRV-G-008、status_history（returned→revalidated）、24_EXEO l.357・358・449 | ○ 一致 |
| K-SOJITZ-GR-01 × 05_SOJITZ | 条件付き（inconclusive）の扱い | V-SOJITZ-GF-001、V-ALL-GF-004、05_SOJITZ l.363・389・503 | ○ 一致（確定的な反例としない） |
| K-CHUBU-GR-002 × 03_CHUBU | 独立再検証は「真の反例とは言えない」（V-KRV-G-002 supports、general_k_revalidation.md l.21で「偽」） | 03_CHUBU l.324「反例としての向きは変わらない」、l.459（自動生成の状況欄） | × 本文は発見者の判定のまま。独立判定は自動生成欄にだけある（AUD-FIN-GEN-05） |
| K-SANKI-GR-002 × 22_SANKI | revalidated の根拠となる独立のV記録 | counterexamples.jsonl：status_historyなし、counterexample_idsに本Kを含むV記録なし、origin_recheck_validation＝V-SANKI-GR-009（発見者SANKI-general-W5自身）。受け箱 control/inbox/SANKI-general-W5/counterexamples.jsonl で登録時から status=revalidated | × 独立再検証を経ずに revalidated（AUD-FIN-GEN-01） |
| K-TAKENAKA-GR-001 × 19_TAKENAKA | 同上 | status_historyなし、V記録なし、受け箱で登録時から revalidated。19_TAKENAKA l.275「改訂版で吸収済み（revalidated）」 | × 同上（AUD-FIN-GEN-01）。control/k_revalidation_targets.json の27件にも含まれていない |
| K-SANKI-GR-001 × 22_SANKI | 本文の状態表記 | 22_SANKI l.184「新しい反例K-SANKI-GR-001（open）」、台帳は revalidated | × 本文の状態表記が古い（AUD-FIN-GEN-06） |
| K-TOYOTA_TSUSHO-GR-01 × 08_TOYOTA_TSUSHO | 本文の状態表記 | 08_TOYOTA_TSUSHO l.211「（status returned）」、台帳は revalidated（V-ALL-GF-001・002） | × 本文の状態表記が古い（AUD-FIN-GEN-07） |

### C-3 検証記録（独立性と標本内外の表示）

全数の機械的点検：総合のV記録390件で、independent_reviewer のタスクが仮説の provenance_task／author_task と一致するものは0件。is_out_of_sample=True で本文に「標本内」「形成に使」を含むものは3件（V-GCN-G-006、V-GCN-G-012、V-TAKASAGO-GR-010）あったが、いずれも「形成に使っていない」期間の記述で、誤表示ではない。抜き取り14件：

| 対象 | 確認内容 | 根拠ID・原資料 | 結果 |
|---|---|---|---|
| V-KRV-G-002（CHUBU） | H-PWR-G-07（作成XFER-general-PWR-W2）、検証XFER-general-W7K、OOS=True | validations.jsonl | ○ |
| V-KRV-G-008（EXEO） | H-XG-01（作成XFER-general-CROSS-W4）、検証XFER-general-W7K、OOS=False（保守的） | 同上 | ○ |
| V-SOJITZ-GF-001（SOJITZ） | H-TRG-G-03（作成XFER-general-TRG-W2）、検証SOJITZ-general-W7FIX、OOS=False（再評価） | 同上 | ○ |
| V-ALL-GF-002（KEPCO/ALL） | H-KEPCO-GR-02（作成KEPCO-general-W5）、検証ALL-general-W7FIX、OOS=False | 同上 | ○ |
| V-VAL-G-001（複数社） | H-KEPCO-GR-02、検証XFER-general-W6V、作成者外の会社でOOS=True | 同上 | ○ |
| V-GCN-G-006（KAJIMA） | H-KAJIMA-G-02（作成KAJIMA-general-W1）、検証XFER-general-GCN-W2、形成に使っていない期間でOOS=True | 同上 | ○ |
| V-TAKASAGO-GR-010（TAKASAGO） | H-XG-01、検証TAKASAGO-general-W5、形成局面外でOOS=True | 同上 | ○ |
| V-KANDENKO-GR-010（KANDENKO） | H-XG-01、作成者未使用のFY2005–FY2010でOOS=True | 同上 | ○ |
| V-TOYOTA_TSUSHO-GR-007（TOYOTA_TSUSHO） | H-XG-02、自社データの点検でOOS=False | 同上 | ○ |
| V-TAKENAKA-GR-005（TAKENAKA） | H-GCN-G-014（作成XFER-general-GCN-W2）、標本外の過去期でOOS=True | 同上 | ○ |
| V-EXEO-GR-010（EXEO） | H-XG-02、報告は「標本内」と表示、OOS=False | 同上、24_EXEO l.346 | ○ |
| V-MISI-GR-006（MISI） | H-TRS-G-06（作成XFER-general-TRS-W2）、OOS=False | 同上 | ○ |
| V-SANKI-GR-009（SANKI） | H-HVC-G-006（作成XFER-general-HVC-W2）、作成者未使用のFY2024でOOS=True | 同上 | ○（ただし本記録はK-SANKI-GR-002の発見者自身の検証で、反例の独立再検証には当たらない。C-2参照） |
| V-SHINRYO-GR-008（SHINRYO） | H-XG-01、作成時モデル外の系列でOOS=True | 同上 | ○ |

## D. 修正履歴（指摘 → 修正記録 → 再検証 → 本文）

| 対象 | 確認内容 | 根拠ID・原資料 | 結果 |
|---|---|---|---|
| 03_CHUBU AUD-GEN-CHUBU-01（major） | 配当性向61.1%を提出会社の値とし、連結23.2%（期ずれ補正後23.9%）と方針「30%以上」を下回る点を明記 | fixlog l.7、recheck l.9（confirmed、S100YDH0 p.3）、本文 l.86・133・277・399・415 | ○ |
| 03_CHUBU AUD-GEN-CHUBU-02（minor） | 約11pt／約23ptが計画値代理の近似であることと実績ベース（約14pt／約20pt） | fixlog l.8、recheck l.10、本文 l.318・324 | ○ |
| 18_OBAYASHI AUD-GEN-OBAYASHI-01（major） | 転換点の一般化を一次資料で確認したFY2021に限定 | fixlog l.10、recheck l.20、本文 l.41・96〜97・200・317・357 | ○ |
| 18_OBAYASHI AUD-GEN-OBAYASHI-02 | 株価系列を「分割調整済み・配当調整なし」に訂正 | fixlog l.11、recheck l.21、本文 l.69、record_corrections（C-OBAYASHI-GF-007） | ○ |
| 08_TOYOTA_TSUSHO AUD-GEN-TOYOTA_TSUSHO-01（major） | OCIを親会社帰属約2,672億円（約73%）に訂正 | fixlog l.10、recheck l.21、本文 l.68〜72・82・162・187・211 | ○ |
| 08_TOYOTA_TSUSHO AUD-GEN-TOYOTA_TSUSHO-02 | 「唯一の連結赤字」を観測範囲FY2010〜FY2025に限定 | fixlog l.11、recheck l.22、本文 l.26・161・295・321 | ○ |

## E. 開示と限界

| 対象 | 確認内容 | 根拠ID・原資料 | 結果 |
|---|---|---|---|
| open minor の開示（25本） | audit/issues.csv で総合の報告を対象とする open の指摘が、各報告の AUDIT-STATUS ブロックに載っているか（python で全件照合） | issues.csv（総合のopen 41件＋統合1件）、各報告のAUDIT-STATUS-START〜END | ○ 総合の open は全件掲載。W2-ACC-03（target は C-HVC-G-022）も21_SHINRYOに掲載。照合で出た不一致は設備層の指摘（AUD-EQU-*）のファイル名一致による誤検出のみ |
| 未確認資料1 × 02_KEPCO l.21 | 課徴金減免の経緯（C-KEPCO-G-057、S-KEPCO-G-010 not_retrieved） | 02_KEPCO l.21・449 | ○ 「未確認として扱う」 |
| 未確認資料2 × 06_MARUBENI l.55 | FCPA罰金額（C-MARUBENI-G-040、検索要約のみ） | 06_MARUBENI l.55 | ○ 「未確認とする」 |
| 未確認資料3 × 08_TOYOTA_TSUSHO l.24 | トーメン合併条件（C-TOYOTA_TSUSHO-G-042、検索要約のみ） | 08_TOYOTA_TSUSHO l.24 | ○ 「検索要約にしか根拠がない」と限定 |
| 未確認資料4 × 21_SHINRYO l.11 | 経産省の事業再編計画認定（C-HVC-G-022、C-SHINRYO-G-049） | 21_SHINRYO l.11 | ○ 内容は未確認と明記（認定の存在を前提とする点は既存のopen minor AUD-GEN-SHINRYO-02・W2-ACC-03で開示済み） |
| 未確認資料5 × 24_EXEO l.34 | 公取委・東京高裁の記録（C-EXEO-G2-024〜027、S-EXEO-G2-009/010 not_retrieved、第三者の抽出テキストで読んだ） | 24_EXEO l.34・89、25_ALL l.63・568 | ○ 記録の存在だけを記し、内容は未確認・根拠にしないと明記 |
| 未確認資料の全数走査 | metadata_only／not_retrieved だけを根拠とする主張51件のうち、報告本文が引用する35行 | claims.jsonl、sources.jsonl | ○ いずれも「未確認」「書誌のみ」「本文未読」「内容を記載せず」などで限定されている |
| 欠測のゼロ扱い × 25_ALL マトリクス | 「台帳になし」と「旧年度」を区別し、欠測をゼロとしない | 25_ALL l.124〜125・155〜160 | ○ |
| 欠測のゼロ扱い × 25_ALL 低下局面の表 | 住友商事FY2005→FY2006の「資本事象・分母」欄 | 25_ALL l.194、RUN-ALL-GF-02 output.txt l.12（ta_growth=[]）、C-SUMITOMO_CORP-GR-003、M-SUMITOMO_CORP-GR-035 | × 総資産の入力欠落を「なし」と表示（AUD-FIN-GEN-02） |
| 最新年度と歴史の区別 × 14_MJD | 「歴史的全期間」（l.37）と「最新年度・現況」（l.98）の章が分かれている | 14_MJD | ○ |
| 最新年度と歴史の区別 × 12_TOBU_REAL_ESTATE | 期の定義（l.16）と「考察：最新年度と全期間の違い」（l.59） | 12_TOBU_REAL_ESTATE | ○（2009〜2015年の欠測を明記） |
| 最新年度と歴史の区別 × 20_TAKASAGO | 章の分離（l.21・52）と最新年度の観測（l.382） | 20_TAKASAGO | ○（l.144の時期の誤りは既存のopen minor AUD-GEN-TAKASAGO-01で開示済み） |

## F. 倫理・個人情報

| 対象 | 確認内容 | 根拠ID・原資料 | 結果 |
|---|---|---|---|
| 非役員社員の個人名（25本） | 「〇〇氏」「さん」「社員の声」「口コミ」「インタビュー」「元社員」などで検索し、役職語（社長・会長・取締役・役員・議員等）を含まない行を目視 | reports/general/*.md | ○ 該当は歴代社長（06_MARUBENI l.149〜165、18_OBAYASHI l.418）と制度的な記述（15_SHIMIZU l.274、23_KANDENKO l.153「社員個人の記述や口コミは記録していない」）だけ |
| 事件記述の個人名 | 「逮捕」「起訴」「被告」「有罪」等の行 | 16_KAJIMA l.141「当社と社員1名は…起訴」ほか | ○ 個人名なし（出典表の新聞見出し「鹿島元幹部に有罪」も氏名なし） |
| 順位・優劣の言葉 | 「ランキング」「優劣」「勝ち組」「優れている」等 | 10_ITOCHU l.17、14_MJD l.551、25_ALL l.57 ほか | ○ ヒットはすべて「優劣に触れない」旨の免責の文 |
| 投資・個人への助言 | 「推奨」「目標株価」「割安」「割高」「投資判断」「選考対策」等 | 11_MISI l.292・502、19_TAKENAKA l.344、13_MEC l.74・181・425 | ○ 免責の文と、三菱地所の1989〜1990年の会社の投資判断（歴史記述）だけ |

## 発見事項（重大度つき）

1. **AUD-FIN-GEN-01（major、統括）反例2件が独立再検証を経ずに revalidated になっている。** K-SANKI-GR-002とK-TAKENAKA-GR-001は、発見者のW5タスクが登録時から status=revalidated として受け箱に出し、そのままマージされた。status_historyはなく、counterexample_ids にこれらを挙げるV記録もない。K-SANKI-GR-002の origin_recheck_validation（V-SANKI-GR-009）は発見者自身の検証である。§5gの是正（27件）は「自己のV記録で遷移した24件」と「登録時にresolvedだった3件」を対象としたため、この2件を拾っていない（control/k_revalidation_targets.json に含まれない）。19_TAKENAKA（l.275）と22_SANKIの状況欄は revalidated と表示している。K-SANKI-GR-002の論拠（受注/売上比とラグの相関）は、個別監査が「探索的な標本内相関」と指摘した点（AUD-GEN-SANKI-02、open minor）と同じで、独立の再検証が意味を持つ。
2. **AUD-FIN-GEN-02（major、統合）住友商事FY2005→FY2006局面の分母欄の欠測を「なし」と表示し、分母膨張の局面数を誤っている。** 25_ALLの低下局面の表（l.194）は分母欄を「なし」とし、C-ALL-GF-001と【考察】は分母膨張の局面を6件・回復したものを2件（伊藤忠FY2017・鹿島FY2023）とする。台帳のC-SUMITOMO_CORP-GR-003・M-SUMITOMO_CORP-GR-035と09_SUMITOMO_CORP（l.23・81）は、FY2006の総資産+25.6%（6兆7,119億円→8兆4,305億円）と、翌期の回復の約91%が総資産の縮小によることを記録している。統合自身も歴史の節でこの91%を引用している。RUN-ALL-GF-02の出力（output.txt l.12）では、この局面の ta_growth が空である。入力（asset_obs.csv、capital_events.csv）に住友商事FY2006の総資産がなかったため、欠測が「分母なし」として扱われた。正しくは分母膨張の局面7件、回復3件で、住友商事FY2005局面は分母の往復による回復である。結論1〜6の向きは変わらない（比0.5〜2の判別力が低いという評価、経路の多様性はむしろ補強される）。
3. **AUD-FIN-GEN-03（minor、統合）統合の状態の記述が古い。** (a) 「記録の訂正の反映」（l.617）の「報告書03_CHUBUの本文は、連結の値と読める記述のまま未訂正」は、W7修正（AUD-GEN-CHUBU-01 resolved）後の03_CHUBU（l.86・133・277・415）と食い違う。(b) 「後継仮説への置換」（l.438）の「結論に影響1（24_EXEO、AUD-GEN-EXEO-S-01は修正待ち）」と限界6（l.632）の「結論に影響する対が1件（24_EXEO）残る」は、EXEO-general-W7FIX2とAUDIT-general-RS-W7の確認（general_successor_check.md l.21：resolved）で解消済み。(c) 「独立監査」（l.639）の「第2修正版の修正も、修正者以外の担当の再確認を待つ」は、冒頭の状態行と状況欄（AUDIT-general-RS-W7 pass_with_minor）と食い違う。(d) 「台帳の規模」（l.26）の反例の状態（再検証済み92、還元中11、解決2）は、時点の表示がなく、現在の台帳（総合の105件すべてrevalidated）と異なる。既存のopen minor（AUD-GEN-ALL-RS-01）はこれらを含まない。
4. **AUD-FIN-GEN-04（minor、統合）EXEOでのk=2反発の欠如を統合本文が扱っていない。** 統合はH-ALL-G-05と統合モデルの採算式で「専門工事ではτ≈2年の反発」を維持し、H-XG-01の状況を「支持1、mixed 3、判定不能3（W4〜W6）」と集計する。独立再検証V-KRV-G-008（contradicts）は、EXEOの都市インフラでFY2021 8.47%→FY2025 6.63%とk=2の反発が観察されないとし（C-KRV-G-011）、24_EXEO（l.357・418・449）はこれを後継版の例外として明記している。統合では自動生成の状況欄にだけ現れる。H-ALL-G-05は未検証と表示されているので結論の誤りではないが、【限界】共通モデルが適用されない企業・領域とH-XG-01の集計に加えるべきである。
5. **AUD-FIN-GEN-05（minor、03_CHUBU）K-CHUBU-GR-002の独立判定が本文に反映されていない。** 本文l.324は「反例としての向きは変わらない」とするが、独立再検証V-KRV-G-002は「真の反例とは言えない」（supports）とし、shared/models/general_k_revalidation.md は「偽」と記録している。自動生成の状況欄（l.459）にだけ「真の反例とは認めず」とある。本文で独立判定を併記すること。台帳の status=revalidated は「偽」の判定を表さないため、統括が状態の扱い（§5hのK-MEC-ER-003と同様の判断記録）を示すことも望ましい。
6. **AUD-FIN-GEN-06（minor、22_SANKI）** l.184「新しい反例K-SANKI-GR-001（open）」は、台帳の現在の状態（revalidated、V-ALL-GF2-001ほか）と異なる。時点を付けるか現在の状態に改めること。
7. **AUD-FIN-GEN-07（minor、08_TOYOTA_TSUSHO）** l.211「統合報告（ALL-general-W7）へ還元した（status returned）」は、台帳の現在の状態（revalidated、V-ALL-GF-001・002）と異なる。同上。

既存の工程で正しく扱われていた主な点（見落としがなかったもの）：原資料8件はすべて値・単位・期間・範囲が一致した。修正済みの3報告は、修正記録・再検証・本文の三者が一致した。棄却仮説を確立扱いする記述、独立性を欠くV記録、標本内の誤表示、個人名・順位付け・助言は見つからなかった。

## 判定

**needs_fix**

理由：major 2件がある。(1) 反例2件が独立再検証を経ずに revalidated とされており、利用者要件（反例を元の企業研究へ戻して独立に再検証する）と§5gの規則を満たしていない。これは記録の状態の誤りで、報告の本文は状況欄を通じてこの誤った状態を表示している。(2) 統合の低下局面の表で、欠測が「分母なし」と表示され、局面数が誤っている（欠測をゼロ扱いしない規則に反する）。どちらも局所的に直せる。(1)は状態をreturnedに戻して独立担当が再検証し、(2)は表・C-ALL-GF-001の訂正記録・考察の件数を直す。統合の結論1〜6と個別24本の主要結論の向きは変わらない。minor 5件は、統合の状態記述の更新、本文での独立判定の併記、状態表記の更新で足りる。修正後、修正者以外が再確認すれば pass_with_minor 相当になると見込む。

## 限界

- 抜き取りによる監査である。A（26点検・13結論）、B（8件）、C（棄却6・反例7・V記録14、V記録390件と未確認資料の引用35行は全数の機械的点検）、D（3報告・6項目）、E・F（25本の全文検索）の範囲外にある誤りは検出していない。
- Bの原資料は8件ともEDINETまたは会社サイトから直接取得できた。アクセス拒否のホストは使っていない。伊藤忠丸紅鉄鋼の値は決算説明資料（法定開示ではない）での確認である。
- 個人名の検査は文字列パターンと目視による。漢字の氏名だけが敬称なしで書かれた場合などは、検索で拾えない可能性がある。
- 統合のモデルラン（RUN-ALL-GF2-01〜03、RUN-ALL-GF-02）は再実行していない。出力と入力ファイルを読んで、住友商事の局面の扱いを確認した。
- 設備層の報告は、層の独立性の規則により読んでいない。両層の対応（AUDIT-final）は本監査の範囲外である。
- 機械検査の誤り493件（本層）は状態の誤りで、§5iの最終化（finalize_tasks.py）を経るまで残る。本監査はタスクの状態を変更しない。

---
## 統括注記（2026-12-06T21:28Z、AUD-FIN-ALL-02 への対応。監査者の記載は変更していない）
- 反例の件数は、正本（shared/counterexamples.jsonl）と対象仮説の layer 欄で数えると、第一層 105 件、設備層 91 件、計 196 件である。設備層の記録の「102 件」は、設備層の 91 件に一般層の K-XG-* 11 件を足した数と一致する。第一層の記録の「K-GCN-E-* 12 件を含めると 117 件」の K-GCN-E-* は、設備層の反例である。どちらの監査も「点検時点ですべて revalidated」とする判断に、件数の差は影響しない。
- ただし、第一層の点検時点で revalidated だった反例のうち 2 件（K-SANKI-GR-002、K-TAKENAKA-GR-001）は、独立の V 記録を欠いていた（AUD-FIN-GEN-01）。この 2 件は W7K3 で独立に再検証した（V-KRV3-G-001、V-KRV3-G-002）。
