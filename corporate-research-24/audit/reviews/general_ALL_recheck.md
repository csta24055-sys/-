# 再検証記録｜ALL｜general

- 再検証タスク：AUDIT-ALL-general-R-W7（opus/xhigh）、2026-12-06。報告書・監査・修正のいずれの作成にも関わっていない。
- 対象：control/inbox/ALL-general-W7FIX/files/report.md（W7修正版。正本 reports/general/25_ALL.md にマージ済みで、末尾の出典表以外は同一）、fixlog.md、fixes.json、claims/metrics/validations.jsonl、model_runs/RUN-ALL-GF-01〜03。原監査：audit/reviews/general_ALL.md（AUDIT-ALL-general-W7）。対象の指摘：owner=ALL-general-W7 の16件（major 6、minor 10）。
- ID の解決：修正版が引用する ID 250件（RUN 7本を含む）を、evidence/*.jsonl・shared/*.jsonl・fixer の受信箱で照合し、すべて解決した（未解決0）。fixer の記録（C-ALL-GF-001〜010、M-ALL-GF-001、V-ALL-GF-001〜009）は正本にマージ済みで、shared/record_corrections.md に13件の訂正の対応が登録されている。
- 必須見出し：config/report_sections.json の general_ALL の9節（研究範囲と方法〜出典・独立監査）がすべてあり、本文は空でない。
- モデルランの再実行：RUN-ALL-GF-01・02・03 をスクラッチに複製して run.py を再実行した。output.txt、matrix_latest.csv、cluster_summary.csv、linkage.csv、sensitivity.csv はすべてバイト一致した。extract.py による入力の再生成は、RUN-ALL-GF-01・02 で全ファイルが一致した。RUN-ALL-GF-03 は、スナップショットの後に正本へマージされた記録の分だけ差がある（AUD-ALL-GEN-R-03）。
- 原典の再取得：EDINET S100YGGI（鹿島 第129期）p.2、S100YFXZ（関電 第102期）p.2、S100YH3A（三機 第102期）p.2・p.19、大成 DATABOOK（S-TAISEI-G-001）。いずれも既存の登録資料で、新規の資料登録はない。
- 仮説の独立性：V-ALL-GF-001〜009 の対象は H-XG-04、H-KEPCO-GR-02、H-TRG-G-03、H-HVC-G-002、H-XG-03、H-VAL-G-01、H-VAL-G-03 である。作成元は W2・W4・W5・W6V で、fixer にも旧版の作成者（ALL-general-W7）にも当たらない。H-ALL-G-01〜06 への検証記録はなく、fixer は自らの仮説を検証していない。
- 未検証・未確認の扱い：H-ALL-G-01〜06 の内容は【仮説】と見通しの節にだけ現れ、結論3〜5は「登録のみ・未検証」と明記している。metadata_only の S-HVC-G-016 は未確認と書かれている。not_retrieved の S-EXEO-G2-009・010 は根拠に使われていない。

| issue | fixer status | recheck result | evidence/location checked |
|---|---|---|---|
| AUD-ALL-GEN-01（major） | fixed | confirmed | 結論3・共通構造3・統合モデル（資本）は「記述統計。回復の規則は未確立」に改められ、H-ALL-G-01 は【仮説】として扱われている。C-ALL-GF-001 は kind=inference。RUN-ALL-GF-02 を再実行して一致を確認した（低下局面16件、資本事象のない回復7件の比0.55〜1.95、帰無 f=0.71〜0.93・f^7=0.09〜0.58、分母膨張6件、未回復6件。未回復には東電2局面とエクシオを含む）。事例の使用歴と、旧版の「作成者外7件中7件」の誤りが明記されている。S100YGGI p.2（総資産 +18.5%・+10.2%、純資産 +11.3%・+4.4%）と大成 DATABOOK（FY2023 41.1→36.0%、総資産 +28.1%）は原本で一致した。関連する新規指摘：R-04、R-06。 |
| AUD-ALL-GEN-02（major） | fixed | confirmed | 再実行で出力が一致し、extract.py による再生成でも入力が一致した。監査が挙げた取りこぼし（丸紅・豊田通商・住友のROE、住友の給与と人員、三菱地所の女性管理職比率と本体人員シェア、関電ROE M-ALL-GF-001）が入った。M-ALL-GF-001 は S100YFXZ p.2 の第102期 11.7% と一致した。旧値は「旧年度」として比較から除かれている。中央値を手計算で再現した（TRG ROE 12.9、GCN 本体人員シェア 0.51、PWR ROE 7.7）。給与×1人当たり売上の +0.75 は撤回された。正本を FY2023 以降で再走査すると、取りこぼしが1セル残る：三機の女性管理職比率 M-SANKI-G-077 の2.3%（2026年4月の実績、S100YH3A p.19）。これを R-02 とした。 |
| AUD-ALL-GEN-03（major） | fixed | confirmed | 東電 FY2025 の数値が最新年度に入った：経常417,326百万円（M-TEPCO-G-028）、純損失△454,263百万円（-G-042）、災害特別損失9,138億円（C-TEPCO-G-017）、比率25.1→21.8%（M-PWR-G-037/038）。電力の「一過性主導ではない」は経常段階に限定された（C-ALL-GF-006、限界節）。東電の2局面とエクシオが低下局面の表に載った。RUN-ALL-GF-02 [T] で値を確認した。 |
| AUD-ALL-GEN-04（major） | fixed | confirmed | 結論4は「会社定義では差が現時点で観測されないが、定義は不揃いで値は暫定（H-ALL-G-02 は未検証）」に改められた。算入範囲の差と暫定性も明記されている（高砂は経過75%、三機は初年度、兼松は期間外の取得を総額で加算。C-KANEMATSU-GF-003）。C-ALL-GF-004 と V-ALL-GF-006（contradicts→mixed）を解決した。考察4は「6件中3件」に訂正された。ただし検証の要点3に、兼松を定義由来とする旧文が残る（R-05）。 |
| AUD-ALL-GEN-05（major） | fixed | confirmed | V-ALL-GF-004 は不等式を正しく記している（一過性△212億円が実態△202億円を上回る）。判定は inconclusive で、C-SOJITZ-GF-004 を根拠にする。V-ALL-GF-008（inconclusive）と V-ALL-GF-009（双日を条件付き1件）も解決した。本文の固有構造（商社）、還元反例の表、検証の要点2は、双日 FY2020 を条件付きの例として扱っている。 |
| AUD-ALL-GEN-06（major） | fixed | confirmed | leader_origin_coding.csv で yes は3社（豊田通商 C-TOYOTA_TSUSHO-G-026、関電工 C-KANDENKO-G-037・C-EIC-G-009、エクシオ C-EXEO-G2-017〈FY2020時点〉）、unconfirmed は4社（東電・MISI・東武不動産・MJD）であることを確認した。C-TEPCO-G-033 の会長は三菱ケミカルHD元社長である。社長基準に統一し、伊藤忠と MISI は NA とした（C-ITOCHU-G2-024 は社長COOの出身部門を示さない）。符号化した19社（L1 11、L2 6、L3 2）を数え直し、一致した。 |
| AUD-ALL-GEN-07（minor） | fixed | confirmed | 本文は C-TOYOTA_TSUSHO-GF-001 の値（約3,653億円のうち親会社帰属OCI 約2,672億円）を訂正記録と併記している。267,182/365,336＝73.1% を再計算した。V-ALL-GF-001 は正本にあり、record_corrections.md にも登録済み。 |
| AUD-ALL-GEN-08（minor） | fixed | confirmed | 関電 FY2024 の外部資本378,883百万円と、うち約2.8〜4.0pt が最新年度・歴史・表・マトリクス注記・経路に入った。[P3]（1.63倍・3.47倍）を再実行で確認した。S100YFXZ p.2 の比率19.2/20.4/25.2/31.8/35.1% は原本で一致した。 |
| AUD-ALL-GEN-09（minor） | fixed | confirmed | RUN-ALL-GF-03 の再実行で出力が一致した。W0 の重みの集中（432件中418件が5〜8）、W1〜W3 と I1 の感度、MC1 の二次サイト依存、MC7 の「混合」が明記され、結論6の「唯一」は撤回された。ただし「最大約0.13」はランで裏付けがない（実際は最大0.10）。これを R-03 とした。 |
| AUD-ALL-GEN-10（minor） | fixed | confirmed | linkage.csv と output §5 で確認した：66対、Bonferroni を通るのは給与×最大下落率（残差a、p=0.0003）だけ、FDR q<0.10 の対の列挙、単社クラスタを除いた感度(b)の併記。 |
| AUD-ALL-GEN-11（minor） | partial | confirmed | 24件・13報告の一覧と change_reason の要約が加わった。個別報告を再走査して、同じ24件・13報告を得た。統括への stale 依頼は manifest の blockers にある。依存の評価は W7S に委ねられ、本稿は結果を主張していない（shared/models/general_successor_check.md は未作成で、W7S の完了待ち）。 |
| AUD-ALL-GEN-12（minor） | fixed | confirmed | V-ALL-GF-007・008 はいずれも inconclusive、is_out_of_sample=false で、「検証件数に数えない」と記されている。正本と record_corrections.md に登録済み。本文の規則にも、標本内の確認を検証件数に数えないと明記されている。 |
| AUD-ALL-GEN-13（minor） | fixed | confirmed | 鹿島 FY2021 局面の要因は分母膨張（S100YGGI p.2 で一致）と記され、「未確認」は撤回された。見通し1は、自己株式取得による遅れを支持に数えない設計に改められた。大成の低下は年次の内訳に置き換えられた（DATABOOK で一致）。ただし見通し1の判定規則が、新規の反例節・V-ALL-GF-002 と食い違う（R-04）。 |
| AUD-ALL-GEN-14（minor） | fixed | confirmed | 「約2割」に改められ、残差は経営判断と同一視できないこと、n=75 の記述統計であることが明記された。C-GCN-G-006 を解決した。 |
| AUD-ALL-GEN-15（minor） | fixed | confirmed | 三機の売上/人（74.1→72.7→83.5→95.4→94.1）と経常利益率（5.08→3.27→5.75→9.11→11.50%）を [C] の再実行で確認し、S100YH3A p.2 からの再計算でも一致した。旧記述は撤回され、受注残の厚い局面の定義も明記された。ただし FY2024 の期首受注残/売上は正本の RUN-SANKI-GR-01 に0.79 があり、「台帳になし」は誤りである（R-01）。 |
| AUD-ALL-GEN-16（minor） | fixed | confirmed | 3本のランすべてに extract.py と README がある。RUN-ALL-GF-01・02 は正本から入力を再生成し、バイト一致した。RUN-ALL-GF-03 の差は、スナップショット後の正本の変化による。 |

## 修正で新たな誤りが入っていないかの点検（変更箇所）
1. 関電 ROE 11.7%（M-ALL-GF-001）：S100YFXZ p.2 の連結の自己資本利益率（第98〜102期 5.1/1.0/21.8/15.7/11.7）と一致した。誤りなし。
2. 鹿島「FY2022 は総資産 +18.5%、純資産 +11.3%」「FY2024 は総資産 +10.2%、純資産 +4.4%」：S100YGGI p.2（2,337,741→2,769,718、953,566→1,061,145、3,135,149→3,454,592、1,223,655→1,277,988）と一致した。誤りなし。
3. 三機「FY2023 83.5、FY2024 95.4 百万円、経常利益率 5.75→9.11%」：S100YH3A p.2（売上221,920・253,136、経常12,750・23,071、連結従業員2,659・2,653）と一致した。ただし、受注残比の FY2024 を「台帳になし」とした点が誤り（R-01）。
4. 大成の年次の内訳：DATABOOK と一致した。ただし表の「自己株式取得（FY2022・FY2024）」は、FY2023（200億円）と FY2025（780億円）の取得を落としている（R-06）。
5. 感度分析の「支持指数の変化は最大約0.13」：sensitivity.csv では最大0.101 で、裏付けがない（R-03）。

## 新規の指摘（すべて minor、owner ALL-general-W7FIX）
- **AUD-ALL-GEN-R-01**：三機 FY2024 の期首受注残/売上を「台帳になし」としたが、正本 RUN-SANKI-GR-01 に0.79 がある。受注残の厚い年のうち量と価格がともに上がった年は、1年ではなく2年になる（FY2023・FY2024）。FY2021（0.73）の扱いも未記載。
- **AUD-ALL-GEN-R-02**：マトリクスの三機・女性管理職比率「台帳になし」は誤り。M-SANKI-G-077（2026年4月の実績2.3%）が年度フィルタ（y>=2026 を除外）で落ちた。HVC の中央値は2.9（2社）になる。
- **AUD-ALL-GEN-R-03**：「支持指数の変化は最大約0.13」は、ランの出力では最大0.10。また、マージ後に README の手順で再生成すると、訂正記録と原記録を二重に数える。
- **AUD-ALL-GEN-R-04**：見通し1の条件付きの判定規則が、新規の反例節・V-ALL-GF-002・fixlog の「支持・反例のどちらにも数えない」と食い違う。
- **AUD-ALL-GEN-R-05**：検証の要点3は兼松（K-KANEMATSU-GR-002）を定義由来に数えるが、考察4・結論4の「6件中3件」には兼松がなく、新菱がある。
- **AUD-ALL-GEN-R-06**：大成の自己株式取得を「FY2022・FY2024」と要約したが、局面内には毎期の取得がある（FY2023 200億円、FY2025 780億円、局面内の計約2,300億円）。

## 備考（統括向け。指摘にはしない）
- C-XG-015（「電力は一過性主導ではない」）は正本に元の文言のまま残る。本稿は C-ALL-GF-006 で範囲を限定したが、shared/record_corrections.md には参照の対応がない。
- S-EXEO-G2-009・010 は、正本では not_retrieved になっている。本稿の「第三者経由で読んだもので、単独の根拠にしていない」という書き方は、この状態と合わない（根拠には使われていない）。
- AUD-ALL-GEN-11 の依存評価（W7S、shared/models/general_successor_check.md）は未作成で、完了を追跡する必要がある。

## 判定
**pass_with_minor**。major 6件と minor 10件は、いずれも報告書の範囲で解消を確認した（16件すべて confirmed。AUD-ALL-GEN-11 の依存評価だけが W7S に残る）。修正で入った、または修正後も残った小さな誤りを、新規の minor 6件として起票した。いずれも結論の向きを変えない。
