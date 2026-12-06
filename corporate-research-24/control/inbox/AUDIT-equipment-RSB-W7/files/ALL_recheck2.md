# 再検証記録（後継版確認の修正）｜ALL｜equipment

- 再検証タスク：AUDIT-equipment-RSB-W7（opus/xhigh）、2026-12-06。本タスクは統合報告・後継版確認・修正のいずれにも関与していない。新しい資料の取得・登録、計算の新規実行はしていない（竹中の営業利益率だけ台帳の値から検算した）。
- 対象：修正版 control/inbox/ALL-equipment-W7FIX2/files/report.md（→ reports/equipment/25_ALL.md）、修正記録 fixlog.md・fixes.json。修正者の新規の記録jsonlはない（manifest の blockers に「no new records」と明記、inbox にも jsonl なし）。比較対象：現行の reports/equipment/25_ALL.md（AUTO-SOURCES ブロックを除く402行と差分を取った。差分は21か所）。
- 後継版確認：指示にある audit/findings/equipment_ALL_successor.md は存在しない。修正版と修正記録が参照する shared/models/equipment_successor_check.md（層全体の後継版確認）を照合した。
- 照合した記録：evidence/claims.jsonl（C-TAKENAKA-E-037、C-MJD-EF-001・002、C-KEPCO-ER-010・011、C-KAJIMA-EF-003、C-TEPCO-E-024、C-KRV2-E-001・003）、evidence/validations.jsonl（V-MJD-EF-001 mixed、V-RED-E-008 contradicts、V-OBAYASHI-EF-001 supports、V-ALL-EF-006 mixed、V-KRV2-E-001 inconclusive、V-KRV2-E-002・003 contradicts、V-KRV2-E-004 inconclusive、V-KRV2-E-005 contradicts、V-CHUBU-ER-008 mixed）、evidence/hypotheses.jsonl（H-ALL-* は17件すべて registered。hypothesis_id が H-ALL-* の V記録は V-OBAYASHI-EF-001〔H-ALL-E-06〕と V-KRV2-E-004〔H-ALL-EF-03〕の2件だけ。H-VAL-E-001、H-ALL-EF-03）、shared/counterexamples.jsonl（K-ALL-E-001 の status_history）、evidence/model_runs/RUN-ALL-EF-04（output.txt・output.json）、audit/issues.csv（AUD-EQU-MJD-01：resolved・再検査 confirmed）。

| issue | fixer status | recheck result | evidence checked |
|---|---|---|---|
| AUD-ALL-EQU-10（minor） | fixed | confirmed | l.58：竹中はFY2022→2024の+1.57ポイントでパネルに入る（RUN-ALL-EF-04 の 2022->2024 TAKENAKA 1.57 と一致）。FY2025はパネル定義の連結経常利益率が台帳に無いと限定し、台帳にある連結営業利益929億円（+75.0%）・売上16,147億円（+0.9%）を C-TAKENAKA-E-037（S-TAKENAKA-E-003 p.1-2）どおり併記。営業利益率約5.8%は 929/16,147＝5.75% で一致（前年は約3.3%と逆算でき「上がった」も成立）。定義が違うため比0.32・0.54の比較外と明記。l.369 の限界も「連結経常利益率は台帳に無い（営業利益はC-TAKENAKA-E-037）」に改まった。旧文「利益率は設備層の台帳に無い」は残っていない（grep）。l.256 の中核部分（定義の混合による0.32、同一定義0.54・清水込み0.56、帯の事後設定、局面の重複）は RUN-ALL-EF-04 と一致したまま |
| AUD-ALL-EQU-R-01（minor） | fixed | confirmed | 棄却仮説表 H-RED-E-05 行（l.296）：V-RED-E-008 の29.1%→23.3%低下は端点依存、年次系列は非単調（有報分母21.4〜31.3%、売掛金ベース24.6〜53.9%）、残る根拠は水準だけ（V-MJD-EF-001）、「低下」を根拠とした棄却の妥当性は再確認が必要、と注記。C-MJD-EF-001・002 の数値と「端点の選び方に依存」、V-MJD-EF-001 の「H-RED-E-05の棄却理由のうち低下の部分は支持を失い、水準だけになる」と一致。照合表（l.33）に AUD-EQU-MJD-01 の行を追加。棄却の当否は判定せず統括への申し送りにとどめた |
| AUD-ALL-EQU-R-02（minor） | fixed | confirmed | (a) 見出し l.268 を「予測の検定はまだ行われていない」に改め、H-ALL-E-06 の項（l.274）に V-OBAYASHI-EF-001（自社への当てはめ、弱い支持、顧客建物・複数年は未確認、予測窓は未到来）を記載。l.277 で W7FIX仮説の検証記録は V-KRV2-E-004（未決）だけと記載し、台帳の V記録2件と一致。(b) K-ALL-E-001（l.284）の状態履歴 open→returned→revalidated（W7FIX、V-ALL-EF-006）→returned（統括、AUD-ALL-EQU-R-02）→revalidated（XFER-equipment-K2-W7K、V-KRV2-E-001）は status_history と完全一致。V-ALL-EF-006 が発見元系列で独立でないこと、現在の revalidated の根拠が独立再検証 V-KRV2-E-001（inconclusive、真の反例ではない、並べ替え p=0.14〜0.27）であることも一致。l.372 の限界も同旨 |
| AUD-ALL-EQU-R-03（minor） | fixed | confirmed | M5′(a)（l.205）・価値連鎖（l.238）：定額料金は鹿島ESだけ（C-KAJIMA-EF-003、成果連動条項は未確認と併記）、Kenes は「15年のサービス料」だけで料金形態は未確認（C-KEPCO-ER-011、推論と注記）。旧文の「長期の定額料金」「故障の費用リスク」の一般化は削除。結論2（l.383）：観測は顧客調達型2例で便益が顧客に帰属することまで、契約形態による分岐は未検証の H-ALL-EF-05（registered、V記録なし）、類型(b)は未検定と表現。JFS の効果保証型ESCO（C-TEPCO-E-024、契約条件は未確認）は後継版確認の TEPCO H-XE-05 行どおり判定せず併記 |

## 差分の抜き取り確認（3件以上）
1. l.58（竹中FY2025）：上表のとおり C-TAKENAKA-E-037 の値・所在、RUN-ALL-EF-04 の+1.57、営業利益率5.75%の検算がすべて一致。新たな誤りなし。
2. l.201（M1′、反例候補の追記）：「後継版確認も、関西電力本体と住友商事本体をV-ALL-EF-003の符号での反例候補として挙げる」→ shared/models/equipment_successor_check.md の KEPCO・SUMITOMO_CORP の H-XE-01 行と一致。「中部電力では研究所が評価・実証を担い、設計・施工・運転はグループ会社が担う（V-CHUBU-ER-008、混合）」→ V-CHUBU-ER-008 の result（ミライズ・シーエナジー・トーエネックが実務、研究成果は提出会社名義、判定単位で結論が変わる）と一致。「H-VAL-E-001は顧客設備の提案を役割に含める」→ H-VAL-E-001 の statement と一致。いずれも「判定しない」とされ、確立事実として述べていない。新たな誤りなし。
3. l.278（H-ALL-EF-03）：V-KRV2-E-004 の「連結売上を代理にすると33〜50%で閾値3割に届く、もう一方の代理では17〜33%」「代理と閾値を検定前に固定」「v3は反例を見て作られたので在標本の一致は支持にならない」と一致。「大林組は施工高の逆算値または連結売上」も H-ALL-EF-03 の本文と一致。新たな誤りなし。
4. l.257（V-ALL-E-002 の段落、W7K2の反映）：竹中・鹿島が独立再検証で真の反例とされ、竹中で欠ける項は燃料原単位、鹿島はFY2022に限られる、は V-KRV2-E-002・003 と一致。ただし「排出の構成要素でない活動量（連結売上・建設事業売上）で分けると、5%超の4件すべてで原単位項が支配した」は、連結売上では4件すべてで正しいが、単体の建設事業売上では記録（V-KRV2-E-002②、C-KRV2-E-003）が示すのは2021・2024・2025年の3件だけで、2023年は示されていない。台帳より強い記述のため AUD-EQU-ALL-RSB-01（minor）として登録した。結論には影響しない。
5. l.295（H-TRG-E-04 行）：V-KRV2-E-005 の「関係内容は変わったが変化の向きが命題と合わない、棄却は維持、V-TRG-E-016 の前提を置き換え」と一致。

## その他の確認
- 必須見出し（config/report_sections.json sections.equipment_ALL の9個）は順序どおり存在し、本文はいずれも空でない。見出しの削除・改名はない。
- 登録のみで未検証の仮説（H-ALL-E-01〜07、H-ALL-EF-03〜05・08）は、いずれも「仮説」「未検証」「予測の検定はまだ」と併記されている。結論2で問題になっていた H-ALL-EF-05 も仮説として表現されている。確立事実として述べている箇所はない。
- 自動出典ブロック（AUTO-SOURCES）は統括の再生成のため削除されている（fixlog に明記）。
- 観察（指摘にはしない）：出典節 l.393「仮説H-ALL-E-01〜H-ALL-E-07（登録、未検証）」は、H-ALL-E-06 に V-OBAYASHI-EF-001（弱い支持）がある現在の状態とは表現がずれる。ただし W7 時点の新規記録の説明として読め、本文の該当節（l.268・l.274）は訂正済みである。

## 判定
pass_with_minor（4件すべて confirmed。新規 minor 1件：AUD-EQU-ALL-RSB-01）
