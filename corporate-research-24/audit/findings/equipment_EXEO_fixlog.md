# 修正記録｜EXEO｜equipment

- 対象：reports/equipment/24_EXEO.md（W5草稿）→ W7修正版。修正：EXEO-equipment-W7FIX（opus/high）、2026-12-06。
- 根拠となる監査：audit/reviews/equipment_EXEO.md（AUDIT-equipment-B6-W7、needs_fix：major 2／minor 3）。
- 原典の再取得：EDINET S1007TVA（第62期）、S100AJ9L（第63期）、S100D9OO（第64期）、S100G3HU（第65期）、S100IWFS（第66期）、S100LNDP（第67期）、S100OC1D（第68期）、S100R2LE（第69期）、S100YI51（第72期）。いずれも pdftotext -layout で【事業の内容】p.5 と全文の「直接施工」を確認した。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-EQU-EXEO-01 | major | 全期間の考察・知見1・結論が「空調は2021年まで事業として可視化されず30年以上の空白、資本取引で埋めた」としていた。第62期有報【事業の内容】の「電気・空調設備…主として当社…等が受注し直接施工」を見落としていた | 歴史的全期間（項目2に補足、項目4の見出しを「資本的補完」に変更、考察を全面書換え）、空調・換気・空気清浄度（保持形態・考察）、事業価値（資本配分）、責任主体（空調・衛生工事）、知見1、反証と限界、構造モデル（変数K）、結論（観測事実の要約・限界）、出典節の限界(7) | 新規 C-EXEO-EF-001（S-EIC-E-004/005/006 p.5：第62〜64期の直接施工注記）、C-EXEO-EF-002（S-EIC-E-007/008/009/010/012/013 p.5：第65期以降「電気・空調工事」継続、直接施工注記なし）。第61期以前は台帳に無く未確認と明記 | fixed |
| AUD-EQU-EXEO-02 | major | 結論の「研究開発・学会に空調は現れず」とH-XE-01行の「本体名義の空調研究が無い」が、metadata_only の索引検索だけを根拠に断定していた | 結論、H-XE-01行、歴史項目6、構造モデル（共通モデルとの違い）、出典節の限界(5)：「有報の研究開発節に空調の語は無く、J-STAGEの所属照合でも確認されない（索引外・表記ゆれは未確認）」に改めた | C-EIC-E-014（S-EIC-E-013 p.43）、C-VAL-E-005（S-VAL-E-006、W6Vの照会、表記ゆれの限界つき）、S-EIC-E-017（metadata_only） | fixed |
| AUD-EQU-EXEO-03 | minor | 知見3（採算は受注ヴィンテージで遅れて動く）が、n=3の推計と未検証仮説なのに「観測事実に基づく整理」に置かれていた | 知見3を「仮説として扱う整理」へ移し、会社説明（観測事実）と3点の統計（推計）と仮説（H-EXEO-ER-002、W6V inconclusive）を分けた。共通モデルとの違い・結論の構造の結論・構造モデルのパラメータを仮説表記に改めた | C-EXEO-ER-012、C-EXEO-ER-017、C-EIC-E-017、C-EXEO-ER-002、V-VAL-E-042、H-VAL-E-007 | fixed |
| AUD-EQU-EXEO-04 | minor | NTTグループ向け2,184億円（27.7%）は通信インフラ区分の内数で、有報の3社合計（28.4%）と定義が違うことが書かれていなかった。モデルの「FY2024売上+22.8%」の範囲が不明だった | 最新年度・現況（定義注記）、知見5（2系列の基準を明記）、構造モデルのパラメータ（都市インフラ区分の値、連結は+9.2%と明記）、model.md の変数D_A・容量の移動 | C-EIC-E-016、C-EXEO-ER-004、新規 C-EXEO-EF-003（S-EIC-E-013 p.2 連結売上614,095→670,822→787,715、p.120 都市インフラ217,674）、C-EIC-E-023 | fixed |
| AUD-EQU-EXEO-05 | minor | 返却反例 K-CHUBU-ER-001（H-XE-04）が記載されていなかった | 仮説表のH-XE-04行と検証結果の要点、model.md の層横断モデル差異に、反例の内容と、エクシオでは工種別比率が非開示のため再判定できないことを記載 | K-CHUBU-ER-001、V-CHUBU-ER-009、V-EXEO-ER-010 | fixed |
| （1c）W6V反映 | — | H-EXEO-ER-001〜003を「未検証」としていた | 仮説表・検証結果の要点・結論・model.md に W6V の判定（V-VAL-E-041 supports、V-VAL-E-042・043 inconclusive）と統合仮説 H-VAL-E-006・007 を反映。K-EXEO-ER-002 の W6V 評価（有効・弱）を H-XE-02 行に記載。C-EXEO-EF-001 と H-EXEO-ER-001 の保持形態部分の緊張を次回検証の論点として明記（新たな仮説改訂は登録していない） | V-VAL-E-041〜043、H-VAL-E-006、H-VAL-E-007、K-EXEO-ER-002 | fixed |
| （1c）記録訂正 | — | H-EIC-E-07行が V-XE-011（東武72%の保証前値に依拠）を訂正なしで引用していた | H-EIC-E-07行に訂正注記を追加し、C-TOBU_REAL_ESTATE-ER-006 を併記 | shared/record_corrections.md（C-XE-011, V-XE-011）、C-TOBU_REAL_ESTATE-ER-006 | fixed |
