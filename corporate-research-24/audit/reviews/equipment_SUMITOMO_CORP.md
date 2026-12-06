# 独立監査記録｜SUMITOMO_CORP｜equipment

- 対象：reports/equipment/09_SUMITOMO_CORP.md（状態：W5草稿、作成 SUMITOMO_CORP-equipment-W5）
- 監査タスク：AUDIT-equipment-B1-W7（独立監査、報告書作成者・台帳記録者とは別担当）
- 監査日：2026-12-06
- 契約参照：CLAUDE.md、RUNBOOK.md §8、docs/01_evidence.md、docs/05_report_contract.md、config/report_sections.json、docs/03_equipment_lens.md

## 判定（verdict）

**needs_fix**

主要な数値・決定的主張11件を原典の所在まで解決し、うち9件を原典（第158期有報のEDINET PDF、ESGデータ2頁、クラウドWatch記事）で再確認した。数値はすべて一致した。ただし、2025年度のデータセンター電力の再分類について、原典は「利用者がエネルギー管理権原を有する機器（ハウジング／コロケーション）」の電力と書くだけなのに、報告書はこれを「冷却・空調電力」「建物設備の電力」と解釈し、H-XE-03とH-TRG-E-11の支持判定と結論に使っている（major、AUD-EQU-SUMITOMO_CORP-01）。そのほか軽微な指摘3件。

## 確認した主張（checked statements）

| # | 主張（報告書） | 引用ID | 解決した原典と所在 | 原典再確認 | 結果 |
|---|---|---|---|---|---|
| 1 | 連結82,488人（臨時22,032人外数）、都市総合開発4,924人、単体4,938人（43.3歳）、単体の都市総合開発593人 | M-SUMITOMO_CORP-E2-020〜024 | S-SUMITOMO_CORP-E2-001（S100YARD）p.177 従業員の状況 | yes | 一致 |
| 2 | FY2025の研究開発活動「特記事項はありません」 | C-SUMITOMO_CORP-E2-001 | S-SUMITOMO_CORP-E2-001 p.92 6【研究開発活動】 | yes | 一致 |
| 3 | 主要設備：神田スクエア49,736、竹橋ビル39,881、学士会館開発事業61,756、淀屋橋ゲートタワー20,697百万円、本社賃借50,028㎡・2,952人 | C-SUMITOMO_CORP-E2-022、M-SUMITOMO_CORP-E2-026/027 | S-SUMITOMO_CORP-E2-001 p.93 主要な設備の状況 | yes | 一致 |
| 4 | 政策保有に東テク946,500株（2,308→3,445百万円、都市総合開発グループの空調設備等の取引）、ダイキン工業は不掲載 | C-SUMITOMO_CORP-E2-003、M-SUMITOMO_CORP-E2-025 | S-SUMITOMO_CORP-E2-001 p.172 特定投資株式 | yes（全文検索で「ダイキン」0件） | 一致 |
| 5 | 2025年度Scope1・2 7,284千t（Scope1 6,799、Scope2 485）、発電6,626・発電以外659千t、エネルギー90,478千GJ、電力1,297,936MWh、再エネ160,221MWh | C-SUMITOMO_CORP-E2-021、M-SUMITOMO_CORP-E2-015〜019、M-SUMITOMO_CORP-ER-011 | S-SUMITOMO_CORP-E2-004（sumitomocorp.disclosure.site/ja/themes/18）GHG表・エネルギー表・注記 | yes | 一致 |
| 6 | Scope1・2系列 2,293／2,081／5,102／7,157／7,284、Scope2 672／553／572／490／485、前年度比 −9.2%／+145.2%／+40.3%／+1.8%、Scope2比率6.7% | C-SUMITOMO_CORP-ER-001、C-SUMITOMO_CORP-ER-006 | S-SUMITOMO_CORP-E2-004 表 | yes（比率を再計算） | 一致 |
| 7 | 2025年度の電力減少の主因はDC電力の取扱い変更、旧算定なら1,391,418MWh、集計外分はScope3カテゴリ13に新規計上 | C-SUMITOMO_CORP-ER-002、M-SUMITOMO_CORP-ER-010 | S-SUMITOMO_CORP-E2-004 電力使用量注記 | yes | 数値一致。原文の対象は「利用者がエネルギー管理権原を有する機器（ハウジング／コロケーション）」で、冷却・空調への言及はない。本文の「冷却・空調電力」解釈は原文を超える（AUD-EQU-SUMITOMO_CORP-01） |
| 8 | Scope3 110,169千t、Cat11 33,273（前年38,015）、Cat1 31,807、Cat13 18,707（前年20,052）、Cat15 16,305（前年17,778）、2024年度Cat13+15=37,830千t | C-SUMITOMO_CORP-E2-019、C-SUMITOMO_CORP-ER-005 | S-SUMITOMO_CORP-E2-002（themes/53）§5 排出量実績表 | yes | 一致 |
| 9 | SCSK netXDC千葉第2：外気冷却、PUE目標1.3（報告書は「報道の要約抜粋のみ、未確認扱い」） | C-TRG-E-018 | S-TRG-E-007（cloud.watch.impress.co.jp/docs/cdc/dcguide/1110965.html）記事本文 | yes（本文に「PUEは1.3を目標値としている」） | 記述を確認。未確認扱いから「業界誌記事で確認（目標値）」へ更新可能（AUD-EQU-SUMITOMO_CORP-04） |
| 10 | 北海道地域暖房：株主は出資額順で住友商事が筆頭、140℃高温水、RDF・清掃工場廃熱、吸収式冷凍機 | C-SUMITOMO_CORP-E2-009、C-SUMITOMO_CORP-E2-010 | S-SUMITOMO_CORP-E2-009（chidan.co.jp）会社概要、S-SUMITOMO_CORP-E2-008 | no（台帳で解決、access=full） | 解決。出資比率未確認の限定が付いている |
| 11 | 2024年3月末までダイキン工業284,600株（6,732→5,863百万円、空調設備等の取引） | C-TRG-E-019、M-TRG-E-033 | S-SUMITOMO_CORP-E-001（FY2023有報、access=full） | no（台帳で解決） | 解決 |

## 構造面の所見

- 必須見出し14件はすべて契約どおりの名称で存在し、本文は実質を伴う。
- 観測事実／考察／検証結果／限界の区分は小見出しで明示されている。凍結スナップショットとW1B補充の矛盾(a)〜(e)を項目ごとに処理しており、独立初期考察と共有後の検証の区別が明確。
- 歴史的全期間（1919年〜）と最新年度（FY2025、2026年12月時点）が分離され、「全期間と最新年度の区別（考察）」の小節で共通構造と最新年度固有の変化を分けている。
- 等価構造モデル（K、Pd、G、Po、O、B、E12、s2、T）、時間遅れ、類推の破綻箇所、クラスタモデルとの差が揃っている。
- 棄却・反証（旧H-SUMITOMO_CORP-E-02、豊田通商の時間仮説の転用反証）と改訂仮説3件の未検証を明記している。
- 助言・ランキング・非役員個人の氏名はない。総合層資料の参照はなく、有報の同一原典（duplicate_of S-SUMITOMO_CORP-G-001）は出典表で表示されている。
- not_retrieved（S-SUMITOMO_CORP-ER-002、東京都公表データ）とmetadata_only（S-SUMITOMO_CORP-E2-016/017）は未確認扱いで、UNVERIFIED規則の違反はない。ただし空気清浄度の箇条は、索引検索だけを根拠に「非関連の可能性が高い」とし、同節の自社観測（空気環境測定）と矛盾する（AUD-EQU-SUMITOMO_CORP-02）。

## 強み

- 2021〜2025年度の5年系列を取得し、±5%超の変化を資産イベント（Van Phong）と定義変更（経営支配力基準）に照合する手順が明示的で、数値も再現できた。
- 政策保有株式表の入れ替え（ダイキン→東テク）を「保有目的の型の維持」として整理し、未確認点（時期・理由）を残している。
- グループのBM会社・熱供給会社・DC運営会社に技術実務を位置づける責任主体表が具体的で、設備層の契約（誰が資金・設計・運転・評価を担うか）に沿う。
- 台帳上の名称誤り（M-SUMITOMO_CORP-E-013がカテゴリ13+15の値）を自ら訂正している。

## 必要な修正（required fixes）

1. AUD-EQU-SUMITOMO_CORP-01（major）：DC電力の再分類を「利用者が管理権原を持つ機器（主にIT機器と考えられる）の電力の計上先の移動」と原文どおりに記述し、「冷却・空調電力」「建物設備の電力」とする記述を削除または未確認とする。これに依拠したV-SUMITOMO_CORP-ER-005（H-XE-03の主命題を「直接確認」）とV-SUMITOMO_CORP-ER-009（H-TRG-E-11）の支持の強さ、知見3、構造モデル（共通モデルとの違い）、結論の「住友商事のデータで支持された」を修正する。
2. AUD-EQU-SUMITOMO_CORP-02：空気清浄度を「グループに建築物衛生法上の維持管理・空気環境測定としての間接接続あり、本体は未確認」に修正する。
3. AUD-EQU-SUMITOMO_CORP-03：知見1の「FY2001からFY2025まで続いている」を観測した4時点に限定する。
4. AUD-EQU-SUMITOMO_CORP-04：netXDCのPUE目標を「業界誌記事で確認（目標値、SCSK一次資料は未取得）」に更新し、丸紅・豊田通商報告の同一引用と扱いを揃える。
