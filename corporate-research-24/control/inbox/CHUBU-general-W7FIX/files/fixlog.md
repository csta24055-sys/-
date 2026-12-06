# 修正記録｜CHUBU｜general

修正タスク：CHUBU-general-W7FIX（opus/high）・2026-12-06。対象：reports/general/03_CHUBU.md（W5草稿）。監査記録：audit/reviews/general_CHUBU.md（AUDIT-general-B1-W7）。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-GEN-CHUBU-01 | major | 提出会社の配当性向61.1%を連結方針（連結配当性向30%以上）と並べていた。「公式発信と実際の行動の比較」では、配当方針について「その範囲で行動している」と誤って評価していた。台帳M-CHUBU-G-038の範囲「連結」も誤り | 最新年度・現況（表を提出会社61.1%／連結23.2%（補正後23.9%）に訂正）。歴史・株価・財務＞資本と株主還元（方針文言・範囲・未達・理由未確認を明記）。知見と考察＞公式発信と実際の行動の比較（「一致」を撤回し「方針の水準を下回った点」を新設）。条件付き将来像3。結論。出典・証拠ID・独立監査（主な限界9・監査対応）。M-CHUBU-G-038の引用はやめ、訂正値M-CHUBU-GF-003を引用。model.mdにも反映 | EDINET S100YDH0（S-CHUBU-G-001）を再取得：p.3「(2)提出会社の経営指標等」配当性向61.1。p.51【配当政策】「連結配当性向30％以上を目指してまいります」、〔参考〕第102期 連結配当性向23.2（期ずれ補正後23.9）。新記録：C-CHUBU-GF-001、M-CHUBU-GF-001〜003、R-CHUBU-GF-001。台帳訂正はshared/record_corrections.mdに登録済み | fixed |
| AUD-GEN-CHUBU-02 | minor | 知見3の「境界の段差約11pt／絶対額増加約23pt」は、FY2019の計画値を境界直後の代理とした近似で、実績と計画が混在していた。本文に近似の明示がなかった | 歴史的全期間（FY2019実績を追記）。知見と考察＞知見3（計画値代理の近似であることを明記し、実績ベースの約14pt／約20ptを併記、約14ptは上限寄りの近似と注記）。仮説・検証・反例（H-CHUBU-GR-03・K-CHUBU-GR-002への注記）。結論。主な限界8。model.mdの図・パラメータ | EDINET S100J0BW（S-PWR-G-005、第96期）を再取得：p.27【設備投資等の概要】連結242,646百万円、電力ネットワーク（消去前）118,361百万円。新記録：C-CHUBU-GF-002、M-CHUBU-GF-004・005、R-CHUBU-GF-002。結論の向き（後半の増加が主）は不変のため、H-CHUBU-GR-03の改訂版は登録していない | fixed |
| （W6V反映） | — | H-CHUBU-GR-01〜03を「未検証」と記載していたが、W6Vが独立検証済みだった（01・03はsupports、02はinconclusive）。01は統合版H-VAL-G-06に統合されていた | 経営者・組織・事業＞価値連鎖の考察。仮説・検証・反例（「独立検証（W6V）の結果」の表を新設、未検証の記述を更新）。構造モデル・適用限界。条件付き将来像1・5。結論。model.md第4節 | V-VAL-G-018、V-VAL-G-019、V-VAL-G-020、V-VAL-G-025、H-VAL-G-06（shared/models/general_w6_validation.md） | fixed |
| （記録訂正） | — | shared/record_corrections.mdの訂正のうち、本報告書の引用に関わるのはM-CHUBU-G-038のみ | 上記AUD-GEN-CHUBU-01と同じ | M-CHUBU-GF-003 | fixed |

回付された反例（W6V k_routing）：なし。V記録は作成していない。
