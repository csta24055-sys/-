# AUDIT-equipment-individual

状態：統括による集計（tools/audit_summary.py が監査台帳から生成）。対象：reports/equipment/01〜24。

監査は報告書の作成者と別の担当（Opus・高推論）が行い、critical／major の指摘、または独立検証（W6V）から回付された反例がある報告書だけ修正担当を起動した。修正後は別の担当が再検証した。minor だけの指摘は資源規則（control/plan.md §5f）により未修正のまま、各報告書末尾の「独立監査の状況」に開示している。

## 企業別の監査・修正・再検証

| 企業 | 独立監査 | 判定 | 指摘（重大度） | 修正 | 再検証：判定 | 後継版確認の修正 → 再検証：判定 | 最終監査の修正 → 再検証：判定 | 未解決の指摘 |
|---|---|---|---|---|---|---|---|---|
| TEPCO | AUDIT-equipment-B2-W7 | needs_fix | critical 0・major 1・minor 5 | TEPCO-equipment-W7FIX | AUDIT-equipment-R1-W7：pass | — | — | なし |
| KEPCO | AUDIT-equipment-B3-W7 | pass_with_minor | critical 0・major 1・minor 6 | （起動せず） | — | KEPCO-equipment-W7FIX2 → AUDIT-equipment-RSA-W7：pass | — | AUD-EQU-KEPCO-01（minor）、AUD-EQU-KEPCO-02（minor）、AUD-EQU-KEPCO-03（minor）、AUD-EQU-KEPCO-04（minor）、AUD-EQU-KEPCO-05（minor）、AUD-EQU-KEPCO-06（minor） |
| CHUBU | AUDIT-equipment-B2-W7 | pass_with_minor | critical 0・major 0・minor 4 | （起動せず） | — | — | — | AUD-EQU-CHUBU-01（minor）、AUD-EQU-CHUBU-02（minor）、AUD-EQU-CHUBU-03（minor）、AUD-EQU-CHUBU-04（minor） |
| JPOWER | AUDIT-equipment-B2-W7 | needs_fix | critical 0・major 1・minor 4 | JPOWER-equipment-W7FIX | AUDIT-equipment-R1-W7：pass | — | JPOWER-equipment-W7FIX3 → AUDIT-equipment-RSF-W7：pass | なし |
| SOJITZ | AUDIT-equipment-B3-W7 | pass_with_minor | critical 0・major 0・minor 6 | （起動せず） | — | — | SOJITZ-equipment-W7FIX3 → AUDIT-equipment-RSF-W7：pass | AUD-EQU-SOJITZ-01（minor）、AUD-EQU-SOJITZ-02（minor） |
| MARUBENI | AUDIT-equipment-B1-W7 | pass_with_minor | critical 0・major 0・minor 10 | （起動せず） | — | — | MARUBENI-equipment-W7FIX3 → AUDIT-equipment-RSF-W7：pass_with_minor | AUD-EQU-MARUBENI-01（minor）、AUD-EQU-MARUBENI-02（minor）、AUD-EQU-MARUBENI-03（minor）、AUD-EQU-MARUBENI-04（minor）、AUD-EQU-MARUBENI-05（minor）、AUD-EQU-MARUBENI-06（minor）、AUD-EQU-MARUBENI-07（minor）、AUD-EQU-MARUBENI-08（minor）、AUD-EQU-MARUBENI-RSF-01（minor） |
| KANEMATSU | AUDIT-equipment-B2-W7 | needs_fix | critical 0・major 3・minor 5 | KANEMATSU-equipment-W7FIX | AUDIT-equipment-R1-W7：pass_with_minor | — | — | AUD-EQU-KANEMATSU-R-01（minor） |
| TOYOTA_TSUSHO | AUDIT-equipment-B1-W7 | needs_fix | critical 0・major 1・minor 5 | TOYOTA_TSUSHO-equipment-W7FIX | AUDIT-equipment-R1-W7：pass_with_minor | — | — | AUD-EQU-TOYOTA_TSUSHO-R-01（minor） |
| SUMITOMO_CORP | AUDIT-equipment-B1-W7 | needs_fix | critical 0・major 1・minor 3 | SUMITOMO_CORP-equipment-W7FIX | AUDIT-equipment-R1-W7：pass | — | — | なし |
| ITOCHU | AUDIT-equipment-B3-W7 | needs_fix | critical 0・major 1・minor 4 | ITOCHU-equipment-W7FIX | AUDIT-equipment-R2-W7：pass_with_minor | — | — | AUD-EQU-ITOCHU-R-01（minor）、AUD-EQU-ITOCHU-R-02（minor） |
| MISI | AUDIT-equipment-B1-W7 | needs_fix | critical 0・major 1・minor 7 | MISI-equipment-W7FIX | AUDIT-equipment-R2-W7：pass | — | MISI-equipment-W7FIX3 → AUDIT-equipment-RSF-W7：pass | なし |
| TOBU_REAL_ESTATE | AUDIT-equipment-B3-W7 | needs_fix | critical 0・major 1・minor 4 | TOBU_REAL_ESTATE-equipment-W7FIX | AUDIT-equipment-R2-W7：pass | — | — | なし |
| MEC | AUDIT-equipment-B5-W7 | needs_fix | critical 0・major 1・minor 3 | MEC-equipment-W7FIX | AUDIT-equipment-R2-W7：pass | — | — | なし |
| MJD | AUDIT-equipment-B4-W7 | needs_fix | critical 0・major 2・minor 3 | MJD-equipment-W7FIX | AUDIT-equipment-R2-W7：pass | — | — | なし |
| SHIMIZU | AUDIT-equipment-B4-W7 | needs_fix | critical 0・major 2・minor 2 | SHIMIZU-equipment-W7FIX | AUDIT-equipment-R3-W7：pass | — | — | なし |
| KAJIMA | AUDIT-equipment-B5-W7 | needs_fix | critical 0・major 1・minor 4 | KAJIMA-equipment-W7FIX | AUDIT-equipment-R3-W7：pass_with_minor | — | — | AUD-EQU-KAJIMA-R-01（minor） |
| TAISEI | AUDIT-equipment-B4-W7 | needs_fix | critical 0・major 1・minor 4 | TAISEI-equipment-W7FIX | AUDIT-equipment-R3-W7：pass | — | — | なし |
| OBAYASHI | AUDIT-equipment-B4-W7 | needs_fix | critical 0・major 2・minor 2 | OBAYASHI-equipment-W7FIX | AUDIT-equipment-R3-W7：pass | — | — | なし |
| TAKENAKA | AUDIT-equipment-B5-W7 | needs_fix | critical 0・major 1・minor 4 | TAKENAKA-equipment-W7FIX | AUDIT-equipment-R3-W7：pass | — | TAKENAKA-equipment-W7FIX3 → AUDIT-equipment-RSF-W7：pass | なし |
| TAKASAGO | AUDIT-equipment-B5-W7 | needs_fix | critical 0・major 2・minor 3 | TAKASAGO-equipment-W7FIX | AUDIT-equipment-R4-W7：pass | TAKASAGO-equipment-W7FIX2 → AUDIT-equipment-RSA-W7：pass | — | なし |
| SHINRYO | AUDIT-equipment-B6-W7 | needs_fix | critical 0・major 3・minor 5 | SHINRYO-equipment-W7FIX | AUDIT-equipment-R4-W7：pass | — | SHINRYO-equipment-W7FIX3 → AUDIT-equipment-RSF-W7：pass_with_minor | AUD-EQU-SHINRYO-RSF-01（minor） |
| SANKI | AUDIT-equipment-B6-W7 | needs_fix | critical 0・major 2・minor 4 | SANKI-equipment-W7FIX | AUDIT-equipment-R4-W7：pass_with_minor | — | — | AUD-EQU-SANKI-R-01（minor） |
| KANDENKO | AUDIT-equipment-B6-W7 | needs_fix | critical 0・major 1・minor 3 | KANDENKO-equipment-W7FIX | AUDIT-equipment-R4-W7：pass | — | — | なし |
| EXEO | AUDIT-equipment-B6-W7 | needs_fix | critical 0・major 2・minor 3 | EXEO-equipment-W7FIX | AUDIT-equipment-R4-W7：pass | — | — | なし |

後継版確認（W7S）：報告の執筆後に改訂された仮説の旧版を引用している箇所を、独立担当が報告ごとに確認した。集約は `shared/models/equipment_successor_check.md`、各報告への注記は「仮説・検証・反例」節の末尾にある。結論に影響する対は修正し（W7FIX2）、その修正を別担当が再検証した（上表の後継版確認の列）。

最終独立監査（FINAL-equipment-W7、判定 pass_with_minor、記録 `audit/reviews/final_equipment.md`）：48＋2 本の整合、原資料の再照合、記録、修正履歴、開示、倫理を層ごとに監査した。指摘（AUD-FIN-*）のうち修正したものは、別担当が再検証した（W7FIX3、上表の最終監査の列）。

## 指摘の集計（重大度×状態）

| 重大度 | fixed | open | resolved |
|---|---|---|---|
| critical | 0 | 0 | 0 |
| major | 0 | 0 | 31 |
| minor | 3 | 28 | 72 |

## 未解決の指摘（28件）

- KEPCO｜AUD-EQU-KEPCO-01（minor）：「KenesのCOP向上はScope1ではなくカテゴリ13を減らす」は限定が足りない。GHG表は5社境界（Kenesを含む）なので、Kenesが熱供給事業者として自ら燃料・電力を調達・運転する設備（中之島DHC等）の効率改善は、Scope1に現れるか、グループ内の電力として発電のScope1に吸収される。カテゴリ13に
- KEPCO｜AUD-EQU-KEPCO-02（minor）：火力1MWh当たりScope1の比較（「原単位の変化は年4%以内」）は、FY2024の算定対象ガス追加をまたいでいる。分子は5社のScope1、分母は本体の火力電力量で、境界も一致しない。どちらも注記されていないので、本文とモデルのパラメータに定義の不連続を明記すること。
- KEPCO｜AUD-EQU-KEPCO-03（minor）：所有境界（熱源＝Kenes、空気側＝顧客）は原典と一致する。しかし同じ頁にある、顧客所有の空気側設備にも運用コンサルティングで関与するという記載を省いている。換気量・空気質と省エネのトレードオフが生じうる経路に直接かかわる限定情報なので、加えて考察を限定すること。
- KEPCO｜AUD-EQU-KEPCO-04（minor）：「研究→商品化 約3年」を構造モデルの経路と遅れのパラメータに組み込んでいるが、根拠は未検証の改訂仮説と時期の一致2例だけである。検証済みの関係と区別するため、図とパラメータ列挙で未検証であることを明示すること（破線・注記）。
- KEPCO｜AUD-EQU-KEPCO-05（minor）：法人番号は、但し書きはあるものの【観測事実】の段に置かれ、根拠はmetadata_onlyの1件だけである（UNVERIFIED規則。但し書きがあるためminor）。国税庁法人番号公表サイトで照合するか、観測事実から外すこと。C-PWR-E-003についても、本文で用いたS-KEPCO-ER-001を台帳の根拠に加える
- KEPCO｜AUD-EQU-KEPCO-06（minor）：「2026年12月4日の月末終値」は月末値ではない。「直近月次終値（2026-12-04時点、二次データ）」に改めること。
- CHUBU｜AUD-EQU-CHUBU-01（minor）：FY2015の分子「流通」は送変配のみで電気事業「その他」を含まないが、FY2019・FY2025のネットワーク／PGは「その他」（業務設備等）を含む。同一定義（送変配のみ）にそろえるとFY2019は43.4%（105,266／242,646）、FY2025は57.4%（188,144／327,998）で、「火力承継（
- CHUBU｜AUD-EQU-CHUBU-02（minor）：最新年度の主要資料が二次掲載コピーで台帳登録されている。値の誤りはないが、原典系統を明確にするためlocatorをEDINET原本（S100YDH0）へ差し替えること。
- CHUBU｜AUD-EQU-CHUBU-03（minor）：本文は両反例を「open」と記すが、台帳の状態はrevalidated。状態表記を台帳と一致させること。
- CHUBU｜AUD-EQU-CHUBU-04（minor）：「資本関係の強さ」の比較に、所有株式数割合と議決権比率、異なる時点の値が混在している。単調関係がないという結論は変わりにくいが、指標と時点をそろえて表示すること。
- SOJITZ｜AUD-EQU-SOJITZ-01（minor）：FY2025末ののれん（13,213百万円）と割引率（8.5〜15.9%）は、引用済みでfull取得の有報にある。それなのに報告書は「FY2025末残高は未確認」とし、FY2024の割引率8.8〜15.2%を「（当期）」と表記し、モデル回路Aにはのれん約124億円を使っている。最新年度の値に更新すること。
- SOJITZ｜AUD-EQU-SOJITZ-02（minor）：「熱量」は電力を含む総エネルギー使用量である（単体の値が電力の換算値とほぼ一致する）。報告書は「電力使用量+48.8%・熱量−17.5%」と燃料側の系列のように対置しており、範囲の読み違いである。総エネルギーに占める電力の比率（約6.5%→約11.8%）と、総量から電力を差し引いた燃料側の値で示し直すこと。電化の方向と
- MARUBENI｜AUD-EQU-MARUBENI-01（minor）：数値は再現したが、本文は「Scope2の減少は…係数基準の改定と国別係数の更新によるものである」と断定し、台帳の限界欄が明記する国別構成（購入電力の地域ミックス）変化の交絡を落としている。暗黙係数fの低下は係数改定・IEA係数更新・地域構成変化の合成であり、因果の帰属を限定すべき。
- MARUBENI｜AUD-EQU-MARUBENI-02（minor）：FY2024→FY2025（Scope1+2 −9.9%）を「定義変更なし・燃料活動量の減少」と分類し、改訂仮説H-MARUBENI-ER-002の第5項（保持資産の活動量）の根拠にしているが、同年度に連結範囲規則（清算・売却方針決定済み子会社の扱い）が変わった可能性を会社注記が示し、本文自身も最新年度の限界でそれを認
- MARUBENI｜AUD-EQU-MARUBENI-03（minor）：小見出しが列挙値すべてを保証付きと読ませるが、購入電力量と再エネ比率は保証対象外。保証範囲（☆★）を値ごとに区別すべき。
- MARUBENI｜AUD-EQU-MARUBENI-04（minor）：「（前計画はFY2024に約17%削減）」は達成実績と読める。原文は計画書上の削減計画値で、達成の記載ではない。「約17%削減する計画」と記すべき。
- MARUBENI｜AUD-EQU-MARUBENI-05（minor）：「持分法の適用対象かどうかの細部は確認できていない（C-MARUBENI-E-004限界欄）」とするが、引用済みの原典の同じ欄で持分法適用の関連会社として掲載されており、限界は解消できる。境界の記述を更新し、MISI報告の境界記述とも整合させるべき。
- MARUBENI｜AUD-EQU-MARUBENI-06（minor）：(a)「約25年間…一貫して」「どの時期にも確認できない」は有報2時点と未確認の索引に基づく一般化で、中間年度は未読。観測時点を明示すべき。(b)「燃焼設備の大半は建築設備ではなく、生石灰製造などのプロセスや発電、食品・資源の各設備」は事業別配分が未開示のまま断定しており、生石灰製造は燃料燃焼（エネルギー起源）ではなく
- MARUBENI｜AUD-EQU-MARUBENI-07（minor）：(a) YondrのPUE基準はグループ全体の資金調達適格基準で、丸紅との西東京案件に固有の開示ではない（本文限界2で認識済み）。知見4「丸紅の提携先でも成立した」とV-MARUBENI-ER-004のcontradicts判定は「提携先組織の一般基準」の範囲に限定して記述すべき。「空冷N+1冗長構成」は冗長方式で性能
- MARUBENI｜AUD-EQU-MARUBENI-08（minor）：設備層契約の重点項目（職務・配属・育成の公開実例）が未収集。本体に設備技術職がない構造でも、子会社（三峰川電力、丸紅プロテックス、丸紅新電力等）の技術系職務や本体の職種別採用ページは収集可能なまま残っている。補うか、収集不能の理由を記すべき。
- MARUBENI｜AUD-EQU-MARUBENI-RSF-01（minor）：C-MARUBENI-EF3-003は『単体の人数は海外事業所の現地社員306人と他社からの出向者97人を含み、他社への出向者1,349人を除くと3,279人』と記すが、注記は従業員数4,225人に306人・97人を加え（含め）、他社への出向者1,349人を除いた人員数が3,279人という意味で、4,225人は306人
- KANEMATSU｜AUD-EQU-KANEMATSU-R-01（minor）：W7で追加した考察4は、グループ全体の全固定資産（機械・車両・ソフトウェア等を含む）の購入額按分値であるカテゴリー2を、そのまま『自社施設』のWLC段階（A1〜A5・B4〜B5）に対応させ、Scope1+2との比から『自社施設のWLCで見ると運用より内包が大きい側にある』と事実として述べている。これは同じ節の限界（37
- TOYOTA_TSUSHO｜AUD-EQU-TOYOTA_TSUSHO-R-01（minor）：有形固定資産合計の減少（−23,438百万円）のうちFY2025分は約57%で、約43%（土地では約61%）はFY2016〜FY2024の9年間に生じている。したがって『10年をかけた漸進的な移行ではない』は単体BSの3時点値と整合しない（両方の成分がある）。またFY2025の減少額を9棟売却に帰す記述は、有形固定資産
- ITOCHU｜AUD-EQU-ITOCHU-R-01（minor）：W7修正で『幅を考慮しても』を加えて再掲された文が、カテゴリ11を含む大小関係を『5年度を通じて』成り立つとしているが、カテゴリ11はFY2021〜FY2023に開示がなく、この3年度については比較できない。本社＜カテゴリ14は5年度（表示桁の幅でも）成り立ち、カテゴリ14＜カテゴリ11は開示のあるFY2024・FY2
- ITOCHU｜AUD-EQU-ITOCHU-R-02（minor）：新規記録 C-ITOCHU-EF-002 が FY2023・FY2024 のグループScope1+2を開示合計（1,690・1,726）ではなく内訳の和（1,689・1,727）で記載し、『グループScope1+2』と称している。比の幅（0.23〜0.87倍、FY2025 0.27〜0.81倍）の表示桁には影響しないが
- KAJIMA｜AUD-EQU-KAJIMA-R-01（minor）：W7で追加した記述は、燃料と逆方向だった年数を完成工事高と売上の両方について『4年中3年』（FY2023・FY2024・FY2025）としている。完成工事高（FY2024 −0.7%）では正しいが、単体売上高はFY2024に+0.45%で燃料（+5.4%）と同方向で、逆方向はFY2023・FY2025の2年（4年中2年
- SHINRYO｜AUD-EQU-SHINRYO-RSF-01（minor）：W7FIX3で、l.249に『城口研究所との共同企業体が機械設備』と、JV名の『城口』を城口研究所と同定する記述が追加された。原典と主張記録はJV名を『新菱・城口特定建設工事共同企業体』と記すだけで、構成員の正式社名は書いていない。同定は妥当な推定だが事実として書かれ、修正記録にも記載がない（指摘AUD-FIN-ALL
- SANKI｜AUD-EQU-SANKI-R-01（minor）：2024年度のカテゴリ11売上原単位を『10.2』と表示しているが、正しくは約10.1 t/百万円（10.146）。前年比（−37.2%・−26.0%）と単調減少の結論は変わらないが、W7で新規登録した訂正記録 C-SANKI-EF-001 の statement にも同じ丸め誤りが入っており、統括への訂正回付に使われ

## 統括の所見

- 最終独立監査（FINAL-equipment-W7）は pass_with_minor で、minor 9 件だった。AUDIT-final は、設備層の個別報告に minor 2 件（MISI、SHINRYO：層をまたぐ資料の査読記録）を加えた。
  - 統括の事項 1 件（is_out_of_sample の定義、AUD-FIN-EQU-09）は、docs/02 の追補で対応した。
  - 残りは W7FIX3 で修正し、別担当の再検証（AUDIT-equipment-RSF-W7）で 11 件とも confirmed になった。
  - 設備の統合報告が一般層の仮説 H-XG-01 を引いていた件は、ID の改訂関係（→H-ALL-G-05）だけを併記して解消した。層の独立のため、内容は参照していない。
- 最終の再検証で出た minor 2 件は、開示にとどめた。
  - AUD-EQU-MARUBENI-RSF-01：新規の主張記録 C-MARUBENI-EF3-003 が、注記の加減を逆に読んでいる。報告の本文では使っていない。
  - AUD-EQU-SHINRYO-RSF-01：JV 構成員の同定が推定であることを明記していない。
- 指摘の状態の読み方は第一層と同じである。resolved は再検証済み、fixed は修正済みで再検証なし、open は開示。
- 反例：設備層の 91 件は、すべて発見元以外の V 記録で再検証済み（revalidated）である。K-ALL-E-001 は、W7K2 で真の反例と認められなかった（V-KRV2-E-001）。
- 未検証・未決のまま残る主な事項：
  - 統合の現行仮説 8 件のうち、独立の検証記録を持つのは H-ALL-E-06（V-OBAYASHI-EF-001 supports、大林組のみ）と H-ALL-EF-03（V-KRV2-E-004 inconclusive）だけである。H-ALL-E-01・02・07、H-ALL-EF-04・05・08 は未検証である。
  - H-ALL-EF-05 の反例候補（JFS の効果保証型 ESCO、McClure の成果保証型請負）は未判定である。
  - H-ALL-EF-03 の活動量の代理指標と閾値は、2026〜2028 年の検定の前に固定する必要がある。
  - is_out_of_sample は二値で、混在標本を区別しない（docs/02 v1.3 追補）。
