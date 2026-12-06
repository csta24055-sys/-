# 修正記録｜KANEMATSU｜equipment

- 対象：reports/equipment/07_KANEMATSU.md（W5草稿）→ W7修正版
- 修正：KANEMATSU-equipment-W7FIX（opus/high）・2026-12-06。名前空間 KANEMATSU-EF。
- 監査記録：audit/reviews/equipment_KANEMATSU.md（AUDIT-equipment-B2-W7、needs_fix、major 3／minor 4）
- 再取得した原典（2026-12-06）：兼松ESGデータ（S-KANEMATSU-E2-002、HTML全文）、EDINET S100YGCZ（有報第132期、S-KANEMATSU-E2-001）、EDINET S100W7BP（有報第131期、S-KANEMATSU-E-001）、EDINET S100531W（2015年3月期有報、S-KANEMATSU-E-002）。いずれも pdftotext／HTMLテキスト抽出で該当位置を読んだ（R-KANEMATSU-EF-001〜004）。
- W6V回付の反例：なし。W6Vの判定（V-VAL-E-014 mixed、V-VAL-E-015 inconclusive、統合版H-VAL-E-005）を本文に反映した。shared/record_corrections.md に本稿の引用記録に関わる訂正はなかった。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-EQU-KANEMATSU-01 | major | FY2022→FY2023のScope2原単位低下を「電力事業者の排出係数の年次更新（外生）」と推定し、知見2・回路AのEF(t)・M3差分・V-KANEMATSU-ER-013の根拠にしていた。典拠の排出係数注記（令和8年提出用の単一版一覧、海外はIEA 2023）と整合せず、交絡の検討もなかった | §熱環境・エネルギー・制御：注記の原文と解釈を明記し、FY2021〜FY2023値が2025年6月の有報第131期と同値で遡及再計算の有無が確定できないことを記載。原因推定を撤回し「係数要因と構成要因（国内/海外・購入先・対象会社・再エネ）を分離できない」に変更。§知見2・§結論3を修正。§構造モデル：EF(t)を混合項i(t)に改め、M3差分主張を撤回。§仮説表のH-XE-03行を更新。model.mdも同様 | C-KANEMATSU-EF-001、V-KANEMATSU-EF-001、RUN-KANEMATSU-EF-01；S-KANEMATSU-E2-002 排出係数注記・Scope1,2表、S-KANEMATSU-E-001 指標と目標(b)Scope表 | fixed |
| AUD-EQU-KANEMATSU-02 | major | 約99%が非開示でJCM算入も不明なのに、0.033%を内訳のように比率化し、結論4で「設備効率改善の寄与はごく小さい」と断定（欠測のゼロ扱い） | §知見3・§結論4・§事業価値（考察3）：「開示された内訳では設備効率由来を同定できない（約99%非開示）」に変更し、0.033%は分子が想定値で分母の異なる参考比と明記。§仮説表のH-TRS-E-003行と「W7の再評価記録」で、V-KANEMATSU-ER-011のsupportsは開示分のみの言明で予測1・反証条件は検定不能と区別 | C-KANEMATSU-ER-003、C-TRS-E-012、V-KANEMATSU-EF-002、RUN-KANEMATSU-EF-01 | fixed |
| AUD-EQU-KANEMATSU-03 | major | WLC節が自社資本財の内包炭素（Scope3カテゴリー2）を欠き、WLC接続範囲を「材料段階と削減貢献量に限られる」と結論 | §WLC・LCA・LCC：観測事実7（カテゴリー2系列41,130/63,732/48,905/85,525/63,317★t、固定資産購入額×原単位、本社移転との時期一致）と考察4（A1〜A5・B4〜B5との対応、Scope1+2の約1.4〜3.2倍、金額按分で資材選択を反映しない）を追加し、接続範囲を3経路に修正。§最新年度の表、§歴史と最新の区別、§知見4、§結論4、§構造モデル（回路E）、限界を更新。H-PWR-E-07の業種外参考事例としてV記録を作成 | C-KANEMATSU-EF-002、C-KANEMATSU-EF-003、M-KANEMATSU-EF-001〜005、V-KANEMATSU-EF-003；S-KANEMATSU-E2-002 Scope3表カテゴリー2・算定方法※2、電力・エネルギー表注記、定量目標表注記 | fixed |
| AUD-EQU-KANEMATSU-04 | minor | S-KANEMATSU-E-002を「第117期」と表記 | §出典：第121期（2015年3月期）に訂正。台帳の表題訂正を主張記録で登録（台帳原記録は追記専用のため不変。統括による record_corrections への追記を推奨） | C-KANEMATSU-EF-005、R-KANEMATSU-EF-004；EDINET S100531W 表紙【事業年度】 | fixed |
| AUD-EQU-KANEMATSU-05 | minor | 新規計算の再現コードが正本model_runsにない | RUN-KANEMATSU-EF-01（input.csv、run.py、output.txt、README.md）を作成し evidence/model_runs へ出力。1社当たり電力、Scope2差分分解（全4年差）、0.576t/㎥、1.02%・0.033%・99.0%、カテゴリー2比を再現。§熱環境と§出典に参照を追加 | RUN-KANEMATSU-EF-01 | fixed |
| AUD-EQU-KANEMATSU-06 | minor | 最新年度の有報を引用しながら平均年齢38.2歳・勤続12.7年（FY2024値）を記載 | §責任主体・実務・組織・人材形成：37.7歳・12.1年（2026年3月31日現在、861名）に更新し、前年度値を並記 | C-KANEMATSU-EF-004、M-KANEMATSU-EF-006/007、R-KANEMATSU-EF-003；S100YGCZ【従業員の状況】(2) | fixed |
| AUD-EQU-KANEMATSU-07 | minor | 「物理エネルギーは法人数に近く動く」をn=5の記述統計から述べ、知見で駆動要因のように扱った | §熱環境（検証結果1）：会社数の振れ幅約12%、法人構成の交絡を明記し「収益に非弾性」までに限定。§知見2、§構造モデル（N×eは会計上の分解と注記、MISIとの差の記述）、model.mdを修正 | C-KANEMATSU-ER-009、RUN-KANEMATSU-EF-01 | fixed |
