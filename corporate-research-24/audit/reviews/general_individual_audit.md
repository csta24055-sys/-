# AUDIT-general-individual

状態：統括による集計（tools/audit_summary.py が監査台帳から生成）。対象：reports/general/01〜24。

監査は報告書の作成者と別の担当（Opus・高推論）が行い、critical／major の指摘、または独立検証（W6V）から回付された反例がある報告書だけ修正担当を起動した。修正後は別の担当が再検証した。minor だけの指摘は資源規則（control/plan.md §5f）により未修正のまま、各報告書末尾の「独立監査の状況」に開示している。

## 企業別の監査・修正・再検証

| 企業 | 独立監査 | 判定 | 指摘（重大度） | 修正 | 再検証：判定 | 後継版確認の修正 → 再検証：判定 | 最終監査の修正 → 再検証：判定 | 未解決の指摘 |
|---|---|---|---|---|---|---|---|---|
| TEPCO | AUDIT-general-B3-W7 | pass_with_minor | critical 0・major 0・minor 7 | （起動せず） | — | — | — | AUD-GEN-TEPCO-01（minor）、AUD-GEN-TEPCO-02（minor）、AUD-GEN-TEPCO-03（minor）、AUD-GEN-TEPCO-04（minor）、AUD-GEN-TEPCO-05（minor）、AUD-GEN-TEPCO-06（minor）、AUD-GEN-TEPCO-07（minor） |
| KEPCO | AUDIT-general-B1-W7 | needs_fix | critical 0・major 1・minor 4 | KEPCO-general-W7FIX | AUDIT-general-R1-W7：pass | — | — | なし |
| CHUBU | AUDIT-general-B1-W7 | needs_fix | critical 0・major 1・minor 2 | CHUBU-general-W7FIX | AUDIT-general-R1-W7：pass | — | — | AUD-FIN-GEN-05（minor） |
| JPOWER | AUDIT-general-B2-W7 | needs_fix | critical 0・major 2・minor 4 | JPOWER-general-W7FIX | AUDIT-general-R1-W7：pass_with_minor | — | — | AUD-GEN-JPOWER-R-01（minor） |
| SOJITZ | AUDIT-general-B3-W7 | needs_fix | critical 0・major 2・minor 4 | SOJITZ-general-W7FIX | AUDIT-general-R1-W7：pass_with_minor | — | — | AUD-GEN-SOJITZ-R-01（minor） |
| MARUBENI | AUDIT-general-B2-W7 | needs_fix | critical 0・major 1・minor 3 | MARUBENI-general-W7FIX | AUDIT-general-R1-W7：pass | — | — | なし |
| KANEMATSU | AUDIT-general-B1-W7 | needs_fix | critical 0・major 1・minor 5 | KANEMATSU-general-W7FIX | AUDIT-general-R2-W7：pass | — | — | なし |
| TOYOTA_TSUSHO | AUDIT-general-B1-W7 | needs_fix | critical 0・major 1・minor 3 | TOYOTA_TSUSHO-general-W7FIX | AUDIT-general-R2-W7：pass | — | — | AUD-FIN-GEN-07（minor） |
| SUMITOMO_CORP | AUDIT-general-B3-W7 | pass_with_minor | critical 0・major 0・minor 4 | （起動せず） | — | — | — | AUD-GEN-SUMITOMO_CORP-01（minor）、AUD-GEN-SUMITOMO_CORP-02（minor）、AUD-GEN-SUMITOMO_CORP-03（minor）、AUD-GEN-SUMITOMO_CORP-04（minor） |
| ITOCHU | AUDIT-general-B2-W7 | needs_fix | critical 0・major 1・minor 4 | ITOCHU-general-W7FIX | AUDIT-general-R2-W7：pass | — | — | なし |
| MISI | AUDIT-general-B3-W7 | needs_fix | critical 0・major 2・minor 4 | MISI-general-W7FIX | AUDIT-general-R2-W7：pass | — | — | なし |
| TOBU_REAL_ESTATE | AUDIT-general-B2-W7 | pass_with_minor | critical 0・major 0・minor 5 | （起動せず） | — | — | — | AUD-GEN-TOBU_REAL_ESTATE-01（minor）、AUD-GEN-TOBU_REAL_ESTATE-02（minor）、AUD-GEN-TOBU_REAL_ESTATE-03（minor）、AUD-GEN-TOBU_REAL_ESTATE-04（minor）、AUD-GEN-TOBU_REAL_ESTATE-05（minor） |
| MEC | AUDIT-general-B4-W7 | needs_fix | critical 0・major 2・minor 5 | MEC-general-W7FIX | AUDIT-general-R2-W7：pass | — | — | なし |
| MJD | AUDIT-general-B5-W7 | needs_fix | critical 0・major 1・minor 4 | MJD-general-W7FIX | AUDIT-general-R4-W7：pass_with_minor | — | — | AUD-GEN-MJD-R-01（minor） |
| SHIMIZU | AUDIT-general-B6-W7 | needs_fix | critical 0・major 1・minor 8 | SHIMIZU-general-W7FIX | AUDIT-general-R3-W7：pass_with_minor | — | — | AUD-GEN-SHIMIZU-R-01（minor）、AUD-GEN-SHIMIZU-R-02（minor） |
| KAJIMA | AUDIT-general-B5-W7 | pass_with_minor | critical 0・major 0・minor 2 | （起動せず） | — | — | — | AUD-GEN-KAJIMA-01（minor）、AUD-GEN-KAJIMA-02（minor） |
| TAISEI | AUDIT-general-B4-W7 | pass_with_minor | critical 0・major 0・minor 3 | （起動せず） | — | — | — | AUD-GEN-TAISEI-01（minor）、AUD-GEN-TAISEI-02（minor）、AUD-GEN-TAISEI-03（minor） |
| OBAYASHI | AUDIT-general-B4-W7 | needs_fix | critical 0・major 1・minor 3 | OBAYASHI-general-W7FIX | AUDIT-general-R3-W7：pass | — | — | なし |
| TAKENAKA | AUDIT-general-B5-W7 | pass_with_minor | critical 0・major 0・minor 5 | （起動せず） | — | — | — | AUD-GEN-TAKENAKA-01（minor）、AUD-GEN-TAKENAKA-02（minor）、AUD-GEN-TAKENAKA-03（minor）、AUD-GEN-TAKENAKA-04（minor）、AUD-GEN-TAKENAKA-05（minor） |
| TAKASAGO | AUDIT-general-B6-W7 | pass_with_minor | critical 0・major 0・minor 4 | （起動せず） | — | — | — | AUD-GEN-TAKASAGO-01（minor）、AUD-GEN-TAKASAGO-02（minor）、AUD-GEN-TAKASAGO-03（minor）、AUD-GEN-TAKASAGO-04（minor） |
| SHINRYO | AUDIT-general-B5-W7 | pass_with_minor | critical 0・major 0・minor 3 | （起動せず） | — | — | — | W2-ACC-03（minor）、AUD-GEN-SHINRYO-01（minor）、AUD-GEN-SHINRYO-02（minor） |
| SANKI | AUDIT-general-B6-W7 | pass_with_minor | critical 0・major 0・minor 4 | （起動せず） | — | — | — | AUD-GEN-SANKI-01（minor）、AUD-GEN-SANKI-02（minor）、AUD-GEN-SANKI-03（minor）、AUD-FIN-GEN-06（minor） |
| KANDENKO | AUDIT-general-B4-W7 | needs_fix | critical 0・major 1・minor 1 | KANDENKO-general-W7FIX | AUDIT-general-R3-W7：pass | — | — | なし |
| EXEO | AUDIT-general-B6-W7 | needs_fix | critical 0・major 2・minor 6 | EXEO-general-W7FIX | AUDIT-general-R3-W7：pass_with_minor | EXEO-general-W7FIX2 → AUDIT-general-RS-W7：pass | — | なし |

後継版確認（W7S）：報告の執筆後に改訂された仮説の旧版を引用している箇所を、独立担当が報告ごとに確認した。集約は `shared/models/general_successor_check.md`、各報告への注記は「仮説・検証・反例」節の末尾にある。結論に影響する対は修正し（W7FIX2）、その修正を別担当が再検証した（上表の後継版確認の列）。

最終独立監査（FINAL-general-W7、判定 needs_fix、記録 `audit/reviews/final_general.md`）：48＋2 本の整合、原資料の再照合、記録、修正履歴、開示、倫理を層ごとに監査した。指摘（AUD-FIN-*）のうち修正したものは、別担当が再検証した（W7FIX3、上表の最終監査の列）。

## 指摘の集計（重大度×状態）

| 重大度 | open | resolved |
|---|---|---|
| critical | 0 | 0 |
| major | 0 | 20 |
| minor | 44 | 53 |

## 未解決の指摘（44件）

- TEPCO｜AUD-GEN-TEPCO-01（minor）：結論・知見2の「年次損益を外部価格が支配すること」を検証済みの構造として記すが、根拠の検証はmixed／交絡分離不能であり、検証状態より強い断定になっている。
- TEPCO｜AUD-GEN-TEPCO-02（minor）：「境界の内外で人員の挙動が異なる」の支持として2件の検証を並べるが、同一の2事象に基づく二重計上で、独立した支持は事象2件分にとどまる。
- TEPCO｜AUD-GEN-TEPCO-03（minor）：「字面の不一致は2026年の開示で事実上認められている」は、半期報告書の事実記載（設備投資が減価償却費を上回る）を会社の自認と解釈しており、根拠を超える。
- TEPCO｜AUD-GEN-TEPCO-04（minor）：「原子力は損益の水準を決める変数にとどまる」を知見として断定しているが、該当仮説は判定不能で、仮説の扱いにすべき。
- TEPCO｜AUD-GEN-TEPCO-05（minor）：C-TEPCO-G-006の50.08%の所在がp.72とされているがp.73。媒体の自己申告人数との比較に使う38,074名がFY2024末の値であることが本文に示されず、同節のFY2025値38,341名と混同しうる。
- TEPCO｜AUD-GEN-TEPCO-06（minor）：契約項目の長期歴史・歴代社長が薄い（1951〜2010年の財務・人事、2012年以前の社長が未収集）。限界として明記はあるが、既存有報の5年表・役員欄で補える範囲の補充か、結論の限界欄への欠測明記が必要。
- TEPCO｜AUD-GEN-TEPCO-07（minor）：H-TEPCO-GR-01は「機構が過半を持つ間は単独の大型取得は起きない」と予測するが、報告書自身が記すFY2022の海外企業取得（子会社化）の扱い（「大型」の定義・取得額）が登録に無い。
- CHUBU｜AUD-FIN-GEN-05（minor）：本文は『反例としての向きは変わらない』と発見者の判定のまま記し、独立再検証の『真の反例とは認めず』は自動生成の状況欄にしかない。本文で独立判定を併記すること。台帳のstatus=revalidatedは『偽』の判定を表さないため、統括が状態の扱い（§5hのK-MEC-ER-003と同様の判断記録）を示すことも望ましい。
- JPOWER｜AUD-GEN-JPOWER-R-01（minor）：再検証中に見つけた既存の範囲表記漏れ（W7修正で生じたものではない）。本文の配当性向32.9%は提出会社（単体）の値だが範囲が書かれておらず、連結の値と誤読されうる。同じ有報が連結配当性向30.7%を併記し、会社の還元方針は総還元性向30%目安で示されている。姉妹報告で同型の指摘（AUD-GEN-KEPCO-03、AU
- SOJITZ｜AUD-GEN-SOJITZ-R-01（minor）：再検証中に見つけた既存の範囲表記漏れ（W7修正で生じたものではない）。本文の配当性向106.4%・34.9%はいずれも提出会社（単体）の値だが範囲が書かれていない。連結EPSに対する比は約33.3%（165÷494.95、本再検証の算術）で、単体値と異なる。会社方針は配当性向ではなくDOE・還元率で示されるため論証への
- TOYOTA_TSUSHO｜AUD-FIN-GEN-07（minor）：本文は『統合報告（ALL-general-W7）へ還元した（status returned）』と書くが、台帳の現在の状態は revalidated で、統合の独立判定（mixed／inconclusive）がある。時点を明記するか、現在の状態と独立判定を併記すること。
- SUMITOMO_CORP｜AUD-GEN-SUMITOMO_CORP-01（minor）：見出しはFY2003〜FY2009だが、本文の33,799人→68,633人はFY2003→FY2007の値で、期間ラベルが合っていない（FY2007値は後年に遡及修正）。
- SUMITOMO_CORP｜AUD-GEN-SUMITOMO_CORP-02（minor）：「持分額E 0.73兆円（FY2003）→約4.6兆円（FY2025、推計）」は米国基準の株主資本とIFRSの持分を一つの系列として並べ、開示値を「推計」と表記している。限界欄の「FY2016以降の持分額は推計値」も開示状況と合わない。
- SUMITOMO_CORP｜AUD-GEN-SUMITOMO_CORP-03（minor）：「最も頑健な構造」の根拠として並べる2件の検証は同じデータ・同じ観測に基づき、独立した2件の支持ではない。「約3分の1の出向」の持続はmixedの判定（山型）を併記していない。
- SUMITOMO_CORP｜AUD-GEN-SUMITOMO_CORP-04（minor）：知見1の「本体は約3分の1を出向させて事業会社を経営する」は、考察で推論・未確認とした出向先の実態を断定的に記述しており、事実（出向比率）と推論（事業会社経営）を分けるべき。
- TOBU_REAL_ESTATE｜AUD-GEN-TOBU_REAL_ESTATE-01（minor）：「資金援助なし」は原文の「資金の貸付：無」（親会社からの直接貸付なし）を広げた言い換えで、保証・グループ金融・増資の有無までは示さない。モデル図「資金援助なし」・シナリオBの論拠として使う箇所を原文どおり「資金の貸付なし」に改め、ΔD（約57億円）の出所が未確認である点と併記すること。
- TOBU_REAL_ESTATE｜AUD-GEN-TOBU_REAL_ESTATE-02（minor）：FY2025の総資産急増（+38.0%）と負債等約57億円の調達という知見3・モデルΔDの中核値が、官報原本未照合の二次集約1点に依存する（報告は依存を開示済み）。官報原本または別の独立原典で少なくともFY2025の貸借対照表要旨を照合すること。163人の出所表記（Gビズインフォ由来か官報決算DB由来か）も統一すること
- TOBU_REAL_ESTATE｜AUD-GEN-TOBU_REAL_ESTATE-03（minor）：「撤退・閉鎖・事業終了の記載は見つからない」とするが、住宅宿泊（民泊）形態の「再スタート」は事業形態の終了を含みうる。累積追加型（H-RED-G-009）の判定で、形態変更を撤退・選別の候補として明示的に扱い、反例となるかを記すこと。
- TOBU_REAL_ESTATE｜AUD-GEN-TOBU_REAL_ESTATE-04（minor）：利益概念の異なる2値の1回の観測比を「弾性約8倍」としてモデル関係式に置いている。限界章で注記はあるが、モデル本文でも概念差と単一観測であることを明記し、例示値として扱うこと。
- TOBU_REAL_ESTATE｜AUD-GEN-TOBU_REAL_ESTATE-05（minor）：同一原典の重複登録。本文の主張で両者を独立支持として二重加算している例は確認されなかったが、統括に連結を依頼し、出典節の資料列挙を原典単位に整理すること。
- MJD｜AUD-GEN-MJD-R-01（minor）：AUD-GEN-MJD-01の修正で「親会社向け以外」と「連結外」を区別したが、§条件付き将来像1は親会社向け比率が35%を下回り進捗度計上額が維持された場合に「連結外の需要が自立した基盤であることが確定する」と書き、変数説明は「Dx：連結外の売上比率」のままである。観測できるのは親会社向け比率だけなので、その場合に言
- SHIMIZU｜AUD-GEN-SHIMIZU-R-01（minor）：AUD-GEN-SHIMIZU-01の修正の残余である。知見4・構造モデル・結論の断定は撤回された。しかし仮説節の改訂項には、W5の読み『自己株式取得は売却の大きい年に生じた』が、期間の限定なしに（事実）として残っている。同じ報告が示す4通期では、売却収入が最大のFY2025に取得は100億円へ縮んでおり、この一般化は
- SHIMIZU｜AUD-GEN-SHIMIZU-R-02（minor）：W7で新たに入った記述である。報告本文は、CF科目全体の値554億円を日本道路の完全子会社化の額としている。同社の注記（552億円）とも、自らの推論記録C-SHIMIZU-GF-009（552億円）とも一致しない。『日本道路の完全子会社化（取得対価552億円、CF上の子会社株式追加取得の支出は計554億円）』のように区
- KAJIMA｜AUD-GEN-KAJIMA-01（minor）：本文とV-KAJIMA-GR-006は概況の文言だけを採り、H-GCN-G-005の予測3（要因説明に開発売却と建設採算の双方）を整合と判定した。しかし会社がセグメント⑤で営業利益減少の「主因」としたのは販管費（人件費）の増加で、仮説の二要因の外にある。暫定supportsは維持できるが、第三の要因を記載しないため支持
- KAJIMA｜AUD-GEN-KAJIMA-02（minor）：「手持ち工事が厚い（約1.61年分）のにトラフが最も浅い」は5社比較の形をとるが、他社の繰越高／売上は1社（竹中1.38）しかなく、鹿島の残高が5社の中で厚いことは示されていない。この一文は、残高の厚さを主変数から外して改訂版H-KAJIMA-GR-01へ移る理由の一つになっている。比較基準が欠けているため、根拠として
- TAISEI｜AUD-GEN-TAISEI-01（minor）：構造の結論の第一要素「契約の価格条件（未改定比率）と建設物価で動く建築採算」は、観測できない変数uと会社自身の説明に依存する、自作で未検証の仮説（H-TAISEI-GR-01）の内容である。知見1では「未検証」と付記しているが、結論には付記がなく、確立した構造として読める。結論でも未検証・会社説明依存と明記すること。
- TAISEI｜AUD-GEN-TAISEI-02（minor）：「建築について同社は、不採算工事の減少と工事損失引当金の戻入（275.9億円）で説明する」は、会社の説明と注記の数値を混同している。有報本文が要因に挙げるのは「不採算工事の減少に伴う利益率好転」だけで、27,593百万円はセグメント注記の引当金の増減額である（C-TAISEI-G2-005も両者を分けて記載）。会社の説
- TAISEI｜AUD-GEN-TAISEI-03（minor）：(1)現況の株価として2026年12月4日の値と全期間の年率だけを示し、最新年度の値動き（2025年末比約−25%）を記していない。因果の主張は要らないが、最新時点と全期間を区別する契約上、年内の変化は記録しておくこと。(2)§出典が会社の適時開示S-TAISEI-G2-005を「行政・国会・報道」に分類しており、独立
- TAKENAKA｜AUD-GEN-TAKENAKA-01（minor）：同じ2007年事案を、§仮説・検証・反例では「確認済み事案」と書き、他の2節では「二次報道に依存・一次未確認」と書いており、表記が不整合である。唯一の根拠がmetadata_onlyではない（引用ブログはpartialで読了）ためUNVERIFIED規則のmajorには当たらないが、事実として提示される箇所は「二次報道
- TAKENAKA｜AUD-GEN-TAKENAKA-02（minor）：本文は131億円を単独営業利益622億円の注記としてのみ記す。しかし有報(6)は連結の営業利益にも含まれると明記している。連結経常利益率6.7%のうち約0.8pt（131／16,148億円）は一時要因であり、5社比較（C-GCN-G-005・026）とFY2017比較に使う連結の率は未調整のままである。FY2017＞F
- TAKENAKA｜AUD-GEN-TAKENAKA-03（minor）：2008〜2012年に新卒で入った世代は、2025年には概ね30代半ば〜40歳前後である。この世代が薄ければ30代が薄く見えるはずだが、30代は最も増えている。40代の減少は、1990年代後半〜2000年代前半の採用世代の移動のほうと整合し、30代の増加にはキャリア採用の寄与もありうる。推論の世代の向きが合っていない。
- TAKENAKA｜AUD-GEN-TAKENAKA-04（minor）：本文は「2013年以前の交代時期の根拠はWikipediaのみ」と限定する一方で、「創業家以外で初めて」という性質の主張には同じ限定を付けず、知見7（交代後の構造の連続性）の区切りとして使っている。一次未確認であることを知見7にも明記し、台帳にあるFY2018有報（S-TAKENAKA-G2-005）の役員略歴で201
- TAKENAKA｜AUD-GEN-TAKENAKA-05（minor）：知見2は経常利益率2.2%未満の局面（FY2008〜2013）で「配当が40円台に下がり」と書くが、FY2008は50円で、40円はFY2009〜2013である。また値は40円ちょうどで「40円台」でもない。局面と配当水準の対応が1年ずれており、本文の配当一覧・反例記録と整合しない。
- TAKASAGO｜AUD-GEN-TAKASAGO-01（minor）：「中計策定時の利益目標（2026年度経常利益200億円）は、2年前倒しで大幅に超過された」とするが、既引用の最新有報の5年推移ではFY2023（中計初年度）に261億円で既に目標を超えている（3年前倒し）。数値の時期の誤り。
- TAKASAGO｜AUD-GEN-TAKASAGO-02（minor）：会社定義の成長投資580億円（うち人的投資210億円は報酬体系改訂・人員純増という費用性支出）を根拠にH-TAKASAGO-G-02・H-HVC-G-009の高砂部分を「不成立」とし、K-TAKASAGO-GR-002としてH-XG-03へ返却している。分子・分母の定義を揃えた点は妥当だが、根拠は算定方法非開示の自己申
- TAKASAGO｜AUD-GEN-TAKASAGO-03（minor）：知見5は債権約500億円減・現金約150億円増を単体の数値と明記せずに記述している（最新年度節では単体と明記）。知見1の「専門工事層（空調・電気通信）で同期している」は、電気通信のエクシオがFY2020→23に−0.8pt・FY2023→25に+1.0ptと弱く、電気通信層全体の同期を示すには過大。範囲と表現の精度の問
- TAKASAGO｜AUD-GEN-TAKASAGO-04（minor）：業際研事件の文脈で社名が挙げられたという評判上敏感な記述を観測事実として掲げるが、台帳上の根拠関係がcontextのみで支持関係・発言番号単位の位置が登録されていない。報告書の留保表現は適切だが、該当発言の位置（発言番号）を特定してsupportとして登録するか、記述を削るべき。
- SHINRYO｜W2-ACC-03（minor）：Sole support of C-HVC-G-022 (Shinryo HD restructuring-plan targets and period) is a search-engine index summary of a METI PDF that could not be opened. The clai
- SHINRYO｜AUD-GEN-SHINRYO-01（minor）：K-SHINRYO-GR-001（単体−2.7pt）は2年窓では閾値を超えるが、層比較に使われた3年窓（FY2020→FY2023）では−0.9ptで閾値（−1pt以内）に収まる窓依存の反例である。V-SHINRYO-GR-008はこの−0.9ptを不成立側に併記しており、記述が矛盾している。本文は−2.7ptのみを示
- SHINRYO｜AUD-GEN-SHINRYO-02（minor）：§企業境界は「経済産業省の事業再編計画認定（2024-09-19）の内容は…未確認として扱う」とし、内容は正しく未確認とする。しかし認定の存在・日付・対象（新菱ホールディングス）そのものを前提として書いており、その根拠は検索索引の要約とnot_retrievedの原典だけである。内容を未確認とする限定があるためmajo
- SANKI｜AUD-GEN-SANKI-01（minor）：知見5は「還元目標は達成・超過している」、知見8は「会社が単独で決められる分配の目標は達成され、外部依存の目標は未達になりやすい」とするが、会社が単独で決められる自己株式取得はPhase3で計画の58%、MTP2027初年度も24%（経過按分33%）にとどまる。自社データ内の反例が記載されておらず、非対称の考察と「還元
- SANKI｜AUD-GEN-SANKI-02（minor）：結論の検証結果で「受注残を介した1〜2年の遅れは、受注/売上比で検出された」と断定するが、指標は同一データ上で複数の仕様を試した後に選ばれ、需要循環の共通要因・逆因果を排除していない（本文の点検節で自認）。H-SANKI-GR-01は未検証。結論には「探索的な標本内相関」である旨を併記すべき。
- SANKI｜AUD-GEN-SANKI-03（minor）：「三井系の資本接続は不成立（三井生命9.45%から大樹生命5.70%へ）」と判定するが、同一法人の持株比率低下は「弱化」を示すにとどまり、「不成立」には大樹生命の現在の系列（三井系でないこと）の確認が前提となる。その前提を報告書自身が未確認としており、判定語が根拠を超える。「弱化（系列帰属は未確認）」とすべき。
- SANKI｜AUD-FIN-GEN-06（minor）：本文は『新しい反例K-SANKI-GR-001（open）として…返却した』と書くが、台帳の現在の状態は revalidated である。執筆時点の状態であることを明記するか、現在の状態に改めること。
