# 再検証記録｜KANEMATSU｜equipment

- 対象：reports/equipment/07_KANEMATSU.md（W7修正版、KANEMATSU-equipment-W7FIX）、model.md（ある場合）、fixlog.md・fixes.json、新規記録 C-KANEMATSU-EF-001〜005、M-KANEMATSU-EF-001〜007、V-KANEMATSU-EF-001〜003、R-KANEMATSU-EF-001〜004、RUN-KANEMATSU-EF-01
- 元の監査：audit/reviews/equipment_KANEMATSU.md（AUDIT-equipment-B2-W7、major 3／minor 4）
- 再検証タスク：AUDIT-equipment-R1-W7（独立再検証者、opus/xhigh 指定）・2026-12-06。報告・監査・修正のいずれも作成していない。報告と台帳は編集していない。
- 原典の再取得（2026-12-06）：kanematsu.co.jp ESGデータ（S-KANEMATSU-E2-002）をHTMLで再取得し、排出係数注記・Scope1/2表・Scope3カテゴリー2行と算定方法・電力使用量表・本社移転注記をテキスト抽出で確認。RUN-KANEMATSU-EF-01 を入力ファイル指定で再実行。

## 判定（verdict）
**pass_with_minor**

- major 3件・minor 4件はすべて解消している。排出係数注記・カテゴリー2系列・電力系列は原典と一致し、モデル実行も再現した。ただしW7で追加したWLC考察4に、資産内訳が非開示のカテゴリー2を「自社施設のWLC」に当てはめる記述があり、同じ節の限界と矛盾する。新規 minor（AUD-EQU-KANEMATSU-R-01）として登録した。結論4の3経路と数値は変わらない。

## 指摘ごとの再検証
| issue | fixer status | recheck result | evidence/location checked |
|---|---|---|---|
| AUD-EQU-KANEMATSU-01（major） | fixed | confirmed | kanematsu.co.jp ESGデータ（S-KANEMATSU-E2-002）を再取得：排出係数注記『①国内：環境省「電気事業者別排出係数一覧」（令和8年提出用）における調整後排出係数〈2023年度以前〉…②海外：IEA Emission Factors 2023…』、Scope2 19,725/18,814/17,788/18,530/18,151★、電力41,031/42,556/42,843/43,818/43,397MWhを確認。Scope2/電力0.481/0.442/0.415/0.423/0.418を再計算で確認。修正版§熱環境（257〜263行・281〜288行）が注記原文を引用し、原因推定を撤回して『係数要因と構成要因を分離できない・未確認』とし、回路A・M3差分（634行）・V-KANEMATSU-EF-001（inconclusive）が整合。RUN-KANEMATSU-EF-01を入力ファイル指定で再実行し出力と一致。 |
| AUD-EQU-KANEMATSU-02（major） | fixed | confirmed | §知見3（465行）・§結論4（636行）・事業価値考察（408行）が『約99%が非開示で設備効率由来は同定できない』『0.033%は想定値を分子にした分母の異なる参考比』に改まり、『ごく小さい』は残っていない（grep）。仮説表（492行）と再評価（511行、V-KANEMATSU-EF-002 inconclusive）で反証条件の検定不能を区別。RUN出力の1.02%/0.033%/99.0%を再現。 |
| AUD-EQU-KANEMATSU-03（major） | fixed | confirmed | ESGデータ再取得でScope3カテゴリー2（資本財）41,130/63,732/48,905/85,525/63,317★t、算定方法『兼松グループの固定資産購入額に排出原単位を乗じて算出』、本社移転注記（2022年11月、2023年3月期の当社電力671→734MWh）を確認。比1.39〜3.18倍・5年合計302,609t・CV0.251を再計算で確認。WLC節観測事実7（334〜339行）・考察4（355〜364行）・限界（372行）・結論4（637行）に追加され、接続範囲が3経路に修正。ただし考察4の『自社施設のWLCで見ると…運用より内包が大きい側』は新規 minor（AUD-EQU-KANEMATSU-R-01）として別記。 |
| AUD-EQU-KANEMATSU-04（minor） | fixed | confirmed | §出典（650行）が『第121期（2015年3月期）、W5の第117期は誤記』に訂正。C-KANEMATSU-EF-005・R-KANEMATSU-EF-004（表紙【事業年度】第121期）あり。台帳原記録の表題訂正は統括への回付としてblockersに記載（台帳不変で妥当）。 |
| AUD-EQU-KANEMATSU-05（minor） | fixed | confirmed | files/RUN-KANEMATSU-EF-01（input.csv・run.py・output.txt・README.md）があり、manifestでevidence/model_runs/RUN-KANEMATSU-EF-01へ出力。python3 -I run.py input.csv を再実行し output.txt と完全一致（1社当たり電力、Scope2分解、0.576t/㎥、1.02%/0.033%/99.0%、カテゴリー2比）。§熱環境と§出典（665行）が参照。 |
| AUD-EQU-KANEMATSU-06（minor） | fixed | confirmed | §責任主体（428行）が37.7歳・12.1年（2026年3月31日現在、861名）に更新され、前年度38.2歳・12.7年を並記。元監査の再取得値（S100YGCZ）と一致。R-KANEMATSU-EF-003あり。 |
| AUD-EQU-KANEMATSU-07（minor） | fixed | confirmed | §熱環境検証結果1（273行）が『n=5の記述統計、会社数の振れ幅は最小比約12%（95→106社＝11.6%、RUN出力と一致）、法人構成の交絡、言えるのは収益に非弾性まで』、知見2（460行）・構造モデル（581行）も『駆動要因とは言えない／記述上の対応』に限定。 |

## 変更箇所の抜き取り（新しい誤りの有無）
1. Scope2/電力 0.481/0.442/0.415/0.423/0.418 t/MWh（ESGデータから再計算、一致）
2. カテゴリー2 41,130/63,732/48,905/85,525/63,317★t、Scope1+2比1.39〜3.18倍、5年合計302,609t、CV 0.251（再計算、一致）
3. 本社移転（2022年11月、浜松町シーバンス→丸の内JPタワー）と当社電力671→734MWh（ESGデータ注記、一致）。考察4の「自社施設のWLCで見ると運用より内包が大きい」は根拠を超える（AUD-EQU-KANEMATSU-R-01）

## 新規指摘
- AUD-EQU-KANEMATSU-R-01（minor、owner KANEMATSU-equipment-W7FIX、open）：WLC考察4（356〜357行）は、グループの全固定資産の購入額按分値であるカテゴリー2を「自社施設」のWLC段階に当て、「自社施設のWLCで見ると運用より内包が大きい側にある」と事実として述べる。同じ節の限界（372行）とC-KANEMATSU-EF-002の限界（資産内訳非開示、自社施設分は取り出せない）と矛盾する。「グループの資本財（全資産種類）の年次計上値は運用炭素より大きい」の水準に限定すること。

## 共通の確認
- 必須見出し：config/report_sections.json の equipment_individual 14見出しと修正版の ## 見出しを機械照合し、欠落・改名・順序の乱れ・空節がないことを確認した。
- 未確認事項の扱い：修正で触れた箇所（原因・経緯・帰属が開示されない項目）は「未確認」「未検定」「推定」と明記され、metadata_only・索引検索のみを根拠とする内容を事実として述べている箇所は、抜き取りの範囲では見つからなかった。
- 新規資料：本再検証では資料を新規登録していない。修正タスクが登録した新規資料（access full/partial）はレビュー記録を持つ。
