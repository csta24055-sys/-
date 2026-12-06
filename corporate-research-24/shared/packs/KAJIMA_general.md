# 証拠パック｜KAJIMA｜general（正本台帳からの自動生成・引用は各レコードIDで行う）

## 法人同定

```json
{
 "status": "verified",
 "legal_name": "鹿島建設株式会社",
 "legal_name_en": "Kajima Corporation",
 "corporate_number": "8010401006744",
 "securities_code": "1812",
 "listed": true,
 "established": "1930-03（株式会社鹿島組設立）／創業1840",
 "headquarters": "東京都港区元赤坂一丁目3番1号",
 "boundaries": [
  {
   "period": "1840〜1930",
   "entity": "大岩／鹿島組",
   "relation": "predecessor",
   "scope_note": "個人事業・組織",
   "source_ids": [
    "S-KAJIMA-G-001",
    "S-KAJIMA-G-006"
   ]
  },
  {
   "period": "1930〜1947",
   "entity": "株式会社鹿島組",
   "relation": "predecessor",
   "scope_note": "同一法人の旧商号",
   "source_ids": [
    "S-KAJIMA-G-001",
    "S-KAJIMA-G-006"
   ]
  },
  {
   "period": "1947〜現在",
   "entity": "鹿島建設株式会社",
   "relation": "self",
   "scope_note": "単体と連結（子会社219・関連106）を区別。持分法含む",
   "source_ids": [
    "S-KAJIMA-G-001"
   ]
  },
  {
   "period": "2010-03〜",
   "entity": "鹿島道路株式会社",
   "relation": "subsidiary",
   "scope_note": "完全子会社化（連結子会社）",
   "source_ids": [
    "S-KAJIMA-G-001"
   ]
  }
 ],
 "consolidation_notes": "有報は連結（5セグメント）と提出会社（土木・建築・開発事業等）を併記。従業員・給与は提出会社、売上・利益は連結を区別して使用。法人番号は未取得。",
 "single_source_fields": [
  "corporate_number"
 ],
 "verification_issues": [],
 "source_ids": [
  "S-KAJIMA-G-001",
  "S-KAJIMA-G-002",
  "S-KAJIMA-G-006",
  "S-KAJIMA-E-001",
  "S-KAJIMA-E-009",
  "S-KAJIMA-E-010",
  "S-KAJIMA-E-019"
 ]
}
```

## 資料（24）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-013 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 1812.T (Kajima Corporation) | https://query1.finance.yahoo.com/v8/finance/chart/1812.T?range=max&interval=1mo&events=div,split |
| S-GCN-G-005 | securities_report | 鹿島建設（EDINET提出） | 2013-06 | FY2012 (2012-04-01〜2013-03-31) | partial |  | 鹿島建設 有価証券報告書 第116期（EDINET S000DTOJ） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S000DTOJ.pdf |
| S-GCN-G-006 | securities_report | 鹿島建設（EDINET提出） | 2015-06 | FY2014 (2014-04-01〜2015-03-31) | partial |  | 鹿島建設 有価証券報告書 第118期（EDINET S1004YQZ） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S1004YQZ.pdf |
| S-GCN-G-007 | securities_report | 鹿島建設（EDINET提出） | 2018-06 | FY2017 (2017-04-01〜2018-03-31) | partial | S-KAJIMA-E-003 | 鹿島建設 有価証券報告書 第121期（EDINET S100D6JZ） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100D6JZ.pdf |
| S-GCN-G-008 | securities_report | 鹿島建設（EDINET提出） | 2020-06 | FY2019 (2019-04-01〜2020-03-31) | partial | S-KAJIMA-E-002 | 鹿島建設 有価証券報告書 第123期（EDINET S100J072） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100J072.pdf |
| S-GCN-G-010 | securities_report | 大成建設（EDINET提出） | 2017-06 | FY2016 (2016-04-01〜2017-03-31) | partial | S-GCN-E-018 | 大成建設 有価証券報告書 第157期（EDINET S100AMTW） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100AMTW.pdf |
| S-GCN-G-015 | securities_report | 大林組（EDINET提出） | 2018-06 | FY2017 (2017-04-01〜2018-03-31) | partial |  | 大林組 有価証券報告書 第114期（EDINET S100DD1L） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100DD1L.pdf |
| S-GCN-G-022 | secondary_index | IRBANK（第三者集約サイト） | None | 2009〜2026年の有報提出一覧 | partial |  | IRBANK 決算まとめ（1803清水建設・1812鹿島建設・1801大成建設・1802大林組・E00169竹中工務店）書類ID一覧 | https://irbank.net/1801/results |
| S-KAJIMA-G-001 | securities_report | 鹿島建設株式会社（EDINET提出） | 2026-06-24 | FY2025 (2025-04-01〜2026-03-31) | partial | S-KAJIMA-E-001 | 鹿島建設 有価証券報告書 第129期（2025年4月〜2026年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YGGI.pdf |
| S-KAJIMA-G-002 | securities_report | 鹿島建設株式会社（EDINET提出） | 2017-06 | FY2016 (2016-04-01〜2017-03-31)；経営指標はFY20 | partial |  | 鹿島建設 有価証券報告書 第120期（平成28年4月〜平成29年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100AF55.pdf |
| S-KAJIMA-G-003 | securities_report | 鹿島建設株式会社（EDINET提出） | 2022-06 | FY2021 (2021-04-01〜2022-03-31)；経営指標はFY20 | partial | S-KAJIMA-E-004 | 鹿島建設 有価証券報告書 第125期（2021年4月〜2022年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100OBLA.pdf |
| S-KAJIMA-G-004 | securities_report | 鹿島建設株式会社（EDINET提出） | 2019-06 | FY2018 (2018-04-01〜2019-03-31) | partial |  | 鹿島建設 有価証券報告書 第122期（2018年4月〜2019年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100G4O0.pdf |
| S-KAJIMA-G-005 | securities_report | 鹿島建設株式会社（EDINET提出） | 2024-06 | FY2023 (2023-04-01〜2024-03-31) | partial | S-KAJIMA-E-008 | 鹿島建設 有価証券報告書 第127期（2023年4月〜2024年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100TP3I.pdf |
| S-KAJIMA-G-006 | corporate_history | 鹿島建設株式会社 | None | 1840〜2020 | full | S-KAJIMA-E-010 | 鹿島 沿革（企業情報） | https://www.kajima.co.jp/prof/history/ |
| S-KAJIMA-G-007 | recruitment | 鹿島建設株式会社 | None | 2026〜2028年入社向け | partial |  | 鹿島 新卒採用サイト トップ（職種一覧） | https://www.kajima.co.jp/prof/recruit/new/ |
| S-KAJIMA-G-008 | government | 国土交通省関東地方整備局建政部 | 2026-10-23 | 2026-10〜2027-03 | full |  | 建設業者に対する監督処分について（令和8年10月23日） | https://www.ktr.mlit.go.jp/kisha/kisha_03814.pdf |
| S-KAJIMA-G-009 | diet_record | 国立国会図書館 国会会議録検索システム | 2018-02-08 | 2018-02 | partial | S-SHIMIZU-G-006 | 第196回国会 衆議院予算委員会 2018年2月8日 発言（リニア中央新幹線工事の談合疑惑） | https://kokkai.ndl.go.jp/txt/119605261X00820180208/398 |
| S-KAJIMA-G-010 | diet_record | 国立国会図書館 国会会議録検索システム | 2018-01-30 | 2018-01 | partial | S-SHIMIZU-G-007 | 参議院 議院運営委員会 2018年1月30日 発言（スーパーゼネコン4社の談合疑惑への言及） | https://kokkai.ndl.go.jp/txt/119614024X00420180130/71 |
| S-KAJIMA-G-011 | news | NetIB-News（データ・マックス） | 2021-03-16 | 1840〜2021 | partial |  | 【企業研究】鹿島の創業家物語 女系家族への大政奉還は「ジ・エンド」（前） | https://data-max.co.jp/article/40641 |
| S-KAJIMA-G-012 | corporate_history | CiNii Research（鹿島建設 2022刊） | 2022 | 社史書誌（1971・1980・2003・2022刊の4系列） | metadata_only |  | 鹿島建設社史2001年-2020年（書誌記録） | https://cir.nii.ac.jp/crid/1970023484919926086 |
| S-KAJIMA-G-013 | news | coki.jp | 2026 | 2026-01〜2026-06 | metadata_only |  | 鹿島 社長急逝・後任人事に関する報道（検索結果で存在のみ確認） | https://coki.jp/article/column/67577/ |
| S-KAJIMA-G-014 | government | 公正取引委員会 | 2020-12-22 | 2020-12 | not_retrieved | S-SHIMIZU-E-017 | 公正取引委員会 排除措置命令・課徴金納付命令報道発表（2020-12-22） | https://www.jftc.go.jp/houdou/pressrelease/2020/dec/201222.html |
| S-SHIMIZU-G-003 | securities_report | 関東財務局長提出（EDINET） | None | FY2018 (2018-04-01〜2019-03-31) | partial |  | 清水建設 有価証券報告書 第117期（EDINET S100G7RN） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100G7RN.pdf |
| S-TAKENAKA-G2-004 | securities_report | 株式会社竹中工務店 / 金融庁EDINET | 2018-03-27 | 第80期(2017年12月期) | full |  | 有価証券報告書 第80期(2017年12月期) 株式会社竹中工務店 (EDINET S100CLF1) | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100CLF1.pdf |

## 査読記録の範囲と限界（24）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-SHIMIZU-G-003 | S-SHIMIZU-G-003 | partial | 自社の説明であり、事案の事実認定自体はMLIT資料等と照合が必要。引当金の期列（前期列＝第116期）は表見出しから判断。課徴金確定額・命令内容は本資料では未確認。 |
| R-KAJIMA-G-001 | S-KAJIMA-G-001 | partial | 186頁中の上記範囲のみ。関係会社一覧・財務諸表本体・注記の大半・ガバナンス詳細（取締役会活動回数等）・サステナビリティ詳細は未読。離職率の数値は抽出できず（「離職状況及び対応」の記載行のみ確認）。会社自己報告で独立性は低い。 |
| R-KAJIMA-G-002 | S-KAJIMA-G-002 | partial | 経営方針・役員の詳細・ガバナンス・リスク記載は未読。FY2015(平成27年度)単独の有報(第119期)は未取得で、第120期内の比較表で代替。 |
| R-KAJIMA-G-003 | S-KAJIMA-G-003 | partial | セグメント利益表は期間の特定が不十分なため採用せず。その他未読。 |
| R-KAJIMA-G-004 | S-KAJIMA-G-004 | excerpt | その他は未読。 |
| R-KAJIMA-G-005 | S-KAJIMA-G-005 | excerpt | その他は未読。 |
| R-KAJIMA-G-006 | S-KAJIMA-G-006 | full | 会社公式の自己叙述であり、失敗・危機の記述は少ない（選択バイアス）。年表は主要事項の抜粋。curlで取得（WebFetchは403）。 |
| R-KAJIMA-G-007 | S-KAJIMA-G-007 | partial | 研修・初期配属・配属ルールの詳細ページは未取得。 |
| R-KAJIMA-G-008 | S-KAJIMA-G-008 | full | 取引・受注への影響額は記載なし。 |
| R-KAJIMA-G-009 | S-KAJIMA-G-009 | excerpt | 質問者の主張であり事実認定ではない。会議録全体は未読。 |
| R-KAJIMA-G-010 | S-KAJIMA-G-010 | excerpt | 全体未読。 |
| R-KAJIMA-G-011 | S-KAJIMA-G-011 | partial | 前編のみ。2021年時点の記事で、中・後編と最新状況は未確認。報道機関の解釈を含み、検証は有報等で別途要。 |
| R-KAJIMA-G-012 | S-KAJIMA-G-012 | metadata | 本文は未読（図書館資料）。次段階で参照要。 |
| R-KAJIMA-G-013 | S-KAJIMA-G-013 | metadata | 記事本文は開かず。事実認定には使わず、有報の役員経歴で確認できた範囲（2026-01会長兼社長就任）のみ採用。死去の事実・日付は未確認扱い。 |
| R-KAJIMA-G-014 | S-KAJIMA-G-014 | metadata | 未取得。排除措置命令の事実は有報の訴訟注記で確認。課徴金額は未確認。 |
| R-TAKENAKA-G2-004 | S-TAKENAKA-G2-004 | excerpt | リスク・沿革・役員・経理の状況の本文は未精読。 |
| R-GCN-G-005 | S-GCN-G-005 | partial | pdftotextの機械抽出をスクリプトで解析し、一部を目視照合。全文通読ではない。表の改ページ・様式差で取りこぼしがあり得る。 |
| R-GCN-G-006 | S-GCN-G-006 | partial | pdftotextの機械抽出をスクリプトで解析し、一部を目視照合。全文通読ではない。表の改ページ・様式差で取りこぼしがあり得る。 |
| R-GCN-G-007 | S-GCN-G-007 | partial | pdftotextの機械抽出をスクリプトで解析し、一部を目視照合。全文通読ではない。表の改ページ・様式差で取りこぼしがあり得る。 |
| R-GCN-G-008 | S-GCN-G-008 | partial | pdftotextの機械抽出をスクリプトで解析し、一部を目視照合。全文通読ではない。表の改ページ・様式差で取りこぼしがあり得る。 |
| R-GCN-G-010 | S-GCN-G-010 | partial | pdftotextの機械抽出をスクリプトで解析し、一部を目視照合。全文通読ではない。表の改ページ・様式差で取りこぼしがあり得る。 |
| R-GCN-G-015 | S-GCN-G-015 | partial | pdftotextの機械抽出をスクリプトで解析し、一部を目視照合。全文通読ではない。表の改ページ・様式差で取りこぼしがあり得る。 |
| R-GCN-G-022 | S-GCN-G-022 | partial | 二次サイト。書類IDはEDINET原本ダウンロードで正しい会社・期であることを表紙・回次で確認済み。 |
| R-GCN-G-023 | S-KAJIMA-G-008 | full | 処分理由の詳細頁は要点のみ照合 |

## 主張（71）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-KAJIMA-G-001 | fact | 1840〜1947 | history | 当社の創業は1840(天保11)年の鹿島岩吉による「大岩」の店で、1880(明治13)年に鹿島組を名乗って鉄道請負に転身、1930(昭和5)年3月に資本金300万円で株式会社鹿島組を設立、1947年12月に鹿島建設株式会社へ改称した。 | S-KAJIMA-G-001@【沿革】(support); S-KAJIMA-G-006@1840〜1947年の年表(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-002 | fact | 1880〜1930 | history,business | 1880年の鉄道請負進出以降、鉄道・水力発電・ダムなどの土木を手掛け、大正期に建築分野を拡充して総合建設業の基礎を確立した。1899年に台湾・朝鮮での海外工事を開始している。 | S-KAJIMA-G-001@【沿革】冒頭(support); S-KAJIMA-G-006@1880〜1924年(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-003 | fact | 1912〜2015 | history,leaders | 社長・会長の交代は、1912年鹿島精一組長、1938年鹿島守之助社長、1957年鹿島卯女社長、1966年渥美健夫社長、1978年石川六郎社長（鹿島昭一副会長）、1984年鹿島昭一社長、1990年宮崎明社長、1996年梅田貞夫社長、2005年中村満義社長、2015年押味至一社長の順と年表に記載される。 | S-KAJIMA-G-006@1912〜2015年の人事記載(support) | 年表は主要事項の抜粋で、各人の出身部門・同族関係の記載はない。 |
| C-KAJIMA-G-004 | interpretation | 1912〜2021 | history,leaders,governance | 創業家は本家の鹿島家と分家（渥美・石川・平泉）から成るとされ、婿養子による承継が続いた。2021年のトップ人事で渥美氏が退任し創業一族の役員は2名となり、社長は5代続けて非同族となる、と報じられている。 | S-KAJIMA-G-011@前編本文(support) | 前編のみ未検証の報道。同族関係の確定には有報の大株主・役員の続柄等の追加確認が必要。 |
| C-KAJIMA-G-005 | fact | 1949 | history,technology | 1949(昭和24)年に建設業界初の研究所として鹿島建設技術研究所を設立した（社内沿革の自己叙述）。 | S-KAJIMA-G-006@1949年(support) | 「業界初」は会社の自己主張で独立確認なし。 |
| C-KAJIMA-G-006 | fact | 1950〜1986 | history,business | 戦後は1950年にモリソン＝クヌードセン社（米）と沖縄工事で提携してJV方式に先鞭をつけ、1954年に賠償第一号工事（ビルマ）で海外工事へ進出、1964年にロサンゼルスにKAJIMA INTERNATIONAL、1986年にKAJIMA USAを発足させた。 | S-KAJIMA-G-006@1950〜1986年(support); S-KAJIMA-G-001@【沿革】1986年カジマ ユー エス エー設立(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-007 | fact | 1963〜1981 | history,business | 1963年に年間受注高世界第一位(1,368億円)、1968年に霞が関ビルディング完成、1981年に業界初の受注高1兆円を達成と年表にある。 | S-KAJIMA-G-006@1963・1968・1981年(support) | 「世界第一位」は会社の自己叙述。 |
| C-KAJIMA-G-008 | fact | 1978〜1982 | history,culture | 1978年にTQCを導入し、1982年にデミング賞実施賞を受賞した。 | S-KAJIMA-G-006@1978・1982年(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-009 | fact | 2005〜2017 | history,governance | 2005年に執行役員制度を導入し、同年に東京土木支店・東京建築支店・海外支店を開設して東京支店を分離、2017年には海外土木支店を廃止して本社直轄の海外土木事業部を新設した。 | S-KAJIMA-G-001@【沿革】2005年・2017年(support); S-KAJIMA-G-006@2005年(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-010 | fact | 1961〜2022 | history,market | 1961年に東京・大阪証券取引所、1962年に名古屋証券取引所へ上場し、2022年4月に東証プライム・名証プレミアへ移行した。 | S-KAJIMA-G-001@【沿革】(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-011 | fact | 1984〜2022 | history,business | 2010年3月に鹿島道路を株式交換で完全子会社化、1984年に鹿島リース、1985年に鹿島建物総合管理、2022年8月にイートンリアルエステートを設立した。 | S-KAJIMA-G-001@【沿革】(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-012 | fact | FY2025 | business | 当社グループは当社、子会社219社、関連会社106社で構成され、土木・建築・開発事業等・国内関係会社・海外関係会社の5セグメントで開示している。 | S-KAJIMA-G-001@【事業の内容】(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-013 | fact | FY2025 | business | 国内関係会社（鹿島道路、ケミカルグラウト、クリマテック、イリア等の専門工事、鹿島リース、鹿島建物総合管理など）の事業の一部は当社が発注しており、グループ内取引が存在する。 | S-KAJIMA-G-001@【事業の内容】(4)(support) | 取引額は本文範囲では未確認。 |
| C-KAJIMA-G-014 | fact | FY2025 | business,finance | FY2025のセグメント売上高(外部)は土木4,308億円、建築1兆1,809億円、開発事業等927億円、国内関係会社2,711億円、海外関係会社1兆918億円、セグメント利益は土木767億円、建築833億円、開発176億円、国内関係358億円、海外267億円、連結営業利益2,408億円。 | S-KAJIMA-G-001@セグメント情報 当連結会計年度(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-015 | estimate | FY2015〜FY2025 | business,finance | 海外関係会社の外部売上構成比はFY2015(2016-03期)の21.1%、FY2016の22.0%から、FY2025の35.6%へ上昇した（算出値）。一方、FY2025の海外セグメント利益は営業利益合計の約11%にとどまる。 | S-KAJIMA-G-002@セグメント情報 FY2015・FY2016(support); S-KAJIMA-G-001@セグメント情報 FY2025(support) | 比率は当方の算出値。セグメント間取引・調整額を無視。 |
| C-KAJIMA-G-016 | fact | FY2015〜FY2025 | business,finance | 土木事業のセグメント利益は、FY2015の288億円、FY2016の360億円、FY2024の357億円から、FY2025は767億円へ増加した。 | S-KAJIMA-G-002@セグメント利益 FY2015・FY2016(support); S-KAJIMA-G-001@セグメント利益 FY2024・FY2025(support) | FY2025の増加要因（工事採算か一過性か）は未確認。 |
| C-KAJIMA-G-017 | fact | FY2025 | business | 重点分野「生産施設」で半導体・自動車関連を含め4,000億円以上を受注し、国内建設事業を深める戦略の成果として開示している。 | S-KAJIMA-G-001@【経営方針】②成長戦略1)(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-018 | fact | 2015〜FY2025 | business,finance | 成長領域として流通倉庫開発事業を米国から欧州・東南アジア・豪州へ展開しており、倉庫開発床面積は2015年以降の累計で745万㎡に達したとされる。国内賃貸物件は57棟で入居率95%。 | S-KAJIMA-G-001@【経営方針】②成長戦略2)(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-019 | fact | FY2025 | business,finance | 開発事業では共同事業者を招聘して外部資金を活用し、事業リスク低減と資本効率向上を図る方針を実行している。 | S-KAJIMA-G-001@【経営方針】②成長戦略2)・⑤投資計画(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-020 | fact | FY2026予想 | business,finance | 2027年3月期予想は売上高2.9兆円（減収）、営業利益2,000億円、親会社株主純利益1,700億円（中計目標1,300億円以上を大幅に上回る）、売上総利益率は土木20.4%・建築12.0%を予想する。 | S-KAJIMA-G-001@【経営方針】(6)目標とする経営指標(support) | 予想値であり実績ではない。 |
| C-KAJIMA-G-021 | fact | FY2014〜FY2016 | finance,history | 連結経常利益は平成27年3月期（FY2014）214億円（経常利益率約1.3%）から、翌FY2015に1,134億円、FY2016に1,634億円へ急増し、売上高の伸びは1.7兆円→1.8兆円（+7.6%/2期）にとどまった。 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1)(support) | 要因（採算改善・労務/資材・不動産等）は本文範囲では未確認。 |
| C-KAJIMA-G-022 | fact | FY2012〜FY2025 | finance | 自己資本比率は平成25年3月期(FY2012)の19.0%から、FY2016 27.5%、FY2020 40.4%を経てFY2025は39.0%となった。 | S-KAJIMA-G-002@(1)連結経営指標等(support); S-KAJIMA-G-003@(1)連結経営指標等(support); S-KAJIMA-G-001@(1)連結経営指標等(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-023 | fact | FY2012〜FY2025 | finance,market | 1株当たり配当は5円(FY2012-14)→12円(FY2015)→20円(FY2016)と推移し、配当性向は59.6%・103.5%・64.7%・32.0%・25.4%(FY2012〜FY2016)、FY2021〜FY2025は40.2%〜48.2%（FY2025は46.5%）で、現行方針は配当性向40%を目安とする。 | S-KAJIMA-G-002@(1)主要指標 配当(support); S-KAJIMA-G-001@(1)主要指標・【配当政策】(support) | FY2017前後に株式併合とみられる変化があり（EPSの水準変化）、1株あたり値は直接比較不可。併合の実施は本調査範囲で未確認。 |
| C-KAJIMA-G-024 | fact | FY2016・FY2025 | finance | 設備投資額は、FY2016がグループ全体で294億円、FY2025が610億円（当社340億円、国内関係149億円、海外関係141億円）で、いずれも賃貸事業用不動産が中心である。 | S-KAJIMA-G-002@【設備投資等の概要】(support); S-KAJIMA-G-001@【設備投資等の概要】(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-025 | fact | FY2024〜FY2026計画 | finance,business,technology | 中期経営計画(2024〜2026)の3年投資総額は1兆1,600億円（策定時から400億円減）、ネット投資額は4,900億円で、内訳はR&D600億円、デジタル600億円、戦略的投資枠800億円、業務用不動産等700億円、国内開発2,800億円（回収1,300億円）、海外開発6,100億円（回収5,400億円、ネット700億円）。 | S-KAJIMA-G-001@【経営方針】⑤投資計画(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-026 | fact | FY2024〜FY2026 | finance,market | 財務戦略の更新として、ROE13.3%（株主資本コスト約8%）、D/Eレシオ0.7倍程度の維持、配当性向40%目安、政策保有株式を2027年3月期末までに連結純資産の20%未満とする目標（3年売却額900億円程度）、FY2026に400億円の自己株式取得と発行済株式の約5%の消却を示した。 | S-KAJIMA-G-001@【経営方針】財務戦略の更新(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-027 | fact | FY2025 | finance | FY2025の営業CFは1,146億円、投資CF△465億円、財務CF△305億円、期末現金392,273百万円で、財務CFには配当540億円と自己株式取得200億円が含まれる。政策保有株式の売却額は210億円。 | S-KAJIMA-G-001@(1)主要指標・【経営者による分析】(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-028 | fact | FY2025 | finance | FY2025の親会社株主純利益は1,773億円（前期1,258億円）で過去最高益、中計3年累計は計画3,500億円程度から4,700億円以上に上振れる見通しとされる。 | S-KAJIMA-G-001@(1)主要指標・【経営方針】財務戦略(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-029 | fact | FY2025 | finance,business,employment | サプライチェーン強化に1,000億円程度を充当し、工事代金の現金比率を高める支払早期化、建設技能者向けポイントサービス、手当・報奨金拡充を実施している。 | S-KAJIMA-G-001@【経営方針】財務戦略更新ポイント・成果(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-030 | fact | FY2021〜FY2025 | finance | 営業CFは年度による振れが大きく（FY2021 302億円、FY2022 △291億円、FY2023 1,237億円、FY2024 306億円、FY2025 1,146億円）、売上高・利益の伸びと同調しない。 | S-KAJIMA-G-001@(1)連結経営指標等(support) | 運転資本・開発事業支出の内訳は未精査。 |
| C-KAJIMA-G-031 | fact | FY2017〜FY2025 | finance | 連結経常利益は、FY2017の1,797億円をピークにFY2020の1,397億円まで減少し、FY2025に2,404億円へ水準を切り上げた。売上高は同期間に1.83兆円→3.07兆円。 | S-KAJIMA-G-003@(1)連結経営指標等(support); S-KAJIMA-G-001@(1)連結経営指標等(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-032 | fact | 2000-01〜2026-12 | market | 1812.Tの月次株価は2000-01の560円から2026-12-04の4,707円（配当抜き年率換算約8.25%）、最大下落率は2005-12〜2009-10の-78.3%である。 | S-CORE-013@M-CORE-049..052(support) | 既存CORE集計の引用。分割・併合調整後の値。 |
| C-KAJIMA-G-033 | fact | FY2012〜FY2025 | market,finance | 株価収益率(PER)はFY2012の11.4倍、FY2014の38.3倍（利益低水準）、FY2022の7.0倍、FY2025の15.6倍と変動し、直近2年で評価倍率が上昇した。有報は株価上昇を利益成長と株主還元への評価と認識している。 | S-KAJIMA-G-002@(1)主要指標(support); S-KAJIMA-G-001@(1)主要指標・【経営方針】現状分析(support) | 期末株価基準。 |
| C-KAJIMA-G-034 | fact | FY2016・FY2025 | market,governance | 大株主は信託口（日本マスタートラスト15.20%、日本カストディ7.07%）、個人株主3.39%、社員持株会1.84%、公益財団法人鹿島学術振興財団1.55%の順で、FY2016時点も信託口・個人（2.99%）・社員持株会1.74%・同財団1.37%が上位であった。 | S-KAJIMA-G-001@【大株主の状況】(support); S-KAJIMA-G-002@【大株主の状況】(support) | 個人株主と創業家の関係は有報本文では特定されず（未確認）。自己株式除く比率。 |
| C-KAJIMA-G-035 | fact | 2026 | leaders,governance | 2026年6月26日の株主総会後に桐生雅文氏（1984年入社、東京建築支店の新日比谷プロジェクト所長・建築部長、2021年執行役員、2024年常務・横浜支店長、2026年4月副社長）が代表取締役社長に就任する予定と有報に記載され、同年10月の国交省文書でも代表者として記載される。 | S-KAJIMA-G-001@【役員の状況】株主総会後の一覧(support); S-KAJIMA-G-008@処分対象業者 代表者(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-036 | fact | 2015〜2026 | leaders | 押味至一氏（1974年入社、建築管理本部長・関西支店長を経て2015年社長、2021年会長）は2026年1月に代表取締役会長兼社長兼社長執行役員となり、総会後に代表取締役会長に戻る予定。 | S-KAJIMA-G-001@【役員の状況】(support) | 2026年1月の兼務の理由は有報該当範囲に記載なし。 |
| C-KAJIMA-G-037 | interpretation | 2026-01〜2026-06 | leaders,governance | 2026年1月に会長が社長を兼務する異例の体制となり、2026年4月に後任が副社長へ昇格、6月に社長就任という経過を取っている。社長交代の経緯は検索結果上は急逝とされるが記事本文は未確認。 | S-KAJIMA-G-001@【役員の状況】2026年1月(support); S-KAJIMA-G-013@検索結果の要約のみ(context) | 死去の事実は未確認。 |
| C-KAJIMA-G-038 | interpretation | 2026 | leaders,governance | 業務執行取締役・副社長級の経歴は、建築（社長、東京建築支店等）、土木（土木管理本部長）、海外（米国現地法人社長・海外事業本部長を経た副社長）、営業、総務・経営企画・安全環境、財務・監査と複数系統に分かれ、建築・土木の双方が執行の中核を占める。 | S-KAJIMA-G-001@【役員の状況】経歴欄(support) | 個別経歴の読み取りに基づく定性的整理。 |
| C-KAJIMA-G-039 | fact | 2026 | governance,technology | 執行役員の担当には、土木管理本部、建築管理本部、建築設計本部、開発事業本部、営業本部、海外事業本部、エンジニアリング事業本部、研究技術開発担当（専務）、技術研究所長（執行役員）、デジタル推進室等が並ぶ。 | S-KAJIMA-G-001@【役員の状況】執行役員一覧(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-040 | fact | 2026 | governance | 取締役は社外取締役5名を含む11名（任期1年）、監査役は社外3名を含む5名。社外取締役の経歴は元外務省大使、元IHI会長、元三井物産会長、元検事長、経営コンサルタントなど。2026年6月の総会で監査等委員会設置会社へ移行し、取締役14名中社外7名とする議案を提出した。 | S-KAJIMA-G-001@【コーポレート・ガバナンスの状況】・【役員の状況】(support) | 総会での可決結果は本調査範囲で未確認。 |
| C-KAJIMA-G-041 | fact | 2026 | governance | 取締役・監査役の候補指名では「人事委員会」で基本的な考え方等を協議し、取締役会がその助言・提言を踏まえて決定する。役員のうち女性比率は18.7%（16名中3名）。 | S-KAJIMA-G-001@【コーポレート・ガバナンスの状況】・【役員の状況】(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-042 | fact | 2018〜2026-06 | external,supplement,governance | リニア中央新幹線の品川・名古屋駅新設工事に関する独禁法違反事件で、当社と社員は2018-03-23に起訴され、2021-03-01に東京地裁が罰金2億5,000万円（社員は執行猶予付き有罪）、2023-03-02に控訴棄却、上告。公取委からは2020-12-22に排除措置命令を受け、取消訴訟は2024-06に棄却、2025-05に控訴棄却、上告・上告受理申立て中と有報（2026-06）に記載。 | S-KAJIMA-G-001@訴訟等に関する注記（独占禁止法違反事件）(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-043 | fact | 2026-09〜2027-03 | external,supplement,governance,culture | 国交省関東地方整備局は2026-10-23、同事件につき当社の刑が2026年9月19日に確定したとして建設業法に基づき民間の土木工事業の営業停止120日（2026-11-07〜2027-03-06）を命じた。 | S-KAJIMA-G-008@本文・処分理由(support) | 公共工事・建築への影響や受注額への影響は記載なし。 |
| C-KAJIMA-G-044 | interpretation | 2018〜2026 | governance,culture,supplement | 有報（2026-06）は当社が無罪を主張し「競争が存在しない状況」だったと一貫して主張してきたと記し、同時に事業等のリスクで法令違反による刑事・行政処分のリスクとコンプライアンス教育を挙げていた。その後に刑が確定し行政処分が行われた。 | S-KAJIMA-G-001@訴訟等注記・【事業等のリスク】(support); S-KAJIMA-G-008@処分理由(support) | 法的主張と結果の対比であり、倫理的評価は行わない。 |
| C-KAJIMA-G-045 | fact | 2018-01〜2018-02 | external,supplement | 2018年2月の衆院予算委員会で議員が、4社への家宅捜索とリニア工事の受注が各社に分かれている（鹿島3件）旨を指摘し、同年1月の参院議運でも4社の談合疑惑に言及があった（質問者の主張）。 | S-KAJIMA-G-009@発言/398・/404(support); S-KAJIMA-G-010@発言/71(support) | 発言内容は事実認定ではない。 |
| C-KAJIMA-G-046 | fact | FY2025 | external,culture,governance | 事業等のリスクとして、建設業法・独禁法等の法令違反による刑事・行政処分、2024年4月からの時間外労働上限規制への対応（集約化・デジタル化・人員配置・必要工期を考慮した見積）、重大な人身・品質事故を挙げている。 | S-KAJIMA-G-001@【事業等のリスク】(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-047 | fact | FY2025 | external,business | 当社は国内建設市場を高水準の需要が継続する一方で需給ひっ迫が常態化し、構造的な労働力不足と建設コスト上昇が根幹の課題と認識している。 | S-KAJIMA-G-001@【経営方針】(4)経営環境(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-048 | fact | FY2016〜FY2025 | employment,young,mid,senior | 提出会社の従業員数は、FY2016 7,611人（平均43.9歳・勤続18.3年・年間給与947万円）、FY2021 8,080人（44.1歳・18.3年・1,128万円）、FY2025 8,959人（41.2歳・15.7年・1,245万円、前年比+5.1%）。 | S-KAJIMA-G-002@【従業員の状況】(support); S-KAJIMA-G-003@【従業員の状況】(support); S-KAJIMA-G-001@【従業員の状況等】(support) | 平均年間給与は賞与・基準外を含む。 |
| C-KAJIMA-G-049 | fact | FY2016〜FY2025 | employment,business | 連結従業員は16,422人(FY2016)から21,170人(FY2025)へ増加し、海外関係会社が4,369人から6,599人、国内関係会社が4,442人から5,612人、建築事業が5,003人から6,086人に増えた。 | S-KAJIMA-G-002@【従業員の状況】(1)(support); S-KAJIMA-G-001@【従業員の状況】①(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-050 | inference | FY2016〜FY2025 | employment,young,mid | 提出会社の平均年齢・平均勤続の低下（43.9歳→41.2歳、18.3年→15.7年）と従業員数増加（7,611→8,959人）は、直近約10年の採用増による構成の若返りと整合する（推論）。 | S-KAJIMA-G-002@【従業員の状況】(support); S-KAJIMA-G-001@【従業員の状況等】(support) | 年齢別分布・入社年次別採用数は未取得で、中途採用・出向の影響は不明。 |
| C-KAJIMA-G-051 | fact | FY2025 | employment,culture | 社員組合は1946年6月に結成され、2026年3月31日の組合員は8,030人（提出会社従業員8,959人に対して）。結成以来円満に推移とされる。 | S-KAJIMA-G-001@【従業員の状況等】③(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-052 | fact | FY2025 | employment,senior,young,mid,culture | 人材戦略は「人材確保」「人材開発・育成」「エンゲージメント向上」の3本柱で、専門性の高い人材と管理人材の育成、現場の知を持つシニア人材を技術・技能・企業文化の継承に不可欠な人的資本と位置づけ支援を拡充するとしている。 | S-KAJIMA-G-001@【従業員の状況等】(1)人材戦略(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-053 | fact | FY2023〜FY2025 | employment,mid | 総合職女性採用比率は21.1%(2023)→23.2%→22.2%→27.1%(2026年度)、女性管理職比率は2.2%→2.6%→2.9%→3.5%と推移し、目標は2028年度に総合職採用の女性比率30%、2035年度に女性管理職10%。男女賃金差異（女性/男性）は全労働者58.2%、正規雇用60.0%で、同一労働の差ではなく採用区分・等級構成の差によると説明している。 | S-KAJIMA-G-001@【従業員の状況等】指標・⑤(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-054 | fact | FY2022〜FY2025 | employment,culture | 男性社員の育児休業等取得率は64.3%(2022)→92.2%→91.2%→94.3%(2025)、30日以上取得率は31.9%→62.3%。エンゲージメントスコア（25点満点）は17.45(2023)→17.65→17.98(2025)。 | S-KAJIMA-G-001@【従業員の状況等】指標(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-055 | fact | 2026〜2028年入社向け | young,employment | 新卒採用サイトの職種一覧は事務系、土木系、建築技術系、建築設計系、設備技術系、設備設計系、エンジニアリング系、環境系、機電系、数理(情報)系、開発系で、総合職と専門職（建築技術系・設備技術系）の採用区分があり、「研修・キャリア」ページが存在する。 | S-KAJIMA-G-007@職種一覧・採用情報メニュー(support) | 配属・研修・ローテーションの具体的内容は未確認。 |
| C-KAJIMA-G-056 | fact | FY2025 | employment,market,senior | 一定の職務等級以上の従業員を対象に、信託を用いた株式交付型のインセンティブ・プランを導入しており、社員持株会も大株主上位（1.84%）にある。 | S-KAJIMA-G-001@【従業員の状況等】④・【大株主の状況】(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-057 | fact | FY2025 | mid,young,business | 提出会社従業員の所在は本社2,452人、東京建築支店1,467人、東北521人、横浜566人、関東545人、東京土木503人などで、本社・東京圏に多く配置される。 | S-KAJIMA-G-001@【主要な設備の状況】(1)提出会社(support) | 一部支店のみ抽出。 |
| C-KAJIMA-G-058 | fact | FY2025 | culture | 経営理念は「科学的合理主義と人道主義に基づく創造的な進歩と発展」。人材戦略では「人道主義」に基づく家族的な社風を価値創造の源泉の一つとして挙げる。 | S-KAJIMA-G-001@【経営方針】(1)・【従業員の状況等】(1)(support) | 理念の記述と実態の一致は別途検証要。 |
| C-KAJIMA-G-059 | fact | FY2025 | culture,external | 安全衛生・環境・品質を企業経営の根幹とする基本方針を定め、重大な人身事故・品質事故は信用毀損・損害賠償・工程遅延につながるリスクとして管理している。 | S-KAJIMA-G-001@【経営方針】(1)・【事業等のリスク】②(support) | 労災・事故の実績数値は未取得。 |
| C-KAJIMA-G-060 | fact | FY2016〜FY2025 | technology,finance | 研究開発費は、FY2016 82億円、FY2018 139億円、FY2021 173億円、FY2023 207億円、FY2025 242億円と増加した。 | S-KAJIMA-G-002@【研究開発活動】(support); S-KAJIMA-G-004@【研究開発活動】(support); S-KAJIMA-G-003@【研究開発活動】(support); S-KAJIMA-G-005@【研究開発活動】(support); S-KAJIMA-G-001@【研究開発活動】(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-061 | estimate | FY2016〜FY2026計画 | technology,finance | 研究開発費の連結売上高比は約0.45%(FY2016)から約0.79%(FY2025)へ上昇した（算出値）一方、3年投資計画1.16兆円に占めるR&D投資は600億円（約5%）で、投資の大半は開発事業である。 | S-KAJIMA-G-002@R&D費・売上(support); S-KAJIMA-G-001@R&D費・投資計画(support) | 売上高はR&D費総額の開示対象と範囲が一致しない可能性。算出値。 |
| C-KAJIMA-G-062 | fact | FY2025 | technology,business | FY2025の主な技術成果は、自動化施工システムA4CSEL(4機種連携)、UHPFRC耐震補強、制震装置D3SKY-L、光ファイバセンシング、環境配慮型コンクリートCO2-SUICOM、純木質耐火集成材の木造支店ビル（社有林約5,500ha活用）、シンガポールの拠点「The GEAR」における自然換気活用（ASHRAE Technology Awards最優秀賞）。 | S-KAJIMA-G-001@【研究開発活動】・【経営方針】②3)4)(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-063 | fact | FY2025 | technology,governance | 研究組織は専務執行役員の「研究技術開発担当」と、執行役員の「技術研究所長」で構成され、技術研究所本館は東京都調布市にある。外部とは東京大学生産技術研究所、NTT東日本等との共同研究を行っている。 | S-KAJIMA-G-001@【役員の状況】・【研究開発活動】(support) | 会社の自己報告に基づく。 |
| C-KAJIMA-G-064 | fact | 1971〜2022 | supplement,history | 社史は1971年（百三十年史）、1980年（百四十年の歩み）、2003年（1970-2000年）、2022年（2001-2020年）に刊行されている。 | S-KAJIMA-G-012@CiNii書誌(support) | 本文未読。 |
| C-KAJIMA-G-065 | fact | 2020-12 | supplement,external | 公正取引委員会の2020-12-22の報道発表ページは取得できなかった。排除措置命令の存在は有報の記載で確認した。 | S-KAJIMA-G-014@アクセス不可(403)(context); S-KAJIMA-G-001@訴訟等注記(support) | 課徴金額は未確認。 |
| C-GCN-G-002 | estimate | FY2011–FY2025 | margin,panel,out_of_sample | 連結経常利益率（経常利益/売上高、算出値）は FY2011 2.8%、FY2012 1.7%、FY2013 1.8%、FY2014 1.3%、FY2015 6.5%、FY2016 9.0%、FY2017 9.8%、FY2018 8.3%、FY2019 7.3%、FY2020 7.3%、FY2021 7.3%、FY2022 6.6%、FY2023 5.6%、FY2024 5.5%、FY2025 7.8% と推移した。 | S-KAJIMA-G-002@主要な経営指標等の推移（連結）(support); S-KAJIMA-G-003@主要な経営指標等の推移（連結）(support); S-KAJIMA-G-001@主要な経営指標等の推移（連結）(support) | 有報5期表の経常利益と売上高からの算出値。会計方針変更（収益認識基準FY2021〜）・連結範囲の変化を調整していない。竹中は12月決算。 |
| C-GCN-G-007 | fact | FY2013–FY2016 | margin,loss_provision | 鹿島の単体完成工事総利益はFY2013 53,671百万円からFY2014 8,180百万円へ急減し、連結の工事損失引当金残高はFY2013末35,632百万円からFY2014末58,195百万円へ増加した。連結完成工事総利益はFY2013 83,606→FY2014 47,519→FY2015 172,208→FY2016 205,009百万円。 | S-GCN-G-006@連結貸借対照表（工事損失引当金）、連結・個別損益計算書（完成工事総利益）(support); S-KAJIMA-G-002@連結損益計算書（完成工事総利益）(support) | 工事損失引当の内訳案件は未確認。 |
| C-GCN-G-008 | inference | FY2013–FY2016 | cluster,margin,RUN-GCN-G-01 | FY2013→FY2016の連結経常利益率の上昇幅は鹿島+7.2pt、清水+6.4pt、大成+6.0pt、竹中+5.6pt、大林+5.0ptで、5社すべてが同期に4〜8pt上昇した。鹿島のFY2014→FY2016（+7.7pt）は、FY2014の損失計上で起点が低いことの寄与を含む。 | S-KAJIMA-G-002@主要な経営指標等の推移（連結）(support); S-SHIMIZU-G-003@主要な経営指標等の推移（連結）(support); S-GCN-G-010@主要な経営指標等の推移（連結）(support); S-GCN-G-015@主要な経営指標等の推移（連結）(support); S-TAKENAKA-G2-004@主要な経営指標等の推移（連結）(support); S-GCN-G-006@工事損失引当金・完成工事総利益(support) | 利益率の変化は経常段階で、販管費・営業外損益の差を含む。 |
| C-GCN-G-017 | fact | FY2011–FY2025 | segment,overseas,out_of_sample | 鹿島の海外関係会社セグメント営業利益はFY2011 14億円、FY2012 73、FY2013 65、FY2014 111（欧州開発物件売却が主因）、FY2015 75、FY2016 116、FY2017 16（売上総利益率低下・販管費増）、FY2018 62、FY2019 45（建設事業の売上総利益減少）、FY2020 68、FY2021 264（北米開発事業等の売上総利益向上）、FY2022 227、FY2023 169、FY2024 200、FY2025 266億円（開発売上総利益減・建設利益率向上）で、売上高利益率は平均2.2%（0.4〜4.2%）、利益の前年比絶対値の中央値は42%。 | S-GCN-G-005@経営成績等の状況（海外関係会社）(support); S-GCN-G-006@経営成績等の状況（海外関係会社）(support); S-KAJIMA-G-002@経営成績等の状況（海外関係会社）(support); S-GCN-G-007@経営成績等の状況（海外関係会社）(support); S-GCN-G-008@経営成績等の状況（海外関係会社）(support); S-KAJIMA-G-003@経営成績等の状況（海外関係会社）(support); S-KAJIMA-G-005@経営成績等の状況（海外関係会社）(support); S-KAJIMA-G-001@経営成績等の状況（海外関係会社）(support) | 会社の要因説明は自己申告。開発資産売却額の年次系列は未取得。 |
| C-GCN-G-025 | fact | FY2016–FY2025 | capital_allocation | 鹿島の配当性向はFY2016 25.4%からFY2025 46.5%へ上昇し、FY2025の政策保有株式売却額は210億円であった（同年の営業CF 1,146億円）。 | S-KAJIMA-G-001@主要な経営指標等・政策保有株式(support); S-KAJIMA-G-002@主要な経営指標等(support) | 年度別の売却額系列は未取得。 |
| C-GCN-G-027 | fact | 2005–2026 | executive | 鹿島の代表取締役会長兼社長（2026年1月から兼務）は横浜支店長・建築管理本部長・関西支店長を経て社長に就いた経歴が有報に記載されている。 | S-KAJIMA-G-001@【役員の状況】(support) | 氏名は有報記載の役員。社長急逝後の兼務。 |

## 数値（247）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-049 | share_price_first_available_monthly_close | 2000-01-31 | 560.0 | JPY | listed share (ticker 1812.T) | S-CORE-013@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-050 | share_price_latest_monthly_close | 2026-12-04 | 4707.0 | JPY | listed share (ticker 1812.T) | S-CORE-013@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-051 | share_price_max_drawdown_monthly | 2005-12-31→2009-10-31 | -0.7834 | ratio | listed share (ticker 1812.T) | S-CORE-013@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-052 | share_price_cagr_ex_dividend | 2000-01-31〜2026-12-04 | 0.0825 | ratio/yr | listed share (ticker 1812.T) | S-CORE-013@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-KAJIMA-G-001 | net_sales | FY2012 (2012-04-01〜2013-03-31) | 1485019 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-002 | ordinary_income | FY2012 (2012-04-01〜2013-03-31) | 24633 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-003 | net_income_attributable | FY2012 (2012-04-01〜2013-03-31) | 23429 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-004 | equity_ratio | FY2012 (2012-04-01〜2013-03-31) | 19.0 | % | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-005 | net_sales | FY2013 (2013-04-01〜2014-03-31) | 1521191 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-006 | ordinary_income | FY2013 (2013-04-01〜2014-03-31) | 27006 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-007 | net_income_attributable | FY2013 (2013-04-01〜2014-03-31) | 20752 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-008 | equity_ratio | FY2013 (2013-04-01〜2014-03-31) | 20.6 | % | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-009 | net_sales | FY2014 (2014-04-01〜2015-03-31) | 1693658 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-010 | ordinary_income | FY2014 (2014-04-01〜2015-03-31) | 21365 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-011 | net_income_attributable | FY2014 (2014-04-01〜2015-03-31) | 15139 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-012 | equity_ratio | FY2014 (2014-04-01〜2015-03-31) | 23.6 | % | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-013 | net_sales | FY2015 (2015-04-01〜2016-03-31) | 1742700 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-014 | ordinary_income | FY2015 (2015-04-01〜2016-03-31) | 113376 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-015 | net_income_attributable | FY2015 (2015-04-01〜2016-03-31) | 72323 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-016 | equity_ratio | FY2015 (2015-04-01〜2016-03-31) | 25.0 | % | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-017 | net_sales | FY2016 (2016-04-01〜2017-03-31) | 1821805 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-018 | ordinary_income | FY2016 (2016-04-01〜2017-03-31) | 163438 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-019 | net_income_attributable | FY2016 (2016-04-01〜2017-03-31) | 104857 | 百万円 | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-020 | equity_ratio | FY2016 (2016-04-01〜2017-03-31) | 27.5 | % | 連結 | S-KAJIMA-G-002@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-021 | net_sales | FY2017 (2017-04-01〜2018-03-31) | 1830625 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-022 | ordinary_income | FY2017 (2017-04-01〜2018-03-31) | 179716 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-023 | net_income_attributable | FY2017 (2017-04-01〜2018-03-31) | 126778 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-024 | equity_ratio | FY2017 (2017-04-01〜2018-03-31) | 32.5 | % | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-025 | net_sales | FY2018 (2018-04-01〜2019-03-31) | 1974269 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-026 | ordinary_income | FY2018 (2018-04-01〜2019-03-31) | 162901 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-027 | net_income_attributable | FY2018 (2018-04-01〜2019-03-31) | 109839 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-028 | equity_ratio | FY2018 (2018-04-01〜2019-03-31) | 36.0 | % | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-029 | net_sales | FY2019 (2019-04-01〜2020-03-31) | 2010751 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-030 | ordinary_income | FY2019 (2019-04-01〜2020-03-31) | 146645 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-031 | net_income_attributable | FY2019 (2019-04-01〜2020-03-31) | 103242 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-032 | equity_ratio | FY2019 (2019-04-01〜2020-03-31) | 36.5 | % | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-033 | net_sales | FY2020 (2020-04-01〜2021-03-31) | 1907176 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-034 | ordinary_income | FY2020 (2020-04-01〜2021-03-31) | 139729 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-035 | net_income_attributable | FY2020 (2020-04-01〜2021-03-31) | 98522 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-036 | equity_ratio | FY2020 (2020-04-01〜2021-03-31) | 40.4 | % | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-037 | net_sales | FY2021 (2021-04-01〜2022-03-31) | 2079695 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-038 | ordinary_income | FY2021 (2021-04-01〜2022-03-31) | 152103 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-039 | net_income_attributable | FY2021 (2021-04-01〜2022-03-31) | 103867 | 百万円 | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-040 | equity_ratio | FY2021 (2021-04-01〜2022-03-31) | 40.5 | % | 連結 | S-KAJIMA-G-003@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-041 | net_sales | FY2022 (2022-04-01〜2023-03-31) | 2391579 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-042 | ordinary_income | FY2022 (2022-04-01〜2023-03-31) | 156731 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-043 | net_income_attributable | FY2022 (2022-04-01〜2023-03-31) | 111789 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-044 | equity_ratio | FY2022 (2022-04-01〜2023-03-31) | 38.0 | % | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-045 | net_sales | FY2023 (2023-04-01〜2024-03-31) | 2665175 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-046 | ordinary_income | FY2023 (2023-04-01〜2024-03-31) | 150112 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-047 | net_income_attributable | FY2023 (2023-04-01〜2024-03-31) | 115033 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-048 | equity_ratio | FY2023 (2023-04-01〜2024-03-31) | 38.6 | % | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-049 | net_sales | FY2024 (2024-04-01〜2025-03-31) | 2911816 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-050 | ordinary_income | FY2024 (2024-04-01〜2025-03-31) | 160663 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-051 | net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 125817 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-052 | equity_ratio | FY2024 (2024-04-01〜2025-03-31) | 36.4 | % | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-053 | net_sales | FY2025 (2025-04-01〜2026-03-31) | 3067275 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-054 | ordinary_income | FY2025 (2025-04-01〜2026-03-31) | 240420 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-055 | net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 177334 | 百万円 | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-056 | equity_ratio | FY2025 (2025-04-01〜2026-03-31) | 39.0 | % | 連結 | S-KAJIMA-G-001@【主要な経営指標等の推移】(1) | J-GAAP、連結、原値、名目 |
| M-KAJIMA-G-057 | operating_cash_flow | FY2021 (2021-04-01〜2022-03-31) | 30215 | 百万円 | 連結 | S-KAJIMA-G-001@(1)連結経営指標等 | J-GAAP、連結、原値 |
| M-KAJIMA-G-058 | operating_cash_flow | FY2022 (2022-04-01〜2023-03-31) | -29116 | 百万円 | 連結 | S-KAJIMA-G-001@(1)連結経営指標等 | J-GAAP、連結、原値 |
| M-KAJIMA-G-059 | operating_cash_flow | FY2023 (2023-04-01〜2024-03-31) | 123734 | 百万円 | 連結 | S-KAJIMA-G-001@(1)連結経営指標等 | J-GAAP、連結、原値 |
| M-KAJIMA-G-060 | operating_cash_flow | FY2024 (2024-04-01〜2025-03-31) | 30632 | 百万円 | 連結 | S-KAJIMA-G-001@(1)連結経営指標等 | J-GAAP、連結、原値 |
| M-KAJIMA-G-061 | operating_cash_flow | FY2025 (2025-04-01〜2026-03-31) | 114606 | 百万円 | 連結 | S-KAJIMA-G-001@(1)連結経営指標等 | J-GAAP、連結、原値 |
| M-KAJIMA-G-062 | cash_and_equivalents_end | FY2025 (2025-04-01〜2026-03-31) | 392273 | 百万円 | 連結 | S-KAJIMA-G-001@(1)連結経営指標等 | J-GAAP、連結、原値 |
| M-KAJIMA-G-063 | roe | FY2025 (2025-04-01〜2026-03-31) | 13.3 | % | 連結 | S-KAJIMA-G-001@(1)連結経営指標等 | J-GAAP、連結、原値 |
| M-KAJIMA-G-064 | per | FY2025 (2025-04-01〜2026-03-31) | 15.6 | 倍 | 連結 | S-KAJIMA-G-001@(1)連結経営指標等 | 期末株価基準 |
| M-KAJIMA-G-065 | per | FY2022 (2022-04-01〜2023-03-31) | 7.0 | 倍 | 連結 | S-KAJIMA-G-001@(1)連結経営指標等 | 期末株価基準 |
| M-KAJIMA-G-066 | dividend_per_share | FY2025 (2025-04-01〜2026-03-31) | 146.0 | 円 | 提出会社 | S-KAJIMA-G-001@(1)主要指標 | 年間（中間56円含む）。株式併合調整の有無は未確認 |
| M-KAJIMA-G-067 | dividend_payout_ratio | FY2025 (2025-04-01〜2026-03-31) | 46.5 | % | 連結 | S-KAJIMA-G-001@(1)主要指標 | J-GAAP、連結、原値 |
| M-KAJIMA-G-068 | dividend_payout_ratio | FY2016 (2016-04-01〜2017-03-31) | 25.4 | % | 連結 | S-KAJIMA-G-002@(1)主要指標 | J-GAAP、連結、原値 |
| M-KAJIMA-G-069 | capex_group | FY2025 (2025-04-01〜2026-03-31) | 61000 | 百万円 | グループ | S-KAJIMA-G-001@【設備投資等の概要】 | 億円表記610億円を百万円換算。連結調整前 |
| M-KAJIMA-G-070 | capex_group | FY2016 (2016-04-01〜2017-03-31) | 29400 | 百万円 | グループ | S-KAJIMA-G-002@【設備投資等の概要】 | 億円表記294億円を百万円換算。連結調整前 |
| M-KAJIMA-G-071 | rd_expense | FY2016 (2016-04-01〜2017-03-31) | 8200 | 百万円 | 連結 | S-KAJIMA-G-002@【研究開発活動】 | 億円表記を百万円換算（開示は億円単位） |
| M-KAJIMA-G-072 | rd_expense | FY2018 (2018-04-01〜2019-03-31) | 13900 | 百万円 | 連結 | S-KAJIMA-G-004@【研究開発活動】 | 億円表記を百万円換算（開示は億円単位） |
| M-KAJIMA-G-073 | rd_expense | FY2021 (2021-04-01〜2022-03-31) | 17300 | 百万円 | 連結 | S-KAJIMA-G-003@【研究開発活動】 | 億円表記を百万円換算（開示は億円単位） |
| M-KAJIMA-G-074 | rd_expense | FY2023 (2023-04-01〜2024-03-31) | 20700 | 百万円 | 連結 | S-KAJIMA-G-005@【研究開発活動】 | 億円表記を百万円換算（開示は億円単位） |
| M-KAJIMA-G-075 | rd_expense | FY2025 (2025-04-01〜2026-03-31) | 24200 | 百万円 | 連結 | S-KAJIMA-G-001@【研究開発活動】 | 億円表記を百万円換算（開示は億円単位） |
| M-KAJIMA-G-076 | segment_external_sales | FY2025 (2025-04-01〜2026-03-31) | 430767 | 百万円 | 土木事業 | S-KAJIMA-G-001@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-077 | segment_profit | FY2025 (2025-04-01〜2026-03-31) | 76742 | 百万円 | 土木事業 | S-KAJIMA-G-001@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-078 | segment_external_sales | FY2025 (2025-04-01〜2026-03-31) | 1180918 | 百万円 | 建築事業 | S-KAJIMA-G-001@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-079 | segment_profit | FY2025 (2025-04-01〜2026-03-31) | 83292 | 百万円 | 建築事業 | S-KAJIMA-G-001@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-080 | segment_external_sales | FY2025 (2025-04-01〜2026-03-31) | 92676 | 百万円 | 開発事業等 | S-KAJIMA-G-001@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-081 | segment_profit | FY2025 (2025-04-01〜2026-03-31) | 17607 | 百万円 | 開発事業等 | S-KAJIMA-G-001@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-082 | segment_external_sales | FY2025 (2025-04-01〜2026-03-31) | 271117 | 百万円 | 国内関係会社 | S-KAJIMA-G-001@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-083 | segment_profit | FY2025 (2025-04-01〜2026-03-31) | 35774 | 百万円 | 国内関係会社 | S-KAJIMA-G-001@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-084 | segment_external_sales | FY2025 (2025-04-01〜2026-03-31) | 1091795 | 百万円 | 海外関係会社 | S-KAJIMA-G-001@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-085 | segment_profit | FY2025 (2025-04-01〜2026-03-31) | 26655 | 百万円 | 海外関係会社 | S-KAJIMA-G-001@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-086 | segment_external_sales | FY2024 (2024-04-01〜2025-03-31) | 404143 | 百万円 | 土木事業 | S-KAJIMA-G-001@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-087 | segment_profit | FY2024 (2024-04-01〜2025-03-31) | 35703 | 百万円 | 土木事業 | S-KAJIMA-G-001@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-088 | segment_external_sales | FY2024 (2024-04-01〜2025-03-31) | 1052902 | 百万円 | 建築事業 | S-KAJIMA-G-001@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-089 | segment_profit | FY2024 (2024-04-01〜2025-03-31) | 51225 | 百万円 | 建築事業 | S-KAJIMA-G-001@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-090 | segment_external_sales | FY2024 (2024-04-01〜2025-03-31) | 97953 | 百万円 | 開発事業等 | S-KAJIMA-G-001@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-091 | segment_profit | FY2024 (2024-04-01〜2025-03-31) | 27838 | 百万円 | 開発事業等 | S-KAJIMA-G-001@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-092 | segment_external_sales | FY2024 (2024-04-01〜2025-03-31) | 242463 | 百万円 | 国内関係会社 | S-KAJIMA-G-001@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-093 | segment_profit | FY2024 (2024-04-01〜2025-03-31) | 16403 | 百万円 | 国内関係会社 | S-KAJIMA-G-001@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-094 | segment_external_sales | FY2024 (2024-04-01〜2025-03-31) | 1114353 | 百万円 | 海外関係会社 | S-KAJIMA-G-001@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-095 | segment_profit | FY2024 (2024-04-01〜2025-03-31) | 20070 | 百万円 | 海外関係会社 | S-KAJIMA-G-001@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-096 | segment_external_sales | FY2016 (2016-04-01〜2017-03-31) | 296857 | 百万円 | 土木事業 | S-KAJIMA-G-002@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-097 | segment_profit | FY2016 (2016-04-01〜2017-03-31) | 35994 | 百万円 | 土木事業 | S-KAJIMA-G-002@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-098 | segment_external_sales | FY2016 (2016-04-01〜2017-03-31) | 830107 | 百万円 | 建築事業 | S-KAJIMA-G-002@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-099 | segment_profit | FY2016 (2016-04-01〜2017-03-31) | 78610 | 百万円 | 建築事業 | S-KAJIMA-G-002@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-100 | segment_external_sales | FY2016 (2016-04-01〜2017-03-31) | 69869 | 百万円 | 開発事業等 | S-KAJIMA-G-002@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-101 | segment_profit | FY2016 (2016-04-01〜2017-03-31) | 9888 | 百万円 | 開発事業等 | S-KAJIMA-G-002@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-102 | segment_external_sales | FY2016 (2016-04-01〜2017-03-31) | 223999 | 百万円 | 国内関係会社 | S-KAJIMA-G-002@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-103 | segment_profit | FY2016 (2016-04-01〜2017-03-31) | 19594 | 百万円 | 国内関係会社 | S-KAJIMA-G-002@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-104 | segment_external_sales | FY2016 (2016-04-01〜2017-03-31) | 400971 | 百万円 | 海外関係会社 | S-KAJIMA-G-002@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-105 | segment_profit | FY2016 (2016-04-01〜2017-03-31) | 11683 | 百万円 | 海外関係会社 | S-KAJIMA-G-002@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-106 | segment_external_sales | FY2015 (2015-04-01〜2016-03-31) | 307964 | 百万円 | 土木事業 | S-KAJIMA-G-002@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-107 | segment_profit | FY2015 (2015-04-01〜2016-03-31) | 28846 | 百万円 | 土木事業 | S-KAJIMA-G-002@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-108 | segment_external_sales | FY2015 (2015-04-01〜2016-03-31) | 822635 | 百万円 | 建築事業 | S-KAJIMA-G-002@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-109 | segment_profit | FY2015 (2015-04-01〜2016-03-31) | 57437 | 百万円 | 建築事業 | S-KAJIMA-G-002@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-110 | segment_external_sales | FY2015 (2015-04-01〜2016-03-31) | 32767 | 百万円 | 開発事業等 | S-KAJIMA-G-002@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-111 | segment_profit | FY2015 (2015-04-01〜2016-03-31) | 693 | 百万円 | 開発事業等 | S-KAJIMA-G-002@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-112 | segment_external_sales | FY2015 (2015-04-01〜2016-03-31) | 211391 | 百万円 | 国内関係会社 | S-KAJIMA-G-002@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-113 | segment_profit | FY2015 (2015-04-01〜2016-03-31) | 20639 | 百万円 | 国内関係会社 | S-KAJIMA-G-002@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-114 | segment_external_sales | FY2015 (2015-04-01〜2016-03-31) | 367941 | 百万円 | 海外関係会社 | S-KAJIMA-G-002@セグメント情報 | 外部顧客への売上高、J-GAAP |
| M-KAJIMA-G-115 | segment_profit | FY2015 (2015-04-01〜2016-03-31) | 7502 | 百万円 | 海外関係会社 | S-KAJIMA-G-002@セグメント情報 | 営業利益ベース（調整前）、J-GAAP |
| M-KAJIMA-G-116 | employees_parent | FY2016 (2016-04-01〜2017-03-31) | 7611 | 人 | 単体 | S-KAJIMA-G-002@【従業員の状況】 | 就業人員（臨時除く） |
| M-KAJIMA-G-117 | employees_parent | FY2021 (2021-04-01〜2022-03-31) | 8080 | 人 | 単体 | S-KAJIMA-G-003@【従業員の状況】 | 就業人員（臨時除く） |
| M-KAJIMA-G-118 | employees_parent | FY2025 (2025-04-01〜2026-03-31) | 8959 | 人 | 単体 | S-KAJIMA-G-001@【従業員の状況】 | 就業人員（臨時除く） |
| M-KAJIMA-G-119 | average_age_parent | FY2016 (2016-04-01〜2017-03-31) | 43.9 | 歳 | 単体 | S-KAJIMA-G-002@【従業員の状況】 | 平均 |
| M-KAJIMA-G-120 | average_age_parent | FY2021 (2021-04-01〜2022-03-31) | 44.1 | 歳 | 単体 | S-KAJIMA-G-003@【従業員の状況】 | 平均 |
| M-KAJIMA-G-121 | average_age_parent | FY2025 (2025-04-01〜2026-03-31) | 41.2 | 歳 | 単体 | S-KAJIMA-G-001@【従業員の状況】 | 平均 |
| M-KAJIMA-G-122 | average_tenure_parent | FY2016 (2016-04-01〜2017-03-31) | 18.3 | 年 | 単体 | S-KAJIMA-G-002@【従業員の状況】 | 平均 |
| M-KAJIMA-G-123 | average_tenure_parent | FY2021 (2021-04-01〜2022-03-31) | 18.3 | 年 | 単体 | S-KAJIMA-G-003@【従業員の状況】 | 平均 |
| M-KAJIMA-G-124 | average_tenure_parent | FY2025 (2025-04-01〜2026-03-31) | 15.7 | 年 | 単体 | S-KAJIMA-G-001@【従業員の状況】 | 平均 |
| M-KAJIMA-G-125 | average_annual_salary_parent | FY2016 (2016-04-01〜2017-03-31) | 9473.671 | 千円 | 単体 | S-KAJIMA-G-002@【従業員の状況】 | 賞与・基準外賃金含む |
| M-KAJIMA-G-126 | average_annual_salary_parent | FY2021 (2021-04-01〜2022-03-31) | 11279.551 | 千円 | 単体 | S-KAJIMA-G-003@【従業員の状況】 | 賞与・基準外賃金含む |
| M-KAJIMA-G-127 | average_annual_salary_parent | FY2025 (2025-04-01〜2026-03-31) | 12454.406 | 千円 | 単体 | S-KAJIMA-G-001@【従業員の状況】 | 賞与・基準外賃金含む |
| M-KAJIMA-G-128 | employees_consolidated | FY2016 (2016-04-01〜2017-03-31) | 16422 | 人 | 連結 | S-KAJIMA-G-002@【従業員の状況】 | 就業人員 |
| M-KAJIMA-G-129 | employees_consolidated | FY2025 (2025-04-01〜2026-03-31) | 21170 | 人 | 連結 | S-KAJIMA-G-001@【従業員の状況】 | 就業人員 |
| M-KAJIMA-G-130 | employees_overseas_segment | FY2016 (2016-04-01〜2017-03-31) | 4369 | 人 | 海外関係会社 | S-KAJIMA-G-002@【従業員の状況】 | 就業人員 |
| M-KAJIMA-G-131 | employees_overseas_segment | FY2025 (2025-04-01〜2026-03-31) | 6599 | 人 | 海外関係会社 | S-KAJIMA-G-001@【従業員の状況】 | 就業人員 |
| M-KAJIMA-G-132 | female_manager_ratio | FY2025 (2026-04-01時点) | 3.5 | % | 単体 | S-KAJIMA-G-001@人材戦略 指標 | 女性活躍推進法基準 |
| M-KAJIMA-G-133 | female_hiring_ratio_sogoshoku | FY2025 (2026年度入社) | 27.1 | % | 単体 | S-KAJIMA-G-001@人材戦略 指標 | 総合職採用 |
| M-KAJIMA-G-134 | male_childcare_leave_rate | FY2025 | 94.3 | % | 単体 | S-KAJIMA-G-001@人材戦略 指標 | 育休等取得率 |
| M-KAJIMA-G-135 | engagement_score | FY2025 | 17.98 | 点 | 単体 | S-KAJIMA-G-001@人材戦略 指標 | 25点満点 |
| M-KAJIMA-G-136 | gender_pay_ratio_all | FY2025 | 58.2 | % | 単体 | S-KAJIMA-G-001@男女賃金差異 | 男性=100 |
| M-KAJIMA-G-137 | union_members | FY2025 (2026-03-31) | 8030 | 人 | 単体 | S-KAJIMA-G-001@【従業員の状況等】③ | 組合員数 |
| M-KAJIMA-G-138 | top_shareholder_trust_bank | FY2025 (2026-03-31) | 15.2 | % | 提出会社 | S-KAJIMA-G-001@【大株主の状況】 | 日本マスタートラスト信託銀行(信託口) |
| M-KAJIMA-G-139 | strategic_shareholdings_sold | FY2025 | 21000 | 百万円 | 連結 | S-KAJIMA-G-001@【経営方針】財務戦略 | 売却額210億円 |
| M-KAJIMA-G-140 | investment_plan_gross_3yr | FY2024〜FY2026計画 | 1160000 | 百万円 | グループ | S-KAJIMA-G-001@⑤投資計画 | 更新後計画値 |
| M-KAJIMA-G-141 | investment_plan_net_3yr | FY2024〜FY2026計画 | 490000 | 百万円 | グループ | S-KAJIMA-G-001@⑤投資計画 | 更新後計画値 |
| M-KAJIMA-G-142 | net_income_forecast | FY2026 (2026-04-01〜2027-03-31) 予想 | 170000 | 百万円 | 連結 | S-KAJIMA-G-001@(6)目標とする経営指標 | 会社予想値 |
| M-KAJIMA-G-143 | share_price_latest_monthly_close_ref | 2026-12-04 | 4707.0 | 円 | 1812.T | S-CORE-013@M-CORE-050 | 参照（CORE） |
| M-KAJIMA-G-144 | rd_to_sales_ratio_calc | FY2025 (2025-04-01〜2026-03-31) | 0.79 | % | 連結 | S-KAJIMA-G-001@算出：242億/30,673億 | 当方算出値 |
| M-KAJIMA-G-145 | rd_to_sales_ratio_calc | FY2016 (2016-04-01〜2017-03-31) | 0.45 | % | 連結 | S-KAJIMA-G-002@算出：82億/18,218億 | 当方算出値 |
| M-KAJIMA-G-146 | overseas_sales_share_calc | FY2025 (2025-04-01〜2026-03-31) | 35.6 | % | 連結 | S-KAJIMA-G-001@セグメント売上/連結売上 | 当方算出値 |
| M-KAJIMA-G-147 | overseas_sales_share_calc | FY2016 (2016-04-01〜2017-03-31) | 22.0 | % | 連結 | S-KAJIMA-G-002@セグメント売上/連結売上 | 当方算出値 |
| M-GCN-G-001 | ordinary_margin_consolidated_calc | FY2008 | 0.82 | % | 連結 | S-GCN-G-005@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益15999.0百万円/売上高1948540.0百万円から算出 |
| M-GCN-G-002 | ordinary_margin_standalone_calc | FY2008 | 0.79 | % | 単体(提出会社) | S-GCN-G-005@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益11771.0百万円/売上高1491936.0百万円から算出 |
| M-GCN-G-003 | ordinary_margin_consolidated_calc | FY2009 | 0.55 | % | 連結 | S-GCN-G-005@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益9011.0百万円/売上高1637362.0百万円から算出 |
| M-GCN-G-004 | ordinary_margin_standalone_calc | FY2009 | 0.61 | % | 単体(提出会社) | S-GCN-G-005@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益7530.0百万円/売上高1244411.0百万円から算出 |
| M-GCN-G-005 | ordinary_margin_consolidated_calc | FY2010 | 1.32 | % | 連結 | S-GCN-G-006@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益17502.0百万円/売上高1325679.0百万円から算出 |
| M-GCN-G-006 | ordinary_margin_standalone_calc | FY2010 | 0.6 | % | 単体(提出会社) | S-GCN-G-006@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益5786.0百万円/売上高970413.0百万円から算出 |
| M-GCN-G-007 | ordinary_margin_consolidated_calc | FY2011 | 2.84 | % | 連結 | S-GCN-G-006@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益41343.0百万円/売上高1457754.0百万円から算出 |
| M-GCN-G-008 | ordinary_margin_standalone_calc | FY2011 | 2.17 | % | 単体(提出会社) | S-GCN-G-006@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益23856.0百万円/売上高1100424.0百万円から算出 |
| M-GCN-G-009 | tokumei_ratio_building | FY2011 | 48.9 | % | 単体(提出会社)・建築工事 | S-GCN-G-005@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-010 | orders_received_building_standalone | FY2011 | 747837.0 | 百万円 | 単体(提出会社)・建築 | S-GCN-G-005@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-011 | ordinary_margin_consolidated_calc | FY2012 | 1.66 | % | 連結 | S-KAJIMA-G-002@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益24633.0百万円/売上高1485019.0百万円から算出 |
| M-GCN-G-012 | ordinary_margin_standalone_calc | FY2012 | 1.14 | % | 単体(提出会社) | S-KAJIMA-G-002@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益12214.0百万円/売上高1069925.0百万円から算出 |
| M-GCN-G-013 | tokumei_ratio_building | FY2012 | 52.8 | % | 単体(提出会社)・建築工事 | S-GCN-G-005@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-014 | orders_received_building_standalone | FY2012 | 754704.0 | 百万円 | 単体(提出会社)・建築 | S-GCN-G-005@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-015 | ordinary_margin_consolidated_calc | FY2013 | 1.78 | % | 連結 | S-GCN-G-007@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益27006.0百万円/売上高1521191.0百万円から算出 |
| M-GCN-G-016 | ordinary_margin_standalone_calc | FY2013 | 0.92 | % | 単体(提出会社) | S-GCN-G-007@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益9574.0百万円/売上高1046007.0百万円から算出 |
| M-GCN-G-017 | tokumei_ratio_building | FY2013 | 45.4 | % | 単体(提出会社)・建築工事 | S-GCN-G-006@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-018 | orders_received_building_standalone | FY2013 | 841830.0 | 百万円 | 単体(提出会社)・建築 | S-GCN-G-006@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-019 | ordinary_margin_consolidated_calc | FY2014 | 1.26 | % | 連結 | S-GCN-G-007@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益21365.0百万円/売上高1693658.0百万円から算出 |
| M-GCN-G-020 | ordinary_margin_standalone_calc | FY2014 | 0.15 | % | 単体(提出会社) | S-GCN-G-007@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益1666.0百万円/売上高1141014.0百万円から算出 |
| M-GCN-G-021 | tokumei_ratio_building | FY2014 | 59.6 | % | 単体(提出会社)・建築工事 | S-GCN-G-006@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-022 | orders_received_building_standalone | FY2014 | 742538.0 | 百万円 | 単体(提出会社)・建築 | S-GCN-G-006@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-023 | ordinary_margin_consolidated_calc | FY2015 | 6.51 | % | 連結 | S-GCN-G-008@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益113376.0百万円/売上高1742700.0百万円から算出 |
| M-GCN-G-024 | ordinary_margin_standalone_calc | FY2015 | 7.0 | % | 単体(提出会社) | S-GCN-G-008@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益81683.0百万円/売上高1166147.0百万円から算出 |
| M-GCN-G-025 | tokumei_ratio_building | FY2015 | 51.0 | % | 単体(提出会社)・建築工事 | S-KAJIMA-G-002@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-026 | orders_received_building_standalone | FY2015 | 902092.0 | 百万円 | 単体(提出会社)・建築 | S-KAJIMA-G-002@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-027 | ordinary_margin_consolidated_calc | FY2016 | 8.97 | % | 連結 | S-GCN-G-008@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益163438.0百万円/売上高1821805.0百万円から算出 |
| M-GCN-G-028 | ordinary_margin_standalone_calc | FY2016 | 10.68 | % | 単体(提出会社) | S-GCN-G-008@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益128524.0百万円/売上高1203845.0百万円から算出 |
| M-GCN-G-029 | tokumei_ratio_building | FY2016 | 65.0 | % | 単体(提出会社)・建築工事 | S-GCN-G-007@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-030 | orders_received_building_standalone | FY2016 | 940273.0 | 百万円 | 単体(提出会社)・建築 | S-GCN-G-007@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-031 | ordinary_margin_consolidated_calc | FY2017 | 9.82 | % | 連結 | S-KAJIMA-G-003@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益179716.0百万円/売上高1830625.0百万円から算出 |
| M-GCN-G-032 | ordinary_margin_standalone_calc | FY2017 | 12.55 | % | 単体(提出会社) | S-KAJIMA-G-003@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益146284.0百万円/売上高1165175.0百万円から算出 |
| M-GCN-G-033 | tokumei_ratio_building | FY2017 | 47.1 | % | 単体(提出会社)・建築工事 | S-GCN-G-007@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-034 | orders_received_building_standalone | FY2017 | 845356.0 | 百万円 | 単体(提出会社)・建築 | S-GCN-G-007@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-035 | ordinary_margin_consolidated_calc | FY2018 | 8.25 | % | 連結 | S-KAJIMA-G-003@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益162901.0百万円/売上高1974269.0百万円から算出 |
| M-GCN-G-036 | ordinary_margin_standalone_calc | FY2018 | 10.35 | % | 単体(提出会社) | S-KAJIMA-G-003@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益132504.0百万円/売上高1280366.0百万円から算出 |
| M-GCN-G-037 | tokumei_ratio_building | FY2018 | 44.1 | % | 単体(提出会社)・建築工事 | S-GCN-G-008@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-038 | orders_received_building_standalone | FY2018 | 1074060.0 | 百万円 | 単体(提出会社)・建築 | S-GCN-G-008@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-039 | ordinary_margin_consolidated_calc | FY2019 | 7.29 | % | 連結 | S-KAJIMA-G-005@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益146645.0百万円/売上高2010751.0百万円から算出 |
| M-GCN-G-040 | ordinary_margin_standalone_calc | FY2019 | 9.24 | % | 単体(提出会社) | S-KAJIMA-G-005@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益120593.0百万円/売上高1305057.0百万円から算出 |
| M-GCN-G-041 | tokumei_ratio_building | FY2019 | 49.1 | % | 単体(提出会社)・建築工事 | S-GCN-G-008@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-042 | orders_received_building_standalone | FY2019 | 794967.0 | 百万円 | 単体(提出会社)・建築 | S-GCN-G-008@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-043 | ordinary_margin_consolidated_calc | FY2020 | 7.33 | % | 連結 | S-KAJIMA-G-005@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益139729.0百万円/売上高1907176.0百万円から算出 |
| M-GCN-G-044 | ordinary_margin_standalone_calc | FY2020 | 9.61 | % | 単体(提出会社) | S-KAJIMA-G-005@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益114285.0百万円/売上高1189562.0百万円から算出 |
| M-GCN-G-045 | tokumei_ratio_building | FY2020 | 41.2 | % | 単体(提出会社)・建築工事 | S-KAJIMA-G-003@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-046 | orders_received_building_standalone | FY2020 | 867291.0 | 百万円 | 単体(提出会社)・建築 | S-KAJIMA-G-003@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-047 | ordinary_margin_consolidated_calc | FY2021 | 7.31 | % | 連結 | S-KAJIMA-G-001@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益152103.0百万円/売上高2079695.0百万円から算出 |
| M-GCN-G-048 | ordinary_margin_standalone_calc | FY2021 | 7.42 | % | 単体(提出会社) | S-KAJIMA-G-001@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益92403.0百万円/売上高1244923.0百万円から算出 |
| M-GCN-G-049 | tokumei_ratio_building | FY2021 | 44.6 | % | 単体(提出会社)・建築工事 | S-KAJIMA-G-003@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-050 | orders_received_building_standalone | FY2021 | 882275.0 | 百万円 | 単体(提出会社)・建築 | S-KAJIMA-G-003@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-051 | ordinary_margin_consolidated_calc | FY2022 | 6.55 | % | 連結 | S-KAJIMA-G-001@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益156731.0百万円/売上高2391579.0百万円から算出 |
| M-GCN-G-052 | ordinary_margin_standalone_calc | FY2022 | 7.21 | % | 単体(提出会社) | S-KAJIMA-G-001@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益103309.0百万円/売上高1432774.0百万円から算出 |
| M-GCN-G-053 | tokumei_ratio_building | FY2022 | 45.1 | % | 単体(提出会社)・建築工事 | S-KAJIMA-G-005@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-054 | orders_received_building_standalone | FY2022 | 1102857.0 | 百万円 | 単体(提出会社)・建築 | S-KAJIMA-G-005@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-055 | ordinary_margin_consolidated_calc | FY2023 | 5.63 | % | 連結 | S-KAJIMA-G-001@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益150112.0百万円/売上高2665175.0百万円から算出 |
| M-GCN-G-056 | ordinary_margin_standalone_calc | FY2023 | 7.4 | % | 単体(提出会社) | S-KAJIMA-G-001@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益114964.0百万円/売上高1552950.0百万円から算出 |
| M-GCN-G-057 | tokumei_ratio_building | FY2023 | 38.8 | % | 単体(提出会社)・建築工事 | S-KAJIMA-G-005@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-058 | orders_received_building_standalone | FY2023 | 1358535.0 | 百万円 | 単体(提出会社)・建築 | S-KAJIMA-G-005@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-059 | ordinary_margin_consolidated_calc | FY2024 | 5.52 | % | 連結 | S-KAJIMA-G-001@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益160663.0百万円/売上高2911816.0百万円から算出 |
| M-GCN-G-060 | ordinary_margin_standalone_calc | FY2024 | 8.14 | % | 単体(提出会社) | S-KAJIMA-G-001@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益126985.0百万円/売上高1560016.0百万円から算出 |
| M-GCN-G-061 | tokumei_ratio_building | FY2024 | 45.0 | % | 単体(提出会社)・建築工事 | S-KAJIMA-G-001@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-062 | orders_received_building_standalone | FY2024 | 1334668.0 | 百万円 | 単体(提出会社)・建築 | S-KAJIMA-G-001@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-063 | ordinary_margin_consolidated_calc | FY2025 | 7.84 | % | 連結 | S-KAJIMA-G-001@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益240420.0百万円/売上高3067275.0百万円から算出 |
| M-GCN-G-064 | ordinary_margin_standalone_calc | FY2025 | 11.11 | % | 単体(提出会社) | S-KAJIMA-G-001@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益190064.0百万円/売上高1710084.0百万円から算出 |
| M-GCN-G-065 | tokumei_ratio_building | FY2025 | 52.7 | % | 単体(提出会社)・建築工事 | S-KAJIMA-G-001@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-066 | orders_received_building_standalone | FY2025 | 1555678.0 | 百万円 | 単体(提出会社)・建築 | S-KAJIMA-G-001@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-345 | overseas_sales | FY2011 | 1650.0 | 億円 | 連結セグメント | S-GCN-G-005@経営成績等の状況（セグメント別） | 本文記載(前期値) |
| M-GCN-G-346 | overseas_sales | FY2012 | 2233.0 | 億円 | 連結セグメント | S-GCN-G-005@経営成績等の状況（セグメント別） | 本文記載 |
| M-GCN-G-347 | overseas_sales | FY2013 | 2638.0 | 億円 | 連結セグメント | S-GCN-G-006@経営成績等の状況（セグメント別） | 本文記載(前期値) |
| M-GCN-G-348 | overseas_sales | FY2014 | 3401.0 | 億円 | 連結セグメント | S-GCN-G-006@経営成績等の状況（セグメント別） | 本文記載 |
| M-GCN-G-349 | overseas_sales | FY2015 | 3679.0 | 億円 | 連結セグメント | S-KAJIMA-G-002@経営成績等の状況（セグメント別） | 本文記載(前期値) |
| M-GCN-G-350 | overseas_sales | FY2016 | 4009.0 | 億円 | 連結セグメント | S-KAJIMA-G-002@経営成績等の状況（セグメント別） | 本文記載 |
| M-GCN-G-351 | overseas_sales | FY2017 | 4371.0 | 億円 | 連結セグメント | S-GCN-G-007@経営成績等の状況（セグメント別） | 本文記載 |
| M-GCN-G-352 | overseas_sales | FY2018 | 4559.0 | 億円 | 連結セグメント | S-GCN-G-008@経営成績等の状況（セグメント別） | 本文記載(前期値) |
| M-GCN-G-353 | overseas_sales | FY2019 | 4690.0 | 億円 | 連結セグメント | S-GCN-G-008@経営成績等の状況（セグメント別） | 本文記載 |
| M-GCN-G-354 | overseas_sales | FY2020 | 4891.0 | 億円 | 連結セグメント | S-KAJIMA-G-003@経営成績等の状況（セグメント別） | 本文記載(前期値) |
| M-GCN-G-355 | overseas_sales | FY2021 | 6239.0 | 億円 | 連結セグメント | S-KAJIMA-G-003@経営成績等の状況（セグメント別） | 本文記載 |
| M-GCN-G-356 | overseas_sales | FY2022 | 7392.0 | 億円 | 連結セグメント | S-KAJIMA-G-005@経営成績等の状況（セグメント別） | 本文記載(前期値) |
| M-GCN-G-357 | overseas_sales | FY2023 | 8596.0 | 億円 | 連結セグメント | S-KAJIMA-G-005@経営成績等の状況（セグメント別） | 本文記載 |
| M-GCN-G-358 | overseas_sales | FY2024 | 11145.0 | 億円 | 連結セグメント | S-KAJIMA-G-001@経営成績等の状況（セグメント別） | 本文記載(前期値) |
| M-GCN-G-359 | overseas_sales | FY2025 | 10919.0 | 億円 | 連結セグメント | S-KAJIMA-G-001@経営成績等の状況（セグメント別） | 本文記載 |
| M-GCN-G-360 | overseas_op_profit | FY2011 | 14.0 | 億円 | 連結セグメント | S-GCN-G-005@経営成績等の状況（セグメント別） | 本文記載(前期値) |
| M-GCN-G-361 | overseas_op_profit | FY2012 | 73.0 | 億円 | 連結セグメント | S-GCN-G-005@経営成績等の状況（セグメント別） | 本文記載 |
| M-GCN-G-362 | overseas_op_profit | FY2013 | 65.0 | 億円 | 連結セグメント | S-GCN-G-006@経営成績等の状況（セグメント別） | 本文記載(前期値) |
| M-GCN-G-363 | overseas_op_profit | FY2014 | 111.0 | 億円 | 連結セグメント | S-GCN-G-006@経営成績等の状況（セグメント別） | 本文記載（欧州開発物件売却が主因） |
| M-GCN-G-364 | overseas_op_profit | FY2015 | 75.0 | 億円 | 連結セグメント | S-KAJIMA-G-002@経営成績等の状況（セグメント別） | 本文記載(前期値) |
| M-GCN-G-365 | overseas_op_profit | FY2016 | 116.0 | 億円 | 連結セグメント | S-KAJIMA-G-002@経営成績等の状況（セグメント別） | 本文記載（売上総利益率向上） |
| M-GCN-G-366 | overseas_op_profit | FY2017 | 16.0 | 億円 | 連結セグメント | S-GCN-G-007@経営成績等の状況（セグメント別） | 本文記載（売上総利益率低下・販管費増） |
| M-GCN-G-367 | overseas_op_profit | FY2018 | 62.0 | 億円 | 連結セグメント | S-GCN-G-008@経営成績等の状況（セグメント別） | 本文記載(前期値) |
| M-GCN-G-368 | overseas_op_profit | FY2019 | 45.0 | 億円 | 連結セグメント | S-GCN-G-008@経営成績等の状況（セグメント別） | 本文記載（建設事業の売上総利益減少） |
| M-GCN-G-369 | overseas_op_profit | FY2020 | 68.0 | 億円 | 連結セグメント | S-KAJIMA-G-003@経営成績等の状況（セグメント別） | 本文記載(前期値) |
| M-GCN-G-370 | overseas_op_profit | FY2021 | 264.0 | 億円 | 連結セグメント | S-KAJIMA-G-003@経営成績等の状況（セグメント別） | 本文記載（北米開発事業等の売上総利益向上） |
| M-GCN-G-371 | overseas_op_profit | FY2022 | 227.0 | 億円 | 連結セグメント | S-KAJIMA-G-005@経営成績等の状況（セグメント別） | 本文記載(前期値) |
| M-GCN-G-372 | overseas_op_profit | FY2023 | 169.0 | 億円 | 連結セグメント | S-KAJIMA-G-005@経営成績等の状況（セグメント別） | 本文記載（米国開発売却益は計上も前期を下回る） |
| M-GCN-G-373 | overseas_op_profit | FY2024 | 200.0 | 億円 | 連結セグメント | S-KAJIMA-G-001@経営成績等の状況（セグメント別） | 本文記載(前期値) |
| M-GCN-G-374 | overseas_op_profit | FY2025 | 266.0 | 億円 | 連結セグメント | S-KAJIMA-G-001@経営成績等の状況（セグメント別） | 本文記載（開発売上総利益減・建設利益率向上） |

## 仮説（全版・全状態 15）

- **H-KAJIMA-G-01** v1 状態=candidate 置換元=- 作成=KAJIMA-general-W1 企業=KAJIMA
  - 主張：FY2014からFY2016の経常利益の急増は、売上量の増加ではなく受注採算（選別受注・価格転嫁）の構造的改善による。
  - 予測：FY2014→FY2016で売上増が1割未満に対し経常利益は5倍超（実測：売上+7.6%、経常+665%）; 同期間に同業他社でも需給ひっ迫期に利益率が連動して上昇する; 需給緩和時（FY2019〜FY2020）に利益率は低下する(FY2017経常1,797億→FY2020 1,397億) ／ 反証条件：粗利率の改善が小さく、利益増の大半が不動産売却益・為替・一過性益等で説明される場合
- **H-KAJIMA-G-02** v1 状態=candidate 置換元=- 作成=KAJIMA-general-W1 企業=KAJIMA
  - 主張：海外・国内開発事業は「投資→共同事業化・売却による回収」の資本循環で運営され、売上構成は海外へ拡大する一方で利益寄与は売却時期に支配されて振れやすい。
  - 予測：海外売上比率は22%(FY2016)→35.6%(FY2025)と上昇しつつ、海外セグメント利益は比率ほど増えず年度間変動が大きい; 計画上の海外ネット投資/グロス投資は約11%(700/6,100億円)にとどまる; 金融環境悪化時には投資・回収時期の後ろ倒しと計画ネット投資の削減が起きる(実測:計画400億円減) ／ 反証条件：海外セグメント利益が売上と同率で安定して増加し、開発資産売却額との相関が見られない場合
- **H-KAJIMA-G-03** v1 状態=candidate 置換元=- 作成=KAJIMA-general-W1 企業=KAJIMA
  - 主張：法令違反事件は、発覚から行政処分までに約8〜9年の時間遅れを持つ抵抗として作用し、公式の無罪主張・コンプライアンス方針と最終結果の乖離が業績ではなく受注制約（営業停止）として現れる。
  - 予測：営業停止期間(2026-11-07〜2027-03-06)中の民間土木外部売上は低下するが、土木事業全体の業績は公共工事比率が高ければ限定的; 事件発覚(2017-12)から刑確定(2026-09)まで約9年; 同事件の他社（大成建設）で同様の処分と業績影響が観測される ／ 反証条件：FY2026〜FY2027に民間土木売上・受注・利益率に有意な低下が見られず、かつ指名停止等の他の制約も業績に影響しない場合
- **H-KAJIMA-G-04** v1 状態=candidate 置換元=- 作成=KAJIMA-general-W1 企業=KAJIMA
  - 主張：「技術立社」「R&D強化」の公式発信は研究費の絶対額の増加と整合するが、資本配分上のR&D比重は小さく、成長投資の主力は不動産開発である。
  - 予測：R&D費は売上比0.45%→0.79%と上昇しつつ、3年投資計画に占める割合は約5%; R&D比重は計画更新でも変わらない(計画600億円据え置き); デジタル投資は計画比+100億円増で増加(実測) ／ 反証条件：R&D費が開発事業投資を上回る、またはR&D比重が計画で顕著に高まる場合
- **H-GCN-G-004** v2 状態=registered 置換元=H-KAJIMA-G-01 作成=XFER-general-GCN-W2 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA
  - 主張：総合建設5社の利益率は業界共通の需給・コスト局面で大半（分散の約8割）が決まり、企業固有成分は大型工事の損失計上（工事損失引当の急増）が集中する年に限られる。鹿島のFY2014→FY2016の利益急増は共通局面とFY2014損失計上の反動の合成である。
  - 予測：FY2026–FY2028を加えた5社パネルでも年次共通成分は分散の60%以上; 残差が−1.5pt以下となる企業×年では、当該年度の有報に工事損失引当金の大幅増または大型工事の採算悪化の記載がある; FY2000–FY2010（未使用期間）でも年次共通成分は50%以上 ／ 反証条件：未使用期間（FY2000–FY2010またはFY2026–FY2030）で年次共通成分が分散の50%未満となる、または残差−1.5pt以下の年の過半で損失計上の記載がない。
  - 改訂理由：原版の鹿島固有の「受注採算の構造改善」は、同期の同業4社の同幅上昇と年次共通成分79%により識別できず、起点FY2014は損失計上年だったため、クラスタ共通因子＋企業固有の損失年に再定式化。
- **H-GCN-G-005** v2 状態=registered 置換元=H-KAJIMA-G-02 作成=XFER-general-GCN-W2 企業=KAJIMA
  - 主張：鹿島の海外関係会社セグメントは売上拡大に対し低い利益率（概ね0.4〜4.5%）で推移し、年度利益は開発物件の売却と建設採算の双方で大きく振れる（前年比絶対値の中央値30%以上）。
  - 予測：FY2026–FY2028の海外セグメント利益率は各年4.5%未満; 同期間の海外営業利益の前年比絶対値のうち少なくとも1年は30%超; 会社の増減要因説明に開発売却と建設採算の双方が現れる ／ 反証条件：海外セグメント利益率が2年連続で5%以上となり、かつ利益の前年比変動が±15%以内で安定する（構造的な採算改善）。
  - 改訂理由：原版予測「利益は比率ほど増えない」がFY2015→FY2025（利益3.55倍>売上2.97倍）で不成立、変動要因も売却時期単独でなかったため、変動の源泉を二元化し水準・変動幅の予測に置換。
- **H-GCN-G-006** v2 状態=registered 置換元=H-KAJIMA-G-03 作成=XFER-general-GCN-W2 企業=KAJIMA,TAISEI,OBAYASHI,SHIMIZU
  - 主張：リニア中央新幹線事件では、処分の内容（民間土木の営業停止120日等）は4社でほぼ同じで、処分までの時間遅れは事件の性質でなく事後対応（減免申請・有罪受入れ vs 無罪主張・係争）で決まり、係争企業は約8年遅れて同じ処分を受ける。民間土木の営業停止は連結利益率に可視の影響を残さない。
  - 予測：鹿島・大成のFY2026–FY2027の連結経常利益率の5社平均からの残差は、営業停止を理由として−1.5pt以下に落ちない; 両社の土木セグメント利益の減少が会社説明で営業停止に帰属される年は生じない（あっても前年比−10%以内） ／ 反証条件：鹿島または大成で、営業停止期間を含む年度に土木セグメント利益が前年比−20%以上減少し、会社が主因を営業停止と説明する。
  - 改訂理由：同じ事件で大林・清水が約1年で処分を終えたため、時間遅れを係争選択に帰属し4社比較の形に再定式化。
- **H-GCN-G-007** v2 状態=registered 置換元=H-KAJIMA-G-04 作成=XFER-general-GCN-W2 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA
  - 主張：総合建設5社の研究開発費は売上高の0.5〜1.5%に収まり、年次の不動産・開発投資額を下回る。技術重視の公式発信は研究開発費の絶対額の増加とは一致するが、年次資本配分の比重は不動産・開発に置かれる。
  - 予測：FY2026–FY2027の各社の研究開発費/売上高は0.5〜1.5%; 同期間の各社で年次の不動産・開発の設備投資額（または開発投資実績）が研究開発費を上回る ／ 反証条件：いずれかの社で研究開発費が年次の不動産・開発投資を上回る、または研究開発費/売上高が2%を超える。
  - 改訂理由：費用（R&D）と3年投資計画の比較という定義上の問題を年次フロー比較に修正し、同業4社でも同じ構造が観察されたためクラスタ仮説化。
- **H-GCN-G-009** v1 状態=registered 置換元=- 作成=XFER-general-GCN-W2 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA
  - 主張：建築採算の急落（2021〜2024年の5社のトラフ）は、資材・労務費の急騰局面で、固定価格の手持ち工事残高（とくに競争受注で取った大型建築）が厚い企業ほど深く、手持ち工事の消化に応じて1〜3年の時期差で現れる。受注量の増減そのものは原因ではない。
  - 予測：FY2020末の建築繰越高/建築完成工事高が大きい社ほど、FY2020–25のトラフの深さが大きい（5社で順位相関>0）; FY2019–FY2021の建築競争受注比率（100−特命）が高い社ほどトラフが深い; トラフ後の回復期（FY2024–25）は5社同時に起こる ／ 反証条件：手持ち工事残高比率・競争受注比率のいずれもトラフの深さと負または無相関（順位相関≤0）、またはトラフの時期が手持ち工事の消化と無関係（残高の薄い社が先に深い損失を出す）。
  - 改訂理由：H-TAISEI-G-01（受注量急増説）の棄却後の代替説。受注急増を伴わない大成の採算崩落と、トラフの時期・深さが社ごとに異なる事実（C-GCN-G-026）を説明する候補として新規登録。本タスクでは検証しない。
- **H-GCN-G-011** v2 状態=registered 置換元=H-OBAYASHI-G-01 作成=XFER-general-GCN-W2 企業=OBAYASHI,SHIMIZU,KAJIMA,TAISEI,TAKENAKA
  - 主張：総合建設の単体利益率の変化は、同期および1〜3期前の建築受注量の変化ではほとんど予測できず（業界共通成分を除いた相関／r／<0.25）、受注の急減年にも同期の利益率は低下しない。利益率は手持ち工事の採算と業界共通局面で決まる。
  - 予測：FY2026–FY2028を加えた5社パネルで、受注伸び率と共通成分除去後の利益率変化の相関はk=0〜3のすべてで／r／<0.25; 次に単体建築受注が−20%超減少する事例の過半で、同期の単体経常利益率は前年以上 ／ 反証条件：延長パネルで受注伸び率と1〜2期後の利益率変化の相関が／r／≥0.4（同符号で安定）となる、または受注急減年の過半で同期の利益率が1pt以上低下する。
  - 改訂理由：原版のうち「受注は1〜2期遅れて利益に反映」は分布ラグ相関で支持されず、大林FY2021の急落は受注変化を伴わなかったため、受注と利益率の切り離しのみを残して再定式化。
- **H-GCN-G-012** v2 状態=registered 置換元=H-OBAYASHI-G-03 作成=XFER-general-GCN-W2 企業=OBAYASHI,SHIMIZU,KAJIMA,TAISEI,TAKENAKA
  - 主張：総合建設5社で公表される法令違反（談合・虚偽報告・安全関係）の事案は、官公庁・準公共発注の大型土木（JV代表を含む）に偏って発生する。
  - 予測：2027–2030年に5社で新たに公表される法令違反・行政処分の過半が、官公庁・準公共発注の土木案件に関するもの ／ 反証条件：2027–2030年の新規事案の過半が民間建築案件（単独施工を含む）に関するもの。
  - 改訂理由：原版の「圧力が閾値を決める」は観測量を持たず、リニア事件の4社同時発生は業界慣行説とも同等に整合して識別できない。竹中の民間建築での労災隠し（K-GCN-G-007）もあり、案件類型別の発生頻度を予測する形に変更。
- **H-GCN-G-016** v1 状態=registered 置換元=- 作成=XFER-general-GCN-W2 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA
  - 主張：建築の特命比率は企業固有の採算先行指標ではなく、需給逼迫局面に5社で同時に上昇する共通指標である（2020–23年の38〜41%から2025年55%へ）。
  - 予測：FY2026–FY2027の5社平均建築特命比率は45%以上を維持; 5社平均特命比率の年次変化と5社平均利益率の年次変化は同符号の年が多い（同期） ／ 反証条件：需給逼迫が続く（5社平均利益率が上昇する）年に5社平均特命比率が5pt以上低下する、または企業固有の特命比率変化が企業固有の利益率変化を1〜2期先行する（年次効果除去後r≥0.4）。
  - 改訂理由：H-TAKENAKA-G-01の棄却（H-GCN-G-013）に伴い、観察された特命比率の5社同時上昇を説明する代替の最小仮説として新規登録。本タスクでは検証しない。
- **H-XG-01** v1 状態=registered 置換元=- 作成=XFER-general-CROSS-W4 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SANKI,SHINRYO,KANDENKO,EXEO
  - 主張：建設サプライチェーンでは、投入コストの急騰局面に、長い固定価格の手持ち工事を抱える元請（総合建設）が採算の圧縮を負担し、施工能力が逼迫する専門工事層（空調設備・電気通信工事の上場大手）は約2年で価格を改定して採算を上げる。利益率の年次変化には層をまたぐ共通成分（約5割）があるが、コスト急騰期には層ごとに位相がずれる（リスク配分の層構造）。
  - 予測：次に建築工事費デフレーターが2年連続で年+5%以上上昇する局面では、総合建設5社の利益率中央値が2年累計で1pt以上低下し、空調設備・電気通信工事の上場大手（高砂・三機・関電工）の利益率は同期間に低下しない（−1pt以内）; HVC・EICの利益率変化とデフレーター上昇率の相関は2年遅れ（k=2）で正、総合建設では同年（k=0）で負となる関係がFY2026〜FY2030を加えても維持される; コストが落ち着いた局面（デフレーター上昇率が年2%未満）では、層間の位相差が消え、3クラスタの利益率変化は同方向に動く ／ 反証条件：FY2026〜FY2030のコスト上昇局面で、専門工事層（高砂・三機・関電工の2社以上）の利益率が総合建設と同時に1pt以上低下する、または総合建設の利益率がコスト上昇年に専門工事層より大きく上昇する場合。HVC・EICのk=2相関が負に転じる場合。
- **H-XG-02** v1 状態=registered 置換元=- 作成=XFER-general-CROSS-W4 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SANKI,KANDENKO,EXEO,MEC,KEPCO,CHUBU,JPOWER,TEPCO
  - 主張：本体（提出会社）人員の連結人員に対する弾性は業種ではなく成長経路で決まる：グループ外からの取り込み（M&A）による連結増加には本体がほぼ反応せず（弾性≈0）、本体が施工・運営を担う内部成長には0.4〜1.2で反応する。グループ内の分社では連結が保存され本体が段差で減る。総合商社・エクシオの非弾性（<0.2）は、成長の大半が子会社層・M&Aで起きることの帰結である。
  - 予測：FY2026〜FY2028に連結+10%以上のM&Aがあった年は、業種を問わず本体人員の変化が±5%以内; 総合建設・空調設備・関電工の長期弾性（境界変更を除く5年以上の窓）は0.3以上を維持; グループ内分社では連結人員の変化が±3%以内（電力・不動産以外の業種を含む） ／ 反証条件：M&A年に本体人員が+10%以上増える例が2件以上出る、または内部成長が主の企業（総合建設・関電工）で長期弾性が0.2未満となる場合。
- **H-XG-05** v1 状態=registered 置換元=- 作成=XFER-general-CROSS-W4 企業=KAJIMA,TAISEI,OBAYASHI,SHIMIZU,CHUBU,KEPCO
  - 主張：違反事件の処分時期が企業の事後対応（係争か受入れか）で分岐するのは、処分が刑事判決の確定を要件とする経路（建設業法の営業停止など）に限られ、公取委の行政処分が先行する経路では係争企業も他社と同日に命令を受け、係争は命令後の取消訴訟として進む。
  - 予測：今後の独禁法事件で、刑事告発を伴わない行政処分では、係争を表明した企業の命令日は受入れ企業と同日になる; 刑事告発を伴う建設談合で無罪を主張した企業の建設業法上の処分は、刑事確定まで行われない ／ 反証条件：行政処分先行の事件で、係争を表明した企業だけ命令が1年以上遅れる例が出る、または刑事事件の係争企業が確定前に建設業法上の営業停止を受ける例が出る場合。

## 検証（9）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|
| V-GCN-G-005 | H-KAJIMA-G-01 | mixed | True | FY2011–FY2025 | XFER-general-GCN-W2 (opus/high) | 形成期間（FY2014→FY2016）の比較対象として同業4社の同期の利益率変化を計算（RUN-GCN-G-01）し、反動（前期損失計上）の競合仮説をFY2014有報の工事損失引当金・完成工事総利益で点検。FY2011–FY2025の5社パネルで共通成分の比率を推定。 | 反証条件（粗利率改善が小さく一過性益で説明）は不成立：利益増は完成工事総利益の増加（連結476→2,050億円、FY2014→FY2016）による。予測2（同業も連動）は成立し、5社とも同期に+5〜+7pt。予測3（需給緩和期の低下）も成立。ただし(1)年次共通成分が分散の79%を占め、鹿島固有の受注採算改善とは識別できない、(2)FY2014は損失計上年で反動を含む（鹿島の残差−2.5pt）。機構を業界共通の需給局面＋企業固有の損失計上年としてクラスタ仮説に改訂（H-GCN-G-004）。 | K-GCN-G-005 |
| V-GCN-G-006 | H-KAJIMA-G-02 | mixed | True | FY2011–FY2025 | XFER-general-GCN-W2 (opus/high) | 形成に使っていないFY2011–FY2014・FY2017–FY2023の海外関係会社セグメントの売上・営業利益と会社の要因説明（有報8本）を収集し、予測1（利益が売上比率ほど増えない）と利益変動の源泉を判定。 | 海外利益は変動が大きい（前年比絶対値中央値42%、利益率0.4〜4.2%）点は仮説と整合し反証条件（売上と同率で安定増加）は不成立。しかしFY2015→FY2025では利益3.55倍が売上2.97倍を上回り予測1は不成立。大きな変動7回のうち開発売却が主因と説明されたのは3回（FY2014・FY2021・FY2023）、建設採算が主因は4回で、「売却時期に支配」は過大。改訂（H-GCN-G-005）。 | K-GCN-G-009 |
| V-GCN-G-007 | H-KAJIMA-G-03 | mixed | True | 2017-12〜2026-11 | XFER-general-GCN-W2 (opus/high) | 同一事件の他3社の処分経路を過程追跡（process tracing）。大成が同日に同種の営業停止を受けたか（S-KAJIMA-G-008）、大林・清水の処分時期、2019年営業停止期の大林の利益率残差（RUN-GCN-G-01）を確認。 | 予測3（他社＝大成で同様の処分）は成立（2026-10-23に大成も同一処分）。予測2（約9年）は鹿島・大成で成立。しかし大林・清水は同じ事件で約1年で処分を終えており、時間遅れは事件の性質でなく係争選択で決まる（K-GCN-G-006）。業績影響については、大林の2019年営業停止期（FY2018–19）の利益率残差は±1.5pt未満で可視の影響がなく、「業績影響は限定的」の方向を支持（鹿島・大成のFY2026–27は未観測）。処分遅れの決定因を事後対応に置く改訂（H-GCN-G-006）。 | K-GCN-G-006 |
| V-GCN-G-008 | H-KAJIMA-G-04 | supports | True | FY2016–FY2025 | XFER-general-GCN-W2 (opus/high) | 同業4社のFY2025の研究開発費/売上高と不動産・開発投資を比較（転用）し、鹿島固有かを判定。費用と投資の比較という定義上の問題を点検。 | 研究開発費/売上高は5社で0.63〜1.12%に収まり、不動産・開発投資が研究開発費を上回る構造は大林・大成・竹中でも観察され、鹿島固有ではなくクラスタ共通。予測1・3は記述として成立、反証条件は不成立。ただし費用（R&D）と3年投資計画の比較は性質が異なる（競合仮説2が妥当）。年次フロー同士の比較とクラスタ化で改訂（H-GCN-G-007）。 |  |
| V-XG-005 | H-GCN-G-009 | contradicts | True | FY2011〜FY2025（局面比較はFY2020〜FY20 | XFER-general-CROSS-W4 (opus/high) | 異業種（層）転用：国交省の建築工事費デフレーター（S-XG-001、各クラスタ検証が未使用）を局面変数として、空調設備2社・電気通信工事2社の利益率をFY2020→FY2023のコスト急騰局面で比較（RUN-XG-02 [1][2]）。 | 総合建設5社はコスト+14.1%の局面で−0.1〜−8.2pt低下（仮説と整合）。しかし受注残が売上の0.7〜1.6年分ある空調設備2社は+0.5・+4.1pt、関電工+1.4pt、エクシオ−0.8ptで、固定価格の手持ち工事という条件だけでは採算崩落は再現しない。総合建設のプールでは同年の相関がr=−0.21（傾き−0.20pt/1%）と弱く、専門工事層では2年後に正（r=+0.43〜+0.46）。元請という位置と専門工事層の価格改定力が必要条件とみられる（H-XG-01）。 | K-XG-001 |
| V-XG-006 | H-GCN-G-004 | mixed | True | 2014〜2025 | XFER-general-CROSS-W4 (opus/high) | 異業種（層）転用：9社（GCN5・HVC2・EIC2）の利益率変化を企業ごとに標準化し、全社共通の年次成分・クラスタ×年成分・企業残差に分解（2014〜2025年の共通10年、RUN-XG-02 [3]）。 | 全社共通の年次成分53.5%、クラスタ×年17.6%、企業残差28.9%。共通局面は層をまたいで存在する（クラスタ平均の相関GCN–HVC 0.53、GCN–EIC 0.58、HVC–EIC 0.81）が、総合建設内部の79.2%より小さく、2021〜2023年は層で位相がずれる。「局面支配」は同一層内では強く、層をまたぐと約半分に下がる。 |  |
| V-XG-008 | H-GCN-G-011 | supports | True | FY2013〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：空調設備の受注残カバレッジ・受注成長と粗利率の関係（HVC-W2の記録、GCN-W2は未使用）で、受注量と利益率の切り離しを検定。 | 高砂FY2013〜FY2020でカバレッジと粗利率の相関r=0.45（n=7）と弱く、FY2021〜FY2025の+11ptはカバレッジ変化（0.90→1.05年）に不釣り合い。三機はカバレッジ0.72〜0.85年でほぼ一定のまま+6.4pt。受注量・残高は利益率を決めないという切り離しは空調設備でも成立。 |  |
| V-XG-015 | H-GCN-G-006 | mixed | True | 2021〜2023 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：電力カルテル（公取委の行政処分、2023年）で、係争企業と受入れ企業の処分時期を比較（S-XG-003、新規取得）。 | 係争を選んだ中部電力・同ミライズも命令は2023年3月30日で、他の違反事業者と同日。係争は命令後の取消訴訟として進み、処分時期は分岐しなかった。「事後対応で遅れが決まる」は刑事確定を処分要件とする経路に固有（H-XG-05）。 | K-XG-007 |
| V-XG-019 | H-GCN-G-007 | mixed | True | FY2004〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：研究開発費/売上高の帯（0.5〜1.5%）と「研究開発<不動産・開発投資」を電気通信工事・空調設備で点検。 | 電気通信工事は関電工0.18〜0.45%、エクシオ0.02〜0.16%（定義変更前）と帯の下限を下回る。空調設備の高砂は研究開発1,133〜2,971百万円で単体売上比0.5〜1.1%と帯内、設備投資が研究開発を上回る（FY2021〜FY2024）。帯は総合建設と空調設備に共通だが電気通信工事には当てはまらない。 |  |

## 転用（20）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|
| X-GCN-G-002 | H-TAKENAKA-G-01 | TAKENAKA | KAJIMA | partially_supported | V-GCN-G-015 | 鹿島単独ではlag1 r=+0.55（n=14）と正だが、FY2014の特命59.6%後の改善は損失計上の反動と5社同時の局面を含み、年次効果を除くとプールでは無関係。 |
| X-GCN-G-006 | H-TAISEI-G-01 | TAISEI | KAJIMA | refuted | V-GCN-G-009 | 鹿島の受注+21〜27%の4事例で3pt以上の低下なし（K-GCN-G-004）。 |
| X-GCN-G-009 | H-OBAYASHI-G-01 | OBAYASHI | KAJIMA | partially_supported | V-GCN-G-012 | 鹿島2019（受注−26%）は翌期売上−8.8%で合致、同期利益率は−1.1pt（5社平均−0.5）と弱く低下。 |
| X-GCN-G-011 | H-KAJIMA-G-03 | KAJIMA | TAISEI | supported | V-GCN-G-007 | 大成は鹿島と同じく無罪主張・係争を選び、2026-10-23に同一の営業停止処分を受けた（C-GCN-G-018）。 |
| X-GCN-G-012 | H-KAJIMA-G-03 | KAJIMA | OBAYASHI | refuted | V-GCN-G-007 | 大林は減免申請・有罪受入れで2019年に営業停止を終え、8〜9年の遅れは生じなかった（K-GCN-G-006）。営業停止期の利益率残差は小さく、業績影響が限定的という部分は整合。 |
| X-GCN-G-013 | H-SHIMIZU-G-03 | SHIMIZU | KAJIMA | refuted | V-GCN-G-003 | 鹿島は売却小規模のまま配当性向を引き上げ、売却原資の再配分という機構は鹿島の還元拡大を説明しない（K-GCN-G-014）。 |
| X-GCN-G-018 | H-KAJIMA-G-04 | KAJIMA | OBAYASHI | supported | V-GCN-G-008 | 大林FY2025の研究開発費/売上0.68%、不動産設備投資801億円が研究開発費177億円を大きく上回る。 |
| X-GCN-G-019 | H-KAJIMA-G-04 | KAJIMA | TAISEI | supported | V-GCN-G-008 | 大成FY2025の研究開発費/売上1.04%、開発設備投資552億円が研究開発費218億円を上回る。 |
| X-GCN-G-020 | H-KAJIMA-G-04 | KAJIMA | TAKENAKA | supported | V-GCN-G-008 | 竹中FY2025の研究開発費/売上0.63%、開発設備投資179億円が研究開発費102億円を上回る。 |
| X-GCN-G-021 | H-SHIMIZU-G-04 | SHIMIZU | KAJIMA | supported | V-GCN-G-004 | 鹿島のトップも横浜・関西支店長経験者（C-GCN-G-027）。昇進経路は共通で企業差を説明しない（非識別性の根拠）。 |
| X-GCN-G-023 | H-KAJIMA-G-01 | KAJIMA | TAISEI | supported | V-GCN-G-005 | 大成もFY2013→FY2016で+6.0pt（受注採算の改善）。ただし共通局面であり鹿島固有の機構の転用成功を意味しない。 |
| X-GCN-G-024 | H-KAJIMA-G-01 | KAJIMA | OBAYASHI | supported | V-GCN-G-005 | 大林もFY2015に国内建築の工事利益率改善で営業利益+119.8%（C-OBAYASHI-G-028）。共通局面。 |
| X-XG-013 | H-GCN-G-009 | GCN | HVC | refuted | V-XG-005 | 受注残0.7〜1.6年でもFY2020→FY2023に粗利率は低下せず。 |
| X-XG-014 | H-GCN-G-009 | GCN | EIC | refuted | V-XG-005 | 関電工+1.4pt、エクシオ−0.8pt（FY2022の一時低下はFY2021の高水準からの反落）。 |
| X-XG-015 | H-GCN-G-004 | GCN | HVC | partially_supported | V-XG-006 | 共通成分はあるが2021〜2023年は逆位相。 |
| X-XG-016 | H-GCN-G-004 | GCN | EIC | partially_supported | V-XG-006 | GCN–EICのクラスタ平均相関0.58。 |
| X-XG-019 | H-GCN-G-011 | GCN | HVC | supported | V-XG-008 | 受注残の厚さは粗利率上昇を説明しない。 |
| X-XG-030 | H-GCN-G-006 | GCN | PWR | not_applicable | V-XG-015 | 行政処分先行の経路では処分日が分岐しない。 |
| X-XG-036 | H-GCN-G-007 | GCN | EIC | refuted | V-XG-019 | 0.5%未満。 |
| X-XG-037 | H-GCN-G-007 | GCN | HVC | partially_supported | V-XG-019 | 高砂は帯内。不動産開発投資は無く比較対象は設備投資。 |

## 反例（5）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-GCN-G-005 | H-KAJIMA-G-01 | KAJIMA（FY2014）・同業4社 | KAJIMA | returned | KAJIMA-general-validation | FY2014→FY2016の利益急増の起点FY2014は単体完成工事総利益が81.8億円まで落ち込んだ損失計上年で、反動が含まれる。また同期間に同業4社も+5.0〜+6.4pt上昇しており、鹿島固有の「受注採算の構造改善」に帰属できる部分は限られる。 |
| K-GCN-G-006 | H-KAJIMA-G-03 | OBAYASHI・SHIMIZU（2018–2020） | KAJIMA | returned | KAJIMA-general-validation | 同じリニア事件で大林・清水は起訴から約1年で刑事・営業停止処分を終えた。8〜9年の時間遅れは法令違反事件に内在する性質ではなく、係争を選択した鹿島・大成に固有の経路である。 |
| K-GCN-G-009 | H-KAJIMA-G-02 | KAJIMA（FY2015–FY2025） | KAJIMA | returned | KAJIMA-general-validation | 予測「海外売上比率の上昇ほど海外利益は増えない」に対し、FY2015→FY2025の海外営業利益は3.55倍で売上（2.97倍）を上回った。変動要因も開発売却（FY2014・FY2021・FY2023）と建設採算（FY2017・FY2019・FY2025）が併存し、売却時期の単独支配ではない。 |
| K-XG-001 | H-GCN-G-009 | 空調設備（高砂・三機）・電気通信工事（関電工・エクシオ）FY2020→FY2023（RUN-XG-02） | SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA | returned | SHIMIZU-general-validation,KAJIMA-general-validation,TAISEI-general-validation,OBAYASHI-general-validation,TAKENAKA-general-validation | 手持ち工事残高が売上の0.7〜1.6年分ある空調設備工事会社でも、建築工事費+14.1%（FY2020→FY2023）の局面で粗利率は低下せず（三機+0.5pt、高砂単体+4.1pt）、関電工も営業利益率+1.4pt。固定価格の手持ち工事の厚さだけでは採算急落は生じず、元請という契約上の位置（コスト上昇の最終負担者）と専門工事層の価格決定力が条件として必要。H-GCN-G-009の機構（残高の厚さ→トラフの深さ）を検定する際は、層の位置と残高の価格改定条項を統制すること。 |
| K-XG-007 | H-GCN-G-006 | 電力カルテル（中部電力・中部電力ミライズ、2023-03-30） | KAJIMA,TAISEI,OBAYASHI,SHIMIZU | returned | KAJIMA-general-validation,TAISEI-general-validation,OBAYASHI-general-validation,SHIMIZU-general-validation | 係争（取消訴訟）を選んだ中部電力・同ミライズも、命令は減免を受けなかった他社と同じ2023年3月30日に受けた。処分時期が事後対応で分岐するという機構は、処分が刑事確定を要件とする経路（建設業法の営業停止）に固有である。H-GCN-G-006の時間遅れの説明に、法的経路（刑事確定要件）を条件として加えること。 |
