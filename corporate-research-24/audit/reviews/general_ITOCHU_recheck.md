# 再検証記録｜ITOCHU｜general

- 対象：`reports/general/10_ITOCHU.md`（W7修正版、修正 ITOCHU-general-W7FIX、`control/inbox/ITOCHU-general-W7FIX/files/report.md` と同一内容）、修正記録 fixlog.md・fixes.json、新規記録（ITOCHU-general-W7FIX/*.jsonl）
- 元の監査：`audit/reviews/general_ITOCHU.md`（AUDIT-general-B2-W7（needs_fix：major 1／minor 4））
- 再検証タスク：AUDIT-general-R2-W7（独立再検証者、opus/xhigh 指定）・2026-12-06。報告・監査・修正のいずれも作成していない。
- 原典の再取得（2026-12-06、直接取得。第三者の抽出サービス・キャッシュ・ミラーは使っていない）：
  - 伊藤忠商事 有報第94期 itochu.co.jp/ja/files/security_94.pdf（S-ITOCHU-GF-001）PDF p.42 事業等のリスク（9）
  - 伊藤忠商事 有報第95期 itochu.co.jp/ja/files/security_95.pdf（S-ITOCHU-GF-002）PDF p.39 事業等のリスク（9）、内部統制報告書の代表者名
- 新規の出典は登録していない。

## 判定（verdict）
**pass**

- 監査指摘5件（critical/major を含む）は、すべて修正版で解消していることを確認した（confirmed 5／not_confirmed 0）。
- 必須見出し13節（## レベル）は順序どおり残っている。
- 未確認事項（metadata_only・not_retrieved・検索要約のみの支持）を事実として述べる箇所は、修正箇所の範囲で見つからなかった。
- 新規の指摘はない。

## 指摘ごとの再検証
| issue | fixer status | recheck result | evidence/location checked |
|---|---|---|---|
| AUD-GEN-ITOCHU-01 | fixed | confirmed | §技術・文化・外部環境（文化）・考察・§出典 限界④を読み、処分の存在と内容を会社の有報で確認したうえで記述し、公取委の公表資料は403で未取得・違反態様は未確認と明記したことを確認。新規資料の原典を再取得：itochu.co.jp security_94.pdf（S-ITOCHU-GF-001）PDF p.42 事業等のリスク（9）で西日本旅客鉄道・東日本電信電話向け制服の平成30年１月・２月の排除措置命令と『従前よりコンプライアンスの徹底を図ってまいりました』、security_95.pdf（S-ITOCHU-GF-002）PDF p.39 同（9）で2018年７月（全日本空輸向け）の排除措置命令、2018年10月（NTTドコモ向け）の排除措置命令及び課徴金429万円、調査開始前に自ら取止めとの説明を確認。C-ITOCHU-GF-001・M-ITOCHU-GF-001と頁も一致。R-ITOCHU-GF-001/002が登録済み。UNVERIFIED RULE違反は解消。 |
| AUD-GEN-ITOCHU-02 | fixed | confirmed | 知見2・§仮説・検証・反例表・§構造モデル（閾値R、文字図、適用限界）・§結論・model.md を読み、『約2倍に達する（約2.0倍）』、H-TRG-G-06は『反証不在・整合（支持とはしない）』、モデルは『R≤1.2と整合・仮説』に限定され、単一案件額の多くが未観測・全数抽出未実施と明記されたことを確認。6,000/3,006＝1.996で『約2.0倍』は正確。 |
| AUD-GEN-ITOCHU-03 | partial | confirmed | 修正者status=partial。§歴史的全期間 考察で安宅合併を財務余裕の乏しい局面とした記述が削除され『1977年時点の財務状態を示す証拠を持たず未確認』に、1998年は『二次資料によれば』『一次資料未照合』に限定されたことを確認（知見2・限界③も同旨）。AR2005ののれん減損（C-ITOCHU-GF-003、R-ITOCHU-GF-005）は保有経路の一部整合にとどめて記述。取得額・調達方法の一次照合は未了で限界・blockersに明記されており、未確認事項を事実として述べる箇所はない。 |
| AUD-GEN-ITOCHU-04 | partial | confirmed | 修正者status=partial（台帳連結は統括作業）。§出典・証拠ID・独立監査の証拠の基礎が『有報（原典単位で9期分）』に書き直され、第102期の2記録（S-ITOCHU-G2-001とS-TRG-G-004）を同一原典の重複登録と明記したことを確認。重複連結（duplicate_of）は修正者manifestのblockersで統括に依頼済み。本文側の要求は満たされた。 |
| AUD-GEN-ITOCHU-05 | fixed | confirmed | §歴史的全期間・§経営者・組織・事業に2018年4月〜2021年3月の社長鈴木善久と略歴、2018年4月1日付の会長CEO・社長COO体制が追記され、限界から『2018〜2021年の社長未確認』が削除されたことを確認。再取得したsecurity_95.pdfで『代表取締役社長ＣＯＯ 鈴木善久』（内部統制報告書の記載）と役員報酬表の氏名を確認。C-ITOCHU-GF-002の典拠（S-TRG-E-008 p.59、S-ITOCHU-E-005 p.59、S-ITOCHU-GF-002 p.50）とR-ITOCHU-GF-002〜004が登録済み。 |

## 修正で変わった記述の抜き取り確認（新たな誤りの有無）
- C-ITOCHU-GF-001：2018年1・2月（西日本旅客鉄道・東日本電信電話向け）、7月（全日本空輸向け）、10月（NTTドコモ向け、課徴金429万円）の4件、PDF頁（p.42・p.39）を原典で一致確認
- §技術・文化・外部環境 考察「不一致の観測例」：引用文「従前よりコンプライアンスの徹底を図ってまいりました」が第94期p.42にあることを確認。考察と明示され、実効性は評価できないと限定している
- 知見2：6,000/3,006＝1.996で「約2.0倍」は正確。H-TRG-G-06の状態「反証不在・整合」は表・モデル・結論・model.mdで一貫
- いずれも原典・台帳と一致し、修正による新たな誤りは見つからなかった。

## 備考
- AUD-GEN-ITOCHU-04の台帳連結（S-ITOCHU-G2-001とS-TRG-G-004のduplicate_of）とAUD-GEN-ITOCHU-03の1998年一次照合は、修正者のblockersに残る。本文は原典単位の数え方と「一次資料未照合」の明記で対応済み。
