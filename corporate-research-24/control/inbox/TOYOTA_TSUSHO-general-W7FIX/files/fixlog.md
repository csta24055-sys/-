# 修正記録｜TOYOTA_TSUSHO｜general

- 対象：reports/general/08_TOYOTA_TSUSHO.md（W5草稿）→ W7修正版
- 修正タスク：TOYOTA_TSUSHO-general-W7FIX（opus/high）、2026-12-06。名前空間 TOYOTA_TSUSHO-GF。
- 監査記録：audit/reviews/general_TOYOTA_TSUSHO.md（AUDIT-general-B1-W7、needs_fix：critical 0／major 1／minor 2）
- 再取得原典：EDINET S1004ZK6（第94期有報＝S-TOYOTA_TSUSHO-G-006）p.2、p.50【連結包括利益計算書】、p.51-52【連結株主資本等変動計算書】、p.97【1株当たり情報】注2（査読 R-TOYOTA_TSUSHO-GF-001）。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-GEN-TOYOTA_TSUSHO-01 | major | 日本基準期の「その他の包括利益（約3,343億円）」は、少数株主分（約672億円）を含む包括利益合計4,749億円から親会社帰属の当期純利益1,406億円を引いた値で、範囲が一致しなかった。改訂仮説H-TOYOTA_TSUSHO-GR-01と反例K-TOYOTA_TSUSHO-GR-01の論拠に使われていた | §歴史・株価・財務（資本のショックと回復：日本基準期を、自己資本760,175→1,125,511百万円、増加365,336＝当期純利益140,605−配当35,145＋自己株式1,962−範囲変動等8,103＋OCI累計額の増加266,016に再記述。親会社帰属OCI約2,672億円＝約73%、包括利益4,749億円は少数株主分約672億円を含むと明記）、同考察、§知見と考察3、§仮説・検証・反例（GR-01の論拠訂正、K-TOYOTA_TSUSHO-GR-01の数値訂正注記）、§構造モデル（クラスタ差分）、§企業境界と研究方法、§出典・独立監査。model.md R2も同様に訂正 | C-TOYOTA_TSUSHO-GF-001、M-TOYOTA_TSUSHO-GF-001〜007、R-TOYOTA_TSUSHO-GF-001；S-TOYOTA_TSUSHO-G-006 p.2・p.50・p.51-52・p.97 | fixed |
| AUD-GEN-TOYOTA_TSUSHO-02 | minor | 「唯一の連結赤字」「歴史的全期間：連結赤字は一度だけ」が、取得済みの連結損益の観測範囲（FY2010〜FY2025）を超える一般化だった | §歴史的全期間（時期区分5）、§知見と考察2、§構造モデル・適用限界（標本）、§結論（歴史的全期間・限界）、§出典（主要な限界）で「観測範囲（FY2010〜FY2025）で唯一」に限定し、FY2009以前は未確認と明記。model.mdの標本数も同様 | C-TOYOTA_TSUSHO-G-007（S-TOYOTA_TSUSHO-G-005/006）；監査記録#12 | fixed |
| AUD-GEN-TOYOTA_TSUSHO-03 | minor | 4時点（FY2022〜FY2025）・3回の上昇を「4期連続で上昇」と記していた | §最新年度・現況（トヨタ依存）を「3期連続で上昇（4時点）」に改め、FY2021以前は未取得・FY2014は定義差で非連続と追記。§結論も同様。§出典の限界に追記 | C-TOYOTA_TSUSHO-G-010、C-TOYOTA_TSUSHO-G-011、M-TOYOTA_TSUSHO-G-043〜046 | fixed |
| （W6V反映） | — | 報告書はH-TOYOTA_TSUSHO-GR-01/02を「未検証」とし、K-TOYOTA_TSUSHO-GR-01をstatus openとしていた | §仮説・検証・反例：V-VAL-G-005（GR-01、mixed：予測2は住友商事で不成立）、V-VAL-G-002（GR-02、supports）、統合版H-VAL-G-01／H-VAL-G-02、当社データを用いたH-VAL-G-03（V-VAL-G-009〜011）を反映。K-TOYOTA_TSUSHO-GR-01はreturned（ALL-general-W7へ還元）と更新。§条件付き将来像2の参照をH-VAL-G-01へ、§結論・構造モデルにも反映 | shared/models/general_w6_validation.md、shared/dependencies/general_hypothesis_branches.md | fixed |

## 補足
- shared/record_corrections.md に本報告の引用記録に関わる既存項目はなかった。C-TOYOTA_TSUSHO-GR-006 と K-TOYOTA_TSUSHO-GR-01 の数値（OCI約3,343億円）は誤りで、訂正記録は C-TOYOTA_TSUSHO-GF-001 である。record_corrections.md への登録を統括に依頼する。
- 本タスクに還元された反例（W6V経由）はないため、V記録は作成していない。
