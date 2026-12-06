# 独立監査記録｜TOYOTA_TSUSHO｜equipment

- 対象：reports/equipment/08_TOYOTA_TSUSHO.md（状態：W5草稿、作成 TOYOTA_TSUSHO-equipment-W5）
- 監査タスク：AUDIT-equipment-B1-W7（独立監査、報告書作成者・台帳記録者とは別担当）
- 監査日：2026-12-06
- 契約参照：CLAUDE.md、RUNBOOK.md §8、docs/01_evidence.md、docs/05_report_contract.md、config/report_sections.json、docs/03_equipment_lens.md

## 判定（verdict）

**needs_fix**

主要な数値・決定的主張12件を原典の所在まで解決し、12件すべてを原典（第105期・第95期有報のEDINET PDF、統合報告書2026章別PDF、NEDO資料）で再確認した。数値はすべて一致し、研究者算定値も再現した。ただし必須見出し1件が改名されており（「事業価値・都市/施設への接続」）、config/report_sections.json の「改名不可」に反し、tools/check.py の final 検査で missing heading となる（major、AUD-EQU-TOYOTA_TSUSHO-01）。修正は見出しの名称を戻すだけで足りる。そのほか軽微な指摘4件。

## 確認した主張（checked statements）

| # | 主張（報告書） | 引用ID | 解決した原典と所在 | 原典再確認 | 結果 |
|---|---|---|---|---|---|
| 1 | FY2025の連結は当社と連結子会社815社・持分法適用会社227社 | C-TOYOTA_TSUSHO-E-006、M-TOYOTA_TSUSHO-E-026 | S-TOYOTA_TSUSHO-E-001（S100YD8J）p.5 事業の内容 | yes | 一致 |
| 2 | トヨタ自動車の議決権被所有割合21.8%（その他の関係会社）、トヨタG向け収益比率20.0% | C-TOYOTA_TSUSHO-E-004、C-TOYOTA_TSUSHO-E-005 | S-TOYOTA_TSUSHO-E-001 関係会社の状況、事業等のリスク | yes | 一致 |
| 3 | FY2025 Scope1 499千t、Scope2 L385・M250、S1+2 L884・M749（第三者保証の確定値）、Scope3 113,024千t（Cat1 70,832、Cat11 35,038、Cat2 538、Cat13 21、Cat14 6） | C-TOYOTA_TSUSHO-E-019、C-TOYOTA_TSUSHO-E-020、M-TOYOTA_TSUSHO-E-011〜016 | S-TOYOTA_TSUSHO-E-001 p.19 GHG排出量データ | yes | 一致 |
| 4 | 設備投資224,934百万円（主に風力） | C-TOYOTA_TSUSHO-E-012、M-TOYOTA_TSUSHO-E-009 | S-TOYOTA_TSUSHO-E-001 p.39 設備投資等の概要 | yes | 一致 |
| 5 | 連結従業員74,927人、グリーンインフラ3,081人、提出会社2,466人・平均年間給与14,213,845円 | M-TOYOTA_TSUSHO-E-004、M-TOYOTA_TSUSHO-E-007、C-TOYOTA_TSUSHO-E-029〜031の比較文 | S-TOYOTA_TSUSHO-E-001 p.81 従業員の状況 | yes | 一致 |
| 6 | 投資不動産23,974→9,851百万円、トヨタ不動産株56,550百万円 | C-TOYOTA_TSUSHO-E-037、M-TOYOTA_TSUSHO-E-019 | S-TOYOTA_TSUSHO-E-001 p.85（連結財政状態計算書）、p.115、p.133 | yes | 数値一致。ただし連結の値を提出会社の変化の根拠に使用（AUD-EQU-TOYOTA_TSUSHO-03） |
| 7 | FY2015：売上高8,170,237百万円、連結58,082人（機械・エネ・プラント3,531）、提出会社2,829人（41.1歳・15.6年・9,532,100円、同セグ337）、設備投資1,050億61百万円（主に太陽光）、研究開発「特記すべき事項はありません」、本社・東京本社の賃借料1,611・2,715百万円、六ヶ所太陽光33,412百万円 | C-TOYOTA_TSUSHO-ER-001〜003、M-TOYOTA_TSUSHO-ER-001〜005 | S-TOYOTA_TSUSHO-ER-001（S1007UEV）pp.13、18、20-21 | yes | 一致 |
| 8 | FY2015の事業記述（仙台国際空港、江津バイオマス、ラオスのモジュール型DC実証） | C-TOYOTA_TSUSHO-ER-004 | S-TOYOTA_TSUSHO-ER-001 事業の状況 | yes | 一致 |
| 9 | 統合報告書2026：Scope1,2 約80万→約78万→約40万t、Scope3 約1.5億→約1.1億→約1.08億t、脱炭素投資計2兆円・累計9,170億円（再エネ・エネマネWG 6,120億円）、社内炭素価格30,000円/t | C-TOYOTA_TSUSHO-ER-009〜011、M-TOYOTA_TSUSHO-ER-008〜014 | S-TOYOTA_TSUSHO-ER-006（ar2026_09.pdf）PDF p.2-3 | yes | 一致。基準不明の丸め値を知見3で無条件に使用（AUD-EQU-TOYOTA_TSUSHO-02） |
| 10 | ラオス省エネDC（豊田通商・IIJ・三菱UFJモルガン・スタンレー証券、ビエンチャン、ラオス科学技術省）をNEDO一覧が独立に記載 | C-TOYOTA_TSUSHO-ER-005 | S-TOYOTA_TSUSHO-ER-005（nedo.go.jp/content/100920700.pdf）ラオス案件表 | yes | 一致（独立資料による裏付けを確認） |
| 11 | 研究者算定：Scope3/S1+2（L）約128倍、Cat1 62.7%・Cat11 31.0%、M/L比0.65、差135千t＝15.3%、884千t×30,000円＝約265億円 | C-TOYOTA_TSUSHO-ER-014 | #3・#9の原典値から監査側で再計算 | yes | 一致（265億円は設備投資の11.8%） |
| 12 | ユーラスが2025年4月にテラスエナジーと統合し国内の風力・太陽光発電容量No.1 | C-TOYOTA_TSUSHO-E-026 | S-TOYOTA_TSUSHO-E-001 沿革・事業の状況 | yes | 一致 |

参考（再確認なし、台帳で解決のみ）：C-TRG-E-020（宗谷DCの役割分担、S-TRG-E-003/004 access=full）、C-TOYOTA_TSUSHO-E-028（エネ・ビジョン株主構成、S-TOYOTA_TSUSHO-E-007 access=full）、C-TOYOTA_TSUSHO-ER-013（J-STAGE所属検索、限界欄に部分一致の精度を明記）。

## 構造面の所見

- 必須見出し14件のうち13件は契約どおり。「事業価値・都市/施設との接続」が「事業価値・都市/施設への接続」に改名されている（AUD-EQU-TOYOTA_TSUSHO-01、major）。節の内容自体は存在する。
- 観測事実／考察／仮説／検証結果／限界／結論の区分は小見出しと太字で分離されている。WLC節で研究者算定の仮想値が「観測事実」の箇条に置かれている点のみ区分が崩れる（AUD-EQU-TOYOTA_TSUSHO-04）。
- 歴史的全期間（1948年〜、FY2015の約10年前基準点、FY2015/FY2020/FY2025の比較表）と最新年度（FY2025、FY2026中間）が分離され、会計基準の非連続（日本基準→IFRS、使用権資産）を限界に明記している。
- 等価構造モデル（K、G、O、V、P、A、B、Q、Pc、E、H）と関係図、遅れ、類推が成り立たない点、クラスタ共通モデルとの差が揃っている。
- 棄却・反証された仮説（H-TOYOTA_TSUSHO-E-02、E-03の時間仮説）と反例（K-TRG-E-004/005/008、K-XE-010）を保存し、改訂仮説2件を未検証と明記している。
- 求人情報は職務・組織規模・資格・育成手順・年収帯の構造情報に限られ、非役員個人の氏名はない。助言・ランキングもない。
- metadata_only資料（S-TOYOTA_TSUSHO-E-009）は「根拠に用いない」と明記し、実際に本文の根拠になっていない。中部経済産業局資料の403を記録し、迂回取得をしていない。

## 強み

- 自社開示だけでなく、NEDOの事業一覧（独立の公的資料）でラオスDCの事実を裏付けており、監査でも確認できた。
- 約10年前の法定開示（第95期）を基準点として取得し、歴史期間の構造を同じ様式の資料で比較している。
- 子会社エネ・ビジョンの求人から、施工管理の職務・OJT・資格の構造を抽出し、「技術需要」と「本体社員の担当可能性」を混同せずに区別している。
- 統合報告書と有報の値の不一致を自ら限界として記録している。

## 必要な修正（required fixes）

1. AUD-EQU-TOYOTA_TSUSHO-01（major）：見出しを契約どおり「## 事業価値・都市/施設との接続」に戻す。
2. AUD-EQU-TOYOTA_TSUSHO-02：知見3・考察の「Scope1+2ほぼ横ばい（約−2.5%）」「Scope3約−27%」に「統合報告書の丸め値（基準不明）では」の条件を付け、有報確定値（Scope3は2019年比約−24.7%、S1+2は基準により749〜884千t）を併記する。
3. AUD-EQU-TOYOTA_TSUSHO-03：「提出会社の保有建物から賃借オフィス中心への移行」の根拠を単体データで補うか推論として限定し、連結の投資不動産変動とは区別する。
4. AUD-EQU-TOYOTA_TSUSHO-04：炭素価格の名目規模（仮想値）を考察へ移し、課金範囲が未開示であることを箇条内で示す。
5. AUD-EQU-TOYOTA_TSUSHO-05：「約10年間一貫して」を観測時点（FY2015・FY2020・FY2025）に限定し、会計境界管理の装置は2021年以降の変化として区別する。
