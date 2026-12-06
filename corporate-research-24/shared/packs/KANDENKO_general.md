# 証拠パック｜KANDENKO｜general（正本台帳からの自動生成・引用は各レコードIDで行う）

## 法人同定

```json
{
 "status": "verified",
 "legal_name": "株式会社関電工",
 "legal_name_en": "KANDENKO CO.,LTD.",
 "corporate_number": null,
 "securities_code": "1942",
 "listed": true,
 "established": "1944-09（関東電気工事株式会社として設立。1984-09に商号変更）",
 "headquarters": "東京都港区芝浦4丁目8番33号",
 "boundaries": [
  {
   "period": "1944-09〜1984-09",
   "entity": "関東電気工事株式会社",
   "relation": "predecessor",
   "scope_note": "旧商号。同一法人",
   "source_ids": [
    "S-KANDENKO-G-001"
   ]
  },
  {
   "period": "1984-09〜",
   "entity": "株式会社関電工（単体）",
   "relation": "self",
   "scope_note": "単体（提出会社）",
   "source_ids": [
    "S-KANDENKO-G-001",
    "S-KANDENKO-G-003"
   ]
  },
  {
   "period": "2015-04〜2026-03",
   "entity": "関電工グループ（連結、連結子会社30社＋提出会社。持分法投資損益『－』）",
   "relation": "self",
   "scope_note": "連結。持分法適用会社は短信上認識されず（持分法投資損益『－』）。川崎設備工業は50.1%の連結子会社",
   "source_ids": [
    "S-KANDENKO-G-001",
    "S-KANDENKO-G-006"
   ]
  },
  {
   "period": "2016-03以前",
   "entity": "東京電力株式会社（現・東京電力ホールディングス）",
   "relation": "parent",
   "scope_note": "46.15%保有。有価証券報告書上は『その他の関係会社』。2016-04の持株会社移行に伴い保有株は東京電力パワーグリッドへ承継",
   "source_ids": [
    "S-KANDENKO-G-003"
   ]
  },
  {
   "period": "2016-04〜",
   "entity": "東京電力パワーグリッド株式会社",
   "relation": "parent",
   "scope_note": "直接46.4%・間接0.3%。『その他の関係会社』（HDは間接47.2%）。東電側が関電工を連結・持分法のどちらに区分しているかは東電側資料未確認",
   "source_ids": [
    "S-KANDENKO-G-001",
    "S-KANDENKO-G-006"
   ]
  }
 ],
 "consolidation_notes": "関電工は東京電力グループの持分法関連会社ではなく、東電グループが議決権の約46〜47%を保有する『その他の関係会社』関係にある上場会社として開示されている。関電工の連結持分法投資損益は『－』。東電側の会計区分（子会社／持分法適用）は本タスクで未確認であり、東電の有価証券報告書での確認が必要。法人番号は未確認。",
 "single_source_fields": [],
 "verification_issues": [],
 "source_ids": [
  "S-KANDENKO-G-001",
  "S-KANDENKO-G-003",
  "S-KANDENKO-G-006",
  "S-KANDENKO-E-001",
  "S-KANDENKO-E-009",
  "S-KANDENKO-E-017"
 ]
}
```

## 資料（35）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-018 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-12-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 1942.T (Kandenko Co.,Ltd.) | https://query1.finance.yahoo.com/v8/finance/chart/1942.T?range=max&interval=1mo&events=div,split |
| S-EIC-G-001 | securities_report | 株式会社関電工 | 2005-06 | FY2004 (2004-04-01〜2005-03-31) | partial |  | 株式会社関電工 有価証券報告書 第91期（2004年4月〜2005年3月） | https://www.kandenko.co.jp/ir/financial-report/assets/pdf/91_yukasyoken.pdf |
| S-EIC-G-002 | securities_report | 株式会社関電工 | 2006-06 | FY2005 | partial |  | 株式会社関電工 有価証券報告書 第92期（2005年4月〜2006年3月） | https://www.kandenko.co.jp/ir/financial-report/assets/pdf/92_yukasyoken.pdf |
| S-EIC-G-003 | securities_report | 株式会社関電工 | 2007-06 | FY2006 | partial |  | 株式会社関電工 有価証券報告書 第93期（2006年4月〜2007年3月） | https://www.kandenko.co.jp/ir/financial-report/assets/pdf/93_yukasyoken.pdf |
| S-EIC-G-004 | securities_report | 株式会社関電工 | 2009-06 | FY2008（前期欄FY2007、主要指標FY2004–FY2008） | partial |  | 株式会社関電工 有価証券報告書 第95期（2008年4月〜2009年3月） | https://www.kandenko.co.jp/ir/financial-report/assets/pdf/95_yukasyoken.pdf |
| S-EIC-G-005 | securities_report | 株式会社関電工 | 2010-06 | FY2009 | partial |  | 株式会社関電工 有価証券報告書 第96期（2009年4月〜2010年3月） | https://www.kandenko.co.jp/ir/financial-report/assets/pdf/96_yukasyoken.pdf |
| S-EIC-G-006 | securities_report | 株式会社関電工 | 2011-06 | FY2010 | partial |  | 株式会社関電工 有価証券報告書 第97期（2010年4月〜2011年3月） | https://www.kandenko.co.jp/ir/financial-report/assets/pdf/97_yukasyoken.pdf |
| S-EIC-G-007 | securities_report | 株式会社関電工 | 2012-06 | FY2011 | partial |  | 株式会社関電工 有価証券報告書 第98期（2011年4月〜2012年3月） | https://www.kandenko.co.jp/ir/financial-report/assets/pdf/98_yukasyoken.pdf |
| S-EIC-G-008 | securities_report | 株式会社関電工 | 2013-06 | FY2012 | partial |  | 株式会社関電工 有価証券報告書 第99期（2012年4月〜2013年3月） | https://www.kandenko.co.jp/ir/financial-report/assets/pdf/99_yukasyoken.pdf |
| S-EIC-G-009 | securities_report | 株式会社関電工 | 2014-06 | FY2013（主要指標FY2009–FY2013） | partial |  | 株式会社関電工 有価証券報告書 第100期（2013年4月〜2014年3月） | https://www.kandenko.co.jp/ir/financial-report/assets/pdf/100_yukasyoken.pdf |
| S-EIC-G-010 | securities_report | 株式会社関電工 | 2015-06 | FY2014 | partial |  | 株式会社関電工 有価証券報告書 第101期（2014年4月〜2015年3月） | https://www.kandenko.co.jp/ir/financial-report/assets/pdf/101_yukasyoken.pdf |
| S-EIC-G-011 | securities_report | 株式会社関電工 | 2017-06 | FY2016 | partial | S-EIC-E-001 | 株式会社関電工 有価証券報告書 第103期（2016年4月〜2017年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100ANLF.pdf |
| S-EIC-G-012 | securities_report | 株式会社関電工 | 2019-06 | FY2018 | partial |  | 株式会社関電工 有価証券報告書 第105期（2018年4月〜2019年3月） | https://www.kandenko.co.jp/ir/financial-report/assets/pdf/105_yukasyokeni86xvafyfkkv67p3a0wj.pdf |
| S-EIC-G-013 | securities_report | 株式会社関電工 | 2020-06 | FY2019（主要指標FY2015–FY2019） | partial | S-KANDENKO-E-005 | 株式会社関電工 有価証券報告書 第106期（2019年4月〜2020年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100IWCB.pdf |
| S-EIC-G-014 | securities_report | 株式会社関電工 | 2022-06 | FY2021（収益認識会計基準の適用初年度） | partial | S-KANDENKO-E-003 | 株式会社関電工 有価証券報告書 第108期（2021年4月〜2022年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100OAUS.pdf |
| S-EIC-G-015 | securities_report | 株式会社関電工 | 2023-06 | FY2022 | partial | S-KANDENKO-E-002 | 株式会社関電工 有価証券報告書 第109期（2022年4月〜2023年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100QZP5.pdf |
| S-EIC-G-016 | securities_report | 株式会社関電工 | 2024-06 | FY2023 | partial | S-KANDENKO-E-004 | 株式会社関電工 有価証券報告書 第110期（2023年4月〜2024年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100TPUR.pdf |
| S-EIC-G-017 | securities_report | 株式会社関電工 | 2026-06 | FY2025（主要指標FY2021–FY2025） | partial |  | 株式会社関電工 有価証券報告書 第112期（2025年4月〜2026年3月） | https://www.kandenko.co.jp/ir/financial-report/assets/pdf/1ae156d299d975e3cc7c46053e558d9f921bd0a6.pdf |
| S-EIC-G-018 | semiannual_report | 株式会社関電工 | 2026-11 | 2026-04-01〜2026-09-30（前年同期比較付） | partial |  | 株式会社関電工 半期報告書 第113期中（2026年4月〜2026年9月） | https://www.kandenko.co.jp/ir/financial-report/assets/pdf/c8b5cb12ed51c6b159c85dfd76c6324cd05b680b.pdf |
| S-KANDENKO-G-001 | securities_report | 株式会社関電工（EDINET提出） | 2025-06-23 | FY2024 (2024-04-01〜2025-03-31, 第111期) | partial | S-KANDENKO-E-001 | 株式会社関電工 有価証券報告書 第111期（2024年4月〜2025年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100W0RO.pdf |
| S-KANDENKO-G-002 | securities_report | 株式会社関電工（EDINET提出） | 2025-07-30 | FY2024 (2024-04-01〜2025-03-31, 第111期) 訂正 | full |  | 株式会社関電工 有価証券報告書の訂正報告書 第111期 | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100WEYP.pdf |
| S-KANDENKO-G-003 | securities_report | 株式会社関電工（EDINET提出） | 2016-06-29 | FY2015 (2015-04-01〜2016-03-31, 第102期)；主要 | partial | S-KANDENKO-E-008 | 株式会社関電工 有価証券報告書 第102期（平成27年4月〜平成28年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S1007ZR3.pdf |
| S-KANDENKO-G-004 | securities_report | 株式会社関電工（EDINET提出） | 2018-06-27 | FY2017 (2017-04-01〜2018-03-31, 第104期)；主要 | partial | S-KANDENKO-E-007 | 株式会社関電工 有価証券報告書 第104期（平成29年4月〜平成30年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100D58V.pdf |
| S-KANDENKO-G-005 | securities_report | 株式会社関電工（EDINET提出） | 2021-06-29 | FY2020 (2020-04-01〜2021-03-31, 第107期)；主要 | partial | S-KANDENKO-E-006 | 株式会社関電工 有価証券報告書 第107期（2020年4月〜2021年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100LJ2W.pdf |
| S-KANDENKO-G-006 | financial_results | 株式会社関電工（JPX/TDnet） | 2026-04-28 | FY2025 (2025-04-01〜2026-03-31)；2027年3月期予 | partial | S-KANDENKO-E-009 | 2026年3月期 決算短信〔日本基準〕（連結）関電工 | https://www2.jpx.co.jp/disc/19420/081220260601556468_tse-acedjpsm-19420-20260601319420-ixbrl.htm |
| S-KANDENKO-G-007 | diet_record | 国立国会図書館 国会会議録検索システム | 2022-03-08 | 2022-03-08 発言 | partial |  | 第208回国会 参議院 国土交通委員会 会議録（2022-03-08）浜野喜史議員発言（API抽出） | https://kokkai.ndl.go.jp/txt/120814319X00220220308/91 |
| S-KANDENKO-G-008 | diet_record | 国立国会図書館 国会会議録検索システム | 2014-04-16 | 2014-04-16 発言 | partial |  | 第186回国会 衆議院 経済産業委員会 会議録（2014-04-16）塩川鉄也議員・廣瀬直己参考人発言（API抽出） | https://kokkai.ndl.go.jp/txt/118604080X01020140416/267 |
| S-KANDENKO-G-009 | diet_record | 国立国会図書館 国会会議録検索システム | 2017-03-24 | 2017-03-24 発言 | partial |  | 第193回国会 衆議院 環境委員会 会議録（2017-03-24）福田昭夫議員発言（API抽出） | https://kokkai.ndl.go.jp/txt/119304006X00620170324/121 |
| S-KANDENKO-G-010 | recruitment | 株式会社関電工 | 2026 | 採用情報（2027年卒向け掲載時点） | partial |  | 関電工 採用Webサイト 制度を知る | https://www.kandenko.co.jp/saiyou/institutions/ |
| S-KANDENKO-G-011 | recruitment | 株式会社関電工 | 2026 | 研修制度（掲載時点） | full |  | 関電工 人材育成特設サイト 技術職 職種別研修詳細 | https://www.kandenko.co.jp/human_resources_dev/program/technical.html |
| S-KANDENKO-G-012 | recruitment | 株式会社関電工 | 2026 | 研修制度（掲載時点） | full |  | 関電工 人材育成特設サイト 事務職 職種別研修詳細 | https://www.kandenko.co.jp/human_resources_dev/program/office.html |
| S-KANDENKO-G-013 | news | the-shashi.com（第三者による企業分析サイト） | 2026 | 2013-12〜2014-06 事案 | partial |  | 関電工 東京電力発注工事で営業停止：独占禁止法違反の命令確定を受け…（the-shashi.com） | https://the-shashi.com/tse/1942/decisions/tepco-antitrust-suspension-2013/ |
| S-KANDENKO-G-014 | government | 公正取引委員会 | 2014 | 平成25年度 | not_retrieved |  | 公正取引委員会 平成25年度年次報告 第2部第2章（関電工関連記載を確認する目的） | https://www.jftc.go.jp/info/nenpou/h25/div02/div_02_02.html |
| S-KANDENKO-G-015 | corporate_history | CiNii Research（書誌）／発行：関電工 | 1996 | 1944〜1994 | metadata_only |  | 関電工50年史 : 1944-1994（書誌） | https://cir.nii.ac.jp/crid/1970586434866044174 |
| S-XG-001 | statistics | 国土交通省 総合政策局 情報政策課 建設経済統計調査室 | 2026-11-13 | FY1951〜FY2025（2025年度は暫定） | full |  | 建設工事費デフレーター（2020年度基準）年度次 | https://www.mlit.go.jp/statistics/details/content/defnendo_261113.xlsx |

## 査読記録の範囲と限界（37）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-KANDENKO-G-001 | S-KANDENKO-G-001 | partial | 136頁のうち財務諸表注記の大部分、コーポレート・ガバナンス詳細（取締役会活動・報酬）、サステナビリティのTCFD部分は精読していない。図表（組織図、人材育成の図）は画像でテキスト化されていない。従業員の離職率・採用人数は有報に記載なし。この訂正前の女性賃金差異は訂正報告書で修正済み。 |
| R-KANDENKO-G-002 | S-KANDENKO-G-002 | full | 訂正理由の詳細説明は記載なし。 |
| R-KANDENKO-G-003 | S-KANDENKO-G-003 | partial | 全98頁のうち財務諸表注記、ガバナンス詳細、事業等のリスク全文は未精読。独占禁止法違反・営業停止に関する記載は本報告書（第102期）中でgrep「営業停止／課徴金／排除措置」に該当せず、第99〜100期の報告書は未取得。 |
| R-KANDENKO-G-004 | S-KANDENKO-G-004 | excerpt | 数値行のgrep抽出のみで他章は未読。 |
| R-KANDENKO-G-005 | S-KANDENKO-G-005 | excerpt | 数値行のgrep抽出のみ。 |
| R-KANDENKO-G-006 | S-KANDENKO-G-006 | excerpt | 添付資料（セグメント・受注・経営方針の詳細）は取得したHTMLに含まれず未確認。第112期有価証券報告書（2026-06提出予定）は取得できず。 |
| R-KANDENKO-G-007 | S-KANDENKO-G-007 | excerpt | API抽出は当該1発言のみで、政府側答弁や調査原本は未確認。数値は議員が引用した組合調査の数字であり、関電工単体のものではない。 |
| R-KANDENKO-G-008 | S-KANDENKO-G-008 | excerpt | 2発言の抜粋のみ。前後の質疑全体、割増しの具体額は未確認。 |
| R-KANDENKO-G-009 | S-KANDENKO-G-009 | excerpt | 抜粋のみで事業名・係争内容・事実関係は不明。議員発言であり事実認定ではない。信頼性は低い扱い。 |
| R-KANDENKO-G-010 | S-KANDENKO-G-010 | partial | 約4.3万字のうち抽出箇所のみ。社員紹介の個人記述は記録していない。採用実績人数・離職率の記載は確認できず。募集要項は他ページ。 |
| R-KANDENKO-G-011 | S-KANDENKO-G-011 | full | 研修の実施実績・受講者数は未記載。掲載時点の制度で過去との比較は不可。 |
| R-KANDENKO-G-012 | S-KANDENKO-G-012 | full | 研修期間の数値記載なし。 |
| R-KANDENKO-G-013 | S-KANDENKO-G-013 | excerpt | 第三者サイトの二次情報で、WebFetch（小型モデル要約）経由のため転記誤りの可能性がある。課徴金額は記載なし。一次資料（公取委命令、国交省処分）は未取得。本情報は他の一次資料で裏付けるまで暫定扱い。 |
| R-KANDENKO-G-014 | S-KANDENKO-G-014 | metadata | アクセス制限を回避していない。公取委一次資料は未確認。 |
| R-KANDENKO-G-015 | S-KANDENKO-G-015 | metadata | 本文は未読。所蔵館・頁数は未確認。社史由来の創業期情報は取得できていない。 |
| R-EIC-G-001 | S-EIC-G-001 | partial | pdftotext抽出で表の列が崩れる箇所は前期欄・当期欄を翌期報告書の前期欄と照合した。上記以外の章は未通読。自社開示で独立性は低い。 |
| R-EIC-G-002 | S-EIC-G-002 | partial | pdftotext抽出で表の列が崩れる箇所は前期欄・当期欄を翌期報告書の前期欄と照合した。上記以外の章は未通読。自社開示で独立性は低い。 |
| R-EIC-G-003 | S-EIC-G-003 | partial | pdftotext抽出で表の列が崩れる箇所は前期欄・当期欄を翌期報告書の前期欄と照合した。上記以外の章は未通読。自社開示で独立性は低い。 |
| R-EIC-G-004 | S-EIC-G-004 | partial | pdftotext抽出で表の列が崩れる箇所は前期欄・当期欄を翌期報告書の前期欄と照合した。上記以外の章は未通読。自社開示で独立性は低い。 |
| R-EIC-G-005 | S-EIC-G-005 | partial | pdftotext抽出で表の列が崩れる箇所は前期欄・当期欄を翌期報告書の前期欄と照合した。上記以外の章は未通読。自社開示で独立性は低い。 |
| R-EIC-G-006 | S-EIC-G-006 | partial | pdftotext抽出で表の列が崩れる箇所は前期欄・当期欄を翌期報告書の前期欄と照合した。上記以外の章は未通読。自社開示で独立性は低い。 |
| R-EIC-G-007 | S-EIC-G-007 | partial | pdftotext抽出で表の列が崩れる箇所は前期欄・当期欄を翌期報告書の前期欄と照合した。上記以外の章は未通読。自社開示で独立性は低い。 |
| R-EIC-G-008 | S-EIC-G-008 | partial | pdftotext抽出で表の列が崩れる箇所は前期欄・当期欄を翌期報告書の前期欄と照合した。上記以外の章は未通読。自社開示で独立性は低い。 |
| R-EIC-G-009 | S-EIC-G-009 | partial | pdftotext抽出で表の列が崩れる箇所は前期欄・当期欄を翌期報告書の前期欄と照合した。上記以外の章は未通読。自社開示で独立性は低い。 |
| R-EIC-G-010 | S-EIC-G-010 | partial | pdftotext抽出で表の列が崩れる箇所は前期欄・当期欄を翌期報告書の前期欄と照合した。上記以外の章は未通読。自社開示で独立性は低い。 |
| R-EIC-G-011 | S-EIC-G-011 | partial | pdftotext抽出で表の列が崩れる箇所は前期欄・当期欄を翌期報告書の前期欄と照合した。上記以外の章は未通読。自社開示で独立性は低い。 |
| R-EIC-G-012 | S-EIC-G-012 | partial | pdftotext抽出で表の列が崩れる箇所は前期欄・当期欄を翌期報告書の前期欄と照合した。上記以外の章は未通読。自社開示で独立性は低い。 |
| R-EIC-G-013 | S-EIC-G-013 | partial | pdftotext抽出で表の列が崩れる箇所は前期欄・当期欄を翌期報告書の前期欄と照合した。上記以外の章は未通読。自社開示で独立性は低い。 |
| R-EIC-G-014 | S-EIC-G-014 | partial | pdftotext抽出で表の列が崩れる箇所は前期欄・当期欄を翌期報告書の前期欄と照合した。上記以外の章は未通読。自社開示で独立性は低い。 |
| R-EIC-G-015 | S-EIC-G-015 | partial | pdftotext抽出で表の列が崩れる箇所は前期欄・当期欄を翌期報告書の前期欄と照合した。上記以外の章は未通読。自社開示で独立性は低い。 |
| R-EIC-G-016 | S-EIC-G-016 | partial | pdftotext抽出で表の列が崩れる箇所は前期欄・当期欄を翌期報告書の前期欄と照合した。上記以外の章は未通読。自社開示で独立性は低い。 |
| R-EIC-G-017 | S-EIC-G-017 | partial | pdftotext抽出で表の列が崩れる箇所は前期欄・当期欄を翌期報告書の前期欄と照合した。上記以外の章は未通読。自社開示で独立性は低い。 |
| R-EIC-G-018 | S-EIC-G-018 | partial | pdftotext抽出で表の列が崩れる箇所は前期欄・当期欄を翌期報告書の前期欄と照合した。上記以外の章は未通読。自社開示で独立性は低い。 |
| R-XG-001 | S-XG-001 | full | 業界平均の投入費用指数であり個社の資材・労務構成とは異なる。営業余剰を含まないため価格（受注単価）ではなくコストの代理。2024年度以降は暫定ウエイト |
| R-KANDENKO-GR-001 | S-EIC-G-018 | partial | 注記の大部分（セグメント注記以外）と事業等のリスクは未通読。自社開示で独立性は低い。半期のみ。 |
| R-KANDENKO-GR-002 | S-EIC-G-004 | partial | 財務諸表注記・役員の状況・事業等のリスクは未通読。自社開示で独立性は低い。 |
| R-KANDENKO-ER-004 | S-EIC-G-018 | partial | 半期の値で季節性がある。工種別の受注・繰越、WATTMILL等の売上区分は記載がない。監査ではなく期中レビュー対象。 |

## 主張（86）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-KANDENKO-G-001 | fact | 1944 | history | 1944年9月、電気工事業整備要綱により協立興業社他7社が統合し関東配電㈱が参加して、資本金300万円の関東電気工事株式会社が設立された（現・関電工）。 | S-KANDENKO-G-001@【沿革】p.4(support) | 設立経緯の背景（国策統合の詳細）は社史本文未読。 |
| C-KANDENKO-G-002 | fact | 1961-2022 | history,market | 1961年10月に東京証券取引所市場第二部に上場、1970年2月に市場第一部に指定され、1984年9月に商号を株式会社関電工に変更した。2022年4月にプライム市場へ移行した。 | S-KANDENKO-G-001@【沿革】p.4(support) |  |
| C-KANDENKO-G-003 | fact | 1970-1979 | history,business,technology | 1970年5月に空調管工事（現・環境設備工事）、1970年2月に土木工事、1979年7月に原子力関連工事の営業を開始した。 | S-KANDENKO-G-001@【沿革】p.4(support) |  |
| C-KANDENKO-G-004 | fact | 1973-1993 | history,young,technology | 1973年6月に総合教育センター（現・人材育成センター）を設置し、1993年7月につくば技術研究所（現・技術研究所）を設置した。 | S-KANDENKO-G-001@【沿革】p.4(support) |  |
| C-KANDENKO-G-005 | fact | 2012-2015 | history,business | 2012年10月の銚子風力開発への資本参加から発電事業を開始し、2013年に嘉麻太陽光発電、2015年に前橋バイオマス発電を設立した。 | S-KANDENKO-G-001@【沿革】p.4(support) |  |
| C-KANDENKO-G-006 | fact | 2003-2016 | history,business | 2003年に阪急電気工事（現・阪電工）、2008年に川崎設備工業（名証二部上場、現在50.1%）、2016年10月に佐藤建設工業へ資本参加した。 | S-KANDENKO-G-001@【沿革】p.4／【関係会社の状況】p.9(support) |  |
| C-KANDENKO-G-007 | fact | 2014-2017 | history,governance,business | 2014年10月に地域本部制を導入し、2015年7月に福島本部を設置した。2016〜2017年には県別のパワーテクノ各社（神奈川・埼玉・千葉・茨城・栃木・群馬・西関東・静岡）を設立した。 | S-KANDENKO-G-003@【沿革】（平成26年10月、平成27年7月）(support); S-KANDENKO-G-001@【沿革】p.4(support) |  |
| C-KANDENKO-G-008 | fact | 2025-03-31 | market,governance | 2025年3月末の大株主は東京電力パワーグリッド㈱で94,753千株（自己株式を除く発行済株式の46.35%）、上位10名で69.45%を占める。 | S-KANDENKO-G-001@【大株主の状況】(support) |  |
| C-KANDENKO-G-009 | fact | 2016-03-31 | market,history | 2016年3月末は東京電力㈱が94,753千株（46.15%）を保有し、2016年4月の持株会社移行に際し保有株を完全子会社の東京電力パワーグリッドに承継した。保有株数は2025年3月末と同数である。 | S-KANDENKO-G-003@【大株主の状況】p.30 注1(support) |  |
| C-KANDENKO-G-010 | fact | 2025-2026 | market,governance | 東京電力ホールディングス㈱と東京電力パワーグリッド㈱は有価証券報告書上「その他の関係会社」とされ、議決権被所有割合はHDが間接47.2%、PGが直接46.4%・間接0.3%である。関電工の2025年3月期・2026年3月期の連結実績で持分法投資損益は「－」である。 | S-KANDENKO-G-001@【関係会社の状況】注3 p.9／【関連当事者情報】p.103-104(support); S-KANDENKO-G-006@サマリー（参考）持分法投資損益(support) | 関電工側の開示は『その他の関係会社』区分。東京電力側が関電工を連結か持分法のどちらで扱うかは東電側資料を未確認。 |
| C-KANDENKO-G-011 | inference | 2025-2026 | market,governance | 関電工は東京電力の議決権の約46〜47%を握られる被支配側の上場会社であり、有価証券報告書の区分は『その他の関係会社』で、関電工自身が持分法投資を行う構造ではない（東電側の連結・持分法区分は未確認）。 | S-KANDENKO-G-001@【関係会社の状況】注3(support); S-KANDENKO-G-006@持分法投資損益 －(support) | 『東京電力グループとの持分法の区分』は東電の有報（連結子会社か持分法適用か）で確認する必要がある。 |
| C-KANDENKO-G-012 | fact | FY2014-FY2015 | business,market,finance | 東京電力グループ（東京電力㈱）向け売上高は連結売上高の35.7%（FY2014）、37.0%（FY2015、165,459百万円）で、当時のリスク欄は「約4割」と記載していた。 | S-KANDENKO-G-003@【業績等の概要】主要顧客／【事業等のリスク】(support) |  |
| C-KANDENKO-G-013 | fact | FY2016-FY2020 | business,finance | 東京電力グループ向け売上比率は、FY2016 36.7%、FY2017 33.7%、FY2019 29.6%、FY2020 33.0%（183,620百万円）と推移した。 | S-KANDENKO-G-004@主要顧客の記載(support); S-KANDENKO-G-005@主要顧客の記載(support) | FY2020は分母（売上）が前期比低下した年。 |
| C-KANDENKO-G-014 | fact | FY2023-FY2024 | business,market,finance | 東京電力グループ向け売上高は、FY2023 150,730百万円（25.2%）、FY2024 167,477百万円（24.9%）で、売上高の4分の1を占める。リスク欄は同じ年度に「約3割」と記載している。 | S-KANDENKO-G-001@【経営成績等の分析】p.28／連結注記（主要な顧客）p.101／【事業等のリスク】(1)(support) |  |
| C-KANDENKO-G-015 | inference | FY2015-FY2024 | business,finance,market | 東京電力グループ向け売上は金額では約1,500〜1,850億円の範囲で推移した一方、比率はFY2015の37.0%からFY2024の24.9%へ約12ポイント低下しており、比率低下は主に非東電向け売上の増加によると読める。リスク欄の『約3割』は実測（約25%）より高めの表現である。 | S-KANDENKO-G-003@主要顧客(support); S-KANDENKO-G-001@主要顧客／リスク欄(support); S-KANDENKO-G-005@主要顧客(support) | 金額はFY2015 165,459→FY2020 183,620→FY2023 150,730→FY2024 167,477（百万円）。名目値で物価調整なし。 |
| C-KANDENKO-G-016 | fact | FY2024 | business | 単体の新規受注高647,307百万円（FY2024）の内訳は、官公庁50,019、東京電力グループ159,473、民間その他437,814百万円で、工種別は屋内線・環境設備381,742、情報通信45,304、配電線128,226、工務関係92,033百万円である。 | S-KANDENKO-G-001@【受注工事高】(support) |  |
| C-KANDENKO-G-017 | fact | FY2023-FY2024 | business,finance | 東京電力グループ向け受注はFY2023の137,334百万円からFY2024の159,473百万円へ16.1%増、民間その他は393,909から437,814百万円へ11.1%増で、前年比では東電向けの伸びが上回った。配電線工事128,226百万円のうち東電グループ向けは111,906百万円（87.3%）である。 | S-KANDENKO-G-001@【受注工事高】(support) | 比率は本claimの注記から算出。 |
| C-KANDENKO-G-018 | fact | FY2024 | finance,business | FY2024の設備工事業は新規受注高733,587百万円、完成工事高660,802百万円、営業利益56,371百万円（前期比+17,373）、その他の事業は売上11,085百万円、営業利益1,955百万円である。 | S-KANDENKO-G-001@【経営成績等の分析】p.27(support) |  |
| C-KANDENKO-G-019 | fact | FY2015 | business,finance | FY2015は設備工事業の売上が4,372億円で連結売上の97.7%、その他の事業は売上104億円であり、事業構成は現在と同様に設備工事に集中している。 | S-KANDENKO-G-003@【業績等の概要】(support) |  |
| C-KANDENKO-G-020 | fact | FY2011-FY2015 | finance,history | FY2011〜FY2015の連結ROEは1.08%〜4.94%、連結経常利益は83〜171億円、営業利益はFY2014が9,388百万円、FY2015が16,416百万円であった。 | S-KANDENKO-G-003@【主要な経営指標等の推移】p.2／連結損益計算書(support) |  |
| C-KANDENKO-G-021 | fact | FY2015-FY2025 | finance | 連結売上高はFY2015の447,673百万円からFY2024の671,888百万円（+50.1%）、FY2025の742,022百万円へ、連結経常利益は17,077→59,498→84,981百万円へ増加し、ROEは4.94%（FY2015）、7.3〜8.7%（FY2020〜23）、12.08%（FY2024）、16.8%（FY2025）となった。 | S-KANDENKO-G-003@【主要な経営指標等の推移】(support); S-KANDENKO-G-001@【主要な経営指標等の推移】p.2(support); S-KANDENKO-G-006@サマリー(support) |  |
| C-KANDENKO-G-022 | fact | FY2015-FY2025 | finance | 自己資本比率は連結で47.22%（FY2015）から60.98%（FY2024）、61.4%（FY2025）に上昇し、総資産は407,681→603,220→635,618百万円となった。 | S-KANDENKO-G-003@【主要な経営指標等の推移】(support); S-KANDENKO-G-001@【主要な経営指標等の推移】(support); S-KANDENKO-G-006@サマリー(support) |  |
| C-KANDENKO-G-023 | fact | FY2024-FY2025 | finance | FY2025の連結営業活動CFは89,451百万円（FY2024は18,263）、財務活動CFは△65,636百万円（FY2024は△12,625）、期末現金は77,151百万円であった。 | S-KANDENKO-G-006@サマリー（キャッシュ・フロー）(support) | 営業CFの急増の内訳（運転資本等）は短信サマリーのみで未確認。 |
| C-KANDENKO-G-024 | fact | FY2020-FY2026(予) | finance,market | 1株当たり年間配当は単体FY2020 28円からFY2024 82円（創立80周年記念2円含む）、FY2025 124円（中間45＋期末79）となり、FY2026予想は130円である。連結配当性向はFY2025 39.8%で、中計の目標『40%程度』と近い。 | S-KANDENKO-G-001@【主要な経営指標等の推移】(2)(support); S-KANDENKO-G-006@サマリー（配当の状況）(support) |  |
| C-KANDENKO-G-025 | fact | FY2025 | finance,market | 期末自己株式数は2025年3月期の891,322株から2026年3月期の6,274,418株へ約538万株増加した（発行済株式205,288,338株は不変）。 | S-KANDENKO-G-006@サマリー（発行済株式数）(support) | 取得決議の時期・総額・目的は未確認。 |
| C-KANDENKO-G-026 | fact | FY2015-FY2024 | finance | 設備投資額（無形含む）はFY2015 5,622百万円、FY2017 13,578百万円、FY2020 7,317百万円、FY2024 15,074百万円（設備工事業13,446、その他2,062（再エネ発電設備取得中心）。セグメント間消去前）。 | S-KANDENKO-G-003@【設備投資等の概要】(support); S-KANDENKO-G-004@【設備投資等の概要】(support); S-KANDENKO-G-005@【設備投資等の概要】(support); S-KANDENKO-G-001@【設備投資等の概要】p.34(support) |  |
| C-KANDENKO-G-027 | fact | FY2015-FY2024 | technology,finance | 研究開発費はFY2015 1,093百万円、FY2017 1,217百万円、FY2020 1,522百万円、FY2024 2,728百万円で、FY2024の連結売上比は約0.41%（FY2015は約0.24%）。 | S-KANDENKO-G-003@【研究開発活動】(support); S-KANDENKO-G-004@【研究開発活動】(support); S-KANDENKO-G-005@【研究開発活動】(support); S-KANDENKO-G-001@【研究開発活動】p.33(support) | 比率は本人算出。セグメント区分なし。 |
| C-KANDENKO-G-028 | inference | FY2024-FY2025 | finance | FY2024の設備投資15,074百万円は営業利益58,326百万円の約26%、FY2025の配当総額24,920百万円はFY2025純利益63,516百万円の約39%であり、利益の配分は株主還元が設備投資を上回る規模で推移している。 | S-KANDENKO-G-001@【設備投資等の概要】／【主要な経営指標等の推移】(support); S-KANDENKO-G-006@サマリー（配当金総額）(support) | 設備投資にM&A・出資は含まれない。期ズレ（FY2024投資とFY2025配当）あり。 |
| C-KANDENKO-G-029 | fact | FY2024-FY2026 | finance,culture | 中期経営計画（2024年度開始）のスローガンは『さらにかわる。より豊かな未来をつくる』、2026年度目標は連結売上7,160億円、営業利益670億円、ROE・ROIC各10%超、配当性向40%程度、GHG（Scope1,2）2020年度比△18%で、2024年度に目標を2年前倒しで達成し数値目標を上方修正した。 | S-KANDENKO-G-001@【経営方針、経営環境及び対処すべき課題等】p.12(support) | 上方修正後の新目標数値は本有報では表で明示されておらず未確認。 |
| C-KANDENKO-G-030 | inference | FY2025 | finance | FY2025の連結売上742,022百万円・営業利益83,140百万円は、当初の2026年度目標（7,160億円・670億円）をそれぞれ約3.6%・24%上回る。 | S-KANDENKO-G-006@サマリー(support); S-KANDENKO-G-001@p.12 数値目標(support) | 当初目標との比較。上方修正後目標は未確認。 |
| C-KANDENKO-G-031 | fact | FY2026(予) | finance | 2027年3月期の会社予想は連結売上780,000百万円（+5.1%）、営業利益90,000百万円（+8.3%）、純利益65,000百万円、配当130円、単体売上674,000百万円である。 | S-KANDENKO-G-006@サマリー（業績予想）(support) |  |
| C-KANDENKO-G-032 | fact | 2000-2026 | market | 関電工株（1942.T）の月次終値は2000年12月の658円から2026年12月4日の4,985円、配当除く年率約8.1%、月次ベースの最大下落は2005年12月〜2011年10月の△64.5%である（Yahoo集約データ）。 | S-CORE-018@M-CORE-069〜072 / RUN-CORE-MARKET-001 summary.csv(support) | 株価は二次集約データで、分割・配当調整の詳細は未検証。 |
| C-KANDENKO-G-033 | fact | FY2024 | market | 5年累計の株主総利回りはFY2024で335.7%（配当込みTOPIX 213.4%）、FY2024のPERは12.92倍、年間最高株価2,849円・最低1,624円である。 | S-KANDENKO-G-001@【主要な経営指標等の推移】(2) p.3(support) |  |
| C-KANDENKO-G-034 | fact | 2025-03-31 | market,employment | 株主上位には信託口2行、外国系名義が複数、従業員持株会（5,613千株、2.74%）が含まれ、東京電力パワーグリッドを除く大口は信託口・外国名義が中心である。 | S-KANDENKO-G-001@【大株主の状況】(support) |  |
| C-KANDENKO-G-035 | fact | 2005-2025 | leaders,governance | 社長の歴代は、2005年6月に東京電力出身の山口学氏、2012年6月に社内の水江博氏（企画部長等）、2016年6月に森戸義美氏（神奈川支店長等）、2020年6月に仲摩俊男氏（北関東・北信越営業本部長等）、2025年4月に田母神博文氏（東関東営業本部長等）が就任している。 | S-KANDENKO-G-003@【役員の状況】p.31-(support); S-KANDENKO-G-001@【役員の状況】p.46-(support) | 2005年以前の社長と2012年以降の社長交代理由は未確認。 |
| C-KANDENKO-G-036 | inference | 2005-2025 | leaders,governance | 2012年以降の社長4代はいずれも社内昇進で、直前職は企画部長、または支店長・営業本部長といった営業・地域統括の職位であり、東京電力出身者が社長を務めたのは2005〜2012年である。 | S-KANDENKO-G-003@【役員の状況】(support); S-KANDENKO-G-001@【役員の状況】(support) | 少数事例（4代）で一般化できない。 |
| C-KANDENKO-G-037 | fact | 2025 | governance,leaders | 提出日現在（2025年）の役員には、東京電力HD代表執行役副社長であった文挾誠一会長（2022年入社、2023年会長）、東電エナジーパートナー常務から入社した上田裕司副社長、東電PG東京総支社長から入社した中人浩一常務、東電PG技監の経歴を持つ社外監査役の塩川和幸氏が含まれる。 | S-KANDENKO-G-001@【役員の状況】p.46-47／社外役員の状況(support) |  |
| C-KANDENKO-G-038 | fact | FY2015 | governance,leaders | FY2015の取締役にも東電出身者がおり、山口学会長、後藤清副社長（東電入社後KDDIを経て2011年入社）、野村宏専務（2013年入社）、高岡成典専務（東電PGカンパニーから出向後2015年入社）、社外監査役の山口武洋氏が確認できる（取締役20名、女性なし）。 | S-KANDENKO-G-003@【役員の状況】p.31-／社外役員(support) |  |
| C-KANDENKO-G-039 | fact | 2025 | leaders,governance | FY2024の社内昇進役員の経歴は、田母神社長が東関東営業本部長、飯田副社長が南関東・東海営業本部長、藤井専務（CRO・CSQO）が社会インフラ統轄本部配電ユニット長、榎木専務が社会インフラ統轄本部長を経ており、営業本部長と配電部門が執行トップ層の主な供給元である。 | S-KANDENKO-G-001@【役員の状況】p.46-47(support) | 役員17名の一部（取締役中心）のみの観察。 |
| C-KANDENKO-G-040 | fact | 2025 | governance | 提出日時点の役員は男性15名・女性2名（11.8%）で、社外取締役には元検事の弁護士、元日立製作所副社長（元電気学会会長）、公認会計士が含まれ、最高リスク管理責任者（CRO）と最高安全・品質管理責任者（CSQO）を専務が兼務する。 | S-KANDENKO-G-001@【役員の状況】p.46-47(support) |  |
| C-KANDENKO-G-041 | fact | 2025 | governance,technology | 提出会社の主要事業所は営業統轄本部・社会インフラ統轄本部・グリーンイノベーション本部と、東京・北関東北信越・東関東・南関東東海・西日本の各営業本部からなり、人材育成センター（牛久）と技術研究所（かすみがうら）を持つ。 | S-KANDENKO-G-001@【主要な設備の状況】(support) |  |
| C-KANDENKO-G-042 | fact | 2025 | business,technology | 連結子会社30社のうち、県別のケイテクノ・パワーテクノ各社等は電気・管工事の施工、㈱ベイテクノは設計・積算を担い、関電工は工事の一部・警備・設計積算業務をこれら関係会社に発注している。また東京電力グループへ電力（風力・バイオマス）も販売している。 | S-KANDENKO-G-001@【事業の内容】p.5(support) |  |
| C-KANDENKO-G-043 | fact | FY2023-FY2024 | business,market | 連結注記の関連当事者取引で、東京電力パワーグリッドとの電気工事の請負は118,706百万円（FY2023）から132,439百万円（FY2024）、有償支給材料の購入は48,877百万円から49,989百万円であった。 | S-KANDENKO-G-001@【関連当事者情報】p.103-104(support) | 取引条件は『市場価格等を勘案し価格交渉の上』と記載。 |
| C-KANDENKO-G-044 | fact | FY2015-FY2024 | employment,mid | 単体従業員は6,660人（FY2015）→7,856人（FY2024）、連結は8,915人→10,558人で、売上高は同期間に連結で約50%増、従業員数は連結で約18%増である。 | S-KANDENKO-G-003@【従業員の状況】(support); S-KANDENKO-G-001@【従業員の状況】p.10(support) |  |
| C-KANDENKO-G-045 | inference | FY2015-FY2024 | employment,finance,mid | 単体の売上高を単体従業員数で割ると、FY2015約59.8百万円/人、FY2024約74.2百万円/人（+24%）となり、人員増加を上回る売上増が生産性向上と外部委託（グループ会社・協力会社）の双方に支えられた可能性がある。 | S-KANDENKO-G-003@【経営指標等】(2)／従業員(support); S-KANDENKO-G-001@【経営指標等】(2)／従業員(support) | 外注比率、臨時従業員、協力会社人員は含まれない。名目値。 |
| C-KANDENKO-G-046 | fact | FY2015-FY2024 | employment,mid,senior | 提出会社の平均年間給与は5,825,100円（FY2015、平均年齢41.5歳、勤続19.7年）から9,060,371円（FY2024、42.4歳、19.5年）へ約55.5%増加した。 | S-KANDENKO-G-003@【従業員の状況】(support); S-KANDENKO-G-001@【従業員の状況】p.10(support) | 平均年間給与には賞与・基準外賃金を含む。 |
| C-KANDENKO-G-047 | fact | FY2024 | employment,culture | 提出会社の女性管理職比率は1.9%、男性育児休業取得率は37.5%、男女賃金差異は全労働者79.1%・正規79.9%・パート有期73.7%（訂正後）である。当初記載の全労働者76.1%、パート有期59.5%は訂正報告書で修正された。 | S-KANDENKO-G-002@訂正後表(support); S-KANDENKO-G-001@【従業員の状況】(4) p.11(support) | 訂正前の値を本主張に使ってはならない。 |
| C-KANDENKO-G-048 | fact | FY2023-FY2024 | employment,mid,senior | 人的資本KPIでは、女性管理職数は34人（2023年度）→42人（2024年度）で2026年度目標は63人以上、男性育休取得率は31.4%→37.5%（目標70%以上）、障がい者雇用率2.7%（目標2.8%以上）、専門資格保有者数8,395人→8,421人（目標8,550人以上）となっている。 | S-KANDENKO-G-001@【サステナビリティ】人的資本 KPI表 p.23(support) | 専門資格保有者数は延べか実人数か不明で従業員数と直接比較できない。 |
| C-KANDENKO-G-049 | fact | 2026掲載時点 | young,employment | 新入社員は茨城県牛久の人材育成センターで配属先部門・職種別の基礎研修を受けた後、各事業所に配属される。基礎研修期間は屋内線5ヶ月、環境5ヶ月、情報通信4ヶ月、架空配電6ヶ月、地中配電基礎1ヶ月、工務は導入7日＋基礎1ヶ月と掲載されている。 | S-KANDENKO-G-011@技術職研修ページ(support); S-KANDENKO-G-010@教育・研修制度(support) | 現行制度の掲載であり実際の受講実績・配属実態は未確認。 |
| C-KANDENKO-G-050 | fact | 2026掲載時点 | young,employment | 事務系社員は全職種共通の導入研修の後、営業・総務・労務・経理・調達などの部門に配属され、各職場で先輩社員によるOJTを受けるとされる。 | S-KANDENKO-G-012@事務職研修ページ(support) |  |
| C-KANDENKO-G-051 | fact | 2026掲載時点 | mid,senior,young,employment | 採用サイトのキャリアモデルとして、技術系は入社10年で大規模現場の現場代理人を担う人材となる、事務系総合職は10年目前後までに複数部署を経験して現場〜全社の視点を養う、と記載され、教育はOJT・集合研修・自己啓発の3本柱、国家資格取得は費用補助と祝金で奨励される。 | S-KANDENKO-G-010@育成モデル／教育・研修／自己啓発(support) | モデルの達成者割合・実際の昇進速度は未確認。 |
| C-KANDENKO-G-052 | fact | FY2024 | senior,technology,employment | 会社は課題として『シニア社員の活躍促進』を掲げ、特に高齢化が進む配電作業員向けに筋電位センサーで疲労軽減を定量評価するアシスト工具評価システムを開発し、熟練者と初心者の動作比較による作業効率化も検討している。 | S-KANDENKO-G-001@【経営方針】p.14／【研究開発活動】p.33(support) | 実際のシニア人員数・年齢分布・再雇用制度の実績は有報に記載なし。 |
| C-KANDENKO-G-053 | fact | FY2024 | business,employment,mid | 対処すべき課題として、業務のデジタル化・集約化による管理・間接部門から現場支援部門への要員シフト、プレハブ化・ユニット化工場の拡充、AIを活用した積算の迅速化、施工要員の拡充・最適配置、人事・賃金制度の見直し、海外人材の採用拡大を挙げている。 | S-KANDENKO-G-001@【経営方針】p.12-14(support) | 実績（要員シフト人数、プレハブ化率）は未確認。 |
| C-KANDENKO-G-054 | fact | FY2024 | technology,business | 会社は建物のエネルギー利用を見える化する自社開発EMS（中規模施設向け、クラウド、自己給電型無線センサー）を用いた脱炭素コンサルティングの事業化と、グループ会社とのシナジーによる産業空調分野への参入を方針に掲げ、グリーンイノベーション本部（東京・港区）を設置している。 | S-KANDENKO-G-001@【経営方針】p.14／【研究開発活動】p.33(support) | 事業化の収益実績は未確認（セグメント別R&D・売上の区分なし）。 |
| C-KANDENKO-G-055 | fact | FY2024 | technology,business | 防災・BCP向けに衛星通信・大型バッテリー・発電機を搭載した移動通信電源車（KANDENKO V-hub）を開発し、自治体との連携を進める方針である。 | S-KANDENKO-G-001@【研究開発活動】p.33(support) |  |
| C-KANDENKO-G-056 | fact | FY2024 | culture | 社是は『人間第一』で、経営理念は人間尊重・顧客ニーズの先取りと技術革新・自己革新による未来指向型企業の三項目。心的資本を『創立時より体現してきた最後までやり遂げる姿勢』『災害時の行動力』と定義し、『安全・品質の確保とコンプライアンスの遵守が経営の最優先事項』と明記している。 | S-KANDENKO-G-001@【経営方針】p.12,14／人的資本 p.19(support) | 自己表明であり、現場の実際の行動とは別に検証する必要がある。 |
| C-KANDENKO-G-057 | fact | FY2024 | external,culture | 事業等のリスク欄では、建設関連投資・電力設備投資の減少を第一のリスクに挙げ、建設業法・独占禁止法・労働安全衛生法等の法的規制を受けると記載している。 | S-KANDENKO-G-001@【事業等のリスク】(1)(法的規制)(support) |  |
| C-KANDENKO-G-058 | fact | 2013-2014 | external,history,culture,supplement,governance | 2013年12月に公正取引委員会は東京電力発注工事に関する独占禁止法違反で関電工と子会社TLCに排除措置命令・課徴金納付命令を出し、2014年4月に国土交通省が建設業法に基づき民間工事を対象に関電工60日（2014-04-25〜06-23）、TLC30日の営業停止を命じたとされる（二次情報、課徴金額は未確認）。 | S-KANDENKO-G-013@本文要約（WebFetch抽出）(support); S-KANDENKO-G-014@取得不能(context) | 一次資料未確認のため暫定扱い。第102期有報にはgrep該当なし。 |
| C-KANDENKO-G-059 | inference | 2013-2016 | history,governance,culture,finance | 独占禁止法違反と営業停止の時期（2013-12〜2014-06）と、地域本部制の導入（2014-10）、FY2015の経常利益の急増（10,336→17,077百万円、+65%）は近接しているが、これらが因果関係にあるかは本証拠では判定できない（コンプライアンス・構造改革・受注環境の改善が競合説明）。 | S-KANDENKO-G-003@【沿革】【経営指標】(support); S-KANDENKO-G-013@再発防止策欄(context) | 因果ではなく時期の近接。 |
| C-KANDENKO-G-060 | fact | 2021-2022 | external,employment,supplement,culture | 2022年3月の参議院国土交通委員会で、電力総連電工部会（関電工を始め電気工事会社10社の労組で構成）が昨年8〜10月に実施した工期基準の調査（3,300件余りの回答）について、工期基準を『よく知っている』と答えた割合が14.5%、『聞いたことはある』が63.6%であり、電気工事会社の仕事は電力関係約35%、一般（ビル等）約65%との発言があった。 | S-KANDENKO-G-007@浜野喜史議員発言(support) | 関電工単体の回答ではなく10社の合算の可能性。調査原本は未確認。電力関係35%という比率は当社単体の実績（東電約25%）とは別。 |
| C-KANDENKO-G-061 | fact | 2014 | external,supplement,governance | 2014年4月の衆議院経済産業委員会で、東京電力の廣瀬直己参考人は、除染等の労務費割増しについて、元請が関電工など東電グループ企業であっても他社と変わらず末端労働者まで行き渡ることをチェックしたいと答えた。 | S-KANDENKO-G-008@塩川鉄也議員・廣瀬参考人発言(support) | 前後の質疑・実際の賃上げ状況は未確認。 |
| C-KANDENKO-G-062 | fact | 2017 | supplement,external | 2017年3月の衆議院環境委員会で、議員が関電工が主体とされる事業（トーセンとの共同出資）について市民から訴えられていると発言した。 | S-KANDENKO-G-009@福田昭夫議員発言(context) | 事案の内容・結果は未確認。信頼性は低い。 |
| C-KANDENKO-G-063 | fact | 1944-1994 | history,supplement | 1944〜1994年を対象とする『関電工50年史』（1996年、関電工発行）が存在する（CiNii書誌）。本文は未読で、創業期〜1994年の詳細は本研究で未確認である。 | S-KANDENKO-G-015@CiNii書誌(support) | 本文未読。 |
| C-KANDENKO-G-064 | fact | FY2024 | employment | 連結会社の労使関係について有価証券報告書には『特に記載すべき事項はない』と記載されている。一方、国会答弁では関電工の労組を含む10社の労組が電力総連電工部会を構成していると言及された。 | S-KANDENKO-G-001@【従業員の状況】(3) p.10(support); S-KANDENKO-G-007@浜野議員発言(support) |  |
| C-KANDENKO-G-065 | interpretation | FY2024 | business | FY2024の有報で、東京電力グループ向け受注の約87%が配電線工事、民間その他の受注では屋内線・環境設備工事が342,829百万円と大半を占め、事業は『電力会社向けの配電線・送配電関連』と『民間建築設備（屋内線・環境設備）』の二本柱に整理できる。 | S-KANDENKO-G-001@【受注工事高】(support) | 工種別の利益率は開示なし。 |
| C-EIC-G-001 | fact | FY2004〜FY2014 | customer_concentration,out_of_sample | 東京電力向け連結売上比率は、FY2004 42.7%、FY2005 44.8%、FY2006 45.6%、FY2007 41.6%、FY2008 40.0%、FY2009 41.5%、FY2010 44.3%、FY2011 39.8%、FY2012 42.8%、FY2013 37.8%、FY2014 35.7%で、金額はFY2010の205,083百万円からFY2014の155,986百万円へ約24%減少した（各期「主要な相手先別の販売実績」、当期欄）。 | S-EIC-G-001@主要な相手先別の販売実績（連結）当期欄(support); S-EIC-G-002@主要な相手先別の販売実績（連結）当期欄(support); S-EIC-G-003@主要な相手先別の販売実績（連結）当期欄(support); S-EIC-G-004@主要な相手先別の販売実績（連結）当期欄(support); S-EIC-G-005@主要な相手先別の販売実績（連結）当期欄(support); S-EIC-G-006@主要な相手先別の販売実績（連結）当期欄(support); S-EIC-G-007@主要な相手先別の販売実績（連結）当期欄(support); S-EIC-G-008@主要な相手先別の販売実績（連結）当期欄(support); S-EIC-G-009@主要な相手先別の販売実績（連結）当期欄(support); S-EIC-G-010@主要な相手先別の販売実績（連結）当期欄(support) | FY2015まで相手先は東京電力㈱単体表記（2016年4月以降は東京電力グループ）。FY2007は第95期の前期欄。 |
| C-EIC-G-002 | fact | FY2004〜FY2014 | profitability,out_of_sample | 連結営業利益はFY2004 10,109、FY2005 10,741、FY2006 4,350、FY2007 6,457、FY2008 8,858、FY2009 9,477、FY2010 10,735、FY2011 8,034、FY2012 7,364、FY2013 8,284、FY2014 9,388百万円で、営業利益率は1.0%（FY2006）〜2.5%（FY2005）に留まった。 | S-EIC-G-001@連結損益計算書（営業利益）(support); S-EIC-G-002@連結損益計算書（営業利益）(support); S-EIC-G-003@連結損益計算書（営業利益）(support); S-EIC-G-004@連結損益計算書（営業利益）(support); S-EIC-G-005@連結損益計算書（営業利益）(support); S-EIC-G-006@連結損益計算書（営業利益）(support); S-EIC-G-007@連結損益計算書（営業利益）(support); S-EIC-G-008@連結損益計算書（営業利益）(support); S-EIC-G-009@連結損益計算書（営業利益）(support); S-EIC-G-010@連結損益計算書（営業利益）(support) | 営業利益率は本タスクの算術（営業利益/連結売上）。 |
| C-EIC-G-003 | fact | FY2020〜FY2025 | accounting_regime,customer_concentration | FY2021に収益認識会計基準を適用し、有償支給取引の収益を純額（請負金額から有償支給材料代を控除）に変更した結果、連結売上高が44,464百万円減少した（損益への影響なし）。関連当事者注記の東京電力パワーグリッドからの有償支給材料の購入はFY2020 34,003、FY2021 42,578、FY2022 43,036、FY2023 48,877、FY2024 49,989、FY2025 50,572百万円である。 | S-EIC-G-014@会計方針の変更（有償支給取引に係る収益認識）／経営成績の概況(support); S-KANDENKO-G-005@関連当事者情報（当連結会計年度）(support); S-EIC-G-015@関連当事者情報(support); S-EIC-G-016@関連当事者情報(support); S-KANDENKO-G-001@関連当事者情報(support); S-EIC-G-017@関連当事者情報(support) | 純額化された額のうち東電PG向け取引に帰属する額は開示されない（有償支給材料購入額で代理）。 |
| C-EIC-G-004 | inference | FY2015〜FY2025 | accounting_regime,customer_concentration,RUN-EIC-G-01 | FY2021以降の東電向け売上と連結売上に東電PGの有償支給材料購入額を加えて総額近似すると、東電向け比率はFY2024で30.1%（報告値24.9%）、FY2025で29.2%（報告値24.4%）となり、FY2015（37.0%）からの低下12.0ptのうち約5.2ptは会計基準変更による。東電向け取引は総額近似でFY2015 165,459→FY2024 217,466百万円（+31%）と増加しており、「金額は横ばい・比率低下は非東電売上の増加」とする読み（C-KANDENKO-G-015）は会計要因を除くと過大である。 | S-EIC-G-014@会計方針の変更(support); S-EIC-G-017@関連当事者情報・主要な相手先別(support); S-KANDENKO-G-001@主要な相手先別・関連当事者情報(support) | 有償支給材料購入額＝純額化額という仮定に依存（FY2021は全体の純額化44,464に対し東電PG分42,578）。RUN-EIC-G-01。 |
| C-EIC-G-005 | fact | FY2014〜FY2015 | counterexample,profitability | FY2015は東京電力向け比率が35.7%から37.0%へ上昇（+1.3pt、金額155,986→165,459百万円）した一方、連結営業利益は9,388→16,416百万円（営業利益率2.15→3.67%、+1.52pt）へ急増した。 | S-KANDENKO-G-003@主要な相手先別の販売実績（前期・当期）／連結損益計算書(support) | 同年は独禁法事案・営業停止（2013-14）の後の年であり、他要因が重なる。 |
| C-EIC-G-006 | fact | 2025-04〜2026-09 | counterexample,out_of_sample | 2026年4–9月（未使用期間）の東京電力グループ向け売上は94,204百万円で連結売上351,534百万円の26.8%（前年同期87,369/340,638＝25.6%）に上昇し、営業利益は37,900→43,920百万円（営業利益率11.1→12.5%）に増加した。 | S-EIC-G-018@セグメント情報（東京電力グループ向け売上）・中間連結損益計算書(support) | 半期のみ。比率・利益率は本タスクの算術。経営成績の概況の文中値（942億3千8百万円）とセグメント表値（94,204）に差がある。 |
| C-EIC-G-007 | fact | 2026-01〜2026-03 | ownership,capital_allocation,regime_change | 東京電力パワーグリッドは2026年2月に保有する関電工株式の売出しを実施し、保有は94,753千株から68,596千株（34.46%）に低下した。関電工は2026年1月29日の取締役会決議に基づき2026年2月2日にToSTNeT-3で自己株式5,392,700株（29,999百万円）を取得し、関連当事者注記はこれを東京電力パワーグリッドとの取引として記載している。FY2025の財務CFは自己株式取得30,001百万円と配当20,644百万円を含む。 | S-EIC-G-017@経営方針（本年2月の売出し）／【大株主の状況】／【自己株式の取得等の状況】／関連当事者情報／連結CF計算書(support) | 売出しの株数内訳（引受人分）は本タスクでは未確認。 |
| C-EIC-G-008 | inference | FY2004〜FY2025 | capital_allocation,RUN-EIC-G-02 | 連結CF計算書の累計では、FY2004–FY2014の有形固定資産取得50,908百万円に対し配当27,599百万円、FY2015–FY2024は同95,620百万円に対し配当55,771百万円で、この間に重要な自己株式取得はない（還元/設備投資≈0.54–0.58）。FY2025のみ還元50,645百万円が設備投資15,781百万円を上回るが、東電PGからの自己株式取得を除けば配当20,644百万円で1.31倍である。 | S-EIC-G-017@連結CF計算書(support); S-KANDENKO-G-001@連結CF計算書(support); S-EIC-G-009@連結CF計算書(support) | 研究開発費・M&A・人件費は集計外。各年の値はRUN-EIC-G-02の入力CSVに出典文書名を付記。 |
| C-EIC-G-009 | fact | 2004-06〜2026-06 | governance,out_of_sample | 社長は平井貞雄（1999–2003、東京電力出身）、尾崎之孝（2003–2005、同）、山口学（2005–2012、同）と東電出身が続き、2012年6月以降は社内昇進者（水江博・森戸義美・仲摩俊男・田母神博文）に替わった。会長はFY2004–FY2025の各期とも東電出身者で、FY2025報告書（2026年6月）では文挾誠一会長（元東電HD代表執行役副社長）が2026年6月総会議案でも再任対象、東電出身の上田裕司取締役は再任されない予定である。 | S-EIC-G-001@【役員の状況】(support); S-EIC-G-006@【役員の状況】(support); S-EIC-G-007@【役員の状況】(support); S-EIC-G-017@【役員の状況】／コーポレート・ガバナンスの概要（総会議案注記）(support) | 2026年2月10日提出の代表取締役の異動に関する臨時報告書の本文は未読。 |
| C-EIC-G-010 | fact | FY2004〜FY2025 | personnel | 提出会社の従業員は5,916人（FY2004）→6,604人（FY2014）→7,856人（FY2024）→8,110人（FY2025）、平均年齢39.2→41.9→42.4→42.4歳、平均年間給与は6,808千円（FY2004）→7,431千円（FY2010）→5,728千円（FY2014）→9,060千円（FY2024）→10,123千円（FY2025）であった。 | S-EIC-G-001@【従業員の状況】提出会社(support); S-EIC-G-006@【従業員の状況】(support); S-EIC-G-010@【従業員の状況】(support); S-KANDENKO-G-001@【従業員の状況】(support); S-EIC-G-017@【従業員の状況】(support) | FY2007は欠測。給与は賞与・基準外賃金を含む。 |
| C-EIC-G-011 | fact | FY2004〜FY2025 | personnel,subcontracting | 提出会社の完成工事原価に占める外注費の比率は、FY2004 44.9%、FY2005 45.9%、FY2012 40.4%、FY2016–17 43.1%、FY2019–20 39.9%、FY2021 44.4%、FY2025 41.0%で、売上拡大期（FY2017→FY2020、FY2023→FY2025）に上昇していない。 | S-EIC-G-001@完成工事原価報告書(support); S-EIC-G-008@完成工事原価報告書(support); S-EIC-G-013@完成工事原価報告書(support); S-EIC-G-014@完成工事原価報告書(support); S-EIC-G-017@完成工事原価報告書(support) | FY2021の上昇は有償支給材料の純額化で材料費が減った影響を含む。グループ会社への発注と外部協力会社の区分はない。 |
| C-EIC-G-012 | inference | FY2004〜FY2025 | personnel,RUN-EIC-G-03 | 形成に未使用のFY2004→FY2014は単体人員+11.6%に対し連結売上+1.3%（連結売上/連結人員は55.7→49.4百万円）で人員は需要に先行して増え、FY2014→FY2024は+19.0%対+53.9%で人員が売上に遅れた。給与変化率は連結売上/単体人員の変化率と同年ρ=0.71・1年遅れρ=0.66（営業利益率変化とはρ=0.37）、外注費比率の変化は売上成長率と逆相関（ρ=−0.31）である。 | S-EIC-G-001@【従業員の状況】・主要指標(support); S-EIC-G-010@【従業員の状況】・主要指標(support); S-KANDENKO-G-001@【従業員の状況】・主要指標(support) | n=15–20の年次順位相関で、共通要因（業績連動賞与）を排除できない。RUN-EIC-G-03。 |
| C-EIC-G-013 | inference | FY2004〜FY2025 | RUN-EIC-G-01,customer_concentration | 東電向け比率の変化と営業利益率の変化の順位相関は、未使用期間FY2005–FY2014で同年ρ=−0.31・翌年ρ=−0.41（n=10、有意水準に届かず）、FY2016–FY2025（FY2021除く）で+0.12・+0.31と逆符号である。比率が上昇した8年度のうちFY2005・FY2009・FY2010・FY2015で利益率も上昇した。 | S-EIC-G-009@主要な相手先別・連結損益計算書(support); S-EIC-G-017@主要な相手先別・連結損益計算書(support) | 年次少標本。FY2021は会計基準変更で除外。RUN-EIC-G-01。 |
| C-EIC-G-014 | inference | FY2004〜FY2024 | customer_concentration,RUN-EIC-G-04 | 東電向け比率の低下は期間で経路が異なる：FY2004→FY2014（42.7→35.7%）は東電向け売上の減少（Δln=−0.166、分母寄与7%）が主因、FY2015→FY2024（総額近似37.0→30.1%）は東電向け売上が増えつつ連結売上がより速く増えた分母主導である。 | S-EIC-G-001@主要な相手先別(support); S-EIC-G-010@主要な相手先別(support); S-KANDENKO-G-001@主要な相手先別(support) | RUN-EIC-G-04。2011–14年の東電向け減少の原因（東電の調達削減）は本タスクでは東電側資料を未確認。 |
| C-EIC-G-015 | fact | FY2004〜FY2025 | rd | 研究開発費はFY2004 972百万円、FY2010 841百万円、FY2025 3,327百万円（連結売上の約0.45%）である。 | S-EIC-G-001@【研究開発活動】(support); S-EIC-G-006@【研究開発活動】(support); S-EIC-G-017@【研究開発活動】(support) | 売上比は本タスクの算術。 |
| C-KANDENKO-GR-001 | fact | FY2004〜FY2008 | personnel,out_of_sample,history | 連結従業員数はFY2004 7,550人、FY2005 7,546人、FY2006 7,676人、FY2007 7,893人、FY2008 8,513人、提出会社はFY2007 6,165人（FY2004 5,916人→FY2008 6,323人）である。FY2008の連結+620人の主な理由は新たに2社を連結の範囲に含めたことで、2008年4月に公開買付けで川崎設備工業㈱（名証二部上場、議決権50.1%）を子会社化している。 | S-EIC-G-004@【主要な経営指標等の推移】(1)(2) 従業員数（第91〜95期）／【従業員の状況】(1) 注2／【沿革】平成20年4月(support) | FY2008に連結へ加わった2社の内訳別人数は本タスクで未集計。臨時従業員は外数で含めない。 |
| C-KANDENKO-GR-002 | fact | 2026-04〜2026-09（前年同期比較） | finance,latest,out_of_sample | 2026年4–9月の連結売上高は351,534百万円（前年同期340,638）、営業利益43,920百万円（同37,900）、経常利益45,043百万円、親会社株主に帰属する中間純利益29,090百万円である。設備工事業の新規受注高は500,741百万円（前年同期比+55,272）、完成工事高346,601百万円、セグメント利益42,524百万円で、本文は東京電力グループへの売上高を942億3千8百万円（前年同期比+68億5千3百万円）と記載する。 | S-EIC-G-018@【経営成績等の状況の概要】②経営成績（p.5）／中間連結損益計算書(support) | 半期のみで季節性がある。本文の東電グループ向け売上（94,238）とセグメント表の値（94,204、C-EIC-G-006）には34百万円の差がある。 |
| C-KANDENKO-GR-003 | fact | 2026-04〜2026-09 | capital_allocation,latest,out_of_sample | 2026年4–9月の中間連結キャッシュ・フロー計算書では、営業活動によるCFが51,433百万円（前年同期33,808）、有形固定資産の取得による支出6,817百万円、投資有価証券の取得4,286百万円、配当金の支払15,722百万円で、自己株式の取得の行はない。2026年9月30日の自己株式は6,269,500株（発行済株式総数の3.05%）、中間期末の現金及び現金同等物は97,120百万円である。 | S-EIC-G-018@中間連結キャッシュ・フロー計算書（p.12前後）／【株式等の状況】②自己株式等(support) | 下期の自己株式取得の有無は未確認（2026年12月時点の取締役会決議は本タスクで未調査）。 |
| C-KANDENKO-GR-004 | fact | 2026-09-30 | ownership,governance,latest | 2026年9月30日現在の大株主は東京電力パワーグリッド㈱68,596千株（自己株式を除く発行済株式の34.46%）、日本マスタートラスト信託銀行（信託口）8.12%で、関電工グループ従業員持株会は4,718千株（2.37%）である。半期報告書の「役員の状況」は「該当事項なし」で、前事業年度の有価証券報告書提出後に役員の異動はない。 | S-EIC-G-018@【大株主の状況】（2026年9月30日現在）／２【役員の状況】（p.7）(support) | 「該当事項なし」は有報記載後の異動がないことを示すのみで、2026年6月総会で議案どおり選任されたかは有報（S-EIC-G-017）記載の議案と合わせた推論。 |
| C-KANDENKO-GR-005 | inference | FY2004〜FY2010, 2026H1 | RUN-KANDENKO-GR-01,out_of_sample | RUN-KANDENKO-GR-01：共通仮説の作成者が使っていない期間で、(a) FY2005–FY2010の建築工事費デフレーター上昇率は最大+2.8%（FY2008）で、営業利益率変化との相関は2年遅れでr=−0.65（n=4）、FY2006（デフレーター+2.0%）に営業利益率は2.46→0.96%へ1.5pt低下した。(b) FY2004→FY2007の内部成長期は連結人員+4.5%・提出会社+4.2%（対数差0.044・0.041）で弾性0.93、川崎設備工業を連結したFY2008は連結+7.9%・提出会社+2.6%であった。(c) 2026年4–9月は有形固定資産取得/売上1.9 | S-EIC-G-004@【主要な経営指標等の推移】従業員数・売上高(support); S-XG-001@建築総合（2020年度基準）年度次(support); S-EIC-G-018@中間連結CF計算書／自己株式等(support); S-KANDENKO-G-006@サマリー（配当予想・業績予想・発行済株式数）(support) | 年次少標本（n=4〜6）で統計的判断はできない。FY2006の利益率低下の原因は未確認。配当性向は会社予想値と期中株数からの概算。 |
| C-KANDENKO-GR-006 | interpretation | FY2015〜FY2025 | customer_concentration,accounting_regime | 有価証券報告書の事業等のリスク欄が東京電力グループ向けを「約3割」と記載する一方で報告値は24.9%（FY2024）であることを、W1は「実測より高めの表現」と読んだ（C-KANDENKO-G-015）。しかし有償支給材料を総額に戻した近似値は30.1%（FY2024）で（C-EIC-G-004）、リスク欄の「約3割」は取引総額ベースの依存度と整合する。表現の保守性ではなく会計上の純額表示との差と読む方が少ない仮定で説明できる。 | S-KANDENKO-G-001@【事業等のリスク】(1)／主要な相手先別の販売実績／関連当事者情報(support); S-EIC-G-014@会計方針の変更（有償支給取引）(support) | 会社がリスク欄の比率をどの基準で記載したかは開示されておらず、解釈にとどまる。 |

## 数値（305）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-069 | share_price_first_available_monthly_close | 2000-12-31 | 658.0 | JPY | listed share (ticker 1942.T) | S-CORE-018@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-070 | share_price_latest_monthly_close | 2026-12-04 | 4985.0 | JPY | listed share (ticker 1942.T) | S-CORE-018@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-071 | share_price_max_drawdown_monthly | 2005-12-31→2011-10-31 | -0.6464 | ratio | listed share (ticker 1942.T) | S-CORE-018@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-072 | share_price_cagr_ex_dividend | 2000-12-31〜2026-12-04 | 0.0812 | ratio/yr | listed share (ticker 1942.T) | S-CORE-018@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-KANDENKO-G-001 | consolidated_net_sales | FY2011 (2011-04-01〜2012-03-31) | 441786 | 百万円 | 連結 | S-KANDENKO-G-003@p.2 【主要な経営指標等の推移】(1) | J-GAAP・原値・名目 |
| M-KANDENKO-G-002 | consolidated_net_sales | FY2012 (2012-04-01〜2013-03-31) | 447741 | 百万円 | 連結 | S-KANDENKO-G-003@p.2 【主要な経営指標等の推移】(1) | J-GAAP・原値・名目 |
| M-KANDENKO-G-003 | consolidated_net_sales | FY2013 (2013-04-01〜2014-03-31) | 437930 | 百万円 | 連結 | S-KANDENKO-G-003@p.2 【主要な経営指標等の推移】(1) | J-GAAP・原値・名目 |
| M-KANDENKO-G-004 | consolidated_net_sales | FY2014 (2014-04-01〜2015-03-31) | 436682 | 百万円 | 連結 | S-KANDENKO-G-003@p.2 【主要な経営指標等の推移】(1) | J-GAAP・原値・名目 |
| M-KANDENKO-G-005 | consolidated_net_sales | FY2015 (2015-04-01〜2016-03-31) | 447673 | 百万円 | 連結 | S-KANDENKO-G-003@p.2 【主要な経営指標等の推移】(1) | J-GAAP・原値・名目 |
| M-KANDENKO-G-006 | consolidated_ordinary_income | FY2011 (2011-04-01〜2012-03-31) | 9070 | 百万円 | 連結 | S-KANDENKO-G-003@p.2 【主要な経営指標等の推移】(1) | J-GAAP・原値・名目 |
| M-KANDENKO-G-007 | consolidated_ordinary_income | FY2012 (2012-04-01〜2013-03-31) | 8301 | 百万円 | 連結 | S-KANDENKO-G-003@p.2 【主要な経営指標等の推移】(1) | J-GAAP・原値・名目 |
| M-KANDENKO-G-008 | consolidated_ordinary_income | FY2013 (2013-04-01〜2014-03-31) | 9089 | 百万円 | 連結 | S-KANDENKO-G-003@p.2 【主要な経営指標等の推移】(1) | J-GAAP・原値・名目 |
| M-KANDENKO-G-009 | consolidated_ordinary_income | FY2014 (2014-04-01〜2015-03-31) | 10336 | 百万円 | 連結 | S-KANDENKO-G-003@p.2 【主要な経営指標等の推移】(1) | J-GAAP・原値・名目 |
| M-KANDENKO-G-010 | consolidated_ordinary_income | FY2015 (2015-04-01〜2016-03-31) | 17077 | 百万円 | 連結 | S-KANDENKO-G-003@p.2 【主要な経営指標等の推移】(1) | J-GAAP・原値・名目 |
| M-KANDENKO-G-011 | consolidated_net_sales | FY2017 (2017-04-01〜2018-03-31) | 507205 | 百万円 | 連結 | S-KANDENKO-G-004@【主要な経営指標等の推移】(1) | J-GAAP・原値・名目 |
| M-KANDENKO-G-012 | consolidated_net_sales | FY2019 (2019-04-01〜2020-03-31) | 616143 | 百万円 | 連結 | S-KANDENKO-G-005@【主要な経営指標等の推移】(1) | J-GAAP・原値・名目 |
| M-KANDENKO-G-013 | consolidated_net_sales | FY2023 (2023-04-01〜2024-03-31) | 598427 | 百万円 | 連結 | S-KANDENKO-G-001@p.2 【主要な経営指標等の推移】(1) | J-GAAP・原値・名目 |
| M-KANDENKO-G-014 | consolidated_net_sales | FY2024 (2024-04-01〜2025-03-31) | 671888 | 百万円 | 連結 | S-KANDENKO-G-001@p.2 【主要な経営指標等の推移】(1) | J-GAAP・原値・名目 |
| M-KANDENKO-G-015 | consolidated_ordinary_income | FY2023 (2023-04-01〜2024-03-31) | 42648 | 百万円 | 連結 | S-KANDENKO-G-001@p.2 | J-GAAP・原値・名目 |
| M-KANDENKO-G-016 | consolidated_ordinary_income | FY2024 (2024-04-01〜2025-03-31) | 59498 | 百万円 | 連結 | S-KANDENKO-G-001@p.2 | J-GAAP・原値・名目 |
| M-KANDENKO-G-017 | consolidated_net_sales | FY2025 (2025-04-01〜2026-03-31) | 742022 | 百万円 | 連結 | S-KANDENKO-G-006@サマリー | J-GAAP・原値・名目 |
| M-KANDENKO-G-018 | consolidated_operating_income | FY2025 (2025-04-01〜2026-03-31) | 83140 | 百万円 | 連結 | S-KANDENKO-G-006@サマリー | J-GAAP・原値・名目 |
| M-KANDENKO-G-019 | consolidated_operating_income | FY2024 (2024-04-01〜2025-03-31) | 58326 | 百万円 | 連結 | S-KANDENKO-G-001@p.13 当期の経営成績 | J-GAAP・原値・名目 |
| M-KANDENKO-G-020 | consolidated_operating_income | FY2015 (2015-04-01〜2016-03-31) | 16416 | 百万円 | 連結 | S-KANDENKO-G-003@連結損益計算書 | J-GAAP・原値・名目（営業利益行） |
| M-KANDENKO-G-021 | consolidated_operating_income | FY2014 (2014-04-01〜2015-03-31) | 9388 | 百万円 | 連結 | S-KANDENKO-G-003@連結損益計算書 | J-GAAP・原値・名目 |
| M-KANDENKO-G-022 | consolidated_net_income_attrib_parent | FY2025 (2025-04-01〜2026-03-31) | 63516 | 百万円 | 連結 | S-KANDENKO-G-006@サマリー | J-GAAP・原値・名目 |
| M-KANDENKO-G-023 | consolidated_net_income_attrib_parent | FY2024 (2024-04-01〜2025-03-31) | 42380 | 百万円 | 連結 | S-KANDENKO-G-001@p.2 | J-GAAP・原値・名目 |
| M-KANDENKO-G-024 | consolidated_net_income_attrib_parent | FY2015 (2015-04-01〜2016-03-31) | 9412 | 百万円 | 連結 | S-KANDENKO-G-003@p.2 | J-GAAP・原値・名目 |
| M-KANDENKO-G-025 | roe | FY2015 (2015-04-01〜2016-03-31) | 4.94 | % | 連結 | S-KANDENKO-G-003@p.2 | J-GAAP・原値・名目 |
| M-KANDENKO-G-026 | roe | FY2024 (2024-04-01〜2025-03-31) | 12.08 | % | 連結 | S-KANDENKO-G-001@p.2 | J-GAAP・原値・名目 |
| M-KANDENKO-G-027 | roe | FY2025 (2025-04-01〜2026-03-31) | 16.8 | % | 連結 | S-KANDENKO-G-006@サマリー | J-GAAP・原値・名目 |
| M-KANDENKO-G-028 | equity_ratio | FY2015 (2015-04-01〜2016-03-31) | 47.22 | % | 連結 | S-KANDENKO-G-003@p.2 | J-GAAP・原値・名目 |
| M-KANDENKO-G-029 | equity_ratio | FY2025 (2025-04-01〜2026-03-31) | 61.4 | % | 連結 | S-KANDENKO-G-006@サマリー | J-GAAP・原値・名目 |
| M-KANDENKO-G-030 | total_assets | FY2025 (2025-04-01〜2026-03-31) | 635618 | 百万円 | 連結 | S-KANDENKO-G-006@サマリー | J-GAAP・原値・名目 |
| M-KANDENKO-G-031 | operating_cash_flow | FY2025 (2025-04-01〜2026-03-31) | 89451 | 百万円 | 連結 | S-KANDENKO-G-006@サマリー | J-GAAP・原値・名目 |
| M-KANDENKO-G-032 | operating_cash_flow | FY2024 (2024-04-01〜2025-03-31) | 18263 | 百万円 | 連結 | S-KANDENKO-G-001@p.2 | J-GAAP・原値・名目 |
| M-KANDENKO-G-033 | financing_cash_flow | FY2025 (2025-04-01〜2026-03-31) | -65636 | 百万円 | 連結 | S-KANDENKO-G-006@サマリー | J-GAAP・原値・名目 |
| M-KANDENKO-G-034 | capex_incl_intangibles | FY2015 (2015-04-01〜2016-03-31) | 5622 | 百万円 | 連結 | S-KANDENKO-G-003@【設備投資等の概要】 | J-GAAP・原値・名目 |
| M-KANDENKO-G-035 | capex_incl_intangibles | FY2017 (2017-04-01〜2018-03-31) | 13578 | 百万円 | 連結 | S-KANDENKO-G-004@【設備投資等の概要】 | J-GAAP・原値・名目 |
| M-KANDENKO-G-036 | capex_incl_intangibles | FY2020 (2020-04-01〜2021-03-31) | 7317 | 百万円 | 連結 | S-KANDENKO-G-005@【設備投資等の概要】 | J-GAAP・原値・名目 |
| M-KANDENKO-G-037 | capex_incl_intangibles | FY2024 (2024-04-01〜2025-03-31) | 15074 | 百万円 | 連結 | S-KANDENKO-G-001@p.34 【設備投資等の概要】 | J-GAAP・原値・名目 |
| M-KANDENKO-G-038 | rd_expense | FY2015 (2015-04-01〜2016-03-31) | 1093 | 百万円 | 連結 | S-KANDENKO-G-003@【研究開発活動】 | J-GAAP・原値・名目 |
| M-KANDENKO-G-039 | rd_expense | FY2017 (2017-04-01〜2018-03-31) | 1217 | 百万円 | 連結 | S-KANDENKO-G-004@【研究開発活動】 | J-GAAP・原値・名目 |
| M-KANDENKO-G-040 | rd_expense | FY2020 (2020-04-01〜2021-03-31) | 1522 | 百万円 | 連結 | S-KANDENKO-G-005@【研究開発活動】 | J-GAAP・原値・名目 |
| M-KANDENKO-G-041 | rd_expense | FY2024 (2024-04-01〜2025-03-31) | 2728 | 百万円 | 連結 | S-KANDENKO-G-001@【研究開発活動】 | J-GAAP・原値・名目 |
| M-KANDENKO-G-042 | dividend_per_share | FY2020 (2020-04-01〜2021-03-31) | 28 | 円 | 単体（1株当たり） | S-KANDENKO-G-001@p.3 (2) | J-GAAP・原値・名目 |
| M-KANDENKO-G-043 | dividend_per_share | FY2024 (2024-04-01〜2025-03-31) | 82 | 円 | 単体（1株当たり） | S-KANDENKO-G-001@p.3 (2) | うち創立80周年記念2円含む |
| M-KANDENKO-G-044 | dividend_per_share | FY2025 (2025-04-01〜2026-03-31) | 124 | 円 | 単体（1株当たり） | S-KANDENKO-G-006@サマリー（配当） | 中間45＋期末79 |
| M-KANDENKO-G-045 | dividend_payout_ratio | FY2025 (2025-04-01〜2026-03-31) | 39.8 | % | 連結 | S-KANDENKO-G-006@サマリー（配当） | J-GAAP・原値・名目 |
| M-KANDENKO-G-046 | treasury_shares_end | FY2025 (2025-04-01〜2026-03-31) | 6274418 | 株 | 単体（提出会社） | S-KANDENKO-G-006@サマリー（株式数） | 期末自己株式数 |
| M-KANDENKO-G-047 | tepco_group_sales_ratio | FY2015 (2015-04-01〜2016-03-31) | 37.0 | % | 連結 | S-KANDENKO-G-003@主要顧客 | J-GAAP・原値・名目（東京電力㈱） |
| M-KANDENKO-G-048 | tepco_group_sales_ratio | FY2017 (2017-04-01〜2018-03-31) | 33.7 | % | 連結 | S-KANDENKO-G-004@主要顧客 | J-GAAP・原値・名目 |
| M-KANDENKO-G-049 | tepco_group_sales_ratio | FY2019 (2019-04-01〜2020-03-31) | 29.6 | % | 連結 | S-KANDENKO-G-005@主要顧客 | J-GAAP・原値・名目 |
| M-KANDENKO-G-050 | tepco_group_sales_ratio | FY2020 (2020-04-01〜2021-03-31) | 33.0 | % | 連結 | S-KANDENKO-G-005@主要顧客 | J-GAAP・原値・名目 |
| M-KANDENKO-G-051 | tepco_group_sales_ratio | FY2024 (2024-04-01〜2025-03-31) | 24.9 | % | 連結 | S-KANDENKO-G-001@p.28 | J-GAAP・原値・名目 |
| M-KANDENKO-G-052 | tepco_group_sales_amount | FY2015 (2015-04-01〜2016-03-31) | 165459 | 百万円 | 連結 | S-KANDENKO-G-003@主要顧客 | J-GAAP・原値・名目 |
| M-KANDENKO-G-053 | tepco_group_sales_amount | FY2020 (2020-04-01〜2021-03-31) | 183620 | 百万円 | 連結 | S-KANDENKO-G-005@主要顧客 | J-GAAP・原値・名目 |
| M-KANDENKO-G-054 | tepco_group_sales_amount | FY2024 (2024-04-01〜2025-03-31) | 167477 | 百万円 | 連結 | S-KANDENKO-G-001@p.28 | J-GAAP・原値・名目 |
| M-KANDENKO-G-055 | tepco_pg_shareholding_ratio | 2025-03-31 | 46.35 | % | 提出会社（議決権ベース株主） | S-KANDENKO-G-001@【大株主の状況】 | 自己株式除く発行済株式に対する割合 |
| M-KANDENKO-G-056 | tepco_shareholding_ratio | 2016-03-31 | 46.15 | % | 提出会社 | S-KANDENKO-G-003@p.30 【大株主の状況】 | 発行済株式総数に対する割合 |
| M-KANDENKO-G-057 | top10_shareholders_ratio | 2025-03-31 | 69.45 | % | 提出会社 | S-KANDENKO-G-001@【大株主の状況】 | 自己株式除く |
| M-KANDENKO-G-058 | order_received_total | FY2024 (2024-04-01〜2025-03-31) | 647307 | 百万円 | 単体 | S-KANDENKO-G-001@【受注工事高】 | J-GAAP・原値・名目 |
| M-KANDENKO-G-059 | order_received_tepco_group | FY2024 (2024-04-01〜2025-03-31) | 159473 | 百万円 | 単体 | S-KANDENKO-G-001@【受注工事高】 | J-GAAP・原値・名目 |
| M-KANDENKO-G-060 | order_received_tepco_group | FY2023 (2023-04-01〜2024-03-31) | 137334 | 百万円 | 単体 | S-KANDENKO-G-001@【受注工事高】 | J-GAAP・原値・名目 |
| M-KANDENKO-G-061 | order_received_government | FY2024 (2024-04-01〜2025-03-31) | 50019 | 百万円 | 単体 | S-KANDENKO-G-001@【受注工事高】 | J-GAAP・原値・名目 |
| M-KANDENKO-G-062 | order_received_distribution_lines | FY2024 (2024-04-01〜2025-03-31) | 128226 | 百万円 | 単体 | S-KANDENKO-G-001@【受注工事高】 | J-GAAP・原値・名目 |
| M-KANDENKO-G-063 | segment_operating_income_facility_work | FY2024 (2024-04-01〜2025-03-31) | 56371 | 百万円 | セグメント（設備工事業） | S-KANDENKO-G-001@p.27 | J-GAAP・原値・名目 |
| M-KANDENKO-G-064 | employees_consolidated | 2016-03-31 | 8915 | 人 | 連結 | S-KANDENKO-G-003@【従業員の状況】 | 就業人員 |
| M-KANDENKO-G-065 | employees_consolidated | 2025-03-31 | 10558 | 人 | 連結 | S-KANDENKO-G-001@p.10 | 就業人員 |
| M-KANDENKO-G-066 | employees_parent | 2016-03-31 | 6660 | 人 | 単体 | S-KANDENKO-G-003@【従業員の状況】 | 就業人員 |
| M-KANDENKO-G-067 | employees_parent | 2025-03-31 | 7856 | 人 | 単体 | S-KANDENKO-G-001@p.10 | 就業人員 |
| M-KANDENKO-G-068 | average_age | 2016-03-31 | 41.5 | 歳 | 単体 | S-KANDENKO-G-003@【従業員の状況】 |  |
| M-KANDENKO-G-069 | average_age | 2025-03-31 | 42.4 | 歳 | 単体 | S-KANDENKO-G-001@p.10 |  |
| M-KANDENKO-G-070 | average_tenure | 2016-03-31 | 19.7 | 年 | 単体 | S-KANDENKO-G-003@【従業員の状況】 |  |
| M-KANDENKO-G-071 | average_tenure | 2025-03-31 | 19.5 | 年 | 単体 | S-KANDENKO-G-001@p.10 |  |
| M-KANDENKO-G-072 | average_annual_salary | 2016-03-31 | 5825.1 | 千円 | 単体 | S-KANDENKO-G-003@【従業員の状況】 | 賞与・基準外賃金含む・名目 |
| M-KANDENKO-G-073 | average_annual_salary | 2025-03-31 | 9060.371 | 千円 | 単体 | S-KANDENKO-G-001@p.10 | 賞与・基準外賃金含む・名目 |
| M-KANDENKO-G-074 | female_manager_ratio | FY2024 (2024-04-01〜2025-03-31) | 1.9 | % | 単体 | S-KANDENKO-G-002@訂正後表 | 女活法ベース |
| M-KANDENKO-G-075 | female_manager_count | FY2024 (2024-04-01〜2025-03-31) | 42 | 人 | 単体 | S-KANDENKO-G-001@p.23 人的資本KPI | 目標63人以上（2026年度） |
| M-KANDENKO-G-076 | male_childcare_leave_rate | FY2024 (2024-04-01〜2025-03-31) | 37.5 | % | 単体 | S-KANDENKO-G-002@訂正後表 | 育児・介護休業法施行規則ベース |
| M-KANDENKO-G-077 | gender_pay_ratio_all_workers | FY2024 (2024-04-01〜2025-03-31) | 79.1 | % | 単体 | S-KANDENKO-G-002@訂正後表 | 訂正後。訂正前76.1 |
| M-KANDENKO-G-078 | gender_pay_ratio_part_fixedterm | FY2024 (2024-04-01〜2025-03-31) | 73.7 | % | 単体 | S-KANDENKO-G-002@訂正後表 | 訂正後。訂正前59.5 |
| M-KANDENKO-G-079 | professional_qualification_holders | FY2024 (2024-04-01〜2025-03-31) | 8421 | 人 | 単体（推定） | S-KANDENKO-G-001@p.23 人的資本KPI | 延べ／実人数不明。目標8,550人 |
| M-KANDENKO-G-080 | tsr_5yr_index | FY2024 (2024-04-01〜2025-03-31) | 335.7 | % | 単体 | S-KANDENKO-G-001@p.3 (2) | 5年前=100、配当込みTOPIXは213.4 |
| M-KANDENKO-G-081 | diet_survey_recognition_of_period_standard | 2021-08〜2021-10 | 14.5 | % | 電力総連電工部会10社（回答3,300件余） | S-KANDENKO-G-007@浜野議員発言 | 議員引用の組合調査。『よく知っている』割合 |
| M-EIC-G-001 | tepco_group_sales_amount | FY2004 (2004-04-01〜2005-03-31) | 184081 | 百万円 | 連結 | S-EIC-G-001@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-002 | tepco_group_sales_ratio | FY2004 (2004-04-01〜2005-03-31) | 42.7 | % | 連結 | S-EIC-G-001@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-003 | consolidated_operating_income | FY2004 (2004-04-01〜2005-03-31) | 10109 | 百万円 | 連結 | S-EIC-G-001@連結損益計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-004 | consolidated_net_sales | FY2004 (2004-04-01〜2005-03-31) | 430906 | 百万円 | 連結 | S-EIC-G-001@主要な経営指標等の推移（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-005 | operating_cash_flow | FY2004 (2004-04-01〜2005-03-31) | 20292 | 百万円 | 連結 | S-EIC-G-001@連結キャッシュ・フロー計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-006 | ppe_acquisition_cash | FY2004 (2004-04-01〜2005-03-31) | 3841 | 百万円 | 連結 | S-EIC-G-001@連結CF計算書 有形固定資産の取得による支出（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-007 | dividends_paid_cash | FY2004 (2004-04-01〜2005-03-31) | 2446 | 百万円 | 連結 | S-EIC-G-001@連結CF計算書 配当金の支払額（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-008 | employees_parent | FY2004 (2004-04-01〜2005-03-31) | 5916 | 人 | 提出会社 | S-EIC-G-001@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-009 | average_annual_salary | FY2004 (2004-04-01〜2005-03-31) | 6807.6 | 千円 | 提出会社 | S-EIC-G-001@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-010 | average_age | FY2004 (2004-04-01〜2005-03-31) | 39.2 | 歳 | 提出会社 | S-EIC-G-001@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-011 | subcontract_cost_ratio_of_completed_work_cost | FY2004 (2004-04-01〜2005-03-31) | 44.9 | % | 提出会社 | S-EIC-G-001@完成工事原価報告書 外注費（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-012 | tepco_group_sales_amount | FY2005 (2005-04-01〜2006-03-31) | 195974 | 百万円 | 連結 | S-EIC-G-002@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-013 | tepco_group_sales_ratio | FY2005 (2005-04-01〜2006-03-31) | 44.8 | % | 連結 | S-EIC-G-002@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-014 | consolidated_operating_income | FY2005 (2005-04-01〜2006-03-31) | 10741 | 百万円 | 連結 | S-EIC-G-002@連結損益計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-015 | consolidated_net_sales | FY2005 (2005-04-01〜2006-03-31) | 436979 | 百万円 | 連結 | S-EIC-G-002@主要な経営指標等の推移（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-016 | operating_cash_flow | FY2005 (2005-04-01〜2006-03-31) | 15924 | 百万円 | 連結 | S-EIC-G-002@連結キャッシュ・フロー計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-017 | ppe_acquisition_cash | FY2005 (2005-04-01〜2006-03-31) | 5791 | 百万円 | 連結 | S-EIC-G-002@連結CF計算書 有形固定資産の取得による支出（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-018 | dividends_paid_cash | FY2005 (2005-04-01〜2006-03-31) | 2253 | 百万円 | 連結 | S-EIC-G-002@連結CF計算書 配当金の支払額（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-019 | employees_parent | FY2005 (2005-04-01〜2006-03-31) | 5919 | 人 | 提出会社 | S-EIC-G-002@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-020 | average_annual_salary | FY2005 (2005-04-01〜2006-03-31) | 7106.5 | 千円 | 提出会社 | S-EIC-G-002@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-021 | average_age | FY2005 (2005-04-01〜2006-03-31) | 39 | 歳 | 提出会社 | S-EIC-G-002@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-022 | subcontract_cost_ratio_of_completed_work_cost | FY2005 (2005-04-01〜2006-03-31) | 45.9 | % | 提出会社 | S-EIC-G-002@完成工事原価報告書 外注費（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-023 | tepco_group_sales_amount | FY2006 (2006-04-01〜2007-03-31) | 206274 | 百万円 | 連結 | S-EIC-G-003@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-024 | tepco_group_sales_ratio | FY2006 (2006-04-01〜2007-03-31) | 45.6 | % | 連結 | S-EIC-G-003@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-025 | consolidated_operating_income | FY2006 (2006-04-01〜2007-03-31) | 4350 | 百万円 | 連結 | S-EIC-G-003@連結損益計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-026 | consolidated_net_sales | FY2006 (2006-04-01〜2007-03-31) | 452645 | 百万円 | 連結 | S-EIC-G-003@主要な経営指標等の推移（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-027 | operating_cash_flow | FY2006 (2006-04-01〜2007-03-31) | -13008 | 百万円 | 連結 | S-EIC-G-003@連結キャッシュ・フロー計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-028 | ppe_acquisition_cash | FY2006 (2006-04-01〜2007-03-31) | 4440 | 百万円 | 連結 | S-EIC-G-003@連結CF計算書 有形固定資産の取得による支出（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-029 | dividends_paid_cash | FY2006 (2006-04-01〜2007-03-31) | 2457 | 百万円 | 連結 | S-EIC-G-003@連結CF計算書 配当金の支払額（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-030 | employees_parent | FY2006 (2006-04-01〜2007-03-31) | 5987 | 人 | 提出会社 | S-EIC-G-003@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-031 | average_annual_salary | FY2006 (2006-04-01〜2007-03-31) | 7302 | 千円 | 提出会社 | S-EIC-G-003@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-032 | average_age | FY2006 (2006-04-01〜2007-03-31) | 39.9 | 歳 | 提出会社 | S-EIC-G-003@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-033 | subcontract_cost_ratio_of_completed_work_cost | FY2006 (2006-04-01〜2007-03-31) | 44.1 | % | 提出会社 | S-EIC-G-003@完成工事原価報告書 外注費（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-034 | tepco_group_sales_amount | FY2007 (2007-04-01〜2008-03-31) | 194731 | 百万円 | 連結 | S-EIC-G-004@主要な相手先別の販売実績（前期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-035 | tepco_group_sales_ratio | FY2007 (2007-04-01〜2008-03-31) | 41.6 | % | 連結 | S-EIC-G-004@主要な相手先別の販売実績（前期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-036 | consolidated_operating_income | FY2007 (2007-04-01〜2008-03-31) | 6457 | 百万円 | 連結 | S-EIC-G-004@連結損益計算書（前期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-037 | consolidated_net_sales | FY2007 (2007-04-01〜2008-03-31) | 468608 | 百万円 | 連結 | S-EIC-G-004@主要な経営指標等の推移（前期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-038 | operating_cash_flow | FY2007 (2007-04-01〜2008-03-31) | 23153 | 百万円 | 連結 | S-EIC-G-004@連結キャッシュ・フロー計算書（前期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-039 | ppe_acquisition_cash | FY2007 (2007-04-01〜2008-03-31) | 4250 | 百万円 | 連結 | S-EIC-G-004@連結CF計算書 有形固定資産の取得による支出（前期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-040 | dividends_paid_cash | FY2007 (2007-04-01〜2008-03-31) | 2456 | 百万円 | 連結 | S-EIC-G-004@連結CF計算書 配当金の支払額（前期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-041 | subcontract_cost_ratio_of_completed_work_cost | FY2007 (2007-04-01〜2008-03-31) | 43 | % | 提出会社 | S-EIC-G-004@完成工事原価報告書 外注費（前期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-042 | tepco_group_sales_amount | FY2008 (2008-04-01〜2009-03-31) | 189298 | 百万円 | 連結 | S-EIC-G-004@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-043 | tepco_group_sales_ratio | FY2008 (2008-04-01〜2009-03-31) | 40 | % | 連結 | S-EIC-G-004@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-044 | consolidated_operating_income | FY2008 (2008-04-01〜2009-03-31) | 8858 | 百万円 | 連結 | S-EIC-G-004@連結損益計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-045 | consolidated_net_sales | FY2008 (2008-04-01〜2009-03-31) | 473804 | 百万円 | 連結 | S-EIC-G-004@主要な経営指標等の推移（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-046 | operating_cash_flow | FY2008 (2008-04-01〜2009-03-31) | 16947 | 百万円 | 連結 | S-EIC-G-004@連結キャッシュ・フロー計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-047 | ppe_acquisition_cash | FY2008 (2008-04-01〜2009-03-31) | 4384 | 百万円 | 連結 | S-EIC-G-004@連結CF計算書 有形固定資産の取得による支出（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-048 | dividends_paid_cash | FY2008 (2008-04-01〜2009-03-31) | 2455 | 百万円 | 連結 | S-EIC-G-004@連結CF計算書 配当金の支払額（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-049 | employees_parent | FY2008 (2008-04-01〜2009-03-31) | 6323 | 人 | 提出会社 | S-EIC-G-004@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-050 | average_annual_salary | FY2008 (2008-04-01〜2009-03-31) | 7301.5 | 千円 | 提出会社 | S-EIC-G-004@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-051 | average_age | FY2008 (2008-04-01〜2009-03-31) | 40.4 | 歳 | 提出会社 | S-EIC-G-004@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-052 | subcontract_cost_ratio_of_completed_work_cost | FY2008 (2008-04-01〜2009-03-31) | 43.1 | % | 提出会社 | S-EIC-G-004@完成工事原価報告書 外注費（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-053 | tepco_group_sales_amount | FY2009 (2009-04-01〜2010-03-31) | 188381 | 百万円 | 連結 | S-EIC-G-005@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-054 | tepco_group_sales_ratio | FY2009 (2009-04-01〜2010-03-31) | 41.5 | % | 連結 | S-EIC-G-005@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-055 | consolidated_operating_income | FY2009 (2009-04-01〜2010-03-31) | 9477 | 百万円 | 連結 | S-EIC-G-005@連結損益計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-056 | consolidated_net_sales | FY2009 (2009-04-01〜2010-03-31) | 453623 | 百万円 | 連結 | S-EIC-G-005@主要な経営指標等の推移（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-057 | operating_cash_flow | FY2009 (2009-04-01〜2010-03-31) | 12236 | 百万円 | 連結 | S-EIC-G-005@連結キャッシュ・フロー計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-058 | ppe_acquisition_cash | FY2009 (2009-04-01〜2010-03-31) | 4165 | 百万円 | 連結 | S-EIC-G-005@連結CF計算書 有形固定資産の取得による支出（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-059 | dividends_paid_cash | FY2009 (2009-04-01〜2010-03-31) | 2863 | 百万円 | 連結 | S-EIC-G-005@連結CF計算書 配当金の支払額（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-060 | employees_parent | FY2009 (2009-04-01〜2010-03-31) | 6390 | 人 | 提出会社 | S-EIC-G-005@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-061 | average_annual_salary | FY2009 (2009-04-01〜2010-03-31) | 7337.4 | 千円 | 提出会社 | S-EIC-G-005@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-062 | average_age | FY2009 (2009-04-01〜2010-03-31) | 40.6 | 歳 | 提出会社 | S-EIC-G-005@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-063 | subcontract_cost_ratio_of_completed_work_cost | FY2009 (2009-04-01〜2010-03-31) | 43.8 | % | 提出会社 | S-EIC-G-005@完成工事原価報告書 外注費（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-064 | tepco_group_sales_amount | FY2010 (2010-04-01〜2011-03-31) | 205083 | 百万円 | 連結 | S-EIC-G-006@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-065 | tepco_group_sales_ratio | FY2010 (2010-04-01〜2011-03-31) | 44.3 | % | 連結 | S-EIC-G-006@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-066 | consolidated_operating_income | FY2010 (2010-04-01〜2011-03-31) | 10735 | 百万円 | 連結 | S-EIC-G-006@連結損益計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-067 | consolidated_net_sales | FY2010 (2010-04-01〜2011-03-31) | 462482 | 百万円 | 連結 | S-EIC-G-006@主要な経営指標等の推移（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-068 | operating_cash_flow | FY2010 (2010-04-01〜2011-03-31) | 10257 | 百万円 | 連結 | S-EIC-G-006@連結キャッシュ・フロー計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-069 | ppe_acquisition_cash | FY2010 (2010-04-01〜2011-03-31) | 4180 | 百万円 | 連結 | S-EIC-G-006@連結CF計算書 有形固定資産の取得による支出（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-070 | dividends_paid_cash | FY2010 (2010-04-01〜2011-03-31) | 2453 | 百万円 | 連結 | S-EIC-G-006@連結CF計算書 配当金の支払額（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-071 | employees_parent | FY2010 (2010-04-01〜2011-03-31) | 6451 | 人 | 提出会社 | S-EIC-G-006@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-072 | average_annual_salary | FY2010 (2010-04-01〜2011-03-31) | 7431.3 | 千円 | 提出会社 | S-EIC-G-006@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-073 | average_age | FY2010 (2010-04-01〜2011-03-31) | 40.9 | 歳 | 提出会社 | S-EIC-G-006@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-074 | subcontract_cost_ratio_of_completed_work_cost | FY2010 (2010-04-01〜2011-03-31) | 42.3 | % | 提出会社 | S-EIC-G-006@完成工事原価報告書 外注費（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-075 | tepco_group_sales_amount | FY2011 (2011-04-01〜2012-03-31) | 176012 | 百万円 | 連結 | S-EIC-G-007@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-076 | tepco_group_sales_ratio | FY2011 (2011-04-01〜2012-03-31) | 39.8 | % | 連結 | S-EIC-G-007@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-077 | consolidated_operating_income | FY2011 (2011-04-01〜2012-03-31) | 8034 | 百万円 | 連結 | S-EIC-G-007@連結損益計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-078 | consolidated_net_sales | FY2011 (2011-04-01〜2012-03-31) | 441786 | 百万円 | 連結 | S-EIC-G-007@主要な経営指標等の推移（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-079 | operating_cash_flow | FY2011 (2011-04-01〜2012-03-31) | 13035 | 百万円 | 連結 | S-EIC-G-007@連結キャッシュ・フロー計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-080 | ppe_acquisition_cash | FY2011 (2011-04-01〜2012-03-31) | 1802 | 百万円 | 連結 | S-EIC-G-007@連結CF計算書 有形固定資産の取得による支出（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-081 | dividends_paid_cash | FY2011 (2011-04-01〜2012-03-31) | 2452 | 百万円 | 連結 | S-EIC-G-007@連結CF計算書 配当金の支払額（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-082 | employees_parent | FY2011 (2011-04-01〜2012-03-31) | 6477 | 人 | 提出会社 | S-EIC-G-007@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-083 | average_annual_salary | FY2011 (2011-04-01〜2012-03-31) | 6957.3 | 千円 | 提出会社 | S-EIC-G-007@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-084 | average_age | FY2011 (2011-04-01〜2012-03-31) | 41 | 歳 | 提出会社 | S-EIC-G-007@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-085 | subcontract_cost_ratio_of_completed_work_cost | FY2011 (2011-04-01〜2012-03-31) | 41.4 | % | 提出会社 | S-EIC-G-007@完成工事原価報告書 外注費（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-086 | tepco_group_sales_amount | FY2012 (2012-04-01〜2013-03-31) | 191459 | 百万円 | 連結 | S-EIC-G-008@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-087 | tepco_group_sales_ratio | FY2012 (2012-04-01〜2013-03-31) | 42.8 | % | 連結 | S-EIC-G-008@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-088 | consolidated_operating_income | FY2012 (2012-04-01〜2013-03-31) | 7364 | 百万円 | 連結 | S-EIC-G-008@連結損益計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-089 | consolidated_net_sales | FY2012 (2012-04-01〜2013-03-31) | 447741 | 百万円 | 連結 | S-EIC-G-008@主要な経営指標等の推移（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-090 | operating_cash_flow | FY2012 (2012-04-01〜2013-03-31) | 15401 | 百万円 | 連結 | S-EIC-G-008@連結キャッシュ・フロー計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-091 | ppe_acquisition_cash | FY2012 (2012-04-01〜2013-03-31) | 3702 | 百万円 | 連結 | S-EIC-G-008@連結CF計算書 有形固定資産の取得による支出（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-092 | dividends_paid_cash | FY2012 (2012-04-01〜2013-03-31) | 2452 | 百万円 | 連結 | S-EIC-G-008@連結CF計算書 配当金の支払額（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-093 | employees_parent | FY2012 (2012-04-01〜2013-03-31) | 6504 | 人 | 提出会社 | S-EIC-G-008@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-094 | average_annual_salary | FY2012 (2012-04-01〜2013-03-31) | 6769.6 | 千円 | 提出会社 | S-EIC-G-008@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-095 | average_age | FY2012 (2012-04-01〜2013-03-31) | 40.8 | 歳 | 提出会社 | S-EIC-G-008@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-096 | subcontract_cost_ratio_of_completed_work_cost | FY2012 (2012-04-01〜2013-03-31) | 40.4 | % | 提出会社 | S-EIC-G-008@完成工事原価報告書 外注費（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-097 | tepco_group_sales_amount | FY2013 (2013-04-01〜2014-03-31) | 165452 | 百万円 | 連結 | S-EIC-G-009@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-098 | tepco_group_sales_ratio | FY2013 (2013-04-01〜2014-03-31) | 37.8 | % | 連結 | S-EIC-G-009@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-099 | consolidated_operating_income | FY2013 (2013-04-01〜2014-03-31) | 8284 | 百万円 | 連結 | S-EIC-G-009@連結損益計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-100 | consolidated_net_sales | FY2013 (2013-04-01〜2014-03-31) | 437930 | 百万円 | 連結 | S-EIC-G-009@主要な経営指標等の推移（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-101 | operating_cash_flow | FY2013 (2013-04-01〜2014-03-31) | -2218 | 百万円 | 連結 | S-EIC-G-009@連結キャッシュ・フロー計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-102 | ppe_acquisition_cash | FY2013 (2013-04-01〜2014-03-31) | 6963 | 百万円 | 連結 | S-EIC-G-009@連結CF計算書 有形固定資産の取得による支出（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-103 | dividends_paid_cash | FY2013 (2013-04-01〜2014-03-31) | 2452 | 百万円 | 連結 | S-EIC-G-009@連結CF計算書 配当金の支払額（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-104 | employees_parent | FY2013 (2013-04-01〜2014-03-31) | 6599 | 人 | 提出会社 | S-EIC-G-009@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-105 | average_annual_salary | FY2013 (2013-04-01〜2014-03-31) | 5783.9 | 千円 | 提出会社 | S-EIC-G-009@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-106 | average_age | FY2013 (2013-04-01〜2014-03-31) | 41.2 | 歳 | 提出会社 | S-EIC-G-009@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-107 | subcontract_cost_ratio_of_completed_work_cost | FY2013 (2013-04-01〜2014-03-31) | 42.3 | % | 提出会社 | S-EIC-G-009@完成工事原価報告書 外注費（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-108 | tepco_group_sales_amount | FY2014 (2014-04-01〜2015-03-31) | 155986 | 百万円 | 連結 | S-EIC-G-010@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-109 | tepco_group_sales_ratio | FY2014 (2014-04-01〜2015-03-31) | 35.7 | % | 連結 | S-EIC-G-010@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-110 | consolidated_operating_income | FY2014 (2014-04-01〜2015-03-31) | 9388 | 百万円 | 連結 | S-EIC-G-010@連結損益計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-111 | consolidated_net_sales | FY2014 (2014-04-01〜2015-03-31) | 436682 | 百万円 | 連結 | S-EIC-G-010@主要な経営指標等の推移（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-112 | operating_cash_flow | FY2014 (2014-04-01〜2015-03-31) | 2921 | 百万円 | 連結 | S-EIC-G-010@連結キャッシュ・フロー計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-113 | ppe_acquisition_cash | FY2014 (2014-04-01〜2015-03-31) | 7390 | 百万円 | 連結 | S-EIC-G-010@連結CF計算書 有形固定資産の取得による支出（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-114 | dividends_paid_cash | FY2014 (2014-04-01〜2015-03-31) | 2860 | 百万円 | 連結 | S-EIC-G-010@連結CF計算書 配当金の支払額（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-115 | employees_parent | FY2014 (2014-04-01〜2015-03-31) | 6604 | 人 | 提出会社 | S-EIC-G-010@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-116 | average_annual_salary | FY2014 (2014-04-01〜2015-03-31) | 5728.4 | 千円 | 提出会社 | S-EIC-G-010@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-117 | average_age | FY2014 (2014-04-01〜2015-03-31) | 41.9 | 歳 | 提出会社 | S-EIC-G-010@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-118 | subcontract_cost_ratio_of_completed_work_cost | FY2014 (2014-04-01〜2015-03-31) | 41.1 | % | 提出会社 | S-EIC-G-010@完成工事原価報告書 外注費（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-119 | tepco_group_sales_amount | FY2016 (2016-04-01〜2017-03-31) | 172871 | 百万円 | 連結 | S-EIC-G-011@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-120 | tepco_group_sales_ratio | FY2016 (2016-04-01〜2017-03-31) | 36.7 | % | 連結 | S-EIC-G-011@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-121 | consolidated_operating_income | FY2016 (2016-04-01〜2017-03-31) | 26397 | 百万円 | 連結 | S-EIC-G-011@連結損益計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-122 | consolidated_net_sales | FY2016 (2016-04-01〜2017-03-31) | 470943 | 百万円 | 連結 | S-EIC-G-011@主要な経営指標等の推移（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-123 | operating_cash_flow | FY2016 (2016-04-01〜2017-03-31) | 6751 | 百万円 | 連結 | S-EIC-G-011@連結キャッシュ・フロー計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-124 | ppe_acquisition_cash | FY2016 (2016-04-01〜2017-03-31) | 7290 | 百万円 | 連結 | S-EIC-G-011@連結CF計算書 有形固定資産の取得による支出（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-125 | dividends_paid_cash | FY2016 (2016-04-01〜2017-03-31) | 3268 | 百万円 | 連結 | S-EIC-G-011@連結CF計算書 配当金の支払額（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-126 | employees_parent | FY2016 (2016-04-01〜2017-03-31) | 6729 | 人 | 提出会社 | S-EIC-G-011@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-127 | average_annual_salary | FY2016 (2016-04-01〜2017-03-31) | 5943.4 | 千円 | 提出会社 | S-EIC-G-011@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-128 | average_age | FY2016 (2016-04-01〜2017-03-31) | 41.5 | 歳 | 提出会社 | S-EIC-G-011@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-129 | subcontract_cost_ratio_of_completed_work_cost | FY2016 (2016-04-01〜2017-03-31) | 43.1 | % | 提出会社 | S-EIC-G-011@完成工事原価報告書 外注費（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-130 | tepco_group_sales_amount | FY2018 (2018-04-01〜2019-03-31) | 172851 | 百万円 | 連結 | S-EIC-G-012@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-131 | tepco_group_sales_ratio | FY2018 (2018-04-01〜2019-03-31) | 30.7 | % | 連結 | S-EIC-G-012@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-132 | consolidated_operating_income | FY2018 (2018-04-01〜2019-03-31) | 30012 | 百万円 | 連結 | S-EIC-G-012@連結損益計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-133 | consolidated_net_sales | FY2018 (2018-04-01〜2019-03-31) | 563550 | 百万円 | 連結 | S-EIC-G-012@主要な経営指標等の推移（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-134 | operating_cash_flow | FY2018 (2018-04-01〜2019-03-31) | 28251 | 百万円 | 連結 | S-EIC-G-012@連結キャッシュ・フロー計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-135 | ppe_acquisition_cash | FY2018 (2018-04-01〜2019-03-31) | 8660 | 百万円 | 連結 | S-EIC-G-012@連結CF計算書 有形固定資産の取得による支出（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-136 | dividends_paid_cash | FY2018 (2018-04-01〜2019-03-31) | 5106 | 百万円 | 連結 | S-EIC-G-012@連結CF計算書 配当金の支払額（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-137 | employees_parent | FY2018 (2018-04-01〜2019-03-31) | 7202 | 人 | 提出会社 | S-EIC-G-012@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-138 | average_annual_salary | FY2018 (2018-04-01〜2019-03-31) | 7411.1 | 千円 | 提出会社 | S-EIC-G-012@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-139 | average_age | FY2018 (2018-04-01〜2019-03-31) | 41.5 | 歳 | 提出会社 | S-EIC-G-012@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-140 | subcontract_cost_ratio_of_completed_work_cost | FY2018 (2018-04-01〜2019-03-31) | 40.5 | % | 提出会社 | S-EIC-G-012@完成工事原価報告書 外注費（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-141 | tepco_group_sales_amount | FY2019 (2019-04-01〜2020-03-31) | 182471 | 百万円 | 連結 | S-EIC-G-013@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-142 | tepco_group_sales_ratio | FY2019 (2019-04-01〜2020-03-31) | 29.6 | % | 連結 | S-EIC-G-013@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-143 | consolidated_operating_income | FY2019 (2019-04-01〜2020-03-31) | 34693 | 百万円 | 連結 | S-EIC-G-013@連結損益計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-144 | consolidated_net_sales | FY2019 (2019-04-01〜2020-03-31) | 616143 | 百万円 | 連結 | S-EIC-G-013@主要な経営指標等の推移（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-145 | operating_cash_flow | FY2019 (2019-04-01〜2020-03-31) | 29155 | 百万円 | 連結 | S-EIC-G-013@連結キャッシュ・フロー計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-146 | ppe_acquisition_cash | FY2019 (2019-04-01〜2020-03-31) | 10570 | 百万円 | 連結 | S-EIC-G-013@連結CF計算書 有形固定資産の取得による支出（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-147 | dividends_paid_cash | FY2019 (2019-04-01〜2020-03-31) | 5719 | 百万円 | 連結 | S-EIC-G-013@連結CF計算書 配当金の支払額（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-148 | employees_parent | FY2019 (2019-04-01〜2020-03-31) | 7350 | 人 | 提出会社 | S-EIC-G-013@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-149 | average_annual_salary | FY2019 (2019-04-01〜2020-03-31) | 7644.6 | 千円 | 提出会社 | S-EIC-G-013@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-150 | average_age | FY2019 (2019-04-01〜2020-03-31) | 41.6 | 歳 | 提出会社 | S-EIC-G-013@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-151 | subcontract_cost_ratio_of_completed_work_cost | FY2019 (2019-04-01〜2020-03-31) | 39.9 | % | 提出会社 | S-EIC-G-013@完成工事原価報告書 外注費（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-152 | tepco_group_sales_amount | FY2021 (2021-04-01〜2022-03-31) | 131840 | 百万円 | 連結 | S-EIC-G-014@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-153 | tepco_group_sales_ratio | FY2021 (2021-04-01〜2022-03-31) | 26.6 | % | 連結 | S-EIC-G-014@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-154 | consolidated_operating_income | FY2021 (2021-04-01〜2022-03-31) | 30643 | 百万円 | 連結 | S-EIC-G-014@連結損益計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-155 | consolidated_net_sales | FY2021 (2021-04-01〜2022-03-31) | 495567 | 百万円 | 連結 | S-EIC-G-014@主要な経営指標等の推移（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-156 | operating_cash_flow | FY2021 (2021-04-01〜2022-03-31) | 27150 | 百万円 | 連結 | S-EIC-G-014@連結キャッシュ・フロー計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-157 | ppe_acquisition_cash | FY2021 (2021-04-01〜2022-03-31) | 7241 | 百万円 | 連結 | S-EIC-G-014@連結CF計算書 有形固定資産の取得による支出（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-158 | dividends_paid_cash | FY2021 (2021-04-01〜2022-03-31) | 5719 | 百万円 | 連結 | S-EIC-G-014@連結CF計算書 配当金の支払額（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-159 | employees_parent | FY2021 (2021-04-01〜2022-03-31) | 7619 | 人 | 提出会社 | S-EIC-G-014@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-160 | average_annual_salary | FY2021 (2021-04-01〜2022-03-31) | 7451.8 | 千円 | 提出会社 | S-EIC-G-014@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-161 | average_age | FY2021 (2021-04-01〜2022-03-31) | 41.9 | 歳 | 提出会社 | S-EIC-G-014@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-162 | subcontract_cost_ratio_of_completed_work_cost | FY2021 (2021-04-01〜2022-03-31) | 44.4 | % | 提出会社 | S-EIC-G-014@完成工事原価報告書 外注費（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-163 | tepco_group_sales_amount | FY2022 (2022-04-01〜2023-03-31) | 145962 | 百万円 | 連結 | S-EIC-G-015@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-164 | tepco_group_sales_ratio | FY2022 (2022-04-01〜2023-03-31) | 27 | % | 連結 | S-EIC-G-015@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-165 | consolidated_operating_income | FY2022 (2022-04-01〜2023-03-31) | 32748 | 百万円 | 連結 | S-EIC-G-015@連結損益計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-166 | consolidated_net_sales | FY2022 (2022-04-01〜2023-03-31) | 541579 | 百万円 | 連結 | S-EIC-G-015@主要な経営指標等の推移（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-167 | operating_cash_flow | FY2022 (2022-04-01〜2023-03-31) | 7455 | 百万円 | 連結 | S-EIC-G-015@連結キャッシュ・フロー計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-168 | ppe_acquisition_cash | FY2022 (2022-04-01〜2023-03-31) | 5460 | 百万円 | 連結 | S-EIC-G-015@連結CF計算書 有形固定資産の取得による支出（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-169 | dividends_paid_cash | FY2022 (2022-04-01〜2023-03-31) | 5925 | 百万円 | 連結 | S-EIC-G-015@連結CF計算書 配当金の支払額（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-170 | employees_parent | FY2022 (2022-04-01〜2023-03-31) | 7682 | 人 | 提出会社 | S-EIC-G-015@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-171 | average_annual_salary | FY2022 (2022-04-01〜2023-03-31) | 7479.9 | 千円 | 提出会社 | S-EIC-G-015@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-172 | average_age | FY2022 (2022-04-01〜2023-03-31) | 42.1 | 歳 | 提出会社 | S-EIC-G-015@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-173 | subcontract_cost_ratio_of_completed_work_cost | FY2022 (2022-04-01〜2023-03-31) | 43.5 | % | 提出会社 | S-EIC-G-015@完成工事原価報告書 外注費（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-174 | tepco_group_sales_amount | FY2023 (2023-04-01〜2024-03-31) | 150730 | 百万円 | 連結 | S-EIC-G-016@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-175 | tepco_group_sales_ratio | FY2023 (2023-04-01〜2024-03-31) | 25.2 | % | 連結 | S-EIC-G-016@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-176 | consolidated_operating_income | FY2023 (2023-04-01〜2024-03-31) | 40934 | 百万円 | 連結 | S-EIC-G-016@連結損益計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-177 | consolidated_net_sales | FY2023 (2023-04-01〜2024-03-31) | 598427 | 百万円 | 連結 | S-EIC-G-016@主要な経営指標等の推移（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-178 | operating_cash_flow | FY2023 (2023-04-01〜2024-03-31) | 19841 | 百万円 | 連結 | S-EIC-G-016@連結キャッシュ・フロー計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-179 | ppe_acquisition_cash | FY2023 (2023-04-01〜2024-03-31) | 18270 | 百万円 | 連結 | S-EIC-G-016@連結CF計算書 有形固定資産の取得による支出（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-180 | dividends_paid_cash | FY2023 (2023-04-01〜2024-03-31) | 6948 | 百万円 | 連結 | S-EIC-G-016@連結CF計算書 配当金の支払額（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-181 | employees_parent | FY2023 (2023-04-01〜2024-03-31) | 7769 | 人 | 提出会社 | S-EIC-G-016@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-182 | average_annual_salary | FY2023 (2023-04-01〜2024-03-31) | 8185.4 | 千円 | 提出会社 | S-EIC-G-016@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-183 | average_age | FY2023 (2023-04-01〜2024-03-31) | 42.3 | 歳 | 提出会社 | S-EIC-G-016@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-184 | subcontract_cost_ratio_of_completed_work_cost | FY2023 (2023-04-01〜2024-03-31) | 42.8 | % | 提出会社 | S-EIC-G-016@完成工事原価報告書 外注費（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-185 | tepco_group_sales_amount | FY2025 (2025-04-01〜2026-03-31) | 181094 | 百万円 | 連結 | S-EIC-G-017@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-186 | tepco_group_sales_ratio | FY2025 (2025-04-01〜2026-03-31) | 24.4 | % | 連結 | S-EIC-G-017@主要な相手先別の販売実績（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-187 | consolidated_operating_income | FY2025 (2025-04-01〜2026-03-31) | 83140 | 百万円 | 連結 | S-EIC-G-017@連結損益計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-188 | consolidated_net_sales | FY2025 (2025-04-01〜2026-03-31) | 742022 | 百万円 | 連結 | S-EIC-G-017@主要な経営指標等の推移（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-189 | operating_cash_flow | FY2025 (2025-04-01〜2026-03-31) | 89451 | 百万円 | 連結 | S-EIC-G-017@連結キャッシュ・フロー計算書（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-190 | ppe_acquisition_cash | FY2025 (2025-04-01〜2026-03-31) | 15781 | 百万円 | 連結 | S-EIC-G-017@連結CF計算書 有形固定資産の取得による支出（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-191 | dividends_paid_cash | FY2025 (2025-04-01〜2026-03-31) | 20644 | 百万円 | 連結 | S-EIC-G-017@連結CF計算書 配当金の支払額（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-192 | employees_parent | FY2025 (2025-04-01〜2026-03-31) | 8110 | 人 | 提出会社 | S-EIC-G-017@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-193 | average_annual_salary | FY2025 (2025-04-01〜2026-03-31) | 10123.3 | 千円 | 提出会社 | S-EIC-G-017@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-194 | average_age | FY2025 (2025-04-01〜2026-03-31) | 42.4 | 歳 | 提出会社 | S-EIC-G-017@【従業員の状況】（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-195 | subcontract_cost_ratio_of_completed_work_cost | FY2025 (2025-04-01〜2026-03-31) | 41 | % | 提出会社 | S-EIC-G-017@完成工事原価報告書 外注費（当期欄） | 有価証券報告書から転記（pdftotext）。名目・J-GAAP。FY2021以降の売上は収益認識基準（有償支給純額）。 |
| M-EIC-G-196 | treasury_stock_acquisition_cash | FY2025 (2025-04-01〜2026-03-31) | 30001 | 百万円 | 連結 | S-EIC-G-017@連結CF計算書 自己株式の取得による支出 | 東京電力パワーグリッドからのToSTNeT-3取得（関連当事者注記）を含む |
| M-EIC-G-197 | rd_expense | FY2004 (2004-04-01〜2005-03-31) | 972 | 百万円 | 連結 | S-EIC-G-001@【研究開発活動】 | 有価証券報告書から転記 |
| M-EIC-G-198 | rd_expense | FY2010 (2010-04-01〜2011-03-31) | 841 | 百万円 | 連結 | S-EIC-G-006@【研究開発活動】 | 有価証券報告書から転記 |
| M-EIC-G-199 | rd_expense | FY2025 (2025-04-01〜2026-03-31) | 3327 | 百万円 | 連結 | S-EIC-G-017@【研究開発活動】 | 有価証券報告書から転記 |
| M-EIC-G-200 | paid_supply_material_purchase_from_tepco_pg | FY2020 (2020-04-01〜2021-03-31) | 34003 | 百万円 | 連結（関連当事者取引） | S-KANDENKO-G-005@関連当事者情報（東京電力パワーグリッド）当連結会計年度 | 関連当事者注記の取引金額（消費税除く） |
| M-EIC-G-201 | paid_supply_material_purchase_from_tepco_pg | FY2021 (2021-04-01〜2022-03-31) | 42578 | 百万円 | 連結（関連当事者取引） | S-EIC-G-014@関連当事者情報（東京電力パワーグリッド）当連結会計年度 | 関連当事者注記の取引金額（消費税除く） |
| M-EIC-G-202 | paid_supply_material_purchase_from_tepco_pg | FY2022 (2022-04-01〜2023-03-31) | 43036 | 百万円 | 連結（関連当事者取引） | S-EIC-G-015@関連当事者情報（東京電力パワーグリッド）当連結会計年度 | 関連当事者注記の取引金額（消費税除く） |
| M-EIC-G-203 | paid_supply_material_purchase_from_tepco_pg | FY2023 (2023-04-01〜2024-03-31) | 48877 | 百万円 | 連結（関連当事者取引） | S-EIC-G-016@関連当事者情報（東京電力パワーグリッド）当連結会計年度 | 関連当事者注記の取引金額（消費税除く） |
| M-EIC-G-204 | paid_supply_material_purchase_from_tepco_pg | FY2024 (2024-04-01〜2025-03-31) | 49989 | 百万円 | 連結（関連当事者取引） | S-KANDENKO-G-001@関連当事者情報（東京電力パワーグリッド）当連結会計年度 | 関連当事者注記の取引金額（消費税除く） |
| M-EIC-G-205 | paid_supply_material_purchase_from_tepco_pg | FY2025 (2025-04-01〜2026-03-31) | 50572 | 百万円 | 連結（関連当事者取引） | S-EIC-G-017@関連当事者情報（東京電力パワーグリッド）当連結会計年度 | 関連当事者注記の取引金額（消費税除く） |
| M-EIC-G-206 | revenue_recognition_adoption_sales_reduction | FY2021 (2021-04-01〜2022-03-31) | 44464 | 百万円 | 連結 | S-EIC-G-014@会計方針の変更（収益認識会計基準等の適用） | FY2021の完成工事高の減少額。損益影響なし |
| M-EIC-G-207 | tepco_pg_shareholding_ratio | FY2025 (2025-04-01〜2026-03-31) | 34.46 | % | 提出会社（大株主の状況） | S-EIC-G-017@【大株主の状況】（2026-03-31） | 東電PGによる2026年2月の売出し後 |
| M-KANDENKO-GR-001 | employees_consolidated | FY2004 (2004-04-01〜2005-03-31) | 7550 | 人 | 連結 | S-EIC-G-004@【主要な経営指標等の推移】(1) 第91期 従業員数 | pdftotext -layoutで抽出し転記。名目・J-GAAP。 |
| M-KANDENKO-GR-002 | employees_consolidated | FY2005 (2005-04-01〜2006-03-31) | 7546 | 人 | 連結 | S-EIC-G-004@【主要な経営指標等の推移】(1) 第92期 従業員数 | pdftotext -layoutで抽出し転記。名目・J-GAAP。 |
| M-KANDENKO-GR-003 | employees_consolidated | FY2006 (2006-04-01〜2007-03-31) | 7676 | 人 | 連結 | S-EIC-G-004@【主要な経営指標等の推移】(1) 第93期 従業員数 | pdftotext -layoutで抽出し転記。名目・J-GAAP。 |
| M-KANDENKO-GR-004 | employees_consolidated | FY2007 (2007-04-01〜2008-03-31) | 7893 | 人 | 連結 | S-EIC-G-004@【主要な経営指標等の推移】(1) 第94期 従業員数 | pdftotext -layoutで抽出し転記。名目・J-GAAP。 |
| M-KANDENKO-GR-005 | employees_parent | FY2007 (2007-04-01〜2008-03-31) | 6165 | 人 | 単体 | S-EIC-G-004@【主要な経営指標等の推移】(2) 第94期 従業員数 | pdftotext -layoutで抽出し転記。名目・J-GAAP。 |
| M-KANDENKO-GR-006 | consolidated_net_sales_halfyear | 2026-04-01〜2026-09-30 | 351534 | 百万円 | 連結 | S-EIC-G-018@中間連結損益計算書 | pdftotext -layoutで抽出し転記。名目・J-GAAP。 |
| M-KANDENKO-GR-007 | consolidated_operating_income_halfyear | 2026-04-01〜2026-09-30 | 43920 | 百万円 | 連結 | S-EIC-G-018@中間連結損益計算書 | pdftotext -layoutで抽出し転記。名目・J-GAAP。 |
| M-KANDENKO-GR-008 | order_received_facility_work_halfyear | 2026-04-01〜2026-09-30 | 500741 | 百万円 | 連結（設備工事業） | S-EIC-G-018@経営成績（設備工事業）p.5 | pdftotext -layoutで抽出し転記。名目・J-GAAP。 |
| M-KANDENKO-GR-009 | operating_cash_flow_halfyear | 2026-04-01〜2026-09-30 | 51433 | 百万円 | 連結 | S-EIC-G-018@中間連結CF計算書 | pdftotext -layoutで抽出し転記。名目・J-GAAP。 |
| M-KANDENKO-GR-010 | ppe_acquisition_cash_halfyear | 2026-04-01〜2026-09-30 | 6817 | 百万円 | 連結 | S-EIC-G-018@中間連結CF計算書 有形固定資産の取得による支出 | pdftotext -layoutで抽出し転記。名目・J-GAAP。 |
| M-KANDENKO-GR-011 | dividends_paid_cash_halfyear | 2026-04-01〜2026-09-30 | 15722 | 百万円 | 連結 | S-EIC-G-018@中間連結CF計算書 配当金の支払額 | pdftotext -layoutで抽出し転記。名目・J-GAAP。 |
| M-KANDENKO-GR-012 | treasury_shares_end | 2026-09-30 | 6269500 | 株 | 提出会社 | S-EIC-G-018@【株式等の状況】②自己株式等 | pdftotext -layoutで抽出し転記。名目・J-GAAP。 |
| M-KANDENKO-GR-013 | tepco_pg_shareholding_ratio | 2026-09-30 | 34.46 | % | 提出会社株主 | S-EIC-G-018@【大株主の状況】 | pdftotext -layoutで抽出し転記。名目・J-GAAP。 |

## 仮説（全版・全状態 12）

- **H-KANDENKO-G-01** v1 状態=candidate 置換元=- 作成=KANDENKO-general-W1 企業=KANDENKO
  - 主張：関電工の収益性は、電力会社（東京電力グループ）発注の価格・数量上の抵抗から、民間設備工事（屋内線・環境設備）という需要チャネルへ受注を配分する度合いで決まる。東電向け売上の金額が横ばいでも比率が低下する局面で、営業利益率が上昇する。
  - 予測：東電比率が前年より低下し民間その他受注比率が上昇した年度の翌0〜1年に営業利益率が上昇する（符号+、遅れ0〜1年）; 東電比率が分母低下で上昇したFY2020のような年は、営業利益率の改善は起きにくい ／ 反証条件：東電向け比率が上昇した年度（または民間受注比率が低下した年度）にも営業利益率が同程度上昇する、あるいは民間比率が上昇しても営業利益率が不変であること
- **H-KANDENKO-G-02** v1 状態=candidate 置換元=- 作成=KANDENKO-general-W1 企業=KANDENKO
  - 主張：2012〜2015年の低収益期以降、増加した営業キャッシュフロー・利益は設備投資・R&D・人員の増強よりも配当・自己株式取得などの株主還元に多く配分されており、成長投資は売上成長に対して控えめである。
  - 予測：設備投資/売上は約1〜3%の範囲に収まり、配当性向は約40%に固定される; 利益が急増した年度（FY2024-25）に自社株買い・増配の伸びが設備投資の伸びを上回る ／ 反証条件：設備投資＋R&D＋人員関連費の伸びが営業利益・営業CFの伸びを継続的に上回り、株主還元比率が低下すること
- **H-KANDENKO-G-03** v1 状態=candidate 置換元=- 作成=KANDENKO-general-W1 企業=KANDENKO
  - 主張：受注・売上の拡大に対して、現場代理人級人材の育成（約10年）とその供給（容量）が制約となり、単体の売上/従業員の上昇、給与の上昇、グループ会社・外部への発注と生産性向上施策（DX・プレハブ化）が時間遅れを伴って組み合わされて対応している。
  - 予測：受注高/従業員が上昇する局面で、平均給与と採用・育成投資が0〜3年遅れて上昇する; 受注増の局面で単体従業員の増加率は売上増加率より小さく、関係会社・協力会社への発注額（または比率）が上昇する ／ 反証条件：従業員が売上と同率で増加する、または関係会社への発注比率が低下し、給与が受注の伸びと連動しないこと
- **H-KANDENKO-G-04** v1 状態=candidate 置換元=- 作成=KANDENKO-general-W1 企業=KANDENKO
  - 主張：経営の最上位の人事（会長・副社長）は筆頭株主・主要顧客である東京電力側から供給され、社長・執行の中核は営業本部長・地域統括を経た社内昇進者から選ばれるという分業が、2012年以降安定している。
  - 予測：次期以降の社長は社内（営業統轄・営業本部・社会インフラ統轄）出身である; 会長または副社長に東電グループ出身者が1名以上存在し続ける ／ 反証条件：次期社長が東京電力グループ出身者となる、または東電出身役員がゼロになること（持分比率不変の下で）
- **H-EIC-G-001** v2 状態=rejected 置換元=H-KANDENKO-G-01 作成=XFER-general-EIC-W2 企業=KANDENKO
  - 主張：（棄却版）関電工の収益性は東京電力グループ向けから民間設備工事へ受注を配分する度合いで決まり、東電向け比率が低下する局面で営業利益率が上昇する。
  - 予測：（原仮説の予測：比率低下年の0〜1年後に利益率上昇） ／ 反証条件：東電比率が上昇した年度にも営業利益率が同程度上昇する（原仮説の反証条件）
  - 改訂理由：事前登録の反証条件が形成外のFY2015（比率+1.24pt・利益率+1.52pt）と未使用の2026年4–9月（+1.15pt・+1.37pt）で成立。未使用期間FY2005–14の順位相関は有意でなく（ρ=−0.31/−0.41, n=10）、FY2016–25は逆符号。比率低下12ptのうち約5ptは収益認識基準による会計要因（V-EIC-G-001, RUN-EIC-G-01）。EXEOへの転用でも逆符号（V-EIC-G-009）。
- **H-EIC-G-002** v2 状態=registered 置換元=H-KANDENKO-G-02 作成=XFER-general-EIC-W2 企業=KANDENKO
  - 主張：関電工はFY2004–FY2024を通じて営業CFの増分を主に内部留保（自己資本比率の上昇）と設備投資に回し、株主還元は配当のみ（配当/有形固定資産取得≈0.5–0.6、自己株式取得なし）であった。FY2025の還元急増（自己株式300億円）は筆頭株主・東電PGの持分売却（46.35→34.46%）の受け皿という親会社側事象に起因し、自律的な還元優先への転換を示すものではない。
  - 予測：FY2026・FY2027に東電PGを相手方としない自己株式取得は各年100億円未満にとどまる; 配当/親会社株主純利益は35〜45%の帯に入る（中計の配当性向40%程度）; 有形固定資産取得/連結売上は1.5〜3.5%に入る ／ 反証条件：東電PGの持分変動を伴わない年度に200億円以上の自己株式取得が行われる、または配当/純利益が30%未満に下がる（自律的な還元優先・方針外の配分）。
  - 改訂理由：原仮説の中心命題（低収益期以降の利益増は投資より還元へ）はFY2015–24累計で設備投資95,620＞配当55,771百万円となり不成立。FY2025の自己株式取得は関連当事者注記で東電PGからの取得と判明（V-EIC-G-002, K-EIC-G-004）。
- **H-EIC-G-003** v2 状態=registered 置換元=H-KANDENKO-G-03 作成=XFER-general-EIC-W2 企業=KANDENKO
  - 主張：関電工の人員容量制約は局面依存である。需要停滞期（FY2004–FY2014）には単体人員が売上より速く増え（余剰）、需要拡大期（FY2015〜）に制約が顕在化する。制約下の調整は外注費比率の上昇ではなく、単体人員の漸増、1人当たり売上の上昇、同年〜1年遅れの給与上昇で吸収される。
  - 予測：FY2026に連結売上が前年比+3%以上なら、単体人員の伸びは売上の伸びを下回り、平均年間給与は前年比+3%以上となる; 売上拡大年に単体外注費比率は前年比+1.5pt超上昇しない; 売上が前年比減少に転じた年には単体人員は減らず、連結売上/単体人員が低下する（採用の慣性） ／ 反証条件：売上+5%以上の年に単体外注費比率が+2pt以上上昇し単体人員の伸びが1%未満となる、または1人当たり売上が+5%以上伸びた年に平均給与が低下する。
  - 改訂理由：無条件の容量制約は形成外FY2004–14（人員+11.6%・売上+1.3%）で不成立、外注経由の吸収は外注費比率が拡大期に低下して不成立。給与の時間遅れ部分のみ支持（V-EIC-G-003, K-EIC-G-005）。
- **H-EIC-G-004** v2 状態=registered 置換元=H-KANDENKO-G-04 作成=XFER-general-EIC-W2 企業=KANDENKO
  - 主張：関電工の「東電出身の会長＋社内昇進の社長」という分業は、2012年の東電経営危機（国の資本注入）を境に成立した局面依存の構造であり、それ以前（少なくとも1999–2012）は社長も東電出身であった。東電出身役員の存続は持分比率よりも東電との取引関係（東電向け売上約25〜30%、配電工事の大半）に条件づけられる。
  - 予測：2027年6月総会後も会長（または代表取締役）に東電出身者が在任する（持分34%水準でも）; 次期社長は社内昇進者である; 東電PG持分が20%未満となった場合でも、東電向け比率が20%以上である限り東電出身の取締役が1名以上残る ／ 反証条件：東電出身者が社長に就任する（2012年以前の型への回帰）、または持分34%水準・東電向け比率20%以上のまま東電出身の取締役がゼロになる。
  - 改訂理由：2012年以降の予測は2026年6月総会議案まで支持されたが、形成外の1999–2012年は社長も東電出身で「安定した分業」は2012年以降の局面に限られる。2026年2月の持分売却で原仮説の条件「持分比率不変」が崩れた。EXEOでは持分なしでNTT系社長が続き、持分を説明変数とする読みに反例（V-EIC-G-004, V-EIC-G-012）。
- **H-EIC-G-009** v1 状態=registered 置換元=- 作成=XFER-general-EIC-W2 企業=KANDENKO,EXEO
  - 主張：電気・情報通信工事の2社では、主要顧客（親会社系インフラ事業者：東京電力グループ／NTTグループ）向け比率の推移は「顧客の設備投資局面による分子」と「非顧客需要・買収による分母」の二経路に分解でき、顧客の危機・投資抑制期は分子主導（関電工FY2004–14、EXEO FY2019–23）、成長・買収期は分母主導（関電工FY2015–24、EXEO FY2017–19）となる。比率そのものは営業利益率の年次変化の説明変数にならない。
  - 予測：両社とも、今後8年以上の窓でΔ比率とΔ営業利益率の順位相関の絶対値は0.5未満; 顧客の投資抑制が報告された年度には顧客向け絶対額が減少し、比率低下の分子寄与が50%を超える; 関電工の比率比較は有償支給を総額に戻すと低下幅が縮む（会計要因は今後も約5pt） ／ 反証条件：FY2026–FY2033のいずれかの社でΔ比率とΔ営業利益率の順位相関が−0.6以下となる、または顧客の投資拡大期に比率低下が分子主導で起きる。
- **H-EIC-G-010** v1 状態=registered 置換元=- 作成=XFER-general-EIC-W2 企業=KANDENKO,EXEO
  - 主張：主要顧客（インフラ事業者）からの経営トップ人材の供給は、持分関係ではなく取引依存で維持される：EXEOはNTT系法人が上位株主にいないまま社長4代がNTTグループ副社長経験者、関電工は東電PG持分が46%→34%に低下しても東電出身の会長が続く。顧客の経営危機（2011年の東電）は供給する職位を変える（社長→会長）が、供給自体は止めない。
  - 予測：EXEOの次期社長（交代時）はNTTグループの役員経験者である; 関電工では2027年総会後も東電出身の会長または代表取締役が在任する; 両社とも顧客向け比率が20%以上である限り顧客出身の取締役が1名以上いる ／ 反証条件：EXEOがNTTグループ経験のない社長を選ぶ（NTT3社向け比率25%以上のまま）、または関電工で東電出身の取締役がゼロになる（東電向け比率20%以上のまま）。
- **H-XG-01** v1 状態=registered 置換元=- 作成=XFER-general-CROSS-W4 企業=SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SANKI,SHINRYO,KANDENKO,EXEO
  - 主張：建設サプライチェーンでは、投入コストの急騰局面に、長い固定価格の手持ち工事を抱える元請（総合建設）が採算の圧縮を負担し、施工能力が逼迫する専門工事層（空調設備・電気通信工事の上場大手）は約2年で価格を改定して採算を上げる。利益率の年次変化には層をまたぐ共通成分（約5割）があるが、コスト急騰期には層ごとに位相がずれる（リスク配分の層構造）。
  - 予測：次に建築工事費デフレーターが2年連続で年+5%以上上昇する局面では、総合建設5社の利益率中央値が2年累計で1pt以上低下し、空調設備・電気通信工事の上場大手（高砂・三機・関電工）の利益率は同期間に低下しない（−1pt以内）; HVC・EICの利益率変化とデフレーター上昇率の相関は2年遅れ（k=2）で正、総合建設では同年（k=0）で負となる関係がFY2026〜FY2030を加えても維持される; コストが落ち着いた局面（デフレーター上昇率が年2%未満）では、層間の位相差が消え、3クラスタの利益率変化は同方向に動く ／ 反証条件：FY2026〜FY2030のコスト上昇局面で、専門工事層（高砂・三機・関電工の2社以上）の利益率が総合建設と同時に1pt以上低下する、または総合建設の利益率がコスト上昇年に専門工事層より大きく上昇する場合。HVC・EICのk=2相関が負に転じる場合。
- **H-XG-02** v1 状態=registered 置換元=- 作成=XFER-general-CROSS-W4 企業=SOJITZ,MARUBENI,TOYOTA_TSUSHO,SUMITOMO_CORP,ITOCHU,SHIMIZU,KAJIMA,TAISEI,OBAYASHI,TAKENAKA,TAKASAGO,SANKI,KANDENKO,EXEO,MEC,KEPCO,CHUBU,JPOWER,TEPCO
  - 主張：本体（提出会社）人員の連結人員に対する弾性は業種ではなく成長経路で決まる：グループ外からの取り込み（M&A）による連結増加には本体がほぼ反応せず（弾性≈0）、本体が施工・運営を担う内部成長には0.4〜1.2で反応する。グループ内の分社では連結が保存され本体が段差で減る。総合商社・エクシオの非弾性（<0.2）は、成長の大半が子会社層・M&Aで起きることの帰結である。
  - 予測：FY2026〜FY2028に連結+10%以上のM&Aがあった年は、業種を問わず本体人員の変化が±5%以内; 総合建設・空調設備・関電工の長期弾性（境界変更を除く5年以上の窓）は0.3以上を維持; グループ内分社では連結人員の変化が±3%以内（電力・不動産以外の業種を含む） ／ 反証条件：M&A年に本体人員が+10%以上増える例が2件以上出る、または内部成長が主の企業（総合建設・関電工）で長期弾性が0.2未満となる場合。

## 検証（46）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|
| V-EIC-G-001 | H-KANDENKO-G-01 | contradicts | True | FY2004–FY2025, 2025-04〜2026-09 | XFER-general-EIC-W2 (opus/high) | 事前登録の反証条件（比率上昇年に利益率も上昇）を、形成に使われていないFY2004–FY2014（第91〜101期有報）と未使用の2026年4–9月（半期報告書）で判定。Δ比率×ΔOPMの順位相関（同年・1年遅れ）、FY2021収益認識基準変更の会計調整、競合仮説（売上成長・東電向け絶対額）を比較。 | 判定：棄却（H-EIC-G-001）。反証条件はFY2015（比率+1.24pt、営業利益率+1.52pt）と2026年4–9月（+1.15pt、+1.37pt）で成立。未使用期間FY2005–14の順位相関はρ=−0.31（同年）/−0.41（翌年）、n=10で有意水準に届かず、FY2016–25はρ=+0.12/+0.31（逆符号）。さらにFY2015→24の比率低下12.0ptのうち約5.2ptは有償支給の純額化（FY2021、売上△44,464百万円）による会計要因で、東電向け取引は総額近似で+31%増。利益率は比率ではなくFY2015とFY2023–25の段差で動き、売上成長・東電向 | K-EIC-G-001,K-EIC-G-002,K-EIC-G-003 |
| V-EIC-G-002 | H-KANDENKO-G-02 | contradicts | True | FY2004–FY2025 | XFER-general-EIC-W2 (opus/high) | FY2004–FY2025の連結CF計算書（配当・自己株式・有形固定資産取得・営業CF）を期間集計（形成外FY2004–14を含む）。事前登録予測（設備投資/売上1〜3%、配当性向約40%固定、利益急増年に還元の伸び＞投資の伸び）を年次判定。FY2025の自己株式取得の相手方を関連当事者注記で確認（ | 判定：改訂（H-EIC-G-002）。中心命題「低収益期以降の利益増は投資より還元へ多く配分」はFY2015–24累計で設備投資95,620＞配当55,771百万円（還元/設備投資0.58）、自己株式取得なしで不成立（FY2004–14も0.54）。予測1（設備投資/売上1〜3%）は概ね成立（0.4〜3.1%）、予測「配当性向約40%に固定」はFY2015–23の配当/営業利益12〜19%で、40%は中計（FY2024〜）以降の方針。予測2はFY2016・FY2024・FY2025で成立、FY2017で不成立。FY2025の還元急増（自己株式30,001百万円）は東電PGの株式売出し（46.3 | K-EIC-G-004 |
| V-EIC-G-003 | H-KANDENKO-G-03 | mixed | True | FY2004–FY2025 | XFER-general-EIC-W2 (opus/high) | 単体人員・平均給与・外注費比率・連結売上をFY2004–FY2025で系列化（形成外FY2004–14を含む）。期間成長率の比較、Δ給与とΔ(売上/人)の0–2年遅れ順位相関、Δ外注費比率と売上成長率の相関で予測を判定。競合仮説（業績連動賞与＝ΔOPM）と比較。 | 判定：改訂（H-EIC-G-003）。予測1（受注/人の上昇に給与が0〜3年遅れ）は支持：給与変化は1人当たり売上と同年ρ=0.71、1年遅れρ=0.66（ΔOPMとはρ=0.37）。予測2の前半（拡大期に単体人員の伸び＜売上の伸び）はFY2014→24で+19.0% vs +53.9%と支持、後半（関係会社・協力会社への発注比率上昇）は外注費比率が拡大期に低下（ρ=−0.31、39.9%@FY2019–20、41.0%@FY2025）で不支持。形成外FY2004–14は人員+11.6%・売上+1.3%で制約は存在せず、容量制約は局面依存。 | K-EIC-G-005 |
| V-EIC-G-004 | H-KANDENKO-G-04 | mixed | True | 1999–2026 | XFER-general-EIC-W2 (opus/high) | 1999–2026年の社長・会長の出身を各期有報の役員の状況で追跡（形成外の2012年以前を含む）。事後予測（次期社長は社内、東電出身の会長/副社長が残る）を2026年6月総会議案で判定。2026年2月の東電PG持分売却（条件変化）とEXEO（持分なし）を比較。 | 判定：改訂（H-EIC-G-004）。2012年以降の予測は2026年6月総会議案まで成立（田母神社長は社内昇進、文挾会長〔元東電HD〕は再任対象）。ただし東電出身の副社長職は失われ（上田取締役は再任されず）、形成外の1999–2012年は社長3代も東電出身で、「分業」は2012年の東電経営危機後の局面に限られる。原仮説の反証条件は「持分比率不変」を前提とするが、2026年2月に持分が34.46%へ低下し前提が崩れた。持分なしで顧客出身社長が続くEXEOは、持分を説明変数とする解釈への反例。 | K-EIC-G-006 |
| V-EIC-G-009 | H-KANDENKO-G-01 | contradicts | True | FY2012–FY2025 | XFER-general-EIC-W2 (opus/high) | 転用（関電工→EXEO）：NTT東＋ドコモ向け比率（毎年開示）の変化と営業利益率の変化の順位相関（FY2013–FY2025）と期間比較。セグメント利益率で機構を点検。 | 転用不成立：EXEOではρ=+0.49（n=13、仮説と逆符号）、比率43.4→16.1%（FY2017→25）の間に営業利益率は8.19→6.60%へ低下。FY2025のセグメント利益率は通信キャリア9.1%＞都市インフラ6.6%＞システム4.3%で、主要顧客から離れるほど利益率が下がる構造。 | K-EIC-G-010 |
| V-EIC-G-010 | H-KANDENKO-G-02 | mixed | True | FY2012–FY2025 | XFER-general-EIC-W2 (opus/high) | 転用（関電工→EXEO）：EXEOの配当・自己株式・有形固定資産取得をFY2012–FY2025で期間集計。 | 部分的に成立：EXEOは親会社なしで還元/設備投資=1.18（FY2012–17）・1.29（FY2018–25）、自己株式取得を毎年継続しており、「還元＞設備投資」は関電工より明瞭。ただし最大の成長投資（2018年の3社子会社化）は株式交換で現金を使わないため、CFベースの比較は成長投資を過小評価する。関電工の還元はFY2025の親会社持分売却まで配当のみで、両社の資本配分は異なる機構による。 |  |
| V-EIC-G-011 | H-KANDENKO-G-03 | mixed | True | FY2009–FY2025 | XFER-general-EIC-W2 (opus/high) | 転用（関電工→EXEO）：EXEOの単体・連結人員、1人当たり売上、外注費比率を比較。 | 部分的に成立：EXEOでも人員容量の兆候（単体平均年齢の上昇、単体人員の減少）はあるが、調整は単体の給与・採用ではなく買収による人員取り込みで、連結1人当たり売上はFY2009–24に32〜42百万円で横ばい（FY2025に44.4）。関電工型の「単体人員の漸増と1人当たり売上上昇」は観察されない。外注比率が拡大期に上がらない点は両社共通。 |  |
| V-EIC-G-012 | H-KANDENKO-G-04 | contradicts | True | 2008–2026 | XFER-general-EIC-W2 (opus/high) | 転用（関電工→EXEO）：EXEOの社長・役員出身（2008年以降）と上位株主（NTT系の有無）を照合。 | 転用不成立（機構が異なる）：EXEOではNTT系法人が上位株主にいないまま、社長4代がNTTグループ副社長経験者で、他の取締役にもNTT出身者がいる。顧客出身者は「会長」でなく「社長」を占め、関電工の「顧客出身の会長＋社内昇進の社長」という分業も、持分比率を変数とする説明も成り立たない。共通項は持分ではなく取引依存（H-EIC-G-010へ一般化）。 | K-EIC-G-006 |
| V-EIC-G-014 | H-EXEO-G-02 | contradicts | True | FY2015–FY2025 | XFER-general-EIC-W2 (opus/high) | 転用（EXEO→関電工）：関電工の単体人員と連結人員の伸び、子会社化の有無を比較。 | 転用不成立：関電工はFY2015→FY2025で単体人員+21.8%（6,660→8,110）、連結人員+21.7%（8,915→10,850）と同率で、成長の主体は提出会社。大型買収はなく、EXEO型の「子会社層での成長」は当てはまらない。 |  |
| V-EIC-G-016 | H-EXEO-G-04 | supports | True | FY2004–FY2025 | XFER-general-EIC-W2 (opus/high) | 転用（EXEO→関電工）：関電工の研究開発費/売上を比較。 | 記述部分は成立：関電工の研究開発費は0.22%（FY2004）→0.18%（FY2010）→0.45%（FY2025）と低水準で、成長投資・技術を掲げる発信に比べ配分が小さい点はEXEOと共通（クラスタ共通の低研究開発強度）。ただし原仮説の判定部分は検証不能のまま。 |  |
| V-XG-017 | H-EIC-G-010 | inconclusive | True | 2015〜2026 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：顧客・取引先出身の経営人材の有無と持分関係を、空調設備（三機の三井物産出身社長）、総合商社（豊田通商のトヨタ出身会長）、不動産・設計（三菱地所設計）で点検。 | 三機の社長は三井物産出身だが、三井物産は大株主上位になく（旧三井生命は2019年に大樹生命へ商号変更、C-XG-011）、三井物産が三機の主要顧客かは未確認で、「取引依存」を判定できない。豊田通商はトヨタとの持分と取引の両方があり識別できない。三菱地所設計は親会社の完全子会社で持分経路。いずれも持分と取引を分離できず判定不能。 |  |
| V-XG-018 | H-EIC-G-009 | supports | True | FY2004〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：主要顧客（親会社・系列）向け比率が顧客の数量や利益率の構造変数にならないかを、豊田通商（トヨタグループ向け比率）と三菱地所設計（グループ内売上）で点検。 | 豊田通商のトヨタグループ向け比率はトヨタの生産−2.9%の2024年度に17.4→18.6%へ上昇（K-TRG-G-02）し、比率が顧客の数量と別の経路（価格・取引範囲・連結範囲）で動く。三菱地所設計のグループ内売上比率24.6〜40.3%は親会社投資の年次変動と連動しない（1階差分ρ≦0.29）。比率は分子・分母の合成量で構造変数ではないという主張は他業種でも成立。 |  |
| V-XG-023 | H-EIC-G-003 | supports | True | FY2018〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：売上拡大年（+3%以上）に本体人員の伸びが売上の伸びを下回るかを、空調設備（高砂単体・三機連結、RUN-HVC-G-03入力）で点検。 | 高砂FY2023（売上+10.0%、人員+3.0%）、FY2025（+7.4%、+4.4%）、三機FY2023（+16.3%、+1.2%）、FY2024（+14.1%、−0.2%）で人員の伸びは売上を下回り、予測の人員部分は成立。平均給与の上昇（予測の後半）は空調設備のデータが無く未検定。 |  |
| V-TOYOTA_TSUSHO-GR-007 | H-XG-02 | supports | False | FY2010-FY2025 | TOYOTA_TSUSHO-general-W5 (opus/high) | 事前登録予測の当社データでの点検：豊田通商FY2010〜FY2025の境界変更年（M&A）と内部成長年（連結+1〜5%の年）の本体反応を比較（RUN-TRG-G-01入力パネル）。 | M&A年（FY2012 CFAO：連結+42.8%・本体+0.5%、FY2019：+12.8%・+0.3%）の本体変化は±5%以内で予測と整合。Radius取得年FY2025（+8.4%）も本体−0.04%。連結が内部成長で+1〜4%増えたFY2021〜FY2023は本体が−0.7〜−1.6%で、成長が子会社層で起きる商社型の帰結という主張と整合する。グループ内分社の予測は当社に該当事例がない。 |  |
| V-KEPCO-GR-008 | H-XG-02 | inconclusive | True | FY2010〜FY2025 | KEPCO-general-W5 (opus/high) | 関電の連結・提出会社人員の長期系列（FY2010〜FY2025）で、境界変更年（2020年送配電分社）と非境界期間の弾性（Δln提出会社／Δln連結）を算出し、事前登録予測の適用可能性を点検。 | 関電の分社年（FY2019→FY2020）は連結+0.3%・提出会社−52%で予測3と整合（既使用データ）。非境界期間の弾性はFY2010→FY2014 0.50（連結+3.5%、提出会社+1.7%）、FY2015→FY2019 2.44（連結-3.7%、提出会社-8.9%）、FY2020→FY2025 -2.98（連結+1.7%、提出会社-4.9%）で、窓によって符号・大きさが大きく変わる。人員の変化幅が小さく（±5%前後）、比が不安定である。関電の連結人員の増分は情報通信・不動産など子会社層で生じており（C-KEPCO-G-045）、『成長が子会社層で起きる場合は本体の弾性が小さい』という |  |
| V-ITOCHU-GR-008 | H-XG-02 | supports | False | FY2004〜FY2025 | ITOCHU-general-W5 (opus/high) | 伊藤忠について、連結人員の増加年をM&A型（子会社化の注記がある年）とそれ以外に分け、本体人員の反応を点検。予測（FY2026〜FY2028のM&A年に本体±5%以内）は未到来のため、過去のM&A年での整合を確認。 | 子会社化が注記・沿革で確認できる年（FY2011：Kwik-Fit等、連結+12.8%・本体−1.1%、FY2018：ユニー・ファミリーマートHD株式取得、連結+17.3%・本体0.0%）では本体人員はほぼ動かず、H-XG-02の『グループ外取込みには本体が反応しない』と整合する。伊藤忠の長期弾性0.03は、成長の大半が子会社層・M&Aで起きたことと矛盾しない。ただし伊藤忠には本体主導の内部成長年を識別できる系列がなく、仮説の対照部分（内部成長には0.4〜1.2で反応）は伊藤忠では検定できない。 |  |
| V-JPOWER-GR-006 | H-XG-02 | inconclusive | True | FY2010〜FY2025 | JPOWER-general-W5 (opus/high) | J-POWERへの適用検定：境界変更を含まない窓・分社後の窓・GENEX取得年（FY2024）の連結と提出会社人員の変化を比較し、提出会社の就業＋出向人員等も確認（RUN-JPOWER-GR-01 D）。 | GENEX取得年（FY2023→FY2024）は連結+0.6%で「連結+10%以上のM&A年」の条件に該当せず予測1は検定不能。J-POWERは連結人員がFY2013〜FY2025に7,078〜7,285人とほぼ一定で内部成長がなく、弾性（本体/連結）は分母がほぼゼロで定義できない。境界変更を含まないFY2014→FY2019は連結−0.3%・提出会社+3.5%、分社後FY2020→FY2025は連結+0.6%・提出会社+15.8%で、提出会社の変化は連結の成長ではなく出向との区分移動（在籍合計2,994〜3,154人）で生じている。反証条件には該当しないが、H-XG-02の変数（内部成長／M |  |
| V-MARUBENI-GR-006 | H-XG-02 | mixed | True | FY2005〜FY2025 | MARUBENI-general-W5 (opus/high) | pending validation（作成者XFER-general-CROSS-W4以外による独立検証）：丸紅の作成者未使用データ（FY2005→FY2010の局面、FY2015、M&A年FY2013）で「本体人員の弾性は成長経路で決まり、総合商社の非弾性はM&A・子会社層成長の帰結」を点検（RU | 予測1に対応するM&A年（FY2013、Gavilon取得期、連結+17.4%）の本体変化は+3.0%で±5%以内（ただしこの点は作成者も使用）。一方、FY2005→FY2010には総合商社の丸紅で本体と連結がほぼ同率で拡大（ε≈1.08）しており、商社の非弾性は全期間の性質ではない。この局面の連結増の内訳（M&Aか内部成長か）は未取得のため、成長経路による説明が成り立つかは判定できず、人事方針（採用拡大）による説明（H-TRG-G-10の水準ドリフト）とも区別できない。 |  |
| V-SUMITOMO_CORP-GR-007 | H-XG-02 | supports | True | FY2003-FY2025 | SUMITOMO_CORP-general-W5 (opus/high) | 未検証仮説の検証（住友商事データ）：作成者（XFER-general-CROSS-W4）のRUN-XG-01で未使用のFY2003〜FY2007（連結が約2倍化）とFY2015・FY2018（連結−10%超）の本体反応を確認（RUN-SUMITOMO_CORP-GR-01 [B]）。 | 子会社層での成長・縮小に本体はほぼ反応しない：連結+10%超の5年（FY2004〜FY2007、FY2019）の本体変化は−0.9〜+1.7%、連結−10%超の2年（FY2015・FY2018）は−0.1%と+0.7%。長期弾性は0.03〜0.16。仮説の「グループ外からの取り込み（M&A）には本体が反応しない」側は住友商事で支持。ただし住友商事の連結増加がM&Aか子会社の内部成長かは分解できておらず、「本体が施工・運営を担う内部成長には0.4〜1.2」の側は住友商事では検定対象がない。 |  |
| V-TEPCO-GR-011 | H-XG-02 | supports | True | FY2018〜FY2020 | TEPCO-general-W5 (opus/high) | 東電に該当する予測3（グループ内分社では連結人員の変化が±3%以内、本体は段差）を、作成者が使っていない2020年4月のリニューアブルパワー承継（グループ内）で検定し、対照として2019年4月のJERA既存火力承継（グループ外）を比較（RUN-TEPCO-GR-01 [E]）。 | グループ内分社（2020年4月）：連結37,892人→37,891人（±0.0%）、提出会社8,291人→7,180人（−13.4%、RPの2020年度末1,348人と同程度の規模）で、連結保存・本体段差の予測どおり。グループ外移管（2019年4月）：連結41,086人→37,892人（−7.8%）、提出会社−0.2%で、外部移管では連結が段差で減るという対照の挙動とも一致。→ 東電に該当する予測は支持。M&A年の予測1は東電に該当事例がなく未検定。 |  |
| V-SOJITZ-GR-010 | H-XG-02 | mixed | False | FY2010〜FY2025 | SOJITZ-general-W5 (opus/high) | 事前登録予測の照合（双日）：M&A年（連結+10%以上）の本体反応と、M&A年以外の本体の動きを双日パネルで分解（RUN-SOJITZ-GR-01）。 | M&A年3件の本体変化は+0.3〜+0.7%で予測（±5%以内）と整合。M&A年以外の年次傾きも0.061と小さく、双日の本体人員の長期変化は連結の成長経路（M&Aか内部成長か）ではなく、2年の段差（人事方針・定義）で生じている。「非弾性は成長がM&A・子会社層で起きることの帰結」という説明は双日では必要条件にとどまり、本体側の方針という別の変数が残る。 |  |
| V-OBAYASHI-GR-009 | H-XG-02 | supports | True | FY2015–FY2025 | OBAYASHI-general-W5 (opus/high) | 事前登録予測（M&A年は本体人員±5%以内、総合建設の長期弾性≥0.3）を、作成者が用いていないFY2024末の人員（FY2024有報）とGCON社取得年度（FY2025）で点検。 | FY2015→FY2025の長期弾性（対数差の比）は単体+12.7%/連結+31.7%で約0.43（≥0.3、予測と整合）。GCON社を取得したFY2025は連結+4.2%・単体+0.9%で、M&A年の閾値（連結+10%以上）に達しないため予測1は適用外だが、本体がほぼ動かない点は仮説の方向と一致。連結増加の主因は海外子会社（海外土木350→1,601人等）で、成長経路説と整合。Multiplex社（2026-10取得）の連結はFY2026に入り、M&A年の検定対象となる。 |  |
| V-TAISEI-GR-008 | H-XG-01 | inconclusive | False | 2026-11時点 | TAISEI-general-W5 (opus/high) | 予測はコスト急騰局面の到来を要するため、大成の契約条件の変化（スライド条項・不可抗力条項、S-TAISEI-GR-003）が仮説の前提（元請が固定価格の手持ち工事で採算圧縮を負担する）を変えるかを点検。 | 判定不能（未検証のまま）。建築工事費デフレーターの2年連続+5%以上の局面は本タスク時点で確認していない。大成は「ほとんどの受注工事にスライド条項」「不可抗力の上昇も転嫁できる契約条件」と説明しており（C-TAISEI-GR-008）、これが実態であれば、次のコスト急騰で元請の利益率中央値が2年累計1pt以上下がるという予測は、層の位置ではなく契約条件の変化により外れる可能性がある。仮説の機構（位置s）に契約条件（未改定比率u）を競合条件として併記して検証することを推奨する（H-TAISEI-GR-01と重なる）。 |  |
| V-TAISEI-GR-009 | H-XG-02 | mixed | True | FY2021–FY2025 | TAISEI-general-W5 (opus/high) | 作成者（RUN-XG-01）が大成について使ったのはFY2015とFY2025の端点の長期弾性のみで、M&A年の年次変化（[C]境界変更イベント）には大成が含まれていない。大成のM&A年2件（FY2023 PS三菱、FY2025 東洋建設）の連結・提出会社の人員変化で予測1（連結+10%以上のM&A | 一部成立。FY2023は連結+12.6%に対し提出会社+1.2%で予測帯内。FY2025は連結+12.9%に対し提出会社+5.8%で、±5%の帯をわずかに外れた（C-TAISEI-GR-013）。反証条件（M&A年に本体+10%以上が2件以上）には当たらない。FY2025の提出会社増はM&Aと無関係の内部成長（採用増）がM&A年に重なったものとみられ、「M&A年の本体変化±5%」という予測は、内部成長が同年に起きる施工主体の企業では帯が狭すぎる。M&Aによる連結増に本体が反応しないという中核（弾性≈0）は、FY2023・FY2025とも本体増が連結増の半分未満である点で整合する。 |  |
| V-KANDENKO-GR-001 | H-KANDENKO-G-01 | contradicts | False | FY2014–FY2016 | KANDENKO-general-W5 (opus/high) | origin re-validation after counterexample K-EIC-G-001：FY2014→FY2016の東電向け比率と営業利益率を第101〜103期の値（M-EIC-G-109, M-KANDENKO-G-047, M-EIC-G-120）で再照合し、利益率の段差が比 | 反例を確認。FY2015は比率35.7→37.0%（+1.3pt）で営業利益率2.15→3.67%、FY2016は比率37.0→36.7%（−0.3pt、ほぼ不変）で営業利益率3.67→5.61%（+1.9pt）。利益率の段差は2年連続で比率の動きとほぼ無関係に生じ、事前登録の反証条件が成立する。原仮説は棄却を維持（H-EIC-G-001）。追加の改訂は不要。 | K-EIC-G-001 |
| V-KANDENKO-GR-002 | H-KANDENKO-G-01 | contradicts | True | 2025-04〜2026-09 | KANDENKO-general-W5 (opus/high) | origin re-validation after counterexample K-EIC-G-002：半期報告書（S-EIC-G-018）の本文値・損益計算書で比率と利益率を再計算し、セグメント表値との差の影響を点検。 | 反例を確認。本文値（942億3千8百万円）でもセグメント表値（94,204百万円）でも東電向け比率は26.8%で前年同期25.6%より上昇し、営業利益率は11.13→12.49%に上昇した。表示差34百万円は判定に影響しない。原仮説の棄却を維持。 | K-EIC-G-002 |
| V-KANDENKO-GR-003 | H-KANDENKO-G-01 | contradicts | False | FY2015–FY2025 | KANDENKO-general-W5 (opus/high) | origin re-validation after counterexample K-EIC-G-003：W1の記述的前提（C-KANDENKO-G-015「金額横ばい・比率低下は非東電売上の増加」「リスク欄の約3割は高めの表現」）を、有償支給材料の総額近似（C-EIC-G-004）と有報リスク欄 | 反例を確認し、前提を修正する。比率低下12.0ptのうち約5.2ptは会計要因で、東電向け取引は総額近似で+31%増えた。さらにリスク欄の「約3割」は総額近似30.1%と整合し、W1の「高めの表現」という読みは撤回が妥当（C-KANDENKO-GR-006）。原仮説が前提とした「東電チャネルからの配分の移動」は、会計要因を除くと小さい。棄却を維持。 | K-EIC-G-003 |
| V-KANDENKO-GR-004 | H-KANDENKO-G-02 | contradicts | True | FY2004–2026-09 | KANDENKO-general-W5 (opus/high) | origin re-validation after counterexample K-EIC-G-004：自己株式取得の継続性を、作成者・反例発見者が使っていない2026年4–9月の中間連結CF計算書と自己株式数で点検。 | 反例の解釈を支持。東電PGからの取得（2026年2月、29,999百万円）の後、2026年4–9月に自己株式取得はなく、自己株式数は6,274,418→6,269,500株とわずかに減少した。FY2004–FY2024に自己株式取得はない（RUN-EIC-G-01パネル）。「利益増は還元へ偏る」という原仮説は不成立のまま。 | K-EIC-G-004 |
| V-KANDENKO-GR-005 | H-KANDENKO-G-03 | mixed | True | FY2004–FY2014 | KANDENKO-general-W5 (opus/high) | origin re-validation after counterexample K-EIC-G-005：第95期有報（S-EIC-G-004）から作成者・反例発見者が欠測としたFY2007提出会社人員と、FY2004–FY2008の連結人員を補い、FY2004–FY2014の人員と売上の関係を再 | 部分的に反例を確認。FY2004→FY2007は売上+8.7%に対し提出会社人員+4.2%で、拡大局面で人員が売上より遅い点は原仮説と整合する。一方FY2007→FY2014は売上−6.8%に対し人員+7.1%で人員が先行し、外注費比率もFY2004 44.9%→FY2007 43.0%と上昇していない。容量制約は局面依存で、外注経由の吸収は成り立たない。改訂版H-EIC-G-003の局面依存の記述と整合し、追加改訂は不要。 | K-EIC-G-005 |
| V-KANDENKO-GR-006 | H-KANDENKO-G-04 | mixed | True | 2012–2026-09 | KANDENKO-general-W5 (opus/high) | origin re-validation after counterexample K-EIC-G-006：EXEO（持分なしで顧客出身社長）を踏まえ、関電工で持分低下後も東電出身の会長が続いたかを半期報告書の役員の状況・大株主で点検し、持分と取引の識別可能性を評価。 | 東電PG持分が46.35→34.46%に下がった後も、2026年9月末まで役員の異動はなく、東電出身の会長（C-EIC-G-009）と社内昇進の社長が続いた。ただし持分34%・東電向け比率26.8%はどちらも高く、関電工の内部データだけでは持分と取引のどちらが条件かを識別できない。原仮説の「持分比率不変」の前提は崩れており、改訂版H-EIC-G-004（取引依存・局面依存）で十分で、追加改訂は不要。 | K-EIC-G-006 |
| V-KANDENKO-GR-007 | H-KANDENKO-G-01 | contradicts | False | FY2004–FY2025 | KANDENKO-general-W5 (opus/high) | origin re-validation after counterexample K-EIC-G-010：EXEOの同方向（比率低下と利益率低下）を受け、関電工の期間別の符号（FY2004–14、FY2015–25）を比較。 | FY2004→FY2014は比率42.7→35.7%（分子主導の低下）で営業利益率は2.35→2.15%とほぼ不変、FY2015→FY2025は比率37.0→24.4%（分母主導）で利益率3.67→11.20%と上昇した。同じ比率低下でも利益率の応答は局面で異なり、EXEOでは逆方向である。比率は利益率の構造変数ではなく（H-EIC-G-009の主張）、原仮説の棄却を維持。 | K-EIC-G-010 |
| V-KANDENKO-GR-008 | H-EIC-G-002 | supports | True | 2026-04〜2026-09（FY2026会社予想を含む） | KANDENKO-general-W5 (opus/high) | 事前登録予測（FY2026–27の東電PG以外を相手方とする自己株式取得<100億円、配当/純利益35〜45%、有形固定資産取得/売上1.5〜3.5%）を、作成者が使っていない2026年4–9月の中間連結CF計算書・自己株式数とFY2026会社予想で中間判定（RUN-KANDENKO-GR-01 [ | 中間時点で予測と整合。自己株式取得はゼロ（<100億円）、有形固定資産取得/売上は1.94%（帯内）、FY2026予想配当130円×期中株数で配当総額約259億円、予想純利益650億円に対し約39.8%（帯内）。反証条件（持分変動なしの年度に200億円以上の自己株式取得、配当性向30%未満）は発生していない。通期・FY2027で最終判定が必要。 |  |
| V-KANDENKO-GR-009 | H-EIC-G-004 | inconclusive | True | 2026-02〜2026-09 | KANDENKO-general-W5 (opus/high) | 事前登録予測（2027年総会後も東電出身の会長／代表取締役、次期社長は社内昇進、持分20%未満でも東電向け比率20%以上なら東電出身取締役が残る）を、作成者が使っていない半期報告書の役員の状況・大株主で中間点検。 | 中間点検では反証条件は発生していない：2026年9月末まで役員の異動なし（社長は社内昇進者、会長は東電出身）、東電PG持分34.46%で追加売却なし、東電向け比率26.8%（中間）。主要予測の対象は2027年6月総会であり、現時点では判定できない。 |  |
| V-KANDENKO-GR-010 | H-XG-01 | inconclusive | True | FY2005–FY2010 | KANDENKO-general-W5 (opus/high) | 作成者（RUN-XG-02、FY2011–FY2025）が使っていない関電工FY2005–FY2010で、建築工事費デフレーター上昇率と営業利益率変化の遅れ相関、コスト上昇初年度の利益率、平穏年の総合建設との同方向性を点検（RUN-KANDENKO-GR-01 [A]）。 | 判定不能（閾値未達）。FY2005–FY2010のデフレーター上昇率は最大+2.8%で、予測1の条件（年+5%以上が2年連続）に達しない。2年遅れ相関はr=−0.65（n=4）と予測2と逆符号だが標本が極小。FY2006（+2.0%）に関電工の営業利益率は2.46→0.96%へ低下し、緩やかなコスト上昇局面では専門工事層も同年に採算を落とした例がある（原因は未確認）。平穏年（FY2009–10）の総合建設中央値との同符号は2年中1年。H-XG-01は閾値以上の急騰局面に限定して読む必要がある。 |  |
| V-KANDENKO-GR-011 | H-XG-02 | supports | True | FY2004–FY2008 | KANDENKO-general-W5 (opus/high) | 作成者（RUN-XG-01、FY2008–FY2025）が使っていない第95期有報の連結・提出会社人員FY2004–FY2008で、内部成長期の弾性とM&A年の本体反応を点検（RUN-KANDENKO-GR-01 [B]）。 | 関電工について予測と整合。内部成長期FY2004→FY2007の弾性は0.93（連結+4.5%、提出会社+4.2%）で「内部成長が主の企業で0.3以上」を満たす。川崎設備工業を連結したFY2008は連結+7.9%（条件の+10%未満）・提出会社+2.6%で、増分620人のうち462人が提出会社外であり、M&Aに本体がほぼ反応しないという方向とも整合する。 |  |
| V-KANDENKO-GR-012 | H-EIC-G-010 | inconclusive | True | 2026-02〜2026-09 | KANDENKO-general-W5 (opus/high) | 関電工側の予測（2027年総会後も東電出身の会長または代表取締役、顧客向け比率20%以上なら顧客出身取締役が残る）を半期報告書で中間点検し、持分と取引の識別可能性を評価。 | 持分低下（46.35→34.46%）後も2026年9月末まで東電出身の会長が在任し、方向は整合する。ただし持分34%と東電向け比率26.8%がともに高く、取引依存と持分のどちらが供給を支えるかは関電工の観察だけでは識別できない（V-XG-017と同じ識別問題）。最終判定は2027年総会と持分の推移に依存。 |  |
| V-SHINRYO-GR-008 | H-XG-01 | mixed | True | FY2019〜FY2025 | SHINRYO-general-W5 (opus/high) | 保留中検証（作成者以外）：層構造のリスク配分仮説を、作成時のモデル（RUN-XG-02）に含まれていない新菱の連結・単体系列で標本外検定（9月決算を半期加重でデフレーター年度へ整列、RUN-XG-02と同じ区間・同じ遅れk）。 | 部分的に成立。(1)遅れの型は成立：粗利率変化と整列デフレーター上昇率の相関はk=0で負、k=2で正（連結−0.39/+0.27、単体−0.50/+0.37、n=5）、FY2023→FY2025に連結+7.3pt・単体+8.1ptの上昇（C-SHINRYO-GR-006、C-SHINRYO-GR-003）。(2)『専門工事層は急騰期に採算圧縮を負担しない（−1pt以内）』は連結では成立（FY2020→FY2022 −0.7pt）、単体では不成立（−2.7pt、FY2020→FY2023でも−0.9pt）。新菱単体は国内の元請工事（設備の分離発注・直接受注）を多く含む可能性があり、層の位置は会社 |  |
| V-SANKI-GR-011 | H-XG-01 | mixed | False | FY2010–FY2025 | SANKI-general-W5 (opus/high) | 事前登録予測（専門工事層はコスト急騰局面で2年累計の利益率低下が−1pt以内、利益率変化とデフレーターの相関は2年遅れで正）を、作成者が使った粗利率ではなく三機の連結経常利益率で再検定（RUN-SANKI-GR-01 [5]）。 | 2年遅れの正相関は経常利益率でも再現した（k=2 r=+0.54、k=0 +0.02、n=14）。価格改定の機構は有報の対策記載（受注前の価格改定条項の交渉、FY2021）と整合する。一方、過去の急騰局面FY2020→FY2022の2年累計で三機の経常利益率は−1.04pt（粗利率も−1.0pt）と、予測1の閾値（−1pt以内）をわずかに超えて低下した（FY2021→FY2022単年は−1.81pt）。FY2020→FY2023では+1.43ptに戻る。三機は『低下しない』の境界上にあり、閾値の判定は窓（2年か3年か）の取り方に依存する。予測1・反証条件はFY2026〜FY2030の次の局面を |  |
| V-TAKENAKA-GR-008 | H-XG-02 | supports | True | FY2008〜FY2025 | TAKENAKA-general-W5 (opus/high) | 未検証仮説の検証（竹中データ）：提出会社人員の連結人員に対する弾性（Δln提出会社/Δln連結）を、竹中の2008・2012・2015・2020・2025年の就業人員で窓ごとに算出し、予測2（総合建設の長期弾性≥0.3）を判定（RUN-TAKENAKA-GR-01 [D]）。 | 弾性は2008→2025で0.37、2012→2025で0.66、2015→2025で0.74、2015→2020で1.11、縮小期2008→2012で1.18（提出会社−6.9%、連結−5.8%）と、5年以上の窓はすべて0.3以上で予測2に合う。2020→2025は0.35と下限に近く、同期間に子会社が54→59社（FY2019→FY2025）に増えており、グループ外の取り込み・子会社層での増加が弾性を下げる方向に働いた可能性がある（M&A分の識別は未実施）。竹中の成長は本体が施工を担う内部成長型で、仮説の分類と整合する。 |  |
| V-KAJIMA-GR-009 | H-XG-01 | supports | True | FY2020–FY2026上期 | KAJIMA-general-W5 (opus/high) | 異なる分析単位（同一企業グループ内の層）への適用：コスト急騰局面FY2020→FY2023（建築工事費デフレーター+14.1%、V-XG-005）に、元請である親会社建築セグメントと、専門工事子会社を含む国内関係会社セグメントの利益率を比較（作成者は会社間の層比較のみで、鹿島のグループ内セグメントは | 同局面で鹿島の建築セグメント営業利益率は−2.6pt（7.4%→4.8%）、国内関係会社は+2.1pt（4.5%→6.6%）と逆方向に動き、元請がコスト上昇を負担し専門工事側の採算が上がるという層構造の予測方向と整合した。FY2023→FY2025のコスト落ち着き期には建築7.1%（外部売上基準、M-KAJIMA-G-079/078）へ回復し、国内関係会社も外部売上基準で9.4%→13.2%と上昇した（M-KAJIMA-G-083/082）。FY2026上期には建築の粗利率が13.1%へ上がる一方、国内関係会社は道路・内装系の粗利減で減益となり（C-KAJIMA-GR-004/005）、位相が |  |
| V-KAJIMA-GR-010 | H-XG-02 | supports | True | FY2016–FY2025 | KAJIMA-general-W5 (opus/high) | 長期弾性（本体人員/連結人員）の予測（総合建設は境界変更を除く5年以上の窓で0.3以上）を、作成者が使用した端点（FY2016・FY2025、RUN-XG-01）に加え、未使用の中間点FY2021・FY2023で窓を分けて点検。 | 対数変化での弾性はFY2016→FY2025で0.64（作成者と同値）、FY2016→FY2021で0.37（本体7,611→8,080、連結16,422→19,295）、FY2021→FY2025で1.11（本体→8,959、連結→21,170）。5年窓でも0.3以上を維持し予測と整合。連結増加の内訳は海外関係会社4,369→5,955→6,158→6,599人（C-KAJIMA-G-049、C-KAJIMA-GR-011）で、前半の窓で弾性が低いのは海外子会社層の増加が大きいことと整合する（M&Aの有無は未確認）。 |  |
| V-TAKASAGO-GR-010 | H-XG-01 | inconclusive | True | FY2013〜FY2016, 2026-04〜09 | TAKASAGO-general-W5 (opus/high) | pending validation（作成者XFER-general-CROSS-W4以外の初回検証）：高砂の粗利率系列について、形成に使われた局面（FY2020→FY2023）以外の局面（FY2013→FY2016の緩やかなコスト上昇）と2026年4–9月を点検し、予測の検定可能性を判定。 | 主予測は「次に建築工事費デフレーターが2年連続で年+5%以上上昇する局面」を条件とし、2026-12時点でFY2026のデフレーターは未取得のため検定できない。形成外の局面FY2013→FY2016（デフレーター+3.9%）では、高砂単体粗利率は10.1%→12.8%、総合建設5社の経常利益率も+5〜+7pt（C-GCN-G-008）と同方向で、緩やかなコスト上昇では層間の位相差が生じないことは予測3（コストが落ち着いた局面では同方向）と矛盾しない。2026年4–9月は空調大手で符号が分かれ（高砂−0.7pt連結、三機+4.1pt）、専門工事層の中でも位相がそろわない。判定は未検証（incon |  |
| V-EXEO-GR-004 | H-KANDENKO-G-01 | contradicts | True | FY2012〜FY2026上期 | EXEO-general-W5 (opus/high) | origin re-validation after counterexample K-EIC-G-010：関電工の原仮説（主要顧客比率の低下→利益率上昇）をEXEO側の証拠で再点検（反例の発見先データの再計算と作成者未使用のFY2026上期データ）。 | 反例は成立する。EXEOではΔ(NTT東＋ドコモ比率)とΔ営業利益率の順位相関がρ=+0.49（n=13、仮説と逆符号）で、比率43.4→16.1%（FY2017→25）の間に利益率は8.19→6.60%へ低下した。FY2026上期も通信インフラ区分の利益率10.5%が3区分で最高（社会インフラ5.4%、システム5.1%）で、主要顧客向け工事が高利益率である構造は持続している。顧客分散が利益率を上げるという機構はEXEOでは成り立たない。原仮説は既にH-EIC-G-001として棄却済みで、追加改訂は不要。 | K-EIC-G-010 |
| V-EXEO-GR-009 | H-XG-01 | mixed | False | FY2019〜FY2025 | EXEO-general-W5 (opus/high) | EXEO（company_idsに含まれる電気通信工事の上場大手）について、FY2020〜FY2023のコスト急騰局面の利益率経路を、作成者（XFER-general-CROSS-W4）が用いた利益率系列に加え、作成者が使っていない会社自身の減益要因の記述（FY2022有報）で点検。 | EXEOの営業利益率はFY2021 7.12%→FY2022 5.19%（▲1.94pt、2年累計FY2020→22で▲1.2pt）と、コスト急騰期に同年で1pt超低下し、会社は要因に『資材価格の高騰』と『不採算案件の発生』を挙げた。専門工事層は低下しない（−1pt以内）という層構造の予測とは、EXEOでは合わない。k=2の回復（FY2024 6.33%、FY2025 6.60%）は整合的だが、同時期にキャリア投資の回復（NTT3社向け+6.3%・+14.4%）があり識別できない。EXEOは顧客が固定価格の発注者（キャリア）である専門工事層で、価格改定力が逼迫度だけで決まらない境界事例である。 | K-EXEO-GR-001 |
| V-EXEO-GR-010 | H-XG-02 | supports | False | FY2009〜FY2025 | EXEO-general-W5 (opus/high) | EXEO固有の年次点検：本体人員と連結人員の年次対数変化（FY2010〜FY2025）を、M&A年・企業結合の重要性（FY2022・FY2025の注記）と照合。 | 連結+10%以上の年はFY2018（連結+45.7%対数、本体+1.5%）のみで、予測（M&A年の本体±5%以内）と整合。長期でも本体の弾性は小さい（RUN-XG-01でε=0.07）。例外はFY2022で、連結+5.7%・本体▲8.5%（対数）と本体が段差で減ったが、グループ内分社の記載はなく（C-EXEO-GR-009）、H-XG-02の三類型（M&A・内部成長・グループ内分社）のどれに当たるか未確認。仮説の反証条件には触れない。 |  |
| V-EXEO-GR-011 | H-EIC-G-009 | supports | True | FY2025上期〜FY2026上期 | EXEO-general-W5 (opus/high) | 作成者未使用のFY2026上期データで、予測（顧客投資の局面と顧客向け絶対額の同符号、比率は利益率の説明変数にならない）を中間点検。 | FY2026上期は会社記述が『設備投資が引き続き積極的』でNTTグループ売上+8%（同符号）。NTTグループ比率は上期30.3%で前年同期と不変のまま、連結営業利益率は5.1%→7.1%（補足資料）に上昇し、比率と利益率が独立に動いた。年次相関の判定（FY2026〜33）は未到来。 |  |

## 転用（13）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|
| X-EIC-G-001 | H-KANDENKO-G-01 | KANDENKO | EXEO | refuted | V-EIC-G-009 | EXEOでは主要顧客比率の低下と利益率の低下が同方向。顧客向け工事の利益率が高い構造では機構が逆転する。 |
| X-EIC-G-002 | H-KANDENKO-G-02 | KANDENKO | EXEO | partially_supported | V-EIC-G-010 | EXEOは親会社を持たず還元＞設備投資が恒常。関電工は親会社持分売却という別機構。成長投資が株式交換で行われる場合CF比較は不完全。 |
| X-EIC-G-003 | H-KANDENKO-G-03 | KANDENKO | EXEO | partially_supported | V-EIC-G-011 | 容量制約の兆候は共通、調整経路が異なる（関電工＝単体採用・給与、EXEO＝買収）。 |
| X-EIC-G-004 | H-KANDENKO-G-04 | KANDENKO | EXEO | refuted | V-EIC-G-012 | EXEOは持分なしで顧客出身の社長。分業の型も持分を変数とする説明も成立せず、取引依存に一般化（H-EIC-G-010）。 |
| X-EIC-G-005 | H-EXEO-G-01 | EXEO | KANDENKO | partially_supported | V-EIC-G-013 | 分母主導は関電工FY2015–24にも当てはまるが、買収でなく内部成長。顧客危機期（FY2004–14）は分子主導。FY2021の会計基準変更の調整が必要。 |
| X-EIC-G-006 | H-EXEO-G-02 | EXEO | KANDENKO | refuted | V-EIC-G-014 | 関電工は単体が成長の主体で、単体・連結人員が同率で増加。 |
| X-EIC-G-007 | H-EXEO-G-03 | EXEO | KANDENKO | partially_supported | V-EIC-G-015 | 拡大期の人員制約は共通、外部調達（買収）による吸収と高齢化はEXEO固有。 |
| X-EIC-G-008 | H-EXEO-G-04 | EXEO | KANDENKO | partially_supported | V-EIC-G-016 | 研究開発の低強度（売上比0.2〜0.5%）はクラスタ共通の記述的事実。発信と配分の乖離の判定部分は将来期間で検証。 |
| X-XG-032 | H-EIC-G-010 | EIC | HVC | testing | V-XG-017 | 三井物産と三機の取引関係が未確認。 |
| X-XG-033 | H-EIC-G-010 | EIC | TRG | testing | V-XG-017 | 持分と取引が併存し識別不能。 |
| X-XG-034 | H-EIC-G-009 | EIC | TRG | supported | V-XG-018 | 比率は顧客の数量と逆行しうる。 |
| X-XG-035 | H-EIC-G-009 | EIC | RED | supported | V-XG-018 | グループ内比率は親の投資と連動しない。 |
| X-XG-042 | H-EIC-G-003 | EIC | HVC | partially_supported | V-XG-023 | 人員部分は成立、給与部分は未検定。 |

## 反例（9）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-EIC-G-001 | H-KANDENKO-G-01 | KANDENKO（第102期有報 FY2015, S-KANDENKO-G-003） | KANDENKO | revalidated | KANDENKO-general-validation | 東電向け比率が上昇（35.7→37.0%）した年に営業利益率が2.15→3.67%へ急上昇。事前登録の反証条件が成立。 |
| K-EIC-G-002 | H-KANDENKO-G-01 | KANDENKO（半期報告書 2026年4–9月, S-EIC-G-018） | KANDENKO | revalidated | KANDENKO-general-validation | 未使用期間で東電向け比率25.6→26.8%と利益率11.1→12.5%が同時に上昇。 |
| K-EIC-G-003 | H-KANDENKO-G-01 | KANDENKO（第108期有報 FY2021, S-EIC-G-014） | KANDENKO | revalidated | KANDENKO-general-validation | FY2015→24の東電向け比率低下12ptのうち約5ptは収益認識基準による有償支給の純額化（会計要因）。C-KANDENKO-G-015の「金額横ばい・比率低下は非東電売上の増加」は総額近似で東電向け+31%となり再検討を要する。 |
| K-EIC-G-004 | H-KANDENKO-G-02 | KANDENKO（第112期有報 FY2025, S-EIC-G-017） | KANDENKO | revalidated | KANDENKO-general-validation | FY2025の自己株式取得30,001百万円は東電PGの株式売出しに伴うToSTNeT-3取得（関連当事者取引）で、自律的な還元方針の表れとする読み（C-KANDENKO-G-025/028の文脈）への反例。FY2015–24は設備投資＞配当。 |
| K-EIC-G-005 | H-KANDENKO-G-03 | KANDENKO（FY2004–FY2014、第91〜101期有報） | KANDENKO | revalidated | KANDENKO-general-validation | 形成外の10年間は単体人員+11.6%・売上+1.3%で人員は制約でなく余剰。拡大期にも外注費比率は上昇せず（39.9%@FY2019–20）、外注による吸収の予測に反する。 |
| K-EIC-G-006 | H-KANDENKO-G-04 | EXEO（S-EXEO-G-004ほか、C-EXEO-G-015） | KANDENKO | revalidated | KANDENKO-general-validation | 主要顧客（NTT）が上位株主にいないまま社長4代を供給。経営トップ人材の供給を持分（筆頭株主）で説明する読みへの反例で、供給職位も会長でなく社長。 |
| K-EIC-G-010 | H-KANDENKO-G-01 | EXEO（FY2012–FY2025） | KANDENKO,EXEO | revalidated | KANDENKO-general-validation,EXEO-general-validation | 主要顧客比率の低下と営業利益率の低下が同方向（ρ=+0.49）。主要顧客向け工事が高利益率である構造では「顧客分散→利益率上昇」は成り立たない。 |
| K-SHINRYO-GR-001 | H-XG-01 | SHINRYO（単体 FY2020→FY2022、RUN-SHINRYO-GR-01） | TAKASAGO,SANKI,KANDENKO,SHINRYO | open | TAKASAGO-general-validation,SANKI-general-validation,KANDENKO-general-validation | 専門工事層の新菱は、建築コスト急騰期（整列デフレーター FY2020→FY2022 +9.7%）に単体粗利率が18.1→15.4%（−2.7pt）と、総合建設並みの採算圧縮を負担した（連結では−0.7pt）。『専門工事層は急騰期に圧縮を負担しない（−1pt以内）』は利益率の範囲（単体/連結）で判定が割れ、層の位置は会社単位ではなく契約単位（元請工事か下請工事か）で決まる可能性がある。高砂（単体）・三機・関電工でも、元請工事の比率と急騰期の単体利益率の変化を確認すること。 |
| K-EXEO-GR-001 | H-XG-01 | EXEO（FY2022有価証券報告書 S-EIC-G-020、営業利益率系列 FY2020〜FY2023） | EXEO,KANDENKO | revalidated | general-CROSS-validation | 電気通信工事の上場大手EXEOは、建築コスト急騰期のFY2022に営業利益率が7.12%→5.19%（▲1.94pt）と同年で低下し、会社は要因に資材価格の高騰と不採算案件を挙げた。『専門工事層は逼迫期に約2年で価格を改定し同期間に採算を落とさない』という層構造は、主要顧客が単価・発注量を決める通信キャリアである専門工事会社には当てはまらない可能性がある（キャリア投資抑制が同年に重なり寄与は未分離）。 |

## 記録訂正（1、shared/record_corrections.md）

| 誤りのある記録 | 問題 | 訂正記録 |
|---|---|---|
| C-KANDENKO-G-015 | 東電向け売上比率低下の解釈：FY2021以降の収益認識基準（東電PG支給材の純額表示）による会計要因約5.2ptを含む | C-KANDENKO-GR-006 |
