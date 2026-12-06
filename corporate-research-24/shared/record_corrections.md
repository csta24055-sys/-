# 記録訂正一覧（統括管理）

状態：W5〜W7で判明した既存記録の誤り。研究記録は追記専用のため原記録は変更せず、訂正記録（correct_ids）または本一覧で参照する。報告書・統合・監査は誤記録を単独根拠にしない。

| 誤りのある記録 | 問題 | 訂正・正しい記録 | 発見 |
|---|---|---|---|
| M-SANKI-G-051, M-SANKI-G-052, M-SANKI-G-053, M-SANKI-G-054 | セグメント利益の基準を営業利益としているが、有報（S-SANKI-G-001 p.119-120 注3）では経常利益に調整されている | C-SANKI-GR-001 | SANKI-general-W5 |
| C-SANKI-G-027 | 分割後EPS 148.99円は単体EPS。連結EPSは153.51円 | C-SANKI-GR-009 | SANKI-general-W5 |
| C-MEC-G-018 | 社長就任年が誤り（正しくは2011年） | C-RED-G-006 | XFER-general-RED-W2 |
| M-SUMITOMO_CORP-E-013 | 38Mtは Scope3 全体ではなくカテゴリ13+15の目標基準値 | C-TRG-E-017 | XFER-equipment-TRG-W2 |
| C-KANDENKO-G-015 | 東電向け売上比率低下の解釈：FY2021以降の収益認識基準（東電PG支給材の純額表示）による会計要因約5.2ptを含む | C-KANDENKO-GR-006 | XFER-general-EIC-W2 / KANDENKO-general-W5 |
| M-CHUBU-G-038 | 配当性向61.1%は提出会社（単体）の値で、scope『連結』は誤り（連結配当性向23.2%） | （訂正記録なし：本一覧で訂正） | AUDIT-general-B1-W7 (AUD-GEN-CHUBU-01) |
| companies/ITOCHU/identity.json | 伊藤忠丸紅鉄鋼を子会社としていたが、有報では持分法適用関連会社／ジョイント・ベンチャー（identity_corrections.json で訂正済み） | C-ITOCHU-G2-012 | ITOCHU-general-W5 |
| C-TAKENAKA-G2-018 | 事業等のリスク項目数を12としているが原典は14項目 | C-TAKENAKA-GR-009 | TAKENAKA-general-W5 |
| C-TEPCO-E-022, C-TEPCO-E-023 | 関係会社表の抽出順序の崩れにより、日本ファシリティ・ソリューション（JFS）に別会社（東京電力ホームテック等）の事業内容「省エネルギー化に関する企画…設計及び施工」と議決権51.0%を対応させていた。第101・102期有報ではJFSは議決権100.0%（間接）・事業内容「エネルギーサービス」 | C-TEPCO-ER-004 | TEPCO-equipment-W5 |
| C-HVC-E-023 | 保守比率「12年間7.8〜8.4%」は抜粋年の範囲。FY2013〜FY2025の全13期では7.39%（FY2018）〜8.79%（FY2020）。横ばいという結論は不変 | C-TAKASAGO-ER-007 | TAKASAGO-equipment-W5 |
| C-SHIMIZU-E-031 | 「導入先は未公表」としていたが、FY2019有報は複数の電子デバイス装置メーカーの生産ラインでの採用を記載。「約50%」は循環風量削減率（ランニングコストは30%削減）で指標定義に注意 | C-SHIMIZU-ER-004 | SHIMIZU-equipment-W5 |
| C-XE-011, V-XE-011 | 東武グループのScope2寄与72%は有報の保証前集計値による。保証付き系列（環境データ頁）では98.8%で結論が変わる。Scope1も有報104千tと環境データ頁122,358tで不一致。V-XE-011 の結果文（東武72%、80%基準は三菱地所のみ）も同じ入力に依拠（保証付き系列では東武も80%基準を満たす） | C-TOBU_REAL_ESTATE-ER-006 | TOBU_REAL_ESTATE-equipment-W5 / XFER-equipment-W6V |
| K-TRG-E-006 | 「資本・持分・兼任・関係内容は不変」は誤り。中設エンジの営業上の取引欄は第98期「業務受託」→第99期以降「－」に変わっている（V-TRG-E-016 も同じ前提に依拠） | K-ITOCHU-ER-001 | ITOCHU-equipment-W5 |
| M-TAKENAKA-E-014, C-TAKENAKA-E-019 | 2025年のScope1+2合計102,485tはScope2マーケット基準との和（2019〜2024年はロケーション基準との和）。基準年比−31.4%は異なる算定基準の比較で、ロケーション基準でそろえると−17.9%（122,781t） | C-TAKENAKA-ER-001, C-TAKENAKA-ER-002 | TAKENAKA-equipment-W5 |
| M-HVC-E-293, M-HVC-E-296, M-HVC-E-299, M-HVC-E-302, M-HVC-E-305 | 指標名 scope3_emissions だが値は表の「合計」（Scope1,2を含む）で、Scope3単独より0.1〜0.2%大きい。ESGデータ2026の2020年度Scope3「9,395,143」は誤植で6,395,143が整合。カテゴリ11比率の結論は不変 | C-SANKI-ER-005 | SANKI-equipment-W5 |
| C-HVC-E-015 | 高砂熱学のScope3原単位「連結売上1億円当たり約12.7t」は単位が100倍誤り。正しくは連結売上百万円当たり約12.7t-CO2e（1億円当たり約1,274t-CO2e）（AUD-EQU-TAKASAGO-01） | C-TAKASAGO-EF-001 | TAKASAGO-equipment-W7FIX |
| C-SANKI-ER-004, C-SANKI-ER-021, K-SANKI-ER-001 | 三機工業Scope3カテゴリ11の「原単位の前年比（−19〜−28%、2023年度のみ−1%）」は絶対量の前年比。原単位の前年比は−20.6／−24.6／−14.9／−37.2／−26.0%（2021〜2025年度）で「滑らか」の根拠にならない（単調減少のみ成立、反例の核心は不変）（AUD-EQU-SANKI-02） | C-SANKI-EF-001, M-SANKI-EF-001, M-SANKI-EF-002, M-SANKI-EF-003, M-SANKI-EF-004, M-SANKI-EF-005 | SANKI-equipment-W7FIX |
| C-MEC-G-033 | 三菱地所の「設備全体の帳簿価額合計3,098,383百万円」は土地のみの値。主要な設備の帳簿価額合計は5,193,574百万円（AUD-GEN-MEC-04） | C-MEC-GF-001 | MEC-general-W7FIX |
| C-TOYOTA_TSUSHO-GR-006, K-TOYOTA_TSUSHO-GR-01 | 豊田通商の日本基準期「その他の包括利益（約3,343億円）」は少数株主分を含む包括利益合計から親会社帰属当期純利益を引いた値で範囲が不一致。自己資本増加の内訳（その他の包括利益累計額の増加266,016百万円等）は訂正記録による（AUD-GEN-TOYOTA_TSUSHO-01） | C-TOYOTA_TSUSHO-GF-001 | TOYOTA_TSUSHO-general-W7FIX |
| S-KANEMATSU-E-002 | 資料表題の「第117期」は誤記。EDINET S100531W は第121期（2015年3月期）有価証券報告書（数値の誤りはない）（AUD-EQU-KANEMATSU-04） | C-KANEMATSU-EF-005 | KANEMATSU-equipment-W7FIX |
| C-OBAYASHI-G-051 | 大林組の月次株価系列を「分割・配当調整後」としたのは誤り。系列は分割調整済み・配当調整なしの月末終値（AUD-GEN-OBAYASHI-02） | C-OBAYASHI-GF-007 | OBAYASHI-general-W7FIX |
| K-TAKENAKA-ER-001, V-TAKENAKA-ER-007 | 「元請の自社排出には施工活動量の項が支配的」の施工活動量は現場燃料投入（施工量×燃料原単位）を指す。施工量（延べ床面積）との相関はr=0.44と弱く、2023年は逆方向（反例の核心である活動量項の存在は不変） | C-TAKENAKA-EF-007 | TAKENAKA-equipment-W7FIX |
| C-TEPCO-ER-008, V-TEPCO-ER-002, V-TEPCO-ER-009 | 「2007〜2010年の沿革に同種の株式譲渡の記載がない」は誤り（2007年8月に通信系2社を全数譲渡、2015〜2024年にも4件）。資本面の論拠に使った V-TEPCO-ER-002・009 の判定は予測2に限定して読む（AUD-EQU-TEPCO-01） | C-TEPCO-EF-001, V-TEPCO-EF-001 | TEPCO-equipment-W7FIX |
| C-KANEMATSU-ER-010, V-KANEMATSU-ER-013 | FY2022→FY2023のScope2原単位低下を「電力事業者の排出係数の年次更新」に帰した推定は撤回。係数要因と構成要因は分離できない（AUD-EQU-KANEMATSU-01） | C-KANEMATSU-EF-001, V-KANEMATSU-EF-001 | KANEMATSU-equipment-W7FIX |
| K-KAJIMA-ER-001, V-KAJIMA-ER-006 | 「総合建設のScope1+2は施工の活動量が支配する」の根拠はScope1と現場燃料（構成要素どうし）の連動で、燃料と完成工事高・売上はFY2023〜FY2025で逆方向の年がある。欠ける項は現場燃料消費＝活動量×燃料原単位（AUD-EQU-KAJIMA-01） | C-KAJIMA-EF-002 | KAJIMA-equipment-W7FIX |
| C-SOJITZ-GR-013, M-SOJITZ-GR-020 | 執行役員の兼任者は8名ではなく9名（欧州総支配人兼双日欧州会社社長の漏れ）（AUD-GEN-SOJITZ-04） | C-SOJITZ-GF-005 | SOJITZ-general-W7FIX |
| V-SOJITZ-GR-006, K-SOJITZ-GR-01 | FY2020の「実態主導」判定は条件付き：持分法△101億円のうち92億円以上が一過性なら判定は逆転する。反例K-SOJITZ-GR-01は確定扱いしない（AUD-GEN-SOJITZ-01） | V-SOJITZ-GF-001 | SOJITZ-general-W7FIX |
| V-ALL-G-003 | 豊田通商のOCI約3,343億円は少数株主分を含む値（C-TOYOTA_TSUSHO-GF-001）。判定mixedは不変（統合監査 AUDIT-ALL-general-W7 の指摘） | V-ALL-GF-001 | ALL-general-W7FIX |
| V-ALL-G-004 | 「作成者外で7件中7件」は集合が違い、予測1の比は判別力が低く、予測2は交絡。mixed→inconclusive（標本内）（統合監査 AUDIT-ALL-general-W7 の指摘） | V-ALL-GF-002 | ALL-general-W7FIX |
| V-ALL-G-002 | 補足『回復時間を決めるのは比』は判別力のない比較による。判定contradictsは不変（統合監査 AUDIT-ALL-general-W7 の指摘） | V-ALL-GF-003 | ALL-general-W7FIX |
| V-ALL-G-006 | 不等式の向きが逆（持分法を全額一過性とすると一過性が実態を上回る）。mixed→inconclusive（統合監査 AUDIT-ALL-general-W7 の指摘） | V-ALL-GF-004 | ALL-general-W7FIX |
| V-ALL-G-010 | 三機FY2023・FY2024の欠落。受注残の厚い局面の売上/人は混在。判定mixedは不変（統合監査 AUDIT-ALL-general-W7 の指摘） | V-ALL-GF-005 | ALL-general-W7FIX |
| V-ALL-G-013 | 会社定義は揃っておらず値は暫定。contradicts→mixed（統合監査 AUDIT-ALL-general-W7 の指摘） | V-ALL-GF-006 | ALL-general-W7FIX |
| V-ALL-G-014 | 標本内の整合確認をsupportsとした。→inconclusive（統合監査 AUDIT-ALL-general-W7 の指摘） | V-ALL-GF-007 | ALL-general-W7FIX |
| V-ALL-G-015 | 標本内の整合確認をsupportsとした。双日FY2020の分類は条件付き。→inconclusive（統合監査 AUDIT-ALL-general-W7 の指摘） | V-ALL-GF-008 | ALL-general-W7FIX |
| V-ALL-G-005 | 双日FY2020を実態主導に数えた。判定mixedは不変（統合監査 AUDIT-ALL-general-W7 の指摘） | V-ALL-GF-009 | ALL-general-W7FIX |
| C-ALL-G-001 | 推論を観測事実として扱い、事例の集合と判別力を誤った（統合監査 AUDIT-ALL-general-W7 の指摘） | C-ALL-GF-001 | ALL-general-W7FIX |
| C-ALL-G-002 | 鹿島FY2022の要因を『未確認』（実際は総資産+18.5%の分母膨張）、大成の低下を『自発的』とした（分母膨張と自己株式取得の混在）（統合監査 AUDIT-ALL-general-W7 の指摘） | C-ALL-GF-002, C-ALL-GF-003 | ALL-general-W7FIX |
| C-ALL-G-003 | 『定義を揃えると』は誤り（会社定義は不揃いで値は暫定）（統合監査 AUDIT-ALL-general-W7 の指摘） | C-ALL-GF-004 | ALL-general-W7FIX |
| C-ALL-G-004 | 三機FY2023・FY2024を使わず『売上/人は上がらず』とした（FY2023 +14.9%、FY2024 +14.3%）（統合監査 AUDIT-ALL-general-W7 の指摘） | C-ALL-GF-005 | ALL-general-W7FIX |
| V-ALL-E-001 | H-XE-02の判定で利益率比の定義が揃っておらず、競合する機構（V-SHIMIZU-ER-008／V-TAISEI-ER-003）を検討していなかった。同一定義の比0.54とFisher zで再判定（統合監査 AUDIT-ALL-equipment-W7 の指摘） | V-ALL-EF-001 | ALL-equipment-W7FIX |
| V-ALL-E-002 | H-XE-03で現場燃料を活動量として扱っていた（現場燃料はScope1の構成要素であり、活動量ではない）。恒等式分解（RUN-ALL-EF-03）で、活動項の符号一致は5/9、寄与が最大となるのは4/9。竹中2025はCO2からGHGに再コード化（統合監査 AUDIT-ALL-equipment-W7 の指摘） | V-ALL-EF-002 | ALL-equipment-W7FIX |
| V-ALL-E-006 | H-XE-01で自社の適合数を18としていた（正しくは20/23）。感度方式は実質4通り。S6はn=2で比0.50（統合監査 AUDIT-ALL-equipment-W7 の指摘） | V-ALL-EF-003 | ALL-equipment-W7FIX |
| V-ALL-E-007 | H-XE-04で狭義定義のアンカー比を点推定として扱っていた（実際は下限）。資本比率に時点を付していなかった（統合監査 AUDIT-ALL-equipment-W7 の指摘） | V-ALL-EF-004 | ALL-equipment-W7FIX |
| V-ALL-E-008 | H-XE-05で便益の帰属を契約形態で分けていなかった（ケネス／鹿島ESではエネルギーを顧客が調達）（統合監査 AUDIT-ALL-equipment-W7 の指摘） | V-ALL-EF-005 | ALL-equipment-W7FIX |
| V-ALL-E-009 | H-VAL-E-007の期間分割相関の差を有意とみなしていた。Fisher zでは標本誤差と区別できない（p=0.229〜1.0、24比較）。期間ラベルも暦年に修正（統合監査 AUDIT-ALL-equipment-W7 の指摘） | V-ALL-EF-006 | ALL-equipment-W7FIX |
| C-ALL-E-006 | 役割行列のコード化に誤りがあった。EXEO・ITOCHU・KANEMATSU・MISI・JPOWER・TOYOTA_TSUSHO・TEPCOの17セルを再コード化し、規則比較の例外は0/1/0となった（RUN-ALL-EF-02）（統合監査 AUDIT-ALL-equipment-W7 の指摘） | C-ALL-EF-001 | ALL-equipment-W7FIX |
| V-KRV-E-009 | H-XE-03の再検証で現場燃料を活動量として扱った。排出の構成要素でない活動量（連結売上・単体建設事業売上）で再試験すると、4年とも原単位項が優勢である。反例K-TAKENAKA-ER-001は真の反例として残るが、欠けている項は活動量ではなく建設の現場燃料原単位（独立再検証 XFER-equipment-K2-W7K（W7K2）） | V-KRV2-E-002 | XFER-equipment-K2-W7K |
| V-KRV-E-012 | H-XE-03の再検証で現場燃料を活動量として扱った。FY2024の論拠（Scope1が現場燃料と同方向）は撤回。反例K-KAJIMA-ER-001が真の反例として成り立つのはFY2022に限られ、FY2023〜FY2025はScope1と活動量が逆方向（独立再検証 XFER-equipment-K2-W7K（W7K2）） | V-KRV2-E-003 | XFER-equipment-K2-W7K |
| V-TRG-E-016 | 前提「関係内容不変」は誤り（K-ITOCHU-ER-001：第99期以降、営業上の取引欄が『業務受託』から『－』に変化）。判定（H-TRG-E-04の棄却）は維持し、前提を置き換えた（独立再検証 XFER-equipment-K2-W7K（W7K2）） | V-KRV2-E-005 | XFER-equipment-K2-W7K |
| C-ALL-GF-005 | 三機FY2024の期首受注残/売上を「台帳になし」とした（正本RUN-SANKI-GR-01に0.79）。受注残の厚い年はFY2021〜FY2025の5年で、量と価格がともに上がったのは2年（統合再検証 AUDIT-ALL-general-R-W7 の指摘への修正 ALL-general-W7FIX2） | C-ALL-GF2-001 | ALL-general-W7FIX2 |
| V-ALL-GF-005 | 予測2の成立を「3局面中1つ」としたが、正しくは5年中2年（FY2023・FY2024）。判定mixedは不変（統合再検証 AUDIT-ALL-general-R-W7 の指摘への修正 ALL-general-W7FIX2） | V-ALL-GF2-001 | ALL-general-W7FIX2 |
| C-ALL-GF-007 | 三機の女性管理職比率M-SANKI-G-077を年度の規則で落としていた。女性管理職比率×本体人員シェアは−0.71（n=20）、HVC中央値2.9（2社）（統合再検証 AUDIT-ALL-general-R-W7 の指摘への修正 ALL-general-W7FIX2） | C-ALL-GF2-003 | ALL-general-W7FIX2 |
| C-ALL-GF-008 | 「支持指数の変化は最大約0.13」は出力で裏付けがない（最大約0.10）。訂正記録の二重計上を防ぐ規則をRUN-ALL-GF2-03に実装（統合再検証 AUDIT-ALL-general-R-W7 の指摘への修正 ALL-general-W7FIX2） | C-ALL-GF2-002 | ALL-general-W7FIX2 |
| C-ALL-GF-001 | 住友商事FY2005→FY2006局面を「分母膨張なし」とした。これはRUN-ALL-GF-02の入力に住友商事FY2005・FY2006の総資産がなかったための欠測で、欠測を「なし」として表示していた（最終独立監査 AUD-FIN-GEN-02）。訂正後は分母膨張の局面7件・回復3件。統括注記（AUD-GEN-ALL-RSF-01）：訂正記録の「翌FY2007の回復の約91%が総資産の縮小」の典拠は C-SUMITOMO_CORP-GR-010（推論）であり、C-SUMITOMO_CORP-GR-003・M-SUMITOMO_CORP-GR-035 には91%の記載はない。 | C-ALL-GF3-001 | FINAL-general-W7 (fixed by ALL-general-W7FIX3, RUN-ALL-GF3-01; confirmed by AUDIT-general-RSF-W7) |
