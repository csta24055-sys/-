# 修正記録｜TAKENAKA｜equipment

修正タスク：TAKENAKA-equipment-W7FIX（opus/high）・2026-12-06。対象：reports/equipment/19_TAKENAKA.md（W5草稿）。監査記録：audit/reviews/equipment_TAKENAKA.md（AUDIT-equipment-B5-W7、needs_fix：major 1・minor 3）。W6Vから本報告に回付された反例は無い。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-EQU-TAKENAKA-01 | major | 知見3・結論3・構造モデル・K-TAKENAKA-ER-001で「自社排出の主因は施工活動量」と結論化。根拠r=0.97はScope1と軽油（Scope1の構成要素）の相関でほぼ定義的。延べ床面積との相関r=0.44、面積当たり排出の振れ、2023年の逆方向の動き（延床−9.2%、軽油+43.3%）を省いていた | §最新年度・現況（矛盾への対応6）、§知見と考察3（観測・不利な証拠・解釈・位置づけに分割）、§仮説・検証・反例（仮説表にH-ALL-E-03、V-ALL-E-002の追記、K-TAKENAKA-ER-001の読み方）、§構造モデル（A_t＝W_t×u_tに分解、関係式・層横断との差）、§結論3、model.md | C-TAKENAKA-ER-003・004、新規C-TAKENAKA-EF-007・M-TAKENAKA-EF-011（面積当たり軽油7.5〜17.0L/m2）、C-ALL-E-002、V-ALL-E-002、H-ALL-E-03。S-TAKENAKA-E-004（takenaka.co.jp）は本タスクではボット対策ページを返したため再取得せず（回避なし）、監査が原本で一致確認した台帳値を使用 | fixed |
| AUD-EQU-TAKENAKA-02 | minor | FY2018の空調語不在を「開示上の取捨選択」と読む推論を、metadata_onlyの年代別件数に依拠していた | §歴史的全期間（③、考察1）、§最新年度・現況（矛盾への対応4）：年次件数（2017年24・2018年33・2019年38件、2018年のZEB化・空調題目）に差し替え、「研究の中断ではない」は観測で支持、「開示上の取捨選択」は考察に格下げ | 新規S-TAKENAKA-EF-002（J-STAGE WebAPI、full）、R-TAKENAKA-EF-002、C-TAKENAKA-EF-006。年代別138・195・274・330件もW1B値と一致 | fixed |
| AUD-EQU-TAKENAKA-03 | minor | 最新年度の単体従業員・研究開発費・特命比率・大株主等がFY2024有報の値で、第88期有報の探索記録が無かった | §企業境界（大株主2025年末）、§歴史的全期間（設備投資・研究開発費比FY2025）、§最新年度・現況（第88期有報の値に更新しFY2024を併記）、§事業価値（特命・官公庁比率・開発事業資産・設備投資FY2025）、§責任主体（平均年齢・勤続FY2025）、§出典 | 新規S-TAKENAKA-EF-001（EDINET S100XU22、2026-03-26提出、p.2・8・27・28・32・36・68を読了）、R-TAKENAKA-EF-001、C-TAKENAKA-EF-001〜005、M-TAKENAKA-EF-001〜010。書類IDは集約サイトで発見のみ、内容はEDINET原本 | fixed |
| AUD-EQU-TAKENAKA-04 | minor | (a)官公庁比率に証拠ID・頁が無い、(b)研究開発費の売上高比が0.48〜0.76%と0.45〜0.80%で不一致、(c)知見2「可能性が高い」がV-TAKENAKA-ER-004（inconclusive）より強い。結論4の「観測された」もやや強い | (a)§事業価値：C-TAKENAKA-E-036（第87期p.29-30）とC-TAKENAKA-EF-003（第88期p.28）を付記し算出式を明示。(b)観測値0.48〜0.76%に統一（丸めた帯0.45〜0.80%は歴史節で一度だけ注記）、§知見4・構造モデル・model.md。(c)§知見2の補足をinconclusiveに合わせて弱め、§結論4を「整合する」とし検証V-VAL-E-037を付記 | C-TAKENAKA-E-036、C-TAKENAKA-EF-003、C-TAKENAKA-ER-011、C-TAKENAKA-EF-002、V-TAKENAKA-ER-004、V-VAL-E-037 | fixed |
| （W6V反映） | — | H-TAKENAKA-ER-01・02を「未検証」と記載 | §仮説表・未検証の項・§結論1・4、model.md：V-VAL-E-036・037（inconclusive、判定窓2027-04-30）を引用 | shared/models/equipment_w6_validation.md | fixed |
| （記録訂正） | — | M-TAKENAKA-E-014の訂正（shared/record_corrections.md） | 本文は既にC-TAKENAKA-ER-001・002を併記しており変更不要。自動生成の出典ブロックは統括が再生成 | C-TAKENAKA-ER-001、C-TAKENAKA-ER-002 | no change needed |

統括への依頼：K-TAKENAKA-ER-001のdescriptionとV-TAKENAKA-ER-007のresultにある「元請の自社排出には施工活動量の項が支配的」に、「施工活動量＝現場燃料投入（施工量×燃料原単位）。施工量（延べ床面積）との相関はr=0.44と弱く、2023年は逆方向（C-TAKENAKA-EF-007）」の注記を付けること。
