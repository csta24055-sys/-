# 修正記録｜TAKASAGO｜equipment

- 対象：reports/equipment/20_TAKASAGO.md（W5草稿）／companies/TAKASAGO/equipment/models/README.md
- 監査：audit/reviews/equipment_TAKASAGO.md（AUDIT-equipment-B5-W7、needs_fix：critical 0／major 1／minor 3）
- 修正：TAKASAGO-equipment-W7FIX（2026-12-06）。EDINET S100YDOU（第146期有報）を再取得し、p.4 沿革と p.20 気候関連の指標を pdftotext -layout で再読した（R-TAKASAGO-EF-001）。
- 本報告に回付された反例（W6V）：なし。W6Vの判定：H-TAKASAGO-ER-01 は inconclusive（V-VAL-E-051）→本文の仮説表・改訂版の節・結論・モデルに反映。record_corrections.md のうち本文が引用する C-HVC-E-023 は、既に訂正記録 C-TAKASAGO-ER-007 を併記済み（W6Vも対応不要と判定）。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-EQU-TAKASAGO-01 | major | Scope3原単位を「連結売上1億円あたり約12.7t」と記載。単位が100倍誤り（正しくは百万円あたり約12.7t＝1億円あたり約1,274t）。正本 C-HVC-E-015 の文言の誤りに由来し、モデルにも同じ誤り | 「WLC・LCA・LCC」観測事実の原単位を訂正し誤りの由来を明記。「構造モデル・適用限界」の E3 に正しい原単位を追記。model.md の変数表と§4「排出」を訂正 | C-TAKASAGO-EF-001、M-TAKASAGO-EF-001、R-TAKASAGO-EF-001。S-TAKASAGO-E-001 p.20（単位：千t-CO₂e、Scope3 5,402.5）・p.2（連結売上高423,923百万円）。5,402,500÷423,923＝12.74t/百万円。C-HVC-E-015 の訂正（C-TAKASAGO-EF-001 で読み替え）を record_corrections.md への追加として統括に提案 | fixed |
| AUD-EQU-TAKASAGO-02 | minor | 「総合層の資料と報告は読んでいない」と書きつつ、総合層が登録したダイダン決算短信 S-HVC-G-014 を引用 | 「企業境界と研究方法」：資料範囲の行に登録元（XFER-general-HVC-W2）と独立再読を明記。手順の記述を「総合層の報告・考察・仮説は読んでいない。S-HVC-G-014 のみ数値源として用い、原本を再読」に改めた | S-HVC-G-014、R-TAKASAGO-ER-007 | fixed |
| AUD-EQU-TAKASAGO-03 | minor | (a) 単体受注減→連結上期の売上構成を因果と断定、完工時期の代替説明なし (b) 売上総利益率と完成工事総利益率の定義混在を本文で区別せず (c) 知見5「性能の知見は運転・保守の側に現れる」の過度の一般化 | (a)「最新年度・現況」考察を時期の整合にとどめ、基準差と大型半導体案件の完工時期の代替説明を併記。「構造モデル・適用限界」の関係・遅れの記述と model.md §4 を「仮説的経路・未検定の仮置き値」に限定 (b)「最新年度・現況」観測事実、「事業価値」考察：採算の分解、知見2、結論、限界に定義の違いを明記 (c) 知見5の見出しと本文を「運転段階の検証・LCCの知見が保守子会社名義にも現れる」に限定し、本体211件を併記。WLC考察のLCC記述も限定。model.md の H-XE-01 行に同じ限定 | C-TAKASAGO-E-018、C-TAKASAGO-ER-002、C-TAKASAGO-ER-003、C-TAKASAGO-ER-005（限界）、C-HVC-E-004、C-TAKASAGO-E-017、C-TAKASAGO-ER-010 | fixed |
| AUD-EQU-TAKASAGO-04 | minor | 「日本ピーマックは1972年からグループにある（法人同定記録）」に証拠IDなし | 「歴史的全期間」第Ⅰ期：1972年4月に当社が設立（現・連結子会社）と書き、同年の日本開発興産・日本エスエフの設立も沿革どおり付記。監査記録が挙げた「1972年9月 日本エスエフ」は別会社で、日本ピーマックの設立は1972年4月であることを原本で確認 | C-TAKASAGO-EF-002、R-TAKASAGO-EF-001。S-TAKASAGO-E-001 p.4 沿革 | fixed |

## その他の更新
- 2行目の状態表記をW7修正版に更新。自動生成の出典ブロックを削除（統括が再生成）。
- 「出典・証拠ID・独立監査」：独立監査の結果と対応を記載し、W7で追加した記録を列挙。
- 「本タスク」はW5作成タスクを指す旨を研究方法に明記。
- 仮説の改版は登録していない（代替説明は H-TAKASAGO-ER-01 の個社成分(b)の内訳に含まれ、命題・予測・反証条件は不変）。
