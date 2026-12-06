# 電源開発（J-POWER）｜設備・環境工学｜検証記録
検証者：XFER-equipment-PWR-W2（opus/high）。対象はW1候補H-JPOWER-E-01〜04。

## 1. 検証と判定
- **V-PWR-E-012（H-JPOWER-E-01：contradicts）**：予測の自己整合検査で、引用元のFY2025にNOx原単位0.47→0.34（-28%）、SOx 0.21→0.15（-29%）となり「0.2倍を超えて増減しない」が不成立。石炭1t当たりNOx 1.51→1.08 kg/t、SOx 0.66→0.50で、石炭使用量（+1.5%）では説明できない段差（C-PWR-E-014、RUN-PWR-E-05）。未使用期間FY2022（統合報告書2023補足、S-PWR-E-012）の石炭灰有効利用率95.8%は予測範囲92〜95%の外（反証条件97%は超えない、C-PWR-E-015）。ばいじん0.01 g/kWhは成立。→ H-PWR-E-10（段差の持続を事前予測）。
- **V-PWR-E-013（H-JPOWER-E-02：supports）**：国内CO2/石炭使用量は2.684（FY2022、未使用）・2.640・2.659・2.616（CV 0.95%）。ただし炭素含有による恒等式に近く情報量は小さい。原単位±3%は0.67〜0.68（FY2023〜25）で成立、FY2022は定義差で比較不能。GX-ETS後の資本配分予測は未到来（FY2025設備投資は188,576百万円へ増加、C-PWR-E-012）。
- **V-PWR-E-014（H-JPOWER-E-03：supports）**：揚水除外10万tは前年14万t比-28.6%で±30%の内側（マーケット基準-21%）だが境界付近（C-PWR-E-016）。関西電力への転用で、垂直統合会社は揚水動力を自社発受電の控除として内部処理（C-PWR-E-017）し、卸電気事業者固有の境界問題と判明（X-PWR-E-009）。同一資料内の算術で独立データではない。
- **V-PWR-E-015（H-JPOWER-E-04：supports）**：J-STAGE所属検索で電源開発の空調関連文献比率1.3%（15/1,140）は東京電力15.0%・関西電力14.9%・中部電力18.0%より一桁低い（C-PWR-E-006）。競合説明（需要側事業の有無）で差を説明でき、職務設計（プラント一体型ローテーション）は未検証。

## 2. 転用（入出）
- 出：X-PWR-E-009（H-JPOWER-E-03→KEPCO：not_applicable）、X-PWR-E-010（H-JPOWER-E-01→TEPCO：not_applicable）、X-PWR-E-011（→CHUBU：not_applicable）、X-PWR-E-012（→KEPCO：proposed）、X-PWR-E-021（H-JPOWER-E-04→TEPCO：refuted）。
- 入：X-PWR-E-003（H-CHUBU-E-01→JPOWER：not_applicable）、X-PWR-E-006（H-KEPCO-E-02→JPOWER：partially_supported）、X-PWR-E-013（H-KEPCO-E-03→JPOWER：supported、資本財/設備投資比一定、C-PWR-E-013）、X-PWR-E-016（H-CHUBU-E-03→JPOWER：refuted、送変電21.8〜23.5%）。

## 3. 反例
K-PWR-E-008（FY2025のNOx・SOxの段差、FY2022の灰利用95.8%）。return_tasks＝JPOWER-equipment-validation。

## 4. 未検証・欠測
発電所別のNOx・SOx（松島の寄与の分解）、FY2019〜2021の環境データ（rep2020〜2022の補足PDFは404）、揚水動力電力量の時系列、採用要項・組織図（H-JPOWER-E-04のローテーション部分）、GX-ETS本格稼働後（FY2026〜）の投資配分。
