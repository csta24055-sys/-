# 設備｜W5改訂仮説の独立検証・分岐整理・反例還元

作成：XFER-equipment-W6V（独立検証、opus/high）・2026-12-07（名前空間 VAL-E）。

**読んだもの**
- docs/02・03・04、shared/models/equipment_cross_industry.md、shared/record_corrections.md
- equipment層の台帳（hypotheses・validations・claims・metrics・sources・transfers・counterexamples）。Pythonで抽出して読んだ。
- 報告書（reports/equipment/*.md）は、参照IDの確認にだけ使った。

総合層は読んでいない。総合層の反例（W5、open）は対象外とし、統括に委ねる。

**対象**：equipment層の仮説のうち、作成タスクが「-W5」で終わり、status が registered のもの（56件）。これらはW5の作成者が改訂または新設し、自分では検証できなかった仮説である。

**本タスクの記録**
- 検証：56件（V-VAL-E-001〜056）。判定の内訳は、supports 5件、mixed 8件、inconclusive 43件。
- 統合仮説：7件（H-VAL-E-001〜007、registered、未検証）。
- 新規資料：7件（S-VAL-E-001〜007）。うち電源開発の有報5件は、他層に同一原典の登録があればマージ時に duplicate_of が付く。
- 査読：7件（R-VAL-E-001〜007）。
- 主張：7件（C-VAL-E-001〜007）。
- 数値：11件（M-VAL-E-001〜011）。

**新たに使ったデータ（作成者が使っていないもの）**
- 電源開発の有報5期分。第63〜66期（FY2014〜FY2017）と第74期（FY2025、2026-06提出）。
- J-STAGE WebAPIの照会表。作成者が使っていない電力7社、JERA・日本原子力発電、ガス会社、電力系の通信子会社、電気工事会社14社、デベロッパー10社と、2025・2026年の単年件数。
- 台帳上の他社の数値。会社をまたいだ検定に使った。

**「supports」の意味**：反証条件つきの検定に耐えたというだけで、仮説が成立したことは意味しない。

## 1. 検証表

判定欄の「（外部標本）」は is_out_of_sample=true を示す（作成者が使っていない他社・他期間のデータで検定した）。inconclusive の判定期日は、予測の窓が来たあとに必要データが公表される日の目安である。

| 仮説 | 作成タスク | 判定 | 根拠ID | 判定期日 |
|---|---|---|---|---|
| H-MISI-ER-01 | MISI-equipment-W5 | inconclusive | V-VAL-E-001：C-MISI-ER-001、C-MISI-ER-004、C-TRS-E-020 | 2028-06-30（FY2027サステナビリティ報告と2028年3月末のグループ会社一覧の公表後） |
| H-MISI-ER-02 | MISI-equipment-W5 | mixed（外部標本） | V-VAL-E-002：M-MISI-E2-001、M-MISI-E2-002、M-MISI-E2-003、M-KANEMATSU-E2-007ほか | 残る予測：2027-09-30（MISI・兼松の2026年度報告） |
| H-MISI-ER-03 | MISI-equipment-W5 | inconclusive | V-VAL-E-003：M-MISI-E2-001、M-MISI-E2-002、M-MISI-E2-003、M-MISI-E2-004ほか | 2027-09-30（FY2026のScope1+2・Scope3公表後） |
| H-MARUBENI-ER-001 | MARUBENI-equipment-W5 | inconclusive | V-VAL-E-004：C-MARUBENI-ER-001、C-MARUBENI-ER-003、M-MARUBENI-ER-010、M-MARUBENI-ER-013 | 2027-09-30（FY2026環境データ公表後）、多年度分解は2029-09-30 |
| H-MARUBENI-ER-002 | MARUBENI-equipment-W5 | inconclusive | V-VAL-E-005：M-SUMITOMO_CORP-E2-015、M-SUMITOMO_CORP-E2-017、M-MARUBENI-E-015、M-TRG-E-011ほか | 2029-09-30（3年分の年度変化が揃う時点） |
| H-TOYOTA_TSUSHO-ER-01 | TOYOTA_TSUSHO-equipment-W5 | inconclusive | V-VAL-E-006：C-TOYOTA_TSUSHO-ER-005、C-TOYOTA_TSUSHO-ER-006 | 2028-09-30（宗谷DC稼働後の初年度有報・統合報告書） |
| H-TOYOTA_TSUSHO-ER-02 | TOYOTA_TSUSHO-equipment-W5 | inconclusive | V-VAL-E-007：M-TOYOTA_TSUSHO-E-012、M-TOYOTA_TSUSHO-E-013、M-TOYOTA_TSUSHO-ER-009 | 2029-09-30（FY2028データ公表後） |
| H-SUMITOMO_CORP-ER-001 | SUMITOMO_CORP-equipment-W5 | inconclusive | V-VAL-E-008：C-SUMITOMO_CORP-ER-008、C-SUMITOMO_CORP-ER-009 | 2028-07-31（FY2027有報・サステナビリティサイト更新後） |
| H-SUMITOMO_CORP-ER-002 | SUMITOMO_CORP-equipment-W5 | inconclusive | V-VAL-E-009：C-SUMITOMO_CORP-ER-010、C-SUMITOMO_CORP-ER-011 | 2027-07-31（FY2026有報）、継続性は2028-07-31 |
| H-SUMITOMO_CORP-ER-003 | SUMITOMO_CORP-equipment-W5 | inconclusive | V-VAL-E-010：M-SUMITOMO_CORP-E2-015、M-SUMITOMO_CORP-E2-017、M-MARUBENI-E-015、M-TRG-E-011ほか | 2029-09-30 |
| H-TOBU_REAL_ESTATE-ER-01 | TOBU_REAL_ESTATE-equipment-W5 | mixed（外部標本） | V-VAL-E-011：C-VAL-E-007、S-VAL-E-006、S-VAL-E-007、C-XE-009ほか | 残る予測は限界欄参照 |
| H-JPOWER-ER-001 | JPOWER-equipment-W5 | mixed（外部標本） | V-VAL-E-012：C-VAL-E-002、C-VAL-E-006、S-VAL-E-006、C-JPOWER-ER-001 | 残る予測：2029-06-30（2028年発行分の索引登載後） |
| H-JPOWER-ER-002 | JPOWER-equipment-W5 | mixed（外部標本） | V-VAL-E-013：C-VAL-E-001、M-VAL-E-001、M-VAL-E-002、M-VAL-E-003ほか | 残る予測：2027-06-30（第75期有報） |
| H-KANEMATSU-ER-001 | KANEMATSU-equipment-W5 | mixed（外部標本） | V-VAL-E-014：M-MISI-E2-001、M-MISI-E2-002、M-MISI-E2-003、M-MISI-E2-004ほか | 残る予測：2027-09-30（統合報告書2027・ESGデータ2027） |
| H-KANEMATSU-ER-002 | KANEMATSU-equipment-W5 | inconclusive | V-VAL-E-015：M-KANEMATSU-E2-009、M-KANEMATSU-E2-010、M-KANEMATSU-E2-011、M-MISI-E2-003ほか | 2027-09-30（FY2026）、2028-09-30（FY2027） |
| H-CHUBU-ER-01 | CHUBU-equipment-W5 | inconclusive | V-VAL-E-016：C-CHUBU-ER-014 | 2029-07-31（FY2028有報と2028年発行分の索引登載後） |
| H-CHUBU-ER-02 | CHUBU-equipment-W5 | mixed（外部標本） | V-VAL-E-017：C-VAL-E-004、C-VAL-E-006、S-VAL-E-006 | 残る予測：2029-06-30 |
| H-CHUBU-ER-03 | CHUBU-equipment-W5 | supports（外部標本） | V-VAL-E-018：C-VAL-E-003、S-VAL-E-006 | 残る予測は限界欄参照 |
| H-TEPCO-ER-01 | TEPCO-equipment-W5 | supports（外部標本） | V-VAL-E-019：C-VAL-E-004、C-VAL-E-006、S-VAL-E-006 | 残る予測：2030-06-30（2029年発行分の索引登載後） |
| H-TEPCO-ER-02 | TEPCO-equipment-W5 | mixed（外部標本） | V-VAL-E-020：C-VAL-E-003、S-VAL-E-006 | 残る予測：2029-06-30 |
| H-TEPCO-ER-03 | TEPCO-equipment-W5 | inconclusive | V-VAL-E-021：C-VAL-E-004、S-VAL-E-006 | 2029-06-30 |
| H-ITOCHU-ER-001 | ITOCHU-equipment-W5 | inconclusive | V-VAL-E-022：M-ITOCHU-E-007、M-ITOCHU-ER-001、M-ITOCHU-E-006、M-ITOCHU-ER-004ほか | 2029-09-30 |
| H-ITOCHU-ER-002 | ITOCHU-equipment-W5 | inconclusive | V-VAL-E-023：C-ITOCHU-ER-008 | 2027-07-31（第103期有報） |
| H-SOJITZ-ER-01 | SOJITZ-equipment-W5 | inconclusive | V-VAL-E-024：M-SOJITZ-ER-005、M-SOJITZ-ER-006、M-SOJITZ-ER-007、M-SOJITZ-ER-029ほか | 2029-09-30 |
| H-SOJITZ-ER-02 | SOJITZ-equipment-W5 | inconclusive | V-VAL-E-025：C-TRG-E-020 | 2028-07-31（FY2027有報・TCFD） |
| H-KEPCO-ER-001 | KEPCO-equipment-W5 | inconclusive | V-VAL-E-026：C-VAL-E-003、C-KEPCO-ER-006、C-KEPCO-ER-008 | 2029-06-30 |
| H-KEPCO-ER-002 | KEPCO-equipment-W5 | inconclusive | V-VAL-E-027：C-VAL-E-006 | 2027-12-31（2026年分）、2029-06-30（2028年分） |
| H-KEPCO-ER-003 | KEPCO-equipment-W5 | mixed（外部標本） | V-VAL-E-028：C-VAL-E-002、C-VAL-E-004、S-VAL-E-006 | 残る予測：2029-06-30 |
| H-KEPCO-ER-004 | KEPCO-equipment-W5 | supports（外部標本） | V-VAL-E-029：C-VAL-E-004、C-VAL-E-006、S-VAL-E-006 | 残る予測は限界欄参照 |
| H-OBAYASHI-ER-01 | OBAYASHI-equipment-W5 | inconclusive | V-VAL-E-030：C-OBAYASHI-ER-004 | 2028-06-30 |
| H-OBAYASHI-ER-02 | OBAYASHI-equipment-W5 | inconclusive | V-VAL-E-031：C-OBAYASHI-ER-001、C-OBAYASHI-ER-002 | 2027-09-30（FY2026 ESGデータ） |
| H-OBAYASHI-ER-03 | OBAYASHI-equipment-W5 | inconclusive | V-VAL-E-032：C-OBAYASHI-ER-004 | 2029-06-30 |
| H-OBAYASHI-ER-04 | OBAYASHI-equipment-W5 | inconclusive | V-VAL-E-033：C-OBAYASHI-ER-004 | 2028-06-30 |
| H-SHIMIZU-ER-01 | SHIMIZU-equipment-W5 | inconclusive | V-VAL-E-034：C-SHIMIZU-ER-004 | 2028-07-31（FY2027有報） |
| H-SHIMIZU-ER-02 | SHIMIZU-equipment-W5 | inconclusive | V-VAL-E-035：C-SHIMIZU-ER-004 | 2028-07-31 |
| H-TAKENAKA-ER-01 | TAKENAKA-equipment-W5 | inconclusive | V-VAL-E-036：C-TAKENAKA-ER-001 | 2027-04-30（2026年12月期）、継続性は2029-04-30 |
| H-TAKENAKA-ER-02 | TAKENAKA-equipment-W5 | inconclusive | V-VAL-E-037：C-TAKENAKA-ER-001 | 2027-04-30（2026年12月期有報）、予測3は2029-04-30 |
| H-MJD-ER-01 | MJD-equipment-W5 | inconclusive | V-VAL-E-038：C-RED-E-012 | 予測1・2：随時（W7で実施可）、予測3：2028-06-30 |
| H-TAISEI-ER-01 | TAISEI-equipment-W5 | inconclusive | V-VAL-E-039：C-TAISEI-ER-011 | 2029-06-30 |
| H-TAISEI-ER-02 | TAISEI-equipment-W5 | inconclusive | V-VAL-E-040：C-TAISEI-ER-011 | 2029-06-30 |
| H-EXEO-ER-001 | EXEO-equipment-W5 | supports（外部標本） | V-VAL-E-041：C-VAL-E-005、S-VAL-E-006 | 残る予測：2029-06-30（FY2028有報） |
| H-EXEO-ER-002 | EXEO-equipment-W5 | inconclusive | V-VAL-E-042：C-EXEO-ER-017、C-EXEO-ER-012 | 2027-06-30（第73期有報）、予測2は2029-06-30 |
| H-EXEO-ER-003 | EXEO-equipment-W5 | inconclusive | V-VAL-E-043：C-EXEO-ER-013 | 2027-09-30（FY2026 ESGデータ） |
| H-KAJIMA-ER-01 | KAJIMA-equipment-W5 | inconclusive | V-VAL-E-044：C-VAL-E-006 | 2027-09-30（FY2026環境データ）、予測5は2029-06-30 |
| H-KAJIMA-ER-02 | KAJIMA-equipment-W5 | inconclusive | V-VAL-E-045：C-VAL-E-006 | 2029-06-30 |
| H-KANDENKO-ER-01 | KANDENKO-equipment-W5 | inconclusive | V-VAL-E-046：C-KANDENKO-ER-014 | 2027-07-31（第113期有報）、予測3は2031-07-31 |
| H-KANDENKO-ER-02 | KANDENKO-equipment-W5 | inconclusive | V-VAL-E-047：C-KANDENKO-ER-014、C-KANDENKO-ER-015 | 2031-07-31（FY2030有報） |
| H-KANDENKO-ER-03 | KANDENKO-equipment-W5 | supports（外部標本） | V-VAL-E-048：C-VAL-E-005、S-VAL-E-006 | 残る予測：2029-07-31（FY2028有報） |
| H-MEC-ER-01 | MEC-equipment-W5 | inconclusive | V-VAL-E-049：C-RED-E-012 | 2029-07-31 |
| H-MEC-ER-02 | MEC-equipment-W5 | inconclusive | V-VAL-E-050：C-VAL-E-007 | 2030-06-30（2029年発行分の索引登載後）、予測3は2028-07-31 |
| H-TAKASAGO-ER-01 | TAKASAGO-equipment-W5 | inconclusive | V-VAL-E-051：C-TAKASAGO-ER-001 | 2027-07-31（FY2026有報）、予測3は2028-07-31 |
| H-SANKI-ER-01 | SANKI-equipment-W5 | inconclusive | V-VAL-E-052：C-SANKI-ER-001 | 2027-07-31（予測1） |
| H-SANKI-ER-02 | SANKI-equipment-W5 | inconclusive | V-VAL-E-053：C-SANKI-ER-005 | 2027-09-30（SANKI REPORT 2027／ESGデータ2027） |
| H-SHINRYO-ER-01 | SHINRYO-equipment-W5 | inconclusive | V-VAL-E-054：C-SHINRYO-ER-010 | 2027-12-31（SHINRYO Report 2027） |
| H-SHINRYO-ER-02 | SHINRYO-equipment-W5 | inconclusive | V-VAL-E-055：C-SHINRYO-ER-010、C-SHINRYO-ER-013 | 2028-06-30 |
| H-SHINRYO-ER-03 | SHINRYO-equipment-W5 | inconclusive | V-VAL-E-056：C-SHINRYO-ER-013 | 2027-07-31（第71期）、2028-07-31（第72期） |

### 判定の要点（inconclusive 以外）

- **H-JPOWER-ER-002（mixed、V-VAL-E-013）**
  - 支持した点：
    - FY2025の既存設備改良工事費は79,922百万円で、予測帯の65,000〜85,000に入った（C-VAL-E-001、M-VAL-E-005）。
    - 海外が31.9%を占めた年にも、改良工事費は+12.5%で減らなかった。
    - 未使用期間（FY2014〜FY2017）でも、改良工事費の変動は総額より小さかった（CV 約0.11〜0.13 対 0.16〜0.18）。
  - 合わない点：FY2017は前年比−18.1%と大きく減った。この年は海外投資が少額ながら増えており、反証条件の後段に字義上は該当する。「逓増」は単調な推移を意味しない。
- **H-JPOWER-ER-001（mixed、V-VAL-E-012）**
  - 支持した点：発電専業の本体は空調比率が低い（日本原子力発電0%、JERA 9.1%）。
  - 合わない点：小売・需要側事業を持つ本体でも、北陸0%、中国0.6%、九州3.3%と低い（C-VAL-E-002）。「需要側の技術判断」を文献と独立に測らないと、低比率の社を「役割なし」と事後分類する循環になる。
- **H-KEPCO-ER-003（mixed、V-VAL-E-028）**：「発電・系統の判断者である本体は空調研究層を持つ」という機構は、関西電力以外の一般電気事業者では成り立たない（C-VAL-E-002）。
- **H-CHUBU-ER-02（mixed、V-VAL-E-017）**：「保有・運用は十分条件になりうる」の部分は、他社のDC運営通信子会社で支持されなかった（C-VAL-E-004）。
- **H-TEPCO-ER-01・H-KEPCO-ER-004（supports、V-VAL-E-019・029）**：否定側（保有・運用体の名義には研究が現れない）は支持された。肯定側（技術判断を担う法人の名義に現れる）は未検定である。
- **H-CHUBU-ER-03（supports、V-VAL-E-018）とH-TEPCO-ER-02（mixed、V-VAL-E-020）**：他社の蓄熱論文で語彙比率を比べた（C-VAL-E-003）。
  - 負荷平準化の比率は、電力19.1%、ガス4.9〜12.5%で、電力が高い。
  - 需給調整＋DRの比率は、電力34%、ガス28%だった。
  - 「2倍以内」という弱い形は成立し、「±5ポイント」という強い形は成立しなかった。電力側の標本は四国電力に偏っている。
- **H-MISI-ER-02・H-KANEMATSU-ER-001（mixed、V-VAL-E-002・014）**：2社の排出構造はほぼ同一だった（s2 0.63対0.67、燃焼資産なし、Scope1+2/Scope3<1%）。それでも目標型は分かれており、排出構造による説明は判別力がない。
- **H-TOBU_REAL_ESTATE-ER-01（mixed、V-VAL-E-011）**
  - 作成者未使用のデベロッパー6社は、おおむね予測どおりだった。
  - 野村不動産は2023〜2025年に空調10件で、本仮説の分岐変数（中央熱源・DHCの技術判断）の外側にある経路を示した。住宅設備の商品企画と、自社本社の運用検証である。
  - 反証条件は複数社の例を要するため、成立していない。
- **H-EXEO-ER-001・H-KANDENKO-ER-03（supports、V-VAL-E-041・048）**：会社の起源（電力系か通信系か）による分岐は、同業12社でも成り立った（C-VAL-E-005）。

### inconclusive が多い理由
- W5の改訂仮説の多くは、予測窓を2026〜2030年に置いている。
- 作成者は、直近の公表データ（2026年度上期の決算、2026年発行の論文の照会時点分）まで使っている。たとえば H-SANKI-ER-01、H-TAKASAGO-ER-01、H-EXEO-ER-002 がそうである。このため、独立した新データは本日時点ではほとんど存在しない。
- それぞれの限界欄に、判定期日と必要なデータを記録した。
- 例外：H-SANKI-ER-01の予測3（FY2000〜FY2010）と H-MJD-ER-01の予測1・2（特許の出願人）は、今でも検定できる。いずれも本タスクでは原典を取得できず、未実施である。

## 2. 分岐整理の要約（詳細は branches.md）

- **8群のうち両立は6群**。H-PWR-E-12、H-PWR-E-08、H-TRG-E-10、H-TRS-E-008、H-EIC-E-09、H-EIC-E-11。
- **矛盾は2群**。いずれも決め手の証拠を検定して解消した。
  - H-PWR-E-05：保有の十分性が争点だった。DC運営子会社の名義に研究は現れなかった。
  - H-TRS-E-009：同じ排出構造から逆の目標型を導いていた。2社の構造はほぼ同一だった。
- **統合仮説**：H-VAL-E-001〜007を registered で登録した（未検証）。H-TRS-E-008群は H-KANEMATSU-ER-002を事実上の統合版とし、新規登録はしていない。
- **主な分岐変数**
  - 法人の技術判断の領域（電力の知識所在、DC研究）
  - 法人の市場接点（蓄熱の評価語彙）
  - Scope2比率s2と算定基準（商社の排出段差）
  - 会社の起源（電気・通信工事の空調能力）
  - 繰越工事の構成（利益率の先行指標。未検証）

## 3. 反例の還元先（詳細は k_routing.json）

| 反例 | 対象仮説 | 判定 | 還元先 | 要点 |
|---|---|---|---|---|
| K-OBAYASHI-ER-001 | H-XE-03 | 有効 | ALL-equipment-W7 | 施工会社の自社排出には活動量項が要る。ただし2021→2022年度の減少の主因は、原単位の改善とグループ会社のScope1減だった。施工高の変化は約−5%にとどまる。H-XE-03の改訂では施工原単位も扱う |
| K-OBAYASHI-ER-002 | H-GCN-E-02 | 有効 | ALL-equipment-W7 | 連結増加の84.3%が単体で生じた（再計算で一致）。クラスタ版の処置が必要 |
| K-TAISEI-ER-001 | H-TAISEI-E-02 | 有効 | TAISEI-equipment-W7FIX、ALL-equipment-W7 | 顧客建物（生産施設）の運用3年分の計画比が公表されている。クラスタの不在確認（V-GCN-E-010・X-GCN-E-016〜018）は、学会経路で再点検する |
| K-EXEO-ER-002 | H-XE-02 | 有効（弱） | ALL-equipment-W7 | 相関はn=3で根拠にならないが、過程証拠（受注+29.7%で利益率横ばい、会社による低採算案件残存の説明）は有効。H-VAL-E-007で分岐変数を置き換えた |
| K-SHINRYO-ER-001 | H-HVC-E-03 | 有効 | ALL-equipment-W7 | 自社研究施設のWLC（A1〜C4段階別）が期限前に公表され、反証条件に該当する。改訂版 H-SHINRYO-ER-02の対象の絞り込みは事後修正にあたる |

K の status は変更していない（統括が変更する）。

## 4. 記録訂正の波及（shared/record_corrections.md との照合）

equipment層の報告書24本と 25_ALL.md について、訂正一覧に載っている誤記録のIDと誤った値を機械的に検索し、近くに訂正記録が併記されているかを確認した。

| 報告書 | 箇所 | 誤記録 | 状況 | 必要な修正 |
|---|---|---|---|---|
| reports/equipment/21_SHINRYO.md | 「観測事実：採算」の節（高砂の保守比率「12年間7.8〜8.4%」）と「同業との比較」の節 | C-HVC-E-023 | 訂正記録 C-TAKASAGO-ER-007 がファイル内のどこにも併記されていない | 全13期では7.39%（FY2018）〜8.79%（FY2020）。C-TAKASAGO-ER-007を併記する（結論の「横ばい」は変わらない） |
| reports/equipment/23_KANDENKO.md | 台帳付表の V-XE-011 行（「東武72%」「80%基準は三菱地所のみ満たす」）と本文の H-EIC-E-07 の判定行 | C-XE-011（V-XE-011の入力） | C-TOBU_REAL_ESTATE-ER-006 の併記がない | 保証付きの系列では東武のScope2寄与は98.8%で、80%基準を満たす。V-XE-011の判定根拠の一部が変わるため、訂正を注記する |
| reports/equipment/24_EXEO.md | 台帳付表の V-XE-011 行と、仮説表の H-EIC-E-07 行 | C-XE-011（同上） | 同上 | 同上 |
| reports/equipment/10_ITOCHU.md | 台帳付表の V-TRG-E-016・K-TRG-E-006 の要約行（「業務受託は変更前後で同一」「関係内容は不変」） | K-TRG-E-006、V-TRG-E-016 | 同じファイルの本文と付表に K-ITOCHU-ER-001 の訂正がある | 対応は不要。付表の要約行は台帳の原文の引用で、訂正は併記済み |
| 01_TEPCO.md、09_SUMITOMO_CORP.md、12_TOBU_REAL_ESTATE.md、15_SHIMIZU.md、19_TAKENAKA.md、20_TAKASAGO.md、22_SANKI.md | 各誤記録の引用箇所 | C-TEPCO-E-022・023、M-SUMITOMO_CORP-E-013、C-XE-011、C-SHIMIZU-E-031、M-TAKENAKA-E-014、C-HVC-E-023、M-HVC-E-293ほか | 訂正記録が近くに併記されている（各社が自ら発見した訂正） | 対応は不要 |

**照合の限界**
- IDと特定の値（72%、7.8〜8.4%、−31.4%、Scope3全体、9,395,143など）による文字列照合で、言い換えた記述は検出できない。
- 05_SOJITZ・08_TOYOTA_TSUSHO・09_SUMITOMO_CORP にヒットした「72%」は、エクシオのカテゴリ11比率で、訂正対象とは別の値である。
- 総合層の訂正対象（C-KANDENKO-G-015など）は equipment 報告書に出現しなかった。

## 5. 未決事項

1. **野村不動産の反例候補**（V-VAL-E-011）：10件の所属（本体か子会社か）と共著の構成を記事ページで確認し、有効ならKとして H-TOBU_REAL_ESTATE-ER-01・H-XE-01 の発見元へ戻す。本タスクではK登録を保留した。
2. **電力系の役割分類**（H-VAL-E-001）：電力10社・JERA・日本原電の本体について、需要側の技術判断の有無を2026年末時点の組織資料で事前分類し、凍結する。分類しないままでは H-JPOWER-ER-001・H-KEPCO-ER-003・H-TEPCO-ER-03 は循環的になる。
3. **DC運営通信子会社の保有・運用の一次確認**（C-VAL-E-004は未確認の前提を含む）。
4. **H-SANKI-ER-01 予測3**：FY2000〜FY2010の三機・高砂の有報は、EDINETの公開期間外である。会社アーカイブや図書館所蔵資料で取得すれば、今でも検定できる。
5. **H-MJD-ER-01 予測1・2**：J-PlatPat・gBizINFO で出願人の構成を確認すれば、今でも検定できる（W7向き）。
6. **H-EIC-E-11の分岐変数（繰越構成）**：未検定。関電工・エクシオ・高砂・三機と、クラスタ外の九電工・きんでん・ダイダンの10年以上の系列が必要（H-VAL-E-007の test_design）。
7. **J-STAGE照会の方法**：affil は部分一致なので、本体と子会社を分離できない名義がある（三菱地所→三菱地所設計など）。H-MEC-ER-02 など名義別の予測では、所属の完全一致処理を事前に決めておく必要がある。
8. **電源開発の FY2025 改良工事費の注記範囲**：区分の再編で「発電事業及び送変電事業における」と表記が変わった。過年度（電気事業）と同一範囲かを、第75期で確認する。
9. **H-SHINRYO-ER-02**：反例を見た後で対象を絞ったため、検定には2026-12以降の新しいデータだけを使う。
