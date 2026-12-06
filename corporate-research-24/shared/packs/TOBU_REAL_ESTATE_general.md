# 証拠パック｜TOBU_REAL_ESTATE｜general（正本台帳からの自動生成・引用は各レコードIDで行う）

## 法人同定

```json
{
 "status": "verified",
 "legal_name": "東武不動産株式会社",
 "legal_name_en": "TOBU REAL ESTATE CO., LTD.",
 "corporate_number": "5010601038334",
 "securities_code": null,
 "listed": false,
 "established": "2009-10-16",
 "headquarters": "東京都墨田区業平3-14-4 ノブカワビル2F",
 "boundaries": [
  {
   "period": "2016〜2018-01",
   "entity": "東武プロパティーズ㈱",
   "relation": "self",
   "scope_note": "東武鉄道の連結子会社（資本金100百万円、議決権100%）。独立財務諸表は未取得",
   "source_ids": [
    "S-TOBU_REAL_ESTATE-G-016",
    "S-TOBU_REAL_ESTATE-G-015"
   ]
  },
  {
   "period": "2018-02〜現在",
   "entity": "東武不動産㈱",
   "relation": "self",
   "scope_note": "同上。売上約82億円（会社公表）。連結/単体の独立財務は未取得",
   "source_ids": [
    "S-TOBU_REAL_ESTATE-G-012",
    "S-TOBU_REAL_ESTATE-G-001",
    "S-TOBU_REAL_ESTATE-G-005"
   ]
  },
  {
   "period": "全期間",
   "entity": "東武鉄道㈱ 不動産事業（賃貸・分譲・スカイツリータウン）",
   "relation": "parent",
   "scope_note": "親会社の不動産事業セグメントは東武不動産のほか東武鉄道本体・東武タウンソラマチ等を含み、東武不動産の代用にしてはならない。新築分譲（ソライエ）・大型商業施設は主に東武鉄道本体",
   "source_ids": [
    "S-TOBU_REAL_ESTATE-G-012",
    "S-TOBU_REAL_ESTATE-G-017"
   ]
  }
 ],
 "consolidation_notes": "親会社有報の不動産事業セグメント数値は東武鉄道連結の区分であり、東武不動産単体ではない。東武不動産単体に紐づく数値は会社採用ページ（約82億円、226名）と親会社有報の設備表・女性活躍指標・関係会社欄のみ。非上場のため株価は欠測で、親会社株価での代用はしない。法人番号は国税庁サイトで確認できず未確認。",
 "single_source_fields": [],
 "verification_issues": [],
 "source_ids": [
  "S-TOBU_REAL_ESTATE-G-001",
  "S-TOBU_REAL_ESTATE-G-012",
  "S-TOBU_REAL_ESTATE-G-015",
  "S-TOBU_REAL_ESTATE-G-016",
  "S-TOBU_REAL_ESTATE-G-005",
  "S-TOBU_REAL_ESTATE-G-011",
  "S-TOBU_REAL_ESTATE-G-017",
  "S-TOBU_REAL_ESTATE-G-020",
  "S-TOBU_REAL_ESTATE-E-001",
  "S-TOBU_REAL_ESTATE-E-003",
  "S-TOBU_REAL_ESTATE-E-018",
  "S-TOBU_REAL_ESTATE-E-020",
  "S-TOBU_REAL_ESTATE-E-023",
  "S-TOBU_REAL_ESTATE-E2-001",
  "S-TOBU_REAL_ESTATE-E2-004",
  "S-TOBU_REAL_ESTATE-E2-002",
  "S-TOBU_REAL_ESTATE-G2-007",
  "S-TOBU_REAL_ESTATE-G2-001"
 ]
}
```

## 資料（44）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-020 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 9001.T (Tobu Railway Co., Ltd.) | https://query1.finance.yahoo.com/v8/finance/chart/9001.T?range=max&interval=1mo&events=div,split |
| S-RED-G-027 | securities_report | 東武鉄道株式会社（EDINET E04094提出書類の自社掲載） | None | FY2018 (2018-04-01〜2019-03-31) | partial |  | 東武鉄道株式会社 第199期有価証券報告書 | https://www.tobu.co.jp/file.jsp?id=87530 |
| S-RED-G-028 | securities_report | 東武鉄道株式会社（EDINET E04094提出書類の自社掲載） | None | FY2019 (2019-04-01〜2020-03-31) | partial |  | 東武鉄道株式会社 第200期有価証券報告書 | https://www.tobu.co.jp/file.jsp?id=87534 |
| S-RED-G-029 | securities_report | 東武鉄道株式会社（EDINET E04094提出書類の自社掲載） | None | FY2021 (2021-04-01〜2022-03-31) | partial |  | 東武鉄道株式会社 第202期有価証券報告書 | https://www.tobu.co.jp/file.jsp?id=87542 |
| S-RED-G-030 | securities_report | 東武鉄道株式会社（EDINET E04094提出書類の自社掲載） | None | FY2022 (2022-04-01〜2023-03-31) | partial |  | 東武鉄道株式会社 第203期有価証券報告書 | https://www.tobu.co.jp/file.jsp?id=87546 |
| S-RED-G-031 | securities_report | 東武鉄道株式会社（EDINET E04094提出書類の自社掲載） | None | FY2023 (2023-04-01〜2024-03-31) | partial |  | 東武鉄道株式会社 第204期有価証券報告書 | https://www.tobu.co.jp/file.jsp?id=87550 |
| S-TOBU_REAL_ESTATE-G-001 | company_web | 東武不動産株式会社 | 2026-06-22 | 2026-06-22時点 | full |  | 東武不動産 会社概要（2026年6月22日現在） | https://www.tobu-re.co.jp/company/profile.php |
| S-TOBU_REAL_ESTATE-G-002 | corporate_history | 東武不動産株式会社 | None | 2016〜2026-04 | full |  | 東武不動産 チャレンジヒストリー | https://www.tobu-re.co.jp/company/history.php |
| S-TOBU_REAL_ESTATE-G-003 | company_web | 東武不動産株式会社 | None | 2026時点 | full |  | 東武不動産 経営理念 | https://www.tobu-re.co.jp/company/philosophy.php |
| S-TOBU_REAL_ESTATE-G-004 | company_web | 東武不動産株式会社 | None | 2026時点 | full |  | 東武不動産 業務案内 | https://www.tobu-re.co.jp/business/ |
| S-TOBU_REAL_ESTATE-G-005 | recruitment | 東武不動産株式会社 | 2026-06-01 | 2026-06-01時点／2025年度実績 | full |  | 東武不動産 数字で知る東武不動産（採用サイト） | https://www.tobu-re.co.jp/recruit/data/ |
| S-TOBU_REAL_ESTATE-G-006 | recruitment | 東武不動産株式会社 | None | 2025年度プログラム | full |  | 東武不動産 人材育成（採用サイト） | https://www.tobu-re.co.jp/recruit/nurturing.php |
| S-TOBU_REAL_ESTATE-G-007 | recruitment | 東武不動産株式会社 | None | 2024-2026 | full |  | 東武不動産 福利厚生（採用サイト） | https://www.tobu-re.co.jp/recruit/benefits.php |
| S-TOBU_REAL_ESTATE-G-008 | recruitment | 東武不動産株式会社 | None | 2026年度採用 | full |  | 東武不動産 新卒採用 募集要項 | https://www.tobu-re.co.jp/recruit/new-graduates/description.php |
| S-TOBU_REAL_ESTATE-G-009 | recruitment | 東武不動産株式会社 | None | 2026時点 | partial |  | 東武不動産 新卒 社員紹介一覧（採用サイト） | https://www.tobu-re.co.jp/recruit/new-graduates/voice/ |
| S-TOBU_REAL_ESTATE-G-010 | recruitment | 東武不動産株式会社 | None | 2026時点 | partial |  | 東武不動産 キャリア採用 募集要項 | https://www.tobu-re.co.jp/recruit/mid-career/description.php |
| S-TOBU_REAL_ESTATE-G-011 | company_web | 東武不動産株式会社 | None | 2026時点 | partial |  | 東武不動産 コーポレートサイト 会社情報トップ | https://www.tobu-re.co.jp/company/ |
| S-TOBU_REAL_ESTATE-G-012 | securities_report | 東武鉄道株式会社 | 2026-06-22 | FY2025 (2025-04-01〜2026-03-31) | partial |  | 東武鉄道株式会社 第206期有価証券報告書（EDINET E04094） | https://www.tobu.co.jp/file.jsp?id=87556 |
| S-TOBU_REAL_ESTATE-G-013 | securities_report | 東武鉄道株式会社 | None | FY2024 (2024-04-01〜2025-03-31) | partial |  | 東武鉄道株式会社 第205期有価証券報告書 | https://www.tobu.co.jp/file.jsp?id=87553 |
| S-TOBU_REAL_ESTATE-G-014 | securities_report | 東武鉄道株式会社 | None | FY2020 (2020-04-01〜2021-03-31)、前期FY2019比 | partial |  | 東武鉄道株式会社 第201期有価証券報告書 | https://www.tobu.co.jp/file.jsp?id=87538 |
| S-TOBU_REAL_ESTATE-G-015 | securities_report | 東武鉄道株式会社 | 2018-06 | FY2017 (2017-04-01〜2018-03-31) | partial |  | 東武鉄道株式会社 第198期有価証券報告書 | https://www.tobu.co.jp/file.jsp?id=87525 |
| S-TOBU_REAL_ESTATE-G-016 | securities_report | 東武鉄道株式会社 | 2017-06-23 | FY2016 (2016-04-01〜2017-03-31)、前期FY2015比 | partial |  | 東武鉄道株式会社 第197期有価証券報告書 | https://www.tobu.co.jp/file.jsp?id=87520 |
| S-TOBU_REAL_ESTATE-G-017 | integrated_report | 東武鉄道株式会社 | 2026 | FY2025・2024-2027中期経営計画 | partial |  | 東武グループ統合報告書2026 Section.2 価値創造戦略 | https://www.tobu.co.jp/pdf/ir/integrated_report/2026/section02.pdf |
| S-TOBU_REAL_ESTATE-G-018 | diet_record | 国立国会図書館 | None | 全期間 | partial |  | 国会会議録検索API『東武不動産』語検索（1件ヒット・無関係） | https://kokkai.ndl.go.jp/api/speech?any=%E6%9D%B1%E6%AD%A6%E4%B8%8D%E5%8B%95%E7%94%A3&maximumRecords=5&recordPacking=jso |
| S-TOBU_REAL_ESTATE-G-019 | company_web | 東武鉄道株式会社 | None | 第197期〜第207期の索引 | metadata_only |  | 東武鉄道 IR 有価証券報告書等一覧ページ | https://www.tobu.co.jp/ir/fr/ |
| S-TOBU_REAL_ESTATE-G-020 | government | 国税庁 | None | 現在 | not_retrieved |  | 国税庁法人番号公表サイト（東武不動産の番号検索） | https://www.houjin-bangou.nta.go.jp/ |
| S-TOBU_REAL_ESTATE-G2-001 | securities_report | 東武鉄道株式会社（EDINET提出） | 2026-06-22 | FY2025（第206期） | full |  | 東武鉄道 有価証券報告書 第206期（2025年4月1日〜2026年3月31日） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100Y8FK.pdf |
| S-TOBU_REAL_ESTATE-G2-002 | securities_report | 東武鉄道株式会社（EDINET提出） | 2016-06-29 | FY2015（第196期） | full |  | 東武鉄道 有価証券報告書 第196期（平成27年4月1日〜平成28年3月31日） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S1007ZTH.pdf |
| S-TOBU_REAL_ESTATE-G2-003 | government | 経済産業省 Gビズインフォ（官報決算公告の転載） | 2024-06-30 | FY2023（2024-03-31現在） | full |  | 東武不動産株式会社 第16期決算公告（2024年3月31日現在）貸借対照表の要旨 | https://info.gbiz.go.jp/hojin/financialstatement?kessanJohoId=61c9533b-d771-4d71-b103-5847ac2a9d46 |
| S-TOBU_REAL_ESTATE-G2-004 | government | 経済産業省 Gビズインフォ（官報決算公告の転載） | 2022-06-30 | FY2021（2022-03-31現在） | full |  | 東武不動産株式会社 第14期決算公告（2022年3月31日現在）貸借対照表の要旨 | https://info.gbiz.go.jp/hojin/financialstatement?kessanJohoId=95317542-113a-4957-982e-e780715f5839 |
| S-TOBU_REAL_ESTATE-G2-005 | statistics | catr.jp（官報決算公告の二次集約） | None | 2018-03〜2026-03決算 | full |  | 東武不動産株式会社の会社情報・決算公告（官報決算データベース） | https://catr.jp/companies/34fad/25563 |
| S-TOBU_REAL_ESTATE-G2-006 | statistics | catr.jp（官報決算公告の二次集約） | 2026-07-15 | FY2025（2026-03-31） | full |  | 東武不動産株式会社 第18期決算公告（2026年3月期） | https://catr.jp/companies/34fad/25563/settlements/3399e/475486 |
| S-TOBU_REAL_ESTATE-G2-007 | government | 国税庁 | 2026-12-06 | 現行 | full |  | 国税庁法人番号公表サイト 東武不動産株式会社の情報（法人番号5010601038334） | https://www.houjin-bangou.nta.go.jp/henkorireki-johoto.html?selHouzinNo=5010601038334 |
| S-TOBU_REAL_ESTATE-G2-008 | news | 週刊不動産経営（ビル経営研究所系） | 2018-01-29 | 2018 | full |  | 東武プロパティーズ「東武不動産」へ社名変更（週刊不動産経営） | https://www.biru-mall.com/attention/2018012901_07/ |
| S-TOBU_REAL_ESTATE-G2-009 | news | 日本経済新聞（プレスリリース配信） | 2018-06-13 | 2018 | partial |  | 東武不動産、住宅宿泊（民泊）事業を15日から開始（日本経済新聞掲載プレスリリース） | https://www.nikkei.com/article/DGXLRSP482424_T10C18A6000000/ |
| S-TOBU_REAL_ESTATE-G2-010 | news | 日経BP 日経不動産マーケット情報 | 2024-01-12 | 2024 | metadata_only |  | 墨田区でマンション2棟を取得、東武不動産（日経不動産マーケット情報） | https://nfm.nikkeibp.co.jp/atcl/news/21/00001/04515/ |
| S-TOBU_REAL_ESTATE-G2-011 | news | 東武不動産株式会社（掲載：テレビ東京） | 2026-08-05 | 2026 | full |  | 「ヴィスタコート幡ヶ谷」2026年7月15日竣工（東武不動産プレスリリース・テレ東プラス掲載） | https://www.tv-tokyo.co.jp/plus/external-pr/entry/201621.html |
| S-TOBU_REAL_ESTATE-G2-012 | news | 東武不動産株式会社（PR TIMES） | 2026-09-09 | 2026 | full |  | 東武不動産、豊島区に新築賃貸マンション「ヴィスタコート東長崎（仮称）」着工（PR TIMES） | https://prtimes.jp/main/html/rd/p/000000026.000129759.html |
| S-TOBU_REAL_ESTATE-G2-013 | news | 東武不動産株式会社（PR TIMES／Infoseek転載） | 2026-11-18 | 2026 | full |  | 東京都「官民連携アフォーダブル住宅供給促進ファンド」への出資について（PR TIMES転載） | https://news.infoseek.co.jp/article/prtimes_000000030_000129759/ |
| S-TOBU_REAL_ESTATE-G2-014 | recruitment | 東武不動産株式会社 | 2026-06-01 | 2026-06-01現在／2025年度実績 | full | S-TOBU_REAL_ESTATE-G-005 | 東武不動産 採用情報「数字で知る東武不動産」 | https://www.tobu-re.co.jp/recruit/data/ |
| S-TOBU_REAL_ESTATE-G2-015 | recruitment | 東武不動産株式会社 | None | 2026 | full |  | 東武不動産 採用情報「会社を知る」「募集要項（キャリア採用）」 | https://www.tobu-re.co.jp/recruit/profile.php |
| S-TOBU_REAL_ESTATE-G2-016 | government | 経済産業省 Gビズインフォ（厚労省職場情報総合サイト等を転載） | 2026-04-26 | 職場情報取得2026-04-26 | full |  | Gビズインフォ 東武不動産株式会社（基本情報・職場情報） | https://info.gbiz.go.jp/hojin/ichiran?hojinBango=5010601038334 |
| S-TOBU_REAL_ESTATE-G2-017 | diet_record | 国立国会図書館 | 2026-12-06 | 全期間 | partial |  | 国会会議録検索システム API 検索（東武不動産／東武プロパティーズ） | https://kokkai.ndl.go.jp/api/speech?any=%E6%9D%B1%E6%AD%A6%E4%B8%8D%E5%8B%95%E7%94%A3&maximumRecords=10&recordPacking=js |
| S-TOBU_REAL_ESTATE-GR-001 | news | PR TIMES（東武不動産株式会社の配信） | 2026-11-18 | 2024-02〜2026-11の配信16件 | partial |  | PR TIMES 東武不動産株式会社 企業別プレスリリースRSS（companyrdf, company_id=129759） | https://prtimes.jp/companyrdf.php?company_id=129759 |

## 査読記録の範囲と限界（44）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-TOBU_REAL_ESTATE-G-001 | S-TOBU_REAL_ESTATE-G-001 | full | 自社公表で独立性なし。従業員数・法人番号は載っていない。役員の経歴・出身部門は載っていない。 |
| R-TOBU_REAL_ESTATE-G-002 | S-TOBU_REAL_ESTATE-G-002 | full | 自社が選んだ『挑戦』のみで、撤退・失敗事例は記載なし（選択バイアス）。2016年以前の沿革はなし。 |
| R-TOBU_REAL_ESTATE-G-003 | S-TOBU_REAL_ESTATE-G-003 | full | 自社発信の理念。実績との照合は他資料で行う必要。 |
| R-TOBU_REAL_ESTATE-G-004 | S-TOBU_REAL_ESTATE-G-004 | full | 事業別の売上・利益は載っていない。 |
| R-TOBU_REAL_ESTATE-G-005 | S-TOBU_REAL_ESTATE-G-005 | full | 採用向け広報で肯定的選別の可能性。連結/単体・離職率・勤続年数・平均年収は載っていない。 |
| R-TOBU_REAL_ESTATE-G-006 | S-TOBU_REAL_ESTATE-G-006 | full | 制度の存在のみで運用実績（受講率・効果）は不明。 |
| R-TOBU_REAL_ESTATE-G-007 | S-TOBU_REAL_ESTATE-G-007 | partial | 経験者の声部分の氏名等は記録していない。 |
| R-TOBU_REAL_ESTATE-G-008 | S-TOBU_REAL_ESTATE-G-008 | full | 配属実績・離職の情報なし。 |
| R-TOBU_REAL_ESTATE-G-009 | S-TOBU_REAL_ESTATE-G-009 | excerpt | 個別記事本文は未読。入社年次・職種の記載はなかった。 |
| R-TOBU_REAL_ESTATE-G-010 | S-TOBU_REAL_ESTATE-G-010 | excerpt | 給与・評価制度の記載なし。要約経由のため原文確認は限定的。 |
| R-TOBU_REAL_ESTATE-G-011 | S-TOBU_REAL_ESTATE-G-011 | excerpt | 要約経由。旧東武不動産の法人実体・時期は同ページでは不明。 |
| R-TOBU_REAL_ESTATE-G-012 | S-TOBU_REAL_ESTATE-G-012 | partial | 約140ページ超のうち上記範囲のみ。沿革・役員・大株主・リスク等は未精読。親会社連結の資料であり東武不動産単体財務は含まない。 |
| R-TOBU_REAL_ESTATE-G-013 | S-TOBU_REAL_ESTATE-G-013 | partial | 他節は未読。 |
| R-TOBU_REAL_ESTATE-G-014 | S-TOBU_REAL_ESTATE-G-014 | partial | 他節は未読。 |
| R-TOBU_REAL_ESTATE-G-015 | S-TOBU_REAL_ESTATE-G-015 | partial | 他節は未読。 |
| R-TOBU_REAL_ESTATE-G-016 | S-TOBU_REAL_ESTATE-G-016 | partial | 他節は未読。 |
| R-TOBU_REAL_ESTATE-G-017 | S-TOBU_REAL_ESTATE-G-017 | partial | PDFレイアウト抽出で図表の数値対応が曖昧。図表の数値は有報側で確認したもののみ使用。 |
| R-TOBU_REAL_ESTATE-G-018 | S-TOBU_REAL_ESTATE-G-018 | metadata | 語検索のみ。旧称（東武プロパティーズ等）での検索は未実施。 |
| R-TOBU_REAL_ESTATE-G-019 | S-TOBU_REAL_ESTATE-G-019 | metadata |  |
| R-TOBU_REAL_ESTATE-G-020 | S-TOBU_REAL_ESTATE-G-020 | metadata | アクセス制限は回避していない。 |
| R-TOBU_REAL_ESTATE-G2-001 | S-TOBU_REAL_ESTATE-G2-001 | partial | 【沿革】【事業等のリスク】【役員の状況】は東武不動産に固有の記述がなく精読していない（沿革に東武不動産の記載はない）。pdftotext抽出の頁番号は近似。親会社資料であり単体財務は含まない。 |
| R-TOBU_REAL_ESTATE-G2-002 | S-TOBU_REAL_ESTATE-G2-002 | partial | 【沿革】【役員の状況】【事業等のリスク】は東武プロパティーズ固有の記述がないため精読せず。FY2015は商号変更前で、東武不動産ではなく東武プロパティーズの数値。第196期より前は未取得。 |
| R-TOBU_REAL_ESTATE-G2-003 | S-TOBU_REAL_ESTATE-G2-003 | full | 売上高・損益計算書は公告に含まれない。官報原本は未参照（Gビズ転載）。 |
| R-TOBU_REAL_ESTATE-G2-004 | S-TOBU_REAL_ESTATE-G2-004 | full | 売上高なし。官報原本は未参照。 |
| R-TOBU_REAL_ESTATE-G2-005 | S-TOBU_REAL_ESTATE-G2-005 | partial | 官報転載の二次集約で売上高は『-』。数値の使用は2025・2026年度（原本の官報未取得）に限り二次扱い。 |
| R-TOBU_REAL_ESTATE-G2-006 | S-TOBU_REAL_ESTATE-G2-006 | partial | 二次集約。官報原本未参照。 |
| R-TOBU_REAL_ESTATE-G2-007 | S-TOBU_REAL_ESTATE-G2-007 | partial | 指定年月日は『平成27年10月5日』（一律指定日）で設立日の証拠ではない。 |
| R-TOBU_REAL_ESTATE-G2-008 | S-TOBU_REAL_ESTATE-G2-008 | excerpt | 同社の説明を転載した業界紙で独立検証ではない。 |
| R-TOBU_REAL_ESTATE-G2-009 | S-TOBU_REAL_ESTATE-G2-009 | excerpt | 配信プレスリリースで企業側発信。 |
| R-TOBU_REAL_ESTATE-G2-010 | S-TOBU_REAL_ESTATE-G2-010 | metadata | 有料会員限定で本文未読。取得額は不明。 |
| R-TOBU_REAL_ESTATE-G2-011 | S-TOBU_REAL_ESTATE-G2-011 | full | 企業の自己発信。売却額・利益は非開示。 |
| R-TOBU_REAL_ESTATE-G2-012 | S-TOBU_REAL_ESTATE-G2-012 | full | 企業自己発信。 |
| R-TOBU_REAL_ESTATE-G2-013 | S-TOBU_REAL_ESTATE-G2-013 | full | 出資額は非開示。 |
| R-TOBU_REAL_ESTATE-G2-014 | S-TOBU_REAL_ESTATE-G2-014 | full | 自社の採用広報で算定方法・対象範囲（嘱託・出向者含むか）不明。 |
| R-TOBU_REAL_ESTATE-G2-015 | S-TOBU_REAL_ESTATE-G2-015 | full | 社員の声・福利厚生ページは未精読。 |
| R-TOBU_REAL_ESTATE-G2-016 | S-TOBU_REAL_ESTATE-G2-016 | partial | 男女合計146で従業員数144と不一致（原データの定義不明）。 |
| R-TOBU_REAL_ESTATE-G2-017 | S-TOBU_REAL_ESTATE-G2-017 | metadata | CiNii（東武不動産）も0件。国会に当社への直接言及なし。 |
| R-RED-G-027 | S-RED-G-027 | partial | pdftotext -layoutの表は列ずれがあり、合計行・前年組替値と照合できた数値のみ使用。本文の他章は精読していない。 |
| R-RED-G-028 | S-RED-G-028 | partial | pdftotext -layoutの表は列ずれがあり、合計行・前年組替値と照合できた数値のみ使用。本文の他章は精読していない。 |
| R-RED-G-029 | S-RED-G-029 | partial | pdftotext -layoutの表は列ずれがあり、合計行・前年組替値と照合できた数値のみ使用。本文の他章は精読していない。 |
| R-RED-G-030 | S-RED-G-030 | partial | pdftotext -layoutの表は列ずれがあり、合計行・前年組替値と照合できた数値のみ使用。本文の他章は精読していない。 |
| R-RED-G-031 | S-RED-G-031 | partial | pdftotext -layoutの表は列ずれがあり、合計行・前年組替値と照合できた数値のみ使用。本文の他章は精読していない。 |
| R-TOBU_REAL_ESTATE-GR-001 | S-TOBU_REAL_ESTATE-GR-001 | partial | 企業自身の発信で、撤退を告知しない選択バイアスがある。RSSは配信の一部（16/約30件）で、本文は大半未読。表題からの判断に限る。 |
| R-TOBU_REAL_ESTATE-GR-002 | S-TOBU_REAL_ESTATE-G2-005 | partial | 官報の二次集約で官報原本は未参照。売上高は『-』で欠測。被保険者数は基準日を示さない。代表者名で結びついた他社一覧は同姓同名の別法人を含み使用しない。 |

## 主張（82）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-TOBU_REAL_ESTATE-G-001 | fact | 2026-06-22時点 | history,governance | 商号は東武不動産株式会社、資本金1億円、設立2009年10月16日、本社は東京都墨田区業平3-14-4である。 | S-TOBU_REAL_ESTATE-G-001@会社概要(support) | 法人番号は同ページになく未確認。設立日は現法人のもので、前身との連続性は別途確認が必要。 |
| C-TOBU_REAL_ESTATE-G-002 | fact | 2026 | market,governance | 東武鉄道が100%を保有する完全子会社であり非上場である（株主は東武鉄道㈱100%）。 | S-TOBU_REAL_ESTATE-G-001@株主欄(support); S-TOBU_REAL_ESTATE-G-012@【関係会社の状況】連結子会社 東武不動産㈱ 議決権所有割合100.0%(support) | 2026年6月時点。過去の株主構成の推移は未確認。 |
| C-TOBU_REAL_ESTATE-G-003 | fact | 2018-02-01 | history | 東武プロパティーズ㈱は2018年2月1日付で商号を東武不動産㈱に変更した。 | S-TOBU_REAL_ESTATE-G-015@【関係会社の状況】注記(3)・【連結の範囲の変更】(support); S-TOBU_REAL_ESTATE-G-002@2018年2月の商号記述(support) | 商号変更の登記上の詳細・法人番号は未確認。 |
| C-TOBU_REAL_ESTATE-G-004 | fact | 〜2018 | history | 同社サイトは、旧東武不動産の不動産事業と東武グループ内の不動産事業を引き継いで『東武プロパティーズ』として発足したと説明している。 | S-TOBU_REAL_ESTATE-G-011@沿革記述(support) | 『旧東武不動産』の実体・時期・組織再編形態は未確認。2009年設立日との関係も未確認。 |
| C-TOBU_REAL_ESTATE-G-005 | fact | 2002-02-01 | history | 2002年2月1日、東武アネックス・東武プロパティーズ・東武エステートは東武鉄道との合併により消滅した旨が親会社の土地再評価注記にある（2009年設立の現法人とは別個の同名先行法人の可能性があり、連続性は未確認）。 | S-TOBU_REAL_ESTATE-G-016@【土地の再評価】注記(ⅰ)(support) | 同名法人であるが設立日（2009年）と整合せず、前身か同名の別法人かは確定できない。境界判断を保留。 |
| C-TOBU_REAL_ESTATE-G-006 | fact | FY2025 | governance,business | 東武鉄道の有価証券報告書上、東武不動産は連結子会社（資本金100百万円、議決権100%、事業内容『不動産賃貸業』、役員の兼任あり・資金援助なし・設備の賃貸借あり）として記載される。 | S-TOBU_REAL_ESTATE-G-012@【関係会社の状況】(1)連結子会社(support) | 『不動産賃貸業』の分類は親会社のセグメント表記上のもので、実際の事業範囲（管理・仲介・駐車場等）より狭い。 |
| C-TOBU_REAL_ESTATE-G-007 | fact | FY2025 | business,history | 親会社の不動産事業セグメントは東武鉄道自身（賃貸業・分譲業・スカイツリータウン業）、東武不動産、東武タウンソラマチ等で構成され、新築分譲マンション（ソライエ）や賃貸の大型施設は主として東武鉄道本体の事業である。 | S-TOBU_REAL_ESTATE-G-012@【事業の内容】(3)不動産事業・【経営成績】(support); S-TOBU_REAL_ESTATE-G-017@事業概況 不動産事業(support) | セグメント数値を東武不動産単体の代用にできない。 |
| C-TOBU_REAL_ESTATE-G-008 | fact | FY2025 | finance,business | FY2025の不動産事業セグメント（親会社連結）は営業収益59,075百万円（前期比1.4%減）、営業利益15,892百万円（同7.8%増）である。 | S-TOBU_REAL_ESTATE-G-012@【経営成績】不動産事業・【セグメント情報】(support) | 東武不動産単体ではない。 |
| C-TOBU_REAL_ESTATE-G-009 | fact | FY2025 | finance,business | 東武不動産の2025年度売上は約82億円と同社採用ページに記載されている（連結/単体・会計基準の別は未記載）。 | S-TOBU_REAL_ESTATE-G-005@売上(support) | 監査済みか否か不明。約82億円は親会社の不動産セグメント営業収益（59,075百万円）の約14%に相当するが、セグメント収益は内部取引を含む等の定義差がある。 |
| C-TOBU_REAL_ESTATE-G-010 | inference | FY2025 | finance | 東武不動産の売上約82億円は親会社不動産セグメント営業収益59,075百万円の約14%であり、同社単体はセグメントの一部にとどまる（定義差を含む概算）。 | S-TOBU_REAL_ESTATE-G-005@売上(support); S-TOBU_REAL_ESTATE-G-012@【セグメント情報】不動産事業 営業収益計(support) | 売上の定義（営業収益か売上高か、内部取引含むか）が異なる可能性。 |
| C-TOBU_REAL_ESTATE-G-011 | fact | 2026-06-01 | employment,young,mid,senior | 東武不動産の社員数は226名、正社員の平均年齢38.5歳、男女比は男6:女4（2026年6月1日現在）。 | S-TOBU_REAL_ESTATE-G-005@社員数・平均年齢・男女比(support) | 社員数が正社員のみか否か未記載。平均勤続年数・離職率は未確認。 |
| C-TOBU_REAL_ESTATE-G-012 | fact | FY2016〜FY2025 | employment | 親会社の不動産事業セグメントの従業員は329人[臨時189人]（2026年3月末）、FY2020末324人、FY2016末282人であり、東武不動産の社員226名は同セグメントの内数に含まれると推定される。 | S-TOBU_REAL_ESTATE-G-012@【従業員の状況】(support); S-TOBU_REAL_ESTATE-G-014@【従業員の状況】(support); S-TOBU_REAL_ESTATE-G-016@【従業員の状況】(support) | セグメント従業員には東武鉄道本体・東武タウンソラマチ等を含み、東武不動産の内訳は有報になし。 |
| C-TOBU_REAL_ESTATE-G-013 | fact | 2026 | business | 同社は6事業（リイカス、街づくり、デベロップメント、プロパティマネジメント、パーキング、不動産流通）を業務案内に掲げ、住宅販売代理、売買仲介、M&Aコンサル、再生・バリューアップ、宿泊事業も営むとする。 | S-TOBU_REAL_ESTATE-G-004@業務案内(support) | 事業別売上比率は非開示。 |
| C-TOBU_REAL_ESTATE-G-014 | fact | 2016〜2020 | history,business | 2016年に不動産バリューアップ事業（築古賃貸物件の買取・改修）を開始し、2018年6月に民泊（現小規模宿泊）事業『T-home』を開始、2020年に旅館業法改正を受けて小規模宿泊事業として再スタートした。 | S-TOBU_REAL_ESTATE-G-002@2016年・2018年6月(support) | 自社沿革で事業規模は未記載。2016年以前の沿革は未確認。 |
| C-TOBU_REAL_ESTATE-G-015 | fact | 2020〜2022 | history,business,finance | 2020年4月に開発事業へ本格参入し、第一号案件『江東区猿江1丁目計画（ミュプレ住吉）』を2022年に完成させ外部投資家へ売却した。 | S-TOBU_REAL_ESTATE-G-002@2020年4月(support) | 売却価格・利益は非開示。 |
| C-TOBU_REAL_ESTATE-G-016 | fact | 2021〜2024 | history,business | 2021年に東武沿線の大規模住宅団地の空き家等を買取り再生するリイカス事業を開始し、2024年10月には団地再生の一環として平屋建売『PCF』（千葉県野田市、埼玉県春日部市）を開始した。 | S-TOBU_REAL_ESTATE-G-002@2021年・2024年(support) | 件数・収益は非開示。 |
| C-TOBU_REAL_ESTATE-G-017 | fact | 2022〜2024 | history,business | 2022年10月に街づくり推進部（現エリアマネジメント部）を発足し、東武鉄道とともに沿線開発・東京スカイツリータウン周辺の街づくりを推進している。2023年4月にセットアップ・オフィス事業、2024年に『ことまちベース』完成。 | S-TOBU_REAL_ESTATE-G-002@2022年10月・2023年4月・2024年(support) | 成果指標は非開示。 |
| C-TOBU_REAL_ESTATE-G-018 | fact | 2026 | history,business | 2026年2月にT-home景（押上、29室・最大200名）を開業し、同年4月にバリューアップ事業と新規開発事業を統合して『開発事業部』を発足した。 | S-TOBU_REAL_ESTATE-G-002@2026年2月・2026年4月(support); S-TOBU_REAL_ESTATE-G-017@T-home景・開発事業部(support) | 統合の理由は非開示。 |
| C-TOBU_REAL_ESTATE-G-019 | fact | 2026 | culture | 経営理念は『美しい街を愛し 不動産・財産の最大効果を実現する』、ビジョンは『規模に関わらず企業価値が高く…安定、高収益の会社を目指す』、行動指針は創造挑戦・プロフェッショナル・お客様志向・礼節と規律の4つである。 | S-TOBU_REAL_ESTATE-G-003@全文(support) | 公式表明であり実行との一致は他資料で検証する。 |
| C-TOBU_REAL_ESTATE-G-020 | fact | FY2025-2026 | finance,business | 親会社の統合報告書は、東武不動産が短期投資回転型不動産事業を強化し、早期の資金回収と再投資により収益力と資産効率の向上を図るデベロップメント事業を推進（2026年7月完成の幡ヶ谷案件、中野坂上・東長崎等）と記す。 | S-TOBU_REAL_ESTATE-G-017@事業概況 東武不動産 開発事業部(support) | 案件の規模・利益・回収期間は非開示。 |
| C-TOBU_REAL_ESTATE-G-021 | fact | 2024-2027 | finance,business | 親会社の中期経営計画（2024〜2027年度）で不動産事業は『成長：押上・西新井など成長が期待できるエリアの開発（まちづくり）の早期推進』『基盤：不動産賃貸業による安定的なCF確保』と位置づけられている。 | S-TOBU_REAL_ESTATE-G-017@不動産事業 位置づけ図表(support) | 目標数値の対応関係は未確認。 |
| C-TOBU_REAL_ESTATE-G-022 | fact | FY2024-2025 | finance | 不動産事業セグメントの設備投資は FY2024 14,185百万円から FY2025 28,111百万円へ98.2%増加した（親会社連結、EQUiA越谷等の賃貸施設を含む）。 | S-TOBU_REAL_ESTATE-G-012@【設備投資等の概要】(support) | 東武不動産単体の投資は含まれるが内訳は非開示。 |
| C-TOBU_REAL_ESTATE-G-023 | fact | FY2017〜FY2025 | finance,business | 東武不動産の主要設備の帳簿価額（親会社有報の設備表）は土地が FY2017 1,539→FY2020 3,009→FY2024 5,047→FY2025 5,613百万円、建物が583→654→1,073→2,634百万円と増加した。 | S-TOBU_REAL_ESTATE-G-015@【設備の状況】東武不動産㈱(support); S-TOBU_REAL_ESTATE-G-014@【設備の状況】(support); S-TOBU_REAL_ESTATE-G-013@【設備の状況】(support); S-TOBU_REAL_ESTATE-G-012@【設備の状況】(support) | 主要設備のみで全資産ではない。各年の所在地記載（久喜市→中野区→墨田区）が異なり、同一資産の継続とは限らない。 |
| C-TOBU_REAL_ESTATE-G-024 | fact | FY2015〜FY2025 | finance,history | 親会社の不動産事業セグメント営業利益は FY2015 14,002、FY2016 14,394、FY2019 14,468、FY2020 13,702、FY2024 14,745、FY2025 15,892百万円と、COVID期（FY2020）でも約137〜159億円の範囲で推移した（同年レジャーは△18,484百万円）。 | S-TOBU_REAL_ESTATE-G-016@【セグメント情報】(support); S-TOBU_REAL_ESTATE-G-014@【セグメント情報】(support); S-TOBU_REAL_ESTATE-G-012@【セグメント情報】(support) | スカイツリータウン・賃貸の寄与が大きく東武不動産単体の安定性を示すものではない。FY2017〜FY2018、FY2021〜FY2023は未取得。 |
| C-TOBU_REAL_ESTATE-G-025 | interpretation | FY2020 | finance,history | 親会社の不動産セグメント利益が危機年度（COVID）でも大きく減らなかった事実は、収益基盤が賃貸などのストック型収益に偏ることと整合するが、東武不動産単体の収益構造（売上約82億円）についての証拠にはならない。 | S-TOBU_REAL_ESTATE-G-014@【セグメント情報】FY2020(support); S-TOBU_REAL_ESTATE-G-005@売上(support) | 推論。単体の損益データがなく検証できない。 |
| C-TOBU_REAL_ESTATE-G-026 | fact | FY2024-2025 | employment | 東武不動産の管理職に占める女性割合は FY2024 2.7%、FY2025 5.9%、男性育休取得率は両年とも100%、男女賃金差異（全労働者）は FY2024 88.5%・FY2025 78.1%と親会社有報に記載されている（列の意味は有報の法定指標表に従う）。 | S-TOBU_REAL_ESTATE-G-013@【女性活躍指標】東武不動産㈱(support); S-TOBU_REAL_ESTATE-G-012@【女性活躍指標】東武不動産㈱(support) | レイアウト抽出で列対応を確認。正規雇用の差異は58.8%、パート・有期81.8%（FY2025）。1年で賃金差異が拡大した要因は不明。 |
| C-TOBU_REAL_ESTATE-G-027 | fact | 2026 | employment,young | 同社は35歳未満の正社員に家賃50%まで月額4万円上限の賃貸住宅手当、40歳未満に奨学金返還支援（上限96万円）、独自の子育て特別休暇を設ける。 | S-TOBU_REAL_ESTATE-G-007@住宅手当・育児支援(support); S-TOBU_REAL_ESTATE-G-005@賃貸住宅手当・奨学金返還支援(support) | 受給者数・費用は非開示。 |
| C-TOBU_REAL_ESTATE-G-028 | fact | 2026 | young,employment,mid | 新卒は『基幹職（総合職）』として採用し、幹部候補として定期的なジョブローテーションを行い適性を判断して配属するとされ、職務は法人営業・個人営業・コンサル・新築販売・市場調査・賃貸管理・宿泊運営・駐車場運営・一般管理等で、初任給（2026年度実績）は大卒・院卒月給30万円。 | S-TOBU_REAL_ESTATE-G-008@募集要項(support) | ローテーション周期・実際の配属実績は非開示。 |
| C-TOBU_REAL_ESTATE-G-029 | fact | 2025年度 | young,mid,senior | 新入社員は4人体制のクワトロメンター制度、入社後3日間の各部署インターン研修、毎週金曜のフライデー研修を受け、東武不動産アカデミー（不動産取引実務・建築・証券化・法務等、先輩社員が教材を作成し講師）には毎年延べ150名超が受講する。 | S-TOBU_REAL_ESTATE-G-006@新入社員研修・東武不動産アカデミー(support) | 受講実績の独立確認なし。 |
| C-TOBU_REAL_ESTATE-G-030 | fact | 2026-06-01 | senior,technology,employment | 資格取得者は延べ176名で、宅地建物取引士116名、賃貸不動産経営管理士29名、不動産コンサルティングマスター15名、不動産証券化協会認定マスター6名、再開発プランナー5名、一級建築士4名、不動産鑑定士1名であり、宅建士保有は正社員の75%超とされる。 | S-TOBU_REAL_ESTATE-G-005@資格保有者数(support); S-TOBU_REAL_ESTATE-G-006@宅建士資格取得支援(support) | 延べ数で重複を含む。一級建築士は4名にとどまる。 |
| C-TOBU_REAL_ESTATE-G-031 | fact | 2025年度 | employment,culture | 年間休日は123日（2026年度）、有給平均取得日数約13日、月平均所定外労働約15時間、育児休業取得率は男女とも100%（2025年度）とされる。 | S-TOBU_REAL_ESTATE-G-005@各指標(support) | 採用広報向けの数字で分布・部署差は不明。 |
| C-TOBU_REAL_ESTATE-G-032 | fact | 2026 | mid,employment | キャリア採用は基幹職を随時募集し、宅地建物取引士・一級建築士等の資格を求める。職務は新卒と同様の営業・コンサル・管理・宿泊運営・駐車場運営等で、給与は年齢・経験により定めるとされる。 | S-TOBU_REAL_ESTATE-G-010@募集要項(support) | 評価制度・年収水準は未確認。 |
| C-TOBU_REAL_ESTATE-G-033 | fact | 2026 | young,mid | 新卒向け社員紹介は5名で、所属は都市事業本部ソリューション事業部、管理部人事グループ、開発事業本部企画運営部、パーキング事業本部営業企画部、開発事業本部法人営業部であり、うち1件に部署間異動の言及がある（個人名・入社年次は記録しない）。 | S-TOBU_REAL_ESTATE-G-009@一覧(support) | 本文未読のため業務内容の詳細は未確認。 |
| C-TOBU_REAL_ESTATE-G-034 | fact | 2026-06-22 | governance,leaders | 取締役は代表取締役会長（平野通郎）、代表取締役社長（田中浩）、取締役（鎌田康一、太田道春、阿部充）、非常勤取締役（高村晃、東武鉄道）で、常勤監査役は吉野誠一、執行役員制度があり都市事業本部・開発事業本部・パーキング事業本部・管理部の長を専務・常務執行役員が務める（2026年6月22日現在）。 | S-TOBU_REAL_ESTATE-G-001@取締役・監査役・執行役員(support) | 各人の経歴・出身会社（親会社出身か）は同ページになく未確認。公的役員のため氏名を記録。 |
| C-TOBU_REAL_ESTATE-G-035 | fact | 2026 | governance | 親会社の非常勤取締役が東武不動産の取締役に就いており（役員の兼任：有）、東武鉄道からの資金援助はなく設備の賃貸借関係がある。 | S-TOBU_REAL_ESTATE-G-001@非常勤取締役(support); S-TOBU_REAL_ESTATE-G-012@【関係会社の状況】関係内容(support) | 兼任役員の数・出向者数は未確認。 |
| C-TOBU_REAL_ESTATE-G-036 | fact | 2026 | governance | 組織は都市事業本部、開発事業本部（企画運営部・街づくり推進部・エリアマネジメント部・法人営業部）、パーキング事業本部（営業企画部・SC事業部）、管理部に区分され、取締役の多くが事業本部長を兼ねる。 | S-TOBU_REAL_ESTATE-G-001@執行役員担当(support); S-TOBU_REAL_ESTATE-G-009@所属部署(support) | 組織図の全体は未確認。部署名は2022年・2026年に改編されている。 |
| C-TOBU_REAL_ESTATE-G-037 | fact | 2026-06-22 | external,technology | 同社は宅地建物取引業、賃貸住宅管理業、特定・一般建設業、第二種金融商品取引業、一級建築士事務所、警備業の許認可・登録を有する。 | S-TOBU_REAL_ESTATE-G-001@免許・登録欄(support) | 許認可の更新履歴・行政処分は未確認（取得経路が不足）。 |
| C-TOBU_REAL_ESTATE-G-038 | fact | 2026 | market | 東武不動産は非上場（東武鉄道100%出資）のため株価・株主構成の時系列は構造的に欠測であり、親会社（東武鉄道）の株価で代用してはならない。 | S-TOBU_REAL_ESTATE-G-001@株主欄(support); S-TOBU_REAL_ESTATE-G-012@【関係会社の状況】(support) | 親会社の株価は別主体の評価であり当社の代理指標ではない。決算公告は未取得。 |
| C-TOBU_REAL_ESTATE-G-039 | fact | 全期間 | supplement,external | 国会会議録検索で『東武不動産』を語検索した結果、関連する発言は確認できなかった（1件は1980年の無関係な発言）。 | S-TOBU_REAL_ESTATE-G-018@検索結果1件(support) | 旧称での検索・他の公的記録（官報・処分・裁判）は未実施。 |
| C-TOBU_REAL_ESTATE-G-040 | interpretation | 2018〜2026 | business,culture | 街づくり・宿泊・パーキングの施策が本社近傍の押上・業平（東京スカイツリータウン周辺）に集中しており（T-home『押上・業平エリア内7施設』、ことまちベース、ことまちカレッジ、ベーグルファクトリー誘致）、本社所在地と事業地盤が地理的に重なる。 | S-TOBU_REAL_ESTATE-G-002@T-home・ことまち(support); S-TOBU_REAL_ESTATE-G-017@T-home 7施設(support); S-TOBU_REAL_ESTATE-G-001@本社所在地(support) | 各施策の事業規模は非開示で重みは判断できない。 |
| C-TOBU_REAL_ESTATE-G-041 | interpretation | 2016〜2026 | history,culture | 同社の沿革は、バリューアップ（2016）→宿泊（2018）→開発本格参入（2020）→リイカス（2021）→街づくり（2022）→オフィス（2023）→PCF（2024）→開発事業部統合（2026）と、新規事業を1〜2年周期で追加したのち2026年に統合再編する形をとる。 | S-TOBU_REAL_ESTATE-G-002@年表全体(support) | 撤退・縮小事例が公表されないため、選択バイアスにより『失敗なき拡張』に見える可能性。 |
| C-TOBU_REAL_ESTATE-G-042 | interpretation | 2016〜2026 | culture,history | 公式の行動指針『失敗を恐れず挑戦』と、年表に見る新規事業の高頻度立上げは整合するが、失敗事例や撤退の記録は公開資料にはなく、行動と発言の一致度を失敗側から検証する資料がない。 | S-TOBU_REAL_ESTATE-G-003@行動指針 創造挑戦(support); S-TOBU_REAL_ESTATE-G-002@年表(support) | 推論。 |
| C-TOBU_REAL_ESTATE-G-043 | interpretation | 2026 | young,mid,senior,technology | 総合職一括採用・ジョブローテーション・社内アカデミー（ベテラン講師）・宅建士取得支援（75%超）の組み合わせは、少人数（226名）で6事業を運営するための汎用人材育成と知識継承を社内で行う設計と整合し、一級建築士が4名であることから専門技術人材は限られている。 | S-TOBU_REAL_ESTATE-G-008@ローテーション(support); S-TOBU_REAL_ESTATE-G-006@アカデミー(support); S-TOBU_REAL_ESTATE-G-005@資格(support) | 推論。配属の実態・外部委託の範囲は未確認。 |
| C-TOBU_REAL_ESTATE-G-044 | fact | 2026 | technology | 同社の技術系の公開情報は、一級建築士事務所登録、建設業許可、一級建築士4名、アカデミーでの建築・AI活用講座、バリューアップ時の共用ネット・宅配ロッカー・シェアカー導入程度で、研究開発・特許・共同研究は確認できない（外部のリバネスとの『ことまちカレッジ』は街づくり教育）。 | S-TOBU_REAL_ESTATE-G-001@登録欄(support); S-TOBU_REAL_ESTATE-G-002@バリューアップ・ことまちカレッジ(support); S-TOBU_REAL_ESTATE-G-006@アカデミー2025年度プログラム(support) | 特許・論文の検索は未実施のため『なし』とは断定できない。 |
| C-TOBU_REAL_ESTATE-G-045 | interpretation | FY2025 | business,external | 親会社の統合報告書が2025年度に分譲業・賃貸業の成果として挙げるのは主に東武鉄道本体（EQUiA越谷、草加ヴァリエ、ソライエ）であり、東武不動産は短期投資回転型開発とT-homeのみが個別に言及される。親会社資料から東武不動産の貢献を読み取れる範囲は限られる。 | S-TOBU_REAL_ESTATE-G-017@2025年度の取組みと成果(support) | 推論。 |
| C-TOBU_REAL_ESTATE-G2-001 | fact | 現行 | history | 東武不動産株式会社の法人番号は5010601038334で、本店は墨田区業平3-14-4であり、2018年2月1日に東武プロパティーズ株式会社から商号変更した履歴が国税庁公表サイトにある。 | S-TOBU_REAL_ESTATE-G2-007@法人情報・変更履歴(support); S-TOBU_REAL_ESTATE-G2-005@商号変更履歴(support) | 法人番号指定日（2015-10-05）は一律指定で設立日ではない。 |
| C-TOBU_REAL_ESTATE-G2-002 | fact | 2009-10〜2018-02 | history | 東武不動産（旧東武プロパティーズ）は、2009年10月に東武グループ内の不動産事業の統合・集約により東武プロパティーズとして発足したと、2018年の業界紙が報じている。 | S-TOBU_REAL_ESTATE-G2-008@本文(support) | 設立日の登記原本は未確認。 |
| C-TOBU_REAL_ESTATE-G2-003 | fact | FY2015 | history,business | FY2015（第196期）の東武鉄道有報では、東武プロパティーズ㈱が資本金100百万円・議決権100%・不動産賃貸業の連結子会社として記載され、事業用資産は久喜市の土地790百万円・建物248百万円であった。 | S-TOBU_REAL_ESTATE-G2-002@関係会社の状況／設備の状況(4)(support) | 連結子会社としての記述であり単体の業容は読めない。 |
| C-TOBU_REAL_ESTATE-G2-004 | fact | FY2025 | business,finance | FY2025（第206期）の東武鉄道有報では東武不動産㈱が資本金100百万円・議決権100.0%の連結子会社（不動産賃貸業）で、土地5,613百万円・建物2,634百万円（土地面積9,193㎡）を保有する。 | S-TOBU_REAL_ESTATE-G2-001@関係会社の状況／設備の状況(4)(support) | 連結子会社の設備のみで、全資産ではない。 |
| C-TOBU_REAL_ESTATE-G2-005 | inference | FY2015〜FY2025 | finance,business | 東武不動産の事業用土地・建物の帳簿価額は、FY2015（旧東武プロパティーズ）の790・248百万円からFY2025の5,613・2,634百万円へ、土地約7.1倍・建物約10.6倍に増えた。 | S-TOBU_REAL_ESTATE-G2-002@設備の状況(4)(support); S-TOBU_REAL_ESTATE-G2-001@設備の状況(4)(support) | 掲載範囲・基準（連結子会社の主要設備）が両期で同一とは限らない。土地面積の比較不能（FY2015は6,603㎡、FY2025は9,193㎡だが、賃借面積の表記が異なる）。 |
| C-TOBU_REAL_ESTATE-G2-006 | fact | FY2015, FY2025 | history,governance | 東武鉄道の2025年度・2015年度有報の事業の内容では、不動産事業の構成会社に東武不動産（旧東武プロパティーズ）が含まれる一方、東武鉄道の沿革欄に東武不動産に関する記述はない。 | S-TOBU_REAL_ESTATE-G2-001@事業の内容・沿革(support); S-TOBU_REAL_ESTATE-G2-002@事業の内容・沿革(support) | 『記載なし』は不在証明ではない。 |
| C-TOBU_REAL_ESTATE-G2-007 | fact | 2002 | history | 東武鉄道の有報は、2002年2月1日に東武アネックス・東武プロパティーズ・東武エステートが東武鉄道と合併し消滅したと注記しており、現在の東武不動産の前身にあたる同名の旧東武プロパティーズが2002年に消滅していることを示す。 | S-TOBU_REAL_ESTATE-G2-001@土地再評価注記(support); S-TOBU_REAL_ESTATE-G2-002@土地再評価注記(support) | 旧法人と2009年設立の法人との連続性を直接示すものではない。 |
| C-TOBU_REAL_ESTATE-G2-008 | fact | FY2015,FY2025 | finance,business | 東武鉄道の不動産事業セグメントの営業収益はFY2015が54,505百万円（営業利益14,002百万円）、FY2025が59,075百万円（営業利益15,892百万円）で、従業員は258人から329人へ増えた。 | S-TOBU_REAL_ESTATE-G2-002@経営成績／従業員の状況(support); S-TOBU_REAL_ESTATE-G2-001@経営成績／従業員の状況(support) | 親会社の本体事業（スカイツリータウン等）を含み東武不動産の代用にならない。 |
| C-TOBU_REAL_ESTATE-G2-009 | inference | FY2025 | finance,business | 東武不動産の2025年度自社公表売上約82億円は、親会社不動産事業セグメントの営業収益59,075百万円の約14%に当たる。 | S-TOBU_REAL_ESTATE-G2-014@数字で知る(support); S-TOBU_REAL_ESTATE-G2-001@経営成績（不動産事業）(support) | 自社公表売上の定義未確認で決算公告に売上がない。セグメントは連結内部取引消去前後が異なる可能性。 |
| C-TOBU_REAL_ESTATE-G2-010 | fact | FY2021,FY2023 | finance | 東武不動産の単体決算公告（官報）では、2022年3月期の総資産は13,723百万円・純利益347百万円、2024年3月期は総資産15,390百万円・純利益552百万円で、資本金は100百万円である。 | S-TOBU_REAL_ESTATE-G2-004@貸借対照表の要旨(support); S-TOBU_REAL_ESTATE-G2-003@貸借対照表の要旨(support) | 売上高・営業損益・配当は公告にない。 |
| C-TOBU_REAL_ESTATE-G2-011 | fact | FY2017〜FY2025 | finance | 東武不動産の純利益は2018年3月期277百万円から2026年3月期540百万円へ推移し、総資産は同期間に7,547百万円から22,524百万円へ増えた（2026年3月期は前期比+38.0%）。 | S-TOBU_REAL_ESTATE-G2-005@官報決算一覧(support); S-TOBU_REAL_ESTATE-G2-006@第18期決算公告(support) | 二次集約で官報原本を未確認。売上高は欠測。 |
| C-TOBU_REAL_ESTATE-G2-012 | inference | FY2025 | finance | 東武不動産の2026年3月期の総資産は前期比約38%増の225億円となり、純利益は5.9%減の540百万円で、資産が増える一方で利益は伸びていない。 | S-TOBU_REAL_ESTATE-G2-006@第18期決算公告(support) | 増加要因（開発用地・借入等）の内訳は貸借対照表要旨に無く不明。 |
| C-TOBU_REAL_ESTATE-G2-013 | fact | 2022〜2027 | business,history | 東武不動産の自社説明では新規開発事業は第一弾（江東区猿江57戸、2022年11月竣工と同時に売却）、第二弾（渋谷区幡ヶ谷26戸、2026年7月竣工、運用開始）、第三弾（豊島区東長崎12戸、2026年9月着工）の3案件である。 | S-TOBU_REAL_ESTATE-G2-011@本文(support); S-TOBU_REAL_ESTATE-G2-012@本文(support) | 自社発信で、売却額・利益・事業規模は非開示。 |
| C-TOBU_REAL_ESTATE-G2-014 | inference | 2020〜2026 | business,history | 東武不動産が公表する新規開発事業は2026年9月時点で賃貸マンション3案件・計95戸にとどまり、スナップショットの『2020年開発参入・開発事業の本格化』は案件規模からは限定的な実績にしか裏付けられない。 | S-TOBU_REAL_ESTATE-G2-011@本文(contradict); S-TOBU_REAL_ESTATE-G2-012@本文(context) | 案件は公表分のみで未公表案件・買取再販（リイカス）は含まない。 |
| C-TOBU_REAL_ESTATE-G2-015 | fact | 2018-06 | history,business | 東武不動産は2018年6月15日に墨田区所有物件で住宅宿泊（民泊）事業を開始した。 | S-TOBU_REAL_ESTATE-G2-009@プレスリリース(support) | 運営実績・撤退有無は未確認。 |
| C-TOBU_REAL_ESTATE-G2-016 | fact | 2024-01 | business,external | 東武不動産は2024年1月に墨田区内の賃貸マンション2棟を取得したと日経BPが報じた。 | S-TOBU_REAL_ESTATE-G2-010@見出し・リード(support) | 取得額・物件詳細は有料で未確認。 |
| C-TOBU_REAL_ESTATE-G2-017 | fact | 2026-11 | business,external | 東武不動産は2026年11月、東京都の官民連携アフォーダブル住宅供給促進ファンドの有限責任組合に出資した。 | S-TOBU_REAL_ESTATE-G2-013@本文(support) | 出資額非開示。 |
| C-TOBU_REAL_ESTATE-G2-018 | fact | 2026 | employment,mid | 東武不動産の2026年6月1日現在の社員数は自社採用ページで226名とされる一方、Gビズインフォ（職場情報総合サイト由来、2026年4月取得）は従業員144人（男108・女38）、官報決算DBは社会保険被保険者163人としており、数値が一致しない。 | S-TOBU_REAL_ESTATE-G2-014@数字で知る(support); S-TOBU_REAL_ESTATE-G2-016@基本情報(contradict); S-TOBU_REAL_ESTATE-G2-005@会社情報(contradict) | 対象範囲（出向者・嘱託・パート等）や基準日が異なる可能性があり、どれが誤りかは不明。 |
| C-TOBU_REAL_ESTATE-G2-019 | fact | FY2025 | employment,culture | 東武不動産のFY2025の女性管理職比率は5.9%、男性育休取得率100.0%、男女賃金差異は全労働者78.1%・正規雇用58.8%・パート有期81.8%と東武鉄道有報に記載される。 | S-TOBU_REAL_ESTATE-G2-001@従業員の状況等 連結子会社表(support) | 表の列見出しの対応を抽出テキストから推定しており目視未確認。 |
| C-TOBU_REAL_ESTATE-G2-020 | fact | 2026 | young,mid,culture | 東武不動産の採用ページは、管理職にデベロッパー・ゼネコン出身のキャリア採用者が多く、宅建士保有者が正社員等の75%超、2022年度に東武不動産アカデミーを開始したと述べる。 | S-TOBU_REAL_ESTATE-G2-015@会社を知る(support) | 実績の独立検証なし。 |
| C-TOBU_REAL_ESTATE-G2-021 | fact | 全期間 | external | 国会会議録検索システムのAPIで『東武不動産』『東武プロパティーズ』『東武不動産株式会社』を検索したが、当社に関する発言は見つからなかった（『東武不動産』1件は1980年の無関係な委員会発言）。 | S-TOBU_REAL_ESTATE-G2-017@API応答(support) | 語検索限定で不在証明ではない。親会社名・案件名の検索は未実施。 |
| C-RED-G-019 | fact | FY2016〜FY2025 | finance,business | 東武鉄道有報の設備表では、東武不動産（旧東武プロパティーズ）の主な所在地は埼玉県久喜市（FY2016〜FY2018）→東京都中野区（FY2019〜FY2022）→東京都墨田区（FY2023〜FY2025）と移り、土地面積は6,603→9,193㎡（+39%）、土地簿価は790→5,613百万円（㎡あたり5.09倍）になった。所有簿価はFY2018・FY2021・FY2023に前年より減っている。 | S-TOBU_REAL_ESTATE-G-016@【主要な設備の状況】(support); S-RED-G-028@【主要な設備の状況】(support); S-RED-G-031@【主要な設備の状況】(support); S-TOBU_REAL_ESTATE-G-012@【主要な設備の状況】(support) | 開発用の不動産は棚卸資産となり設備表に出ない可能性がある。「主な所在地」は代表地のみ。 |
| C-RED-G-020 | interpretation | 2020〜2026 | business,market | 東武不動産の短期回転型開発の公表案件（江東区猿江［ミュプレ住吉］、渋谷区幡ヶ谷、中野坂上、東長崎）とセットアップ・オフィス（銀座6丁目）は東武鉄道の沿線外にあり、同社は事業範囲を「東武沿線のみならず首都圏全域」「東武鉄道沿線はもとより首都圏」と説明している。沿線内に明示されるのはリイカス・PCF（野田市・春日部市の団地）、T-home・街づくり（押上・業平）である。 | S-TOBU_REAL_ESTATE-G-017@事業概況 不動産事業・東武不動産 開発事業部(support); S-TOBU_REAL_ESTATE-G-002@チャレンジヒストリー 2020年4月・2023年4月・2021年・2024年(support); S-TOBU_REAL_ESTATE-G-004@業務案内 冒頭(support) | 公表案件は選ばれた一部で、全案件の所在地と金額は得られていない。沿線か否かは所在地名からの判断。 |
| C-RED-G-021 | fact | FY2016〜FY2025 | business | 東武不動産が連結会社以外から借りている土地は、FY2016〜FY2020の1,369㎡からFY2021 11,305㎡、FY2023 38,751㎡、FY2025 41,768㎡に増えた（FY2020比30.5倍）。 | S-TOBU_REAL_ESTATE-G-014@【主要な設備の状況】［］外数(support); S-RED-G-029@同(support); S-RED-G-031@同(support); S-TOBU_REAL_ESTATE-G-012@同(support) | 用途（駐車場か否か）は設備表に書かれていない。パーキング事業の拡大と推定するのは解釈。 |
| C-RED-G-022 | fact | FY2016〜FY2025 | employment | 東武鉄道の不動産事業セグメントの従業員はFY2016 282人からFY2019 320人に増えた後、FY2025まで319〜333人で横ばいである。臨時従業員は123〜216人で、FY2022に216人と最も多い。 | S-TOBU_REAL_ESTATE-G-016@【従業員の状況】(support); S-RED-G-028@【従業員の状況】(support); S-RED-G-030@【従業員の状況】(support); S-TOBU_REAL_ESTATE-G-012@【従業員の状況】(support) | セグメントには東武鉄道本体・東武タウンソラマチ等が含まれ、東武不動産単独の系列ではない。 |
| C-RED-G-023 | inference | FY2025 | employment,finance | FY2025に東武不動産は、親会社の不動産事業セグメントの人員の約69%（226/329人）を占める一方、売上は約14%（約82億円/590.75億円）、所有する土地・建物の簿価（8,247百万円）はセグメント資産（380,300百万円）の2.2%である（人員＞売上＞固定資産）。 | S-TOBU_REAL_ESTATE-G-005@社員数・売上(support); S-TOBU_REAL_ESTATE-G-012@【従業員の状況】・【主要な設備の状況】・セグメント情報(support) | 社員数は2026年6月1日、セグメント人員は2026年3月末で、定義（出向・正社員の範囲）が一致するかは未確認。売上の会計基準は未記載。 |
| C-RED-G-024 | fact | FY2015〜FY2025 | finance | 東武鉄道のセグメント利益（FY2015〜FY2025）では、不動産事業が12,637〜16,232百万円（変動係数0.070）で、COVID期FY2020も13,702百万円（前年比−5.3%）だった。同年、運輸は△5,224、レジャーは△18,484、流通は△5,384百万円の赤字であった。 | S-TOBU_REAL_ESTATE-G-016@セグメント情報(support); S-TOBU_REAL_ESTATE-G-014@セグメント情報(support); S-RED-G-031@セグメント情報(support); S-TOBU_REAL_ESTATE-G-012@セグメント情報(support) | 親会社セグメントの値で、東武不動産単体の値ではない。FY2022以降にセグメント間の組替がある。 |
| C-RED-G-025 | fact | 2016〜2026 | history,culture | 東武不動産の公式沿革（2016〜2026年4月）には撤退・閉鎖の記載がない。2018年開始のT-homeは旅館業法対応で2020年に小規模宿泊として再スタートし、「100室を目指してドミナント戦略を推進中」、2026年2月に最大規模の施設を開業した。2026年4月の開発事業部は、バリューアップと新規開発という継続中の2事業を統合し「幅広いデベロップメント事業を展開予定」とする機能集約である。 | S-TOBU_REAL_ESTATE-G-002@チャレンジヒストリー全文（2026-12-06再取得）(support); S-TOBU_REAL_ESTATE-G-017@東武不動産 開発事業部・T-home景(support) | 自社沿革は成功例を選んで載せる可能性があり、撤退がないことの証明にはならない。報道・登記などの独立資料による確認はしていない。 |
| C-TOBU_REAL_ESTATE-GR-001 | fact | FY2017〜FY2025 | finance,history | 東武不動産の単体決算公告（官報掲載分の集約）では、純利益は2018年3月期277→2019年3月期394→2020年3月期464→2021年3月期267→2022年3月期347→2023年3月期667→2024年3月期552→2025年3月期574→2026年3月期540百万円、総資産は7,547→9,251→11,252→12,307→13,723→15,128→15,390→16,325→22,524百万円と推移した。2022年3月期・2024年3月期の値は官報公告原文の転載と一致する。 | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧（9期）(support); S-TOBU_REAL_ESTATE-G2-004@貸借対照表の要旨（2022-03-31）(support); S-TOBU_REAL_ESTATE-G2-003@貸借対照表の要旨（2024-03-31）(support) | 二次集約の7期分は官報原本を未確認。売上高・営業損益は公告にない。 |
| C-TOBU_REAL_ESTATE-GR-002 | inference | FY2018〜FY2025 | finance,governance | 東武不動産の利益剰余金の毎期の増加額は、2019年3月期〜2026年3月期の8期すべてで当期純利益と±1百万円以内で一致しており、この期間に利益剰余金を原資とする配当は行われず、利益は全額内部に留保されたと推定される。 | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧（純利益・利益剰余金）(support) | その他資本剰余金からの配当や剰余金の他の変動は公告要旨からは読めない。推定であり配当方針の公表資料はない。 |
| C-TOBU_REAL_ESTATE-GR-003 | inference | FY2019〜FY2020 | finance,history,external | COVID期のFY2020（2021年3月期）に、東武不動産の単体純利益は前期比−42.5%（464→267百万円）と、親会社不動産セグメント利益の−5.3%より大きく減った。一方、同年度に東武不動産の主要設備の所有簿価は+26.7%（2,891→3,663百万円）、単体総資産は+9.4%増えており、利益の落ち込みの年にも資産は積み増された。 | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧 2020-03・2021-03(support); S-TOBU_REAL_ESTATE-G-014@【主要な設備の状況】東武不動産㈱ FY2020(support); S-RED-G-028@【主要な設備の状況】東武不動産㈱ FY2019(support); S-TOBU_REAL_ESTATE-G-014@【セグメント情報】不動産事業 FY2020(context) | 設備表は主要設備のみで棚卸資産を含まない。資産増が危機前の契約による取得か、危機中の新規取得かは不明。 |
| C-TOBU_REAL_ESTATE-GR-004 | inference | FY2017〜FY2025 | finance | FY2018〜FY2025の8期で、東武不動産の単体純利益の増減方向が親会社不動産セグメント利益の増減方向と一致したのは4期（FY2018〜FY2021）で、FY2022〜FY2025の4期はすべて逆方向だった。前年差の相関係数は−0.32、変動係数は単体純利益0.29、セグメント利益0.08（FY2017〜FY2025）である。 | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧(support); S-TOBU_REAL_ESTATE-G-012@【セグメント情報】FY2024・FY2025(support); S-RED-G-031@セグメント情報 FY2023(support); S-TOBU_REAL_ESTATE-G-015@セグメント情報 FY2017(support) | 純利益（税引後・特別損益含む）と営業利益の比較で利益概念が異なる。セグメントはFY2022以降に組替がある。9点の小標本。 |
| C-TOBU_REAL_ESTATE-GR-005 | inference | FY2025 | finance,governance | FY2025（2026年3月期）に東武不動産の単体総資産は6,199百万円増えたが、親会社有報の設備表に載る所有簿価の増加は2,127百万円で、差の約4,072百万円は主要設備以外（販売用不動産・現預金等、内訳未確認）である。利益剰余金の増加は540百万円で、資産増の大部分（約5,659百万円）は負債等の増加で賄われたと推定される。親会社有報は東武鉄道から当社への『資金援助：無』と記す。 | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧 2025-03・2026-03(support); S-TOBU_REAL_ESTATE-G-012@【主要な設備の状況】・【関係会社の状況】(support) | 貸借対照表要旨の負債内訳・資本剰余金は二次集約に無く、借入先（金融機関・グループ金融等）は未確認。 |
| C-TOBU_REAL_ESTATE-GR-006 | inference | 2026 | employment,finance | 東武不動産の人員が親会社不動産事業セグメントの従業員（329人、2026年3月末）に占める割合は、自社公表226名なら約69%、社会保険被保険者163人なら約50%、職場情報144人なら約44%で、人員の定義により過半かどうかが変わる。 | S-TOBU_REAL_ESTATE-G-005@数字で知る 社員数(support); S-TOBU_REAL_ESTATE-G2-005@社会保険 被保険者数(support); S-TOBU_REAL_ESTATE-G2-016@職場情報 従業員数(support); S-TOBU_REAL_ESTATE-G-012@【従業員の状況】不動産事業(support) | 基準日・定義（出向者・嘱託・パート・役員）がそろわない。セグメント従業員は臨時外数の就業人員。 |
| C-TOBU_REAL_ESTATE-GR-007 | fact | 2024-02〜2026-11 | business,history,culture | PR TIMESの東武不動産配信（RSS掲載16件、2024年2月〜2026年11月）は、宿泊施設の開業（T-home彩 2024年9月・全3室、T-home晴 2025年11月・業平、押上の病院跡地の長屋型ホテル 2026年2月中旬開業予告）、新規開発（ヴィスタコート幡ヶ谷 2026年7月竣工、ヴィスタコート東長崎 2026年9月着工）、東京都アフォーダブル住宅ファンド出資（2026年11月）、PCF建売（2024年10月）、人材育成・地域連携（ことまちカレッジ第4期、ラーニングクリエイターコース、豊島区での空き家セミナー、墨田区店舗との協業ギフト）からなり、撤退・閉鎖・事業終了を告知する表 | S-TOBU_REAL_ESTATE-GR-001@RSS item 16件の表題・配信日(support); S-TOBU_REAL_ESTATE-G2-011@本文(support); S-TOBU_REAL_ESTATE-G2-012@本文(support) | 企業発信で選択バイアスがあり、撤退がないことの証明ではない。RSSは配信の一部。 |
| C-TOBU_REAL_ESTATE-GR-008 | inference | FY2017〜FY2025 | finance | 東武不動産の単体ROA（純利益/期首期末平均総資産）はFY2018〜FY2025で2.3〜4.7%、FY2025は約2.8%であり、自社公表売上約82億円を分母とした純利益率は約6.6%である（売上の定義は未確認）。総資産は2018年3月期から2026年3月期まで年率約14.6%で増えた。 | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧(support); S-TOBU_REAL_ESTATE-G-005@数字で知る 売上(support) | 売上は自社公表で会計範囲・定義が未確認。計算値。 |
| C-TOBU_REAL_ESTATE-GR-009 | fact | 2026 | employment,business | 東武不動産の社会保険被保険者163人は、本社事業所153人とパーキング事業部事業所10人の合計である（Gビズインフォ最終取得2026-07-06、基準日は不明）。 | S-TOBU_REAL_ESTATE-G2-005@社会保険 事業所情報(support) | 基準日不明。パーキング事業部の現場人員は臨時・委託で別計上の可能性がある。 |

## 数値（195）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-077 | share_price_first_available_monthly_close_PARENT_TOBU_RAILWAY | 2000-01-31 | 1520.0 | JPY | listed share (ticker 9001.T) | S-CORE-020@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。親会社株価＝文脈のみ。 |
| M-CORE-078 | share_price_latest_monthly_close_PARENT_TOBU_RAILWAY | 2026-12-04 | 2840.5 | JPY | listed share (ticker 9001.T) | S-CORE-020@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。親会社株価＝文脈のみ。 |
| M-CORE-079 | share_price_max_drawdown_monthly_PARENT_TOBU_RAILWAY | 2006-02-28→2011-04-30 | -0.5024 | ratio | listed share (ticker 9001.T) | S-CORE-020@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。親会社株価＝文脈のみ。 |
| M-CORE-080 | share_price_cagr_ex_dividend_PARENT_TOBU_RAILWAY | 2000-01-31〜2026-12-04 | 0.0236 | ratio/yr | listed share (ticker 9001.T) | S-CORE-020@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。親会社株価＝文脈のみ。 |
| M-TOBU_REAL_ESTATE-G-001 | capital | 2026-06-22 | 100 | 百万円 | 東武不動産 | S-TOBU_REAL_ESTATE-G-001@会社概要 | 資本金1億円 |
| M-TOBU_REAL_ESTATE-G-002 | employees | 2026-06-01 | 226 | 人 | 東武不動産 | S-TOBU_REAL_ESTATE-G-005@数字で知る | 会社公表・区分未記載 |
| M-TOBU_REAL_ESTATE-G-003 | average_age | 2026-06-01 | 38.5 | 歳 | 東武不動産（正社員） | S-TOBU_REAL_ESTATE-G-005@数字で知る | 会社公表 |
| M-TOBU_REAL_ESTATE-G-004 | revenue_company_stated | FY2025 (2025-04-01〜2026-03-31) | 8200 | 百万円 | 東武不動産 | S-TOBU_REAL_ESTATE-G-005@数字で知る | 約82億円・会社公表・連結/単体不明 |
| M-TOBU_REAL_ESTATE-G-005 | annual_holidays | 2026年度 | 123 | 日 | 東武不動産 | S-TOBU_REAL_ESTATE-G-005@数字で知る | 会社公表 |
| M-TOBU_REAL_ESTATE-G-006 | paid_leave_taken_avg | FY2025 (2025-04-01〜2026-03-31) | 13 | 日 | 東武不動産 | S-TOBU_REAL_ESTATE-G-005@数字で知る | 約13日 |
| M-TOBU_REAL_ESTATE-G-007 | overtime_monthly_avg | FY2025 (2025-04-01〜2026-03-31) | 15 | 時間 | 東武不動産 | S-TOBU_REAL_ESTATE-G-005@数字で知る | 月平均所定外・約15時間 |
| M-TOBU_REAL_ESTATE-G-008 | childcare_leave_male | FY2025 (2025-04-01〜2026-03-31) | 100 | % | 東武不動産 | S-TOBU_REAL_ESTATE-G-005@数字で知る | 会社公表 |
| M-TOBU_REAL_ESTATE-G-009 | housing_allowance_max | 2026 | 40 | 千円 | 東武不動産（35歳未満） | S-TOBU_REAL_ESTATE-G-007@住宅手当 | 月額上限 |
| M-TOBU_REAL_ESTATE-G-010 | starting_salary_monthly | 2026年度実績 | 300 | 千円 | 東武不動産（大卒・院卒基幹職） | S-TOBU_REAL_ESTATE-G-008@募集要項 | 月給 |
| M-TOBU_REAL_ESTATE-G-011 | qualified_takken | 2026-06-01 | 116 | 人 | 東武不動産 | S-TOBU_REAL_ESTATE-G-005@資格保有者数 | 宅地建物取引士 |
| M-TOBU_REAL_ESTATE-G-012 | qualified_rental_manager | 2026-06-01 | 29 | 人 | 東武不動産 | S-TOBU_REAL_ESTATE-G-005@資格保有者数 | 賃貸不動産経営管理士 |
| M-TOBU_REAL_ESTATE-G-013 | qualified_first_class_architect | 2026-06-01 | 4 | 人 | 東武不動産 | S-TOBU_REAL_ESTATE-G-005@資格保有者数 | 一級建築士 |
| M-TOBU_REAL_ESTATE-G-014 | qualified_real_estate_appraiser | 2026-06-01 | 1 | 人 | 東武不動産 | S-TOBU_REAL_ESTATE-G-005@資格保有者数 | 不動産鑑定士 |
| M-TOBU_REAL_ESTATE-G-015 | qualification_total | 2026-06-01 | 176 | 人 | 東武不動産 | S-TOBU_REAL_ESTATE-G-005@資格取得人数 | 延べ |
| M-TOBU_REAL_ESTATE-G-016 | female_manager_ratio | FY2024 (2024-04-01〜2025-03-31) | 2.7 | % | 東武不動産 | S-TOBU_REAL_ESTATE-G-013@女性活躍指標 | 法定開示 |
| M-TOBU_REAL_ESTATE-G-017 | female_manager_ratio | FY2025 (2025-04-01〜2026-03-31) | 5.9 | % | 東武不動産 | S-TOBU_REAL_ESTATE-G-012@女性活躍指標 | 法定開示 |
| M-TOBU_REAL_ESTATE-G-018 | gender_pay_ratio_all | FY2024 (2024-04-01〜2025-03-31) | 88.5 | % | 東武不動産 | S-TOBU_REAL_ESTATE-G-013@女性活躍指標 | 男女賃金差異（全労働者） |
| M-TOBU_REAL_ESTATE-G-019 | gender_pay_ratio_all | FY2025 (2025-04-01〜2026-03-31) | 78.1 | % | 東武不動産 | S-TOBU_REAL_ESTATE-G-012@女性活躍指標 | 男女賃金差異（全労働者） |
| M-TOBU_REAL_ESTATE-G-020 | gender_pay_ratio_regular | FY2025 (2025-04-01〜2026-03-31) | 58.8 | % | 東武不動産 | S-TOBU_REAL_ESTATE-G-012@女性活躍指標 | 正規雇用労働者・有報注記は労務構成の偏りによると説明 |
| M-TOBU_REAL_ESTATE-G-021 | realestate_segment_revenue_total | FY2015 (2015-04-01〜2016-03-31) | 54505 | 百万円 | 親会社連結 不動産事業セグメント（内部取引含む） | S-TOBU_REAL_ESTATE-G-016@【セグメント情報】 | J-GAAP・原値 |
| M-TOBU_REAL_ESTATE-G-022 | realestate_segment_operating_profit | FY2015 (2015-04-01〜2016-03-31) | 14002 | 百万円 | 親会社連結 不動産事業セグメント | S-TOBU_REAL_ESTATE-G-016@【セグメント情報】 | J-GAAP・原値 |
| M-TOBU_REAL_ESTATE-G-023 | realestate_segment_revenue_total | FY2016 (2016-04-01〜2017-03-31) | 55828 | 百万円 | 親会社連結 不動産事業セグメント（内部取引含む） | S-TOBU_REAL_ESTATE-G-016@【セグメント情報】 | J-GAAP・原値 |
| M-TOBU_REAL_ESTATE-G-024 | realestate_segment_operating_profit | FY2016 (2016-04-01〜2017-03-31) | 14394 | 百万円 | 親会社連結 不動産事業セグメント | S-TOBU_REAL_ESTATE-G-016@【セグメント情報】 | J-GAAP・原値 |
| M-TOBU_REAL_ESTATE-G-025 | realestate_segment_revenue_total | FY2019 (2019-04-01〜2020-03-31) | 67912 | 百万円 | 親会社連結 不動産事業セグメント（内部取引含む） | S-TOBU_REAL_ESTATE-G-014@【セグメント情報】 | J-GAAP・原値 |
| M-TOBU_REAL_ESTATE-G-026 | realestate_segment_operating_profit | FY2019 (2019-04-01〜2020-03-31) | 14468 | 百万円 | 親会社連結 不動産事業セグメント | S-TOBU_REAL_ESTATE-G-014@【セグメント情報】 | J-GAAP・原値 |
| M-TOBU_REAL_ESTATE-G-027 | realestate_segment_revenue_total | FY2020 (2020-04-01〜2021-03-31) | 54228 | 百万円 | 親会社連結 不動産事業セグメント（内部取引含む） | S-TOBU_REAL_ESTATE-G-014@【セグメント情報】 | J-GAAP・原値 |
| M-TOBU_REAL_ESTATE-G-028 | realestate_segment_operating_profit | FY2020 (2020-04-01〜2021-03-31) | 13702 | 百万円 | 親会社連結 不動産事業セグメント | S-TOBU_REAL_ESTATE-G-014@【セグメント情報】 | J-GAAP・原値 |
| M-TOBU_REAL_ESTATE-G-029 | realestate_segment_revenue_total | FY2024 (2024-04-01〜2025-03-31) | 59921 | 百万円 | 親会社連結 不動産事業セグメント（内部取引含む） | S-TOBU_REAL_ESTATE-G-012@【セグメント情報】 | J-GAAP・原値 |
| M-TOBU_REAL_ESTATE-G-030 | realestate_segment_operating_profit | FY2024 (2024-04-01〜2025-03-31) | 14745 | 百万円 | 親会社連結 不動産事業セグメント | S-TOBU_REAL_ESTATE-G-012@【セグメント情報】 | J-GAAP・原値 |
| M-TOBU_REAL_ESTATE-G-031 | realestate_segment_revenue_total | FY2025 (2025-04-01〜2026-03-31) | 59075 | 百万円 | 親会社連結 不動産事業セグメント（内部取引含む） | S-TOBU_REAL_ESTATE-G-012@【セグメント情報】 | J-GAAP・原値 |
| M-TOBU_REAL_ESTATE-G-032 | realestate_segment_operating_profit | FY2025 (2025-04-01〜2026-03-31) | 15892 | 百万円 | 親会社連結 不動産事業セグメント | S-TOBU_REAL_ESTATE-G-012@【セグメント情報】 | J-GAAP・原値 |
| M-TOBU_REAL_ESTATE-G-033 | realestate_segment_capex | FY2024 (2024-04-01〜2025-03-31) | 14185 | 百万円 | 親会社連結 不動産事業セグメント | S-TOBU_REAL_ESTATE-G-012@【セグメント情報】その他の項目 | 有形・無形固定資産の増加額 |
| M-TOBU_REAL_ESTATE-G-034 | realestate_segment_capex | FY2025 (2025-04-01〜2026-03-31) | 28111 | 百万円 | 親会社連結 不動産事業セグメント | S-TOBU_REAL_ESTATE-G-012@【セグメント情報】その他の項目 | 有形・無形固定資産の増加額 |
| M-TOBU_REAL_ESTATE-G-035 | realestate_segment_depreciation | FY2025 (2025-04-01〜2026-03-31) | 10766 | 百万円 | 親会社連結 不動産事業セグメント | S-TOBU_REAL_ESTATE-G-012@【セグメント情報】 | 減価償却費 |
| M-TOBU_REAL_ESTATE-G-036 | realestate_segment_assets | FY2025 (2025-04-01〜2026-03-31) | 380300 | 百万円 | 親会社連結 不動産事業セグメント | S-TOBU_REAL_ESTATE-G-012@【セグメント情報】 | セグメント資産 |
| M-TOBU_REAL_ESTATE-G-037 | realestate_segment_employees | FY2016 (2016-04-01〜2017-03-31) | 282 | 人 | 親会社連結 不動産事業セグメント | S-TOBU_REAL_ESTATE-G-016@【従業員の状況】 | 期末・臨時除く |
| M-TOBU_REAL_ESTATE-G-038 | realestate_segment_employees | FY2020 (2020-04-01〜2021-03-31) | 324 | 人 | 親会社連結 不動産事業セグメント | S-TOBU_REAL_ESTATE-G-014@【従業員の状況】 | 期末・臨時除く |
| M-TOBU_REAL_ESTATE-G-039 | realestate_segment_employees | FY2025 (2025-04-01〜2026-03-31) | 329 | 人 | 親会社連結 不動産事業セグメント | S-TOBU_REAL_ESTATE-G-012@【従業員の状況】 | 期末・臨時除く |
| M-TOBU_REAL_ESTATE-G-040 | tobu_re_land_book_value | FY2017 (2017-04-01〜2018-03-31) | 1539 | 百万円 | 東武不動産 主要設備（親会社有報設備表） | S-TOBU_REAL_ESTATE-G-015@【設備の状況】 | 帳簿価額 |
| M-TOBU_REAL_ESTATE-G-041 | tobu_re_building_book_value | FY2017 (2017-04-01〜2018-03-31) | 583 | 百万円 | 東武不動産 主要設備（親会社有報設備表） | S-TOBU_REAL_ESTATE-G-015@【設備の状況】 | 帳簿価額 |
| M-TOBU_REAL_ESTATE-G-042 | tobu_re_land_book_value | FY2020 (2020-04-01〜2021-03-31) | 3009 | 百万円 | 東武不動産 主要設備（親会社有報設備表） | S-TOBU_REAL_ESTATE-G-014@【設備の状況】 | 帳簿価額 |
| M-TOBU_REAL_ESTATE-G-043 | tobu_re_building_book_value | FY2020 (2020-04-01〜2021-03-31) | 654 | 百万円 | 東武不動産 主要設備（親会社有報設備表） | S-TOBU_REAL_ESTATE-G-014@【設備の状況】 | 帳簿価額 |
| M-TOBU_REAL_ESTATE-G-044 | tobu_re_land_book_value | FY2024 (2024-04-01〜2025-03-31) | 5047 | 百万円 | 東武不動産 主要設備（親会社有報設備表） | S-TOBU_REAL_ESTATE-G-013@【設備の状況】 | 帳簿価額 |
| M-TOBU_REAL_ESTATE-G-045 | tobu_re_building_book_value | FY2024 (2024-04-01〜2025-03-31) | 1073 | 百万円 | 東武不動産 主要設備（親会社有報設備表） | S-TOBU_REAL_ESTATE-G-013@【設備の状況】 | 帳簿価額 |
| M-TOBU_REAL_ESTATE-G-046 | tobu_re_land_book_value | FY2025 (2025-04-01〜2026-03-31) | 5613 | 百万円 | 東武不動産 主要設備（親会社有報設備表） | S-TOBU_REAL_ESTATE-G-012@【設備の状況】 | 帳簿価額 |
| M-TOBU_REAL_ESTATE-G-047 | tobu_re_building_book_value | FY2025 (2025-04-01〜2026-03-31) | 2634 | 百万円 | 東武不動産 主要設備（親会社有報設備表） | S-TOBU_REAL_ESTATE-G-012@【設備の状況】 | 帳簿価額 |
| M-TOBU_REAL_ESTATE-G-048 | parent_consolidated_revenue | FY2025 (2025-04-01〜2026-03-31) | 655435 | 百万円 | 東武鉄道 連結 | S-TOBU_REAL_ESTATE-G-012@【セグメント情報】 | J-GAAP・参考（親会社） |
| M-TOBU_REAL_ESTATE-G-049 | parent_consolidated_operating_profit | FY2025 (2025-04-01〜2026-03-31) | 71861 | 百万円 | 東武鉄道 連結 | S-TOBU_REAL_ESTATE-G-012@【セグメント情報】 | J-GAAP・参考（親会社） |
| M-TOBU_REAL_ESTATE-G2-001 | land_book_value_consolidated_subsidiary_listed_in_parent_report | FY2025 (2025-04-01〜2026-03-31) | 5613 | 百万円 | 東武不動産（連結子会社の主要設備） | S-TOBU_REAL_ESTATE-G2-001@第3 設備の状況(4)不動産事業 | 親会社有報記載の帳簿価額 |
| M-TOBU_REAL_ESTATE-G2-002 | building_book_value_consolidated_subsidiary_listed_in_parent_report | FY2025 (2025-04-01〜2026-03-31) | 2634 | 百万円 | 東武不動産（連結子会社の主要設備） | S-TOBU_REAL_ESTATE-G2-001@第3 設備の状況(4)不動産事業 | 親会社有報記載の帳簿価額 |
| M-TOBU_REAL_ESTATE-G2-003 | land_book_value_consolidated_subsidiary_listed_in_parent_report | FY2015 (2015-04-01〜2016-03-31) | 790 | 百万円 | 東武プロパティーズ㈱（旧商号） | S-TOBU_REAL_ESTATE-G2-002@第3 設備の状況(4)不動産事業 | 親会社有報記載の帳簿価額（久喜市） |
| M-TOBU_REAL_ESTATE-G2-004 | building_book_value_consolidated_subsidiary_listed_in_parent_report | FY2015 (2015-04-01〜2016-03-31) | 248 | 百万円 | 東武プロパティーズ㈱（旧商号） | S-TOBU_REAL_ESTATE-G2-002@第3 設備の状況(4)不動産事業 | 親会社有報記載の帳簿価額（久喜市） |
| M-TOBU_REAL_ESTATE-G2-005 | segment_operating_revenue_real_estate_PARENT_TOBU_RAILWAY | FY2025 (2025-04-01〜2026-03-31) | 59075 | 百万円 | 東武鉄道 不動産事業セグメント（親会社・文脈のみ） | S-TOBU_REAL_ESTATE-G2-001@第2 経営成績 不動産事業 | 連結セグメント |
| M-TOBU_REAL_ESTATE-G2-006 | segment_operating_income_real_estate_PARENT_TOBU_RAILWAY | FY2025 (2025-04-01〜2026-03-31) | 15892 | 百万円 | 東武鉄道 不動産事業セグメント（親会社・文脈のみ） | S-TOBU_REAL_ESTATE-G2-001@第2 経営成績 不動産事業 | 連結セグメント |
| M-TOBU_REAL_ESTATE-G2-007 | segment_operating_revenue_real_estate_PARENT_TOBU_RAILWAY | FY2015 (2015-04-01〜2016-03-31) | 54505 | 百万円 | 東武鉄道 不動産事業セグメント（親会社・文脈のみ） | S-TOBU_REAL_ESTATE-G2-002@第2 経営成績 不動産事業 | 連結セグメント |
| M-TOBU_REAL_ESTATE-G2-008 | segment_operating_income_real_estate_PARENT_TOBU_RAILWAY | FY2015 (2015-04-01〜2016-03-31) | 14002 | 百万円 | 東武鉄道 不動産事業セグメント（親会社・文脈のみ） | S-TOBU_REAL_ESTATE-G2-002@第2 経営成績 不動産事業 | 連結セグメント |
| M-TOBU_REAL_ESTATE-G2-009 | segment_employees_real_estate_PARENT_TOBU_RAILWAY | 2026-03-31 | 329 | 人 | 東武鉄道 不動産事業（臨時除く・親会社文脈） | S-TOBU_REAL_ESTATE-G2-001@第4 5(2)① 連結会社の状況 | 就業人員 |
| M-TOBU_REAL_ESTATE-G2-010 | segment_employees_real_estate_PARENT_TOBU_RAILWAY | 2016-03-31 | 258 | 人 | 東武鉄道 不動産事業（臨時除く・親会社文脈） | S-TOBU_REAL_ESTATE-G2-002@第1 5(1) 連結会社の状況 | 就業人員 |
| M-TOBU_REAL_ESTATE-G2-011 | female_manager_ratio | FY2025 (2025-04-01〜2026-03-31) | 5.9 | % | 東武不動産 | S-TOBU_REAL_ESTATE-G2-001@第4 5(2)④ 連結子会社表 | 女性活躍推進法に基づく開示 |
| M-TOBU_REAL_ESTATE-G2-012 | male_childcare_leave_rate | FY2025 (2025-04-01〜2026-03-31) | 100.0 | % | 東武不動産 | S-TOBU_REAL_ESTATE-G2-001@第4 5(2)④ 連結子会社表 | 法定開示 |
| M-TOBU_REAL_ESTATE-G2-013 | gender_pay_ratio_all_workers | FY2025 (2025-04-01〜2026-03-31) | 78.1 | % | 東武不動産（女性/男性） | S-TOBU_REAL_ESTATE-G2-001@第4 5(2)④ 連結子会社表 | 全労働者 |
| M-TOBU_REAL_ESTATE-G2-014 | gender_pay_ratio_regular_workers | FY2025 (2025-04-01〜2026-03-31) | 58.8 | % | 東武不動産（女性/男性） | S-TOBU_REAL_ESTATE-G2-001@第4 5(2)④ 連結子会社表 | 正規雇用労働者 |
| M-TOBU_REAL_ESTATE-G2-015 | total_assets_standalone | FY2021 (2022-03-31現在) | 13723 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-004@貸借対照表の要旨 | 決算公告 |
| M-TOBU_REAL_ESTATE-G2-016 | net_income_standalone | FY2021 (2021-04-01〜2022-03-31) | 347 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-004@貸借対照表の要旨 (うち当期純利益) | 決算公告 |
| M-TOBU_REAL_ESTATE-G2-017 | retained_earnings_standalone | FY2021 (2022-03-31現在) | 2598 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-004@貸借対照表の要旨 | 決算公告 |
| M-TOBU_REAL_ESTATE-G2-018 | total_assets_standalone | FY2023 (2024-03-31現在) | 15390 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-003@貸借対照表の要旨 | 決算公告 |
| M-TOBU_REAL_ESTATE-G2-019 | current_assets_standalone | FY2023 (2024-03-31現在) | 8025 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-003@貸借対照表の要旨 | 決算公告 |
| M-TOBU_REAL_ESTATE-G2-020 | fixed_assets_standalone | FY2023 (2024-03-31現在) | 7365 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-003@貸借対照表の要旨 | 決算公告 |
| M-TOBU_REAL_ESTATE-G2-021 | net_income_standalone | FY2023 (2023-04-01〜2024-03-31) | 552 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-003@貸借対照表の要旨 | 決算公告 |
| M-TOBU_REAL_ESTATE-G2-022 | retained_earnings_standalone | FY2023 (2024-03-31現在) | 3817 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-003@貸借対照表の要旨 | 決算公告 |
| M-TOBU_REAL_ESTATE-G2-023 | net_income_standalone | FY2025 (2025-04-01〜2026-03-31) | 540 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-006@第18期決算公告 | 二次集約（官報原本未確認） |
| M-TOBU_REAL_ESTATE-G2-024 | total_assets_standalone | FY2025 (2026-03-31現在) | 22524 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-006@第18期決算公告 | 二次集約（官報原本未確認） |
| M-TOBU_REAL_ESTATE-G2-025 | retained_earnings_standalone | FY2025 (2026-03-31現在) | 4931 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-006@第18期決算公告 | 二次集約（官報原本未確認） |
| M-TOBU_REAL_ESTATE-G2-026 | net_income_standalone | FY2017 (2017-04-01〜2018-03-31) | 277 | 百万円 | 単体（旧東武プロパティーズ末期） | S-TOBU_REAL_ESTATE-G2-005@官報決算一覧 | 二次集約 |
| M-TOBU_REAL_ESTATE-G2-027 | total_assets_standalone | FY2017 (2018-03-31現在) | 7547 | 百万円 | 単体（旧東武プロパティーズ末期） | S-TOBU_REAL_ESTATE-G2-005@官報決算一覧 | 二次集約 |
| M-TOBU_REAL_ESTATE-G2-028 | employees_workplace_info_gbiz | 2026-04-26取得 | 144 | 人 | 東武不動産（職場情報総合サイト由来） | S-TOBU_REAL_ESTATE-G2-016@基本情報 | 男108・女38（合計146と不一致） |
| M-TOBU_REAL_ESTATE-G2-029 | employees_social_insurance_insured_catr | 2026-07-06取得 | 163 | 人 | 東武不動産（Gビズ由来・基準日不明） | S-TOBU_REAL_ESTATE-G2-005@会社情報 | 社会保険被保険者数 |
| M-TOBU_REAL_ESTATE-G2-030 | employees_company_claim | 2026-06-01 | 226 | 人 | 東武不動産（自社公表） | S-TOBU_REAL_ESTATE-G2-014@数字で知る | 自社公表 |
| M-TOBU_REAL_ESTATE-G2-031 | sales_company_claim | FY2025 | 8200 | 百万円 | 東武不動産（自社公表『約82億円』） | S-TOBU_REAL_ESTATE-G2-014@数字で知る | 自社公表・定義不明 |
| M-RED-G-162 | parent_segment_profit_transport_PARENT_TOBU_RAILWAY | FY2015 (2015-04-01〜2016-03-31) | 37649 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-016@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-163 | parent_segment_profit_leisure_PARENT_TOBU_RAILWAY | FY2015 (2015-04-01〜2016-03-31) | 8208 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-016@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-164 | parent_segment_profit_realestate_PARENT_TOBU_RAILWAY | FY2015 (2015-04-01〜2016-03-31) | 14002 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-016@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-165 | parent_segment_profit_retail_PARENT_TOBU_RAILWAY | FY2015 (2015-04-01〜2016-03-31) | 395 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-016@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-166 | parent_segment_profit_transport_PARENT_TOBU_RAILWAY | FY2016 (2016-04-01〜2017-03-31) | 40696 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-016@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-167 | parent_segment_profit_leisure_PARENT_TOBU_RAILWAY | FY2016 (2016-04-01〜2017-03-31) | 6791 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-016@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-168 | parent_segment_profit_realestate_PARENT_TOBU_RAILWAY | FY2016 (2016-04-01〜2017-03-31) | 14394 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-016@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-169 | parent_segment_profit_retail_PARENT_TOBU_RAILWAY | FY2016 (2016-04-01〜2017-03-31) | 1897 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-016@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-170 | parent_segment_profit_transport_PARENT_TOBU_RAILWAY | FY2017 (2017-04-01〜2018-03-31) | 41167 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-015@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-171 | parent_segment_profit_leisure_PARENT_TOBU_RAILWAY | FY2017 (2017-04-01〜2018-03-31) | 6907 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-015@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-172 | parent_segment_profit_realestate_PARENT_TOBU_RAILWAY | FY2017 (2017-04-01〜2018-03-31) | 12637 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-015@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-173 | parent_segment_profit_retail_PARENT_TOBU_RAILWAY | FY2017 (2017-04-01〜2018-03-31) | 2209 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-015@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-174 | parent_segment_profit_transport_PARENT_TOBU_RAILWAY | FY2018 (2018-04-01〜2019-03-31) | 41116 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-RED-G-027@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-175 | parent_segment_profit_leisure_PARENT_TOBU_RAILWAY | FY2018 (2018-04-01〜2019-03-31) | 6069 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-RED-G-027@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-176 | parent_segment_profit_realestate_PARENT_TOBU_RAILWAY | FY2018 (2018-04-01〜2019-03-31) | 14082 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-RED-G-027@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-177 | parent_segment_profit_retail_PARENT_TOBU_RAILWAY | FY2018 (2018-04-01〜2019-03-31) | 2048 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-RED-G-027@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-178 | parent_segment_profit_transport_PARENT_TOBU_RAILWAY | FY2019 (2019-04-01〜2020-03-31) | 37659 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-RED-G-028@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-179 | parent_segment_profit_leisure_PARENT_TOBU_RAILWAY | FY2019 (2019-04-01〜2020-03-31) | 3116 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-RED-G-028@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-180 | parent_segment_profit_realestate_PARENT_TOBU_RAILWAY | FY2019 (2019-04-01〜2020-03-31) | 14468 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-RED-G-028@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-181 | parent_segment_profit_retail_PARENT_TOBU_RAILWAY | FY2019 (2019-04-01〜2020-03-31) | 3364 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-RED-G-028@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-182 | parent_segment_profit_transport_PARENT_TOBU_RAILWAY | FY2020 (2020-04-01〜2021-03-31) | -5224 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-014@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-183 | parent_segment_profit_leisure_PARENT_TOBU_RAILWAY | FY2020 (2020-04-01〜2021-03-31) | -18484 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-014@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-184 | parent_segment_profit_realestate_PARENT_TOBU_RAILWAY | FY2020 (2020-04-01〜2021-03-31) | 13702 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-014@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-185 | parent_segment_profit_retail_PARENT_TOBU_RAILWAY | FY2020 (2020-04-01〜2021-03-31) | -5384 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-014@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-186 | parent_segment_profit_transport_PARENT_TOBU_RAILWAY | FY2021 (2021-04-01〜2022-03-31) | 11759 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-RED-G-029@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-187 | parent_segment_profit_leisure_PARENT_TOBU_RAILWAY | FY2021 (2021-04-01〜2022-03-31) | -1182 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-RED-G-029@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-188 | parent_segment_profit_realestate_PARENT_TOBU_RAILWAY | FY2021 (2021-04-01〜2022-03-31) | 15559 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-RED-G-029@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-189 | parent_segment_profit_retail_PARENT_TOBU_RAILWAY | FY2021 (2021-04-01〜2022-03-31) | -3976 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-RED-G-029@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-190 | parent_segment_profit_transport_PARENT_TOBU_RAILWAY | FY2022 (2022-04-01〜2023-03-31) | 19381 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-RED-G-030@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-191 | parent_segment_profit_leisure_PARENT_TOBU_RAILWAY | FY2022 (2022-04-01〜2023-03-31) | 19470 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-RED-G-030@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-192 | parent_segment_profit_realestate_PARENT_TOBU_RAILWAY | FY2022 (2022-04-01〜2023-03-31) | 13681 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-RED-G-030@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-193 | parent_segment_profit_retail_PARENT_TOBU_RAILWAY | FY2022 (2022-04-01〜2023-03-31) | 2602 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-RED-G-030@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-194 | parent_segment_profit_transport_PARENT_TOBU_RAILWAY | FY2023 (2023-04-01〜2024-03-31) | 29870 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-RED-G-031@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-195 | parent_segment_profit_leisure_PARENT_TOBU_RAILWAY | FY2023 (2023-04-01〜2024-03-31) | 19440 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-RED-G-031@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-196 | parent_segment_profit_realestate_PARENT_TOBU_RAILWAY | FY2023 (2023-04-01〜2024-03-31) | 16232 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-RED-G-031@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-197 | parent_segment_profit_retail_PARENT_TOBU_RAILWAY | FY2023 (2023-04-01〜2024-03-31) | 4434 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-RED-G-031@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-198 | parent_segment_profit_transport_PARENT_TOBU_RAILWAY | FY2024 (2024-04-01〜2025-03-31) | 31285 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-012@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-199 | parent_segment_profit_leisure_PARENT_TOBU_RAILWAY | FY2024 (2024-04-01〜2025-03-31) | 17242 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-012@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-200 | parent_segment_profit_realestate_PARENT_TOBU_RAILWAY | FY2024 (2024-04-01〜2025-03-31) | 14745 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-012@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-201 | parent_segment_profit_retail_PARENT_TOBU_RAILWAY | FY2024 (2024-04-01〜2025-03-31) | 7558 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-012@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-202 | parent_segment_profit_transport_PARENT_TOBU_RAILWAY | FY2025 (2025-04-01〜2026-03-31) | 27644 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-012@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-203 | parent_segment_profit_leisure_PARENT_TOBU_RAILWAY | FY2025 (2025-04-01〜2026-03-31) | 18446 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-012@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-204 | parent_segment_profit_realestate_PARENT_TOBU_RAILWAY | FY2025 (2025-04-01〜2026-03-31) | 15892 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-012@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-205 | parent_segment_profit_retail_PARENT_TOBU_RAILWAY | FY2025 (2025-04-01〜2026-03-31) | 6004 | 百万円 | 親会社東武鉄道の連結セグメント（東武不動産単体ではない） | S-TOBU_REAL_ESTATE-G-012@セグメント情報 セグメント利益 | J-GAAP。当該年度有報の当期値（翌年組替前） |
| M-RED-G-340 | tobu_re_owned_land_area | FY2016 (2016-04-01〜2017-03-31) | 6603 | ㎡ | 東武不動産（親会社有報の主要設備表） | S-TOBU_REAL_ESTATE-G-016@【主要な設備の状況】連結子会社 東武不動産㈱ | 面積は主要設備表の記載（区分所有） |
| M-RED-G-341 | tobu_re_leased_land_area_from_nonconsolidated | FY2016 (2016-04-01〜2017-03-31) | 1369 | ㎡ | 同上［］内 | S-TOBU_REAL_ESTATE-G-016@【主要な設備の状況】［］外数 | 連結会社以外からの賃借中の面積 |
| M-RED-G-342 | tobu_re_land_book_value | FY2016 (2016-04-01〜2017-03-31) | 790 | 百万円 | 同上 | S-TOBU_REAL_ESTATE-G-016@【主要な設備の状況】 | 帳簿価額 |
| M-RED-G-343 | tobu_re_building_book_value | FY2016 (2016-04-01〜2017-03-31) | 240 | 百万円 | 同上 | S-TOBU_REAL_ESTATE-G-016@【主要な設備の状況】 | 帳簿価額 |
| M-RED-G-344 | realestate_segment_temporary_staff_PARENT_TOBU_RAILWAY | FY2016 (2016-04-01〜2017-03-31) | 132 | 人 | 同上 臨時従業員［］ | S-TOBU_REAL_ESTATE-G-016@【従業員の状況】 | 年間平均人員 |
| M-RED-G-345 | tobu_re_owned_land_area | FY2017 (2017-04-01〜2018-03-31) | 8124 | ㎡ | 東武不動産（親会社有報の主要設備表） | S-TOBU_REAL_ESTATE-G-015@【主要な設備の状況】連結子会社 東武不動産㈱ | 面積は主要設備表の記載（区分所有） |
| M-RED-G-346 | tobu_re_leased_land_area_from_nonconsolidated | FY2017 (2017-04-01〜2018-03-31) | 1369 | ㎡ | 同上［］内 | S-TOBU_REAL_ESTATE-G-015@【主要な設備の状況】［］外数 | 連結会社以外からの賃借中の面積 |
| M-RED-G-347 | realestate_segment_employees_PARENT_TOBU_RAILWAY | FY2017 (2017-04-01〜2018-03-31) | 303 | 人 | 親会社連結 不動産事業セグメント（臨時外数） | S-TOBU_REAL_ESTATE-G-015@【従業員の状況】 | 就業人員 |
| M-RED-G-348 | realestate_segment_temporary_staff_PARENT_TOBU_RAILWAY | FY2017 (2017-04-01〜2018-03-31) | 123 | 人 | 同上 臨時従業員［］ | S-TOBU_REAL_ESTATE-G-015@【従業員の状況】 | 年間平均人員 |
| M-RED-G-349 | tobu_re_owned_land_area | FY2018 (2018-04-01〜2019-03-31) | 7741 | ㎡ | 東武不動産（親会社有報の主要設備表） | S-RED-G-027@【主要な設備の状況】連結子会社 東武不動産㈱ | 面積は主要設備表の記載（区分所有） |
| M-RED-G-350 | tobu_re_leased_land_area_from_nonconsolidated | FY2018 (2018-04-01〜2019-03-31) | 1369 | ㎡ | 同上［］内 | S-RED-G-027@【主要な設備の状況】［］外数 | 連結会社以外からの賃借中の面積 |
| M-RED-G-351 | tobu_re_land_book_value | FY2018 (2018-04-01〜2019-03-31) | 1423 | 百万円 | 同上 | S-RED-G-027@【主要な設備の状況】 | 帳簿価額 |
| M-RED-G-352 | tobu_re_building_book_value | FY2018 (2018-04-01〜2019-03-31) | 445 | 百万円 | 同上 | S-RED-G-027@【主要な設備の状況】 | 帳簿価額 |
| M-RED-G-353 | realestate_segment_employees_PARENT_TOBU_RAILWAY | FY2018 (2018-04-01〜2019-03-31) | 313 | 人 | 親会社連結 不動産事業セグメント（臨時外数） | S-RED-G-027@【従業員の状況】 | 就業人員 |
| M-RED-G-354 | realestate_segment_temporary_staff_PARENT_TOBU_RAILWAY | FY2018 (2018-04-01〜2019-03-31) | 130 | 人 | 同上 臨時従業員［］ | S-RED-G-027@【従業員の状況】 | 年間平均人員 |
| M-RED-G-355 | tobu_re_owned_land_area | FY2019 (2019-04-01〜2020-03-31) | 8454 | ㎡ | 東武不動産（親会社有報の主要設備表） | S-RED-G-028@【主要な設備の状況】連結子会社 東武不動産㈱ | 面積は主要設備表の記載（区分所有） |
| M-RED-G-356 | tobu_re_leased_land_area_from_nonconsolidated | FY2019 (2019-04-01〜2020-03-31) | 1369 | ㎡ | 同上［］内 | S-RED-G-028@【主要な設備の状況】［］外数 | 連結会社以外からの賃借中の面積 |
| M-RED-G-357 | tobu_re_land_book_value | FY2019 (2019-04-01〜2020-03-31) | 2348 | 百万円 | 同上 | S-RED-G-028@【主要な設備の状況】 | 帳簿価額 |
| M-RED-G-358 | tobu_re_building_book_value | FY2019 (2019-04-01〜2020-03-31) | 543 | 百万円 | 同上 | S-RED-G-028@【主要な設備の状況】 | 帳簿価額 |
| M-RED-G-359 | realestate_segment_employees_PARENT_TOBU_RAILWAY | FY2019 (2019-04-01〜2020-03-31) | 320 | 人 | 親会社連結 不動産事業セグメント（臨時外数） | S-RED-G-028@【従業員の状況】 | 就業人員 |
| M-RED-G-360 | realestate_segment_temporary_staff_PARENT_TOBU_RAILWAY | FY2019 (2019-04-01〜2020-03-31) | 140 | 人 | 同上 臨時従業員［］ | S-RED-G-028@【従業員の状況】 | 年間平均人員 |
| M-RED-G-361 | tobu_re_owned_land_area | FY2020 (2020-04-01〜2021-03-31) | 8991 | ㎡ | 東武不動産（親会社有報の主要設備表） | S-TOBU_REAL_ESTATE-G-014@【主要な設備の状況】連結子会社 東武不動産㈱ | 面積は主要設備表の記載（区分所有） |
| M-RED-G-362 | tobu_re_leased_land_area_from_nonconsolidated | FY2020 (2020-04-01〜2021-03-31) | 1369 | ㎡ | 同上［］内 | S-TOBU_REAL_ESTATE-G-014@【主要な設備の状況】［］外数 | 連結会社以外からの賃借中の面積 |
| M-RED-G-363 | realestate_segment_temporary_staff_PARENT_TOBU_RAILWAY | FY2020 (2020-04-01〜2021-03-31) | 147 | 人 | 同上 臨時従業員［］ | S-TOBU_REAL_ESTATE-G-014@【従業員の状況】 | 年間平均人員 |
| M-RED-G-364 | tobu_re_owned_land_area | FY2021 (2021-04-01〜2022-03-31) | 8643 | ㎡ | 東武不動産（親会社有報の主要設備表） | S-RED-G-029@【主要な設備の状況】連結子会社 東武不動産㈱ | 面積は主要設備表の記載（区分所有） |
| M-RED-G-365 | tobu_re_leased_land_area_from_nonconsolidated | FY2021 (2021-04-01〜2022-03-31) | 11305 | ㎡ | 同上［］内 | S-RED-G-029@【主要な設備の状況】［］外数 | 連結会社以外からの賃借中の面積 |
| M-RED-G-366 | tobu_re_land_book_value | FY2021 (2021-04-01〜2022-03-31) | 2872 | 百万円 | 同上 | S-RED-G-029@【主要な設備の状況】 | 帳簿価額 |
| M-RED-G-367 | tobu_re_building_book_value | FY2021 (2021-04-01〜2022-03-31) | 591 | 百万円 | 同上 | S-RED-G-029@【主要な設備の状況】 | 帳簿価額 |
| M-RED-G-368 | realestate_segment_employees_PARENT_TOBU_RAILWAY | FY2021 (2021-04-01〜2022-03-31) | 319 | 人 | 親会社連結 不動産事業セグメント（臨時外数） | S-RED-G-029@【従業員の状況】 | 就業人員 |
| M-RED-G-369 | realestate_segment_temporary_staff_PARENT_TOBU_RAILWAY | FY2021 (2021-04-01〜2022-03-31) | 124 | 人 | 同上 臨時従業員［］ | S-RED-G-029@【従業員の状況】 | 年間平均人員 |
| M-RED-G-370 | tobu_re_owned_land_area | FY2022 (2022-04-01〜2023-03-31) | 8643 | ㎡ | 東武不動産（親会社有報の主要設備表） | S-RED-G-030@【主要な設備の状況】連結子会社 東武不動産㈱ | 面積は主要設備表の記載（区分所有） |
| M-RED-G-371 | tobu_re_leased_land_area_from_nonconsolidated | FY2022 (2022-04-01〜2023-03-31) | 11305 | ㎡ | 同上［］内 | S-RED-G-030@【主要な設備の状況】［］外数 | 連結会社以外からの賃借中の面積 |
| M-RED-G-372 | tobu_re_land_book_value | FY2022 (2022-04-01〜2023-03-31) | 2872 | 百万円 | 同上 | S-RED-G-030@【主要な設備の状況】 | 帳簿価額 |
| M-RED-G-373 | tobu_re_building_book_value | FY2022 (2022-04-01〜2023-03-31) | 610 | 百万円 | 同上 | S-RED-G-030@【主要な設備の状況】 | 帳簿価額 |
| M-RED-G-374 | realestate_segment_employees_PARENT_TOBU_RAILWAY | FY2022 (2022-04-01〜2023-03-31) | 331 | 人 | 親会社連結 不動産事業セグメント（臨時外数） | S-RED-G-030@【従業員の状況】 | 就業人員 |
| M-RED-G-375 | realestate_segment_temporary_staff_PARENT_TOBU_RAILWAY | FY2022 (2022-04-01〜2023-03-31) | 216 | 人 | 同上 臨時従業員［］ | S-RED-G-030@【従業員の状況】 | 年間平均人員 |
| M-RED-G-376 | tobu_re_owned_land_area | FY2023 (2023-04-01〜2024-03-31) | 8063 | ㎡ | 東武不動産（親会社有報の主要設備表） | S-RED-G-031@【主要な設備の状況】連結子会社 東武不動産㈱ | 面積は主要設備表の記載（区分所有） |
| M-RED-G-377 | tobu_re_leased_land_area_from_nonconsolidated | FY2023 (2023-04-01〜2024-03-31) | 38751 | ㎡ | 同上［］内 | S-RED-G-031@【主要な設備の状況】［］外数 | 連結会社以外からの賃借中の面積 |
| M-RED-G-378 | tobu_re_land_book_value | FY2023 (2023-04-01〜2024-03-31) | 2622 | 百万円 | 同上 | S-RED-G-031@【主要な設備の状況】 | 帳簿価額 |
| M-RED-G-379 | tobu_re_building_book_value | FY2023 (2023-04-01〜2024-03-31) | 701 | 百万円 | 同上 | S-RED-G-031@【主要な設備の状況】 | 帳簿価額 |
| M-RED-G-380 | realestate_segment_employees_PARENT_TOBU_RAILWAY | FY2023 (2023-04-01〜2024-03-31) | 333 | 人 | 親会社連結 不動産事業セグメント（臨時外数） | S-RED-G-031@【従業員の状況】 | 就業人員 |
| M-RED-G-381 | realestate_segment_temporary_staff_PARENT_TOBU_RAILWAY | FY2023 (2023-04-01〜2024-03-31) | 200 | 人 | 同上 臨時従業員［］ | S-RED-G-031@【従業員の状況】 | 年間平均人員 |
| M-RED-G-382 | tobu_re_owned_land_area | FY2024 (2024-04-01〜2025-03-31) | 9404 | ㎡ | 東武不動産（親会社有報の主要設備表） | S-TOBU_REAL_ESTATE-G-013@【主要な設備の状況】連結子会社 東武不動産㈱ | 面積は主要設備表の記載（区分所有） |
| M-RED-G-383 | tobu_re_leased_land_area_from_nonconsolidated | FY2024 (2024-04-01〜2025-03-31) | 40728 | ㎡ | 同上［］内 | S-TOBU_REAL_ESTATE-G-013@【主要な設備の状況】［］外数 | 連結会社以外からの賃借中の面積 |
| M-RED-G-384 | realestate_segment_employees_PARENT_TOBU_RAILWAY | FY2024 (2024-04-01〜2025-03-31) | 326 | 人 | 親会社連結 不動産事業セグメント（臨時外数） | S-TOBU_REAL_ESTATE-G-013@【従業員の状況】 | 就業人員 |
| M-RED-G-385 | realestate_segment_temporary_staff_PARENT_TOBU_RAILWAY | FY2024 (2024-04-01〜2025-03-31) | 194 | 人 | 同上 臨時従業員［］ | S-TOBU_REAL_ESTATE-G-013@【従業員の状況】 | 年間平均人員 |
| M-RED-G-386 | tobu_re_owned_land_area | FY2025 (2025-04-01〜2026-03-31) | 9193 | ㎡ | 東武不動産（親会社有報の主要設備表） | S-TOBU_REAL_ESTATE-G-012@【主要な設備の状況】連結子会社 東武不動産㈱ | 面積は主要設備表の記載（区分所有） |
| M-RED-G-387 | tobu_re_leased_land_area_from_nonconsolidated | FY2025 (2025-04-01〜2026-03-31) | 41768 | ㎡ | 同上［］内 | S-TOBU_REAL_ESTATE-G-012@【主要な設備の状況】［］外数 | 連結会社以外からの賃借中の面積 |
| M-RED-G-388 | realestate_segment_temporary_staff_PARENT_TOBU_RAILWAY | FY2025 (2025-04-01〜2026-03-31) | 189 | 人 | 同上 臨時従業員［］ | S-TOBU_REAL_ESTATE-G-012@【従業員の状況】 | 年間平均人員 |
| M-TOBU_REAL_ESTATE-GR-001 | net_income_standalone | FY2018 (2018-04-01〜2019-03-31) | 394 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧 2019-03-31 | 二次集約（官報原本未確認） |
| M-TOBU_REAL_ESTATE-GR-002 | total_assets_standalone | FY2018 (2019-03-31現在) | 9251 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧 2019-03-31 | 二次集約（官報原本未確認） |
| M-TOBU_REAL_ESTATE-GR-003 | retained_earnings_standalone | FY2018 (2019-03-31現在) | 1519 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧 2019-03-31 | 二次集約（官報原本未確認） |
| M-TOBU_REAL_ESTATE-GR-004 | net_income_standalone | FY2019 (2019-04-01〜2020-03-31) | 464 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧 2020-03-31 | 二次集約（官報原本未確認） |
| M-TOBU_REAL_ESTATE-GR-005 | total_assets_standalone | FY2019 (2020-03-31現在) | 11252 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧 2020-03-31 | 二次集約（官報原本未確認） |
| M-TOBU_REAL_ESTATE-GR-006 | retained_earnings_standalone | FY2019 (2020-03-31現在) | 1983 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧 2020-03-31 | 二次集約（官報原本未確認） |
| M-TOBU_REAL_ESTATE-GR-007 | net_income_standalone | FY2020 (2020-04-01〜2021-03-31) | 267 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧 2021-03-31 | 二次集約（官報原本未確認） |
| M-TOBU_REAL_ESTATE-GR-008 | total_assets_standalone | FY2020 (2021-03-31現在) | 12307 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧 2021-03-31 | 二次集約（官報原本未確認） |
| M-TOBU_REAL_ESTATE-GR-009 | retained_earnings_standalone | FY2020 (2021-03-31現在) | 2251 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧 2021-03-31 | 二次集約（官報原本未確認） |
| M-TOBU_REAL_ESTATE-GR-010 | net_income_standalone | FY2022 (2022-04-01〜2023-03-31) | 667 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧 2023-03-31 | 二次集約（官報原本未確認） |
| M-TOBU_REAL_ESTATE-GR-011 | total_assets_standalone | FY2022 (2023-03-31現在) | 15128 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧 2023-03-31 | 二次集約（官報原本未確認） |
| M-TOBU_REAL_ESTATE-GR-012 | retained_earnings_standalone | FY2022 (2023-03-31現在) | 3265 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧 2023-03-31 | 二次集約（官報原本未確認） |
| M-TOBU_REAL_ESTATE-GR-013 | net_income_standalone | FY2024 (2024-04-01〜2025-03-31) | 574 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧 2025-03-31 | 二次集約（官報原本未確認） |
| M-TOBU_REAL_ESTATE-GR-014 | total_assets_standalone | FY2024 (2025-03-31現在) | 16325 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧 2025-03-31 | 二次集約（官報原本未確認） |
| M-TOBU_REAL_ESTATE-GR-015 | retained_earnings_standalone | FY2024 (2025-03-31現在) | 4391 | 百万円 | 単体 | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧 2025-03-31 | 二次集約（官報原本未確認） |
| M-TOBU_REAL_ESTATE-GR-016 | retained_earnings_standalone | FY2017 (2018-03-31現在) | 1124 | 百万円 | 単体（旧東武プロパティーズ末期） | S-TOBU_REAL_ESTATE-G2-005@官報決算 決算一覧 2018-03-31 | 二次集約（官報原本未確認） |
| M-TOBU_REAL_ESTATE-GR-017 | social_insurance_insured_hq | Gビズ最終取得2026-07-06（基準日不明） | 153 | 人 | 東武不動産 本社事業所 | S-TOBU_REAL_ESTATE-G2-005@社会保険 事業所情報 | 日本年金機構→Gビズインフォ経由 |
| M-TOBU_REAL_ESTATE-GR-018 | social_insurance_insured_parking_division | Gビズ最終取得2026-07-06（基準日不明） | 10 | 人 | 東武不動産 パーキング事業部事業所 | S-TOBU_REAL_ESTATE-G2-005@社会保険 事業所情報 | 日本年金機構→Gビズインフォ経由 |

## 仮説（全版・全状態 13）

- **H-TOBU_REAL_ESTATE-G-01** v1 状態=candidate 置換元=- 作成=TOBU_REAL_ESTATE-general-W1 企業=TOBU_REAL_ESTATE
  - 主張：東武不動産の事業拡張は、親会社の沿線・スカイツリー周辺資産に由来する安定収益（管理・駐車場・賃貸）を基盤に、短期回転型の開発・買取再販・団地再生へ段階的に広がる『基盤CF→回転投資』構造である。
  - 予測：東武不動産の主要設備簿価の増加と開発案件は、東武沿線・押上周辺に過半が集中する; 案件の売却による資金回収から次の取得までの時間遅れは2年以内; 管理・駐車場等の基盤収益が減少する局面で開発投資が抑制される ／ 反証条件：開発・再生案件の過半が東武沿線・押上周辺外にあり、基盤収益と無関係に投資が増減する場合
- **H-TOBU_REAL_ESTATE-G-02** v1 状態=candidate 置換元=- 作成=TOBU_REAL_ESTATE-general-W1 企業=TOBU_REAL_ESTATE
  - 主張：親会社の不動産事業セグメント指標は東武不動産自体の収益・人員・投資の代理変数にならず、同社の売上は同セグメントの約14%程度で、分譲・大型賃貸は東武鉄道本体に属する境界構造にある。
  - 予測：東武不動産の単体売上・人員の変動はセグメント数値の変動と相関が弱い; 親会社資料の成果記述に占める東武不動産の割合は小さい ／ 反証条件：東武不動産の単体売上が決算公告等でセグメント営業収益の過半を占めると判明した場合、または年次変動がセグメントと強く連動する場合
- **H-TOBU_REAL_ESTATE-G-03** v1 状態=candidate 置換元=- 作成=TOBU_REAL_ESTATE-general-W1 企業=TOBU_REAL_ESTATE
  - 主張：総合職一括採用・ジョブローテーション・社内アカデミー・資格取得支援による汎用人材の内製が、少人数（226名）で6事業を運営する容量の主な源泉であり、専門技術人材（一級建築士4名）の薄さが開発拡大の制約になる。
  - 予測：開発・バリューアップ案件の増加に対し、外部委託（設計・施工管理）比率が上がる; 社員数・資格者数は事業拡張後に1〜3年遅れて増加する ／ 反証条件：社員数の増加なしに案件が拡大し外部委託も増えない、または建築技術者が拡大期に大幅増となる場合
- **H-TOBU_REAL_ESTATE-G-04** v1 状態=candidate 置換元=- 作成=TOBU_REAL_ESTATE-general-W1 企業=TOBU_REAL_ESTATE
  - 主張：『挑戦』を掲げる公式発信は新規事業の高頻度立上げ（2016〜2024）として行動に現れるが、公表は成功・継続案件に偏り、撤退・縮小は2026年の統合再編でのみ間接的に観察される『実験→選別→統合』の循環である。
  - 予測：新規事業の立上げ間隔は1〜2年で、立上げ後2〜5年で統合・縮小される事業が出る; 2026年統合後に公表事業数が減少または再編される ／ 反証条件：2016年以降に撤退・縮小事例が一切確認されず事業数が単調に増える場合、または統合が単なる名称変更である場合
- **H-RED-G-006** v2 状態=registered 置換元=H-TOBU_REAL_ESTATE-G-01 作成=XFER-general-RED-W2 企業=TOBU_REAL_ESTATE
  - 主張：東武不動産の事業は地理的に二層に分かれる。親会社の沿線資産と結びつく層（押上・業平の宿泊と街づくり、沿線団地のリイカス・PCF）と、沿線に依存しない首都圏の回転型開発・オフィスの層である。後者は親会社からの用地供給ではなく同社自身の取得・売却で回り、所有資産は単価の高い都内へ移った。基盤収益（管理・駐車場）は連結外からの賃借地で広がった。
  - 予測：2026〜2028年に公表される開発事業部の新規開発案件の過半は、東武沿線外の東京23区にある; 土地簿価/㎡は上がり続け、所有簿価が減った年（売却）の後、2年度以内に簿価が元の水準を超える; 連結外からの賃借土地面積はFY2025の41,768㎡から30%以上は減らない（FY2026〜FY2028） ／ 反証条件：2026〜2028年に公表される開発案件の過半が東武沿線にある。または、連結外からの賃借土地が30%以上減る。
  - 改訂理由：V-RED-G-008：予測1「主要設備簿価の増加と開発案件の過半が東武沿線・押上周辺」は、公表開発案件4件と銀座のオフィスがすべて沿線外で、設備表の主な所在地も久喜→中野→墨田と移っており成立しない（K-RED-G-005）。基盤の駐車場は親会社の資産ではなく連結外からの賃借地で拡大した。予測3（基盤収益が減ると投資を抑える）は単体損益が欠測で検定できない。
- **H-RED-G-007** v2 状態=registered 置換元=H-TOBU_REAL_ESTATE-G-02 作成=XFER-general-RED-W2 企業=TOBU_REAL_ESTATE,MJD
  - 主張：親会社セグメントの指標が子会社の代わりになるかは指標によって異なる。人員は子会社がセグメントの過半を占め代理になりうる（東武不動産約69%、三菱地所設計約54%）が、売上（約14%、18%以上）と固定資産（約2%、約4%）では代理にならない。
  - 予測：今後3時点以上で、東武不動産の社員数の増減の方向は不動産セグメント従業員数の増減の方向と一致する; 三菱地所設計の進捗度計上額の変化と設計監理・不動産サービスセグメント売上の変化の順位相関は0.5未満（FY2026〜FY2030）; 東武鉄道の不動産セグメント設備投資の増減と東武不動産の所有簿価の増減は一致しない年が半分以上ある ／ 反証条件：東武不動産の社員数がセグメント従業員数と逆方向に動く年が過半になる。または、子会社の売上がセグメント売上の過半を占めると判明する。
  - 改訂理由：V-RED-G-009：売上と投資について親会社セグメントが代理にならないことは支持された。一方、人員では東武不動産がセグメントの約69%（226/329人）を占め、元の主張「人員も代理変数にならない」は成立しない（K-RED-G-006）。三菱地所設計でも同じ形（人員54%・売上18%以上・固定資産4%）が見られたため、クラスタの命題に一般化した。
- **H-RED-G-008** v2 状態=rejected 置換元=H-TOBU_REAL_ESTATE-G-04 作成=XFER-general-RED-W2 企業=TOBU_REAL_ESTATE
  - 主張：（棄却記録）東武不動産の新規事業は『実験→選別→統合』の循環をとり、撤退・縮小は2026年の統合再編でのみ間接的に観察される、とするH-TOBU_REAL_ESTATE-G-04の主張。
  - 予測：新規事業の立上げ間隔は1〜2年で、立上げ後2〜5年で統合・縮小される事業が出る（原仮説）; 2026年統合後に公表事業数が減少または再編される（原仮説） ／ 反証条件：2016年以降に撤退・縮小の事例が一切確認されず事業数が単調に増える場合、または統合が単なる名称変更である場合（原仮説の反証条件）。
  - 改訂理由：V-RED-G-011：2016〜2026年の公開記録に撤退・縮小はなく、事業は加わる一方だった（T-homeは100室を目標に拡大中）。2026年の開発事業部は、継続中の2事業（バリューアップと新規開発）の機能集約で、縮小ではない。原仮説の反証条件の前半（撤退が確認されず単調に増える）に該当する（K-RED-G-007）。また、撤退は「公表されない」とする構成のため、公開資料では反証できない部分を含む。代わりの仮説としてH-RED-G-009を登録した。
- **H-RED-G-009** v1 状態=registered 置換元=- 作成=XFER-general-RED-W2 企業=TOBU_REAL_ESTATE
  - 主張：東武不動産の事業ポートフォリオは累積追加型で、新規事業は撤退せず、既存事業の延長（リイカス→PCF、バリューアップ＋新規開発→開発事業部）として組み替えられる。組織統合は縮小ではなく、成長分野への機能集約として起きる。
  - 予測：2026〜2029年に公表される組織改編は統合か新設で、事業の廃止は公表されない; 統合後の開発事業部の公表案件数は2029年までに統合前（幡ヶ谷・中野坂上・東長崎の3件）を上回る; T-homeの施設数・客室数は2029年まで減らない（押上・業平7施設、目標100室） ／ 反証条件：独立資料（報道・登記・行政情報）で、東武不動産の事業からの撤退または施設の閉鎖が確認される。あるいは、開発事業部の統合後に公表案件が減る。
  - 改訂理由：新規。H-TOBU_REAL_ESTATE-G-04の棄却（V-RED-G-011）を受けた代替仮説。自社資料だけから作ったため、独立資料での検定が必要。
- **H-RED-G-010** v1 状態=registered 置換元=- 作成=XFER-general-RED-W2 企業=MEC,MJD,TOBU_REAL_ESTATE
  - 主張：不動産・設計クラスタの企業集団では、資本（土地・建物）は親会社本体に、労働（設計・管理・運営の人員）は子会社に置かれる。子会社は親のセグメント内で「人員シェア＞売上シェア＞固定資産シェア」となり、親会社本体は連結内でその逆順（固定資産＞売上＞人員）になる。
  - 予測：他の不動産会社集団（三井不動産、東急不動産HD、鉄道各社の不動産子会社）の主要な運営・設計・管理子会社でも、セグメント内の順序は人員＞売上＞固定資産となる; 三菱地所本体の人員/連結は15%未満、有形固定資産/連結は50%超が続く（FY2026〜FY2030）; 自社保有ビルを多く持つ子会社（例：保有型の子会社）では人員シェアが売上シェアを下回り、順序が崩れる ／ 反証条件：同業の集団で、運営・設計・管理子会社の固定資産シェアが人員シェアを上回る例が過半になる。または、三菱地所本体の人員比率が固定資産比率を上回る。
  - 改訂理由：新規（クラスタ等価構造の候補）。H-MEC-G-03を東武不動産・三菱地所設計へ転用した検定（V-RED-G-013、RUN-RED-G-03）で、3社とも予測した順序だった。同じ断面で作った仮説なので、他集団・他年度で検定する必要がある。
- **H-RED-G-011** v1 状態=registered 置換元=- 作成=XFER-general-RED-W2 企業=MEC,TOBU_REAL_ESTATE
  - 主張：不動産企業集団の利益は、賃貸ストック（変動が小さい）と、回転・海外・住宅（変動が大きい）に分かれる。景気ショックの時は変動の大きい部分が利益を落とし、投資の削減もそこから始まる。東武グループでは、ストックを親会社本体の不動産セグメントが持ち、回転型を子会社（東武不動産）が担うため、同じ二層構造が法人境界をまたいで現れる。
  - 予測：次の景気ショックで、東武鉄道の不動産セグメント利益の下落率は運輸・レジャーより小さい; 同じショックで、東武不動産の所有簿価（回転型を含む）は減る（売却先行）か、増加が止まる; 同時期に三菱地所でも海外投資が先に減る ／ 反証条件：次のショックで東武の不動産セグメント利益の下落率がレジャー・運輸と同程度以上になる。または、東武不動産がショックの年度に所有簿価を前年比20%以上増やす。
  - 改訂理由：新規（クラスタ横断）。H-MEC-G-01を東武へ転用した結果（V-RED-G-012）から一般化した。COVID期の東武は形成に使ったデータなので、検定は次のショックで行う。
- **H-TOBU_REAL_ESTATE-GR-001** v3 状態=registered 置換元=H-RED-G-007 作成=TOBU_REAL_ESTATE-general-W5 企業=TOBU_REAL_ESTATE
  - 主張：東武鉄道の不動産事業セグメント指標が東武不動産の代理になるかは指標によって異なる。売上（約14%）、固定資産（設備表で約2%、単体総資産でも約6%）、利益の年次変動（増減方向の一致は8期中4期で直近4期はすべて逆、前年差相関−0.32、CVは単体0.29対セグメント0.08）では代理にならない。人員のシェアは定義により約44〜69%で、過半を占めるかは未確定であり、人員についても代理可能とは断定できない。
  - 予測：FY2026〜FY2028の3期のうち、東武不動産の単体純利益とセグメント利益の増減方向が一致する期は2期以下; FY2026〜FY2028の単体総資産はセグメント資産の10%未満にとどまる; 同一基準日・同一定義（社会保険被保険者等）で測った人員シェアは0.40〜0.60の範囲にある ／ 反証条件：FY2026〜FY2028の3期すべてで単体純利益とセグメント利益の増減方向が一致し前年差相関が0.7を超える、または単体総資産がセグメント資産の過半に達する、または同一定義の人員シェアが0.60を超える。
  - 改訂理由：V-TOBU_REAL_ESTATE-GR-002・V-TOBU_REAL_ESTATE-GR-007：W1B後に得た単体決算公告9期で、利益の年次変動もセグメントと連動しないことが示された（作成者未使用データ）。一方、K-RED-G-006の根拠である人員約69%は自社公表226名に依存し、社保163人・職場情報144人では約50%・約44%となる（K-TOBU_REAL_ESTATE-GR-002）。東武不動産部分の分岐改訂であり、三菱地所設計に関する部分（人員約54%・売上18%以上・固定資産約4%）は本改訂で扱わずMJD側の検証に委ねる。
- **H-TOBU_REAL_ESTATE-GR-002** v2 状態=registered 置換元=H-RED-G-011 作成=TOBU_REAL_ESTATE-general-W5 企業=TOBU_REAL_ESTATE
  - 主張：東武グループの不動産利益は、親会社本体の賃貸ストック（セグメント利益CV約0.08、COVID年−5.3%）と、子会社東武不動産のフロー（単体純利益CV約0.29、COVID年−42.5%）に法人境界で分かれる。ただし需要ショック時に子会社が資産を先に減らす（売却先行）調整は観察されず、東武不動産は利益が落ちた年度にも所有簿価（+26.7%）と総資産（+9.4%）を積み増した。ショックは子会社の利益で吸収され、資産蓄積は継続する。ストックの低変動は需要側ショックで観察されたもので、費用側（金利・修繕・制度）ショックでは未検定である。
  - 予測：次の需要側ショック年度に、東武不動産の単体純利益の下落率は親会社不動産セグメント利益の下落率の3倍以上となる; 同じショック年度に、東武不動産の単体総資産は前年比で減らない; 政策金利の累計0.5%pt以上の上昇後2年度以内に、東武不動産の単体ROA（純利益/平均総資産）は2%を下回る（費用側ショックの伝達） ／ 反証条件：次のショック年度に東武不動産の単体総資産が前年比10%以上減る（売却先行）、またはその純利益の下落率がセグメント利益の下落率以下となる。
  - 改訂理由：V-TOBU_REAL_ESTATE-GR-005：H-RED-G-011の東武部分の予測2（ショックで東武不動産の所有簿価は減るか増加が止まる）と反証条件（ショック年度に所有簿価を前年比20%以上増やす）は、形成期間内のCOVID年度FY2020に所有簿価+26.7%で既に満たされていた（K-TOBU_REAL_ESTATE-GR-001）。単体純利益（W1B後の作成者未使用データ）では子会社がフロー側として大きく変動することは支持された。K-XG-009を受け、費用側外乱を独立の予測として分離した。東武部分の分岐改訂であり、三菱地所（海外投資の先行削減）の部分はMEC側の検証に委ねる。
- **H-MEC-GR-001** v2 状態=registered 置換元=H-RED-G-010 作成=MEC-general-W5 企業=MEC,MJD,TOBU_REAL_ESTATE
  - 主張：資産保有型の不動産企業集団（三菱地所・東武グループの不動産部門）に限り、資本（土地・建物）は親会社本体に、設計・管理・運営の労働は子会社に置かれ、親会社本体は連結内で「固定資産シェア＞売上シェア＞人員シェア」となる。施工を担う業種や本体が施工・運営主体の集団には適用しない（K-XG-008）。三菱地所では海外資産を子会社が保有するため、本体の固定資産シェアは低下傾向にあり（FY2014 77.0%→FY2025 59.7%）、順序は保たれつつ差が縮んでいる。
  - 予測：FY2026〜FY2030の三菱地所で、本体の有形固定資産シェア＞営業収益シェア＞人員シェアの順序が毎期保たれる; 同期間の本体有形固定資産シェアは低下傾向を続け、海外セグメント資産比率が上がる年に低下幅が大きい（年次差分の符号が逆）; 三井不動産・東急不動産HD等の資産保有型不動産集団の主要な運営・管理子会社で、セグメント内の順序が人員＞売上＞固定資産となる（施工業種は検定対象外） ／ 反証条件：FY2026〜FY2030のいずれかの年に三菱地所本体の営業収益シェアまたは人員シェアが有形固定資産シェアを上回る。または資産保有型不動産集団の運営・管理子会社で固定資産シェアが人員シェアを上回る例が過半となる。
  - 改訂理由：V-MEC-GR-004：K-XG-008（施工業では本体人員シェア34〜79%）を受け、適用範囲を資産保有型の不動産集団に限定した。三菱地所の作成者未使用期間（FY2002・FY2003の人員、FY2014・FY2015・FY2017・FY2018・FY2024の固定資産・売上）では順序が保たれたが、本体固定資産シェアが77.0%→59.7%へ低下しており、予測『有形固定資産/連結50%超が続く』は時間とともに破られうるため、水準ではなく順序と傾向の予測に置き換えた。

## 検証（20）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|
| V-RED-G-008 | H-TOBU_REAL_ESTATE-G-01 | contradicts | True | FY2016〜FY2025 | XFER-general-RED-W2 (opus/high) | 予測1（主要設備簿価の増加と開発案件の過半が東武沿線・押上周辺）を、未使用の東武鉄道有報5期（FY2018〜FY2023）を加えたFY2016〜FY2025の設備表と、親会社統合報告書・自社沿革の案件所在地で検定（RUN-RED-G-03）。予測2・3はデータの有無を点検。 | 公表された回転型開発（猿江/住吉、幡ヶ谷、中野坂上、東長崎）と銀座のセットアップ・オフィスはすべて東武沿線外で、設備表の主な所在地も久喜市→中野区→墨田区と移った。沿線や押上に集中するのは宿泊・街づくり・団地再生（リイカス・PCF）に限られる。予測1は成立せず、反証条件の前半「開発・再生案件の過半が沿線・押上周辺外」に開発については該当する。基盤とされた駐車場等は、連結外からの賃借土地（FY2020 1,369㎡→FY2025 41,768㎡）で拡大しており、「親会社資産に由来する基盤」とも合わない。予測2（回収→再取得2年以内）は、所有簿価が減った年（FY2018・FY2021・FY2023 | K-RED-G-005 |
| V-RED-G-009 | H-TOBU_REAL_ESTATE-G-02 | mixed | True | FY2016〜FY2025 | XFER-general-RED-W2 (opus/high) | 三つの指標（売上・投資・人員）ごとに、東武不動産のセグメント内シェアを算出。三菱地所設計／三菱地所の設計監理・不動産サービスセグメントへ転用して同じ比率を比較（RUN-RED-G-03）。セグメント人員の時系列（FY2016〜FY2025）を追加。 | 売上（約14%）と投資（東武不動産の所有簿価の増加2,127百万円は、セグメント設備投資28,111百万円の約7.6%）では、親会社セグメントは代理にならず、仮説は支持された。一方、人員では東武不動産がセグメント従業員の約69%（226/329人）を占め、「人員の代理変数にならない」は成立しない。三菱地所設計でも、人員54%・売上18%以上・固定資産4%と同じ形だった。売上の年次相関は東武不動産の時系列がなく検定できない。→ 指標別の代理可能性に改訂（H-RED-G-007）。 | K-RED-G-006 |
| V-RED-G-010 | H-TOBU_REAL_ESTATE-G-03 | inconclusive | True | FY2016〜FY2025 | XFER-general-RED-W2 (opus/high) | 予測2（社員数・資格者数が事業拡張の1〜3年後に増える）を、東武鉄道有報の不動産セグメント従業員の系列（FY2016〜FY2025）で間接検定。東武不動産の過去の社員数をWeb Archiveで探索。 | セグメント従業員はFY2019以降319〜333人でほぼ横ばいで、2020〜2024年の事業追加（開発、リイカス、街づくり、オフィス、PCF）の1〜3年後に正社員が増えた形は見えない。臨時従業員はFY2022に216人と最も多く、拡張は非正規で吸収された可能性がある。ただしセグメントには東武鉄道本体が含まれ、東武不動産の社員数の系列は得られなかった（Web Archiveに接続できず、残っているのは2024年2月の1時点のみ）。予測1（外部委託比率の上昇）はデータがない。判定できないため、仮説は変更せずに登録を維持する。 |  |
| V-RED-G-011 | H-TOBU_REAL_ESTATE-G-04 | contradicts | True | 2016〜2026 | XFER-general-RED-W2 (opus/high) | 反証条件（2016年以降に撤退・縮小が確認されず事業数が単調に増える／統合が名称変更）を、自社沿革（2026-12-06再取得）と親会社統合報告書2026で点検。仮説の構成（撤退は公表されない）の反証可能性を評価。 | 2016〜2026年の9つの取組みに撤退・閉鎖の記載はない。T-homeは2020年の再スタートを経て「100室を目指して」拡大中で、2026年2月に最大施設を開業した。2026年4月の開発事業部は、継続中のバリューアップと新規開発を統合し「幅広いデベロップメント事業を展開予定」とするもので、縮小ではなく機能集約。反証条件の前半（撤退が確認されず単調増加）に該当する。さらに、仮説は撤退が「公表されない」ことを前提にしており、公開資料では反証できない部分を含む。→ 棄却（H-RED-G-008）し、累積追加型の代替仮説（H-RED-G-009）を登録した。 | K-RED-G-007 |
| V-RED-G-012 | H-MEC-G-01 | supports | True | FY2015〜FY2025 | XFER-general-RED-W2 (opus/high) | 転用検定（MEC→東武グループ）：東武鉄道の報告セグメント利益（FY2015〜FY2025、FY2018〜FY2023は未使用の有報）で、賃貸ストック型の不動産セグメントの変動が他セグメントより小さく、COVID期に維持されるかを算出（RUN-RED-G-01）。 | 東武鉄道の不動産セグメント利益はCV0.070で、運輸0.491、レジャー1.375、流通1.907より小さく、FY2020も前年比−5.3%にとどまった（運輸・レジャー・流通は赤字）。賃貸ストック＝変動の小さい基盤という構造は東武グループにも当てはまる。ただしストックは東武鉄道本体が持ち、東武不動産は回転型（フロー）を担う。そのため東武不動産単体へは「フロー側の子会社」として部分的にしか当てはまらない（H-RED-G-011に一般化）。 |  |
| V-XG-004 | H-RED-G-010 | mixed | True | FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：本体人員/連結人員（FY2025）を9業種横断で比較し、「労働は子会社、資本は親」の人員側の予測（本体人員シェアが小さい）を検定（RUN-XG-01 [A][D]）。 | 本体人員シェアは総合商社3〜8%、兼松10%、三菱地所11%、エクシオ21%、電力（分社後）26〜28%で「労働は子会社」と整合するが、総合建設42〜57%、三機79%、高砂34%、関電工75%では労働が本体に置かれる。人員シェアの順序は業態（資産保有・投資持株か施工か）で分かれ、企業集団一般の構造ではない。 | K-XG-008 |
| V-XG-020 | H-RED-G-011 | contradicts | True | FY2020〜FY2021 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：規制料金で回収するストック型事業（送配電）が低変動かを、中部電力パワーグリッドのFY2021で点検。 | 送配電は資産保有型のストック事業だが、FY2021に需給調整市場の調整力費用が交付金を超えて△148億円の損失（前年度比736億円悪化）となり、ストック型＝低変動は費用側の制度外乱で崩れる。 | K-XG-009 |
| V-TOBU_REAL_ESTATE-GR-001 | H-TOBU_REAL_ESTATE-G-01 | contradicts | True | 2016〜2026 | TOBU_REAL_ESTATE-general-W5 (opus/high) | origin re-validation after counterexample K-RED-G-005：反例の根拠（公表開発案件の所在・設備表の所在地・連結外賃借地）を、作成者W1と反例発見者W2が使っていない資料（PR TIMES配信16件、単体決算公告9期）で再点検した。 | 反例は維持される。2026年に動いた開発2件（幡ヶ谷：渋谷区、東長崎：豊島区）も東武沿線外で、公表された開発4件（猿江、幡ヶ谷、中野坂上、東長崎）と銀座のオフィスは引き続きすべて沿線外である。沿線（墨田区）に結びつくのは宿泊（T-home彩・晴・押上の長屋型ホテル）と街づくり・地域連携である（2024年1月に墨田区で賃貸マンション2棟を取得したとの報道は見出し・リードのみで本文未読のため未確認）。原仮説の『基盤CF→回転投資（沿線集中）』は成立しない。新たな点として、FY2025の単体総資産の増加6,199百万円のうち設備表に載るのは2,127百万円で、回転型の開発資産は設備表の外にある可能性 | K-RED-G-005 |
| V-TOBU_REAL_ESTATE-GR-002 | H-TOBU_REAL_ESTATE-G-02 | mixed | True | FY2017〜FY2025 | TOBU_REAL_ESTATE-general-W5 (opus/high) | origin re-validation after counterexample K-RED-G-006：反例の数値（人員約69%）を公的な人員値（社会保険被保険者163人、職場情報144人）で再計算し、原仮説の売上・投資の非代用部分を、作成者が使っていない単体決算公告9期の純利益で年次変動の観点 | 原仮説の『セグメント指標は代理にならない』は、利益の年次変動で強く支持された（増減方向の一致8期中4期、直近4期はすべて逆、前年差相関−0.32）。反例K-RED-G-006の人員約69%は自社公表226名に依存し、社保被保険者では約50%、職場情報では約44%となる。人員で代理可能という反例は定義に依存して弱まり、原仮説の『人員も代理にならない』を否定するにも肯定するにも足りない。結果は混合。H-RED-G-007の東武部分を指標別・定義別に改め、H-TOBU_REAL_ESTATE-GR-001（v3）を登録した。 | K-RED-G-006,K-TOBU_REAL_ESTATE-GR-002 |
| V-TOBU_REAL_ESTATE-GR-003 | H-TOBU_REAL_ESTATE-G-04 | contradicts | True | 2016〜2026 | TOBU_REAL_ESTATE-general-W5 (opus/high) | origin re-validation after counterexample K-RED-G-007：撤退・縮小の有無を、W2が使っていない資料（PR TIMES配信16件、日経掲載の民泊開始リリース、国会会議録API）で再探索した。 | 反例は維持される。2024年2月〜2026年11月の配信に撤退・閉鎖の告知はなく、宿泊は2024〜2026年に3施設を追加開業、開発は2案件が進み、東京都ファンド出資という新しい事業形態が加わった。『実験→選別（撤退）→統合』の選別段階は観察されず、棄却（H-RED-G-008）は妥当。ただし独立資料（報道・行政情報）での撤退探索は国会会議録以外は未実施で、選択バイアスは残る。 | K-RED-G-007 |
| V-TOBU_REAL_ESTATE-GR-004 | H-RED-G-010 | supports | True | FY2025 | TOBU_REAL_ESTATE-general-W5 (opus/high) | origin re-validation after counterexample K-XG-008：東武グループ（不動産業、親会社は鉄道）について、子会社のセグメント内順序『人員＞売上＞固定資産』が、人員の定義と資産の測り方を変えても保たれるかを点検した（作成者未使用の単体総資産・公的人員値を使用 | 東武不動産では人員シェアが約44〜69%（定義別）、売上約14%、固定資産は設備表で約2%、単体総資産でも約6%（22,524/380,300百万円）で、どの定義でも人員＞売上＞資産の順序が保たれる。K-XG-008が示した施工業での不成立は、仮説の命題（不動産・設計クラスタの企業集団）の範囲外への転用で生じたもので、東武グループに関する命題を変える必要はない。予測の対象を『不動産業の企業集団（鉄道系を含む）』と読む限定を本報告で明記する。 | K-XG-008 |
| V-TOBU_REAL_ESTATE-GR-005 | H-RED-G-011 | contradicts | False | FY2017〜FY2025 | TOBU_REAL_ESTATE-general-W5 (opus/high) | origin re-validation after counterexample K-XG-009：東武部分について、COVID年度（FY2020）の東武不動産の単体純利益（作成者未使用の決算公告）と所有簿価・総資産を予測2と反証条件に照らし、K-XG-009の指摘（費用側外乱）を東武のデータで点 | 子会社がフロー側として大きく変動する点は支持された（単体純利益CV0.29、FY2020は−42.5%、セグメントは−5.3%）。しかし予測2（ショックで東武不動産の所有簿価は減るか増加が止まる）は、FY2020に所有簿価+26.7%・総資産+9.4%で成立せず、反証条件（ショック年度に所有簿価を前年比20%以上増やす）に該当する。作成者はCOVID期を形成データとして検定を次のショックに回したが、形成期間内で既に反証条件を満たしていた（K-TOBU_REAL_ESTATE-GR-001）。費用側外乱（金利）は東武のデータでは未検定。東武部分を改訂しH-TOBU_REAL_ESTATE-GR- | K-XG-009,K-TOBU_REAL_ESTATE-GR-001 |
| V-TOBU_REAL_ESTATE-GR-006 | H-RED-G-006 | mixed | True | FY2016〜FY2026 | TOBU_REAL_ESTATE-general-W5 (opus/high) | 事前登録の予測を点検：(1) 2026年以降に公表された開発案件の所在（PR TIMES配信、作成者未使用）、(2) 所有簿価が減った年の後2年度以内の回復と土地簿価/㎡の推移（RUN-RED-G-03の系列）、(3) 連結外賃借地（FY2026以降のため未到来）。単体総資産の系列で『所有資産の都内 | 予測1は途中経過で整合：2026年に動いた開発2件（幡ヶ谷・東長崎）はいずれも東武沿線外の23区。予測2は一部不成立：所有簿価の減少3回のうちFY2018（翌年回復）とFY2023（翌年回復）は成立したが、FY2021の減少（3,663→3,463百万円）は2年度以内（FY2022 3,482・FY2023 3,323）に元の水準を超えず、土地簿価/㎡もFY2018・FY2021・FY2023に低下しており『上がり続け』ではない。予測3は未到来。なお2024年1月に墨田区で賃貸マンション2棟を取得したとの報道（見出しのみ、未確認）が事実なら、沿線側に保有型賃貸が加わることになるが、本検証では判 |  |
| V-TOBU_REAL_ESTATE-GR-007 | H-RED-G-007 | mixed | True | FY2017〜FY2025 | TOBU_REAL_ESTATE-general-W5 (opus/high) | 事前登録の予測を点検：(1) 社員数とセグメント従業員の増減方向（東武不動産の社員数時系列は存在しない）、(2) MJD部分（本タスク対象外）、(3) セグメント設備投資と東武不動産の所有簿価の増減の不一致。加えて、作成者未使用の単体純利益で利益の代理可能性を追加検定し、人員シェアを公的人員値で再計 | 予測3は点検できた2年（FY2024→FY2025）ではセグメント設備投資+98.2%と所有簿価+34.8%が同方向で、不一致の年は確認できなかった（セグメント設備投資の系列はFY2024・FY2025のみ）。予測1は東武不動産の社員数時系列がなく検定不能。売上・利益の非代用は単体純利益で支持（方向一致4/8、直近4期は逆）。人員の代理可能性は、人員シェアが定義により約44〜69%と幅があり、命題の『人員は過半を占め代理になりうる』は確定できない。結果は混合で、東武部分をH-TOBU_REAL_ESTATE-GR-001（v3）に改訂した。 | K-TOBU_REAL_ESTATE-GR-002 |
| V-TOBU_REAL_ESTATE-GR-008 | H-RED-G-009 | inconclusive | True | 2026-04〜2026-11 | TOBU_REAL_ESTATE-general-W5 (opus/high) | 事前登録の予測（2026〜2029年：事業廃止が公表されない、開発事業部の案件数が統合前を上回る、T-homeの施設・客室が減らない）を、作成者未使用のPR TIMES配信16件と国会会議録API・報道見出しで途中点検した。 | 途中経過は整合：2026年4月の統合以降、廃止の公表はなく、宿泊は2025年11月（T-home晴）と2026年2月（長屋型ホテル）に追加開業し、開発は幡ヶ谷竣工・東長崎着工が進んだ。2026年11月の東京都アフォーダブル住宅ファンド出資は既存事業の延長ではない新形態の追加で、累積追加型と整合する。ただし予測の期限（2029年）は未到来で、統合後の新規案件数は統合前の3件を上回っていない（新規公表は東長崎の着工のみで、統合前から計画されていた案件）。反証条件が求める独立資料（登記・旅館業許可）での撤退探索は未実施。判定保留。 |  |
| V-MEC-GR-004 | H-RED-G-010 | mixed | True | FY2002〜FY2025 | MEC-general-W5 (opus/high) | origin re-validation after counterexample K-XG-008：反例（施工業では本体人員シェア34〜79%）を受け、三菱地所（H-MEC-G-03の発見元）で作成者未使用の年度（人員FY2002・FY2003、固定資産・売上FY2014・FY2015・FY201 | 三菱地所では作成者未使用の各年度でも本体の固定資産シェア（72.8〜77.0%、FY2024 61.1%）＞営業収益シェア（37.4〜42.8%）＞人員シェア（6.0〜11.0%）の順序が成立し、予測（本体人員15%未満・固定資産50%超）も満たす。一方、反例が示すとおり『資本は親、労働は子』は企業集団一般の構造ではなく、資産保有・投資持株型に限られる。さらに三菱地所内でも本体固定資産シェアは10年で約15ポイント低下し（海外資産を子会社が保有）、水準予測（50%超）は数年後に破られうる。適用範囲を資産保有型不動産集団に限定し、水準ではなく順序と傾向で予測する改訂版H-MEC-GR-001を登 | K-XG-008 |
| V-MEC-GR-005 | H-RED-G-011 | mixed | True | FY2000〜FY2025 | MEC-general-W5 (opus/high) | origin re-validation after counterexample K-XG-009 and K-TOBU_REAL_ESTATE-GR-001（三菱地所部分）：費用側の外乱（金利）を、作成者未使用の連結支払利息（FY2014〜FY2025の6期、FY2003〜FY2004）と需要シ | 費用側：セグメント営業利益は支払利息を含まず、ストック系の低い変動係数は金利の外乱を測っていない。支払利息はFY2018の23,503からFY2025の55,125百万円へ増え、FY2025は+15.9%でストック系営業利益（+5.6%）を上回り、比率は13.0%→23.6%となった。需要ショック年（FY2001）は逆に平均金利の低下で支払利息が3,758百万円減り、ストックの緩衝を補った。『ストック＝低変動』は需要側ショックに限った観察で、費用側では未成立の可能性がある（K-XG-009と同じ構図）。海外：FY2001ショックの年に米国営業利益は−38.0%だったが、米国資産比率は10.3% | K-XG-009,K-TOBU_REAL_ESTATE-GR-001 |
| V-MJD-GR-003 | H-TOBU_REAL_ESTATE-G-02 | mixed | True | FY2025 | MJD-general-W5 (opus/high) | origin re-validation after counterexample K-RED-G-006（三菱地所設計側）：反例が三菱地所設計について示した『人員はセグメントの約54%で代理になりうる』を、作成者未使用の第122期有報の設備の状況（就業人員）で再計算し、売上の上限を設計監理の営業収 | 三菱地所設計の人員シェアは、自社公表の社員数892名（2026-04-01）では53.9%だが、有報の就業人員715人（2026-03-31）では43.2%で、過半は定義に依存する。東武不動産で見られた定義依存（K-TOBU_REAL_ESTATE-GR-002）と同じ形が三菱地所設計にも現れた。一方、売上シェアは上限でも32.0%、固定資産は約3.9%で、売上・資産の非代用（原仮説の中核）は三菱地所設計でも支持される。反例の三菱地所設計部分は『人員は大きな少数〜過半』に弱まり、原仮説の『人員も代理にならない』を否定するにも肯定するにも足りない。結果は混合。 | K-RED-G-006 |
| V-MJD-GR-004 | H-RED-G-010 | supports | True | FY2025 | MJD-general-W5 (opus/high) | origin re-validation after counterexample K-XG-008（三菱地所設計側）：施工業での不成立を受け、仮説の対象範囲（不動産・設計の企業集団）内で、三菱地所設計の『人員＞売上＞固定資産』の順序が人員の定義と売上の上限・下限を変えても保たれるかを、作成者未使用 | 人員シェア43.2〜53.9%（定義別）＞売上シェア18.4〜32.0%（下限・上限）＞固定資産シェア約3.9%で、どの組合せでも順序は保たれた。K-XG-008の不成立（総合建設・設備工事・関電工で本体人員34〜79%）は、施工を本体で担う業種への転用で生じたもので、設計を受託する子会社を持つ不動産の企業集団という命題の範囲内では反証されない。予測の範囲を『不動産業の企業集団（資産保有の親会社と、設計・管理・運営の子会社）』に限ると本報告で明記する。なお、三菱地所設計の人員の過半は定義に依存するため、命題は順序（相対関係）として読み、『子会社が人員の過半』とは読まない。 | K-XG-008 |
| V-MJD-GR-005 | H-RED-G-007 | mixed | True | FY2024〜FY2025 | MJD-general-W5 (opus/high) | origin re-validation after counterexample K-TOBU_REAL_ESTATE-GR-002（三菱地所設計部分）：反例が求めた同一定義での人員シェアの再計算を、有報の設備の状況（就業人員）で行い、予測2（進捗度計上額とセグメント売上の連動）の代わりに、作成者 | 人員シェアは就業人員715人で43.2%、自社公表892名で53.9%で、H-RED-G-007の『人員は子会社がセグメントの過半を占め代理になりうる（三菱地所設計約54%）』は定義に依存し確定できない。売上の非代用（セグメント全体に対し18.4〜32.0%）と固定資産の非代用（約3.9%）は支持された。新たに、親会社有報が開示する設計監理の小計では三菱地所設計の進捗度計上額がFY2024 57.0%、FY2025 57.6%を占め、前年比も同方向（+8.3%と+7.2%）で、小計は売上の代理として有望である。予測2（FY2026〜FY2030の順位相関）は未到来。結果は混合で、三菱地所設計部 | K-TOBU_REAL_ESTATE-GR-002 |

## 転用（12）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|
| X-RED-G-001 | H-MEC-G-01 | MEC | TOBU_REAL_ESTATE | partially_supported | V-RED-G-012 | 東武鉄道の不動産セグメントは変動が小さく（CV0.070）、COVID期も−5.3%で、賃貸ストック＝基盤は成立する。ただしストックは親会社本体が持ち、東武不動産は短期回転型（フロー）を担うため、東武不動産単体には「フロー側の子会社」としてしか当てはまらない。法人境界をまたぐ二層構造としてH-RED-G-011に一般化した。 |
| X-RED-G-003 | H-MEC-G-03 | MEC | TOBU_REAL_ESTATE | supported | V-RED-G-013 | 東武不動産は親会社の不動産セグメントで人員約69%・売上約14%・固定資産約2%で、資本は東武鉄道本体、労働は子会社という配置が当てはまる。違い：本体が鉄道会社で、不動産の資本は本体の一セグメント。東武不動産は分社ではなく、2009年設立の別法人に事業を集約した経緯（旧法人との連続性は未確認）。 |
| X-RED-G-005 | H-TOBU_REAL_ESTATE-G-02 | TOBU_REAL_ESTATE | MJD | partially_supported | V-RED-G-009 | 三菱地所の設計監理・不動産サービスセグメントでも、三菱地所設計は人員の過半（約54%）を占めるが、売上（18%以上）と固定資産（約4%）では少数。売上・投資の非代用は当てはまり、人員の非代用は当てはまらない（東武と同じ形）。FY2019以前の旧設計監理セグメントでは、三菱地所設計が中心だった可能性が高く、時期で代理可能性が変わる。 |
| X-RED-G-006 | H-MJD-G-01 | MJD | TOBU_REAL_ESTATE | partially_supported | V-RED-G-008 | 東武不動産では、街づくり・宿泊・団地再生は親会社の沿線資産・沿線価値向上と連動する。一方、回転型開発は沿線外の首都圏で自ら取得・売却しており、親会社の開発パイプラインに依存しない。親会社向け売上のような依存の量的指標は東武不動産には得られていない。 |
| X-RED-G-007 | H-MJD-G-03 | MJD | TOBU_REAL_ESTATE | proposed |  | 東武鉄道の有報は東武不動産について「資金援助：無」と記すが、CMSの有無と東武不動産の決算公告は未取得で、資金の親会社近接管理は検定できない。決算公告（官報・電子公告）の取得が次の作業。 |
| X-RED-G-008 | H-TOBU_REAL_ESTATE-G-03 | TOBU_REAL_ESTATE | MJD | not_applicable |  | 三菱地所設計は職能別採用・入社約5年の職能固定・専門職位をとる専門家集団（C-MJD-G-039/043/048）で、総合職一括採用・汎用人材で専門人材が薄いという前提が逆。人材形成の対照例として扱う（H-MJD-G-04）。 |
| X-RED-G-009 | H-MEC-G-02 | MEC | TOBU_REAL_ESTATE | not_applicable |  | 東武不動産に海外事業はなく、海外投資の失敗・制度化の経路は存在しない。 |
| X-XG-009 | H-RED-G-010 | RED | GCN | refuted | V-XG-004 | 総合建設の本体人員シェア42〜57%。 |
| X-XG-010 | H-RED-G-010 | RED | HVC | refuted | V-XG-004 | 三機79%、高砂34%（海外子会社連結化後）。 |
| X-XG-011 | H-RED-G-010 | RED | EIC | partially_supported | V-XG-004 | エクシオ21%（成立）、関電工75%（不成立）。 |
| X-XG-012 | H-RED-G-010 | RED | TRG | partially_supported | V-XG-004 | 人員側は3〜8%で成立。資本（投資・固定資産）側のシェアは未検定。 |
| X-XG-038 | H-RED-G-011 | RED | PWR | refuted | V-XG-020 | 送配電のFY2021損失。 |

## 反例（7）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-RED-G-005 | H-TOBU_REAL_ESTATE-G-01 | TOBU_REAL_ESTATE | TOBU_REAL_ESTATE | revalidated | TOBU_REAL_ESTATE-general-validation | 公表された回転型開発4件（猿江/住吉、幡ヶ谷、中野坂上、東長崎）と銀座のセットアップ・オフィスはすべて東武沿線外。設備表の主な所在地は久喜→中野→墨田と移った。基盤の駐車場等は連結外からの賃借地（30.5倍）で拡大しており、親会社資産に由来するという前提とも合わない。 |
| K-RED-G-006 | H-TOBU_REAL_ESTATE-G-02 | TOBU_REAL_ESTATE | TOBU_REAL_ESTATE,MJD | revalidated | TOBU_REAL_ESTATE-general-validation,MJD-general-validation | 人員では東武不動産が親会社不動産セグメントの約69%（226/329人）を占め、セグメント人員は東武不動産の人員の代理になりうる。三菱地所設計も設計監理・不動産サービスセグメントの約54%で、同じ形。 |
| K-RED-G-007 | H-TOBU_REAL_ESTATE-G-04 | TOBU_REAL_ESTATE | TOBU_REAL_ESTATE | revalidated | TOBU_REAL_ESTATE-general-validation | 2016〜2026年の公開記録に撤退・縮小はなく、2026年の開発事業部は継続中の2事業の機能集約だった。「選別（撤退）」の段階は観察されず、元の反証条件に該当する。 |
| K-XG-008 | H-RED-G-010 | 総合建設5社・空調設備2社・関電工（RUN-XG-01） | MEC,MJD,TOBU_REAL_ESTATE | revalidated | MEC-general-validation,MJD-general-validation,TOBU_REAL_ESTATE-general-validation | 施工を担う業種では本体人員が連結の34〜79%（総合建設42〜57%、三機79%、関電工75%）を占め、労働は本体に置かれる。「資本は親、労働は子」は企業集団一般の構造ではなく、不動産（資産保有）と商社（投資持株）型の集団に限られる。H-RED-G-010の予測（他の不動産集団）の範囲を不動産業に限定して明記すること。 |
| K-XG-009 | H-RED-G-011 | 中部電力パワーグリッド FY2021（C-PWR-G-013） | MEC,TOBU_REAL_ESTATE | revalidated | MEC-general-validation,TOBU_REAL_ESTATE-general-validation | 規制料金で回収される「ストック型」の送配電セグメントでも、需給調整市場の調整力費用が想定を超えてFY2021に損失（△148億円）を出した。ストック型の資産であることは低変動の十分条件ではなく、費用側の制度変更が変動源になる。H-RED-G-011の「賃貸ストック＝低変動」の根拠に、費用側（金利・修繕・制度）の外乱を統制した検定を加えること。 |
| K-TOBU_REAL_ESTATE-GR-001 | H-RED-G-011 | 東武不動産 FY2020（COVID年度）の所有簿価+26.7%・単体総資産+9.4%（C-TOBU_REAL_ESTATE-GR-003） | TOBU_REAL_ESTATE,MEC | revalidated | TOBU_REAL_ESTATE-general-validation,MEC-general-validation | H-RED-G-011の東武部分の予測2（ショックで子会社の所有簿価は減るか増加が止まる）に対し、COVID年度FY2020に東武不動産は所有簿価を+26.7%、総資産を+9.4%増やしており、反証条件（ショック年度に前年比20%以上増やす）に形成期間内で該当していた。利益の変動（単体純利益−42.5%）はフロー側の予測どおりだったが、資産の調整は売却先行ではなかった。三菱地所部分（海外投資の先行削減）への影響はMEC側で点検すること。 |
| K-TOBU_REAL_ESTATE-GR-002 | H-RED-G-007 | 東武不動産の人員値の不一致（自社226名・社保被保険者163人・職場情報144人、C-TOBU_REAL_ESTATE-GR-006） | TOBU_REAL_ESTATE,MJD | revalidated | TOBU_REAL_ESTATE-general-validation,MJD-general-validation | H-RED-G-007の『人員は子会社がセグメントの過半を占め代理になりうる（東武不動産約69%）』は自社公表226名に依存し、公的な人員値では約50%（163人）・約44%（144人）となる。人員シェアは定義（出向・嘱託・パート）に敏感で、三菱地所設計の約54%についても同一定義での再計算が必要。 |
