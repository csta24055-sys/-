# 修正記録｜MEC｜equipment

- 対象：reports/equipment/13_MEC.md（W5草稿）→ W7修正版
- 修正タスク：MEC-equipment-W7FIX（名前空間 MEC-EF、2026-12-06）
- 監査記録：audit/reviews/equipment_MEC.md（AUDIT-equipment-B5-W7、needs_fix：major 1・minor 3）
- 再取得した原本：高砂熱学工業 第146期有報（EDINET S100YDOU、pdftotext、p.35 ④手持工事高）。丸の内熱供給の公式サイト（トップ、事業内容 大手町、地球温暖化対策の実績報告書、環境レポート2026 PDF。いずれもHTTP 200）。
- 構造モデル（companies/MEC/equipment/models/README.md）は変更していない。熱層の運転主体と新築ビルの接続はモデルの前提（熱源層の運転主体＝丸の内熱供給）と一致し、変数・関係の変更は要らない。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-EQU-MEC-01 | major | 正本台帳のC-TAKASAGO-E-020（丸の内熱供給発注のTorch Towerプラント新設工事、2028年3月完成予定）を見落とし、Torch TowerのDHC接続を「公開資料で確認できず」、H-RED-E-11予測1を「未判定」としていた | 別記録V-MEC-EF-001（supports、予測1：DHC接続は確認・熱源方式は未確認）を登録。§最新年度・現況（観測）、§事業価値・都市/施設との接続（考察）、§仮説・検証・反例（仮説表、保留中仮説の検証結果、新設「W7修正での再検証」）、§条件付き将来像（シナリオA）、§結論（第1項）、§出典（主な限界）を「DHC接続は確認、熱源方式は未確認」に改めた | C-TAKASAGO-E-020、C-MEC-EF-001、V-MEC-EF-001。S-TAKASAGO-E-001 p.35（EDINET S100YDOU再取得、「丸の内熱供給(株) 大手町地域（仮称）Torch Towerプラント新設工事 2028年３月」を確認） | fixed |
| AUD-EQU-MEC-02 | minor | 知見2の「総排出削減の88.4%が機械的に連動」に、算定式が未確認のカテゴリー13（7.1ポイント）が含まれていた | §WLC・LCA・LCC（観測）と§知見と考察 知見2を、算定式で連動を確認できるScope2＋カテゴリー11の約81.3%と、推定にとどまるカテゴリー13に分けて記述。§出典（主な限界）に追記 | C-RED-E-004（limitations：カテゴリー13の算定式は未確認）、S-MEC-E-005 カテゴリー11計算式 | fixed |
| AUD-EQU-MEC-03 | minor | 結論・知見1で推定（ガス燃焼の過半）・不在確認（電気集塵・クリーンルーム非関連、統合報告書2026に電化記述なし）の限定語が落ちていた | §知見と考察 知見1、§結論（第2・第5項）に「推定される（2021年公表ガス量と発熱量の仮定）」「確認した範囲（3文書の語句検索、うち統合報告書2026は部分取得）では」を付記。§熱環境・エネルギー・制御（考察）と保留中仮説の検証結果のH-RED-E-11を「抽出テキストに」「画像内の文字は検索対象外」に改めた。運転主体の2025年度CO2（73,358t、グループScope1の約73%）を規模の整合として補足し、境界未調整を明記 | C-RED-E-005、M-RED-E-037、C-MEC-E-040、C-MEC-ER-007、C-MEC-EF-002、C-MEC-EF-003 | fixed |
| AUD-EQU-MEC-04 | minor | 限界に「丸の内熱供給の公式サイトは接続できなかった（W1B）」とあり、同社ドメインのPDF（S-MEC-E2-017、full）取得済みの事実や取得できなかった範囲が区別されていなかった | 公式サイトを再取得（2026-12-06、HTTP 200）し、環境レポート2026（S-MEC-EF-001）と事業内容（大手町）（S-MEC-EF-002）を登録・査読。§熱環境・エネルギー・制御（観測・限界）と§出典（主な限界）を、W1Bの不接続・取得済みPDF・W7での取得範囲・なお未記載の項目（燃料使用量・排出係数・算定方法）に分けて記述。§事業価値（大手町地域の網）にも反映 | S-MEC-EF-001（R-MEC-EF-001）、S-MEC-EF-002（R-MEC-EF-002）、C-MEC-EF-002、C-MEC-EF-004、M-MEC-EF-001〜006、S-MEC-E2-017 | fixed |
| （W6V反映） | — | 仮説表でH-MEC-ER-01・02を「未検証」、H-TOBU_REAL_ESTATE-ER-01をV-MEC-ER-008 supportsのみとしていた | §仮説・検証・反例の仮説表・未検証欄・保留中仮説の検証結果に、V-VAL-E-049・050（inconclusive、判定期日）、V-VAL-E-011（mixed、野村不動産の別経路）、K-OBAYASHI-ER-001（活動量項）を反映 | shared/models/equipment_w6_validation.md、V-VAL-E-011、V-VAL-E-049、V-VAL-E-050、K-OBAYASHI-ER-001 | fixed |
