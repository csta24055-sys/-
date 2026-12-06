# 修正記録｜KAJIMA｜equipment

- 対象：reports/equipment/16_KAJIMA.md（W5草稿）→ W7修正版
- 修正タスク：KAJIMA-equipment-W7FIX（2026-12-06）、名前空間 KAJIMA-EF
- 監査記録：audit/reviews/equipment_KAJIMA.md（AUDIT-equipment-B5-W7、needs_fix：major 1／minor 3）
- 本報告に回付された W6V の反例：なし（V 記録は作成していない）。W6V の判定（H-KAJIMA-ER-01＝V-VAL-E-044、H-KAJIMA-ER-02＝V-VAL-E-045、いずれも inconclusive）を仮説表と限界に反映した。shared/record_corrections.md に本報告の引用記録に関わる訂正はなかった。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-EQU-KAJIMA-01 | major | 「自社のScope1+2は施工の活動量が支配する」を最も確度の高い知見とし、K-KAJIMA-ER-001で他4社へ一般化していた。根拠はScope1の構成要素（現場燃料）との相関で、活動量の代理とは逆方向の年がある。r=0.996をScope1+2の値として記載 | 熱環境・エネルギー・制御（観測事実に活動量の代理との関係を追加、考察を「構成要素どうしの連動」に限定し、原単位の仮説を明示）、知見3、仮説表のH-XE-03行、反例K-KAJIMA-ER-001の項（限定と台帳訂正の依頼）、構造モデル（Scope1+2の式をP=Q×fに）、結論（最も確度の高い知見を限定、検証の項）、主な限界、model.md（P_t・Q_t・f_t、R3'） | 再取得：第126期有報 S100R2GR PDF p.29、第127期 S100TP3I PDF p.29、第129期 S100YGGI PDF p.30（提出会社単独の受注高及び売上高の状況）、環境データ集2026 pp.5〜7。新規：M-KAJIMA-EF-001〜024、C-KAJIMA-EF-001（単体完成工事高系列）、C-KAJIMA-EF-002（燃料と完成工事高の相関0.35、売上0.32、FY2023〜FY2025逆方向、原単位−21%、Scope1 r=0.996／Scope1+2 0.997）、R-KAJIMA-EF-001〜004 | fixed |
| AUD-EQU-KAJIMA-02 | minor | 知見5の「運用リスクと便益が施工者に帰属する」が、エネルギー契約・支払いが顧客で、水光熱費削減の便益が顧客側という原資料と食い違う | 知見5の考察（鹿島＝所有・保守・更新・故障の費用リスクと定額料金、顧客＝エネルギー費の削減便益）、仮説表のH-XE-05行、構造モデル図のES行、model.md | 再取得：鹿島ES公式ページ（注記※(1)※(2)、期待できる効果その２・その３）。新規：C-KAJIMA-EF-003、R-KAJIMA-EF-005 | fixed |
| AUD-EQU-KAJIMA-03 | minor | (a)平均年齢・勤続を「連結」と記載（提出会社の値）、(b)クリーンルーム5件の引用先がC-KAJIMA-ER-013（文言に無い）、(c)カテゴリ11振幅比が14.7と14.6の二通り、(d)「専門工事会社は採算を改善」が三機−0.1ptと矛盾 | (a)責任主体・実務・組織・人材形成を「提出会社（単体）の人員」に訂正、(b)空調・換気・空気清浄度の引用をR-KAJIMA-ER-001・RUN-KAJIMA-ER-01（jstage_counts.csv）に変更、(c)事業価値の他社との関係を14.7（C-KAJIMA-ER-003）に統一し14.6は丸めの差と注記、model.mdも同様、(d)同節を−0.1〜+4.0pt（高砂+4.0、関電工+1.4、三機−0.1）に訂正 | M-KAJIMA-E-018・019（scope=単体）、R-KAJIMA-ER-001、C-KAJIMA-ER-003、C-GCN-E-004、C-XE-010 | fixed |
| AUD-EQU-KAJIMA-04 | minor | 2025年度のScope3乖離を竣工コホートで説明できる範囲が大きいと述べたが、竣工面積は非開示で、ZEB/ZEH認証の目標未達という逆方向の設計指標に触れていない | WLC・LCA・LCC の考察（WLC）を【考察・未検証の推論】とし、竣工面積が未観測であること、ZEB/ZEH認証6件（目標10件以上）未達を併記、主因は判定できないと改めた | 再取得：環境データ集2026 p.3（R-KAJIMA-EF-001）、C-KAJIMA-ER-011、C-KAJIMA-EF-001 | fixed |

## 統括への依頼（台帳の訂正は統括の権限）
- K-KAJIMA-ER-001 の description（「総合建設のScope1+2は施工の活動量に支配され…」）と V-KAJIMA-ER-006 の result（「施工の活動量が支配する」）に、C-KAJIMA-EF-002 による限定（Scope1と現場燃料の連動は構成要素どうしの関係、燃料と完成工事高・売上はFY2023〜FY2025で逆方向、欠ける項は現場燃料消費＝活動量×燃料原単位）を注記すること。
