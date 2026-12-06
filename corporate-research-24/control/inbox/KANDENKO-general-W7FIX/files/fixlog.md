# 修正記録｜KANDENKO｜general

- 修正タスク：KANDENKO-general-W7FIX（opus/high）・2026-12-06。対象：reports/general/23_KANDENKO.md（W5草稿、作成 KANDENKO-general-W5）。
- 監査記録：audit/reviews/general_KANDENKO.md（AUDIT-general-B4-W7、needs_fix：major 1／minor 1）。
- W6V回付の反例：なし。shared/models/general_w6_validation.md では本報告について追加措置なし（C-KANDENKO-G-015の訂正記録C-KANDENKO-GR-006は併記済み）。shared/record_corrections.md の該当項目（C-KANDENKO-G-015→C-KANDENKO-GR-006）は既に本文に反映済みで、変更なし。
- 構造モデル（companies/KANDENKO/general/models/README.md）の変数・関係は変えていないため、model.md は作成していない（報告の適用限界に1項目を追記したのみ）。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-GEN-KANDENKO-01 | major | 2013〜2014年の公取委命令・営業停止を、第三者サイトの二次情報のみとして「未確認」扱いにしていた。自社有報に一次記載があり、会社自身がFY2014の受注・完工減少の要因に営業停止を挙げていたのに、解釈(A)（C-EIC-G-014、東電危機の伝達）の交絡要因として扱っていなかった。違反が東電発注工事で起きたことも結合分析に位置づけていなかった。 | §企業境界と研究方法（W7修正の記載・S-KANDENKO-G-013の位置づけ）；§歴史的全期間（未確認段落を一次記載に基づく【観測事実】2段落と【限界】に置換、考察(A)に競合説明の定量分解を追加、東電との結合における規制リスクの考察を追加、(B)の「未確認」を削除）；§技術・文化・外部環境（文化の考察、外部環境の考察）；§知見と考察（知見2）；§仮説・検証・反例（「独立監査を受けた追加の競合説明」節を新設、仮説判定は不変）；§構造モデル・適用限界（適用限界に1項目）；§結論6；§出典・証拠ID・独立監査（証拠の基礎、主な限界2、独立監査欄） | 原本再取得：S-EIC-G-009（第100期有報 100_yukasyoken.pdf）【対処すべき課題】p.15、経営者の問題認識 p.19、（重要な後発事象）連結 p.69・個別 p.84；S-EIC-G-010（第101期有報 101_yukasyoken.pdf）業績等の概要 p.9、受注工事高 p.12、経営成績の分析 p.17。新規登録：R-KANDENKO-GF-001/002、C-KANDENKO-GF-001〜003、M-KANDENKO-GF-001〜008。既存：M-EIC-G-064/097/108。 | fixed |
| AUD-GEN-KANDENKO-02 | minor | 「FY2015からの比率低下12.0ptのうち約5.2pt」がFY2025終点と読める位置にあったが、数値はFY2024終点のものだった。 | §歴史・株価・財務 長期財務系列【限界】：FY2024終点（約12pt＝C-EIC-G-004の12.0pt、表示値差12.1pt、会計要因約5.2pt）とFY2025終点（12.6pt、会計要因約4.8pt）を併記 | C-EIC-G-004；M-KANDENKO-G-047、M-KANDENKO-G-051、M-EIC-G-186（本報告の算術） | fixed |

## 残る限界
- 課徴金額、違反行為の期間と態様、営業停止の運用上の範囲（東電発注工事・既契約工事への適用）は自社有報に記載がなく未確認。公取委の一次資料（S-KANDENKO-G-014）は取得不能ホスト（jftc.go.jp）で not_retrieved のまま。
- 営業停止がFY2014の受注に与えた影響額は開示がなく、東電の発注削減・官公庁受注の減少と分離できない。
