# 証拠パック｜SANKI｜equipment（正本台帳からの自動生成・引用は各レコードIDで行う）

## 法人同定

```json
{
 "status": "verified",
 "legal_name": "三機工業株式会社",
 "legal_name_en": "SANKI ENGINEERING CO., LTD.",
 "corporate_number": null,
 "securities_code": "1961",
 "listed": true,
 "established": "1949-08（旧三機工業の第二会社として設立、創立は1925年とされる）",
 "headquarters": "東京都中央区明石町8-1",
 "boundaries": [
  {
   "period": "1925〜1949",
   "entity": "旧三機工業株式会社",
   "relation": "predecessor",
   "scope_note": "1943年に東洋鋼材が合併し商号変更との二次情報あり（未確認）",
   "source_ids": [
    "S-SANKI-G-001",
    "S-SANKI-G-007"
   ]
  },
  {
   "period": "1949-08〜現在",
   "entity": "三機工業株式会社",
   "relation": "self",
   "scope_note": "連結子会社8社（2026年3月末）。2008年に東和興産を吸収合併、2010年に三機食品設備を吸収合併",
   "source_ids": [
    "S-SANKI-G-001"
   ]
  },
  {
   "period": "FY2010〜FY2025",
   "entity": "三機工業株式会社連結",
   "relation": "self",
   "scope_note": "J-GAAP連結。セグメント：建築設備・機械システム・環境システム・不動産（その他）。2026-05-01に1:3株式分割",
   "source_ids": [
    "S-SANKI-G-001",
    "S-SANKI-G-002",
    "S-SANKI-G-003"
   ]
  }
 ],
 "consolidation_notes": "連結と提出会社（単体）を区別。事業名称は旧『建設設備』から『建築設備』へ、『プラント設備』は機械・環境の総称として使用。三井系との境界：資本関係はなく（最大株主は信託・生保）、人的・歴史的接続のみ。搬送（機械システム）・水処理等（環境システム）は同一法人内の事業部で、別法人の境界ではない。法人番号は未確認。",
 "single_source_fields": [],
 "verification_issues": [],
 "source_ids": [
  "S-SANKI-G-001",
  "S-SANKI-G-002",
  "S-SANKI-G-007",
  "S-SANKI-E-001",
  "S-SANKI-E-002",
  "S-SANKI-E-003",
  "S-SANKI-E-005"
 ]
}
```

## 資料（27）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-017 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-12-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 1961.T (Sanki Engineering Co., Ltd.) | https://query1.finance.yahoo.com/v8/finance/chart/1961.T?range=max&interval=1mo&events=div,split |
| S-HVC-E-013 | document_index | IRBANK（二次集約） | None | 2008〜2026 | full |  | IRBANK 三機工業 有価証券報告書一覧（EDINET書類ID一覧） | https://irbank.net/E00107/edinet |
| S-HVC-E-014 | company_web | 三機工業株式会社 | None | 2026時点掲載 | full |  | 三機工業 サステナビリティ TCFD（2026年版ページ） | https://www.sanki.co.jp/sustainability/environment/tcfd/2026/ |
| S-HVC-E-016 | securities_report | 三機工業株式会社（EDINET提出） | 2013-06 | FY2012 (2012-04〜2013-03) | partial |  | 三機工業 有価証券報告書 第89期（2012年4月1日〜2013年3月31日）EDINET書類 S000DPUO | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S000DPUO.pdf |
| S-HVC-E-017 | securities_report | 三機工業株式会社（EDINET提出） | 2014-06 | FY2013 (2013-04〜2014-03) | partial |  | 三機工業 有価証券報告書 第90期（2013年4月1日〜2014年3月31日）EDINET書類 S1002BVO | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S1002BVO.pdf |
| S-HVC-E-018 | securities_report | 三機工業株式会社（EDINET提出） | 2016-06 | FY2015 (2015-04〜2016-03) | partial |  | 三機工業 有価証券報告書 第92期（2015年4月1日〜2016年3月31日）EDINET書類 S10082AL | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S10082AL.pdf |
| S-HVC-E-019 | securities_report | 三機工業株式会社（EDINET提出） | 2017-06 | FY2016 (2016-04〜2017-03) | partial | S-HVC-G-005 | 三機工業 有価証券報告書 第93期（2016年4月1日〜2017年3月31日）EDINET書類 S100AM49 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100AM49.pdf |
| S-HVC-E-020 | securities_report | 三機工業株式会社（EDINET提出） | 2018-06 | FY2017 (2017-04〜2018-03) | partial |  | 三機工業 有価証券報告書 第94期（2017年4月1日〜2018年3月31日）EDINET書類 S100DETC | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100DETC.pdf |
| S-HVC-E-021 | securities_report | 三機工業株式会社（EDINET提出） | 2019-06 | FY2018 (2018-04〜2019-03) | partial |  | 三機工業 有価証券報告書 第95期（2018年4月1日〜2019年3月31日）EDINET書類 S100G952 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100G952.pdf |
| S-HVC-E-022 | securities_report | 三機工業株式会社（EDINET提出） | 2020-06 | FY2019 (2019-04〜2020-03) | partial | S-SANKI-G-003 | 三機工業 有価証券報告書 第96期（2019年4月1日〜2020年3月31日）EDINET書類 S100IS9R | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100IS9R.pdf |
| S-HVC-E-023 | securities_report | 三機工業株式会社（EDINET提出） | 2021-06 | FY2020 (2020-04〜2021-03) | partial | S-HVC-G-006 | 三機工業 有価証券報告書 第97期（2020年4月1日〜2021年3月31日）EDINET書類 S100LKCW | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100LKCW.pdf |
| S-HVC-E-024 | securities_report | 三機工業株式会社（EDINET提出） | 2022-06 | FY2021 (2021-04〜2022-03) | partial | S-HVC-G-007 | 三機工業 有価証券報告書 第98期（2021年4月1日〜2022年3月31日）EDINET書類 S100OCLF | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100OCLF.pdf |
| S-HVC-E-025 | securities_report | 三機工業株式会社（EDINET提出） | 2023-06 | FY2022 (2022-04〜2023-03) | partial | S-HVC-G-008 | 三機工業 有価証券報告書 第99期（2022年4月1日〜2023年3月31日）EDINET書類 S100R2EJ | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100R2EJ.pdf |
| S-HVC-E-026 | securities_report | 三機工業株式会社（EDINET提出） | 2025-06 | FY2024 (2024-04〜2025-03) | partial |  | 三機工業 有価証券報告書 第101期（2024年4月1日〜2025年3月31日）EDINET書類 S100W3GT | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100W3GT.pdf |
| S-HVC-E-027 | securities_report | 三機工業株式会社（EDINET提出） | 2026-06 | FY2025 (2025-04〜2026-03) | partial | S-SANKI-G-001 | 三機工業 有価証券報告書 第102期（2025年4月1日〜2026年3月31日）EDINET書類 S100YH3A | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YH3A.pdf |
| S-HVC-E-031 | company_web | 三機工業株式会社 | None | 2020年度（基準）・2022〜2025年度 | full |  | 三機工業 脱炭素社会への貢献（2026年版ページ：温室効果ガス排出量データ・CO2削減提案実績） | https://www.sanki.co.jp/sustainability/environment/decarbonization/2026/ |
| S-SANKI-E-001 | securities_report | 三機工業株式会社（EDINET提出） | 2024 | FY2023 (2023-04〜2024-03) | partial |  | 三機工業 有価証券報告書 第100期（2023-04〜2024-03）EDINET書類 S100TP39 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100TP39.pdf |
| S-SANKI-E-002 | securities_report | 三機工業株式会社（EDINET提出） | 2015 | FY2014 (2014-04〜2015-03) | partial |  | 三機工業 有価証券報告書 第91期（2014-04〜2015-03）EDINET書類 S1005613 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S1005613.pdf |
| S-SANKI-E-003 | securities_report | EDINET DB（有報テキストの二次転載） | 2025 | FY2024 (2024-04〜2025-03) | partial |  | 三機工業 有価証券報告書 第101期（2024-04〜2025-03）全文テキスト（EDINET DB による転載ミラー） | https://edinetdb.jp/company/E00107/text?fy=2025 |
| S-SANKI-E-004 | other | EDINET DB（二次集約・要約） | 2026 | FY2024〜FY2025（2025年版・2026年版統合報告書の要約） | partial |  | EDINET DB 三機工業 サステナビリティ（統合報告書要約・二次集約） | https://edinetdb.jp/company/E00107/sustainability/ |
| S-SANKI-E-005 | corporate_history | the-shashi.com（社史解説サイト） | None | 1925〜1943 | partial |  | 三機工業（1961）沿革 chapter-1（『三機工業三十五年史』1960等を典拠とする解説） | https://the-shashi.com/tse/1961/chapter-1/ |
| S-SANKI-E-006 | news | 日経BP SPECIAL（広告性は本文から断定不能） | 2025 | 2025頃（創立100周年） | partial |  | 日経BP SPECIAL 三機工業 空調ビジネス特集記事 | https://special.nikkeibp.co.jp/atclh/ONB/25/sanki0310/ |
| S-SANKI-E-007 | government | 東京都下水道局 | 2024-01-19 | 2024-01〜2047-03（DBO期間） | metadata_only |  | 東京都下水道局 森ヶ崎水再生センター消化ガス発電事業 優先交渉権者決定（検索結果の要約のみ。PDF取得はHTMLが返り失敗） | https://www.gesui.metro.tokyo.lg.jp/news/pdf/kosyosyakettei.pdf |
| S-SANKI-E-008 | recruitment | careermap（求人媒体） | None | 2028年卒向け等 | metadata_only |  | 三機工業株式会社 関西支社 求人（careermap。検索結果要約のみ） | https://www.careermap.jp/jobs/343405 |
| S-SANKI-E-009 | patent | ipforce（特許DB集約） | None | 2012〜2026 | metadata_only |  | 三機工業株式会社 特許出願人一覧（ipforce。検索結果要約のみ） | https://ipforce.jp/applicant-6902 |
| S-XE-004 | securities_report | ダイダン株式会社（EDINET） | 2023-06 | FY2021〜FY2022 | partial |  | ダイダン株式会社 有価証券報告書 第94期（2022年4月〜2023年3月）（EDINET S100R7D4） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100R7D4.pdf |
| S-XE-005 | securities_report | ダイダン株式会社（EDINET） | 2025-06 | FY2023〜FY2024 | partial |  | ダイダン株式会社 有価証券報告書 第96期（2024年4月〜2025年3月）（EDINET S100W6MU） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100W6MU.pdf |

## 査読記録の範囲と限界（28）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-SANKI-E-001 | S-SANKI-E-001 | partial | 連結財務諸表注記、リスク表全体、役員経歴、ガバナンス節は抜粋・grepのみ。Scope排出量の絶対値は該当節で確認できず。 |
| R-SANKI-E-002 | S-SANKI-E-002 | partial | 他節は未精読。役員経歴部は三井系金融機関出身の社外役員の存在確認にgrep使用のみ。 |
| R-SANKI-E-003 | S-SANKI-E-003 | partial | ミラーのため原本PDFとの照合未実施。全文ではない（約4.9万字）。数値は原本と照合要。 |
| R-SANKI-E-004 | S-SANKI-E-004 | partial | 二次集約・要約であり、絶対排出量（t-CO2e）は記載なし。2025年版と2026年版でCat11目標表現が不一致と要約側が指摘。原PDF未確認。 |
| R-SANKI-E-005 | S-SANKI-E-005 | excerpt | WebFetchの要約出力を利用。社史の原本は未確認。1949年再建整備の詳細は当ページに記載なし。電気集じん・クリーン分野の記述なし。 |
| R-SANKI-E-006 | S-SANKI-E-006 | excerpt | 広告記事の可能性（明記なし）。掲載日は本文になくURLからの推測。発信は自社寄り。 |
| R-SANKI-E-007 | S-SANKI-E-007 | metadata | curlでPDFを取得したがHTML（非PDF）が返り本文未読。数値は要約経由のため未検証。 |
| R-SANKI-E-008 | S-SANKI-E-008 | metadata | 求人票本文未開封。個人情報なし。 |
| R-SANKI-E-009 | S-SANKI-E-009 | metadata | 一覧ページ未開封。電気集じん関連の出願は確認できず（未確認≠無）。 |
| R-HVC-E-012 | S-HVC-E-016 | partial | 全文は未通読。GHG実績値は画像で抽出不能（FY2025）。 |
| R-HVC-E-013 | S-HVC-E-017 | partial | 全文は未通読。GHG実績値は画像で抽出不能（FY2025）。 |
| R-HVC-E-014 | S-HVC-E-018 | partial | 全文は未通読。GHG実績値は画像で抽出不能（FY2025）。 |
| R-HVC-E-015 | S-HVC-E-019 | partial | 全文は未通読。GHG実績値は画像で抽出不能（FY2025）。 |
| R-HVC-E-016 | S-HVC-E-020 | partial | 全文は未通読。GHG実績値は画像で抽出不能（FY2025）。 |
| R-HVC-E-017 | S-HVC-E-021 | partial | 全文は未通読。GHG実績値は画像で抽出不能（FY2025）。 |
| R-HVC-E-018 | S-HVC-E-022 | partial | 全文は未通読。GHG実績値は画像で抽出不能（FY2025）。 |
| R-HVC-E-019 | S-HVC-E-023 | partial | 全文は未通読。GHG実績値は画像で抽出不能（FY2025）。 |
| R-HVC-E-020 | S-HVC-E-024 | partial | 全文は未通読。GHG実績値は画像で抽出不能（FY2025）。 |
| R-HVC-E-021 | S-HVC-E-025 | partial | 全文は未通読。GHG実績値は画像で抽出不能（FY2025）。 |
| R-HVC-E-022 | S-HVC-E-026 | partial | 全文は未通読。GHG実績値は画像で抽出不能（FY2025）。 |
| R-HVC-E-023 | S-HVC-E-027 | partial | 全文は未通読。GHG実績値は画像で抽出不能（FY2025）。 |
| R-HVC-E-032 | S-HVC-E-013 | full | 自社/行政ウェブページ。版更新で内容が変わり得る（取得日2026-12-06）。 |
| R-HVC-E-033 | S-HVC-E-014 | full | 自社/行政ウェブページ。版更新で内容が変わり得る（取得日2026-12-06）。 |
| R-HVC-E-035 | S-HVC-E-031 | full | 自社/行政ウェブページ。版更新で内容が変わり得る（取得日2026-12-06）。 |
| R-HVC-E-039 | S-SANKI-E-001 | partial | 該当箇所のみ。 |
| R-HVC-E-040 | S-SANKI-E-002 | partial | 該当箇所のみ。 |
| R-XE-023 | S-XE-004 | partial | 提出会社の数量と連結の利益率を組み合わせている。 |
| R-XE-024 | S-XE-005 | partial | FY2025（第97期）未取得のため、H-HVC-E-01予測1（FY2022→FY2025）はFY2024までの部分検証。 |

## 主張（48）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-SANKI-E-001 | fact | 1925 | connections,people_roles | 三機工業は1925年に三井物産機械部を母体とする別会社として創立された（三井物産が直接工事を行う制約を避けた構成と説明される）。 | S-SANKI-E-005@chapter-1(support); S-SANKI-E-006@事業紹介(support) | 両資料とも二次。創立当時の三井物産の出資比率は未確認。 |
| C-SANKI-E-002 | fact | 1943〜1949 | connections | 現在の三機工業株式会社は1949年8月に企業再建整備法に基づき旧三機工業の第二会社として設立された新法人であり、1943年に東洋鋼材が旧三機工業を合併して商号を三機工業とした経緯がある。 | S-SANKI-E-001@p.4 【沿革】(support); S-SANKI-E-005@chapter-1(support) | 1949年再建整備の詳細（承継資産）は未確認。 |
| C-SANKI-E-003 | fact | 1950〜2022 | connections | 三機工業は1950年に東京証券取引所に上場し、2010年に大阪・名古屋の上場を廃止、2022年4月に東証プライム市場へ移行した。 | S-SANKI-E-001@p.4 【沿革】(support) | 証券コード1961はS-CORE-017（市場データ）側の記載に依拠。 |
| C-SANKI-E-004 | inference | 2024-03 | connections | 2024年3月末の大株主は信託銀行口、明治安田生命9.96%、三機共栄会5.90%、大樹生命5.72%、日本生命4.24%等で、三井系事業会社の筆頭株主は上位に見えず、三井系との関係は支配資本関係ではないと見られる。 | S-SANKI-E-001@【大株主の状況】(support) | 議決権ベース・グループ合算は未確認。三機共栄会の性格（協力会等）は未確認。 |
| C-SANKI-E-005 | fact | 2024-03 | connections | 三機工業は三井不動産株式（1,682,400株、帳簿2,771百万円）を、ビル空調衛生・電気工事の受注先として取引関係維持のため保有している（2024年3月末）。 | S-SANKI-E-001@政策保有株式表(support) | 政策保有は縮減方針（連結純資産の20%未満）下にある。 |
| C-SANKI-E-006 | fact | 2015 | connections,people_roles | 2015年3月の有報時点で社外取締役・社外監査役に三井生命・三井住友銀行・三井住友海上など三井系金融機関出身者が含まれ、メインバンクは三井住友銀行と記載される。 | S-SANKI-E-002@役員の状況・独立性記載(support) | 最新年度の役員構成は別途確認要。個人名は記録しない（公職役員は可だが本W1では不要）。 |
| C-SANKI-E-007 | fact | FY2023 | connections,people_roles | 2024年3月期の事業はセグメントとして建築設備（ビル空調衛生・産業空調・電気・ファシリティ）、機械システム（搬送）、環境システム（上下水・廃棄物）、不動産に分かれ、連結従業員2,659人のうち建築設備が1,814人を占める。 | S-SANKI-E-001@p.5-7 事業の内容・従業員の状況(support) | 空調以外の事業境界は有報分類に依る。 |
| C-SANKI-E-008 | fact | 2024-04 | connections | 2024年4月に環境システムの子会社が再編され、三機化工建設は三機グリーンテック、三機環境サービスは三機アクアテックに商号変更し、民間用水排水・化工機・汚泥再生事業は吸収分割で後者に承継された。 | S-SANKI-E-001@p.5 事業の内容（注）(support) | 再編の財務的効果は未確認。 |
| C-SANKI-E-009 | fact | 1971〜2024 | connections,thermal | 三機工業は1971年に熱供給事業子会社の苫小牧熱サービスを設立したが、同社は2024年6月に清算を結了した（2015年時点では非連結子会社）。 | S-SANKI-E-001@p.4 【沿革】(support); S-SANKI-E-002@【沿革】(support) | 地域冷暖房の事業実績・規模は未確認。現在は熱供給を直接事業にしていない可能性が高いが断定せず。 |
| C-SANKI-E-010 | fact | FY2014〜FY2024 | energy,hvac_air | 研究開発費は連結で2014年度1,014百万円、2023年度1,531百万円、2024年度2,089百万円と増加し、セグメント別には区分されない。 | S-SANKI-E-002@【研究開発活動】(support); S-SANKI-E-001@p.35(support); S-SANKI-E-003@研究開発活動(support) | 2024年度値は二次ミラー。売上比は約0.4%（2023）〜0.8%（2024）で計算上の値。 |
| C-SANKI-E-011 | fact | FY2014 | thermal,hvac_air,energy | 2014年度の研究開発成果には、ベッド周りのドラフト低減を狙う病院向け空調MEDIFORT、データセンタ向け高発熱サーバ冷却装置「フロントエア」、未利用排熱を搬送するトランスヒートコンテナ（環境省委託）が含まれる。 | S-SANKI-E-002@p.15 【研究開発活動】(support) | 実装件数・売上寄与は未確認。 |
| C-SANKI-E-012 | fact | FY2023 | hvac_air,people_roles | 2023年度に自律走行型風量測定ロボットを開発し、試運転調整の風量測定・帳票作成の工数を約75%削減したと自社が記載している（測定箇所1,000か所超の超高層ビルでも夜間測定可）。 | S-SANKI-E-001@p.35 【研究開発活動】(support); S-SANKI-E-006@技術(support) | 75%は自社申告で第三者検証なし。独立性は低く、加算しない。 |
| C-SANKI-E-013 | fact | FY2024 | hvac_air,thermal,energy | 2024年度に、クリーンルーム向け広範囲対応温度成層型空調システム「BroDOUP」を三機テクノセンター内で開発し、コアンダ効果で冷風を床上0〜2m程度に供給する方式で、関連特許6件を取得済みと記載している。 | S-SANKI-E-003@研究開発活動(1)(support) | 省エネ効果・清浄度クラスの数値は未取得。 |
| C-SANKI-E-014 | fact | 2025-05 | hvac_air,thermal | 三機工業は2025年5月からマイナス80℃露点クラスの極低湿度環境試験室を三機テクノセンターで本格運用し、これまで同クラスの構築実績がなかったと自ら記している。 | S-SANKI-E-003@研究開発活動(2)(support) | 次世代電池向け需要を想定。受注実績は未確認。 |
| C-SANKI-E-015 | fact | FY2023 | hvac_air,connections | 2023年度の施策に、半導体・EV電池製造施設向け次世代クリーンルームの開発、設計本部の設置、大和プロダクトセンターでのクリーンルーム構築が挙げられている。 | S-SANKI-E-001@p.2x 当期の施策(support) | クリーン度クラス等の仕様は未確認。 |
| C-SANKI-E-016 | fact | FY2023 | hvac_air,connections | 提出会社の2023年度（2024年3月期）部門別で、産業空調の受注は87,605百万円（売上76,264百万円）、ビル空調衛生は受注46,624百万円（売上55,195百万円）であり、受注は産業空調がビル空調衛生を大きく上回った。 | S-SANKI-E-001@部門別受注高・売上高表(support) | 単年の差であり年度間変動が大きい可能性。前年度は受注69,987（ビル）対75,548（産業）。 |
| C-SANKI-E-017 | fact | FY2023 | people_roles,connections | 事業等のリスクには、半導体やEV電池製造の大規模施設計画の続出に伴い施工要員と協力会社工事量が逼迫し、資機材価格・労務費上昇と技術者不足が業績に影響する可能性が記載されている。 | S-SANKI-E-001@【事業等のリスク】/p.12(support); S-SANKI-E-001@p.12 建築設備事業の課題(support) | 同一資料内の2箇所で独立加算しない。 |
| C-SANKI-E-018 | fact | FY2024 | energy,connections | 2024年度の連結売上高は253,136百万円（前期比+14.1%）、売上総利益率は18.8%（前期15.6%）で、中計Phase3最終年度目標（売上2,200億円・経常120億円）を1年前倒しで超過達成し、ROEは16.3%、年間配当は165円となった。 | S-SANKI-E-003@MD&A(support); S-SANKI-E-001@p.9-11 目標値(context) | 粗利率上昇の要因分解（案件ミックス・価格転嫁・採算改善）は未確認。 |
| C-SANKI-E-019 | fact | 2020〜2050 | wlc,energy | グループは2030年までにScope1,2、2050年までにScope1,2,3のカーボンニュートラルを宣言し、2025年にScope1,2を2020年度比40%削減、Scope3を同10%削減する中計目標を掲げた。 | S-SANKI-E-001@p.9, p.22 気候指標と目標(support) | 絶対排出量・算定境界は有報該当節で未確認。 |
| C-SANKI-E-020 | fact | FY2024〜FY2025 | wlc,energy | 統合報告書要約によれば、Scope1,2は2020年度比で2024年度41%減、2025年度53%減、Scope3は2024年度52%減、2025年度62%減とされ、Category11（販売製品の使用）がScope3の約8割を占める。 | S-SANKI-E-004@Scope1,2,3・Cat11(support) | 絶対排出量（t-CO2e）、算定方法、電力排出係数の扱いは未確認。 |
| C-SANKI-E-021 | fact | FY2024〜FY2025 | wlc | Category11の目標表現が2025年版（2030年に納入設備の排出削減量を2021〜23年度平均比21%増）と2026年版（毎年3%増）で異なると二次要約が指摘しており、指標定義が年版間で変化している可能性がある。 | S-SANKI-E-004@Category11 target(support) | 原PDF未確認。変更理由は未確認。 |
| C-SANKI-E-022 | inference | FY2025 | wlc | Scope3の6割超削減は、Cat11が約8割を占める構造を踏まえると、販売製品の使用段階の算定前提（使用年数、電力排出係数、製品構成）の影響を強く受けている可能性がある。ただし根拠となる算定資料は未確認である。 | S-SANKI-E-004@Scope3削減率とCat11比率(context) | 物理的な排出量減少と算定上の変動を区別できない。仮説として扱う。 |
| C-SANKI-E-023 | fact | FY2024〜FY2025 | energy,wlc | 統合報告書要約は、顧客分の累計CO2削減量が約43万トン（2025年版）・約48万トン（2026年3月時点、2026年版）、SANKI YOUエコ貢献ポイント制度の2024年度実績が受注311件・削減67,556トンと記す。 | S-SANKI-E-004@累計CO2削減量(support) | 削減量は設計値か実績値か未確認。運用段階の実測検証は未確認。 |
| C-SANKI-E-024 | fact | FY2023 | energy | 2023年度に自社施設で自己託送を用いた太陽光発電PPA事業の運用を開始し、CDP気候変動Aリストに2年連続で選定されたと有報に記載されている。 | S-SANKI-E-001@p.10 グループ全体の取り組み(support) | 発電容量・削減量は未確認。 |
| C-SANKI-E-025 | fact | 2024〜2047 | connections,energy | 東京都下水道局の森ヶ崎水再生センター消化ガス発電事業で、三機工業は2024年1月に優先交渉権者に選定され、DBO方式（設計・建設は2027年3月末まで、維持管理運営は2027年4月〜2047年3月）、年間約3,200万kWh・約1万t-CO2/年削減の推計とされる。有報にも基本協定・基本契約締結が記載される。 | S-SANKI-E-007@検索結果要約(support); S-SANKI-E-001@p.2x 環境システム事業の施策(support) | 数値は検索要約経由で未検証。契約金額・SPCの有無は未確認。 |
| C-SANKI-E-026 | fact | FY2023 | connections,energy | 環境システム事業の事業提案にDBO方式（設計・建設と運営・維持管理の一括委託）による温室効果ガス削減が挙げられており、空調以外の領域で運転・保守を含む長期契約が成立している。 | S-SANKI-E-001@p.12 事業別(support) | 空調分野でのDBO/ESCO類似契約は未確認。 |
| C-SANKI-E-027 | fact | FY2023〜FY2024 | people_roles | 提出会社の従業員は2024年3月末2,100人（平均42.3歳・勤続17.9年）、2025年3月末2,102人（43.0歳・18.2年）で、建築設備事業が1,535人／1,524人を占める。 | S-SANKI-E-001@p.7 従業員の状況(support); S-SANKI-E-003@従業員の状況(support) | 職種別（設計・施工管理・研究）人数は未確認。 |
| C-SANKI-E-028 | fact | 2025-03 | people_roles | 2025年3月時点の「業務上必要とする資格」の取得数は3,250で、2028年3月目標は3,575であり、役職者平均年齢（課長46.9歳・部長52.6歳・統括部長54.6歳）は目標（45.8/50.2/53.5歳）より高い。 | S-SANKI-E-003@人財KPI(support) | 建築設備士・管工事施工管理技士等の内訳は未確認。資格400種類以上と要約にあるのみ。 |
| C-SANKI-E-029 | fact | 1982〜2025 | people_roles,hvac_air | 技術研究所は1982年に大和市に建設され、2018年10月に総合研修・研究施設「三機テクノセンター」を建設し、同施設の改修・更新が2023・2024年度の主な設備投資（1,694百万円・1,453百万円）であった。 | S-SANKI-E-001@p.4, p.35 設備投資(support); S-SANKI-E-003@設備投資等の概要(support) | 研究と研修が同一施設で、技術伝承の制度設計は未確認。 |
| C-SANKI-E-030 | fact | FY2023〜FY2024 | people_roles | 2023年度に設計本部、2024年度にエンジニアリング推進本部を設置し、物件の大型化・特殊物件に全社横断で対応する体制とした。 | S-SANKI-E-001@p.2x 当期の施策(support); S-SANKI-E-003@MD&A施策(support) | 権限範囲・人数は未確認。 |
| C-SANKI-E-031 | fact | FY2023 | people_roles,connections | 提出会社が受注した設備工事の一部は三機テクノサポート（建築設備）、三機産業設備（機械）等の100%子会社が施工し、有報の関係内容に記載される。 | S-SANKI-E-001@p.6 関係会社の状況(support) | 施工分担比率は未確認。協力会社（外注）構造は別途確認要。 |
| C-SANKI-E-032 | fact | 2025 | people_roles | 三機テクノセンターの研修施設は協力会社・顧客・自治体にも開放され年間20〜30件を受け入れ、宿泊100人以上、約2,000m2の技術・技能エリアを持つと自社寄り記事が述べ、「人の三井」の理念を継承すると説明する。 | S-SANKI-E-006@人材・組織(support) | 広告性の有無不明。実際の受講人数は未確認。 |
| C-SANKI-E-033 | fact | 2028年卒向け | people_roles | 求人媒体の要約では新卒の技術系総合職に施工管理・設計・営業・研究開発等の区分があり、施工管理は施工図作成・材料発注・現場段取り・試運転を担当する内容とされるが、求人票本文は未開封である。 | S-SANKI-E-008@検索結果要約(support) | 個人情報なし。職種別配属比率は未確認。 |
| C-SANKI-E-034 | fact | FY2023 | people_roles | 提出会社の管理職に占める女性比率は2.4%（2024年3月期）、男性育休取得率90.0%、男女賃金差異（全労働者）61.4%と記載される。 | S-SANKI-E-001@p.8 従業員の状況(4)(support) | 建設・設備職の構成比の影響が主因と有報が説明。 |
| C-SANKI-E-035 | fact | FY2014〜FY2023 | connections,thermal | 2014年度および2023年度の有報には空調・換気・熱源の研究成果に加え、データセンタ向け冷却（2014）と、データセンタ・半導体・EV電池投資が堅調との市場認識（2023）が記載されるが、データセンタ案件の受注額内訳は未確認である。 | S-SANKI-E-002@p.15 R&D(support); S-SANKI-E-001@p.12 建築設備事業(support) | データセンタの接続度は『間接〜潜在』にとどまり売上寄与は未確認。 |
| C-SANKI-E-036 | fact | FY2023〜FY2024 | connections | 不動産事業は三機大和ビル・守山SC・高槻HCなど保有賃貸資産が中心で、従業員は4〜5人、研究開発は特段行われておらず、設備事業との技術的接続は確認できない（非関連寄り）。 | S-SANKI-E-001@p.35-36 設備の状況・不動産事業(support); S-SANKI-E-003@不動産事業(context) | 賃貸資産の省エネ性能・保有目的の詳細は未確認。 |
| C-SANKI-E-037 | fact | FY2023 | wlc,hvac_air,connections | 有報（第100期）の確認範囲では、ホールライフカーボン、LCA、ZEB、電気集じん、地域冷暖房の語は事業説明・R&Dに見当たらず、これらは自社事業としては確認できなかった（未確認であり存在しない証明ではない）。 | S-SANKI-E-001@全文grep（ZEB/LCA/ホールライフ/集じん/地域冷暖房）(context) | 統合報告書・技報・案件事例ページは未精読のためWLC/ZEB実績の有無は未確定。 |
| C-SANKI-E-038 | fact | FY2012 | connections,energy | 2012年度に当期純損失4,992百万円（ROE-6.4%）を計上し、2005年末〜2012年8月に月次株価の最大下落が約-66%（二次データ）となったが、当時の原因は未確認である。 | S-SANKI-E-002@p.2 主要経営指標(support); S-CORE-017@summary.csv(context) | 損失原因（工事採算悪化か、評価損か）は未確認。 |
| C-SANKI-E-039 | fact | FY2022〜FY2024 | energy,connections | 2024年度の成長投資累計107億円は人的投資・IT投資・省エネ設備投資等に充てられたが、うち省エネ設備投資の金額は未確認であり、空調分野でのESCOや自社保有設備型の投資は有報では確認できない。 | S-SANKI-E-003@MD&A(support) | 内訳が開示されていない。 |
| C-HVC-E-005 | fact | FY2011〜FY2025 | hvac_air,connections | 三機工業（提出会社）の完成工事高に対する産業空調売上の比率はFY2011 27.2%→FY2018 38.0%→FY2023 39.2%→FY2025 39.6%で、完成工事総利益率はFY2011 11.1%→FY2014 9.0%→FY2023 14.7%→FY2025 22.0%。FY2023→FY2025は比率がほぼ横ばい（+0.4pt）のまま粗利率が+7.3pt上昇した。 | S-HVC-E-016@提出会社 部門別受注高・売上高表および提出会社PL(support); S-HVC-E-017@提出会社 部門別受注高・売上高表および提出会社PL(support); S-SANKI-E-001@提出会社 部門別受注高・売上高表および提出会社PL(support); S-HVC-E-026@提出会社 部門別受注高・売上高表および提出会社PL(support); S-HVC-E-027@提出会社 部門別受注高・売上高表および提出会社PL(support) | 産業空調は部門表の売上高、分母は個別PLの完成工事高（プラント設備含む）。 |
| C-HVC-E-007 | fact | FY2016〜FY2018 | people_roles | 三機工業（提出会社）はFY2016→FY2018に従業員数が1,933人→1,967人（+1.8%）とほぼ横ばいで繰越高が3期連続増加したが、完成工事高は149,053→190,256百万円（+27.6%）と受注高（+25.5%）と同率以上に伸び、完成工事総利益は+44%増加した。FY2018単年の従業員1人当たり完成工事高は+27.1%。 | S-HVC-E-019@提出会社 部門別受注高・売上高表および提出会社PL・主要な経営指標等の推移(support); S-HVC-E-020@提出会社 部門別受注高・売上高表および提出会社PL(support); S-HVC-E-021@提出会社 部門別受注高・売上高表および提出会社PL・主要な経営指標等の推移(support) | 協力会社の工事量は非開示。従業員数は単体。 |
| C-HVC-E-008 | fact | FY2015〜FY2025 | people_roles | 三機工業では従業員横ばい（±2%）かつ繰越高増加の2年窓のうち、FY2020→FY2022（受注+19.2%、売上+0.1%）とFY2023→FY2025（受注+29.4%、売上+13.2%）は売上が受注に遅れたが、FY2022→FY2024は売上+33.3%が受注+13.1%を上回った。繰越高/完成工事高はFY2015 0.60年→FY2025 1.04年に上昇した。 | S-HVC-E-023@提出会社 部門別受注高・売上高表および提出会社PL(support); S-HVC-E-025@提出会社 部門別受注高・売上高表および提出会社PL(support); S-HVC-E-026@提出会社 部門別受注高・売上高表および提出会社PL(support); S-HVC-E-027@提出会社 部門別受注高・売上高表および提出会社PL(support) | 繰越高は不動産を除く全部門合計、売上は完成工事高。 |
| C-HVC-E-011 | fact | FY2025 | hvac_air,wlc | 三機工業のFY2025有報（2026-03期）の当期施策には、マイナス80℃露点クラスの極低湿度環境試験室の本格運用開始、GXスチール（NSCarbolex Neutral）の空調ダクト・配管への採用、ES Matrix社（マレーシア、半導体・データセンター向け電気通信設備）株式40%取得が記載されるが、極低湿度案件の受注実績の記載はない。 | S-HVC-E-027@【経営方針】当期の施策（建築設備事業）(support) | 受注の不記載は不存在の証明ではない（統合報告書等は未確認）。 |
| C-HVC-E-012 | fact | 2020〜2025年度 | wlc,energy | 三機工業グループのScope3は2020年度6,404,525→2022年度4,007,899→2023年度4,081,954→2024年度3,087,739→2025年度2,403,295 t-CO2で、カテゴリ11は6,027,209→1,911,064 t（-68%）、Scope3に占める比率は94.1%→79.5%に低下した。カテゴリ1（購入した製品・サービス）は349,779→469,438 t（+34%）。 | S-HVC-E-031@温室効果ガス排出量データ表(support); S-SANKI-E-004@Scope3・Cat11（二次要約）(support) | 算定方法・排出係数・使用年数の注記は未取得。2021年度値は表に無い。 |
| C-HVC-E-013 | fact | 2020〜2030 | wlc | 三機工業は2025年度策定の経営ビジョン「MIRAI 2030」でScope3を2030年に2020年度比25%削減と掲げる一方、自社公表の2025年度実績は2020年度比62%減であり、既に達成済みの水準を下回る目標が維持されている。 | S-HVC-E-027@気候関連 指標と目標(support); S-HVC-E-014@温室効果ガス削減目標(support); S-HVC-E-031@温室効果ガス排出量データ表(support) | 目標はSBT認定（2024年10月）に基づき基準年再計算を前提としない可能性がある。目標を据え置く理由は開示なし。 |
| C-HVC-E-014 | inference | 2020〜2025年度 | wlc,energy | 三機工業のCat11を売上（連結）で割った原単位は2020→2025年度に-76%（対数差-1.44）で、売上量は+34%。電力排出係数が30%低下したと仮定しても原単位低下の約25%しか説明できない（10%低下なら約7%）。カテゴリ1は売上とほぼ同率（+34%）で増え、金額ベース算定と整合する（RUN-HVC-E-04）。 | S-HVC-E-031@温室効果ガス排出量データ表(support); S-HVC-E-027@主要な経営指標等の推移(support); S-HVC-E-023@主要な経営指標等の推移(support) | 排出係数の実測値は取得しておらず10/20/30%は感度仮定。Cat11は引渡設備の生涯排出であり売上は代理変数。 |
| C-HVC-E-020 | fact | 2013-03〜2026-03 | connections | 三機工業の大株主上位10位に三井系事業会社は、2013年3月末（三井生命9.00%が筆頭、明治安田8.06%、日本生命7.84%、三機共栄会3.68%）にも2026年3月末（信託口10.84%、明治安田9.90%、三機共栄会6.02%、大樹生命5.70%、日本生命4.23%）にも現れない。三井不動産株式は2026年3月末に841,200株（前期1,682,400株から一部売却）で、相手方の当社株式保有は「無」と記載される。 | S-HVC-E-016@【大株主の状況】(support); S-HVC-E-027@【大株主の状況】・特定投資株式(support) | 三井生命は2016年に日本生命グループ入りし2019年に大樹生命へ改称（本検証では一次資料未確認の一般知識であり、判断には用いない）。 |
| C-HVC-E-024 | fact | FY2011〜FY2025 | connections | 三機工業（単体）のファシリティシステム部門の売上高はFY2011 3,127→FY2015 7,041→FY2018 10,284→FY2023 13,911→FY2025 12,655百万円で、完成工事高に対する比率は約2.4%→4.4%→5.4%→7.1%→5.7%。 | S-HVC-E-016@部門別表(support); S-HVC-E-018@部門別表(support); S-HVC-E-021@部門別表(support); S-SANKI-E-001@部門別表(support); S-HVC-E-027@部門別表(support) | 部門の業務内容（保守・FM・改修のどれか）は本検証で精査していない。高砂の「保守・メンテナンス」と定義が一致しない。 |

## 数値（189）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-065 | share_price_first_available_monthly_close | 2000-12-31 | 173.0 | JPY | listed share (ticker 1961.T) | S-CORE-017@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-066 | share_price_latest_monthly_close | 2026-12-04 | 2634.0 | JPY | listed share (ticker 1961.T) | S-CORE-017@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-067 | share_price_max_drawdown_monthly | 2005-12-31→2012-08-31 | -0.6605 | ratio | listed share (ticker 1961.T) | S-CORE-017@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-068 | share_price_cagr_ex_dividend | 2000-12-31〜2026-12-04 | 0.1107 | ratio/yr | listed share (ticker 1961.T) | S-CORE-017@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-SANKI-E-001 | net_sales | FY2023 (2023-04-01〜2024-03-31) | 221920 | 百万円 | 連結 | S-SANKI-E-001@p.3 経営指標表 | J-GAAP、原値、名目 |
| M-SANKI-E-002 | net_sales | FY2024 (2024-04-01〜2025-03-31) | 253136 | 百万円 | 連結 | S-SANKI-E-003@MD&A | J-GAAP、原値。二次ミラー |
| M-SANKI-E-003 | net_sales | FY2014 (2014-04-01〜2015-03-31) | 179598 | 百万円 | 連結 | S-SANKI-E-002@p.2 経営指標表 | J-GAAP、原値、名目 |
| M-SANKI-E-004 | orders_received | FY2024 (2024-04-01〜2025-03-31) | 264965 | 百万円 | 連結 | S-SANKI-E-003@MD&A | J-GAAP、二次ミラー |
| M-SANKI-E-005 | ordinary_income | FY2023 (2023-04-01〜2024-03-31) | 12750 | 百万円 | 連結 | S-SANKI-E-001@p.3 経営指標表 | J-GAAP、原値 |
| M-SANKI-E-006 | ordinary_income | FY2024 (2024-04-01〜2025-03-31) | 230 | 億円 | 連結 | S-SANKI-E-003@MD&A 億円表 | J-GAAP、億円単位表記（概数） |
| M-SANKI-E-007 | gross_margin_ratio | FY2024 (2024-04-01〜2025-03-31) | 18.8 | % | 連結 | S-SANKI-E-003@MD&A | 売上総利益率、前期15.6% |
| M-SANKI-E-008 | rd_expense | FY2014 (2014-04-01〜2015-03-31) | 1014 | 百万円 | 連結 | S-SANKI-E-002@p.15 研究開発活動 | 全社横断で総額のみ |
| M-SANKI-E-009 | rd_expense | FY2023 (2023-04-01〜2024-03-31) | 1531 | 百万円 | 連結 | S-SANKI-E-001@p.35 研究開発活動 | 全社横断で総額のみ |
| M-SANKI-E-010 | rd_expense | FY2024 (2024-04-01〜2025-03-31) | 2089 | 百万円 | 連結 | S-SANKI-E-003@研究開発活動 | 二次ミラー |
| M-SANKI-E-011 | capex | FY2023 (2023-04-01〜2024-03-31) | 1694 | 百万円 | 連結 | S-SANKI-E-001@設備投資等の概要 | 無形固定資産263百万円を含む |
| M-SANKI-E-012 | capex | FY2024 (2024-04-01〜2025-03-31) | 1453 | 百万円 | 連結 | S-SANKI-E-003@設備投資等の概要 | 無形固定資産368百万円を含む |
| M-SANKI-E-013 | employees_consolidated | 2024-03-31 | 2659 | 人 | 連結 | S-SANKI-E-001@p.7 従業員の状況 | 就業人員、臨時372人は外数 |
| M-SANKI-E-014 | employees_consolidated | 2025-03-31 | 2653 | 人 | 連結 | S-SANKI-E-003@人財KPI | 二次ミラー |
| M-SANKI-E-015 | employees_building_services_segment | 2024-03-31 | 1814 | 人 | 建築設備事業 | S-SANKI-E-001@p.7 | 就業人員 |
| M-SANKI-E-016 | employees_parent | 2025-03-31 | 2102 | 人 | 単体 | S-SANKI-E-003@従業員の状況 | 二次ミラー |
| M-SANKI-E-017 | average_age_parent | 2025-03-31 | 43.0 | 歳 | 単体 | S-SANKI-E-003@従業員の状況 | 二次ミラー |
| M-SANKI-E-018 | qualification_count_kpi | 2025-03 | 3250 | 件 | グループ | S-SANKI-E-003@人財KPI | 自社定義の業務上必要な資格の取得数。目標3,575（2028-03） |
| M-SANKI-E-019 | industrial_hvac_orders_parent | FY2023 (2023-04-01〜2024-03-31) | 87605 | 百万円 | 単体・産業空調 | S-SANKI-E-001@部門別受注高表 | 提出会社 |
| M-SANKI-E-020 | building_hvac_orders_parent | FY2023 (2023-04-01〜2024-03-31) | 46624 | 百万円 | 単体・ビル空調衛生 | S-SANKI-E-001@部門別受注高表 | 提出会社 |
| M-SANKI-E-021 | scope12_reduction_vs_2020 | FY2024 (2024-04-01〜2025-03-31) | 41 | % | グループ | S-SANKI-E-004@Scope1,2 | 2020年度比削減率。絶対量なし。二次要約 |
| M-SANKI-E-022 | scope3_reduction_vs_2020 | FY2025 (2025-04-01〜2026-03-31) | 62 | % | グループ | S-SANKI-E-004@Scope3 | 2020年度比削減率。二次要約。Cat11が約8割 |
| M-SANKI-E-023 | policy_holding_mitsui_fudosan_book_value | 2024-03-31 | 2771 | 百万円 | 単体 | S-SANKI-E-001@政策保有株式表 | 保有1,682,400株、受注先との関係維持目的 |
| M-HVC-E-001 | completed_works_parent | FY2011 (2011-04-01〜2012-03-31) | 132083 | 百万円 | 単体（提出会社）完成工事高 | S-HVC-E-016@前期欄 提出会社損益計算書／工事高表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-002 | gross_profit_on_completed_works_parent | FY2011 (2011-04-01〜2012-03-31) | 14597 | 百万円 | 単体 完成工事総利益 | S-HVC-E-016@前期欄 提出会社損益計算書 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-003 | industrial_completed_works_parent | FY2011 (2011-04-01〜2012-03-31) | 35854 | 百万円 | 単体 産業設備/産業空調 完成工事高・売上高 | S-HVC-E-016@前期欄 受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-004 | industrial_orders_parent | FY2011 (2011-04-01〜2012-03-31) | 44228 | 百万円 | 単体 産業設備/産業空調 受注高 | S-HVC-E-016@前期欄 受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-005 | orders_parent | FY2011 (2011-04-01〜2012-03-31) | 157111 | 百万円 | 単体 受注高（SANKIは不動産含む合計） | S-HVC-E-016@前期欄 受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-006 | backlog_parent | FY2011 (2011-04-01〜2012-03-31) | 93505 | 百万円 | 単体 次期繰越高 | S-HVC-E-016@前期欄 受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-007 | completed_works_parent | FY2012 (2012-04-01〜2013-03-31) | 138158 | 百万円 | 単体（提出会社）完成工事高 | S-HVC-E-016@提出会社損益計算書／工事高表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-008 | gross_profit_on_completed_works_parent | FY2012 (2012-04-01〜2013-03-31) | 13809 | 百万円 | 単体 完成工事総利益 | S-HVC-E-016@提出会社損益計算書 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-009 | industrial_completed_works_parent | FY2012 (2012-04-01〜2013-03-31) | 39180 | 百万円 | 単体 産業設備/産業空調 完成工事高・売上高 | S-HVC-E-016@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-010 | industrial_orders_parent | FY2012 (2012-04-01〜2013-03-31) | 39173 | 百万円 | 単体 産業設備/産業空調 受注高 | S-HVC-E-016@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-011 | orders_parent | FY2012 (2012-04-01〜2013-03-31) | 152276 | 百万円 | 単体 受注高（SANKIは不動産含む合計） | S-HVC-E-016@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-012 | backlog_parent | FY2012 (2012-04-01〜2013-03-31) | 104875 | 百万円 | 単体 次期繰越高 | S-HVC-E-016@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-013 | employees_parent | FY2012 (2012-04-01〜2013-03-31) | 1918 | 人 | 単体 従業員数 | S-HVC-E-016@【主要な経営指標等の推移】提出会社 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-014 | net_sales_consolidated | FY2012 (2012-04-01〜2013-03-31) | 154658 | 百万円 | 連結 売上高 | S-HVC-E-016@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-015 | ordinary_income_consolidated | FY2012 (2012-04-01〜2013-03-31) | 2680 | 百万円 | 連結 経常利益 | S-HVC-E-016@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-016 | completed_works_parent | FY2013 (2013-04-01〜2014-03-31) | 154930 | 百万円 | 単体（提出会社）完成工事高 | S-HVC-E-017@提出会社損益計算書／工事高表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-017 | gross_profit_on_completed_works_parent | FY2013 (2013-04-01〜2014-03-31) | 15064 | 百万円 | 単体 完成工事総利益 | S-HVC-E-017@提出会社損益計算書 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-018 | industrial_completed_works_parent | FY2013 (2013-04-01〜2014-03-31) | 38341 | 百万円 | 単体 産業設備/産業空調 完成工事高・売上高 | S-HVC-E-017@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-019 | industrial_orders_parent | FY2013 (2013-04-01〜2014-03-31) | 38334 | 百万円 | 単体 産業設備/産業空調 受注高 | S-HVC-E-017@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-020 | orders_parent | FY2013 (2013-04-01〜2014-03-31) | 152628 | 百万円 | 単体 受注高（SANKIは不動産含む合計） | S-HVC-E-017@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-021 | backlog_parent | FY2013 (2013-04-01〜2014-03-31) | 101495 | 百万円 | 単体 次期繰越高 | S-HVC-E-017@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-022 | employees_parent | FY2013 (2013-04-01〜2014-03-31) | 1908 | 人 | 単体 従業員数 | S-HVC-E-017@【主要な経営指標等の推移】提出会社 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-023 | net_sales_consolidated | FY2013 (2013-04-01〜2014-03-31) | 171496 | 百万円 | 連結 売上高 | S-HVC-E-017@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-024 | ordinary_income_consolidated | FY2013 (2013-04-01〜2014-03-31) | 3146 | 百万円 | 連結 経常利益 | S-HVC-E-017@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-025 | completed_works_parent | FY2014 (2014-04-01〜2015-03-31) | 162721 | 百万円 | 単体（提出会社）完成工事高 | S-SANKI-E-002@提出会社損益計算書／工事高表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-026 | gross_profit_on_completed_works_parent | FY2014 (2014-04-01〜2015-03-31) | 14600 | 百万円 | 単体 完成工事総利益 | S-SANKI-E-002@提出会社損益計算書 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-027 | industrial_completed_works_parent | FY2014 (2014-04-01〜2015-03-31) | 45307 | 百万円 | 単体 産業設備/産業空調 完成工事高・売上高 | S-SANKI-E-002@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-028 | industrial_orders_parent | FY2014 (2014-04-01〜2015-03-31) | 45169 | 百万円 | 単体 産業設備/産業空調 受注高 | S-SANKI-E-002@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-029 | orders_parent | FY2014 (2014-04-01〜2015-03-31) | 159197 | 百万円 | 単体 受注高（SANKIは不動産含む合計） | S-SANKI-E-002@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-030 | backlog_parent | FY2014 (2014-04-01〜2015-03-31) | 96685 | 百万円 | 単体 次期繰越高 | S-SANKI-E-002@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-031 | employees_parent | FY2014 (2014-04-01〜2015-03-31) | 1908 | 人 | 単体 従業員数 | S-SANKI-E-002@【主要な経営指標等の推移】提出会社 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-032 | net_sales_consolidated | FY2014 (2014-04-01〜2015-03-31) | 179598 | 百万円 | 連結 売上高 | S-SANKI-E-002@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-033 | ordinary_income_consolidated | FY2014 (2014-04-01〜2015-03-31) | 3809 | 百万円 | 連結 経常利益 | S-SANKI-E-002@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-034 | completed_works_parent | FY2015 (2015-04-01〜2016-03-31) | 160845 | 百万円 | 単体（提出会社）完成工事高 | S-HVC-E-018@提出会社損益計算書／工事高表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-035 | gross_profit_on_completed_works_parent | FY2015 (2015-04-01〜2016-03-31) | 19299 | 百万円 | 単体 完成工事総利益 | S-HVC-E-018@提出会社損益計算書 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-036 | industrial_completed_works_parent | FY2015 (2015-04-01〜2016-03-31) | 50832 | 百万円 | 単体 産業設備/産業空調 完成工事高・売上高 | S-HVC-E-018@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-037 | industrial_orders_parent | FY2015 (2015-04-01〜2016-03-31) | 51320 | 百万円 | 単体 産業設備/産業空調 受注高 | S-HVC-E-018@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-038 | orders_parent | FY2015 (2015-04-01〜2016-03-31) | 162122 | 百万円 | 単体 受注高（SANKIは不動産含む合計） | S-HVC-E-018@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-039 | backlog_parent | FY2015 (2015-04-01〜2016-03-31) | 96429 | 百万円 | 単体 次期繰越高 | S-HVC-E-018@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-040 | employees_parent | FY2015 (2015-04-01〜2016-03-31) | 1926 | 人 | 単体 従業員数 | S-HVC-E-018@【主要な経営指標等の推移】提出会社 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-041 | net_sales_consolidated | FY2015 (2015-04-01〜2016-03-31) | 178901 | 百万円 | 連結 売上高 | S-HVC-E-018@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-042 | ordinary_income_consolidated | FY2015 (2015-04-01〜2016-03-31) | 8135 | 百万円 | 連結 経常利益 | S-HVC-E-018@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-043 | completed_works_parent | FY2016 (2016-04-01〜2017-03-31) | 149053 | 百万円 | 単体（提出会社）完成工事高 | S-HVC-E-019@提出会社損益計算書／工事高表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-044 | gross_profit_on_completed_works_parent | FY2016 (2016-04-01〜2017-03-31) | 18599 | 百万円 | 単体 完成工事総利益 | S-HVC-E-019@提出会社損益計算書 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-045 | industrial_completed_works_parent | FY2016 (2016-04-01〜2017-03-31) | 48114 | 百万円 | 単体 産業設備/産業空調 完成工事高・売上高 | S-HVC-E-019@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-046 | industrial_orders_parent | FY2016 (2016-04-01〜2017-03-31) | 48533 | 百万円 | 単体 産業設備/産業空調 受注高 | S-HVC-E-019@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-047 | orders_parent | FY2016 (2016-04-01〜2017-03-31) | 158772 | 百万円 | 単体 受注高（SANKIは不動産含む合計） | S-HVC-E-019@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-048 | backlog_parent | FY2016 (2016-04-01〜2017-03-31) | 104555 | 百万円 | 単体 次期繰越高 | S-HVC-E-019@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-049 | employees_parent | FY2016 (2016-04-01〜2017-03-31) | 1933 | 人 | 単体 従業員数 | S-HVC-E-019@【主要な経営指標等の推移】提出会社 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-050 | net_sales_consolidated | FY2016 (2016-04-01〜2017-03-31) | 168512 | 百万円 | 連結 売上高 | S-HVC-E-019@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-051 | ordinary_income_consolidated | FY2016 (2016-04-01〜2017-03-31) | 6880 | 百万円 | 連結 経常利益 | S-HVC-E-019@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-052 | completed_works_parent | FY2017 (2017-04-01〜2018-03-31) | 149828 | 百万円 | 単体（提出会社）完成工事高 | S-HVC-E-020@提出会社損益計算書／工事高表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-053 | gross_profit_on_completed_works_parent | FY2017 (2017-04-01〜2018-03-31) | 20263 | 百万円 | 単体 完成工事総利益 | S-HVC-E-020@提出会社損益計算書 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-054 | industrial_completed_works_parent | FY2017 (2017-04-01〜2018-03-31) | 45507 | 百万円 | 単体 産業設備/産業空調 完成工事高・売上高 | S-HVC-E-020@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-055 | industrial_orders_parent | FY2017 (2017-04-01〜2018-03-31) | 58060 | 百万円 | 単体 産業設備/産業空調 受注高 | S-HVC-E-020@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-056 | orders_parent | FY2017 (2017-04-01〜2018-03-31) | 174724 | 百万円 | 単体 受注高（SANKIは不動産含む合計） | S-HVC-E-020@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-057 | backlog_parent | FY2017 (2017-04-01〜2018-03-31) | 127695 | 百万円 | 単体 次期繰越高 | S-HVC-E-020@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-058 | employees_parent | FY2017 (2017-04-01〜2018-03-31) | 1969 | 人 | 単体 従業員数 | S-HVC-E-020@【主要な経営指標等の推移】提出会社 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-059 | net_sales_consolidated | FY2017 (2017-04-01〜2018-03-31) | 170157 | 百万円 | 連結 売上高 | S-HVC-E-020@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-060 | ordinary_income_consolidated | FY2017 (2017-04-01〜2018-03-31) | 7434 | 百万円 | 連結 経常利益 | S-HVC-E-020@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-061 | completed_works_parent | FY2018 (2018-04-01〜2019-03-31) | 190256 | 百万円 | 単体（提出会社）完成工事高 | S-HVC-E-021@提出会社損益計算書／工事高表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-062 | gross_profit_on_completed_works_parent | FY2018 (2018-04-01〜2019-03-31) | 26795 | 百万円 | 単体 完成工事総利益 | S-HVC-E-021@提出会社損益計算書 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-063 | industrial_completed_works_parent | FY2018 (2018-04-01〜2019-03-31) | 72215 | 百万円 | 単体 産業設備/産業空調 完成工事高・売上高 | S-HVC-E-021@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-064 | industrial_orders_parent | FY2018 (2018-04-01〜2019-03-31) | 81336 | 百万円 | 単体 産業設備/産業空調 受注高 | S-HVC-E-021@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-065 | orders_parent | FY2018 (2018-04-01〜2019-03-31) | 199329 | 百万円 | 単体 受注高（SANKIは不動産含む合計） | S-HVC-E-021@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-066 | backlog_parent | FY2018 (2018-04-01〜2019-03-31) | 134842 | 百万円 | 単体 次期繰越高 | S-HVC-E-021@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-067 | employees_parent | FY2018 (2018-04-01〜2019-03-31) | 1967 | 人 | 単体 従業員数 | S-HVC-E-021@【主要な経営指標等の推移】提出会社 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-068 | net_sales_consolidated | FY2018 (2018-04-01〜2019-03-31) | 212314 | 百万円 | 連結 売上高 | S-HVC-E-021@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-069 | ordinary_income_consolidated | FY2018 (2018-04-01〜2019-03-31) | 11204 | 百万円 | 連結 経常利益 | S-HVC-E-021@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-070 | completed_works_parent | FY2019 (2019-04-01〜2020-03-31) | 183881 | 百万円 | 単体（提出会社）完成工事高 | S-HVC-E-022@提出会社損益計算書／工事高表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-071 | gross_profit_on_completed_works_parent | FY2019 (2019-04-01〜2020-03-31) | 27205 | 百万円 | 単体 完成工事総利益 | S-HVC-E-022@提出会社損益計算書 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-072 | industrial_completed_works_parent | FY2019 (2019-04-01〜2020-03-31) | 65131 | 百万円 | 単体 産業設備/産業空調 完成工事高・売上高 | S-HVC-E-022@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-073 | industrial_orders_parent | FY2019 (2019-04-01〜2020-03-31) | 55131 | 百万円 | 単体 産業設備/産業空調 受注高 | S-HVC-E-022@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-074 | orders_parent | FY2019 (2019-04-01〜2020-03-31) | 171546 | 百万円 | 単体 受注高（SANKIは不動産含む合計） | S-HVC-E-022@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-075 | backlog_parent | FY2019 (2019-04-01〜2020-03-31) | 120297 | 百万円 | 単体 次期繰越高 | S-HVC-E-022@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-076 | employees_parent | FY2019 (2019-04-01〜2020-03-31) | 1992 | 人 | 単体 従業員数 | S-HVC-E-022@【主要な経営指標等の推移】提出会社 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-077 | net_sales_consolidated | FY2019 (2019-04-01〜2020-03-31) | 207684 | 百万円 | 連結 売上高 | S-HVC-E-022@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-078 | ordinary_income_consolidated | FY2019 (2019-04-01〜2020-03-31) | 11224 | 百万円 | 連結 経常利益 | S-HVC-E-022@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-079 | completed_works_parent | FY2020 (2020-04-01〜2021-03-31) | 166503 | 百万円 | 単体（提出会社）完成工事高 | S-HVC-E-023@提出会社損益計算書／工事高表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-080 | gross_profit_on_completed_works_parent | FY2020 (2020-04-01〜2021-03-31) | 23659 | 百万円 | 単体 完成工事総利益 | S-HVC-E-023@提出会社損益計算書 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-081 | industrial_completed_works_parent | FY2020 (2020-04-01〜2021-03-31) | 61450 | 百万円 | 単体 産業設備/産業空調 完成工事高・売上高 | S-HVC-E-023@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-082 | industrial_orders_parent | FY2020 (2020-04-01〜2021-03-31) | 57111 | 百万円 | 単体 産業設備/産業空調 受注高 | S-HVC-E-023@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-083 | orders_parent | FY2020 (2020-04-01〜2021-03-31) | 175555 | 百万円 | 単体 受注高（SANKIは不動産含む合計） | S-HVC-E-023@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-084 | backlog_parent | FY2020 (2020-04-01〜2021-03-31) | 126973 | 百万円 | 単体 次期繰越高 | S-HVC-E-023@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-085 | employees_parent | FY2020 (2020-04-01〜2021-03-31) | 2048 | 人 | 単体 従業員数 | S-HVC-E-023@【主要な経営指標等の推移】提出会社 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-086 | net_sales_consolidated | FY2020 (2020-04-01〜2021-03-31) | 190067 | 百万円 | 連結 売上高 | S-HVC-E-023@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-087 | ordinary_income_consolidated | FY2020 (2020-04-01〜2021-03-31) | 8196 | 百万円 | 連結 経常利益 | S-HVC-E-023@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-088 | completed_works_parent | FY2021 (2021-04-01〜2022-03-31) | 171134 | 百万円 | 単体（提出会社）完成工事高 | S-HVC-E-024@提出会社損益計算書／工事高表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-089 | gross_profit_on_completed_works_parent | FY2021 (2021-04-01〜2022-03-31) | 25552 | 百万円 | 単体 完成工事総利益 | S-HVC-E-024@提出会社損益計算書 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-090 | industrial_completed_works_parent | FY2021 (2021-04-01〜2022-03-31) | 55176 | 百万円 | 単体 産業設備/産業空調 完成工事高・売上高 | S-HVC-E-024@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-091 | industrial_orders_parent | FY2021 (2021-04-01〜2022-03-31) | 59915 | 百万円 | 単体 産業設備/産業空調 受注高 | S-HVC-E-024@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-092 | orders_parent | FY2021 (2021-04-01〜2022-03-31) | 177179 | 百万円 | 単体 受注高（SANKIは不動産含む合計） | S-HVC-E-024@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-093 | backlog_parent | FY2021 (2021-04-01〜2022-03-31) | 130607 | 百万円 | 単体 次期繰越高 | S-HVC-E-024@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-094 | employees_parent | FY2021 (2021-04-01〜2022-03-31) | 2096 | 人 | 単体 従業員数 | S-HVC-E-024@【主要な経営指標等の推移】提出会社 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-095 | net_sales_consolidated | FY2021 (2021-04-01〜2022-03-31) | 193189 | 百万円 | 連結 売上高 | S-HVC-E-024@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-096 | ordinary_income_consolidated | FY2021 (2021-04-01〜2022-03-31) | 9817 | 百万円 | 連結 経常利益 | S-HVC-E-024@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-097 | completed_works_parent | FY2022 (2022-04-01〜2023-03-31) | 166644 | 百万円 | 単体（提出会社）完成工事高 | S-HVC-E-025@提出会社損益計算書／工事高表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-098 | gross_profit_on_completed_works_parent | FY2022 (2022-04-01〜2023-03-31) | 22263 | 百万円 | 単体 完成工事総利益 | S-HVC-E-025@提出会社損益計算書 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-099 | industrial_completed_works_parent | FY2022 (2022-04-01〜2023-03-31) | 56159 | 百万円 | 単体 産業設備/産業空調 完成工事高・売上高 | S-HVC-E-025@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-100 | industrial_orders_parent | FY2022 (2022-04-01〜2023-03-31) | 75548 | 百万円 | 単体 産業設備/産業空調 受注高 | S-HVC-E-025@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-101 | orders_parent | FY2022 (2022-04-01〜2023-03-31) | 209263 | 百万円 | 単体 受注高（SANKIは不動産含む合計） | S-HVC-E-025@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-102 | backlog_parent | FY2022 (2022-04-01〜2023-03-31) | 170754 | 百万円 | 単体 次期繰越高 | S-HVC-E-025@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-103 | employees_parent | FY2022 (2022-04-01〜2023-03-31) | 2073 | 人 | 単体 従業員数 | S-HVC-E-025@【主要な経営指標等の推移】提出会社 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-104 | net_sales_consolidated | FY2022 (2022-04-01〜2023-03-31) | 190865 | 百万円 | 連結 売上高 | S-HVC-E-025@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-105 | ordinary_income_consolidated | FY2022 (2022-04-01〜2023-03-31) | 6247 | 百万円 | 連結 経常利益 | S-HVC-E-025@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-106 | completed_works_parent | FY2023 (2023-04-01〜2024-03-31) | 194604 | 百万円 | 単体（提出会社）完成工事高 | S-SANKI-E-001@提出会社損益計算書／工事高表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-107 | gross_profit_on_completed_works_parent | FY2023 (2023-04-01〜2024-03-31) | 28599 | 百万円 | 単体 完成工事総利益 | S-SANKI-E-001@提出会社損益計算書 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-108 | industrial_completed_works_parent | FY2023 (2023-04-01〜2024-03-31) | 76264 | 百万円 | 単体 産業設備/産業空調 完成工事高・売上高 | S-SANKI-E-001@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-109 | industrial_orders_parent | FY2023 (2023-04-01〜2024-03-31) | 87605 | 百万円 | 単体 産業設備/産業空調 受注高 | S-SANKI-E-001@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-110 | orders_parent | FY2023 (2023-04-01〜2024-03-31) | 203583 | 百万円 | 単体 受注高（SANKIは不動産含む合計） | S-SANKI-E-001@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-111 | backlog_parent | FY2023 (2023-04-01〜2024-03-31) | 177253 | 百万円 | 単体 次期繰越高 | S-SANKI-E-001@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-112 | employees_parent | FY2023 (2023-04-01〜2024-03-31) | 2100 | 人 | 単体 従業員数 | S-SANKI-E-001@【主要な経営指標等の推移】提出会社 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-113 | net_sales_consolidated | FY2023 (2023-04-01〜2024-03-31) | 221920 | 百万円 | 連結 売上高 | S-SANKI-E-001@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-114 | ordinary_income_consolidated | FY2023 (2023-04-01〜2024-03-31) | 12750 | 百万円 | 連結 経常利益 | S-SANKI-E-001@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-115 | completed_works_parent | FY2024 (2024-04-01〜2025-03-31) | 222211 | 百万円 | 単体（提出会社）完成工事高 | S-HVC-E-026@提出会社損益計算書／工事高表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-116 | gross_profit_on_completed_works_parent | FY2024 (2024-04-01〜2025-03-31) | 40890 | 百万円 | 単体 完成工事総利益 | S-HVC-E-026@提出会社損益計算書 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-117 | industrial_completed_works_parent | FY2024 (2024-04-01〜2025-03-31) | 87663 | 百万円 | 単体 産業設備/産業空調 完成工事高・売上高 | S-HVC-E-026@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-118 | industrial_orders_parent | FY2024 (2024-04-01〜2025-03-31) | 90658 | 百万円 | 単体 産業設備/産業空調 受注高 | S-HVC-E-026@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-119 | orders_parent | FY2024 (2024-04-01〜2025-03-31) | 236768 | 百万円 | 単体 受注高（SANKIは不動産含む合計） | S-HVC-E-026@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-120 | backlog_parent | FY2024 (2024-04-01〜2025-03-31) | 189271 | 百万円 | 単体 次期繰越高 | S-HVC-E-026@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-121 | employees_parent | FY2024 (2024-04-01〜2025-03-31) | 2102 | 人 | 単体 従業員数 | S-HVC-E-026@【主要な経営指標等の推移】提出会社 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-122 | net_sales_consolidated | FY2024 (2024-04-01〜2025-03-31) | 253136 | 百万円 | 連結 売上高 | S-HVC-E-026@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-123 | ordinary_income_consolidated | FY2024 (2024-04-01〜2025-03-31) | 23071 | 百万円 | 連結 経常利益 | S-HVC-E-026@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-124 | completed_works_parent | FY2025 (2025-04-01〜2026-03-31) | 220235 | 百万円 | 単体（提出会社）完成工事高 | S-HVC-E-027@提出会社損益計算書／工事高表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-125 | gross_profit_on_completed_works_parent | FY2025 (2025-04-01〜2026-03-31) | 48535 | 百万円 | 単体 完成工事総利益 | S-HVC-E-027@提出会社損益計算書 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-126 | industrial_completed_works_parent | FY2025 (2025-04-01〜2026-03-31) | 87159 | 百万円 | 単体 産業設備/産業空調 完成工事高・売上高 | S-HVC-E-027@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-127 | industrial_orders_parent | FY2025 (2025-04-01〜2026-03-31) | 86175 | 百万円 | 単体 産業設備/産業空調 受注高 | S-HVC-E-027@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-128 | orders_parent | FY2025 (2025-04-01〜2026-03-31) | 263512 | 百万円 | 単体 受注高（SANKIは不動産含む合計） | S-HVC-E-027@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-129 | backlog_parent | FY2025 (2025-04-01〜2026-03-31) | 229956 | 百万円 | 単体 次期繰越高 | S-HVC-E-027@受注・完成工事高（部門別）表 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-130 | employees_parent | FY2025 (2025-04-01〜2026-03-31) | 2128 | 人 | 単体 従業員数 | S-HVC-E-027@【主要な経営指標等の推移】提出会社 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-131 | net_sales_consolidated | FY2025 (2025-04-01〜2026-03-31) | 254674 | 百万円 | 連結 売上高 | S-HVC-E-027@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-132 | ordinary_income_consolidated | FY2025 (2025-04-01〜2026-03-31) | 29287 | 百万円 | 連結 経常利益 | S-HVC-E-027@【主要な経営指標等の推移】連結 | 有報原本PDFからpdftotext -layoutで機械抽出（RUN-HVC-E-01〜03入力）。名目値。 |
| M-HVC-E-278 | facility_systems_sales_parent | FY2011 (2011-04-01〜2012-03-31) | 3127 | 百万円 | 単体 ファシリティシステム部門 売上高 | S-HVC-E-016@前期欄 提出会社 受注高、売上高及び繰越高（部門別）表 | 有報原本から抽出。FY2016の前期欄(9,565)とFY2015当期欄(7,041)は組替で不一致、各期当期欄を採用。 |
| M-HVC-E-279 | facility_systems_sales_parent | FY2012 (2012-04-01〜2013-03-31) | 4369 | 百万円 | 単体 ファシリティシステム部門 売上高 | S-HVC-E-016@提出会社 受注高、売上高及び繰越高（部門別）表 | 有報原本から抽出。FY2016の前期欄(9,565)とFY2015当期欄(7,041)は組替で不一致、各期当期欄を採用。 |
| M-HVC-E-280 | facility_systems_sales_parent | FY2013 (2013-04-01〜2014-03-31) | 4722 | 百万円 | 単体 ファシリティシステム部門 売上高 | S-HVC-E-017@提出会社 受注高、売上高及び繰越高（部門別）表 | 有報原本から抽出。FY2016の前期欄(9,565)とFY2015当期欄(7,041)は組替で不一致、各期当期欄を採用。 |
| M-HVC-E-281 | facility_systems_sales_parent | FY2014 (2014-04-01〜2015-03-31) | 5497 | 百万円 | 単体 ファシリティシステム部門 売上高 | S-SANKI-E-002@提出会社 受注高、売上高及び繰越高（部門別）表 | 有報原本から抽出。FY2016の前期欄(9,565)とFY2015当期欄(7,041)は組替で不一致、各期当期欄を採用。 |
| M-HVC-E-282 | facility_systems_sales_parent | FY2015 (2015-04-01〜2016-03-31) | 7041 | 百万円 | 単体 ファシリティシステム部門 売上高 | S-HVC-E-018@提出会社 受注高、売上高及び繰越高（部門別）表 | 有報原本から抽出。FY2016の前期欄(9,565)とFY2015当期欄(7,041)は組替で不一致、各期当期欄を採用。 |
| M-HVC-E-283 | facility_systems_sales_parent | FY2016 (2016-04-01〜2017-03-31) | 9240 | 百万円 | 単体 ファシリティシステム部門 売上高 | S-HVC-E-019@提出会社 受注高、売上高及び繰越高（部門別）表 | 有報原本から抽出。FY2016の前期欄(9,565)とFY2015当期欄(7,041)は組替で不一致、各期当期欄を採用。 |
| M-HVC-E-284 | facility_systems_sales_parent | FY2017 (2017-04-01〜2018-03-31) | 8026 | 百万円 | 単体 ファシリティシステム部門 売上高 | S-HVC-E-020@提出会社 受注高、売上高及び繰越高（部門別）表 | 有報原本から抽出。FY2016の前期欄(9,565)とFY2015当期欄(7,041)は組替で不一致、各期当期欄を採用。 |
| M-HVC-E-285 | facility_systems_sales_parent | FY2018 (2018-04-01〜2019-03-31) | 10284 | 百万円 | 単体 ファシリティシステム部門 売上高 | S-HVC-E-021@提出会社 受注高、売上高及び繰越高（部門別）表 | 有報原本から抽出。FY2016の前期欄(9,565)とFY2015当期欄(7,041)は組替で不一致、各期当期欄を採用。 |
| M-HVC-E-286 | facility_systems_sales_parent | FY2019 (2019-04-01〜2020-03-31) | 10350 | 百万円 | 単体 ファシリティシステム部門 売上高 | S-HVC-E-022@提出会社 受注高、売上高及び繰越高（部門別）表 | 有報原本から抽出。FY2016の前期欄(9,565)とFY2015当期欄(7,041)は組替で不一致、各期当期欄を採用。 |
| M-HVC-E-287 | facility_systems_sales_parent | FY2020 (2020-04-01〜2021-03-31) | 10437 | 百万円 | 単体 ファシリティシステム部門 売上高 | S-HVC-E-023@提出会社 受注高、売上高及び繰越高（部門別）表 | 有報原本から抽出。FY2016の前期欄(9,565)とFY2015当期欄(7,041)は組替で不一致、各期当期欄を採用。 |
| M-HVC-E-288 | facility_systems_sales_parent | FY2021 (2021-04-01〜2022-03-31) | 10436 | 百万円 | 単体 ファシリティシステム部門 売上高 | S-HVC-E-024@提出会社 受注高、売上高及び繰越高（部門別）表 | 有報原本から抽出。FY2016の前期欄(9,565)とFY2015当期欄(7,041)は組替で不一致、各期当期欄を採用。 |
| M-HVC-E-289 | facility_systems_sales_parent | FY2022 (2022-04-01〜2023-03-31) | 10986 | 百万円 | 単体 ファシリティシステム部門 売上高 | S-HVC-E-025@提出会社 受注高、売上高及び繰越高（部門別）表 | 有報原本から抽出。FY2016の前期欄(9,565)とFY2015当期欄(7,041)は組替で不一致、各期当期欄を採用。 |
| M-HVC-E-290 | facility_systems_sales_parent | FY2023 (2023-04-01〜2024-03-31) | 13911 | 百万円 | 単体 ファシリティシステム部門 売上高 | S-SANKI-E-001@提出会社 受注高、売上高及び繰越高（部門別）表 | 有報原本から抽出。FY2016の前期欄(9,565)とFY2015当期欄(7,041)は組替で不一致、各期当期欄を採用。 |
| M-HVC-E-291 | facility_systems_sales_parent | FY2024 (2024-04-01〜2025-03-31) | 12614 | 百万円 | 単体 ファシリティシステム部門 売上高 | S-HVC-E-026@提出会社 受注高、売上高及び繰越高（部門別）表 | 有報原本から抽出。FY2016の前期欄(9,565)とFY2015当期欄(7,041)は組替で不一致、各期当期欄を採用。 |
| M-HVC-E-292 | facility_systems_sales_parent | FY2025 (2025-04-01〜2026-03-31) | 12655 | 百万円 | 単体 ファシリティシステム部門 売上高 | S-HVC-E-027@提出会社 受注高、売上高及び繰越高（部門別）表 | 有報原本から抽出。FY2016の前期欄(9,565)とFY2015当期欄(7,041)は組替で不一致、各期当期欄を採用。 |
| M-HVC-E-293 | scope3_emissions | 2020年度 | 6404525 | t-CO2 | 三機工業グループ | S-HVC-E-031@温室効果ガス排出量データ表 | 自社公表（第三者保証報告あり・本文未読） |
| M-HVC-E-294 | scope3_cat11_emissions | 2020年度 | 6027209 | t-CO2 | 三機工業グループ | S-HVC-E-031@温室効果ガス排出量データ表 | 自社公表（第三者保証報告あり・本文未読） |
| M-HVC-E-295 | scope3_cat1_emissions | 2020年度 | 349779 | t-CO2 | 三機工業グループ | S-HVC-E-031@温室効果ガス排出量データ表 | 自社公表（第三者保証報告あり・本文未読） |
| M-HVC-E-296 | scope3_emissions | 2022年度 | 4007899 | t-CO2 | 三機工業グループ | S-HVC-E-031@温室効果ガス排出量データ表 | 自社公表（第三者保証報告あり・本文未読） |
| M-HVC-E-297 | scope3_cat11_emissions | 2022年度 | 3621085 | t-CO2 | 三機工業グループ | S-HVC-E-031@温室効果ガス排出量データ表 | 自社公表（第三者保証報告あり・本文未読） |
| M-HVC-E-298 | scope3_cat1_emissions | 2022年度 | 362454 | t-CO2 | 三機工業グループ | S-HVC-E-031@温室効果ガス排出量データ表 | 自社公表（第三者保証報告あり・本文未読） |
| M-HVC-E-299 | scope3_emissions | 2023年度 | 4081954 | t-CO2 | 三機工業グループ | S-HVC-E-031@温室効果ガス排出量データ表 | 自社公表（第三者保証報告あり・本文未読） |
| M-HVC-E-300 | scope3_cat11_emissions | 2023年度 | 3584779 | t-CO2 | 三機工業グループ | S-HVC-E-031@温室効果ガス排出量データ表 | 自社公表（第三者保証報告あり・本文未読） |
| M-HVC-E-301 | scope3_cat1_emissions | 2023年度 | 474682 | t-CO2 | 三機工業グループ | S-HVC-E-031@温室効果ガス排出量データ表 | 自社公表（第三者保証報告あり・本文未読） |
| M-HVC-E-302 | scope3_emissions | 2024年度 | 3087739 | t-CO2 | 三機工業グループ | S-HVC-E-031@温室効果ガス排出量データ表 | 自社公表（第三者保証報告あり・本文未読） |
| M-HVC-E-303 | scope3_cat11_emissions | 2024年度 | 2568384 | t-CO2 | 三機工業グループ | S-HVC-E-031@温室効果ガス排出量データ表 | 自社公表（第三者保証報告あり・本文未読） |
| M-HVC-E-304 | scope3_cat1_emissions | 2024年度 | 497693 | t-CO2 | 三機工業グループ | S-HVC-E-031@温室効果ガス排出量データ表 | 自社公表（第三者保証報告あり・本文未読） |
| M-HVC-E-305 | scope3_emissions | 2025年度 | 2403295 | t-CO2 | 三機工業グループ | S-HVC-E-031@温室効果ガス排出量データ表 | 自社公表（第三者保証報告あり・本文未読） |
| M-HVC-E-306 | scope3_cat11_emissions | 2025年度 | 1911064 | t-CO2 | 三機工業グループ | S-HVC-E-031@温室効果ガス排出量データ表 | 自社公表（第三者保証報告あり・本文未読） |
| M-HVC-E-307 | scope3_cat1_emissions | 2025年度 | 469438 | t-CO2 | 三機工業グループ | S-HVC-E-031@温室効果ガス排出量データ表 | 自社公表（第三者保証報告あり・本文未読） |

## 仮説（全版・全状態 12）

- **H-SANKI-E-01** v1 状態=candidate 置換元=- 作成=SANKI-equipment-W1 企業=SANKI
  - 主張：三機工業の建築設備事業の収益機会は需要ではなく施工・調整の人的容量（施工要員・技術者・協力会社）で上限が決まり、省力化技術（測定ロボット、BIM/CAD自動化、研修）と案件選別がその上限と粗利率を動かす。
  - 予測：受注残が増加しても要員が増えない期は、売上増が受注増に遅れ（1〜3期のラグ）、粗利率は案件選別で上がる; 省力化導入後の測定・調整工程の工数は削減されるが、全体の要員逼迫は解消しない ／ 反証条件：受注残が2期以上連続で増加し、従業員数・協力会社量が横ばいでも売上・粗利が受注と同率で増えるなら容量制約仮説は棄却される。
- **H-SANKI-E-02** v1 状態=candidate 置換元=- 作成=SANKI-equipment-W1 企業=SANKI
  - 主張：産業空調（半導体・電池向けクリーンルーム、低露点環境）への技術投資は受注構成を産業空調側へ移し、設備投資サイクルへの感応度（受注の変動幅）を高める。
  - 予測：産業空調受注比率は半導体・電池投資が増える年に上昇し、投資減速から1〜2期遅れて低下する; 低露点試験室（2025年5月稼働）後、2〜3期内に極低湿度案件の受注が現れる（未達なら技術先行投資が空振り） ／ 反証条件：産業空調受注比率が半導体・電池投資指標と無相関、または極低湿度案件が3期後も0件なら棄却。
- **H-SANKI-E-03** v1 状態=candidate 置換元=- 作成=SANKI-equipment-W1 企業=SANKI
  - 主張：Scope3削減率（2020年度比-62%）は物理的排出量の減少よりも、Category11（販売製品の使用）の算定前提（使用年数・排出係数・製品構成）の変化に強く依存する。
  - 予測：電力排出係数の変化を固定した再計算ではScope3削減率が大幅に縮小する; Cat11目標の定義が年版間で再度変更される ／ 反証条件：算定方法が固定係数で、物理量（納入設備の仕様・使用時間）に基づく削減が示されればこの仮説は棄却。
- **H-SANKI-E-04** v1 状態=candidate 置換元=- 作成=SANKI-equipment-W1 企業=SANKI
  - 主張：三井系との関係は資本支配ではなく、受注先（三井不動産）・取引金融機関・社外役員の出自を通じた顧客・資金・人材の関係であり、事業境界を三井グループに拡張しても設備技術上の意思決定権は得られない。
  - 予測：三井系企業の議決権保有割合は上位に現れず、受注関係は個別工事単位で発生する; 三井不動産案件の売上比率は有報で個別開示されない ／ 反証条件：三井系事業会社の合計保有比率が20%超、または役員派遣・技術契約が確認されれば棄却。
- **H-HVC-E-01** v2 状態=registered 置換元=H-SANKI-E-01 作成=XFER-equipment-HVC-W2 企業=TAKASAGO,SANKI,SHINRYO
  - 主張：空調設備工事会社の粗利率は、個社の要員数の上限ではなく業界共通の施工容量逼迫（受注が完成工事を上回り繰越高/完成工事高が上昇する局面）に連動し、容量制約は数量の上限より価格・採算（受注選別）として現れる。
  - 予測：未使用の同業（新日本空調・大気社・ダイダン・朝日工業社・日比谷総合設備）でもFY2022→FY2025に完成工事総利益率が+5pt以上上昇し、その年差分は高砂・三機と正相関（r>0.4）する; FY2000〜FY2010（未使用期間）でも、2社以上で繰越高/完成工事高が上昇した局面の1〜2期後に粗利率が上昇し、繰越高/完成工事高が低下した局面（例：2008〜2010年度）に粗利率が低下する; 従業員数横ばいでも1人当たり完成工事高は年±25%程度変動し得る（数量上限は硬直的でない） ／ 反証条件：同業他社の過半でFY2022→FY2025の粗利率上昇が+2pt未満、または繰越高/完成工事高が複数社で低下している期に粗利率が複数社同時に2pt以上上昇する場合は棄却。
  - 改訂理由：H-SANKI-E-01の「人的容量が上限」はFY2016→FY2018（従業員+1.8%で売上+27.6%）とFY2022→FY2024で反証条件に該当し、強い形は支持されない（V-HVC-E-008、K-HVC-E-003）。一方で3社の粗利率が同時に上昇し（C-HVC-E-006）、容量逼迫が価格として現れる形に修正。
- **H-HVC-E-03** v2 状態=registered 置換元=H-TAKASAGO-E-02 作成=XFER-equipment-HVC-W2 企業=TAKASAGO,SANKI,SHINRYO
  - 主張：空調設備工事3社は、自社施工建物の建物LCA/ホールライフカーボン算定結果（算定境界・機能単位を明示した定量値）を、2028年度目途の建築物LCA制度開始より前には開示しない。
  - 予測：2028年3月末までに3社いずれも自社施工物件のLCA算定結果（A1〜C4等の段階別値）を統合報告書・ウェブで公表しない; 先行する動きは個別資材の採用（例：三機のGXスチール採用、C-HVC-E-011）や算定ツール整備の発表に留まる ／ 反証条件：2028年3月末までに3社のいずれかが自社施工（または設計施工）建物1件以上のLCA算定結果を算定境界とともに公表した場合は棄却。
  - 改訂理由：H-TAKASAGO-E-02はScope3構造・設備投資配分・LCA開示時期の3命題を束ねており最小でない。検証可能かつ同業へ転用可能なLCA開示時期のみに縮約し、制度スケジュールを行政資料（C-HVC-E-022）で確認した。Scope3構造はH-HVC-E-05へ分離。
- **H-HVC-E-04** v2 状態=registered 置換元=H-TAKASAGO-E-03 作成=XFER-equipment-HVC-W2 企業=TAKASAGO,SANKI
  - 主張：高砂熱学の運用期収益（保守・メンテナンス）は施工高にほぼ比例し、連結売上比は約8%で構造的に安定している。運用期への事業転換は売上構成にはまだ現れておらず、比率を動かすのは買収である。
  - 予測：FY2026〜FY2028の保守・メンテナンス売上比は、買収寄与を除けば7.5〜8.5%に留まる; 比率が9%を超える期があれば、その増分の過半は新規連結子会社による ／ 反証条件：買収寄与を除いた保守・メンテナンス売上比が9.0%以上となる期がFY2026〜FY2028に1期でもある、または有機的な保守売上成長率が施工売上成長率を3期連続で上回る場合は棄却。
  - 改訂理由：H-TAKASAGO-E-03の反証条件「保守売上比が3期以上横ばい」は未使用期間FY2014〜FY2025の12年間で既に成立（C-HVC-E-023）。将来予測（10%接近）だけを残すと過去の基準率を無視するため、基準率を明示した対立仮説形に修正。
- **H-HVC-E-05** v2 状態=registered 置換元=H-SANKI-E-03 作成=XFER-equipment-HVC-W2 企業=SANKI,SHINRYO,TAKASAGO
  - 主張：空調設備工事会社のScope3カテゴリ11（販売した製品の使用）の年次変動は、電力排出係数の変化や機器効率よりも、当該年度に引き渡した設備の構成（大型のエネルギー消費設備の有無）と算定範囲に支配され、Cat11の売上原単位は単調に推移しない。
  - 予測：三機が算定注記を開示した場合、排出係数を2020年度値に固定した再計算でもCat11削減（2020→2025年度、-68%）の75%以上が残る; FY2026〜FY2028に3社のうち少なくとも1社でCat11（またはScope3）原単位が前年比+20%以上となる年がある; カテゴリ1の売上原単位は±20%の範囲で推移する（金額ベース算定） ／ 反証条件：算定注記で2020→2025年度のCat11減少の50%超が排出係数・使用年数等の前提変更によると示される場合、または3社のCat11原単位がFY2026〜FY2028に全社とも単調減少し、それが納入設備の効率実績で説明される場合は棄却。
  - 改訂理由：H-SANKI-E-03の「排出係数依存」は感度評価で否定的（係数30%低下でも原単位低下の約25%、C-HVC-E-014）。一方、Cat1が売上と同率で動きCat11だけが急減すること、新菱でも原単位が非単調であること（C-HVC-E-016）から、構成・算定範囲の主因仮説に絞って転用可能な形に修正。
- **H-XE-01** v1 状態=registered 置換元=- 作成=XFER-equipment-CROSS-W4 企業=TEPCO,KEPCO,CHUBU,JPOWER,SOJITZ,MARUBENI,KANEMATSU,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,MISI,TOBU_REAL_ESTATE,MEC,MJD,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SHINRYO,SANKI,KANDENKO,EXEO
  - 主張：【層横断・知識所在】設備（空調・熱）の技術知識が法人本体の名義に現れるかは、業種や需要側事業の有無ではなく、その法人本体が設計・施工・運転（技術判断）の役割を担うかで決まる。資本保有体（総合商社本体、デベロッパー本体、持株会社）では技術成果は設計・施工・運転子会社の名義に現れる。
  - 予測：クラスタ外の資本保有型デベロッパー・商社の本体所属の空調論文は、同グループの設計・熱供給・設備子会社より少ない; 本体が設計・運転を内製するデベロッパー（森ビル型）では本体所属の論文・特許が専門子会社と同等以上; 需要側事業を新設しても本体の役割が資本保有にとどまる場合、本体所属の設備研究は増えない ／ 反証条件：資本保有型の本体が設計・運転子会社を持ちながら自ら設備研究を継続的に発表する例が複数、または技術者・運転者型の本体（電力・ガス・総合建設）で設備研究が途絶し子会社のみに移る例が複数見つかる場合。
- **H-XE-02** v1 状態=registered 置換元=- 作成=XFER-equipment-CROSS-W4 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SHINRYO,SANKI,KANDENKO,EXEO
  - 主張：【層横断・採算の分担】投入物価・需要の同時変動の下で、採算の変化は契約上の価格再設定の時点で分かれる：長期の固定価格請負を抱える元請（総合建設）は投入物価上昇を損失として吸収し、受注時に価格を再設定できる専門工事会社（空調・電気）は1〜2期遅れで採算を改善する。利益率の先行指標は業種により繰越比（空調）または受注伸び（電気）として現れ、共通の駆動差は「受注時点の需給逼迫×価格転嫁可能性」である。
  - 予測：次の投入物価上昇局面で、総合建設の利益率低下が専門工事会社より先行し大きい; 専門工事会社の採算改善は受注時点の逼迫から1〜2期遅れる; 未使用の空調・電気同業（ダイダン、新日本空調、きんでん等）でもFY2023〜2025の採算上昇は同期する ／ 反証条件：総合建設と専門工事会社の利益率が同一局面で同方向・同程度に動く局面が2回以上、または専門工事会社の採算改善が受注逼迫より先行する場合。
- **H-XE-03** v1 状態=registered 置換元=- 作成=XFER-equipment-CROSS-W4 企業=TEPCO,KEPCO,CHUBU,JPOWER,SOJITZ,MARUBENI,KANEMATSU,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,MISI,TOBU_REAL_ESTATE,MEC,MJD,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SHINRYO,SANKI,KANDENKO,EXEO
  - 主張：【層横断・運用炭素の会計回路】建物設備の運用排出は算定境界で所在が決まり（自社Scope1+2／Scope3カテゴリ11・13・14）、自社Scope1+2の変化は ΔE ≒ 資産イベント＋算定定義変更＋電力調達属性＋運用効率 で、運用効率項は年数%以下にとどまる。カテゴリ11の変動様式は業種ではなく算定アルゴリズム（竣工コホート×供用年数／金額原単位／自社原単位連動）で決まる。
  - 予測：どのクラスタでも年5%超のScope1+2変化の大半に、資産イベント・定義変更・調達属性変更のいずれかが同年度に開示される; 竣工コホート型のカテゴリ11は売上の5倍以上変動し、金額原単位型は売上並み以下; 建築物LCA制度化後、カテゴリ11の算定アルゴリズムが収斂すると社間の変動様式差が縮小する ／ 反証条件：同一境界・同一係数で運用効率のみによる年5%超の削減が複数社で定量開示される、または同じアルゴリズムのカテゴリ11で変動様式が大きく異なる場合。
- **H-XE-05** v1 状態=registered 置換元=- 作成=XFER-equipment-CROSS-W4 企業=KAJIMA,KEPCO,MEC,MJD,TAKASAGO,SANKI,KANDENKO,EXEO,SOJITZ,ITOCHU
  - 主張：【層横断・運用価値の帰属】空調・熱設備の運用段階の便益（省エネ・需給調整・性能）は、熱源設備を所有し運転責任を持つ主体（電力のエネルギーサービス子会社、DHC会社、所有型ESの総合建設、商社の省エネ事業会社）に収益として帰属し、設計者・施工者・専門工事会社には設計料・工事・保守（売上の数%）として変換されて戻る。
  - 予測：施工・設計側の保守・運用系売上比は買収なしでは10%未満にとどまる; 所有型のエネルギーサービスを開示する会社では、その収益が契約期間（10〜15年）にわたる定額・使用料として記載される; 運転責任を持つ法人の開示にのみ性能指標（COP・PUE・供給熱量）が現れる ／ 反証条件：施工・設計会社が所有を伴わずに運用成果連動の収益を主要収益として開示する、または所有型主体が性能指標を一切持たない場合。

## 検証（36）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|
| V-HVC-E-008 | H-SANKI-E-01 | mixed | True | FY2012〜FY2025 | XFER-equipment-HVC-W2 (opus/high) | 未使用期間FY2012〜FY2022を含む14期で、従業員横ばい（±2%）かつ繰越高2期連続増の窓を抽出し、売上・粗利の伸びを受注と比較（RUN-HVC-E-02） | 該当6窓のうちFY2020→22・FY2023→25は売上が受注に遅れ予測どおりだが、FY2016→18（売上+27.6%、受注+25.5%、粗利+44%）とFY2022→24（売上+33.3%＞受注+13.1%）は反証条件（従業員横ばいでも売上・粗利が受注と同率以上で増加）に該当。従業員1人当たり完成工事高はFY2018に単年+27%動き、人的容量は硬直的上限ではない。繰越高/完成工事高はFY2015 0.60→FY2025 1.04年に上昇しており、逼迫自体は観測される。 |  |
| V-HVC-E-009 | H-SANKI-E-02 | mixed | True | FY2011〜FY2025 | XFER-equipment-HVC-W2 (opus/high) | 産業空調受注の変動幅を非産業受注と比較し、同業（高砂）産業受注との同期性を確認（RUN-HVC-E-03）。FY2025有報で極低湿度案件の受注記載を確認 | 産業空調受注の変動幅は非産業の1.86倍（高砂1.43倍）、2社の産業受注は相関0.69で同期し、共通の設備投資循環への感応は支持される。ただし受注構成の一方向的な産業シフトは見られず（産業受注比率FY2023 43.0%→FY2025 32.7%）、需要指標（半導体・電池投資）とは未照合。極低湿度案件はFY2025有報に受注記載なし（予測の判定期限は2〜3期後で未到来）。 |  |
| V-HVC-E-010 | H-SANKI-E-03 | mixed | True | 2020〜2025年度 | XFER-equipment-HVC-W2 (opus/high) | 三機公表の2020〜2025年度カテゴリ別排出量でCat11を売上量と原単位に分解し、排出係数変化の感度上限を評価（RUN-HVC-E-04）。目標値との整合を確認 | Cat11は-68%、売上は+34%で原単位-76%。係数が30%低下と仮定しても原単位低下の約25%しか説明できず、予測1（係数固定で削減率が大幅縮小）は支持されない。Cat1は売上と同率で増え、Cat11だけが急減しているため、物理的排出の減少でもない。2030年目標（25%減）が達成済み実績（62%減）より緩いまま維持されており、会社自身が水準の持続を前提としていないことと整合。「算定前提への依存」のうち係数部分は反証、製品構成・算定範囲部分は未決。 |  |
| V-HVC-E-011 | H-SANKI-E-04 | supports | True | 2013-03〜2026-03 | XFER-equipment-HVC-W2 (opus/high) | 未使用時点（2013年3月末）と最新（2026年3月末）の大株主・政策保有株式による反証条件の照合 | 2013年3月末は三井生命9.00%が筆頭だが三井系事業会社は上位10位になく、2026年3月末も同様。三井不動産株式は半減し相互保有は無。反証条件（三井系事業会社合計20%超、役員派遣・技術契約）に該当する証拠なし。 |  |
| V-HVC-E-013 | H-SANKI-E-01 | mixed | True | FY2012〜FY2025 | XFER-equipment-HVC-W2 (opus/high) | 転用検定：高砂熱学の受注・繰越・従業員・粗利（FY2012〜FY2025）（RUN-HVC-E-02） | 高砂は従業員をFY2020→25に+16.7%増やしたが繰越高/完成工事高は0.96→1.21年に上昇し、受注が完成工事を上回る逼迫は同様に観測される。従業員横ばい窓FY2020→22では売上+15%・受注+19%で同率に近く、硬直的上限の証拠は弱い。 |  |
| V-HVC-E-015 | H-SANKI-E-03 | supports | True | 2020〜2024年度 | XFER-equipment-HVC-W2 (opus/high) | 転用検定：新菱冷熱のScope3売上原単位（2020〜2024年度）（RUN-HVC-E-04） | 新菱の原単位は32→46→32→20→18千t/十億円と非単調で、2021年度に+45%。排出係数の緩やかな変化では説明できない年次変動があり、構成・算定範囲依存の方向と整合。 |  |
| V-HVC-E-017 | H-SANKI-E-02 | mixed | True | FY2011〜FY2025 | XFER-equipment-HVC-W2 (opus/high) | 転用検定：高砂熱学の産業設備受注の変動性（RUN-HVC-E-03） | 高砂でも産業設備受注の変動幅は一般設備の1.43倍。ただしFY2025は産業受注が-13%減の一方で一般設備受注が+34%増え、総受注は増加しており、産業比率上昇が全社の受注変動を拡大するとは限らない。 |  |
| V-XE-007 | H-HVC-E-01 | supports | True | FY2021〜FY2024 | XFER-equipment-CROSS-W4 (opus/high) | 予測1（未使用の同業でFY2022→FY2025に粗利率+5pt以上、年差分が高砂・三機と正相関）をダイダンの有報で検定（FY2024まで） | ダイダンの連結完成工事総利益率は12.17%（FY2022）→15.74%（FY2024）で+3.6pt（FY2025未取得）、年差分（FY2022〜2024：−0.55,+1.11,+2.46）は高砂と0.94、三機と1.00の相関。繰越/完成比はFY2023に1.24へ上昇し翌FY2024に率が大きく上がり、会社は「採算性が改善した手持ち工事」の進捗を理由に挙げる。容量逼迫→受注選別→1期遅れの採算化と整合。 |  |
| V-XE-008 | H-HVC-E-01 | contradicts | True | FY2015〜FY2025 | XFER-equipment-CROSS-W4 (opus/high) | 容量逼迫→価格の機構を電気設備工事（関電工）に転用（RUN-XE-01） | 関電工では繰越比変化の1期・2期遅れと利益率変化の相関は0.00・−0.43、繰越比水準(t−1)とは−0.33で、容量逼迫→1〜2期遅れの採算化は観察されない。ただし関電工の利益率もFY2022→2025に+5.2pt上昇しており、「専門工事の採算が2023〜25年に同時に上がった」こと自体は共通。 | K-XE-007 |
| V-XE-013 | H-HVC-E-05 | mixed | True | FY2020〜FY2025 | XFER-equipment-CROSS-W4 (opus/high) | カテゴリ11の構成支配を通信工事（エクシオ）・総合建設に転用（RUN-XE-03） | 総合建設（鹿島・大林組）では最大+70〜105%の年増があり非単調で整合。エクシオは2020→2024年度で単調減少（最大−5%）、三機も2022→2025で単調減少で、予測2（3社のいずれかで+20%以上の年）の型は空調・通信の金額原単位型では現れにくい。 |  |
| V-MISI-ER-010 | H-XE-01 | supports | True | 2023〜2026 | MISI-equipment-W5 (opus/high) | MISIへの適用：本体の役割と本体名義の知識成果の対応を、RUN-XE-02とは別の索引（CiNii）と、本体名義で公表された算定支援事業の記述で点検 | MISIは本体が設計・施工・運転を担わず（流通・加工・算定支援）、RUN-XE-02で本体名義の空調論文は0件（C-XE-015）、別索引のCiNii検索でもSHASE/AIJ等の技術論文は一致しなかった（C-MISI-E2-017、索引メタデータのみの確認で未確認扱い）。一方、本体名義で外部に現れる知識成果は、本体が実際に担う算定支援の役割（MIeCO2、CFP/EPD支援、建設業向けデータ収集の仕組み）に対応している（C-MISI-E2-011、C-MISI-ER-006）。『本体名義の知識成果は本体の役割で決まる』という関係とMISIの観測は整合する。ただしMISIは設備子会社を持つ資本 |  |
| V-MISI-ER-011 | H-XE-03 | inconclusive | True | FY2020〜FY2025 | MISI-equipment-W5 (opus/high) | MISIへの適用：Scope1+2の年変化と開示された要因、Scope3カテゴリ11の算定状況による予測1・2の点検 | 予測1（年5%超のScope1+2変化には資産イベント・定義変更・調達属性変更が同年度に開示される）は、MISIの観測年（FY2024→FY2025）が+2.7%で5%未満のため適用できない（C-MISI-ER-010）。内訳ではScope1が+15.2%、Scope2が-3.5%で、構成変化の理由は非開示。基準年比-26.3%（5年間）の期間には、算定範囲の拡大（81社→99社、C-TRS-E-017）、加工拠点の太陽光・倉庫の非化石証書付電力（C-TRS-E-016）、本社移転とグリーン電力（C-MISI-E2-007）が開示され、分解式の項（資産イベント・調達属性）と整合するが、年次系列 |  |
| V-MARUBENI-ER-007 | H-XE-03 | inconclusive | True | FY2021〜FY2025 | MARUBENI-equipment-W5 (opus/high) | 丸紅の5か年データで予測1（年5%超のScope1+2変化の大半に資産イベント・定義変更・調達属性変更が同年度に開示される）を判定。予測2（Cat11の変動様式）は丸紅のCat11が化石燃料等で建物の算定アルゴリズムに当たらないため対象外。 | 丸紅で年5%超のScope1+2変化はFY2024→25の1件のみで、同年度に定義変更・調達属性変更（再エネ比率は22→20%と逆方向）はなく、資産イベントは特定できない（燃料活動量−11.4%）。1件中0件が説明されるが標本1で、予測の『大半』は判定できない。サブ系列ではScope2のFY2023→24（−15.8%）が係数基準の変更と同年度で一致し、調達属性・定義の項の必要性は支持。運用効率のみで年5%超の削減を示す開示はなく反証条件は発動しない。 |  |
| V-MARUBENI-ER-008 | H-XE-01 | inconclusive | True | 1955〜2026 | MARUBENI-equipment-W5 (opus/high) | 丸紅について、作成者が用いた2015〜2025年の件数照会（S-XE-001）と異なる全期間のJ-STAGE所属検索（S-MARUBENI-ER-004）と、運転・開発主体側の開示（Yondr、MDA）で、本体の名義に設備技術成果が現れるかを点検。 | 丸紅本体の有報の研究開発欄は記載なし、気候関連研究開発費は年1千万円前後で、設備研究組織は確認できない（既存証拠）。DCの冷却・PUEの判断はYondr（Energy and Sustainability専門家、Development Team）とMDAの名義で現れ、M1の型と整合。一方、J-STAGE所属検索は1970〜90年代の空気調和・衛生工学会の記録を含む可能性を示すが、所属未照合のため未確認であり、『資本保有体の本体には設備研究が現れない』を全期間について確定できない。 |  |
| V-TOYOTA_TSUSHO-ER-006 | H-XE-01 | supports | True | 1980〜2026 | TOYOTA_TSUSHO-equipment-W5 (opus/high) | 予測（資本保有型の本体では設備技術の成果が設計・施工・運転子会社の名義に現れる）を、J-STAGE所属検索（本体・ユーラスエナジー・エネ・ビジョン）で判定。V-XE-018は空調誌に限った件数だったため、本検証は全誌の書誌と、運転子会社の担当技術（風力）への拡張で行った。 | 判定：支持（弱）。空調・建築環境系は本体・子会社とも0件で、この分野では識別力がない。運転子会社ユーラスは自らの運転対象である風力で17件を法人名義で発表し、全額出資の親会社である本体には風力の論文がない。本体47件は燃料（DME・BDF）・水素・金属・LCA等で、本体自身が実証の主体となった領域に偏る。研究開発欄は2016年3月期から一貫して特記事項なし（C-TOYOTA_TSUSHO-ER-001、C-TOYOTA_TSUSHO-E-011）。技術知識は技術判断を担う法人の名義に現れるという型と整合する。 |  |
| V-TOYOTA_TSUSHO-ER-007 | H-XE-03 | inconclusive | True | 2019〜2025 | TOYOTA_TSUSHO-equipment-W5 (opus/high) | 予測（年5%超のScope1+2変化には資産イベント・定義変更・調達属性変更が伴う、運用効率項は年数%以下）を、豊田通商の2019・2025実績、FY2025両基準値、2030計画で点検。 | 判定：未決。端点比較では2019→2025年のScope1+2は約−2.5%（6年）で、LED化・太陽光設置等の運用施策を続けても効率項が年数%以下にとどまるという主張と矛盾しない。属性項がFY2025に15.3%の大きさを持つことは分解式に属性項を含む本仮説と整合する。ただし年度別系列がなく、年5%超の変化とその同年度事象の照合（予測1）は実施できない。カテゴリ11（35,038千t）の算定アルゴリズムも未確認で予測2は判定できない。 |  |
| V-SUMITOMO_CORP-ER-004 | H-XE-01 | supports | True | 1990〜2025 | SUMITOMO_CORP-equipment-W5 (opus/high) | 予測1・3を住友商事グループ内で検定：J-STAGE所属検索を本体と運営会社（北海道地域暖房、エス・シー・ビルサービス、住商ビルマネージメント、SCSK、住友商事マシネックス）および空調関連の政策保有先（東テク）に拡張し（作成者のRUN-XE-02は本体のみ）、ヒットの書誌を読んで誤一致を除いた。 | 本体（資本保有体）の空調関連書誌は誤一致2件を除くと0件。設備の運用・熱供給を担う会社には書誌がある（住商ビルマネージメント2013年1件のエネルギーマネジメント実践、北海道地域暖房1990〜91年3件の廃熱利用・温熱生理）。取引先の東テクは2020〜2024年に7件。予測1（本体＜設計・熱供給・設備子会社）は成立。予測3（需要側事業を新設しても本体の役割が資本保有なら本体研究は増えない）も、ZEB認証9棟を開発した2015〜2025年に本体0件で整合。ただし運営会社の記録も2015年以降は0件で、子会社側も『継続的な研究発表』ではない点に注意（知識は論文ではなく運用実務・資格に置かれている可 |  |
| V-SUMITOMO_CORP-ER-005 | H-XE-03 | supports | True | FY2021〜FY2025 | SUMITOMO_CORP-equipment-W5 (opus/high) | 予測1（年5%超のScope1+2変化の大半に資産・定義・調達属性変更が同年度開示）と主命題（建物設備の運用排出の所在は算定境界で決まる）を、住友商事の2021〜2025年度系列と電力使用量注記で点検。予測2（カテゴリ11の様式）は2年度分で点検可能性を確認。 | 予測1：±5%超の3回のうち2回（2023・2024年度）に定義変更・資産イベントが同年度開示、2022年度は未分類で、『大半』（3分の2）は成立。主命題：2025年度にデータセンター利用者が管理権原を持つ機器の電力（DC冷却・空調を含む建物設備の運用電力）がScope2からScope3カテゴリ13へ移され、建物設備の運用排出の所在が算定境界の規則で決まることを住友商事の一次資料で直接確認した。予測2：住友商事のカテゴリ11は『販売物量×使用シナリオ』型で建物ではなく、2年度（38,015→33,273千t、−12.5%）しかなく変動様式は検定不能。 |  |
| V-TOBU_REAL_ESTATE-ER-006 | H-XE-01 | supports | True | J-STAGE発行2000〜2026、開発2022〜2027 | TOBU_REAL_ESTATE-equipment-W5 (opus/high | 予測1（資本保有型の本体所属の空調論文は同グループの設計・熱供給・設備子会社より少ない）と予測3（需要側事業を新設しても本体の役割が資本保有にとどまれば本体所属の設備研究は増えない）を、東武グループ5法人のJ-STAGE所属検索と東武不動産の新規開発の設計・施工体制で判定。 | 予測1は東武グループで支持：資本保有・発注型の東武不動産0件、東武鉄道の空調0件（RUN-XE-02）に対し、熱供給子会社（運転者）計16件。予測3も支持：東武不動産は2020年以降開発を新設し第三弾まで進めたが、設計・施工は外部で本体所属の設備研究は0件。補足：同じ「運転・保守」でも建物管理受託会社（東武ビルマネジメント）は0件で、M1の「技術者・運転者型」は中央熱源プラントの運転・改善判断を担う主体に限って成果が出ると読むのが東武グループの観察と整合する。 |  |
| V-TOBU_REAL_ESTATE-ER-007 | H-XE-03 | mixed | True | FY2022〜FY2025 | TOBU_REAL_ESTATE-equipment-W5 (opus/high | 予測1（年5%超のScope1+2変化の大半に資産イベント・定義変更・調達属性変更のいずれかが同年度に対応する）を、東武グループの保証付き4年系列（マーケット・ロケーション両基準、電気使用量、CO2フリー電力量）で分解。反証条件（同一境界・同一係数での運用効率のみによる年5%超削減の定量開示）を点検 | 年5%超の変化は3回（FY22→23 −6.9%、FY23→24 ＋7.2%、FY24→25 −7.7%）。前2回は電気使用量がほぼ不変（＋3.6%・−0.6%）でマーケット基準とロケーション基準が逆向きに動き、係数・調達属性の項が支配（支持）。FY24→25はScope2が減少の98.8%を占め、うち約3分の1がCO2フリー電力の増加（調達属性、同年度に東武のでんきCO2フリー化を開示）、約3分の2は電気使用量−7.1%で、その原因（資産・事業変動か運用効率か）は開示されず判定不能。反証条件の定量開示は無い。加えて、有報（保証前）と環境データ頁（保証付き）でScope1が約18%異なり、集計 |  |
| V-JPOWER-ER-003 | H-XE-01 | mixed | True | J-STAGE収録全期間 | JPOWER-equipment-W5 (opus/high) | pending validation：電源開発の本体・子会社のJ-STAGE所属件数（領域別語・子会社名、作成者未使用の照会）で予測3と反証条件を照合 | 反証条件（技術者・運転者型の本体で設備研究が途絶し子会社のみに移る例）には当たらない：電源開発の空調研究は本体でも子会社でも乏しく、子会社への移転は見られない（C-JPOWER-ER-003）。本体は技術者・運転者型として自らの運転・建設領域（ダム・ボイラ・ガス化・揚水・石炭灰・脱硫）で多数の成果を本体名義で出しており（C-JPOWER-ER-001）、『技術成果は技術判断を担う法人の名義に現れる』という関係自体は支持される。予測3（需要側事業を新設しても本体の役割が資本保有にとどまれば本体研究は増えない）は、卸供給・VPP参画・オンサイトPPA等のメニュー（C-JPOWER-E-039）の下 | K-JPOWER-ER-001 |
| V-JPOWER-ER-004 | H-XE-03 | mixed | True | FY2023〜FY2025 | JPOWER-equipment-W5 (opus/high) | pending validation：電源開発のFY2023〜FY2025のScope1（国内・海外）・Scope2・Scope3カテゴリ11の年次変化を分解式の各項と照合（作成者未使用の会社データ） | 部分的に支持、部分的に不適合。①定義変更項：FY2025のScope2は揚水動力の全量計上で14→107万tとなり、定義変更が同年度に開示されている（C-JPOWER-E-019）点は予測1と整合。②運用効率項は小さい：石炭1t当たりCO2は2.64〜2.66 t/tで一定、国内原単位0.67〜0.68 kg/kWhで、運用効率による年5%超の削減は観察されない（支持）。③しかしScope1+2の年変化はFY2024 +3.5%、FY2025 -3.7%でいずれも5%未満となり、予測1の対象（年5%超）に当たる合計変化は存在しない。その内部で、国内Scope1のFY2024 +6.4%は石炭使 | K-JPOWER-ER-002 |
| V-KANEMATSU-ER-012 | H-XE-01 | supports | True | 2003〜2026 | KANEMATSU-equipment-W5 (opus/high) | 兼松グループ内の法人別知識所在の点検（本体と子会社のJ-STAGE名義を比較、子会社名義はRUN-XE-02未使用） | 資本保有・取引を担う本体（兼松株式会社）名義ではSHASE・AIJ系の論文が確認できない一方、施工・製造を担う子会社兼松サステック（旧兼松日産農林）は木材保存・地盤工学分野で学会誌論文を持ち、2025年の土木学会論文集論文で所属（木材・住建事業部開発部）を原本で確認した。技術成果が技術判断を担う法人の名義に現れるという機構と整合し、反証条件（資本保有型本体が自ら設備研究を継続発表）は兼松では満たされない。ただし空調・熱に限ると、グループのどの法人にも研究が確認できず、予測1（本体＜設計・設備子会社）は0対0で兼松では識別力がない。機構の支持は空調以外の技術領域による。 |  |
| V-KANEMATSU-ER-013 | H-XE-03 | mixed | True | FY2021〜FY2025 | KANEMATSU-equipment-W5 (opus/high) | 兼松の年次Scope1+2変化の分解（RUN-TRS-E-01の入力を年次差分で再計算、対象会社数の年次系列を追加） | 兼松で年5%超のScope1+2変化はFY2022→FY2023（−6.2%）の1回のみで、その主因はScope2原単位の低下（−1,153t）とScope1の減少（−726t）であり、同年度に資産売却・算定定義変更・再エネ調達切替の開示は見当たらない（対象会社数は+3社で逆方向）。予測1（年5%超変化の大半に資産イベント・定義変更・調達属性変更が同年度開示される）は兼松の1事例では成立しない。原単位低下は電力事業者の排出係数の年次更新（外生）と推定され、分解式に『系統・事業者排出係数（外生）』の項がないことが限界として現れる。一方、運用効率項が小さいという主張とは矛盾せず（Scope1の減少 |  |
| V-CHUBU-ER-008 | H-XE-01 | mixed | True | 2014〜2026 | CHUBU-equipment-W5 (opus/high) | 中部電力の法人別役割（研究・実装・施工）と所属名義の対応を、著者未使用の議事録・過去有報・査読論文で検定 | 法人単位で見ると、提出会社は分社後も研究所を持ち原子力・再エネを運転する技術者・運転者型の本体で、本体所属の空調研究が継続しており（C-CHUBU-ER-013、C-CHUBU-ER-014）予測と整合。一方、建物空調という領域単位で見ると、設計・施工・運転（技術判断）の実務はミライズ（製品）、シーエナジー（設備運転）、トーエネック（施工）にありながら、研究成果は提出会社名義に現れる（C-CHUBU-ER-007、C-CHUBU-E-040）。『その法人本体が設計・施工・運転の役割を担うか』を領域単位で解すると中部電力は例外となり、法人単位で解すると整合する。仮説の判定単位（法人／技術領域）を |  |
| V-TEPCO-ER-011 | H-XE-01 | mixed | True | 2015〜2025 | TEPCO-equipment-W5 (opus/high) | 転用検定：本体の役割で技術名義が決まるという関係を東京電力グループ内の法人名義（10法人）に適用（作成者が使わなかった法人別照会） | 方向は整合：技術者・運転者型のHD（空調149件）・JFS（67件）・EP（61件）・東京都市サービス（11件）に名義が現れ、資本保有型のアット東京は0件。ただし2点で役割分類の精緻化が必要。(1) アット東京はDCの運用者（設備の運転主体）とみられるのに0件で、『運転者型』に分類すると例外になる（運転の技術判断を外部の設計・保守会社に委ねている可能性、または表記揺れ）。(2) 設計・施工型の東電設計は全187件と多いが空調は2件で、『設計者』の役割は分野（電力土木・構造か建築設備か）を限定しないと予測を誤る。H-XE-01の業種横断の予測は本データでは検定していない。 | K-TEPCO-ER-002 |
| V-TEPCO-ER-012 | H-XE-03 | inconclusive | True | FY2023〜FY2024 | TEPCO-equipment-W5 (opus/high) | 予測1の東京電力への転用：FY2023→FY2024のScope1+2の変化と、同年度の資産イベント・定義変更・調達属性の開示の有無 | Scope2（マーケット基準）は590万t→490万t（−16.9%）、Scope1は20万tで不変。年5%超の変化だが、有報には増減理由の記載がなく、マーケット基準（電力購入先ごとの排出係数）という算定注記のみ。調達属性の変化が寄与している可能性は算定方法から示唆されるが、予測1の『同年度に開示される』は有報では確認できない。建物設備の運用排出がScope2のどの部分に含まれるかも開示がない。ESGデータ集は未取得。 |  |
| V-ITOCHU-ER-006 | H-XE-01 | supports | True | 2015〜2025 | ITOCHU-equipment-W5 (opus/high) | 予測1（資本保有型本体の空調論文は同グループの設計・熱供給・設備子会社より少ない）を、RUN-XE-02と同一手順のJ-STAGE所属照会で、作成者が照会していない伊藤忠のグループ・持分会社12名義に拡張して検定（RUN-ITOCHU-ER-02）。 | 本体0件に対し、熱供給の運転法人（東京都市サービス11件）、建材製造（大建工業9件、換気9件）、設備施工（中設エンジ2件）に成果があり、資本保有・管理・開発の名義（アーバンコミュニティ、都市開発、プランテック、エネクス本体の空調）は0件だった。知識が「技術判断を担う法人」の名義に現れる型は伊藤忠グループ内でも再現した。例外的に、総合建設の西松建設（持分22%）は全70件中空調2件と少なく、施工者型本体なら研究が出るという対の命題は弱い（M1の閾値5件を下回る）。 |  |
| V-ITOCHU-ER-007 | H-XE-03 | supports | True | FY2021〜FY2025 | ITOCHU-equipment-W5 (opus/high) | 予測1（年5%超のScope1+2変化の大半に資産・定義・調達属性の事象が同年度に開示）と、建物設備の運用排出がScope3側に置かれる命題を伊藤忠の5か年系列で検定（RUN-ITOCHU-ER-01）。 | ±5%超の2回とも同年度に資産イベントまたは境界・係数の事象があり（2/2）、運用効率のみで5%超を説明する開示はない。建物設備の運用排出は加盟店分がカテゴリ14（Scope1+2の約0.5倍）に置かれ、命題と整合する。予測2（カテゴリ11の変動様式）は伊藤忠のカテゴリ11が2年度（70・73百万t）しかなく、商品の使用（燃料等）で建物ではないため検定できない。 |  |
| V-ITOCHU-ER-008 | H-XE-05 | inconclusive | True | 2025〜2026 | ITOCHU-equipment-W5 (opus/high) | 予測3（運転責任を持つ法人の開示にのみ性能指標が現れる）を、伊藤忠本体の地域熱供給・建材・店舗設備の記載と、運転/製造法人側の開示・業界団体一覧で照合。予測1・2（収益形態）は取得データがなく未検定。 | 本体の地域熱供給の記載は機会と仮設プラント建造にとどまり、供給熱量・効率は現れない。店舗設備の効果値（換気制御約2%等）は運転・管理主体のファミリーマートが開示する。一方、本体のサステナビリティレポートはグループ製造会社DAIKENの床吹出し空調対応床材の「約10%省エネ」を記載しており、運転責任を持たない本体が製品性能値を引用する事例がある（ただし製造者の性能主張の転載で、運転実績ではない）。北青山二丁目地区の熱供給事業者は伊藤忠名義ではなく、運転主体が別法人であることは整合するが、その資本関係と性能開示は未確認。 |  |
| V-SOJITZ-ER-006 | H-XE-01 | supports | True | FY2014〜FY2025 | SOJITZ-equipment-W5 (opus/high) | 予測3（需要側事業を新設しても本体の役割が資本保有にとどまる場合、本体所属の設備研究は増えない）を、作成者が用いたJ-STAGE所属件数ではなく、双日の有報研究開発欄（FY2020を補完）と、空調事業会社取得（2021・2023・2025年）後の本体の役割記述で判定。 | 双日は2021年以降、空調・機械設備の事業会社を相次いで取得した（需要側事業の新設）が、研究開発欄はFY2014・FY2020・FY2023〜FY2025で特記事項なしのままで、本体は「資金面の支援」「自律経営を目指し主導権を握らない」と役割を資本・経営支援に限定している。設計、NEBB調整、BIM・予知保全などの技術は事業会社の名義で示される。予測3と整合。 |  |
| V-SOJITZ-ER-007 | H-XE-03 | supports | True | FY2019〜FY2025 | SOJITZ-equipment-W5 (opus/high) | 予測（年5%超のScope1+2変化に資産・定義・属性のいずれかが同年度に開示される、Cat11の変動様式は算定アルゴリズムで決まる）を、双日のFY2019〜FY2025系列（版の違いを明記）と環境データサマリのScope3算定方法で判定（RUN-SOJITZ-ER-01）。 | ±5%超の年度変化は2回（2019→2020年度−18.8%、2022→2023年度−18.1%）で、いずれも資産事象と同年。他の4回は±3.4%以内。属性項は0.4〜2.8%。運用効率の定量開示はない。建物設備の排出の所在については、冷凍空調機器の冷媒HFC漏洩が2024年度から連結Scope1の内側に計上された（約0.5%）ことが新たに確認され、建物・施設設備の排出が算定定義の変更で境界内へ入る経路があることを示す。Cat11は「使用時に直接排出する物品（自動車・機械等）」「販売重量×原単位」の数量型だが、単年度しかなく変動様式の予測は検定できない。 |  |
| V-SOJITZ-ER-008 | H-XE-05 | mixed | True | 2011〜2025 | SOJITZ-equipment-W5 (opus/high) | 予測3（性能指標は運転責任を持つ法人の開示にのみ現れる）と、仮説文が「商社の省エネ事業会社」を所有・運転主体に分類している点を、双日の空調・設備事業会社の役割記述と自社開示で判定。 | 予測3は整合：運転責任を持った子会社（石狩DC）は性能値を示し、請負型の子会社（Ellis Air・Freestate）は示さない。しかし仮説文の分類は双日について成立しない：双日の「省エネ事業会社」（McClure、Ellis Air、Climatech、Freestate）は顧客設備の設計・施工・保守の請負主体で、運用便益（省エネ）は設備を所有する顧客に帰属し、事業会社には工事・保守売上として戻る。所有・運転型への移行はNGGとのBTM-PPA計画にとどまる。McClureの売上・人員の倍増（3年以内）も施工・保守の拡大として説明されている。発見元へ反例K-SOJITZ-ER-001として | K-SOJITZ-ER-001 |
| V-KEPCO-ER-010 | H-XE-01 | supports | True | 2015〜2025 | KEPCO-equipment-W5 (opus/high) | 関西電力グループ10名義の役割（技術者・運転者／設計／資本保有・通信）と空調文献件数の対応を検定 | 技術者・運転者型の本体（126件）と熱源の所有・運転法人Kenes（18件、比率75%）、設計法人ニュージェック（16件）に空調文献があり、不動産保有の関電不動産開発（3件）、施設管理受託の関電ファシリティーズ（0件）、通信のオプテージ（0件）、送配電（0件）で少ない。本体の研究は途絶していない。予測の向きと整合し反証条件は不成立。ただし施設の運転管理を担う関電ファシリティーズと、DCを運営するオプテージに空調文献が無い点は、『運転者なら成果が出る』の単純形に対する緊張として残る。 |  |
| V-KEPCO-ER-011 | H-XE-03 | supports | True | FY2021〜FY2024 | KEPCO-equipment-W5 (opus/high) | 関西電力のScope1+2・Scope3の年次変化（FY2021〜FY2024、図版から取得）と資産イベント・定義変更の同時性を検定 | Scope1+2の年5%超の変化は2023年度（−13.8%）のみで、同年度に高浜1・2号機の再稼働による火力発電電力量−13.6%という資産イベントがある。火力1MWh当たりの原単位変化は年4%以内。Scope3の大変化（カテゴリ3の2022年度+131%、カテゴリ13の2023年度の急増）は算定対象の拡大・計上区分の再整理と同年度。カテゴリ11（ガス・不動産・通信販売、売却量×原単位型）は+6〜9%・0%で緩やか。予測1と整合し、反証条件（運用効率のみで年5%超の削減）は不成立。 |  |
| V-KEPCO-ER-013 | H-XE-05 | supports | True | 2005〜2026 | KEPCO-equipment-W5 (opus/high) | Kenes（熱源を所有・運転する法人）の契約形態と性能指標の所在を、著者未使用のKenesサービス・事例ページで検定 | 予測2（所有型エネルギーサービスの収益は契約期間10〜15年の定額・使用料）：Kenesは熱源を所有し標準15年契約・初期費用0円で提供し（C-KEPCO-ER-010）、中之島の投資回収試算15.4年（補助金あり）とも整合。予測3（運転責任を持つ法人の開示にのみ性能指標）：COP・往還温度差・エネルギー削減率はKenesの資料と運営当事者の論文に現れ、関西電力の有報には現れない。予測1（施工・設計側の保守売上比10%未満）は本タスクで未検定。反証条件は不成立。所有の境界が熱源で切れ、空気側設備は顧客所有に残るという点は、運用便益が熱源効率に限定されるという補足条件を加える。 |  |

## 転用（12）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|
| X-HVC-E-001 | H-TAKASAGO-E-01 | TAKASAGO | SANKI | refuted | V-HVC-E-012 | 三機は産業空調部門を開示しており同型の検定が可能。区分定義は異なる（高砂は一般/産業設備、三機は部門）。転用先でも反例（K-HVC-E-002）。 |
| X-HVC-E-003 | H-SANKI-E-01 | SANKI | TAKASAGO | partially_supported | V-HVC-E-013 | 高砂は増員しつつ繰越が積み上がる。逼迫は観測されるが要員数の硬直的上限は支持されない。修正版はH-HVC-E-01（3社）。 |
| X-HVC-E-004 | H-SANKI-E-01 | SANKI | SHINRYO | not_applicable |  | 新菱は受注残・従業員の時系列（FY2020〜2023）が不足。粗利率の同期性のみH-HVC-E-01の材料。 |
| X-HVC-E-005 | H-TAKASAGO-E-03 | TAKASAGO | SANKI | partially_supported | V-HVC-E-014 | 三機のファシリティシステム部門は2011〜2023年に比率上昇、その後低下。部門定義の差に注意。 |
| X-HVC-E-006 | H-SANKI-E-03 | SANKI | SHINRYO | supported | V-HVC-E-015 | 原単位の非単調性は支持。ただし係数・範囲の分解は未実施。 |
| X-HVC-E-007 | H-SHINRYO-E-03 | SHINRYO | SANKI | refuted | V-HVC-E-016 | Cat11比率の恒常性は三機で不成立（K-HVC-E-005）。 |
| X-HVC-E-008 | H-SANKI-E-02 | SANKI | TAKASAGO | partially_supported | V-HVC-E-017 | 産業受注の高変動・同期性は共通。全社受注の変動拡大は高砂では一般設備が相殺。 |
| X-HVC-E-009 | H-SANKI-E-04 | SANKI | TAKASAGO | not_applicable |  | 三井系に固有の命題。高砂は親会社なし・生保＋共栄会＋従業員持株会という類似の株主構造（C-HVC-E-021）を持つが、旧財閥グループとの関係という命題自体は移転しない。 |
| X-HVC-E-011 | H-SHINRYO-E-04 | SHINRYO | SANKI | not_applicable |  | 三機は不動産事業を部門として保持（部門表）。分離の証拠なし。 |
| X-XE-007 | H-HVC-E-01 | HVC | HVC外の同業（ダイダン） | supported | V-XE-007 | FY2022→FY2024で+3.6pt、年差分は高砂・三機と同期。FY2025の値で+5pt条件を再判定する必要。 |
| X-XE-008 | H-HVC-E-01 | HVC | EIC（関電工） | refuted | V-XE-008 | 関電工では繰越比と利益率変化に正の遅れ関係なし。採算の同時上昇自体は共通。 |
| X-XE-013 | H-HVC-E-05 | HVC | EIC（エクシオ）・GCN | partially_supported | V-XE-013 | GCNは非単調で整合、エクシオは単調減少。 |

## 反例（9）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-HVC-E-002 | H-TAKASAGO-E-01 | SANKI | TAKASAGO,SANKI | returned | TAKASAGO-equipment-validation,SANKI-equipment-validation | 三機でFY2023→FY2025に産業空調比率が横ばいのまま粗利率が+7.3pt上昇。 |
| K-HVC-E-003 | H-SANKI-E-01 | SANKI | SANKI,TAKASAGO | returned | SANKI-equipment-validation,TAKASAGO-equipment-validation | FY2016→FY2018に従業員+1.8%で完成工事高+27.6%・粗利+44%（受注+25.5%）。人的容量が硬直的上限という形の反例。 |
| K-HVC-E-004 | H-SANKI-E-03 | SANKI | SANKI | returned | SANKI-equipment-validation | Cat11原単位-76%に対し排出係数の感度上限は約25%（30%低下仮定）。係数依存の部分の反例。 |
| K-HVC-E-005 | H-SHINRYO-E-03 | SANKI | SHINRYO | returned | SHINRYO-equipment-validation | 三機のCat11比率が94.1%→79.5%へ低下。Cat11比率9割超は同業の構造的定数ではない。 |
| K-XE-007 | H-HVC-E-01 | 関電工FY2015〜2025の系列（RUN-XE-01） | TAKASAGO,SANKI,SHINRYO | returned | TAKASAGO-equipment-validation,SANKI-equipment-validation,SHINRYO-equipment-validation | 関電工では繰越比変化の遅れと利益率変化に正の関係がない（1期0.00、2期−0.43）一方、2022→2025の採算上昇（+5.2pt）は共通。採算上昇を「容量逼迫」に帰す仮説は、需要・価格転嫁一般（受注時再価格設定）との識別が必要。 |
| K-JPOWER-ER-001 | H-XE-01 | J-STAGE所属：電源開発（本体）と設計・施工・環境設備子会社（S-JPOWER-ER-001） | JPOWER,TEPCO,KEPCO,CHUBU | revalidated | XFER-equipment-CROSS | 電源開発の本体は技術者・運転者型で全1,140件を本体名義で発表するが、空調は15件（建物主題5件）で、発表はダム・ボイラ・ガス化・揚水・石炭灰・脱硫に集中し、子会社名義でも空調0件。『本体の役割』を領域横断で分類すると技術者・運転者型の例外になる。役割を設備領域（プラント・土木／建物・需要側）ごとに定義し直すべき。 |
| K-JPOWER-ER-002 | H-XE-03 | 電源開発 ESGデータ FY2023〜FY2025（S-JPOWER-E-002） | JPOWER,KEPCO,SUMITOMO_CORP | revalidated | XFER-equipment-CROSS | 発電事業者の国内Scope1のFY2024 +6.4%は石炭使用+5.6%・発電+4.2%の活動量（稼働）が主項で、分解式『資産イベント＋定義変更＋調達属性＋運用効率』のいずれにも当たらない。またFY2025はScope1 -5.7%（海外-25.8%）をScope2の定義変更+93万tが相殺し、合計の年変化が5%未満に隠れる。燃焼資産を持つ主体では活動量項を加え、項別に検定すべき。 |
| K-TEPCO-ER-002 | H-XE-01 | TEPCO | TEPCO | revalidated | XFER-equipment-CROSS | 東京電力グループ内で、DCを運用する持分法会社アット東京の名義の文献は0件、設計会社の東電設計は全187件中空調2件。役割『運転者』『設計者』は対象分野（建築設備か否か）と運転の内製・委託を限定しないと名義の所在を予測できない。 |
| K-SOJITZ-ER-001 | H-XE-05 | SOJITZ（本体発表2023〜2025、Ellis Air・Freestateの自社サイト） | SOJITZ | revalidated | XFER-equipment-CROSS-validation | H-XE-05は「商社の省エネ事業会社」を熱源設備を所有・運転し運用便益を収益として受ける主体に分類するが、双日の省エネ・空調事業会社（McClure、Ellis Air、Climatech、Freestate）は顧客設備の設計・施工・保守の請負主体で、運用便益は設備所有者に帰属し、事業会社には工事・保守売上として戻る。所有・運転型はNGGとのBTM-PPA計画にとどまる。仮説の機構（運転責任主体に便益と性能指標が帰属）とは整合するが、商社事業会社の例示が誤分類。 |
