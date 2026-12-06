# 電源開発（J-POWER）｜エネルギー・制御・運用・計測

状態：W1収集・査読済（JPOWER-equipment-W1）

## 収集計画・探索範囲
問い：発電・揚水・送変電のエネルギー量、排出、設備投資配分、運用制御・計測がどう開示されるか。

## 資料ID・全文査読範囲・取得不能資料
S-JPOWER-E-002・S-JPOWER-E-003（全文）、有報S-JPOWER-E-001（部分）、S-JPOWER-E-007・S-JPOWER-E-016・S-JPOWER-E-013。取得不能：gBizINFO API（HTTP500）、企業サイトの技術開発ページ（corp/technology、bs/field/envi_eng等は404）、統合報告書本編PDF（URL未特定）、国会会議録API（民営化関連検索0件）。WebFetchは使用せずcurl/EDINET/企業公開ページで代替した。

## 確認した事実（C-ID）
- C-JPOWER-E-006：FY2024設備投資と改良工事費
- C-JPOWER-E-007：研究開発費70億円
- C-JPOWER-E-008：設備構成
- C-JPOWER-E-018：FY2025 GHG
- C-JPOWER-E-019：揚水動力のScope2計上
- C-JPOWER-E-020：発電・石炭使用
- C-JPOWER-E-021：Scope3カテゴリ11は石炭販売
- C-JPOWER-E-038：GX-ETS等
- C-JPOWER-E-040：送変電設備
- C-JPOWER-E-044：揚水境界の試算
- C-JPOWER-E-045：原単位横ばい
- 指標：M-JPOWER-E-009、M-JPOWER-E-010、M-JPOWER-E-011、M-JPOWER-E-012、M-JPOWER-E-013、M-JPOWER-E-006、M-JPOWER-E-007、M-JPOWER-E-008、M-JPOWER-E-016、M-JPOWER-E-017

## 独立知見・考察（共有前スナップショット）
エネルギーは「燃料→発電→系統→揚水」の流れで、揚水は電力をポンプ動力として消費し貯蔵する容量要素に相当する。排出算定境界の変更（FY2025）は、同一物理現象が会計上の主体を変えると指標が跳ねることを示す。資本配分は既存設備改良71,023百万円と移行投資の併存。制御・BEMS・計測の個別開示は今回確認できず、運用のデジタル化は採用ページ（DX・AI）レベルに留まる。

## 仮説（H-ID）・反証条件
H-JPOWER-E-02・H-JPOWER-E-03

## 検証（V-ID）・反例
W2以降で実施（本W1では他社・共有仮説を参照していない）。

## 未確認事項・次の調査
送電端効率、所内率、揚水効率、系統運用制御の組織、BEMS、省エネ法定期報告の原資料（エネルギー使用量・原単位）。

## 結論・適用範囲 (暫定)
発電・揚水エネルギーは直接、建築エネルギー管理は未確認。
