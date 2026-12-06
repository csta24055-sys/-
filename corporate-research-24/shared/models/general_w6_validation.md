# 総合｜W5改訂仮説の独立検証・分岐整理・反例還元

- 作成：XFER-general-W6V（独立の事後検証、opus/high）、2026-12-07
- 対象は総合層の仮説のうち、`provenance_task` がW5で、status が registered の48件である（W5の報告書担当が作成・改訂し、自ら検証できなかったもの）。各仮説に検証記録V-VAL-G-001〜048を1件ずつ作成した。
- 判定の内訳：supports 11、mixed 4、contradicts 0、inconclusive 33。予測窓（FY2026通期以降）が未到来の仮説は、すべてinconclusiveとし、必要なデータと判定期日を記録した。
- 作成者外のデータは次のとおり。
  - 有報の原本を再取得したもの（EDINET）：
    - 住友商事：第148期・第151期・第153期・第158期（S-SUMITOMO_CORP-G2-001、S-SUMITOMO_CORP-G-002、S-TRG-G-002、S-SUMITOMO_CORP-G-001）
    - 鹿島：第125期・第127期・第129期（S-KAJIMA-G-003・005・001）
    - 大成：第161期・第163期・第164期・第166期（S-GCN-G-012〜014、S-TAISEI-G2-001）
    - 竹中：第84期・第86期・第88期（EDINET S100NQ9V、S-GCN-G-021、S-TAKENAKA-G-001）
    - 清水：第119期・第121期・第122期・第124期（S-GCN-G-003・004、S-SHIMIZU-G-002・001）
    - 関電：第96期（S-KEPCO-G-004）
  - 台帳の他社系列：伊藤忠・J-POWER・東京電力の比率、豊田通商の損失年、両電力のFY2026上期のセグメント。
- 新規資料の登録はない（再取得はすべて既存の資料IDの原本）。このため査読記録は追加していない。新菱のFY2026決算書は会社サイトに未掲載（HTTP 404、2026-12-07照会）で、取得していない。
- 独立性：本タスクは検証対象の仮説を作成していない。統合仮説H-VAL-G-01〜08は登録のみで、自ら検証していない。報告書（reports/general/）は記録訂正の参照確認だけに使い、判定の根拠にしていない。設備層は読んでいない。

## 1. 検証表

| 仮説 | 作成タスク | 判定 | 検証ID | 主な根拠ID | 作成者外 | 判定期日 |
|---|---|---|---|---|---|---|
| H-KEPCO-GR-02 | KEPCO-general-W5 | mixed | V-VAL-G-001 | M-ITOCHU-GR-033、M-ITOCHU-G2-109、M-ITOCHU-GR-034、M-ITOCHU-GR-036 | ○ | 予測2：次の大幅低下の事例 |
| H-TOYOTA_TSUSHO-GR-02 | TOYOTA_TSUSHO-general-W5 | supports | V-VAL-G-002 | S-SUMITOMO_CORP-G2-001、S-SUMITOMO_CORP-G-002、S-TRG-G-002、S-SUMITOMO_CORP-G-001 | ○ | 2029-06（FY2028有報） |
| H-MARUBENI-GR-04 | MARUBENI-general-W5 | supports | V-VAL-G-003 | S-SUMITOMO_CORP-G2-001、S-SUMITOMO_CORP-G-002、S-TRG-G-002、S-SUMITOMO_CORP-G-001 | ○ | 2029-06 |
| H-SOJITZ-GR-01 | SOJITZ-general-W5 | supports | V-VAL-G-004 | S-SUMITOMO_CORP-G2-001、S-SUMITOMO_CORP-G-002、S-TRG-G-002、S-SUMITOMO_CORP-G-001 | ○ | 2029-06 |
| H-TOYOTA_TSUSHO-GR-01 | TOYOTA_TSUSHO-general-W5 | mixed | V-VAL-G-005 | M-ITOCHU-GR-033、M-ITOCHU-G2-109、M-ITOCHU-GR-034、M-ITOCHU-GR-037 | ○ | 次のショック後3年 |
| H-MARUBENI-GR-03 | MARUBENI-general-W5 | supports | V-VAL-G-006 | M-ITOCHU-GR-033、M-ITOCHU-G2-109、M-ITOCHU-GR-034、M-ITOCHU-GR-037 | ○ | 次のショック後3年 |
| H-SUMITOMO_CORP-GR-001 | SUMITOMO_CORP-general-W5 | inconclusive | V-VAL-G-007 | M-ITOCHU-GR-033、M-ITOCHU-G2-109、M-ITOCHU-GR-034、M-ITOCHU-GR-037 | ○ | 2029-06 |
| H-SOJITZ-GR-02 | SOJITZ-general-W5 | supports | V-VAL-G-008 | M-ITOCHU-GR-033、M-ITOCHU-G2-109、M-ITOCHU-GR-034、M-ITOCHU-GR-037 | ○ | 2029-06（予測1） |
| H-MARUBENI-GR-02 | MARUBENI-general-W5 | supports | V-VAL-G-009 | C-TOYOTA_TSUSHO-GR-001、C-TOYOTA_TSUSHO-G-007、S-TOYOTA_TSUSHO-GR-001 | ○ | 次の2年連続減益局面 |
| H-SUMITOMO_CORP-GR-002 | SUMITOMO_CORP-general-W5 | supports | V-VAL-G-010 | C-TOYOTA_TSUSHO-GR-001、C-TOYOTA_TSUSHO-G-007、S-TOYOTA_TSUSHO-GR-001 | ○ | 次の−30%減益年 |
| H-SOJITZ-GR-03 | SOJITZ-general-W5 | mixed | V-VAL-G-011 | C-TOYOTA_TSUSHO-GR-001、C-TOYOTA_TSUSHO-G-007、S-TOYOTA_TSUSHO-GR-001、C-SOJITZ-GR-009 | ○ | 次の減益局面 |
| H-OBAYASHI-GR-02 | OBAYASHI-general-W5 | mixed | V-VAL-G-012 | S-KAJIMA-G-003、S-KAJIMA-G-005、S-KAJIMA-G-001、S-GCN-G-012 | ○ | 2028-06（予測2）／次のコスト急騰局面 |
| H-TAISEI-GR-01 | TAISEI-general-W5 | inconclusive | V-VAL-G-013 | S-KAJIMA-G-003、S-KAJIMA-G-005、S-KAJIMA-G-001、S-GCN-G-012 | ○ | 2028-06／次のコスト急騰局面 |
| H-KAJIMA-GR-01 | KAJIMA-general-W5 | inconclusive | V-VAL-G-014 | S-KAJIMA-G-003、S-KAJIMA-G-005、S-KAJIMA-G-001、S-GCN-G-012 | ○ | 次のコスト急騰局面＋3年 |
| H-OBAYASHI-GR-01 | OBAYASHI-general-W5 | supports | V-VAL-G-015 | C-TAISEI-GR-001、C-KAJIMA-GR-007、C-OBAYASHI-GR-004、C-OBAYASHI-G2-020 | ○ | 2028-06（予測3） |
| H-TAISEI-GR-02 | TAISEI-general-W5 | inconclusive | V-VAL-G-016 | C-TAISEI-GR-005、C-TAISEI-GR-010、C-TAISEI-GR-001 | — | 2027-06・2028-06 |
| H-KAJIMA-GR-02 | KAJIMA-general-W5 | inconclusive | V-VAL-G-017 | C-KAJIMA-GR-006、C-KAJIMA-GR-007、C-TAISEI-GR-001 | — | 2027-06・2028-06 |
| H-CHUBU-GR-01 | CHUBU-general-W5 | supports | V-VAL-G-018 | C-TEPCO-GR-001、S-TEPCO-G-006、C-TEPCO-GR-005 | ○ | 2027-05（通期） |
| H-TEPCO-GR-02 | TEPCO-general-W5 | supports | V-VAL-G-019 | C-CHUBU-GR-002、S-CHUBU-GR-001、C-CHUBU-GR-015 | ○ | 2027-05（通期） |
| H-CHUBU-GR-03 | CHUBU-general-W5 | supports | V-VAL-G-020 | S-KEPCO-G-004、M-KEPCO-G-035、M-KEPCO-G-031、M-KEPCO-G-036 | ○ | 2028-06（予測1） |
| H-KANEMATSU-GR-01 | KANEMATSU-general-W5 | inconclusive | V-VAL-G-021 | C-KANEMATSU-GR-008、C-KANEMATSU-GR-009 | — | 2027-06／2029-06 |
| H-TOBU_REAL_ESTATE-GR-001 | TOBU_REAL_ESTATE-general-W5 | inconclusive | V-VAL-G-022 | C-TOBU_REAL_ESTATE-GR-004、C-MJD-GR-005 | — | 2029-06 |
| H-TOBU_REAL_ESTATE-GR-002 | TOBU_REAL_ESTATE-general-W5 | inconclusive | V-VAL-G-023 | C-TOBU_REAL_ESTATE-GR-003 | — | 次の需要ショック／2028-06以降 |
| H-KEPCO-GR-01 | KEPCO-general-W5 | inconclusive | V-VAL-G-024 | C-PWR-G-023、C-PWR-G-024 | — | 次の認定事案 |
| H-CHUBU-GR-02 | CHUBU-general-W5 | inconclusive | V-VAL-G-025 | C-CHUBU-GR-006、C-CHUBU-GR-013 | — | 2028-12 |
| H-ITOCHU-GR-01 | ITOCHU-general-W5 | inconclusive | V-VAL-G-026 | S-SUMITOMO_CORP-G-001、M-ITOCHU-G-167 | — | 2029-06 |
| H-JPOWER-GR-01 | JPOWER-general-W5 | inconclusive | V-VAL-G-027 | C-JPOWER-GR-001 | — | 2029-06 |
| H-MARUBENI-GR-01 | MARUBENI-general-W5 | inconclusive | V-VAL-G-028 | C-MARUBENI-GR-009 | — | 2029-06 |
| H-MARUBENI-GR-05 | MARUBENI-general-W5 | inconclusive | V-VAL-G-029 | C-MARUBENI-GR-012 | — | 2028-06 |
| H-MISI-GR-01 | MISI-general-W5 | inconclusive | V-VAL-G-030 | C-MISI-GR-006 | — | 2027-06 |
| H-TEPCO-GR-01 | TEPCO-general-W5 | inconclusive | V-VAL-G-031 | C-TEPCO-GR-007 | — | 2029-06 |
| H-SOJITZ-GR-04 | SOJITZ-general-W5 | inconclusive | V-VAL-G-032 | C-SOJITZ-GR-006 | — | 次の社長・CFO交代 |
| H-SOJITZ-GR-05 | SOJITZ-general-W5 | inconclusive | V-VAL-G-033 | C-SOJITZ-GR-005 | — | 2028-06 |
| H-OBAYASHI-GR-03 | OBAYASHI-general-W5 | inconclusive | V-VAL-G-034 | C-OBAYASHI-GR-008 | — | 2027-06・2028-06 |
| H-MEC-GR-001 | MEC-general-W5 | inconclusive | V-VAL-G-035 | C-MEC-GR-007 | — | 2027-06〜2031-06 |
| H-MEC-GR-002 | MEC-general-W5 | inconclusive | V-VAL-G-036 | C-MEC-GR-009 | — | 2027-06・2028-06 |
| H-MJD-GR-001 | MJD-general-W5 | inconclusive | V-VAL-G-037 | C-MJD-GR-003 | — | 2029-06 |
| H-SHINRYO-GR-01 | SHINRYO-general-W5 | inconclusive | V-VAL-G-038 | C-SHINRYO-GR-003 | — | 2027-01頃 |
| H-SHINRYO-GR-02 | SHINRYO-general-W5 | inconclusive | V-VAL-G-039 | C-SHINRYO-GR-001 | — | 2027-01頃 |
| H-SANKI-GR-01 | SANKI-general-W5 | inconclusive | V-VAL-G-040 | C-SANKI-GR-008、C-SANKI-GR-001 | — | 2027-06・2028-06 |
| H-TAKENAKA-GR-01 | TAKENAKA-general-W5 | inconclusive | V-VAL-G-041 | C-TAKENAKA-GR-001 | — | 次の減益年度 |
| H-TAKENAKA-GR-02 | TAKENAKA-general-W5 | inconclusive | V-VAL-G-042 | C-TAKENAKA-GR-002、S-TAKENAKA-G-001 | — | 次の2年連続減益 |
| H-TAKASAGO-GR-001 | TAKASAGO-general-W5 | inconclusive | V-VAL-G-043 | C-TAKASAGO-GR-001、C-TAKASAGO-GR-002 | — | 2027-05〜06 |
| H-TAKASAGO-GR-002 | TAKASAGO-general-W5 | inconclusive | V-VAL-G-044 | C-TAKASAGO-GR-007 | — | 2027-06 |
| H-SHIMIZU-GR-01 | SHIMIZU-general-W5 | inconclusive | V-VAL-G-045 | C-SHIMIZU-GR-001 | — | 2029-06 |
| H-SHIMIZU-GR-02 | SHIMIZU-general-W5 | inconclusive | V-VAL-G-046 | C-SHIMIZU-GR-005 | — | 2029-06 |
| H-EXEO-GR-01 | EXEO-general-W5 | inconclusive | V-VAL-G-047 | C-EXEO-GR-001 | — | 2029-06 |
| H-EXEO-GR-02 | EXEO-general-W5 | inconclusive | V-VAL-G-048 | C-EXEO-GR-003 | — | 2027-06 |

### 実質検定の要点
1. **資本の回復（H-TRG-G-04の分岐、H-KEPCO-GR-02）**：作成者外の伊藤忠で、1pt以上の比率ショック3件がすべて黒字下で1〜2年で回復した（V-VAL-G-005〜008）。関電版の「低下幅÷上昇速度」則は、増資のない4事例すべてで0.5〜2倍に入った。一方、「外部資本注入年は上昇が大きい」は、注入年に損失がある東京電力FY2012・双日2004〜2005年で成立しない（V-VAL-G-001、mixed）。豊田通商版の「円安局面ではOCIが利益蓄積を上回る」は、住友商事FY2021〜FY2022（OCI 510,720百万円、配当控除後の利益蓄積は約747,400百万円以上）で成立しない（V-VAL-G-005、mixed）。
2. **本体人員の非弾性（H-TRG-G-10の分岐）**：住友商事FY2011〜FY2025の15年連続系列で、年次傾きは−0.01〜−0.06、連結+10%年の本体変化は±1.7%以内、長期差分は−0.36だった。推定法を年次に固定する3本の改訂版を支持する（V-VAL-G-002〜004）。
3. **損失年の主導経路（H-TRG-G-03の分岐）**：作成者外の豊田通商2016年3月期は減損71,993百万円と税負担が主導し、翌期の増益は反動が主導した。丸紅版・住友商事版を支持し、双日版の保有形態という条件は単独では成り立たない（V-VAL-G-009〜011）。
4. **建築採算のトラフ（H-GCN-G-009の分岐）**：工事損失引当金を5社の有報から再取得した。トラフ年に前年比2倍以上の急増があったのは2社（大林・大成）で、大林版の予測1（4社以上）は登録どおりには不成立だった。ただし1.8倍基準なら4社が該当し、引当金ピークとトラフの深さの順位はρ≈0.9で一致した（V-VAL-G-012、mixed）。竹中は利益率が回復した2025年に引当金が過去最大となった。
5. **処分の時間遅れ（H-GCN-G-006の分岐）**：大成は刑の確定（2026-09-19）から34日で、大林と同じ内容の処分を受けた。大林版を支持する（V-VAL-G-015）。
6. **JERA系と小売の符号（H-PWR-G-06の分岐）**：互いの会社のFY2026上期のデータで、逆符号とPGの減益を確認した（V-VAL-G-018・019、中間判定）。
7. **送配電投資（H-CHUBU-GR-03）**：関電の送配電投資はFY2019の115,862百万円（送電・変電・配電）からFY2025の176,966百万円へ増えた。比率30.5%と中部（約69%）の差は、発電の境界で説明できる（V-VAL-G-020）。

## 2. 分岐整理の要約（詳細は shared/dependencies/general_hypothesis_branches.md）

| 親仮説 | 構成 | 判定 | 統合仮説 |
|---|---|---|---|
| H-TRG-G-04 | H-TOYOTA_TSUSHO-GR-01、H-MARUBENI-GR-03、H-SUMITOMO_CORP-GR-001、H-SOJITZ-GR-02 | 両立（経路の分岐） | H-VAL-G-01（v4） |
| H-TRG-G-10 | H-TOYOTA_TSUSHO-GR-02、H-MARUBENI-GR-04、H-SOJITZ-GR-01 | 両立（除外定義の差） | H-VAL-G-02（v3） |
| H-TRG-G-03 | H-MARUBENI-GR-02、H-SUMITOMO_CORP-GR-002、H-SOJITZ-GR-03 | 一部矛盾→豊田通商データで決着 | H-VAL-G-03（v4） |
| H-GCN-G-009 | H-OBAYASHI-GR-02、H-TAISEI-GR-01、H-KAJIMA-GR-01 | 両立（同じ潜在変数の代理） | H-VAL-G-04（v3） |
| H-GCN-G-006 | H-OBAYASHI-GR-01、H-TAISEI-GR-02、H-KAJIMA-GR-02 | 両立（先行処分の有無） | H-VAL-G-05（v4） |
| H-PWR-G-06 | H-CHUBU-GR-01、H-TEPCO-GR-02 | 両立（局面の経路） | H-VAL-G-06（v3） |
| H-RED-G-007 | H-TOBU_REAL_ESTATE-GR-001、H-MJD-GR-001 | 両立（集計単位・人員定義） | H-VAL-G-07（v4） |
| H-RED-G-011 | H-TOBU_REAL_ESTATE-GR-002、H-MEC-GR-002 | 両立（フローの所在） | H-VAL-G-08（v3） |

- H-MARUBENI-G-01はH-TRG-G-03（W2）とH-MARUBENI-GR-05（W5）に分割されている。内容は重ならないため、統合は不要とした。ただしH-TRG-G-03の `supersedes` の系譜注記について、統括の確認を求める。

## 3. 反例の還元先（k_routing.json）

| 反例 | 挑戦される仮説 | 有効性 | 還元先 | 要点 |
|---|---|---|---|---|
| K-KANEMATSU-GR-002 | H-TRS-G-07 | 有効 | ALL-general-W7 | 主張C-KANEMATSU-GR-008/009は、S-KANEMATSU-G-002（半期報告書：要約中間CF計算書p.21、後発事象p.33-34、partial）とS-TRS… |
| K-TOYOTA_TSUSHO-GR-01 | H-XG-04 | 有効 | ALL-general-W7 | C-TOYOTA_TSUSHO-GR-003/006は、S-TOYOTA_TSUSHO-GR-001（IFRS組替の決算資料）とS-TOYOTA_TSUSHO-G-006（有報の5… |
| K-KEPCO-GR-001 | H-XG-04 | 有効 | ALL-general-W7 | C-KEPCO-GR-002/007は、関電の有報3期分（S-KEPCO-GR-001・GR-002・G-004）の5年指標に遡れる。FY2014の13.4%からFY2018の20… |
| K-MARUBENI-GR-01 | H-TRG-G-03 | 有効 | ALL-general-W7 | C-MARUBENI-GR-001/002は、S-MARUBENI-G2-001（第92期有報p.17・p.27、partial）の前年差の記載値に遡れる。FY2015は資源下落局… |
| K-MARUBENI-GR-02 | H-TRG-G-04 | 有効 | ALL-general-W7 | C-MARUBENI-GR-004/005は、S-TRG-G-001（第94期有報の注記14、p.156）とS-MARUBENI-G2-001に遡れる。永久劣後ローンの資本計上24… |
| K-SUMITOMO_CORP-GR-001 | H-TRG-G-04 | 有効 | ALL-general-W7 | C-SUMITOMO_CORP-GR-001/003/010は、住友商事の有報（S-SUMITOMO_CORP-G2-001・G2-002・G-001、S-TRG-G-002）の5… |
| K-SOJITZ-GR-01 | H-TRG-G-03 | 有効 | ALL-general-W7 | C-SOJITZ-GR-008/009は、S-TRG-G-003（双日2021年3月期有報p.33-35・p.97、partial）に遡れる。持分法△101億円の内訳は未確認だが、… |
| K-SOJITZ-GR-02 | H-TRG-G-04 | 有効 | ALL-general-W7 | C-SOJITZ-GR-001〜003/016は、S-SOJITZ-GR-001（2007年有報p.2・p.58、partial）とS-SOJITZ-G-001に遡れる。2期連続損… |
| K-SHINRYO-GR-001 | H-XG-01 | 有効 | ALL-general-W7 | C-SHINRYO-GR-003/006は、新菱の会社公表の決算書（bspl_65〜70、full）とS-XG-001（国交省デフレーター）に遡れる。単体粗利率は−2.7pt、連結… |
| K-SANKI-GR-001 | H-HVC-G-002 | 有効 | ALL-general-W7 | C-SANKI-GR-008/013/015とC-HVC-G-020は、三機の有報（S-SANKI-G-001〜003、S-HVC-G-005〜008、partial）に遡れる。受… |
| K-TAKASAGO-GR-001 | H-HVC-G-009 | 有効 | ALL-general-W7 | C-TAKASAGO-GR-001/002は、S-HVC-G-004（2026年度第2四半期の決算説明資料スライド24）とS-TAKASAGO-G-001（有報p.35、full）… |
| K-TAKASAGO-GR-002 | H-XG-03 | 有効 | ALL-general-W7 | K-TAKASAGO-GR-001と同じ主張・資料に遡れる。資産軽量でM&Aの受け皿が乏しい会社が会社定義で計画どおりに実行しており、H-XG-03（受け皿の有無が実行率を分ける）… |

- 12件はいずれもクラスタ水準（H-TRS/TRG/HVC-G-*）または横断水準（H-XG-*）の仮説への反例のため、規則に従いすべてALL-general-W7へ還元する。
- K-KANEMATSU-GR-002はFY2026通期での確定待ちの暫定反例である。K-SANKI-GR-001は1社の事例で、2社要件の反証条件は満たしていない。

## 4. 記録訂正の波及（shared/record_corrections.md との照合）

reports/general/*.md の全25本で、訂正一覧の誤記録IDの出現と、訂正記録の併記の有無を照合した。

| 報告書 | 誤記録 | 状態 | 還元先 |
|---|---|---|---|
| reports/general/03_CHUBU.md（86行目の表、133行目） | M-CHUBU-G-038（配当性向61.1%は単体の値） | **未訂正**。133行目は「方針は連結配当性向30%以上。FY2025は70円、配当性向61.1%」と書き、連結の値と読める。訂正後の連結配当性向は23.2%で、方針の30%を下回る。結論の向きが変わるため要修正（監査指摘AUD-GEN-CHUBU-01と同じ） | CHUBU-general-W7FIX |
| reports/general/15_SHIMIZU.md、18_OBAYASHI.md | C-KANDENKO-G-015 | 自動生成の記録表の中で、K-EIC-G-003の要旨として言及されるだけである（要旨自体が再検討を要すると明記）。依拠はしていない。訂正記録C-KANDENKO-GR-006の併記を推奨（軽微） | SHIMIZU-general-W7FIX、OBAYASHI-general-W7FIX（任意） |
| reports/general/22_SANKI.md | M-SANKI-G-051〜054、C-SANKI-G-027 | 訂正記録C-SANKI-GR-001・C-SANKI-GR-009を併記済み | — |
| reports/general/13_MEC.md | C-MEC-G-018 | 訂正記録C-RED-G-006を併記済み | — |
| reports/general/23_KANDENKO.md | C-KANDENKO-G-015 | 訂正記録C-KANDENKO-GR-006を併記済み | — |
| 伊藤忠丸紅鉄鋼の子会社扱い（companies/ITOCHU/identity.json） | — | 総合層の報告書で「伊藤忠の子会社」と記述した箇所は検出されなかった（grep） | — |
| M-SUMITOMO_CORP-E-013 | — | 総合層の報告書には出現しない | — |

訂正一覧の外で、本検証で見つけた注意点は次のとおり。
- M-SUMITOMO_CORP-G2-035（提出会社人員 5,086人）と有報第158期の4,963人（2025年3月）は、定義が異なる（前者は海外支店の現地雇用を含む）。誤りではないが、人員の弾性推定で混在させないこと（H-VAL-G-02で定義を固定）。
- W5の検証対象48件の `claim_ids` には、訂正一覧の誤記録は含まれていない。

## 5. 未決事項
- inconclusiveの33件と、mixed・supportsの残りの予測の判定期日は、検証表のとおりである。最も早いのは、新菱FY2026の決算書（2027年1月頃）と、両電力・建設各社のFY2026通期（2027年5〜6月）。
- 伊藤忠・J-POWERの比率回復期の資本取引（増資の有無）は、原本で確認していない（V-VAL-G-001・005の限界）。
- 住友商事FY2021〜FY2022の円安の幅は、外部の為替系列で確認していない。配当総額は上限推定である。
- 工事損失引当金の売上規模調整と、5社のスライド条項付帯率・競争受注比率の揃った系列は未取得である（H-VAL-G-04の検定に必要）。
- 東電PGのFY2018設備投資額は欠測である（V-VAL-G-020）。
- 統合仮説H-VAL-G-01〜08は、W7以降に本タスク以外の検証者が検定すること。統合版と各社の改訂版のどちらを報告書が引用するかは、統括が依存関係表で決める。
