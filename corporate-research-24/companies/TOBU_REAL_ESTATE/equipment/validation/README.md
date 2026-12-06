# 東武不動産｜設備｜検証記録（XFER-equipment-RED-W2）
独立検証者：XFER-equipment-RED-W2（opus/high）。2026-12-06。対象はW1候補4件（TOBU_REAL_ESTATE-equipment-W1作成）。W1凍結後に竣工した新規開発物件（ヴィスタコート幡ヶ谷、2026-07竣工）を未使用データとして用いた。

## 1. 判定一覧
| 検証ID | 仮説 | 方法 | 判定 | 処理 |
|---|---|---|---|---|
| V-RED-E-009 | H-TOBU_REAL_ESTATE-E-01 | 許認可、新規開発物件の設計監理者・施工者、国交省検索の試行 | mixed | 改訂 H-RED-E-06 |
| V-RED-E-010 | H-TOBU_REAL_ESTATE-E-02 | 新規開発物件の自社資料、同クラスタ他社 | mixed | 改訂 H-RED-E-07 |
| V-RED-E-011 | H-TOBU_REAL_ESTATE-E-03 | 親会社環境データ再読、東京都公表データの試行 | supports | 登録維持 |
| V-RED-E-012 | H-TOBU_REAL_ESTATE-E-04 | PCF性能節（W1B画像確認）、制度変化 | mixed | 改訂 H-RED-E-08 |
| V-RED-E-014 | H-TOBU_REAL_ESTATE-E-02（転用先MEC） | 三菱地所レジデンスの方針 | contradicts | X-RED-E-005 refuted |
| V-RED-E-017 | H-TOBU_REAL_ESTATE-E-01（転用先MEC） | MEC本体の技術職務 | mixed | X-RED-E-006 partially_supported |
| V-RED-E-015 | H-MEC-E-01（転用先TOBU） | 東武グループの技術記録の所在 | mixed | X-RED-E-001 partially_supported |
| V-RED-E-016 | H-MEC-E-04（転用先TOBU） | 東武グループの熱供給 | mixed | X-RED-E-007 partially_supported |

## 2. 主要な検証結果
- **回転型と環境開示（V-RED-E-010、V-RED-E-014）**：ヴィスタコート幡ヶ谷は売却前提でPMがリーシングし、自社資料は天井高・食洗機・内廊下等を訴求、省エネ・ZEH・BELS・断熱・空調・換気の語は無い（C-RED-E-016）→東武不動産内では予測1を支持。しかし三菱地所レジデンスは販売・賃貸で2025年以降ZEH-M Orientedを標準化（C-RED-E-017、K-RED-E-003）しており機構は一般化できない。東武グループはScope3を合計値のみ開示（C-RED-E-018）、三菱地所はカテゴリー11を算定・目標化（C-MEC-E-024）。分岐変数を加えたH-RED-E-07へ改訂。交絡：規模・ブランド、2025年省エネ基準適合義務、住宅ローン減税・補助金。
- **内製の有無（V-RED-E-009）**：ヴィスタコート幡ヶ谷は外部設計事務所が設計・監理、外部建設会社が施工（C-RED-E-015）。一方、自社は建設業許可・一級建築士事務所登録を持つ（K-RED-E-007）。許可業種は国交省検索が自動照会を拒否し未確認（C-RED-E-019）。
- **個社環境データ（V-RED-E-011）**：親会社データはScope1・2連結値とScope3合計のみ（M-RED-E-027〜029、FY2022 839,568→FY2024 1,058,166t、FY2025 1,077,974t）。東京都報告書の公表データ検索は描画方式のため取得できず（S-RED-E-013、未確認）。
- **PCF（V-RED-E-012）**：床暖房・Low-E等の設備名列挙（C-TOBU_REAL_ESTATE-E2-014、E2-016）で予測1・2は支持。原文の「熱負荷リスク」は公開データで反証不能、2025年4月の省エネ基準適合義務で最低水準は法定化。開示の仮説H-RED-E-08へ縮約。

## 3. 転用（入出）
- 出：X-RED-E-003（→MJD supported）、X-RED-E-004（→MEC not_applicable）、X-RED-E-005（→MEC refuted）、X-RED-E-006（→MEC partially_supported）。
- 入：X-RED-E-001（H-MEC-E-01、partially_supported）、X-RED-E-007（H-MEC-E-04、partially_supported）、X-RED-E-008（H-MEC-E-02、proposed：H-RED-E-10、東武グループFY2026のScope2を2027年に判定）。

## 4. 反例
K-RED-E-003（MECで発見、本社仮説へ返却）、K-RED-E-007。

## 5. 未検証・残課題
建設業許可の許可業種（国交省検索の手動閲覧が必要）、PM管理受託物件の修繕工事の請負主体、東京都制度・CDPでの個社データ、東武グループのScope3カテゴリー内訳、PCF新規分譲（2025年4月以降確認分）の数値表示、東武エネルギーマネジメント・東武ビルマネジメントの一次資料。改訂版H-RED-E-06〜08と新規H-RED-E-09・10は本タスクでは未検証。
