# 最終独立監査（統合）

- タスク：AUDIT-final（二層を通した統合の最終独立監査。指定モデル opus/xhigh。本タスクの実行モデルは Opus 5.5〈claude-opus-5-5〉。推論設定の実値は本タスクの内部からは観測していない）。作成日：2026-12-06。
- 正本の時点：2026-12-06T21:17Z。FINAL-general-W7 は 21:13:51Z、FINAL-equipment-W7 は 21:16:31Z にマージ済みである（control/merge_log.jsonl l.215・216）。
- 対象：正式報告書 50 本（reports/general/01〜24・25_ALL.md、reports/equipment/01〜24・25_ALL.md）と、層ごとの最終監査 2 本（audit/reviews/final_general.md、audit/reviews/final_equipment.md）。
- 独立性：本監査者は、上の 50 本と 2 本の監査のいずれについても、執筆・監査・修正・再検証に関わっていない。
- 結論の要旨：open の major が 2 件ある（AUD-FIN-GEN-01、AUD-FIN-GEN-02）。そのため、末尾の判定は needs_fix とした。

## 範囲と方法

1. 読んだもの：RUNBOOK.md の最終節（最終統括）、control/plan.md §5f〜§5i、二層の最終監査（control/inbox/FINAL-general-W7/ と FINAL-equipment-W7/ の files・issues.csv・manifest.json。マージ後の audit/reviews/final_general.md・final_equipment.md と同一であることを cmp で確認）、audit/reviews/general_individual_audit.md と equipment_individual_audit.md、control/resource_log.csv。
2. 機械検査：`python3 tools/check.py --mode final` を 2 回実行した。1 回目は設備層のマージ前、2 回目は 21:17Z のマージ後である。全件を分類するため、`--max-errors 100000` でも実行した。
3. 集計：`python3 tools/stats.py` を 21:17Z に実行し、その出力をそのまま転記した。
4. 台帳は Python で必要な行だけを抽出した。対象は evidence/{sources,reviews,claims,metrics,hypotheses,validations}.jsonl、shared/counterexamples.jsonl、audit/issues.csv、registry/tasks.csv、tools/finalize_tasks.py である。
5. 本監査で独自に行った確認：
   - (1) 層の独立性：正規表現による ID の名前空間判定と、台帳の layer による判定を併用した。
   - (2) 層監査が報告どおりに点検したか：各層で原資料 1 件と記録・本文数件を開き直した。
   - (3) major の扱い：各 major に owner があり、層監査の判定に反映されているかを確認した。
6. 原資料：EDINET の PDF 3 件（S100YISC、S100YIKH、S100YAY4）を disclosure2dl.edinet-fsa.go.jp から直接取得し、`pdftotext -layout` で読んだ。3 件とも HTTP 200 だった。アクセス拒否のホスト（tepco.co.jp、kepco.co.jp、chuden.co.jp、takasago.co.jp、jftc.go.jp、meti.go.jp）には接続していない。第三者の抽出サービス・キャッシュ・ミラーも使っていない。
7. 書込みは本受け箱だけである。報告書・台帳・登録簿は変更していない。出力先については、指定の audit/final_audit.md だと `merge_inbox.py --dry-run` が「output dest not allowed」となった。そのため、manifest.json の出力先を audit/reviews/final_audit.md に変えた。registry の artifact と finalize_tasks.py は audit/final_audit.md を見るので、統括の対応が要る（AUD-FIN-ALL-06）。冒頭で読み取りの git コマンド（log・status）を 1 回実行したが、本監査の根拠には使っていない。同じ事実は plan.md §5i と merge_log で確認した。作業ファイルは /tmp/claude-0/s/525046745842/scratchpad/raw/AUDIT-final/ にある（check.json、check_full.json、check2.json、check_full2.json、stats.txt、stats2.txt、xlayer.txt）。これらは正本ではない。

## 機械検査（check.py --mode final：エラー件数と内訳、実質監査との区別）

- 1 回目（設備層の最終監査のマージ前）：error_count 819。2 回目との差は、`unmerged inbox FINAL-equipment-W7` の 1 件だけである。
- 2 回目（21:17Z）：companies 24、tasks 767、reports 50、error_count **818**、warnings 0。record_counts は、sources 1,434、reviews 1,613、claims 3,982、metrics 7,060、hypotheses 473、validations 943、transfers 267、counterexamples 196。

| 区分 | 件数 | 性質 |
|---|---|---|
| unfinished/unreviewed general-<CID>・general-ALL（registry/reports.csv で status＝reviewed） | 25 | 状態（§5i の最終化待ち） |
| unfinished/unreviewed equipment-<CID>・equipment-ALL（同上） | 25 | 状態（同上） |
| unfinished task（第一層）：14領域 336、report 25、snapshot・hypotheses・validation・model 96、XFER-general 8、AUDIT-general-individual 1 | 466 | 状態（報告が done になるまで進めない） |
| unfinished task（第二層）：10工程 240、report 25、XFER-equipment 8、AUDIT-equipment-individual 1 | 274 | 状態（同上） |
| unfinished task `<CID>-ID`（層共通、24社） | 24 | 状態。§5i の条件は、identity.json が verified で、W1 の 2 タスクの照合が一致すること |
| unfinished task AUDIT-final | 1 | 状態。本記録のマージ待ち。coordinator が owner の major が open の間は、finalize_tasks.py が done に進めない（tools/finalize_tasks.py l.95〜99） |
| report cites superseded hypotheses equipment-ALL: [H-XG-01] | 1 | **内容**。AUD-FIN-EQU-04（open minor）と同じ点 |
| open major audit AUD-FIN-GEN-01、AUD-FIN-GEN-02 | 2 | **内容**。最終監査の指摘が未解決 |
| 計 | 818 | 状態 815・内容 3 |

実質監査との区別：

- 機械検査が示すのは、登録簿の状態と、記録どうしの機械的な整合だけである。内容の誤りとして機械検査に出た 3 件は、どれも層の最終監査がすでに指摘している。
- 逆に、層の監査が実質点検で見つけた誤りの多くは、機械検査では検出できない。例は AUD-FIN-GEN-02（入力の欠落が「分母なし」と表示されたこと）、AUD-FIN-EQU-01〜08、本監査の AUD-FIN-ALL-01〜06 である。したがって、機械検査の残エラーが状態だけになっても、実質監査の合格を意味しない。
- 照合の注記：層監査の内訳は、第一層 493 件、第二層 301 件である。どちらも層共通の `<CID>-ID` 24 件を数えていない。493＋301＋24＝818 で、総数と一致する。
- AUD-FIN-GEN-01 を受けて、check.py に反例の独立性の規則が加わった（plan.md §5i、21:14Z）。この規則は現在、違反を検出していない。対象の 2 件は returned に戻されているためである（shared/counterexamples.jsonl の status_history、2026-12-06T21:14:04Z、by coordinator）。

## 正本からの集計（stats.py の数値をそのまま）

2026-12-06T21:17Z の `python3 tools/stats.py` の出力である。

| 項目 | 値 |
|---|---|
| 資料数 | 1,434（原典単位 1,236）。access_status：full 496、partial 791、not_retrieved 60、metadata_only 87 |
| 査読数・全文査読数 | 査読 1,613。coverage は full 399（全文査読数）、partial 813、excerpt 242、metadata 159 |
| 主張数 | 3,982。層別は general 2,159、equipment 1,823。種類は fact 3,306、inference 484、estimate 122、interpretation 70。反対証拠を持つ主張 20 |
| 指標数 | 7,060。metrics_null_values 0 |
| 仮説数 | 473。status は registered 282、candidate 171、rejected 13、untestable 7。後継に置き換えられた仮説 203 |
| 検証結果 | 943。verdict は mixed 364、contradicts 198、inconclusive 194、supports 187。is_out_of_sample＝True は 775 |
| 移転 | partially_supported 95、refuted 62、supported 57、not_applicable 28、proposed 13、testing 12 |
| 反例 | 196（revalidated 194、returned 2） |
| 欠測 | 本文を取得していない資料は not_retrieved 60・metadata_only 87。指標の null 値は 0 |
| 監査指摘 | critical：resolved 4。major：resolved 85、open 2。minor：resolved 165、open 85 |
| タスク | 767（reviewed 674、verified 64、planned 27、done 2） |
| 完成本数 | 正式報告書 50 本はすべて reviewed で、**done は 0 本**（§5i の最終化前） |
| モデルラン | 104 件（RUN-ALL-E-01〜RUN-XG-04） |

集計の読み方：

- 欠測は、値が null の記録としては台帳に入らず、記録が無いこととして表れる。そのため、metrics_null_values＝0 は欠測が無いことを意味しない。統合の表では「台帳になし」と表示されている。AUD-FIN-GEN-02 は、記録が無かったことが「分母なし」と誤って表示された例である。
- 反例の層別（仮説の layer による。本監査の集計）は、general 105（revalidated 103、returned 2）、equipment 91（すべて revalidated）である。
- open の指摘の層別（本監査の集計）は、第一層が major 2・minor 46、アクセス方針の W2-ACC-03（minor）が 1、第二層が minor 38 である。

実測の利用状況：

- 週次の利用割合は、この環境から観測できない。推定もしない。記録は control/resource_log.csv にある（2026-12-06T16:50Z 行「週次利用率はこの環境から観測不能。推定値は記録しない」）。
- 同ファイルにある累計の代理指標の最後の値は、279,470,804（cost_weighted、2026-12-06T20:33Z 行、実行中の run を含む）である。それ以降の行は run ごとの subagent_tokens である。最終監査 3 体の行は、21:17Z 時点では未記録である。
- モデルの実績（resource_log の model_actual 列、72 行）：opus（Opus 5.5）57 行、sonnet（Sonnet 5.5）10 行、その他（coordinator・「—」）5 行。

## 第一層の最終監査の要旨と判定

FINAL-general-W7（audit/reviews/final_general.md）の判定は **needs_fix**（major 2・minor 5）である。

- 点検の範囲：
  - A：統合の 13 結論について、個別報告 2 本ずつを照合した（26 件）。
  - B：原資料を 8 件再照合した（EDINET 7 件、伊藤忠丸紅鉄鋼の決算資料 1 件）。
  - C：棄却仮説 6 件、反例 7 件、V 記録 14 件を確認した。V 記録 390 件の独立性と、未確認資料を引用する 35 行は全数を機械的に点検した。
  - D：修正履歴 3 本、E：開示と限界、F：倫理を確認した。
- 指摘（すべて audit/issues.csv に取り込み済みで、open）：
  - AUD-FIN-GEN-01（major、owner coordinator）：K-SANKI-GR-002 と K-TAKENAKA-GR-001 が、独立の再検証を経ずに revalidated になっていた。
  - AUD-FIN-GEN-02（major、ALL-general-W7FIX）：25_ALL l.194 の住友商事 FY2005→FY2006 局面で、分母欄の欠測が「なし」と表示され、分母膨張の局面数が誤っている（正しくは 7 件・回復 3 件）。
  - AUD-FIN-GEN-03・04（minor、ALL-general-W7FIX）、AUD-FIN-GEN-05（minor、CHUBU-general-W7FIX）、AUD-FIN-GEN-06（minor、SANKI-general-W7FIX）、AUD-FIN-GEN-07（minor、TOYOTA_TSUSHO-general-W7FIX）。
- 統括の対応（plan.md §5i、21:14Z）：
  - AUD-FIN-GEN-01：2 件を returned に戻し、W7K3（XFER-general-K3-W7K）で独立に再検証している。再発防止の規則を check.py に加えた。
  - AUD-FIN-GEN-02 と minor 5 件：AUDIT-final の後に、修正と独立再検証を 1 回にまとめて行う（tag F）予定である。
  - AUD-FIN-GEN-05 について：反例の status は処理の段階を表し、真偽は表さない、と判断した。
- 本監査の評価：
  - 判定は、指摘の内容と重大度に整合している。major の 2 件は、それぞれ利用者要件（反例を発見元へ戻して独立に再検証すること）と、欠測をゼロ扱いしない規則に反するので、major は妥当である。
  - 点検が実際に行われたことを、次節の G1〜G4 で再現して確認した。
  - 誤りが 1 件ある。C-2 節（final_general.md l.105）は「K-GCN-E-* 12 件を含めると 117 件」と書く。しかし K-GCN-E-001〜012 が挑む仮説は H-OBAYASHI-E-01 などの設備層の仮説で、これらは設備層の反例である（AUD-FIN-ALL-02）。判定への影響はない。

## 第二層の最終監査の要旨と判定

FINAL-equipment-W7（audit/reviews/final_equipment.md）の判定は **pass_with_minor**（critical 0・major 0・minor 9）である。

- 点検の範囲：
  - A：統合の 11 結論 × 2 本＝22 件を照合した。
  - B：原資料を 8 件再照合した（9 原典を再取得。新菱の応募資料 PDF は画像のみで、段階別の値は未確認）。
  - C：記録 23 件を確認した。V 記録の独立性と、標本外ラベルの重なりは全数を集計した。
  - D：修正 3 系列、E：開示 12 件、F：倫理を確認した。
- 指摘：
  - AUD-FIN-EQU-01〜04（25_ALL、ALL-equipment-W7FIX）
  - AUD-FIN-EQU-05（05_SOJITZ）、06（19_TAKENAKA）、07（06_MARUBENI）、08（04_JPOWER）。いずれも各社の W7FIX が owner で、open。
  - AUD-FIN-EQU-09（coordinator）は resolved である。issues.csv の resolution 欄によれば、docs/02 に v1.3 追補として is_out_of_sample の定義を明記し、S1 感度の記述の限定は ALL-equipment-W7FIX3 で扱う。
- 本監査の評価：
  - 判定は所見と整合する。major は無い。
  - AUD-FIN-EQU-01 は、25_ALL が独立判定で否定された反例を予測不成立として数えている点で、内容の誤りである。ただし、同じ型の第一層の指摘（AUD-FIN-GEN-05）も minor とされており、両層の重大度の付け方は揃っている。
  - 点検が実際に行われたことを、次節の E1〜E3 で再現して確認した。
  - 監査記録に事実の誤りが 2 点ある。
    - (a) B6・E11・限界の節と、AUD-FIN-EQU-07 の evidence 欄は、丸紅の FY2025 有報が「台帳になし」「書類番号は特定していない」とする。実際には、共有の資料台帳に S-MARUBENI-G-001（EDINET S100YAY4、第102期）がある（E4、AUD-FIN-ALL-01）。この誤りは AUD-FIN-EQU-07 の結論を弱めず、むしろ補強する。
    - (b) C-2 節（final_equipment.md l.111）の「設備層の反例 102 件」は、台帳では 91 件である（AUD-FIN-ALL-02）。102 は、91 件に第一層の K-XG-* 11 件を加えた数と一致する。判定への影響はない。

## 層の独立性

方法：

- 50 本の全行から ID を抽出し、二つの方法で判定した。
  - 名前空間の末尾：設備層は -E・-ER・-EF・-E<数字>・XE（KRV-E・KRV2-E を含む）、第一層は -G・-GR・-GF・-GF<数字>・-G<数字>・XG。
  - 台帳の layer：claims・hypotheses は layer 欄、validations と counterexamples は仮説の layer で判定した。
- 所見の記録（C・M・H・V・K・X・R・RUN）と、資料の記録（S。sources.jsonl に layer 欄はなく、原典は両層で共有される）を分けて扱った。
- 走査スクリプト：/tmp/claude-0/s/525046745842/scratchpad/raw/AUDIT-final/scripts/xlayer.py・xlayer2.py。結果：xlayer.txt。

結果：

1. **第一層の報告 → 設備層の所見 ID：0 件**。本文・自動ブロックとも、-E 系・XE・KRV-E の C・M・H・V・K・X・R・RUN は見当たらない。監査 ID（AUD-EQU・AUD-ALL-EQU・AUD-FIN-EQU）と reports/equipment/ へのパスも 0 件である。
2. **第一層の報告 → 設備層の名前空間の資料 ID**：
   - 179 か所は、自動出典表（AUTO-SOURCES）の最終列にある。この列は、同じ原典の重複登録を指すだけで、使用ではない。
   - 直接の使用は、次の 3 資料（例外として列挙する）。
     - reports/general/10_ITOCHU.md l.15・264・304・305：S-ITOCHU-E-005・S-TRG-E-008（伊藤忠の有報第96・97期）。第一層の修正担当が自ら読んだ査読記録がある（R-ITOCHU-GF-004・R-ITOCHU-GF-003）。
     - reports/general/25_ALL.md l.675：S-HVC-E-023（三機工業の有報第97期、EDINET S100LKCW）。同じ原典を第一層が S-HVC-G-006 として査読している。
   - いずれも原典の利用で、設備層の所見には依存していない。
3. **設備層の報告 → 第一層の所見 ID：reports/equipment/25_ALL.md だけで、計 4 行**。
   - l.12・l.303（本文）：K-EXEO-GR-001、H-XG-01。
   - l.571・l.668（自動出典表）：K-EXEO-GR-001、H-XG-01。
   - これは、設備の統合監査の指摘 AUD-ALL-EQU-16 が求めた照合である（audit/reviews/equipment_ALL.md l.128。再検証は audit/reviews/equipment_ALL_recheck.md l.37 で confirmed）。
   - 照合の範囲は、共有の反例台帳（shared/）の記載にとどまり、独立考察の凍結後に行われている（docs/04 l.4 の「波6：両層横断比較」）。
   - 本文はこの範囲を明示している（l.12「第一層（一般層）の記録は…読んでいない」、l.303「照合はこの要約の範囲にとどめる」）。
   - 結論は、設備層自身の K-EXEO-ER-002 に置かれている。l.303 の 7.12%→5.19% は、反例台帳の記載から引いた値で、設備層が原典で確かめた値ではない。本文は、その旨を「要約によれば」と示している。
   - **plan.md §5i（21:01Z）が AUDIT-final に委ねた判断**：本監査は、この層をまたぐ参照を許容し、独立性の侵害とはしない。ただし、後継 H-ALL-G-05 の併記が欠けている（AUD-FIN-EQU-04、open minor）。check.py の内容エラー 1 件は、これが直るまで残る。
4. **設備層の報告 → 第一層の名前空間の資料 ID**：
   - 83 か所は、自動出典表の最終列（同じ原典の重複登録）にある。
   - 直接の使用は 21 資料で、そのうち 19 資料には設備層の査読記録がある。
     - 01_TEPCO l.13・45・240・283：S-TEPCO-G-001（R-TEPCO-ER-002・R-TEPCO-EF-001）
     - 03_CHUBU l.15・16・314・348〜354：S-CHUBU-G-002、S-PWR-G-001〜003・005（R-CHUBU-ER-005〜009）
     - 11_MISI：S-MISI-G-008・017（R-MISI-ER-008・009）
     - 14_MJD l.85・441・490〜495、25_ALL l.474〜480：S-RED-G-020・021・023〜025、S-MJD-G-008（R-MJD-EF-001〜006）
     - 15_SHIMIZU l.13・18・20・83・84・91・94・215・492・552・555・556、25_ALL l.464：S-SHIMIZU-G-001・003、S-GCN-G-003（R-SHIMIZU-EF-010、R-SHIMIZU-ER-004・005）
     - 20_TAKASAGO l.24・39・548・572・610：S-HVC-G-014（R-TAKASAGO-ER-007）
     - 23_KANDENKO l.16・21・469・540：S-EIC-G-018（R-KANDENKO-ER-004）
   - **設備層の査読記録が無い例外は 2 件**である。
     - reports/equipment/11_MISI.md l.21・64・84・598 の S-MISI-G-001：査読は R-MISI-G-001（MISI-general-W1）だけである。l.21 は、3 資料とも「本研究のタスクが原典を自ら再読」したと書くが、挙げられた査読 2 件はほかの 2 資料のものである（AUD-FIN-ALL-03）。
     - reports/equipment/21_SHINRYO.md l.468・513 の S-SHINRYO-G-027：C-SHINRYO-ER-013・014 と C-SHINRYO-EF-003 の根拠である。主張の rationale 欄は「本タスクで2026-12-06に原文を再読」とするが、設備層の査読記録が無い。査読は R-SHINRYO-G-027（SHINRYO-general-W1）だけである（AUD-FIN-ALL-04）。
5. 二つの統合の照合：
   - 設備の 25_ALL（l.303）は、K-EXEO-GR-001 と自層の K-EXEO-ER-002 から、H-ALL-E-02 の適用範囲を、受注時に価格を改定できる工種に限っている。
   - 第一層の 25_ALL は、採算式 r·ΔP(t−τ) で τ≈2 年を維持し、EXEO の例外（V-KRV-G-008）を本文で扱っていない（AUD-FIN-GEN-04、open minor）。
   - 両者は矛盾しない。ただし、例外を本文で扱う程度に非対称がある。AUD-FIN-GEN-04 を修正すれば解消する。

結論：

- 所見のレベルでは、層の独立性に違反は無い。設備から第一層への例外は 25_ALL の 4 行で、上記のとおり許容する。第一層から設備への例外は無い。
- 資料のレベルでは、他層が登録した原典の利用は 24 資料（第一層 3、設備層 21）である。自層の査読記録が無いものは 2 件（設備層）である。

## 本監査自身の追加確認

| # | 対象 | 確認内容 | 根拠ID・原資料 | 結果 |
|---|---|---|---|---|
| G1 | 第一層 B1（原資料） | 04_JPOWER l.37 の「自己資本比率37.6%」「ROE 4.3%」が、M-JPOWER-G-050・051（FY2025、連結、S-JPOWER-G-002）と原典に一致するか | EDINET S100YISC（電源開発、第74期、2025-04-01〜2026-03-31）の「(1) 連結経営指標等」：自己資本比率 37.6、自己資本利益率 4.3 | ○ 層監査の B1 を再現できた |
| G2 | 第一層 AUD-FIN-GEN-02（記録） | 欠測が「なし」と表示された経緯 | 25_ALL l.194「住友商事 FY2005→FY2006 … なし」。evidence/model_runs/RUN-ALL-GF-02/output.txt l.12（SUMITOMO_CORP 2005→2006、ta_growth=[]）。C-SUMITOMO_CORP-GR-003（総資産 +25.6%）。M-SUMITOMO_CORP-GR-035（FY2006 総資産 8,430,477 百万円、S-SUMITOMO_CORP-G2-002） | ○ 指摘どおり |
| G3 | 第一層 AUD-FIN-GEN-01（記録） | 是正の状況 | shared/counterexamples.jsonl：K-SANKI-GR-002・K-TAKENAKA-GR-001 は status＝returned。status_history は revalidated→returned（coordinator、2026-12-06T21:14:04Z、ref は AUD-FIN-GEN-01）。独立の V 記録はまだ無い | ○ 着手済み。未解決なので open は正しい。19_TAKENAKA l.275 の本文「改訂版で吸収済み（revalidated）」は、W7K3 の結果に応じて見直しが要る |
| G4 | 第一層 AUD-FIN-GEN-03(a)（本文） | 03_CHUBU の訂正済みの値 | 03_CHUBU l.86「提出会社61.1%、連結23.2%（期ずれ補正後23.9%）」 | ○ 統合の「未訂正」という記述が古いことを確認した |
| E1 | 第二層 B8（原資料） | 25_ALL l.60 のトーエネックの空調管工事 2,466／19,762 百万円（12.5%）と、l.204 の「電力グループ」定義での 0.6〜12.5%（下限値）、「中部電力グループ」の範囲 | EDINET S100YIKH（株式会社トーエネック、第108期、2025-04-01〜2026-03-31）の完成工事高の表：空調管工事 中部電力グループ 2,466・官公庁 559・一般民間 16,736・計 19,762。注記「中部電力㈱、中部電力パワーグリッド㈱、中部電力ミライズ㈱」 | ○ 層監査の B8 を再現できた |
| E2 | 第二層 C7・AUD-FIN-EQU-01（記録） | K-MEC-ER-003 の独立判定と 25_ALL の記述 | V-KRV-E-015（XFER-equipment-W7K、H-XE-05、inconclusive、「登録済みの予測に対する反例としては成立しない」）。25_ALL l.265「建物側指標の開示主体（K-MEC-ER-003）でも予測が崩れる」、l.340 | ○ 指摘どおり |
| E3 | 第二層 C10・E11（本文） | AUD-FIN-EQU-05・07 が指す本文 | 05_SOJITZ l.458「別担当による検証を待つ」（台帳では K-SOJITZ-ER-001 は revalidated）。06_MARUBENI l.83「有価証券報告書で確認できる最新はFY2024」 | ○ 指摘どおり |
| E4 | 第二層 B6・AUD-FIN-EQU-07 の前提 | 丸紅の FY2025 有報が台帳にあるか | evidence/sources.jsonl：S-MARUBENI-G-001（EDINET S100YAY4、FY2025、MARUBENI-general-W1、partial）。原典を取得し、丸紅株式会社 第102期（2025-04-01〜2026-03-31）、提出日 2026年6月12日 を確認した | × 層監査の「台帳になし」「書類番号を特定していない」は誤り（AUD-FIN-ALL-01）。指摘の向きは変わらない |
| E5 | 両層の C-2（反例の件数） | 層別の件数 | 仮説の layer による集計：general 105・equipment 91。ID の名前空間では E 59・ER 22・XE 10（設備）、G 67・GR 27・XG 11（第一層）。K-GCN-E-001〜012 の仮説は H-*-E-*（設備） | × 両層の監査に層の帰属の誤りがある（AUD-FIN-ALL-02）。どちらも「すべて revalidated」という判断には影響しない |
| M1 | major の owner と判定への反映（全台帳） | open の major と owner、各層の判定 | audit/issues.csv：open の major は AUD-FIN-GEN-01（coordinator）と AUD-FIN-GEN-02（ALL-general-W7FIX）の 2 件だけ。どちらも owner があり、final_general.md の判定 needs_fix の理由に明記されている。第二層は major 0 で、pass_with_minor と整合する。resolved の critical・major 89 件は、すべて resolution と recheck を持つ。open の指摘 87 件は、すべて owner を持つ | ○。ただし、finalize_tasks.py l.51〜56 は、報告を done にする条件として、その報告の執筆・修正タスクが owner の major だけを見る。そのため、coordinator が owner の AUD-FIN-GEN-01 は、表示先の 19_TAKENAKA・22_SANKI（第一層）を止めない。止まるのは AUDIT-final だけである（l.95〜99）。check.py の「open major audit」が全体を止めるので実害は小さいが、規則に穴がある（AUD-FIN-ALL-05） |
| M2 | 開示の現況 | 最終監査の minor が、報告の自動の状況欄に入っているか | reports/general/22_SANKI.md l.271（未解決 5 件に AUD-FIN-GEN-06 を含む）。reports/equipment/06_MARUBENI.md l.466（未解決 9 件に AUD-FIN-EQU-07 を含む） | ○ 抜き取りの 2 本で反映を確認した |

## 残る限界と未完了（記録に基づく）

1. **完成していない**：正式報告書 50 本はすべて reviewed で、done は 0 本である。タスクは done 2・planned 27 で、planned には `<CID>-ID` 24、AUDIT-general-individual、AUDIT-equipment-individual、AUDIT-final が含まれる。§5i の最終化（finalize_tasks.py）は未実行で、報告書は実証の面でまだ完成扱いにできない。
2. **未解決の major（2 件）**：
   - AUD-FIN-GEN-01：W7K3 による 2 件の反例の独立再検証が未了である。V 記録が無く、反例は returned のまま。
   - AUD-FIN-GEN-02：統合の低下局面の表、C-ALL-GF-001、【考察】の件数の修正と、その独立再検証が未了である（plan.md §5i の tag F）。
3. **未解決の minor（85 件）**：第一層 46、W2-ACC-03 が 1、第二層 38 である。このうち最終監査の minor は、AUD-FIN-GEN-03〜07 と AUD-FIN-EQU-01〜08 の 13 件である。§5f の資源規則により、各報告の「独立監査の状況」で開示している。本監査の AUD-FIN-ALL-01〜06（すべて minor）は、マージ後にこれに加わる。
4. **本文を取得していない資料**：not_retrieved 60 件、metadata_only 87 件。報告が未確認として扱っている主な例は次のとおり。
   - 公取委の原文（02_KEPCO、S-KEPCO-G-010）
   - 経産省の事業再編計画の資料（21_SHINRYO、第一層の C-HVC-G-022、設備層の S-SHINRYO-E-024）
   - 公取委・東京高裁の記録（24_EXEO、S-EXEO-G2-009・010）
   - 新菱の応募資料 PDF（画像のみで、段階別の値 A1〜C4 は原典で未確認）
   - 丸紅の FY2025 有報は、正本には S-MARUBENI-G-001 としてあるが、設備層は読んでいない（06_MARUBENI l.91）。
   - 拒否されたホストの資料は、どの層でも迂回して取得していない。
5. **未検証の改訂仮説**：
   - 統合が改訂した現行版のうち、V 記録が 0 のもの：H-ALL-G-01〜06（第一層）、H-ALL-E-01・02・07、H-ALL-EF-04・05・08（第二層）。
   - 後継に置き換えられていない現行版のうち、registered で V 記録が 0 のもの：第一層 14、第二層 17。untestable は 7。
   - V-OBAYASHI-EF-001 の予測の窓（2027〜29 年）はまだ来ていない。
6. **記録の粒度**：is_out_of_sample は二値で、標本内外が混在する標本を区別できない。AUD-FIN-EQU-09 で定義は明記されたが、既存の記録は書き換えていない。第二層 25_ALL の S1 感度は、情報を持たないままである。
7. **層をまたぐ参照**：設備 25_ALL の H-XG-01 に後継 H-ALL-G-05 が併記されていない（AUD-FIN-EQU-04）。このため、check.py の内容エラー 1 件が残る。
8. **本監査の限界**：
   - 抜き取りの監査である。原資料は 3 件、層監査の点検の再現は 8 件にとどまる。
   - 50 本の全文は通読していない。層の独立性は、ID の正規表現と台帳の layer による走査である。範囲表記（例「S-CHUBU-ER-001〜S-CHUBU-ER-004」）の中間の ID は数えていない。ID を伴わない文の転記は、この走査では検出できない。
   - 個人名・優劣・助言の走査は、層監査の F 節に依拠し、再実行していない。
   - 件数と状態は 21:17Z 時点のもので、その後の W7K3・修正・最終化で変わる。
   - 最終監査 3 体の資源の行は、resource_log にまだ無い。
9. **出力先の不一致**：本記録のマージ先は audit/reviews/final_audit.md である。registry と finalize_tasks.py の artifact は audit/final_audit.md である（AUD-FIN-ALL-06）。

## 判定

判定：needs_fix
理由：

- open の major が 2 件あり、どちらも未解決である。
  - AUD-FIN-GEN-01（owner coordinator）：反例 2 件の独立再検証が未了。
  - AUD-FIN-GEN-02（owner ALL-general-W7FIX）：統合報告の表で、欠測が「分母なし」と表示されている。
- 正式報告書 50 本のうち、done は 0 本である。
- 層の独立性は、所見のレベルで保たれている。両層の監査が行ったと報告する点検は、本監査が抜き取った 8 件で再現できた（その過程で、層監査の記録の誤り 2 点が見つかった：AUD-FIN-ALL-01・02）。
- pass_with_minor に進む条件は次のとおり。
  1. W7K3 が、発見元以外の V 記録で 2 件の反例を再検証し、その結果を 19_TAKENAKA・22_SANKI の表示にも反映すること。
  2. AUD-FIN-GEN-02 を修正し、修正者以外が再確認すること。
  3. §5i の規則で最終化すること。
- minor（既存の 85 件と、本監査の AUD-FIN-ALL-01〜06）は、開示を続けることを条件に残しうる。
- 最終化の前に、本記録を registry の artifact（audit/final_audit.md）に置く必要がある（AUD-FIN-ALL-06）。

---
## 統括による事後記録（2026-12-06T21:44Z。監査者の記載と判定は変更していない）
本監査の判定（needs_fix）の根拠になった未解決の major 2 件と、本監査と層別の最終監査で出た minor は、次のように扱った。最終監査そのものは再実施していない。

| 指摘 | 重大度 | 対応 | 確認 |
|---|---|---|---|
| AUD-FIN-GEN-01 | major | 両反例を returned に戻し、W7K3（XFER-general-K3-W7K）が独立に再検証した（V-KRV3-G-001 mixed、V-KRV3-G-002 contradicts）。check.py に独立 V の規則を追加した | check.py の通常検査で errors 0。結果は AUD-FIN-GEN-K3-01/02 として発見元の報告へ還元し、AUDIT-general-RSF-W7 で confirmed |
| AUD-FIN-GEN-02 | major | ALL-general-W7FIX3 が RUN-ALL-GF3-01 で再実行し、表・考察・結論 3 を訂正した。訂正記録 C-ALL-GF-001→C-ALL-GF3-001 を登録した | AUDIT-general-RSF-W7 confirmed（再実行の出力が一致） |
| AUD-FIN-GEN-03〜07、AUD-FIN-EQU-01〜08、AUD-FIN-ALL-03・04 | minor | W7FIX3（両層 12 報告）で修正した | AUDIT-general-RSF-W7・AUDIT-equipment-RSF-W7 で全件 confirmed |
| AUD-FIN-EQU-09、AUD-FIN-ALL-01・02・05・06 | minor | 統括が対応した。docs/02 の追補、evidence の訂正の付記、最終監査の記録への注記、finalize_tasks の規則、artifact の変更 | audit/issues.csv の resolution に記録 |

最終の再検証で新しく出た minor 5 件（AUD-GEN-ALL-RSF-01・02、AUD-GEN-TAKENAKA-RSF-01、AUD-EQU-MARUBENI-RSF-01、AUD-EQU-SHINRYO-RSF-01）は修正の回を重ねず、各報告の「独立監査の状況」に開示した（control/plan.md §5i）。
