# 証拠パック｜SHIMIZU｜general（正本台帳からの自動生成・引用は各レコードIDで行う）

## 法人同定

```json
{
 "status": "verified",
 "legal_name": "清水建設株式会社",
 "legal_name_en": "SHIMIZU CORPORATION",
 "corporate_number": "1010401013565",
 "securities_code": "1803",
 "listed": true,
 "established": "1804年（創業）／1937年8月株式会社清水組設立／1948年2月清水建設株式会社へ社名変更",
 "headquarters": "東京都中央区京橋二丁目16番1号",
 "boundaries": [
  {
   "period": "1804-1915",
   "entity": "清水喜助の個人営業",
   "relation": "predecessor",
   "scope_note": "個人営業",
   "source_ids": [
    "S-SHIMIZU-G-001"
   ]
  },
  {
   "period": "1915-1937",
   "entity": "合資会社清水組",
   "relation": "predecessor",
   "scope_note": "単体",
   "source_ids": [
    "S-SHIMIZU-G-001"
   ]
  },
  {
   "period": "1937-現在",
   "entity": "清水建設株式会社（旧株式会社清水組）",
   "relation": "self",
   "scope_note": "単体・連結",
   "source_ids": [
    "S-SHIMIZU-G-001"
   ]
  },
  {
   "period": "2022-03以降",
   "entity": "日本道路株式会社",
   "relation": "subsidiary",
   "scope_note": "連結（2022年3月TOB連結化、2025年12月完全子会社化。売上高の連結範囲が変化）",
   "source_ids": [
    "S-SHIMIZU-G-001"
   ]
  }
 ],
 "consolidation_notes": "連結子会社142社・関連会社23社（2026年3月末）。FY2022以降は日本道路を連結。連結と単体で従業員・利益が大きく異なる。法人番号は本タスクで未確認。",
 "single_source_fields": [
  "corporate_number"
 ],
 "verification_issues": [],
 "source_ids": [
  "S-SHIMIZU-G-001",
  "S-SHIMIZU-G-004",
  "S-SHIMIZU-E-001",
  "S-SHIMIZU-E-016",
  "S-SHIMIZU-E-004"
 ]
}
```

## 資料（18）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-012 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 1803.T (Shimizu Corporation) | https://query1.finance.yahoo.com/v8/finance/chart/1803.T?range=max&interval=1mo&events=div,split |
| S-GCN-G-001 | securities_report | 清水建設（EDINET提出） | 2013-06 | FY2012 (2012-04-01〜2013-03-31) | partial |  | 清水建設 有価証券報告書 第111期（EDINET S000DSUM） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S000DSUM.pdf |
| S-GCN-G-002 | securities_report | 清水建設（EDINET提出） | 2017-06 | FY2016 (2016-04-01〜2017-03-31) | partial |  | 清水建設 有価証券報告書 第115期（EDINET S100AJAY） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100AJAY.pdf |
| S-GCN-G-003 | securities_report | 清水建設（EDINET提出） | 2021-06 | FY2020 (2020-04-01〜2021-03-31) | partial |  | 清水建設 有価証券報告書 第119期（EDINET S100LSED） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100LSED.pdf |
| S-GCN-G-004 | securities_report | 清水建設（EDINET提出） | 2023-06 | FY2022 (2022-04-01〜2023-03-31) | partial | S-SHIMIZU-E-003 | 清水建設 有価証券報告書 第121期（EDINET S100R7BX） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100R7BX.pdf |
| S-GCN-G-022 | secondary_index | IRBANK（第三者集約サイト） | None | 2009〜2026年の有報提出一覧 | partial |  | IRBANK 決算まとめ（1803清水建設・1812鹿島建設・1801大成建設・1802大林組・E00169竹中工務店）書類ID一覧 | https://irbank.net/1801/results |
| S-SHIMIZU-G-001 | securities_report | 関東財務局長提出（EDINET） | 2026-06-22 | FY2025 (2025-04-01〜2026-03-31) | partial |  | 清水建設 有価証券報告書 第124期（EDINET S100YDXD） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YDXD.pdf |
| S-SHIMIZU-G-002 | securities_report | 関東財務局長提出（EDINET） | 2024-06-27 | FY2023 (2023-04-01〜2024-03-31) | partial | S-SHIMIZU-E-002 | 清水建設 有価証券報告書 第122期（EDINET S100TSMP） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100TSMP.pdf |
| S-SHIMIZU-G-003 | securities_report | 関東財務局長提出（EDINET） | None | FY2018 (2018-04-01〜2019-03-31) | partial |  | 清水建設 有価証券報告書 第117期（EDINET S100G7RN） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100G7RN.pdf |
| S-SHIMIZU-G-004 | securities_report | 関東財務局長提出（EDINET） | None | FY2014 (2014-04-01〜2015-03-31) | partial |  | 清水建設 有価証券報告書 第113期（EDINET S100565J） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100565J.pdf |
| S-SHIMIZU-G-005 | government | 国土交通省 | 2018-03-29 | 2018-03-23告発・起訴／2018-03-29措置 | full | S-SHIMIZU-E-004 | JR東海が発注する中央新幹線建設工事の受注調整に係る刑事告発に対する指名停止措置等について | https://www.mlit.go.jp/common/001228567.pdf |
| S-SHIMIZU-G-006 | diet_record | 国立国会図書館 国会会議録検索システム | 2018-02-08 | 2018-02-08 | partial |  | 第196回国会 衆議院予算委員会 2018-02-08 会議録（リニア関連工事入札談合疑惑の質疑） | https://kokkai.ndl.go.jp/txt/119605261X00820180208/398 |
| S-SHIMIZU-G-007 | diet_record | 国立国会図書館 国会会議録検索システム | 2018-01-30 | 2018-01-30 | partial |  | 第196回国会 参議院議院運営委員会 2018-01-30 会議録（参考人質疑） | https://kokkai.ndl.go.jp/txt/119614024X00420180130/71 |
| S-SHIMIZU-G-008 | diet_record | 国立国会図書館 国会会議録検索システム | 1993-04-22 | 1993-04-22 | partial |  | 第126回国会 参議院建設委員会 1993-04-22 会議録（入札方式・政治献金等の質疑） | https://kokkai.ndl.go.jp/txt/112614149X00719930422/238 |
| S-SHIMIZU-G-009 | corporate_history | 国立情報学研究所 CiNii Research | None | 書誌（社史） | metadata_only |  | CiNii Research 検索結果：清水建設の社史書誌（清水建設百七十年史／百八十年／二百年 ほか） | https://cir.nii.ac.jp/opensearch/all?q=%E6%B8%85%E6%B0%B4%E5%BB%BA%E8%A8%AD%20%E7%A4%BE%E5%8F%B2&format=json&count=8 |
| S-SHIMIZU-G-010 | recruitment | 清水建設（HRMOS採用ページ） | None | 2026年時点の募集要項 | full |  | 清水建設株式会社 採用情報（セミキャリア【グローバル職】建築系 求人票） | https://hrmos.co/pages/shimz/jobs/10001 |
| S-SHIMIZU-G-011 | government | 公正取引委員会 | 2018-03-23 | 2018-03 | not_retrieved |  | 公正取引委員会 報道発表 2018-03-23 リニア中央新幹線工事に係る告発（取得不能） | https://www.jftc.go.jp/houdou/pressrelease/2018/mar/180323.html |
| S-SHIMIZU-G-012 | government | 公正取引委員会 | 2020-12-22 | 2020-12 | not_retrieved | S-SHIMIZU-E-017 | 公正取引委員会 報道発表 2020-12-22 排除措置命令・課徴金納付命令（取得不能） | https://www.jftc.go.jp/houdou/pressrelease/2020/dec/201222.html |

## 査読記録の範囲と限界（17）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-SHIMIZU-G-001 | S-SHIMIZU-G-001 | partial | 自社開示であり独立性は低い。連結範囲変更（日本道路2022年連結化等）で長期比較に不連続がある。役員略歴は一部のみ精読。PDF表の列ずれの可能性があるため数値は表の見出しと突合した。 |
| R-SHIMIZU-G-002 | S-SHIMIZU-G-002 | partial | 他の節（沿革、人事、リスク等）は未読。具体的工事名・金額内訳は有報に記載がなく未確認。 |
| R-SHIMIZU-G-003 | S-SHIMIZU-G-003 | partial | 自社の説明であり、事案の事実認定自体はMLIT資料等と照合が必要。引当金の期列（前期列＝第116期）は表見出しから判断。課徴金確定額・命令内容は本資料では未確認。 |
| R-SHIMIZU-G-004 | S-SHIMIZU-G-004 | partial | 役員、ガバナンス、事業の詳細は未読。平成表記の年度をFY換算した。 |
| R-SHIMIZU-G-005 | S-SHIMIZU-G-005 | full | 行政側の短い通知であり、事案の詳細・認定事実・課徴金は含まない。 |
| R-SHIMIZU-G-006 | S-SHIMIZU-G-006 | excerpt | 発言全文は未読。議員発言であり事実認定ではない。 |
| R-SHIMIZU-G-007 | S-SHIMIZU-G-007 | excerpt | 発言全文は未読。議員発言内の事実主張（豊洲落札率等）は検証していない。 |
| R-SHIMIZU-G-008 | S-SHIMIZU-G-008 | excerpt | 清水建設への個別言及の有無は冒頭部では確認できず、個社への帰属は未確認。 |
| R-SHIMIZU-G-009 | S-SHIMIZU-G-009 | metadata | 社史本文は未入手。内容は未読。 |
| R-SHIMIZU-G-010 | S-SHIMIZU-G-010 | full | 新卒向けではなく職務経験の浅い層向け（セミキャリア）の求人であり、新卒配属を直接示さない。採用社員の個人情報は含まれない。 |
| R-SHIMIZU-G-011 | S-SHIMIZU-G-011 | metadata | 内容未確認。回避は試みていない。 |
| R-SHIMIZU-G-012 | S-SHIMIZU-G-012 | metadata | 内容未確認。課徴金額等の数値は本タスクでは確認していない。 |
| R-GCN-G-001 | S-GCN-G-001 | partial | pdftotextの機械抽出をスクリプトで解析し、一部を目視照合。全文通読ではない。表の改ページ・様式差で取りこぼしがあり得る。 |
| R-GCN-G-002 | S-GCN-G-002 | partial | pdftotextの機械抽出をスクリプトで解析し、一部を目視照合。全文通読ではない。表の改ページ・様式差で取りこぼしがあり得る。 |
| R-GCN-G-003 | S-GCN-G-003 | partial | pdftotextの機械抽出をスクリプトで解析し、一部を目視照合。全文通読ではない。表の改ページ・様式差で取りこぼしがあり得る。 |
| R-GCN-G-004 | S-GCN-G-004 | partial | pdftotextの機械抽出をスクリプトで解析し、一部を目視照合。全文通読ではない。表の改ページ・様式差で取りこぼしがあり得る。 |
| R-GCN-G-022 | S-GCN-G-022 | partial | 二次サイト。書類IDはEDINET原本ダウンロードで正しい会社・期であることを表紙・回次で確認済み。 |

## 主張（65）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-SHIMIZU-G-001 | fact | 1804 | history | 清水建設の起源は、1804年（文化元年）に清水喜助が江戸神田鍛冶町で大工業を開業したことである（有価証券報告書の沿革記載）。 | S-SHIMIZU-G-001@p.4 【沿革】(support) | 創業時の詳細は社史本文（未入手）で確認する必要がある。 |
| C-SHIMIZU-G-002 | fact | 1915-1948 | history,governance | 1915年に資本金100万円で合資会社清水組を設立、1937年に株式会社清水組を設立して合資会社を合併、1948年2月に清水建設株式会社へ社名変更した。 | S-SHIMIZU-G-001@p.4 【沿革】(support) | 各改組の背景・動機は有報では説明されない。 |
| C-SHIMIZU-G-003 | fact | 1961-2022 | history,market | 当社株式は1961年4月に東京店頭市場へ公開、同年10月に東証二部、1962年2月に東証一部に上場、2022年4月に市場再編でプライム市場へ移行した。 | S-SHIMIZU-G-001@p.4-5 【沿革】(support) | 上場時の資金調達額等は未確認。 |
| C-SHIMIZU-G-004 | fact | 1971-2014 | history,business | 定款の事業目的は、1971年に不動産取引、1982年にEC化、1990年に資源エネルギー・情報通信・医療機器販売等、2000年にエネルギー供給事業・PFI、2006年に土壌浄化・排出権取引、2014年に農林水産関連へと追加されてきた。 | S-SHIMIZU-G-001@p.4 【沿革】(support) | 定款上の目的追加と実際の事業化・収益化は別であり、本資料だけでは事業化の成否は判断できない。 |
| C-SHIMIZU-G-005 | fact | 2020-2026 | history,finance | 2020年3月に北米統括のシミズ・アメリカ社を設立、2022年3月に日本道路をTOBで連結子会社化、2023年4月にグローバル事業本部を設立、同年5月に丸彦渡辺建設を子会社化、2025年12月に日本道路を完全子会社化、2026年3月にあおみ建設を子会社化した。 | S-SHIMIZU-G-001@p.5 【沿革】(support) | 買収対価・のれん等は財務諸表注記（未読）。 |
| C-SHIMIZU-G-006 | fact | 1887-2026 | culture,history | 1887年に相談役として渋沢栄一を迎えたことに基づく「論語と算盤」を社是とし、経営理念は「真摯な姿勢と絶えざる革新志向により社会の期待を超える価値を創造し持続可能な未来づくりに貢献する」と定められている。 | S-SHIMIZU-G-001@p.9 【経営方針】(support) | 社是の運用実態は行動面の資料で別途確認する必要がある。 |
| C-SHIMIZU-G-007 | fact | FY2023 | history,finance,business | FY2023（2023-04〜2024-03）は国内外の複数の大型建築工事で採算が大幅に悪化し工事損失引当金を計上した結果、連結営業損益は246億円の損失（前期は546億円の利益）、経常損益は198億円の損失となり、当社個別の完成工事総利益は74億円の損失（前期比820億円減）となった。 | S-SHIMIZU-G-002@【経営成績の分析】(1)①(support) | 対象工事名・工事別金額は開示されておらず、原因（資材高騰、労務費、設計変更等）の内訳は未確認。 |
| C-SHIMIZU-G-008 | fact | FY2025 | finance,business | FY2025（2025-04〜2026-03）の連結売上高は2兆578億円、営業利益1,186億円（前期比+67.1%）、経常利益1,223億円、親会社株主に帰属する当期純利益1,266億円で、国内建築工事の採算改善が主因と記載されている。 | S-SHIMIZU-G-001@p.2 指標／【経営成績の分析】(support) | 純利益が経常利益を上回る要因（特別利益等）の内訳は未確認。 |
| C-SHIMIZU-G-009 | fact | FY2021-FY2025 | finance,employment | 連結売上高はFY2021の1兆4,830億円からFY2025の2兆578億円へ増加し、従業員数（連結）は19,661人から22,278人へ増加した。ただしFY2022に日本道路を連結化しており範囲が変化している。 | S-SHIMIZU-G-001@p.2 主要な経営指標等の推移(support) | 連結範囲変更の影響を除いた有機的成長は分離していない。 |
| C-SHIMIZU-G-010 | interpretation | FY2010-FY2025 | finance | 経常利益は、FY2010（2011年3月期）188億円、FY2011 162億円、FY2013 293億円、FY2014 562億円と推移し（連結、2015年3月期の有報記載）、FY2025の1,223億円は、FY2010の188億円の約6.5倍である一方、売上高は13,038億円（FY2010）から20,578億円（FY2025）で約1.6倍にとどまる。 | S-SHIMIZU-G-004@p.2 主要な経営指標等の推移(support); S-SHIMIZU-G-001@p.2 主要な経営指標等の推移(support) | 会計基準・連結範囲・景気循環の違いがあり単純比較は不可。FY2014→FY2025の中間年（FY2015-FY2019）は未収集。 |
| C-SHIMIZU-G-011 | fact | FY2021-FY2025 | finance,market | 単体の1株当たり配当額はFY2021 23円、FY2022 21円、FY2023 20円（配当性向125.5%）、FY2024 38円、FY2025 72円（配当性向36.7%）と推移した。 | S-SHIMIZU-G-001@p.3 提出会社の経営指標(support) | FY2025の期末配当は有報提出時点で決議前。 |
| C-SHIMIZU-G-012 | fact | FY2010-FY2025 | finance | 連結の自己資本比率はFY2010 20.6%、FY2014 28.0%、FY2025 36.8%と上昇し、ROEはFY2014 7.9%、FY2023 2.0%、FY2025 13.8%となった。 | S-SHIMIZU-G-004@p.2 指標(support); S-SHIMIZU-G-001@p.2 指標(support) | FY2015-FY2019の推移は未収集。 |
| C-SHIMIZU-G-013 | fact | 2024-2026年度（2026年3月末時点） | finance | 中期経営計画〈2024-2026〉の成長投資は計画3,600億円に対し2026年3月末時点で2,350億円の実績、別枠の「更なる企業価値向上に向けた投資枠（M&Aなど）」は897億円の実績である。 | S-SHIMIZU-G-001@p.18 資本政策・成長投資(support) | 投資の内訳（不動産・M&A・設備別）は本節だけでは不明。 |
| C-SHIMIZU-G-014 | fact | FY2025 | finance,business | FY2025の連結設備投資額は979億円（うち当社710億円）で、主なものは当社及び開発事業子会社の賃貸事業用固定資産の取得、自社利用固定資産、エスシー・マシーナリのレンタル建機、日本道路の拠点拡充更新である。 | S-SHIMIZU-G-001@【設備投資等の概要】(support) | セグメント別配分は有報に記載がない（資産を配分していないため）。 |
| C-SHIMIZU-G-015 | fact | FY2018-FY2025 | finance,market,governance | 政策保有株式は縮減目標（2026年3月末に連結純資産比20%以下、2027年3月末に10%以下）に対し2026年3月末は24.4%で目標未達だが、売却合意済み銘柄を除くと9.1%である。FY2025の売却は39銘柄1,091億円、2018〜2025年度累計は120銘柄3,178億円、上場株式銘柄数は187（2018年3月末）から93へ減少した。 | S-SHIMIZU-G-001@p.20 政策保有株式に関する方針・縮減状況(support) | 一部銘柄は2027-2028年度に売却予定とされ、目標達成は未確認。売却益と資本配分の因果は別途検証が必要。 |
| C-SHIMIZU-G-016 | fact | 2024-2026 | finance | 中計のキャッシュアロケーション方針は、3年間の営業キャッシュフローに賃貸不動産や政策保有株式の売却で得たキャッシュを加え、成長投資と積極的・継続的な株主還元に振り向けるとされる。 | S-SHIMIZU-G-001@p.15 キャッシュアロケーション(support) | 実際の配分は成長投資2,350億円等の実績と配当で別に確認（C-成長投資、配当）。 |
| C-SHIMIZU-G-017 | fact | FY2024-FY2025 | finance | FY2025の連結営業キャッシュフローは416億円（FY2024は1,591億円）、財務キャッシュフローは△1,206億円（FY2024は△711億円）で、現金及び現金同等物はFY2024末4,381億円からFY2025末3,545億円へ減少した。 | S-SHIMIZU-G-001@p.2 主要な経営指標等の推移(support) | 営業CF減少の要因（運転資本、受注残等）は未確認。 |
| C-SHIMIZU-G-018 | fact | FY2021-FY2025 | finance,market | 単体の発行済株式総数は788,514,613株（FY2021）から743,676,313株（FY2023）、716,689,413株（FY2024）へ減少した。 | S-SHIMIZU-G-001@p.3 提出会社の経営指標(support) | 消却の理由・原資（自己株式取得）は本記載だけでは確認していない。 |
| C-SHIMIZU-G-019 | fact | 2026-03-31 | market,governance | 2026年3月末の大株主は日本マスタートラスト信託銀行（信託口）13.17%、清水地所12.18%、社会福祉法人清水基金5.71%、日本カストディ銀行（信託口）4.36%、一般財団法人住総研3.48%、従業員持株会2.73%などで、上位10名の合計は48.81%である。清水基金は元社長の遺志で当社株式を基本財産として設立された法人と注記されている。 | S-SHIMIZU-G-001@【株式等の状況】(6)大株主の状況(support) | 清水地所と創業家の関係、各財団の議決権行使方針は未確認。 |
| C-SHIMIZU-G-020 | fact | 2000-2026 | market | 月次株価（分割調整後・配当除く）は2000-01の265円から2026-12-04の2,221円へ推移し、年率約8.24%、2005-12〜2012-06の最大下落率は-73.5%であった。 | S-CORE-012@M-CORE-045..048 / summary.csv(support) | 月次終値のみ。二次集約データ。配当は含まない。 |
| C-SHIMIZU-G-021 | fact | FY2025 | market | 単体有報によるFY2025の株主総利回りは328.9%（比較指標の配当込みTOPIXは202.2%）、最高株価3,618円、最低株価1,166.5円である。 | S-SHIMIZU-G-001@p.3 提出会社の経営指標(support) | TSRの起点年（5年前）は有報の定義に従う。 |
| C-SHIMIZU-G-022 | fact | 2026 | market,finance | 有報は、資本コストや株価を意識した経営の実現として、株主資本コストを上回る収益力の確保と持続的成長期待の創出により企業価値向上とPBRの早期改善を目指すと記載している。 | S-SHIMIZU-G-001@p.16 資本コストや株価を意識した経営(support) | PBRの具体的目標値は読んだ範囲では確認していない。 |
| C-SHIMIZU-G-023 | fact | 1981-2025 | leaders | 代表取締役会長の井上和幸（1956年生）は1981年入社、営業・名古屋支店長を経て2015年取締役、2016年代表取締役社長、2020年社長執行役員、2025年4月に代表取締役会長となった。 | S-SHIMIZU-G-001@p.69 【役員の状況】役員一覧(support) | 社長在任約9年の経営判断の評価は別資料が必要。 |
| C-SHIMIZU-G-024 | fact | 1984-2025 | leaders | 代表取締役社長の新村達也（1961年生）は1984年入社、東京支店副支店長・建築総本部の企画/生産管理/ものづくり研修センター所長・横浜/名古屋/東京の支店長を経て、2024年に建築総本部長を兼ねる副社長、2025年4月に社長となった。 | S-SHIMIZU-G-001@p.69 【役員の状況】役員一覧(support) | 社長1名の経歴であり一般化できない。 |
| C-SHIMIZU-G-025 | fact | 2016-2026 | leaders,governance | 代表取締役副社長の池田謙太郎は営業総本部土木営業本部長を経て土木総本部長（安全環境担当）、取締役副社長の関口猛はエンジニアリング事業本部長からグリーンエネルギー事業本部長を経た経歴で、役員会が建築・土木・エンジニアリングの各本部系統を含む構成となっている。 | S-SHIMIZU-G-001@p.69 【役員の状況】役員一覧(support) | 取締役候補の選任過程は未確認。 |
| C-SHIMIZU-G-026 | inference | 2016-2026 | leaders,governance | 読んだ範囲の現職トップ3名（会長・社長・副社長）は、支店長（名古屋・東京・横浜）または営業系本部長を経由して役員層に上がっている。 | S-SHIMIZU-G-001@p.69 【役員の状況】(support) | 標本は4名で、歴代社長の系統は未収集のため一般化不可。過去の社長経歴は社史等の追加調査が必要。 |
| C-SHIMIZU-G-027 | fact | 2026-06 | governance | 当社は監査役会設置会社で、執行役員制を採用し、取締役総数の3分の1以上を社外取締役とする方針で、役員は15名（男性12名・女性3名）、うち社外取締役4名・社外監査役3名であり、社外役員の出身は中央官庁、事業会社、警察大学校、法学研究科等である。 | S-SHIMIZU-G-001@【コーポレート・ガバナンスの状況】／役員一覧(support) | 取締役会の議論実態や指名報酬委員会の運用は未確認。 |
| C-SHIMIZU-G-028 | fact | 2026-03 | governance,business,employment | 本社部門・技術研究所・NOVARE・建築総本部・土木総本部・投資開発本部・営業総本部・エンジニアリング事業本部・グローバル事業本部（2023年4月設立）などの本部制を持ち、提出会社の従業員の約85%（9,721名/11,434名）が建設事業に属する。 | S-SHIMIZU-G-001@【主要な設備の状況】／p.96 従業員の状況／p.5 沿革(support) | 部門間の権限分担の詳細は組織規程等が未入手。 |
| C-SHIMIZU-G-029 | fact | 2018-03 | external,history,governance | 公正取引委員会は2018年3月23日にJR東海発注の中央新幹線建設工事の受注調整事件で建設業者4社（大成建設、鹿島建設、大林組、清水建設）等を検事総長に告発し、同日東京地検が起訴した。国土交通省は4社に対し同月29日から4か月の指名停止措置と建設業法に基づく勧告を行った。 | S-SHIMIZU-G-005@本文 1〜3項(support) | 通知は告発・措置の事実のみで、事案の認定事実や個別企業の関与の程度は記載がない。刑事判決・課徴金は未確認。 |
| C-SHIMIZU-G-030 | fact | FY2017-FY2018 | finance,external,history | FY2017（第116期、2018年3月期）に独占禁止法関連損失引当金繰入額2,000百万円を特別損失に計上し、引当金残高はFY2018末で1,820百万円であった。 | S-SHIMIZU-G-003@連結損益計算書・貸借対照表（前期列/当期列）(support) | 期列の割当は表見出しからの判断で、第116期有報での直接確認はしていない。確定課徴金額との関係は未確認。 |
| C-SHIMIZU-G-031 | fact | 2018-2019 | governance,culture,external | 当社は1991年の独占禁止法順守プログラム制定以降の体制にもかかわらず中央新幹線工事での違反事件が発生したとして、2018年3月に再発防止策を追加し、営業部門を営業総本部に一元化（2018年4月）、企業倫理室新設、弁護士3名による外部会議、約1,800案件の土木入札臨時監査（法令違反を疑われる事案なし）、行動規準の同業他社接触ルール厳格化を実施した。 | S-SHIMIZU-G-003@p.12-13 独占禁止法違反事件に対する再発防止策の実施状況(support) | 措置の有効性の独立評価は未確認。外部会議は当社が設置。臨時監査は自社監査部による。 |
| C-SHIMIZU-G-032 | fact | FY2025 | governance,culture,external | FY2025有報の倫理・法令違反リスク欄は、独占禁止法順守プログラム、行動規準、営業担当者の定期的人事異動、社外弁護士事務所への通報制度、違反者への厳格な処分を整備していると記載し、再発防止策の継続実施を挙げている。 | S-SHIMIZU-G-001@【事業等のリスク】①倫理・法令違反リスク／ガバナンス内部統制(support) | 運用実績（通報件数、人事異動の実績等）は未確認。 |
| C-SHIMIZU-G-033 | fact | 2018-01〜02 | external,supplement | 2018年2月8日の衆議院予算委員会で議員がリニア関連工事の入札談合疑惑を公正取引委員会に質し、同年1月30日の参議院議院運営委員会では議員が、スーパーゼネコン4社の談合・受注調整疑惑の報道に触れて質問した。 | S-SHIMIZU-G-006@発言冒頭(support); S-SHIMIZU-G-007@発言冒頭(support) | 発言全文は未読で、議員の事実主張は検証していない。 |
| C-SHIMIZU-G-034 | fact | 1993-04 | external,supplement,history | 1993年4月22日の参議院建設委員会で、入札方式と政治献金・談合に関する質疑が行われ、当時から建設業界の入札・政治資金問題が国会で取り上げられていた。 | S-SHIMIZU-G-008@発言冒頭(context) | 個別企業への言及は未確認。冒頭約300字のみ。 |
| C-SHIMIZU-G-035 | fact | FY2025 | business,finance | FY2025のセグメント利益は、当社建設事業906億円（売上1兆4,774億円、前期比+60.7%）、当社投資開発事業167億円（売上531億円）、道路舗装事業105億円（売上1,683億円）、その他305億円（売上4,892億円）であり、連結営業利益1,186億円との差は消去等△299億円である。 | S-SHIMIZU-G-001@【経営成績の分析】セグメント／セグメント情報(support) | セグメント利益は引当金の繰入・取崩を含まず、連結営業利益と調整される。 |
| C-SHIMIZU-G-036 | fact | FY2023-FY2025 | business,finance | 報告セグメントの当社建設事業利益はFY2023に207億円（前期比-57.2%）、FY2024に564億円、FY2025に906億円と変動した一方、投資開発事業のセグメント利益はFY2024 169億円、FY2025 167億円とほぼ横ばいである。 | S-SHIMIZU-G-002@【経営成績の分析】セグメント（FY2023）(support); S-SHIMIZU-G-001@セグメント情報（FY2024・FY2025）(support) | FY2024の値は第124期有報のセグメント比較表による。 |
| C-SHIMIZU-G-037 | fact | FY2024-FY2025 | business | 当社建設事業の受注（建築）はFY2024の1兆483億円からFY2025の1兆4,506億円へ増加し、FY2025末の建築の次期繰越高は1兆8,933億円、土木は6,754億円である。 | S-SHIMIZU-G-001@受注(契約)高、売上高、及び次期繰越高の表(support) | 受注の顧客別・発注者別内訳は未読。 |
| C-SHIMIZU-G-038 | fact | 2030 | business,finance | 長期ビジョン「SHIMZ VISION 2030」は、2030年度に連結経常利益2,000億円以上を目指し、連結売上利益の構成を建設65%・非建設35%、国内75%・海外25%と想定している。 | S-SHIMIZU-G-001@p.9-10 経営方針(support) | FY2025の非建設比率（実績）は未算出。 |
| C-SHIMIZU-G-039 | fact | 2024-2026 | business | 中期経営計画〈2024-2026〉は事業を、収益力向上（建設）、収益拡大と安定化（不動産開発・エンジニアリング）、スケール化（グリーンエネルギー開発・建物ライフサイクル）、ビジネスモデル確立（宇宙・海洋・自然共生のフロンティア）に区分し、成長段階別に戦略を設定している。 | S-SHIMIZU-G-001@p.13 事業戦略(support) | 各事業の採算・投資額の実績比較は未実施。 |
| C-SHIMIZU-G-040 | fact | 2026-03 | business,governance | 当社グループは当社、子会社142社及び関連会社23社で構成され、当社は工事の一部を関係会社に発注し、関係会社から建設資機材の購入・建設機械の賃借・施設管理受託を受けている。 | S-SHIMIZU-G-001@p.6 【事業の内容】(support) | 関係会社への発注額は未確認（関連当事者注記は未読）。 |
| C-SHIMIZU-G-041 | fact | 1947-2026 | business,technology | グループには総合設備会社の第一設備工業（1947年設立）、建物ライフサイクル事業のシミズ・ビルライフケア等が含まれ、中計の市場として再生可能エネルギー・ZEB化・ecoBCP、洋上風力のSEP船運用等を挙げている。 | S-SHIMIZU-G-001@p.4 沿革／p.6 事業の内容／p.9-13 経営方針(support) | 設備工事の売上・利益規模は有報の読んだ範囲では確認していない。 |
| C-SHIMIZU-G-042 | fact | FY2014, FY2025 | technology | FY2025の研究開発費は連結231億円（当社221億円）で、技術研究所および建築総本部・土木総本部・エンジニアリング事業本部の技術開発部署が担い、革新的工法・先端材料、脱炭素、自然共生を主題としている。FY2014の当社グループの研究開発費は111億円であった。 | S-SHIMIZU-G-001@【研究開発活動】(support); S-SHIMIZU-G-004@【研究開発活動】(support) | FY2014とFY2025の間の推移、特許・外部委託は未収集。 |
| C-SHIMIZU-G-043 | fact | 2026-03 | technology,finance | 提出会社の主要設備として、技術研究所（江東区）の帳簿価額は93億円（従業員260名）、イノベーション・人財育成拠点NOVARE（江東区）は459億円（従業員52名）、投資開発本部は2,376億円（従業員106名）である。 | S-SHIMIZU-G-001@【主要な設備の状況】提出会社(support) | 帳簿価額は取得原価ベースで市場価値ではない。 |
| C-SHIMIZU-G-044 | fact | FY2025 | technology | 研究開発の主な成果として、約385mの超々高層「Torch Tower」の斜め鉄骨柱建方技術、脱炭素型地盤改良工法、溶接ロボット、洋上風力等の記載がある。 | S-SHIMIZU-G-001@【研究開発活動】(1)(support) | 成果の事業収益への寄与は未確認。 |
| C-SHIMIZU-G-045 | fact | FY2014, FY2025 | employment,mid,senior | 提出会社の従業員は11,434名（契約社員199名を含む）、平均年齢43.7歳、平均勤続年数16.1年、平均年間給与10,431千円（前年比+5.9%）である。FY2014（2015年3月期）は従業員10,547名、平均年齢43.4歳、平均勤続17.3年、平均年間給与8,793千円であった。 | S-SHIMIZU-G-001@p.96-97 【従業員の状況】(support); S-SHIMIZU-G-004@【従業員の状況】(support) | 平均年間給与は賞与・諸手当を含み、基準日・算出対象の差がある。 |
| C-SHIMIZU-G-046 | fact | FY2014-FY2025 | employment,senior | 提出会社の契約社員（再雇用・嘱託含む）はFY2014の2,187名から FY2025の199名へ減少し（FY2021 748名、FY2022 639名、FY2023 459名、FY2024 329名）。 | S-SHIMIZU-G-001@p.3 提出会社の経営指標(support); S-SHIMIZU-G-004@従業員の状況(support) | 契約社員の定義はFY2014以降同一（第112期から再雇用・嘱託を含む）だが、減少の理由（定年延長、雇用区分変更等）は未確認。 |
| C-SHIMIZU-G-047 | fact | FY2025 | employment | 提出会社の管理的地位にある労働者に占める女性の割合は5.7%、男性労働者の育児休業取得率は94.0%である。 | S-SHIMIZU-G-001@p.97 【従業員の状況】④(support) | 男女賃金差異の数値は未抽出。 |
| C-SHIMIZU-G-048 | fact | 2020-2026 | employment,young,mid | 人事施策として、内定期間も含む新入社員への一級建築士取得支援（2020年10月〜）、通年採用（2022年4月〜）、コーポレートベンチャリング制度（2022年5月〜）、公募留学（同）、ジョブチャレンジ制度（2022年11月〜）、手上げ式研修（2023年7月〜）、DXコア人財育成プログラム（2024年10月〜）、役割・職責を重視した賃金体系（2026年4月〜）が開始されている。 | S-SHIMIZU-G-001@p.30 人財育成・DE&I(support) | 制度の利用人数・効果は未確認。 |
| C-SHIMIZU-G-049 | fact | 2026 | young,employment,mid | 公開求人票（セミキャリア枠・グローバル職・建築施工管理）は、建築現場の施工管理業務に従事し、スキル・経験・志向とポテンシャルを考慮して配属先を決定し、ゼネラリスト志向・多様な職種へのチャレンジ精神を求め、全国・海外への転勤可能性があるとしている。 | S-SHIMIZU-G-010@求人票本文(support) | 新卒の初期配属・研修スケジュールは本求人票では確認できない。 |
| C-SHIMIZU-G-050 | fact | 2026 | employment,young,culture | 同求人票は、所定労働時間7時間40分、完全週休2日、フレックス勤務（作業所勤務者は原則不可）、作業所勤務者手当、単身赴任者手当、独身寮・社宅、人間ドック補助（40歳以上）等を記載している。 | S-SHIMIZU-G-010@求人票 勤務時間・休日・制度(support) | 実際の残業時間・取得実態は求人票では確認できない。 |
| C-SHIMIZU-G-051 | fact | FY2014-FY2025 | employment,mid,senior | 提出会社の平均年齢（FY2014 43.4歳→FY2025 43.7歳）がほぼ不変である一方、平均勤続年数は17.3年から16.1年へ短縮し、平均年間給与は8,793千円から10,431千円へ上昇した。 | S-SHIMIZU-G-001@p.96-97(support); S-SHIMIZU-G-004@従業員の状況(support) | 算出対象・賃金体系の違い、採用・退職年齢構成の変化を分離していない。 |
| C-SHIMIZU-G-052 | fact | FY2025 | young,employment | 新入社員に対し内定期間中から一級建築士取得支援を導入し、建設基幹資格取得率を非財務KPI（管理指標）に設定し、イノベーション・人財育成拠点NOVAREでの人財育成を行うとされる。 | S-SHIMIZU-G-001@p.30 人財／p.12 非財務KPI(support) | 若手の実際の業務配分・離職データは本資料に記載がなく未確認。 |
| C-SHIMIZU-G-053 | fact | 2022-2026 | mid,employment | 中堅層に対しては、ジョブチャレンジ制度（公募職務への手上げ）、公募留学、コーポレートベンチャリング、手上げ式研修など自発的なキャリア選択制度が整備されたと有報は述べている。 | S-SHIMIZU-G-001@p.30 人財育成の主な取組み(support) | 運用実績・応募倍率は未確認。「中堅」層に限定された制度ではない。 |
| C-SHIMIZU-G-054 | fact | FY2025 | senior | 有報は契約社員に再雇用社員・嘱託社員を含めて計上しており、ベテラン層の技術継承に関する施策や数値（技能者・OB活用等）は読んだ範囲では確認できなかった。 | S-SHIMIZU-G-001@p.3 注２／p.96 注(support) | 人財育成の節の全文・サステナビリティ詳細は未読で、記載がないとは断定できない。 |
| C-SHIMIZU-G-055 | fact | 2024-2026 | culture | 当社は「超建設」を役員・従業員が共有するマインドセットと位置づけ、既存の事業や組織の枠を超えて顧客や社会の本質的ニーズを探究する考え方としている。 | S-SHIMIZU-G-001@p.10 中期経営計画(support) | 浸透度の独立測定は未実施。 |
| C-SHIMIZU-G-056 | fact | 2018-2019 | culture,governance | 当社は2018年の再発防止策として、経営幹部向けに論語・渋沢栄一をテーマとする倫理研修を延べ約1,200名、全国14支店で役職者約2,400名に実施したと記載している。 | S-SHIMIZU-G-003@p.13 再発防止策①(support) | 受講人数は自社報告。行動変容の独立評価は未確認。 |
| C-SHIMIZU-G-057 | fact | FY2025 | external,employment | 事業等のリスクとして技能労働者の高齢化・不足、改正建設業法への対応（協力会社を通じた賃金支払い、ICT活用を含む生産性向上等）が挙げられている。 | S-SHIMIZU-G-001@【事業等のリスク】担い手確保(support) | リスク評価の重みや定量は未抽出。 |
| C-SHIMIZU-G-058 | fact | 2026 | external,business | 2026年度の経営環境について、公共投資は防災・減災・国土強靭化を背景に堅調、一方で海外経済の不確実性が民間設備投資に与える影響や建設コスト上昇の継続を懸念事項としている。 | S-SHIMIZU-G-001@p.16-17 経営環境(support) | 競合他社との比較は未実施。 |
| C-SHIMIZU-G-059 | fact | 2018-2020 | supplement,external | 公正取引委員会の2018年・2020年の報道発表（排除措置命令・課徴金納付命令の対象や課徴金額）は、本タスクの環境ではアクセス拒否（Access Denied）となり読めていないため、命令内容・課徴金額・減免の適用は未確認である。 | S-SHIMIZU-G-005@本文(context) | 検索結果の要約に課徴金の記述が見られたが、一次資料未確認のため採用しない。 |
| C-SHIMIZU-G-060 | fact | 1804-2004頃 | history,supplement | 社史として『清水建設百七十年史』『清水建設百八十年』『清水建設二百年』（及び編纂関連論文）の書誌が存在する。 | S-SHIMIZU-G-009@検索結果の書誌(support) | 社史本文未入手。長期史の詳細は社史（NDL等）での追加調査が必要。 |
| C-SHIMIZU-G-061 | fact | 2026 | young,mid,senior,supplement | 本タスクでは社員個人の氏名・写真・SNS・口コミは収集・記録していない（採用求人票は職種・雇用区分のみ）。 | S-SHIMIZU-G-010@全体(context) | 社員インタビュー・口コミサイトは未収集で、若手/中堅/ベテランの実務の一次記述は不足している。 |
| C-GCN-G-001 | estimate | FY2011–FY2025 | margin,panel,out_of_sample | 連結経常利益率（経常利益/売上高、算出値）は FY2011 1.2%、FY2012 1.2%、FY2013 2.0%、FY2014 3.6%、FY2015 5.7%、FY2016 8.4%、FY2017 8.2%、FY2018 8.0%、FY2019 8.1%、FY2020 7.2%、FY2021 3.4%、FY2022 2.9%、FY2023 -1.0%、FY2024 3.7%、FY2025 5.9% と推移した。 | S-SHIMIZU-G-004@主要な経営指標等の推移（連結）(support); S-SHIMIZU-G-003@主要な経営指標等の推移（連結）(support); S-SHIMIZU-G-002@主要な経営指標等の推移（連結）(support); S-SHIMIZU-G-001@主要な経営指標等の推移（連結）(support) | 有報5期表の経常利益と売上高からの算出値。会計方針変更（収益認識基準FY2021〜）・連結範囲の変化を調整していない。竹中は12月決算。 |
| C-GCN-G-015 | fact | FY2015–FY2022 | segment,buffer,out_of_sample | 清水の当社建設事業セグメント利益はFY2015 937億円（逆算）、FY2016 1,129、FY2017 1,059（逆算）、FY2018 1,339、FY2019 1,451（逆算）、FY2020 1,075、FY2021 568（逆算）、FY2022 486億円、当社投資開発事業は同47（逆算）、53、109（逆算）、87、102（逆算）、149、478（逆算）、381億円。FY2021は建設が前年比−47%の年に投資開発が+221%となった。 | S-GCN-G-002@経営成績等の状況（セグメント別：当社建設事業・当社投資開発事業）(support); S-SHIMIZU-G-003@経営成績等の状況（セグメント別：当社建設事業・当社投資開発事業）(support); S-GCN-G-003@経営成績等の状況（セグメント別：当社建設事業・当社投資開発事業）(support); S-GCN-G-004@経営成績等の状況（セグメント別：当社建設事業・当社投資開発事業）(support) | 逆算値は本文記載の前年比からの計算で丸め誤差がある。FY2023の投資開発利益は未取得。 |
| C-GCN-G-019 | fact | FY2020 | compliance,sanction | 清水のFY2020有報は「独占禁止法関連損失引当金の当期減少額（その他）は、課徴金の引当金計上額と納付命令額との差額」と注記しており、FY2020中に課徴金納付命令を受けたことを示す（リニア事件、行為は2018年以前）。 | S-GCN-G-003@附属明細表（引当金明細表）注4(support) | 命令額は本注記からは不明。公取委原文は未取得（Access Denied）。 |
| C-GCN-G-024 | inference | FY2021–FY2023 | capital_allocation | 清水の発行済株式総数はFY2021 788,514,613株からFY2023 743,676,313株へ減少し、この間の親会社株主帰属純利益は477.6億円→171.6億円と減少した（FY2023配当性向125.5%）。利益の底で株主還元（自己株式取得・消却）が進んでいる。 | S-SHIMIZU-G-001@p.2–3 主要な経営指標等の推移(support) | 年度別の政策保有株式売却額は未取得で、売却との同期性は直接示せない。 |

## 数値（145）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-045 | share_price_first_available_monthly_close | 2000-01-31 | 265.0 | JPY | listed share (ticker 1803.T) | S-CORE-012@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-046 | share_price_latest_monthly_close | 2026-12-04 | 2221.0 | JPY | listed share (ticker 1803.T) | S-CORE-012@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-047 | share_price_max_drawdown_monthly | 2005-12-31→2012-06-30 | -0.7354 | ratio | listed share (ticker 1803.T) | S-CORE-012@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-048 | share_price_cagr_ex_dividend | 2000-01-31〜2026-12-04 | 0.0824 | ratio/yr | listed share (ticker 1803.T) | S-CORE-012@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-SHIMIZU-G-001 | net_sales | FY2025 (2025-04-01〜2026-03-31) | 2057802 | 百万円 | 連結 | S-SHIMIZU-G-001@p.2 指標 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-002 | net_sales | FY2024 (2024-04-01〜2025-03-31) | 1944360 | 百万円 | 連結 | S-SHIMIZU-G-001@p.2 指標 | J-GAAP・原値・名目（第124期有報掲載の暫定会計処理確定後の値） |
| M-SHIMIZU-G-003 | net_sales | FY2023 (2023-04-01〜2024-03-31) | 2005518 | 百万円 | 連結 | S-SHIMIZU-G-001@p.2 指標 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-004 | net_sales | FY2022 (2022-04-01〜2023-03-31) | 1933814 | 百万円 | 連結 | S-SHIMIZU-G-001@p.2 指標 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-005 | net_sales | FY2021 (2021-04-01〜2022-03-31) | 1482961 | 百万円 | 連結 | S-SHIMIZU-G-001@p.2 指標 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-006 | ordinary_profit | FY2025 (2025-04-01〜2026-03-31) | 122324 | 百万円 | 連結 | S-SHIMIZU-G-001@p.2 指標 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-007 | ordinary_profit | FY2024 (2024-04-01〜2025-03-31) | 71664 | 百万円 | 連結 | S-SHIMIZU-G-001@p.2 指標 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-008 | ordinary_profit | FY2023 (2023-04-01〜2024-03-31) | -19834 | 百万円 | 連結 | S-SHIMIZU-G-001@p.2 指標 | J-GAAP・原値・名目（経常損失） |
| M-SHIMIZU-G-009 | ordinary_profit | FY2022 (2022-04-01〜2023-03-31) | 56546 | 百万円 | 連結 | S-SHIMIZU-G-001@p.2 指標 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-010 | ordinary_profit | FY2021 (2021-04-01〜2022-03-31) | 50419 | 百万円 | 連結 | S-SHIMIZU-G-001@p.2 指標 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-011 | net_income_parent | FY2025 (2025-04-01〜2026-03-31) | 126617 | 百万円 | 連結 | S-SHIMIZU-G-001@p.2 指標 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-012 | net_income_parent | FY2023 (2023-04-01〜2024-03-31) | 17163 | 百万円 | 連結 | S-SHIMIZU-G-001@p.2 指標 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-013 | operating_profit | FY2025 (2025-04-01〜2026-03-31) | 118669 | 百万円 | 連結 | S-SHIMIZU-G-001@経営成績/セグメント調整 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-014 | operating_profit | FY2023 (2023-04-01〜2024-03-31) | -24600 | 百万円 | 連結 | S-SHIMIZU-G-002@【経営成績の分析】 | J-GAAP・文中「246億円の損失」からの換算値（億円→百万円） |
| M-SHIMIZU-G-015 | total_assets | FY2025 (2025-04-01〜2026-03-31) | 2654382 | 百万円 | 連結 | S-SHIMIZU-G-001@p.2 指標 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-016 | net_assets | FY2025 (2025-04-01〜2026-03-31) | 1001175 | 百万円 | 連結 | S-SHIMIZU-G-001@p.2 指標 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-017 | equity_ratio | FY2025 (2025-04-01〜2026-03-31) | 36.8 | % | 連結 | S-SHIMIZU-G-001@p.2 指標 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-018 | equity_ratio | FY2014 (2014-04-01〜2015-03-31) | 28.0 | % | 連結 | S-SHIMIZU-G-004@p.2 指標 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-019 | equity_ratio | FY2010 (2010-04-01〜2011-03-31) | 20.6 | % | 連結 | S-SHIMIZU-G-004@p.2 指標 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-020 | roe | FY2025 (2025-04-01〜2026-03-31) | 13.8 | % | 連結 | S-SHIMIZU-G-001@p.2 指標 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-021 | roe | FY2014 (2014-04-01〜2015-03-31) | 7.9 | % | 連結 | S-SHIMIZU-G-004@p.2 指標 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-022 | operating_cash_flow | FY2025 (2025-04-01〜2026-03-31) | 41639 | 百万円 | 連結 | S-SHIMIZU-G-001@p.2 指標 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-023 | operating_cash_flow | FY2024 (2024-04-01〜2025-03-31) | 159094 | 百万円 | 連結 | S-SHIMIZU-G-001@p.2 指標 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-024 | financing_cash_flow | FY2025 (2025-04-01〜2026-03-31) | -120591 | 百万円 | 連結 | S-SHIMIZU-G-001@p.2 指標 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-025 | cash_and_equivalents_end | FY2025 (2025-04-01〜2026-03-31) | 354492 | 百万円 | 連結 | S-SHIMIZU-G-001@p.2 指標 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-026 | dividend_per_share | FY2025 (2025-04-01〜2026-03-31) | 72 | 円 | 単体(提出会社) | S-SHIMIZU-G-001@p.3 指標 | J-GAAP・期末50円は決議予定 |
| M-SHIMIZU-G-027 | dividend_per_share | FY2023 (2023-04-01〜2024-03-31) | 20 | 円 | 単体(提出会社) | S-SHIMIZU-G-001@p.3 指標 | J-GAAP・配当性向125.5% |
| M-SHIMIZU-G-028 | payout_ratio | FY2025 (2025-04-01〜2026-03-31) | 36.7 | % | 単体(提出会社) | S-SHIMIZU-G-001@p.3 指標 | J-GAAP |
| M-SHIMIZU-G-029 | shares_issued | FY2024 (2024-04-01〜2025-03-31) | 716689413 | 株 | 単体(提出会社) | S-SHIMIZU-G-001@p.3 指標 | 発行済株式総数 |
| M-SHIMIZU-G-030 | segment_profit_construction | FY2025 (2025-04-01〜2026-03-31) | 90681 | 百万円 | 当社建設事業 | S-SHIMIZU-G-001@セグメント情報 | セグメント利益（引当金の繰入・取崩を含まない） |
| M-SHIMIZU-G-031 | segment_profit_investment_dev | FY2025 (2025-04-01〜2026-03-31) | 16734 | 百万円 | 当社投資開発事業 | S-SHIMIZU-G-001@セグメント情報 | 同上 |
| M-SHIMIZU-G-032 | segment_profit_road | FY2025 (2025-04-01〜2026-03-31) | 10585 | 百万円 | 道路舗装事業 | S-SHIMIZU-G-001@セグメント情報 | 同上 |
| M-SHIMIZU-G-033 | segment_profit_other | FY2025 (2025-04-01〜2026-03-31) | 30527 | 百万円 | その他 | S-SHIMIZU-G-001@セグメント情報 | 同上 |
| M-SHIMIZU-G-034 | segment_profit_construction | FY2024 (2024-04-01〜2025-03-31) | 56436 | 百万円 | 当社建設事業 | S-SHIMIZU-G-001@セグメント情報（前期比較） | 同上 |
| M-SHIMIZU-G-035 | segment_profit_investment_dev | FY2024 (2024-04-01〜2025-03-31) | 16863 | 百万円 | 当社投資開発事業 | S-SHIMIZU-G-001@セグメント情報（前期比較） | 同上 |
| M-SHIMIZU-G-036 | order_intake_building | FY2025 (2025-04-01〜2026-03-31) | 1450592 | 百万円 | 当社建設事業（建築） | S-SHIMIZU-G-001@受注(契約)高表 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-037 | order_backlog_building | FY2025 (2025-04-01〜2026-03-31) | 1893314 | 百万円 | 当社建設事業（建築） | S-SHIMIZU-G-001@受注(契約)高表 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-038 | order_backlog_civil | FY2025 (2025-04-01〜2026-03-31) | 675442 | 百万円 | 当社建設事業（土木） | S-SHIMIZU-G-001@受注(契約)高表 | J-GAAP・原値・名目 |
| M-SHIMIZU-G-039 | capex | FY2025 (2025-04-01〜2026-03-31) | 97900 | 百万円 | 連結 | S-SHIMIZU-G-001@【設備投資等の概要】 | 文中「979億円」の換算値 |
| M-SHIMIZU-G-040 | rd_expense | FY2025 (2025-04-01〜2026-03-31) | 23100 | 百万円 | 連結 | S-SHIMIZU-G-001@【研究開発活動】 | 文中「231億円」の換算値 |
| M-SHIMIZU-G-041 | rd_expense | FY2014 (2014-04-01〜2015-03-31) | 11100 | 百万円 | 連結 | S-SHIMIZU-G-004@【研究開発活動】 | 文中「111億円」の換算値 |
| M-SHIMIZU-G-042 | growth_investment_actual | FY2025 (2025-04-01〜2026-03-31) | 235000 | 百万円 | 連結(中計累計) | S-SHIMIZU-G-001@p.18 | 文中「2,350億円」計画3,600億円（2026-03末時点の累計） |
| M-SHIMIZU-G-043 | cross_holding_ratio_net_assets | FY2025 (2025-04-01〜2026-03-31) | 24.4 | % | 連結 | S-SHIMIZU-G-001@p.20 | 政策保有株式残高/連結純資産 |
| M-SHIMIZU-G-044 | cross_holding_sales_proceeds | FY2025 (2025-04-01〜2026-03-31) | 109100 | 百万円 | 連結 | S-SHIMIZU-G-001@p.20 | 文中「1,091億円」の換算値 |
| M-SHIMIZU-G-045 | employees_consolidated | FY2025 (2025-04-01〜2026-03-31) | 22278 | 人 | 連結 | S-SHIMIZU-G-001@p.2 指標 | 契約社員2,100人を含む |
| M-SHIMIZU-G-046 | employees_consolidated | FY2021 (2021-04-01〜2022-03-31) | 19661 | 人 | 連結 | S-SHIMIZU-G-001@p.2 指標 | 契約社員2,625人を含む |
| M-SHIMIZU-G-047 | employees_consolidated | FY2014 (2014-04-01〜2015-03-31) | 15587 | 人 | 連結 | S-SHIMIZU-G-004@p.2 指標 | 契約社員3,512人を含む |
| M-SHIMIZU-G-048 | employees_parent | FY2025 (2025-04-01〜2026-03-31) | 11434 | 人 | 単体(提出会社) | S-SHIMIZU-G-001@p.96 | 契約社員199人を含む |
| M-SHIMIZU-G-049 | average_age | FY2025 (2025-04-01〜2026-03-31) | 43.7 | 歳 | 単体(提出会社) | S-SHIMIZU-G-001@p.96 | 契約社員を除く11,235人 |
| M-SHIMIZU-G-050 | average_age | FY2014 (2014-04-01〜2015-03-31) | 43.4 | 歳 | 単体(提出会社) | S-SHIMIZU-G-004@従業員の状況 | 契約社員2,187人を除く8,360人 |
| M-SHIMIZU-G-051 | average_tenure | FY2025 (2025-04-01〜2026-03-31) | 16.1 | 年 | 単体(提出会社) | S-SHIMIZU-G-001@p.96 |  |
| M-SHIMIZU-G-052 | average_tenure | FY2014 (2014-04-01〜2015-03-31) | 17.3 | 年 | 単体(提出会社) | S-SHIMIZU-G-004@従業員の状況 |  |
| M-SHIMIZU-G-053 | average_annual_salary | FY2025 (2025-04-01〜2026-03-31) | 10431 | 千円 | 単体(提出会社) | S-SHIMIZU-G-001@p.96 | 期末手当・諸手当を含む |
| M-SHIMIZU-G-054 | average_annual_salary | FY2014 (2014-04-01〜2015-03-31) | 8793 | 千円 | 単体(提出会社) | S-SHIMIZU-G-004@従業員の状況 | 賞与・諸手当を含む |
| M-SHIMIZU-G-055 | female_manager_ratio | FY2025 (2025-04-01〜2026-03-31) | 5.7 | % | 単体(提出会社) | S-SHIMIZU-G-001@p.97 ④ | 女活法に基づく算出 |
| M-SHIMIZU-G-056 | male_childcare_leave_rate | FY2025 (2025-04-01〜2026-03-31) | 94.0 | % | 単体(提出会社) | S-SHIMIZU-G-001@p.97 ④ | 育児介護休業法施行規則に基づく |
| M-SHIMIZU-G-057 | antitrust_provision_expense | FY2017 (2017-04-01〜2018-03-31) | 2000 | 百万円 | 連結 | S-SHIMIZU-G-003@連結損益計算書 前期列 | 特別損失・期列は表見出しからの判断 |
| M-SHIMIZU-G-058 | top10_shareholders_ratio | 2026-03-31 | 48.81 | % | 大株主上位10名 | S-SHIMIZU-G-001@【大株主の状況】 | 発行済株式（自己株式除く）に対する所有割合の合計 |
| M-GCN-G-125 | ordinary_margin_consolidated_calc | FY2010 | 1.44 | % | 連結 | S-SHIMIZU-G-004@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益18815.0百万円/売上高1303755.0百万円から算出 |
| M-GCN-G-126 | ordinary_margin_standalone_calc | FY2010 | 1.43 | % | 単体(提出会社) | S-SHIMIZU-G-004@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益16508.0百万円/売上高1154012.0百万円から算出 |
| M-GCN-G-127 | ordinary_margin_consolidated_calc | FY2011 | 1.21 | % | 連結 | S-SHIMIZU-G-004@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益16159.0百万円/売上高1336194.0百万円から算出 |
| M-GCN-G-128 | ordinary_margin_standalone_calc | FY2011 | 1.52 | % | 単体(提出会社) | S-SHIMIZU-G-004@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益18067.0百万円/売上高1184864.0百万円から算出 |
| M-GCN-G-129 | tokumei_ratio_building | FY2011 | 42.2 | % | 単体(提出会社)・建築工事 | S-GCN-G-001@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-130 | orders_received_building_standalone | FY2011 | 911098.0 | 百万円 | 単体(提出会社)・建築 | S-GCN-G-001@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-131 | ordinary_margin_consolidated_calc | FY2012 | 1.22 | % | 連結 | S-GCN-G-002@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益17330.0百万円/売上高1416044.0百万円から算出 |
| M-GCN-G-132 | ordinary_margin_standalone_calc | FY2012 | 1.0 | % | 単体(提出会社) | S-GCN-G-002@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益12115.0百万円/売上高1217341.0百万円から算出 |
| M-GCN-G-133 | tokumei_ratio_building | FY2012 | 40.9 | % | 単体(提出会社)・建築工事 | S-GCN-G-001@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-134 | orders_received_building_standalone | FY2012 | 939120.0 | 百万円 | 単体(提出会社)・建築 | S-GCN-G-001@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-135 | ordinary_margin_consolidated_calc | FY2013 | 1.95 | % | 連結 | S-GCN-G-002@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益29277.0百万円/売上高1497578.0百万円から算出 |
| M-GCN-G-136 | ordinary_margin_standalone_calc | FY2013 | 1.29 | % | 単体(提出会社) | S-GCN-G-002@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益16126.0百万円/売上高1253060.0百万円から算出 |
| M-GCN-G-137 | tokumei_ratio_building | FY2013 | 45.5 | % | 単体(提出会社)・建築工事 | S-SHIMIZU-G-004@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-138 | orders_received_building_standalone | FY2013 | 1051483.0 | 百万円 | 単体(提出会社)・建築 | S-SHIMIZU-G-004@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-139 | ordinary_margin_consolidated_calc | FY2014 | 3.59 | % | 連結 | S-SHIMIZU-G-003@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益56246.0百万円/売上高1567843.0百万円から算出 |
| M-GCN-G-140 | ordinary_margin_standalone_calc | FY2014 | 3.18 | % | 単体(提出会社) | S-SHIMIZU-G-003@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益42583.0百万円/売上高1340766.0百万円から算出 |
| M-GCN-G-141 | tokumei_ratio_building | FY2014 | 42.0 | % | 単体(提出会社)・建築工事 | S-SHIMIZU-G-004@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-142 | orders_received_building_standalone | FY2014 | 1040785.0 | 百万円 | 単体(提出会社)・建築 | S-SHIMIZU-G-004@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-143 | ordinary_margin_consolidated_calc | FY2015 | 5.74 | % | 連結 | S-SHIMIZU-G-003@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益95501.0百万円/売上高1664933.0百万円から算出 |
| M-GCN-G-144 | ordinary_margin_standalone_calc | FY2015 | 5.77 | % | 単体(提出会社) | S-SHIMIZU-G-003@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益81177.0百万円/売上高1406833.0百万円から算出 |
| M-GCN-G-145 | tokumei_ratio_building | FY2015 | 40.6 | % | 単体(提出会社)・建築工事 | S-GCN-G-002@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-146 | orders_received_building_standalone | FY2015 | 1000775.0 | 百万円 | 単体(提出会社)・建築 | S-GCN-G-002@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-147 | ordinary_margin_consolidated_calc | FY2016 | 8.37 | % | 連結 | S-GCN-G-003@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益131197.0百万円/売上高1567427.0百万円から算出 |
| M-GCN-G-148 | ordinary_margin_standalone_calc | FY2016 | 8.89 | % | 単体(提出会社) | S-GCN-G-003@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益114878.0百万円/売上高1291550.0百万円から算出 |
| M-GCN-G-149 | tokumei_ratio_building | FY2016 | 36.5 | % | 単体(提出会社)・建築工事 | S-GCN-G-002@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-150 | orders_received_building_standalone | FY2016 | 1112687.0 | 百万円 | 単体(提出会社)・建築 | S-GCN-G-002@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-151 | ordinary_margin_consolidated_calc | FY2017 | 8.17 | % | 連結 | S-GCN-G-003@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益124130.0百万円/売上高1519435.0百万円から算出 |
| M-GCN-G-152 | ordinary_margin_standalone_calc | FY2017 | 8.96 | % | 単体(提出会社) | S-GCN-G-003@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益113116.0百万円/売上高1262554.0百万円から算出 |
| M-GCN-G-153 | tokumei_ratio_building | FY2017 | 37.1 | % | 単体(提出会社)・建築工事 | S-SHIMIZU-G-003@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-154 | orders_received_building_standalone | FY2017 | 1151999.0 | 百万円 | 単体(提出会社)・建築 | S-SHIMIZU-G-003@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-155 | ordinary_margin_consolidated_calc | FY2018 | 8.05 | % | 連結 | S-GCN-G-004@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益133957.0百万円/売上高1664960.0百万円から算出 |
| M-GCN-G-156 | ordinary_margin_standalone_calc | FY2018 | 8.65 | % | 単体(提出会社) | S-GCN-G-004@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益121742.0百万円/売上高1406730.0百万円から算出 |
| M-GCN-G-157 | tokumei_ratio_building | FY2018 | 32.5 | % | 単体(提出会社)・建築工事 | S-SHIMIZU-G-003@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-158 | orders_received_building_standalone | FY2018 | 1342071.0 | 百万円 | 単体(提出会社)・建築 | S-SHIMIZU-G-003@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-159 | ordinary_margin_consolidated_calc | FY2019 | 8.12 | % | 連結 | S-SHIMIZU-G-002@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益137986百万円/売上高1698292.0百万円から算出 |
| M-GCN-G-160 | ordinary_margin_standalone_calc | FY2019 | 8.65 | % | 単体(提出会社) | S-SHIMIZU-G-002@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益122686百万円/売上高1417604.0百万円から算出 |
| M-GCN-G-161 | tokumei_ratio_building | FY2019 | 50.9 | % | 単体(提出会社)・建築工事 | S-GCN-G-003@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-162 | orders_received_building_standalone | FY2019 | 907799.0 | 百万円 | 単体(提出会社)・建築 | S-GCN-G-003@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-163 | ordinary_margin_consolidated_calc | FY2020 | 7.24 | % | 連結 | S-SHIMIZU-G-002@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益105465百万円/売上高1456473.0百万円から算出 |
| M-GCN-G-164 | ordinary_margin_standalone_calc | FY2020 | 7.89 | % | 単体(提出会社) | S-SHIMIZU-G-002@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益98613百万円/売上高1249985.0百万円から算出 |
| M-GCN-G-165 | tokumei_ratio_building | FY2020 | 37.1 | % | 単体(提出会社)・建築工事 | S-GCN-G-003@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-166 | orders_received_building_standalone | FY2020 | 817718.0 | 百万円 | 単体(提出会社)・建築 | S-GCN-G-003@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-167 | ordinary_margin_consolidated_calc | FY2021 | 3.4 | % | 連結 | S-SHIMIZU-G-002@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益50419百万円/売上高1482961.0百万円から算出 |
| M-GCN-G-168 | ordinary_margin_standalone_calc | FY2021 | 3.41 | % | 単体(提出会社) | S-SHIMIZU-G-002@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益43926百万円/売上高1287352.0百万円から算出 |
| M-GCN-G-169 | tokumei_ratio_building | FY2021 | 29.0 | % | 単体(提出会社)・建築工事 | S-GCN-G-004@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-170 | orders_received_building_standalone | FY2021 | 1146342.0 | 百万円 | 単体(提出会社)・建築 | S-GCN-G-004@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-171 | ordinary_margin_consolidated_calc | FY2022 | 2.92 | % | 連結 | S-SHIMIZU-G-002@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益56546百万円/売上高1933814.0百万円から算出 |
| M-GCN-G-172 | ordinary_margin_standalone_calc | FY2022 | 2.66 | % | 単体(提出会社) | S-SHIMIZU-G-002@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益41389百万円/売上高1557325.0百万円から算出 |
| M-GCN-G-173 | tokumei_ratio_building | FY2022 | 40.7 | % | 単体(提出会社)・建築工事 | S-SHIMIZU-G-002@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-174 | orders_received_building_standalone | FY2022 | 1142688.0 | 百万円 | 単体(提出会社)・建築 | S-SHIMIZU-G-002@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-175 | ordinary_margin_consolidated_calc | FY2023 | -0.99 | % | 連結 | S-SHIMIZU-G-002@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益-19834百万円/売上高2005518.0百万円から算出 |
| M-GCN-G-176 | ordinary_margin_standalone_calc | FY2023 | -2.37 | % | 単体(提出会社) | S-SHIMIZU-G-002@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益-37467百万円/売上高1577909.0百万円から算出 |
| M-GCN-G-177 | tokumei_ratio_building | FY2023 | 34.5 | % | 単体(提出会社)・建築工事 | S-SHIMIZU-G-002@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-178 | orders_received_building_standalone | FY2023 | 1385820.0 | 百万円 | 単体(提出会社)・建築 | S-SHIMIZU-G-002@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-179 | ordinary_margin_consolidated_calc | FY2024 | 3.69 | % | 連結 | S-SHIMIZU-G-001@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益71664百万円/売上高1944360.0百万円から算出 |
| M-GCN-G-180 | ordinary_margin_standalone_calc | FY2024 | 3.44 | % | 単体(提出会社) | S-SHIMIZU-G-001@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益51674百万円/売上高1501519.0百万円から算出 |
| M-GCN-G-181 | tokumei_ratio_building | FY2024 | 62.0 | % | 単体(提出会社)・建築工事 | S-SHIMIZU-G-001@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-182 | orders_received_building_standalone | FY2024 | 1048314.0 | 百万円 | 単体(提出会社)・建築 | S-SHIMIZU-G-001@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-183 | ordinary_margin_consolidated_calc | FY2025 | 5.94 | % | 連結 | S-SHIMIZU-G-001@主要な経営指標等の推移（連結）売上高・経常利益 | 経常利益122324百万円/売上高2057802.0百万円から算出 |
| M-GCN-G-184 | ordinary_margin_standalone_calc | FY2025 | 6.06 | % | 単体(提出会社) | S-SHIMIZU-G-001@主要な経営指標等の推移（提出会社）売上高・経常利益 | 経常利益96374百万円/売上高1589544.0百万円から算出 |
| M-GCN-G-185 | tokumei_ratio_building | FY2025 | 47.7 | % | 単体(提出会社)・建築工事 | S-SHIMIZU-G-001@受注工事高の受注方法別比率 | 請負金額比。有報の前期・当期2期表から抽出 |
| M-GCN-G-186 | orders_received_building_standalone | FY2025 | 1450592.0 | 百万円 | 単体(提出会社)・建築 | S-SHIMIZU-G-001@受注工事高表（建築・当期受注高） | 契約変更増減を含む当期受注高 |
| M-GCN-G-314 | construction_segment_profit | FY2015 | 937.0 | 億円 | 連結セグメント | S-GCN-G-002@経営成績等の状況（セグメント別） | FY2016値1129億円を前年比+20.5%で逆算 |
| M-GCN-G-315 | construction_segment_profit | FY2016 | 1129.0 | 億円 | 連結セグメント | S-GCN-G-002@経営成績等の状況（セグメント別） | 本文記載 |
| M-GCN-G-316 | construction_segment_profit | FY2017 | 1059.0 | 億円 | 連結セグメント | S-SHIMIZU-G-003@経営成績等の状況（セグメント別） | FY2018値1339億円を前年比+26.4%で逆算 |
| M-GCN-G-317 | construction_segment_profit | FY2018 | 1339.0 | 億円 | 連結セグメント | S-SHIMIZU-G-003@経営成績等の状況（セグメント別） | 本文記載 |
| M-GCN-G-318 | construction_segment_profit | FY2019 | 1451.0 | 億円 | 連結セグメント | S-GCN-G-003@経営成績等の状況（セグメント別） | FY2020値1075億円を前年比-25.9%で逆算 |
| M-GCN-G-319 | construction_segment_profit | FY2020 | 1075.0 | 億円 | 連結セグメント | S-GCN-G-003@経営成績等の状況（セグメント別） | 本文記載 |
| M-GCN-G-320 | construction_segment_profit | FY2021 | 568.0 | 億円 | 連結セグメント | S-GCN-G-004@経営成績等の状況（セグメント別） | FY2022値486億円を前年比-14.4%で逆算 |
| M-GCN-G-321 | construction_segment_profit | FY2022 | 486.0 | 億円 | 連結セグメント | S-GCN-G-004@経営成績等の状況（セグメント別） | 本文記載 |
| M-GCN-G-322 | construction_segment_profit | FY2023 | 207.0 | 億円 | 連結セグメント | S-SHIMIZU-G-002@経営成績等の状況（セグメント別） | 既存主張C-SHIMIZU-G-036 |
| M-GCN-G-323 | construction_segment_profit | FY2024 | 564.0 | 億円 | 連結セグメント | S-SHIMIZU-G-001@経営成績等の状況（セグメント別） | 既存主張C-SHIMIZU-G-036 |
| M-GCN-G-324 | construction_segment_profit | FY2025 | 906.0 | 億円 | 連結セグメント | S-SHIMIZU-G-001@経営成績等の状況（セグメント別） | 既存主張C-SHIMIZU-G-035 |
| M-GCN-G-325 | invdev_segment_profit | FY2015 | 47.0 | 億円 | 連結セグメント | S-GCN-G-002@経営成績等の状況（セグメント別） | FY2016値53億円を前年比+12.8%で逆算 |
| M-GCN-G-326 | invdev_segment_profit | FY2016 | 53.0 | 億円 | 連結セグメント | S-GCN-G-002@経営成績等の状況（セグメント別） | 本文記載 |
| M-GCN-G-327 | invdev_segment_profit | FY2017 | 109.0 | 億円 | 連結セグメント | S-SHIMIZU-G-003@経営成績等の状況（セグメント別） | FY2018値87億円を前年比-20.2%で逆算 |
| M-GCN-G-328 | invdev_segment_profit | FY2018 | 87.0 | 億円 | 連結セグメント | S-SHIMIZU-G-003@経営成績等の状況（セグメント別） | 本文記載 |
| M-GCN-G-329 | invdev_segment_profit | FY2019 | 102.0 | 億円 | 連結セグメント | S-GCN-G-003@経営成績等の状況（セグメント別） | FY2020値149億円を前年比+45.4%で逆算 |
| M-GCN-G-330 | invdev_segment_profit | FY2020 | 149.0 | 億円 | 連結セグメント | S-GCN-G-003@経営成績等の状況（セグメント別） | 本文記載 |
| M-GCN-G-331 | invdev_segment_profit | FY2021 | 478.0 | 億円 | 連結セグメント | S-GCN-G-004@経営成績等の状況（セグメント別） | FY2022値381億円を前年比-20.3%で逆算 |
| M-GCN-G-332 | invdev_segment_profit | FY2022 | 381.0 | 億円 | 連結セグメント | S-GCN-G-004@経営成績等の状況（セグメント別） | 本文記載 |
| M-GCN-G-333 | invdev_segment_profit | FY2024 | 169.0 | 億円 | 連結セグメント | S-SHIMIZU-G-001@経営成績等の状況（セグメント別） | 既存主張C-SHIMIZU-G-036 |
| M-GCN-G-334 | invdev_segment_profit | FY2025 | 167.0 | 億円 | 連結セグメント | S-SHIMIZU-G-001@経営成績等の状況（セグメント別） | 既存主張C-SHIMIZU-G-036 |

## 仮説（全版・全状態 18）

- **H-SHIMIZU-G-01** v1 状態=candidate 置換元=- 作成=SHIMIZU-general-W1 企業=SHIMIZU
  - 主張：清水建設の連結利益は当社建設事業の工事採算（工事損失引当の有無）に支配され、投資開発等の非建設利益は建設利益の変動を緩衝するが吸収しきれない。
  - 予測：建設事業セグメント利益が前年比で±30%以上動く年に、投資開発セグメント利益の変動幅は±10%以内に収まり、連結営業利益の符号は建設利益の変動方向と一致する。; 工事損失引当金の大型計上年（FY2023型）の翌年に当社建設事業利益は回復するが、受注残の採算が時間遅れで効くため回復幅は1期遅れて現れる。 ／ 反証条件：建設事業が大きく変動した年に連結営業利益の変動が非建設利益の変動で主に説明される、または投資開発利益が建設悪化と同期して大きく減少する年が見つかる。
- **H-SHIMIZU-G-02** v1 状態=candidate 置換元=- 作成=SHIMIZU-general-W1 企業=SHIMIZU
  - 主張：2018年の独占禁止法違反事件への対応として、営業機能の一元化と独立した倫理組織の新設という権限構造の変更が行われ、その後の公式発信ではコンプライアンスが人事異動・通報など組織制度として固定化されている。
  - 予測：2018年4月以降の有報で営業総本部・企業倫理室が継続して記載され、制度記述（人事異動・通報制度）が拡張される。; 2019年以降、同種の指名停止・行政処分が新たに発生しない期間が続く（発生すれば不成立）。 ／ 反証条件：2018年以降に新たな談合・受注調整の行政処分・刑事事件が清水建設で確認される、または有報から営業総本部・企業倫理室の記載が消える。
- **H-SHIMIZU-G-03** v1 状態=candidate 置換元=- 作成=SHIMIZU-general-W1 企業=SHIMIZU
  - 主張：政策保有株式と賃貸不動産の売却で得た資金は、成長投資・M&Aと配当・自己株式取得に再配分され、その結果ROEと株主還元水準が2023年度を底に上昇した。
  - 予測：政策保有株式の売却額が大きい年ほど、同年または翌年の配当・自己株式取得・M&A投資が増える（正の相関、時間遅れ0〜1期）。; 政策保有比率の低下とPBRの上昇方向の同時進行は、株価上昇がない場合には見られない。 ／ 反証条件：売却年に還元・投資が増えない、または営業CFが借入や保有資産売却を伴わないまま同じ還元・投資水準を維持できることが示される。
- **H-SHIMIZU-G-04** v1 状態=candidate 置換元=- 作成=SHIMIZU-general-W1 企業=SHIMIZU
  - 主張：トップ層は営業・支店長経路と、建築・土木・エンジニアリングの本部長経路の二系統から昇進する。この昇進経路により、経営判断は営業採算と技術本部の両方に依存する。
  - 予測：歴代社長・副社長の経歴を収集すると、支店長（営業）経験者が過半を占め、土木・エンジニアリング出身が一定割合で存在する。; 損失年（FY2023）前後の社長交代・担当役員の配置変更が確認されれば営業・生産管理責任と結びつく。 ／ 反証条件：歴代社長の過半が本社企画・財務・海外など支店長以外の経路で昇進していることが確認される。
- **H-GCN-G-001** v2 状態=registered 置換元=H-SHIMIZU-G-01 作成=XFER-general-GCN-W2 企業=SHIMIZU
  - 主張：清水の連結利益の方向は当社建設事業の採算が決め、当社投資開発事業の利益は建設利益の悪化局面で逆方向に増える（物件売却時期の裁量による能動的な緩衝）が、相殺は部分的（建設減益額の概ね1〜6割）にとどまる。
  - 予測：次に建設事業利益が前年比−30%以上減少する年に、投資開発事業利益は前年比で増加する; その年の相殺率（Δ投資開発/／Δ建設／）は0.1〜0.6の範囲; 連結営業利益の増減方向は建設事業利益の方向と一致する ／ 反証条件：建設事業利益が−30%以上減少した年に投資開発利益も同時に20%以上減少する、または相殺率が1を超えて連結利益が建設利益と逆方向に動く。
  - 改訂理由：原版の数値予測（投資開発±10%以内）が未使用期間FY2021と大成で不成立。非建設利益は受動的横ばいではなく逆相関（r=−0.67）だったため、能動的緩衝として再定式化。
- **H-GCN-G-002** v2 状態=registered 置換元=H-SHIMIZU-G-02 作成=XFER-general-GCN-W2 企業=SHIMIZU
  - 主張：2018年の独禁法違反事件後の権限構造変更（営業総本部への一元化・企業倫理室の新設）以後、清水では2018年4月以降の行為に起因する談合・受注調整の行政処分・刑事事件が発生していない。
  - 予測：2027年度までの有報・国交省ネガティブ情報・公取委公表に、2018年4月以降の行為に起因する清水の独禁法・入札関連の処分が現れない; 有報の営業総本部・企業倫理室・通報制度の記載が継続する ／ 反証条件：2018年4月以降の行為を対象とする独禁法違反・入札談合の処分（排除措置命令、課徴金、刑事、指名停止）が清水に確認される。2018年以前の行為に対する2019–2020年の処分は反証に含めない。
  - 改訂理由：原版の反証条件は処分時点と行為時点を区別せず、FY2020の課徴金納付命令（2018年以前の行為）で誤って反証されうるため、行為日基準に修正。
- **H-GCN-G-003** v2 状態=untestable 置換元=H-SHIMIZU-G-04 作成=XFER-general-GCN-W2 企業=SHIMIZU
  - 主張：（検証不能として記録）トップ層が営業・支店長経路と技術本部長経路の二系統から昇進し、経営判断が営業採算と技術本部の両方に依存する。
  - 予測：歴代社長の過半が支店長経験者 ／ 反証条件：歴代社長の過半が支店長以外の経路で昇進している。
  - 改訂理由：支店長経路はクラスタ4社で共通（大林未確認）で企業差を説明する変動がなく、後半命題は観測可能な予測を持たないため検証不能。歴代社長系列が揃えば記述的事実として再登録可能。
- **H-GCN-G-004** v2 状態=registered 置換元=H-KAJIMA-G-01 作成=XFER-general-GCN-W2 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA
  - 主張：総合建設5社の利益率は業界共通の需給・コスト局面で大半（分散の約8割）が決まり、企業固有成分は大型工事の損失計上（工事損失引当の急増）が集中する年に限られる。鹿島のFY2014→FY2016の利益急増は共通局面とFY2014損失計上の反動の合成である。
  - 予測：FY2026–FY2028を加えた5社パネルでも年次共通成分は分散の60%以上; 残差が−1.5pt以下となる企業×年では、当該年度の有報に工事損失引当金の大幅増または大型工事の採算悪化の記載がある; FY2000–FY2010（未使用期間）でも年次共通成分は50%以上 ／ 反証条件：未使用期間（FY2000–FY2010またはFY2026–FY2030）で年次共通成分が分散の50%未満となる、または残差−1.5pt以下の年の過半で損失計上の記載がない。
  - 改訂理由：原版の鹿島固有の「受注採算の構造改善」は、同期の同業4社の同幅上昇と年次共通成分79%により識別できず、起点FY2014は損失計上年だったため、クラスタ共通因子＋企業固有の損失年に再定式化。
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
- **H-XG-03** v1 状態=registered 置換元=- 作成=XFER-general-CROSS-W4 企業=TAKASAGO,SANKI,SHIMIZU,OBAYASHI,KANEMATSU
  - 主張：中期経営計画の成長投資の実行率は、投資の受け皿（不動産開発・再エネ等の資産パイプライン）を持つか否かで分かれる。受け皿を持つ総合建設は計画を経過按分でおおむね実行し（0.7〜1.0）、資産軽量の専門工事・専門商社は計画の3〜5割にとどまり、資金を配当・自己株式・負債返済に回す。
  - 予測：清水の中計2024-2026は期間終了時に成長投資計画の80%以上を実行する; 高砂・三機・兼松の現中計は期間終了時に成長投資計画の60%未満; 次期中計でも受け皿のない資産軽量企業の経過按分実行率は0.6未満 ／ 反証条件：資産軽量企業（高砂・三機・兼松）のいずれかが計画期間終了時に成長投資計画の70%以上を実行する、または清水・大林が経過按分0.5未満にとどまる場合。
- **H-XG-05** v1 状態=registered 置換元=- 作成=XFER-general-CROSS-W4 企業=KAJIMA,TAISEI,OBAYASHI,SHIMIZU,CHUBU,KEPCO
  - 主張：違反事件の処分時期が企業の事後対応（係争か受入れか）で分岐するのは、処分が刑事判決の確定を要件とする経路（建設業法の営業停止など）に限られ、公取委の行政処分が先行する経路では係争企業も他社と同日に命令を受け、係争は命令後の取消訴訟として進む。
  - 予測：今後の独禁法事件で、刑事告発を伴わない行政処分では、係争を表明した企業の命令日は受入れ企業と同日になる; 刑事告発を伴う建設談合で無罪を主張した企業の建設業法上の処分は、刑事確定まで行われない ／ 反証条件：行政処分先行の事件で、係争を表明した企業だけ命令が1年以上遅れる例が出る、または刑事事件の係争企業が確定前に建設業法上の営業停止を受ける例が出る場合。

## 検証（14）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|
| V-GCN-G-001 | H-SHIMIZU-G-01 | mixed | True | FY2015–FY2025 | XFER-general-GCN-W2 (opus/high) | 未使用期間（FY2015–FY2022、有報4本の本文セグメント記述から逆算を含む系列）で予測1（±30%年の投資開発±10%以内）と連結利益の符号一致を判定。大成FY2021–25へ転用し、Δ建設とΔ開発の相関・相殺率を算出。 | 連結経常利益の増減方向は建設利益の方向と一致（清水FY2020・FY2021・FY2024・FY2025、大成FY2022–25）し、「建設採算が連結利益を支配する」中核は成立。しかし事前登録の数値予測（±10%以内）はFY2021で不成立（投資開発+221%）、大成でも2/4で不成立。非建設利益は受動的に横ばいではなく逆相関（清水r=−0.67、相殺率0.32）。仮説を「逆方向の緩衝（売却時期の裁量）」として改訂（H-GCN-G-001）。 | K-GCN-G-008 |
| V-GCN-G-002 | H-SHIMIZU-G-02 | inconclusive | True | FY2019–FY2025 | XFER-general-GCN-W2 (opus/high) | 反証条件（2018年以降の新たな談合・受注調整の処分、営業総本部・企業倫理室の記載消失）を、有報FY2020・FY2022・FY2023・FY2025の事業等のリスク・引当金注記で点検。2019–2020年の処分（営業停止・課徴金）が2018年以前の行為によるものかを区別。 | FY2020の課徴金納付命令（C-GCN-G-019）は2018年以前の行為に対するもので、反証条件の「新たな」違反には当たらない。読んだ有報範囲では2018年以降の行為による新たな独禁法処分の記載はない。ただし根拠は自社開示のみで、国交省ネガティブ情報・公取委の独立検索は未実施。反証条件が行為時点と処分時点を区別していないため、行為日基準に改訂（H-GCN-G-002）。 |  |
| V-GCN-G-003 | H-SHIMIZU-G-03 | inconclusive | True | FY2021–FY2025 | XFER-general-GCN-W2 (opus/high) | 還元が利益回復に由来するという競合仮説に対し、利益の底（FY2021–FY2023）の株式数・配当性向を確認。鹿島へ転用し、売却小規模でも還元が拡大するかを点検。 | 清水は純利益が477.6→171.6億円に減った期間に発行済株式を5.7%減らし（FY2023配当性向125.5%）、還元が利益に連動していない点は仮説側に整合。一方、予測1（年度別売却額と還元・投資の0〜1期ラグ相関）は年度別売却額が未取得で検定不能。鹿島では売却小規模のまま配当性向が上昇しており（K-GCN-G-014）、売却原資は還元拡大の必要条件ではない。仮説は原文のまま登録し、年度別データで再検定する。 | K-GCN-G-014 |
| V-GCN-G-004 | H-SHIMIZU-G-04 | inconclusive | True | 2005–2026 | XFER-general-GCN-W2 (opus/high) | 昇進経路仮説を同クラスタ4社の現経営トップの経歴（有報・CG報告書）に転用し、清水固有か業界共通かを判定。後半の命題（経営判断が営業採算と技術本部の両方に依存）の反証可能性を点検。 | 支店長（本店長）経験を経たトップは清水・大成・鹿島・竹中で共通に観察され（大林は未確認）、昇進経路はクラスタ内で変動がなく、清水固有の構造や企業間の差を説明できない。後半命題は観測可能な予測・反証条件を持たない。予測1（歴代社長の過半が支店長経験）は社史・過去有報未取得で未検定。現形では検証不能として扱う（H-GCN-G-003）。 |  |
| V-GCN-G-010 | H-TAISEI-G-02 | inconclusive | False | 2011–2026 | XFER-general-GCN-W2 (opus/high) | 内部昇進型の経営陣と是正の時間遅れの関係を、同クラスタ内で説明変数（昇進経路）に変動があるかで点検。 | 5社とも内部昇進・支店長経験型で、外部・管理部門登用型の対照がクラスタ内に存在しない。是正の遅れ（悪化から改革開示まで1〜2年）は清水（FY2023損失→2025年社長交代）・大林でも同程度に見えるが、中計サイクルという制度的競合仮説と識別できない。現データでは検証不能（H-GCN-G-010）。 |  |
| V-GCN-G-011 | H-TAISEI-G-03 | inconclusive | False | FY2025–FY2026 | XFER-general-GCN-W2 (opus/high) | 未使用期間（FY2026）は未到来のため、同業の類似目標の達成状況（清水の政策保有縮減目標）を転用比較し、予測の実現可能性と反証条件の妥当性を点検。 | 大成のFY2026末の比率・配当は未観測。同業の清水は20%目標を期限に未達（24.4%）で、目標の期限内達成は保証されない（K-GCN-G-012）。予測は観測可能・反証条件は明確で、仮説は原文のまま登録し、FY2026有報（2027年6月）で判定する。 | K-GCN-G-012 |
| V-GCN-G-013 | H-OBAYASHI-G-02 | inconclusive | False | FY2025 | XFER-general-GCN-W2 (opus/high) | FY2026以降の予測は未到来。同業のセグメント構成で「非国内建設比率」の定義差を点検（清水・大成）。 | FY2025の非建設（非当社建設）セグメント比率は清水（投資開発・道路・その他）で約39%、大成（開発）で約12%と、定義により大きく異なる。大林の予測（30%未満）は観測可能で反証条件も明確だが、比較には定義の統一が必要。仮説は原文のまま登録し、FY2026有報で判定。 |  |
| V-GCN-G-014 | H-OBAYASHI-G-03 | mixed | True | 2007–2026 | XFER-general-GCN-W2 (opus/high) | 同業4社（リニア事件の他3社、竹中）の逸脱事案の案件構造を過程追跡し、案件構造説と業界慣行説・個人要因説を識別できるか点検。 | 予測1（同業のJV大型案件で類似処分）は成立（リニア事件は4社同時）。しかし同時発生は業界共通慣行説とも同等に整合し識別力がない。リニアに参加しない竹中で民間建築現場の労災隠し（2007）があり、逸脱は官公庁大型JVに限らない（K-GCN-G-007）。「閾値を決める」は観測可能な量を持たない。案件類型別の将来発生を予測する形に改訂（H-GCN-G-012）。 | K-GCN-G-007 |
| V-XG-005 | H-GCN-G-009 | contradicts | True | FY2011〜FY2025（局面比較はFY2020〜FY20 | XFER-general-CROSS-W4 (opus/high) | 異業種（層）転用：国交省の建築工事費デフレーター（S-XG-001、各クラスタ検証が未使用）を局面変数として、空調設備2社・電気通信工事2社の利益率をFY2020→FY2023のコスト急騰局面で比較（RUN-XG-02 [1][2]）。 | 総合建設5社はコスト+14.1%の局面で−0.1〜−8.2pt低下（仮説と整合）。しかし受注残が売上の0.7〜1.6年分ある空調設備2社は+0.5・+4.1pt、関電工+1.4pt、エクシオ−0.8ptで、固定価格の手持ち工事という条件だけでは採算崩落は再現しない。総合建設のプールでは同年の相関がr=−0.21（傾き−0.20pt/1%）と弱く、専門工事層では2年後に正（r=+0.43〜+0.46）。元請という位置と専門工事層の価格改定力が必要条件とみられる（H-XG-01）。 | K-XG-001 |
| V-XG-006 | H-GCN-G-004 | mixed | True | 2014〜2025 | XFER-general-CROSS-W4 (opus/high) | 異業種（層）転用：9社（GCN5・HVC2・EIC2）の利益率変化を企業ごとに標準化し、全社共通の年次成分・クラスタ×年成分・企業残差に分解（2014〜2025年の共通10年、RUN-XG-02 [3]）。 | 全社共通の年次成分53.5%、クラスタ×年17.6%、企業残差28.9%。共通局面は層をまたいで存在する（クラスタ平均の相関GCN–HVC 0.53、GCN–EIC 0.58、HVC–EIC 0.81）が、総合建設内部の79.2%より小さく、2021〜2023年は層で位相がずれる。「局面支配」は同一層内では強く、層をまたぐと約半分に下がる。 |  |
| V-XG-008 | H-GCN-G-011 | supports | True | FY2013〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：空調設備の受注残カバレッジ・受注成長と粗利率の関係（HVC-W2の記録、GCN-W2は未使用）で、受注量と利益率の切り離しを検定。 | 高砂FY2013〜FY2020でカバレッジと粗利率の相関r=0.45（n=7）と弱く、FY2021〜FY2025の+11ptはカバレッジ変化（0.90→1.05年）に不釣り合い。三機はカバレッジ0.72〜0.85年でほぼ一定のまま+6.4pt。受注量・残高は利益率を決めないという切り離しは空調設備でも成立。 |  |
| V-XG-010 | H-HVC-G-009 | mixed | True | FY2019〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：総合建設（清水・大林）と専門商社（兼松）の中計投資実行率を経過按分で比較（RUN-XG-03 [C]）。 | 空調設備の経過按分実行率0.29〜0.40に対し、清水0.98、大林0.72と総合建設は計画に近いペースで実行。兼松は3年配分計画約930億円に対し2年で約321億円（経過按分約0.52）で中間。低実行は資産軽量・受け皿のない企業の条件付き現象とみられる（H-XG-03）。 | K-XG-006 |
| V-XG-015 | H-GCN-G-006 | mixed | True | 2021〜2023 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：電力カルテル（公取委の行政処分、2023年）で、係争企業と受入れ企業の処分時期を比較（S-XG-003、新規取得）。 | 係争を選んだ中部電力・同ミライズも命令は2023年3月30日で、他の違反事業者と同日。係争は命令後の取消訴訟として進み、処分時期は分岐しなかった。「事後対応で遅れが決まる」は刑事確定を処分要件とする経路に固有（H-XG-05）。 | K-XG-007 |
| V-XG-019 | H-GCN-G-007 | mixed | True | FY2004〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：研究開発費/売上高の帯（0.5〜1.5%）と「研究開発<不動産・開発投資」を電気通信工事・空調設備で点検。 | 電気通信工事は関電工0.18〜0.45%、エクシオ0.02〜0.16%（定義変更前）と帯の下限を下回る。空調設備の高砂は研究開発1,133〜2,971百万円で単体売上比0.5〜1.1%と帯内、設備投資が研究開発を上回る（FY2021〜FY2024）。帯は総合建設と空調設備に共通だが電気通信工事には当てはまらない。 |  |

## 転用（18）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|
| X-GCN-G-001 | H-TAKENAKA-G-01 | TAKENAKA | SHIMIZU | refuted | V-GCN-G-015 | 清水は受注方法別比率を開示し転用可能。lag1 r=+0.16、特命50.9%（FY2019）後に利益率急低下（K-GCN-G-001）。 |
| X-GCN-G-005 | H-TAISEI-G-01 | TAISEI | SHIMIZU | partially_supported | V-GCN-G-009 | 清水FY2021の建築受注+40%の2期後（FY2023）に単体経常利益率−5.8pt（5社平均差引−3.7pt）で予測に合致する唯一の事例。ただし同期は資材高騰と重なり受注量の寄与は識別不能。 |
| X-GCN-G-008 | H-OBAYASHI-G-01 | OBAYASHI | SHIMIZU | partially_supported | V-GCN-G-012 | 清水2019（受注−32%）は同期利益率横ばい・翌期売上−11.8%で合致、2024（−24%）は同期利益率上昇だが翌期売上+5.9%で売上側は不一致。 |
| X-GCN-G-010 | H-SHIMIZU-G-01 | SHIMIZU | TAISEI | partially_supported | V-GCN-G-001 | 連結利益の方向が建設（建築＋土木）利益で決まる点は大成FY2022–25で成立。開発利益は単調増加で、清水の逆相関（売却時期の裁量）とは機構が異なる。±10%予測は2/4で不成立。 |
| X-GCN-G-013 | H-SHIMIZU-G-03 | SHIMIZU | KAJIMA | refuted | V-GCN-G-003 | 鹿島は売却小規模のまま配当性向を引き上げ、売却原資の再配分という機構は鹿島の還元拡大を説明しない（K-GCN-G-014）。 |
| X-GCN-G-014 | H-SHIMIZU-G-03 | SHIMIZU | TAISEI | testing | V-GCN-G-003 | 大成もFY2025に政策保有株式828億円売却と大規模な自己株式取得・消却を同時に行っており機構は類似。年度別の売却額系列がなく相関検定は未実施。 |
| X-GCN-G-015 | H-TAISEI-G-03 | TAISEI | SHIMIZU | partially_supported | V-GCN-G-011 | 清水でも政策保有株式売却と還元・成長投資の同時進行は観察されるが、縮減目標（20%）は期限に未達（K-GCN-G-012）。目標達成の予測部分は同業で不成立。 |
| X-GCN-G-017 | H-OBAYASHI-G-03 | OBAYASHI | SHIMIZU | supported | V-GCN-G-014 | 清水もリニア事件（JR東海発注、JV大型土木）で同時に処分を受けた。ただし同時発生は業界慣行説とも整合。 |
| X-GCN-G-021 | H-SHIMIZU-G-04 | SHIMIZU | KAJIMA | supported | V-GCN-G-004 | 鹿島のトップも横浜・関西支店長経験者（C-GCN-G-027）。昇進経路は共通で企業差を説明しない（非識別性の根拠）。 |
| X-GCN-G-022 | H-TAISEI-G-02 | TAISEI | SHIMIZU | not_applicable | V-GCN-G-010 | 清水も内部昇進・支店長経験型で対照にならず、昇進経路と是正ラグの関係は同クラスタ内で検証できない。 |
| X-XG-013 | H-GCN-G-009 | GCN | HVC | refuted | V-XG-005 | 受注残0.7〜1.6年でもFY2020→FY2023に粗利率は低下せず。 |
| X-XG-014 | H-GCN-G-009 | GCN | EIC | refuted | V-XG-005 | 関電工+1.4pt、エクシオ−0.8pt（FY2022の一時低下はFY2021の高水準からの反落）。 |
| X-XG-015 | H-GCN-G-004 | GCN | HVC | partially_supported | V-XG-006 | 共通成分はあるが2021〜2023年は逆位相。 |
| X-XG-016 | H-GCN-G-004 | GCN | EIC | partially_supported | V-XG-006 | GCN–EICのクラスタ平均相関0.58。 |
| X-XG-019 | H-GCN-G-011 | GCN | HVC | supported | V-XG-008 | 受注残の厚さは粗利率上昇を説明しない。 |
| X-XG-030 | H-GCN-G-006 | GCN | PWR | not_applicable | V-XG-015 | 行政処分先行の経路では処分日が分岐しない。 |
| X-XG-036 | H-GCN-G-007 | GCN | EIC | refuted | V-XG-019 | 0.5%未満。 |
| X-XG-037 | H-GCN-G-007 | GCN | HVC | partially_supported | V-XG-019 | 高砂は帯内。不動産開発投資は無く比較対象は設備投資。 |

## 反例（4）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-GCN-G-008 | H-SHIMIZU-G-01 | SHIMIZU（FY2021）・TAISEI（FY2022–23） | SHIMIZU | returned | SHIMIZU-general-validation | 事前予測「建設利益±30%変動年に投資開発利益の変動は±10%以内」は、清水FY2021（建設−47%、投資開発+221%）と大成FY2022–23（建設−50%・−87%、開発+28%・+38%）で不成立。非建設利益は受動的に横ばいではなく、逆方向に動く（売却時期の裁量）。 |
| K-GCN-G-014 | H-SHIMIZU-G-03 | KAJIMA（FY2016–FY2025） | SHIMIZU | returned | SHIMIZU-general-validation | 鹿島は政策保有株式売却が小規模（FY2025 210億円）のまま配当性向を25.4%→46.5%へ引き上げた。同業では資産売却を原資としない還元拡大の経路も成立している。 |
| K-XG-001 | H-GCN-G-009 | 空調設備（高砂・三機）・電気通信工事（関電工・エクシオ）FY2020→FY2023（RUN-XG-02） | SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA | returned | SHIMIZU-general-validation,KAJIMA-general-validation,TAISEI-general-validation,OBAYASHI-general-validation,TAKENAKA-general-validation | 手持ち工事残高が売上の0.7〜1.6年分ある空調設備工事会社でも、建築工事費+14.1%（FY2020→FY2023）の局面で粗利率は低下せず（三機+0.5pt、高砂単体+4.1pt）、関電工も営業利益率+1.4pt。固定価格の手持ち工事の厚さだけでは採算急落は生じず、元請という契約上の位置（コスト上昇の最終負担者）と専門工事層の価格決定力が条件として必要。H-GCN-G-009の機構（残高の厚さ→トラフの深さ）を検定する際は、層の位置と残高の価格改定条項を統制すること。 |
| K-XG-007 | H-GCN-G-006 | 電力カルテル（中部電力・中部電力ミライズ、2023-03-30） | KAJIMA,TAISEI,OBAYASHI,SHIMIZU | returned | KAJIMA-general-validation,TAISEI-general-validation,OBAYASHI-general-validation,SHIMIZU-general-validation | 係争（取消訴訟）を選んだ中部電力・同ミライズも、命令は減免を受けなかった他社と同じ2023年3月30日に受けた。処分時期が事後対応で分岐するという機構は、処分が刑事確定を要件とする経路（建設業法の営業停止）に固有である。H-GCN-G-006の時間遅れの説明に、法的経路（刑事確定要件）を条件として加えること。 |
