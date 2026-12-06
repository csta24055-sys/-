# 証拠パック｜KANEMATSU｜general（正本台帳からの自動生成・引用は各レコードIDで行う）

## 法人同定

```json
{
 "status": "verified",
 "legal_name": "兼松株式会社",
 "legal_name_en": "KANEMATSU CORPORATION",
 "corporate_number": "7140001005647",
 "securities_code": "8020",
 "listed": true,
 "established": "1918-03-18（株式会社兼松商店設立。前身は1889-08-15創業の豪州貿易兼松房治郎商店）",
 "headquarters": "登記上の本店：神戸市中央区伊藤町119番地、本社：東京都千代田区丸の内（2022年11月移転）",
 "boundaries": [
  {
   "period": "1918-1967",
   "entity": "兼松商店／兼松株式会社",
   "relation": "self",
   "scope_note": "単体中心（連結開示期以前）",
   "source_ids": [
    "S-KANEMATSU-G-001",
    "S-KANEMATSU-G-005"
   ]
  },
  {
   "period": "1967-1999",
   "entity": "兼松江商（1990年以降兼松）",
   "relation": "merger",
   "scope_note": "江商との合併。繊維・非繊維を含む総合商社型",
   "source_ids": [
    "S-KANEMATSU-G-001"
   ]
  },
  {
   "period": "1999-2002",
   "entity": "兼松",
   "relation": "self",
   "scope_note": "構造改革で専門商社化、本社人員を約6割削減（二次資料）",
   "source_ids": [
    "S-KANEMATSU-G-001",
    "S-KANEMATSU-G-006"
   ]
  },
  {
   "period": "2003-2014",
   "entity": "兼松",
   "relation": "self",
   "scope_note": "J-GAAP連結。売上高は総額基準",
   "source_ids": [
    "S-KANEMATSU-G-003"
   ]
  },
  {
   "period": "2014-現在",
   "entity": "兼松",
   "relation": "self",
   "scope_note": "IFRS連結。収益は純額寄りでJ-GAAP売上高と非連続。FY2024末に連結子会社109社・持分法26社",
   "source_ids": [
    "S-KANEMATSU-G-001",
    "S-KANEMATSU-G-004"
   ]
  },
  {
   "period": "2025-04以降",
   "entity": "兼松（兼松トレーディング除外）",
   "relation": "self",
   "scope_note": "鉄鋼貿易子会社を阪和興業へ全株譲渡し連結から外れる",
   "source_ids": [
    "S-KANEMATSU-G-001"
   ]
  }
 ],
 "consolidation_notes": "法人番号は本タスクで未確認（null）。FY2014以降はIFRS連結、それ以前はJ-GAAP。2023年に兼松エレクトロニクスと兼松サステックを完全子会社化しており、従業員・収益の増加にM&A・連結範囲変更の寄与が含まれうる。2026-01-01に1対2の株式分割。",
 "single_source_fields": [],
 "verification_issues": [],
 "source_ids": [
  "S-KANEMATSU-G-001",
  "S-KANEMATSU-G-002",
  "S-KANEMATSU-G-003",
  "S-KANEMATSU-G-004",
  "S-KANEMATSU-G-005",
  "S-KANEMATSU-G-006",
  "S-KANEMATSU-E-001",
  "S-KANEMATSU-E-002",
  "S-KANEMATSU-E-004",
  "S-KANEMATSU-E2-009",
  "S-KANEMATSU-E2-010"
 ]
}
```

## 資料（17）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-007 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2001-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 8020.T (Kanematsu Corporation) | https://query1.finance.yahoo.com/v8/finance/chart/8020.T?range=max&interval=1mo&events=div,split |
| S-KANEMATSU-G-001 | securities_report | 兼松株式会社（EDINET提出） | 2025-06-26 | FY2024 (2024-04〜2025-03) | partial | S-KANEMATSU-E-001 | 兼松株式会社 有価証券報告書 第131期（2024年4月〜2025年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100W7BP.pdf |
| S-KANEMATSU-G-002 | securities_report | 兼松株式会社（EDINET提出） | 2026-11-12 | FY2026中間 (2026-04〜2026-09)、比較列にFY2025通期 | partial |  | 兼松株式会社 半期報告書 第133期中（2026年4月〜2026年9月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100ZF30.pdf |
| S-KANEMATSU-G-003 | securities_report | 兼松株式会社（EDINET提出） | 2015-06 | FY2014 (2014-04〜2015-03)、5年推移FY2010-2014 | partial | S-KANEMATSU-E-002 | 兼松株式会社 有価証券報告書 第121期（2014年4月〜2015年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100531W.pdf |
| S-KANEMATSU-G-004 | securities_report | 兼松株式会社（EDINET提出） | 2017-06 | FY2016 (2016-04〜2017-03)、IFRS移行後FY2014-2 | partial |  | 兼松株式会社 有価証券報告書 第123期（2016年4月〜2017年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100AKTK.pdf |
| S-KANEMATSU-G-005 | academic_paper | 神戸大学経済経営研究所 | 2010 | 創業〜第二次大戦期 | partial |  | 藤村聡『兼松は語る〜『兼松史料』で読み解く戦前期の歩み〜』（兼松資料叢書 別巻）神戸大学経済経営研究所 2010 | https://www.rieb.kobe-u.ac.jp/research/publication/kanematsu_japan-australia/file/historical.bekkan.pdf |
| S-KANEMATSU-G-006 | news | the-shashi.com（二次集約・解説サイト） | 2026-10-15 | 1999-2002 構造改革ほか（有報・決算短信・日経ビジネスを出典と表示） | full |  | 総合商社からの撤退｜1999年・兼松の決断（the-shashi.com 解説記事、2026-10-15更新） | https://the-shashi.com/tse/8020/decisions/structural-reform-1999/ |
| S-KANEMATSU-G-007 | diet_record | 国立国会図書館 国会会議録検索システム | 2016-10-27 | 2016年のSBS米契約をめぐる質疑 | partial |  | 第192回国会 環太平洋パートナーシップ協定等に関する特別委員会 2016-10-27 村岡敏英委員発言（国会会議録） | https://kokkai.ndl.go.jp/txt/119204011X00820161027/279 |
| S-KANEMATSU-G-008 | recruitment | 兼松株式会社 | 2026 | 2026年度新卒採用選考開始時点の公式ページ | partial |  | 兼松株式会社 採用情報トップページ（会社公式サイト） | https://www.kanematsu.co.jp/recruit/ |
| S-TRS-G-001 | securities_report | 兼松株式会社（会社IRサイト掲載、EDINET提出書類と同一体裁） | 2026-06-22 | FY2025 (2025-04〜2026-03) | partial |  | 兼松株式会社 有価証券報告書 第132期（2025年4月〜2026年3月） | https://www.kanematsu.co.jp/securities_reports/SR_2026_4q |
| S-TRS-G-002 | securities_report | 兼松株式会社（会社IRサイト掲載） | 2020-06-24 | FY2019 (2019-04〜2020-03) | partial |  | 兼松株式会社 有価証券報告書 第126期（2019年4月〜2020年3月） | https://www.kanematsu.co.jp/securities_reports/SR_2020_4q |
| S-TRS-G-003 | securities_report | 兼松株式会社（会社IRサイト掲載） | 2022-06-24 | FY2021 (2021-04〜2022-03) | partial |  | 兼松株式会社 有価証券報告書 第128期（2021年4月〜2022年3月） | https://www.kanematsu.co.jp/securities_reports/SR_2022_4q |
| S-TRS-G-004 | securities_report | 兼松株式会社（会社IRサイト掲載） | 2023-06-27 | FY2022 (2022-04〜2023-03) | partial |  | 兼松株式会社 有価証券報告書 第129期（2022年4月〜2023年3月） | https://www.kanematsu.co.jp/securities_reports/SR_2023_4q |
| S-TRS-G-005 | securities_report | 兼松株式会社（会社IRサイト掲載） | 2011-06-23 | FY2010 (2010-04〜2011-03) | partial |  | 兼松株式会社 有価証券報告書 第117期（2010年4月〜2011年3月） | https://www.kanematsu.co.jp/securities_reports/SR_2011_4q |
| S-TRS-G-006 | securities_report | 兼松株式会社（会社IRサイト掲載） | 2006-06-28 | FY2005 (2005-04〜2006-03) | partial |  | 兼松株式会社 有価証券報告書 第112期（2005年4月〜2006年3月） | https://www.kanematsu.co.jp/securities_reports/SR_2006_4q_1 |
| S-TRS-G-007 | earnings_release | 兼松株式会社（TDnet適時開示、IRサイト経由） | 2026-05-08 | FY2025 (2025-04〜2026-03) | partial |  | 兼松株式会社 2026年3月期 決算短信〔IFRS〕（連結） | https://ssl4.eir-parts.net/doc/8020/tdnet/2800395/00.pdf |
| S-TRS-G-008 | earnings_release | 兼松株式会社（TDnet適時開示、IRサイト経由） | 2025-05-08 | FY2024 (2024-04〜2025-03) | partial |  | 兼松株式会社 2025年3月期 決算短信〔IFRS〕（連結） | https://ssl4.eir-parts.net/doc/8020/tdnet/2603689/00.pdf |

## 査読記録の範囲と限界（17）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-KANEMATSU-G-001 | S-KANEMATSU-G-001 | partial | 185頁超の有報の財務諸表注記・リスク・ガバナンスの大半、子会社一覧詳細は未精読。 |
| R-KANEMATSU-G-002 | S-KANEMATSU-G-002 | partial | セグメント詳細、財務諸表注記は未精読。FY2025通期の有報本体は未取得。 |
| R-KANEMATSU-G-003 | S-KANEMATSU-G-003 | partial | 事業内容・人事・役員は未精読。 |
| R-KANEMATSU-G-004 | S-KANEMATSU-G-004 | partial | 他節は未精読。 |
| R-KANEMATSU-G-005 | S-KANEMATSU-G-005 | partial | 本文約69万字は大部分を精読していない。章題レベルの把握で、内容の事実認定は限定的。 |
| R-KANEMATSU-G-006 | S-KANEMATSU-G-006 | full | 二次情報で、独自の考察(筆者見解)を含む。数値は有報・決算短信由来と表示されるが原典未照合。他の検索結果には債務免除額が1,500億円・1,700億円と記す記載があり未照合。 |
| R-KANEMATSU-G-007 | S-KANEMATSU-G-007 | excerpt | 前後の議論・結論、事実関係の真偽は未確認。議員発言であり当事者の主張ではない。 |
| R-KANEMATSU-G-008 | S-KANEMATSU-G-008 | partial | 職種別・初期配属・研修・離職の詳細ページは未取得。 |
| R-TRS-G-001 | S-TRS-G-001 | partial | 190頁中の上記以外は未通読。会社IRサイト掲載版でEDINET原本とのハッシュ照合はしていない。自社開示で独立性は低い。 |
| R-TRS-G-002 | S-TRS-G-002 | partial | セグメント利益は営業活動利益ベースのみ（当期利益ベース未開示）。他章未読。 |
| R-TRS-G-003 | S-TRS-G-003 | partial | 他章未読。 |
| R-TRS-G-004 | S-TRS-G-004 | partial | 他章未読。 |
| R-TRS-G-005 | S-TRS-G-005 | partial | J-GAAPで後年のIFRS値と非連続。他章未読。 |
| R-TRS-G-006 | S-TRS-G-006 | partial | 49頁中の役員の状況のみ精読。 |
| R-TRS-G-007 | S-TRS-G-007 | partial | 速報（非監査）。 |
| R-TRS-G-008 | S-TRS-G-008 | partial | 速報。 |
| R-TRS-G-009 | S-KANEMATSU-G-004 | partial | 他章未読。 |

## 主張（68）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-KANEMATSU-G-001 | fact | 1889-1918 | history | 創業者兼松房治郎が1889年8月15日に神戸で開いた「豪州貿易兼松房治郎商店」を前身として、1918年3月18日に株式会社兼松商店が設立された（本店神戸、支店は東京・シドニー）。 | S-KANEMATSU-G-001@【沿革】(support) | 自社記述。創業時の経営実態は別資料が必要。 |
| C-KANEMATSU-G-002 | fact | 1922-1970 | history,governance | 1922年にシドニー支店をF.Kanematsu (Australia) Ltd.に改組し、1943年に兼松株式会社へ改称、1952年に本部機構を神戸から大阪へ移管、1970年に東京支社を本社とした。 | S-KANEMATSU-G-001@【沿革】(support) | 移管の背景理由は沿革に記載なし。 |
| C-KANEMATSU-G-003 | fact | 1967-1990 | history | 1967年に江商株式会社と合併し「兼松江商株式会社」となり、1990年1月に「兼松株式会社」へ改称した。 | S-KANEMATSU-G-001@【沿革】(support) | 合併後の統合の実態（人事・事業重複整理）は未確認。 |
| C-KANEMATSU-G-004 | fact | 1968-1974 | history,business | 1960〜70年代に事業別の子会社が相次いで設立された：1968年兼松電子サービス（現兼松エレクトロニクス）、1970年兼松江商鉄鋼販売（現兼松トレーディング）、1974年兼松コンピューターシステム（現兼松コミュニケーションズ）。 | S-KANEMATSU-G-001@【沿革】(support) | 設立の動機は沿革に記載なし。 |
| C-KANEMATSU-G-005 | fact | 1999 | history | 1999年5月に「構造改革計画」を発表し「第二の創業」に取り組んだ。 | S-KANEMATSU-G-001@【沿革】1999年5月(support) | 内容の詳細は有報沿革に記載がない。 |
| C-KANEMATSU-G-006 | fact | 1999-2000 | history,finance | 構造改革計画は減資337億円・第三者割当増資208億円・3行庫（東京三菱銀行・第一勧業銀行・農林中金）による1,550億円の債務免除を柱とし、食料・IT・鉄鋼・プラント・ライフサイエンス・エネルギー等の4部門に事業を絞り、総合商社の看板を外して専門商社へ転じたと整理されている。 | S-KANEMATSU-G-006@概要・内容(support) | 二次情報。債務免除額は他の記述で1,500億円/1,700億円とする例が検索結果にあり未照合。「4部門」と列挙数の不整合は原記事のまま。 |
| C-KANEMATSU-G-007 | fact | 1998-1999 | history,finance | 1999年3月期の連結は経常損失75億円・当期純損失415億円・自己資本8億円、ネット有利子負債7,910億円で、監査法人が整理損の未計上なら「不適正」の可能性を示し、メインバンクが骨子をまとめた経緯が記されている。 | S-KANEMATSU-G-006@背景(support) | 原典(決算短信・日経ビジネス1999-05-31)未確認。 |
| C-KANEMATSU-G-008 | fact | 1999-2000 | history,leaders,employment | 構造改革では本社人員が1999年3月末1,938名から2000年3月末785名へ減り、本部制を廃して4部門に再編され、繊維事業の譲渡・紙パルプ営業譲渡・住宅建材撤退が行われ、社長には東京三菱銀行出身の倉地正氏が就いたとされる。 | S-KANEMATSU-G-006@内容(support) | 二次情報。社長就任年の細部は未確認。 |
| C-KANEMATSU-G-009 | fact | 2000-2013 | history,finance,market | 復配は構造改革後15期を要したとされ、利益回復後も長期無配だった。 | S-KANEMATSU-G-006@考察(support) | 無配期間の正確な年は一次資料(配当履歴)で未確認。 |
| C-KANEMATSU-G-010 | fact | 1900-1901 | history,culture | 明治34年（1901年）恐慌期に、専門知識を持つ中途採用者・成果主義的給与・ガバナンスの誤りを背景に蚕糸部が暴走し、正金銀行の救援とリストラを受けたという章立てが歴史研究書に存在する。 | S-KANEMATSU-G-005@目次 第1部Ⅳ(support) | 本文未精読のため原因認定は保留。 |
| C-KANEMATSU-G-011 | fact | 1920-1930s | history,external | 戦間期には反動不況、関東大震災、渡辺銀行破綻・鈴木商店崩壊、日豪貿易戦争を経験し、会計改革・経営機構刷新・豪州兼松設立が行われた（章立て）。 | S-KANEMATSU-G-005@目次 第3部(support) | 本文未精読。 |
| C-KANEMATSU-G-012 | fact | 1914-1918 | history,culture,employment | 大戦期（第一次世界大戦期）に寄宿舎・夜間講習、兼松奨励会、定年制度、「〈K〉式」社風といった人材育成・社内統治の仕組みが整備されたことが歴史研究書の章題に示される。 | S-KANEMATSU-G-005@目次 第2部Ⅲ(support) | 本文未精読。現行の人事制度との連続性は未確認。 |
| C-KANEMATSU-G-013 | fact | 1900-1930s | history,business | 羊毛取引は創業以来の中核で、研究書の章題には「世界最大の羊毛商社へ」「自己勘定取引の開始」「オーストラリアの羊毛学校」とある。 | S-KANEMATSU-G-005@目次 羊毛取引のイノベーション(support) | 「世界最大」の主張は本文未確認。 |
| C-KANEMATSU-G-014 | fact | 2005-2023 | history,finance,business | 2005年に新東亜交易、2014年12月に兼松日産農林（現兼松サステック）の過半数株式を取得し、2016年に三菱電機の子会社ダイヤモンドテレコムを吸収合併、2023年5月に兼松エレクトロニクス、同6月に兼松サステックを完全子会社化した。 | S-KANEMATSU-G-001@【沿革】(support) | 取得価格・動機は沿革に記載なし。 |
| C-KANEMATSU-G-015 | fact | 1961-2023 | market,history | 1961年大阪証券取引所に上場（2010年上場廃止）、1973年東京証券取引所上場（2022年プライム移行）、名古屋証券取引所は2003年上場廃止、子会社兼松エレクトロニクスは2023年に上場廃止となった。 | S-KANEMATSU-G-001@【沿革】(support) |  |
| C-KANEMATSU-G-016 | fact | 2025 | history,business,finance | 2025年4月1日に連結子会社の兼松トレーディング（鉄鋼貿易系）の全株式を阪和興業へ譲渡し、2025年3月期末は売却目的保有の処分グループに分類した。 | S-KANEMATSU-G-001@【沿革】・【事業の内容】注・注記37(support) | 譲渡価格・利益影響は未確認（注記未精読）。 |
| C-KANEMATSU-G-017 | fact | FY2024末 | business | 2025年3月31日現在の連結は連結子会社109社・持分法適用26社の計135社で、事業区分はICTソリューション、電子・デバイス、食料、鉄鋼・素材・プラント、車両・航空、その他、海外現地法人。 | S-KANEMATSU-G-001@【事業の内容】(support) |  |
| C-KANEMATSU-G-018 | fact | FY2024 | business,governance | 2024年4月1日の組織再編に伴い当連結会計年度から報告セグメントを変更した。 | S-KANEMATSU-G-001@【事業の内容】(support) | 旧区分との対応は注記6の精読が必要（未実施）。 |
| C-KANEMATSU-G-019 | fact | FY2023-2024 | business,finance | FY2024のセグメント利益（親会社帰属）は、ICTソリューション9,970、電子・デバイス7,031、食料3,063、鉄鋼・素材・プラント4,015、車両・航空3,184（百万円）で、前期（FY2023、組替後）は9,336、5,318、3,480、1,927、2,951。 | S-KANEMATSU-G-001@注記6 セグメント情報(support) | FY2023は組替後。旧セグメント区分は未確認。 |
| C-KANEMATSU-G-020 | inference | FY2024 | business,finance | FY2024ではICTソリューションと電子・デバイスの合計セグメント利益が17,001百万円で報告セグメント計27,266百万円の約62%を占め、収益最大の食料（357,536百万円）の利益は3,063百万円（収益対比約0.9%）にとどまる。 | S-KANEMATSU-G-001@注記6（算術）(support) | セグメント内部の費用配賦や純額/総額表示の差で比較可能性に限界。 |
| C-KANEMATSU-G-021 | fact | 2025-03-31 | employment,business | 連結従業員8,644名のうち電子・デバイスが3,769名（約44%）で、兼松コミュニケーションズ（携帯販売）は174店舗他で1,737名・臨時1,150名と、販売店舗を持つ子会社が従業員構成を押し上げている。 | S-KANEMATSU-G-001@【従業員の状況】・【主要な設備の状況】(support) | 従業員数は就業人員。 |
| C-KANEMATSU-G-022 | fact | 2025-03-31 | employment,mid | 提出会社（兼松単体）の従業員は821名（他社出向受入13名含み出向127名除き707名）、平均年齢38.2歳、平均勤続12.7年、平均年間給与11,434,189円で、セグメント別では食料213名・全社共通260名が多い。 | S-KANEMATSU-G-001@【従業員の状況】(2)(support) | 賞与・時間外含む。 |
| C-KANEMATSU-G-023 | inference | 2025-03-31 | business,governance | 提出会社の従業員は連結（8,644名）の約1割で、現場業務は主に子会社が担い、親会社は商社機能（取扱）とグループ管理を担う構図と推測される。 | S-KANEMATSU-G-001@【従業員の状況】(1)(2)(support) | 親会社各部の実務内容は未確認。 |
| C-KANEMATSU-G-024 | fact | FY2023-2024 | finance | FY2024に重要な設備投資はなく、セグメント資本的支出（使用権資産除く）はFY2023で連結5,499百万円と、設備投資は小さい。 | S-KANEMATSU-G-001@【設備投資等の概要】、注記6(support) | FY2024の資本的支出は注記表の続きで未精読。 |
| C-KANEMATSU-G-025 | fact | FY2024-2026 | finance | 中期経営計画「integration 1.0」（2024年4月〜2027年3月）の目標は最終年度に当期利益350億円・ROE16〜18%程度・ROIC8%以上・ネットDER1.0倍程度で、FY2024実績は274億円・16.5%・7.6%・0.69倍である。 | S-KANEMATSU-G-001@【経営方針…】(support) | 目標達成の確度は評価していない。 |
| C-KANEMATSU-G-026 | fact | FY2024-2026 | finance | 同計画の資本配分は3年累計で調整後営業CF1,100億円と資産入替100億円に対し、株主還元約270億円、ICT中心のDX関連約400億円、強みの分野（GX含む）約200億円、基盤事業約330億円を配分する方針である。 | S-KANEMATSU-G-001@【経営方針…】資本配分方針(support) | 計画値で実績配分ではない。 |
| C-KANEMATSU-G-027 | fact | FY2024 | finance,governance | 政策保有株式は計画期間に約100億円縮減し連結資本比10%以下とする方針で、FY2024に100億円超を売却し比率8.9%と前倒し達成した。 | S-KANEMATSU-G-001@政策保有株式(support) |  |
| C-KANEMATSU-G-028 | fact | FY2024 | finance,market | 株主還元は年間配当下限を90円から105円へ引き上げる累進配当と総還元性向30〜35%で、FY2024の総還元性向は31.9%である。 | S-KANEMATSU-G-001@【経営方針…】/配当(support) | 2026年1月に1対2の株式分割があり比較には調整が必要。 |
| C-KANEMATSU-G-029 | fact | FY2025 | finance | FY2025（2026年3月期）通期は収益1兆676億円、親会社帰属利益325億円、総資産7,330億円、営業CF576億円で、FY2025見通し（収益1.1兆円、利益300億円）に対し利益は上回り収益はやや下回った。 | S-KANEMATSU-G-002@【主要な経営指標等】比較列(support); S-KANEMATSU-G-001@今後の見通し(support) | FY2025の有報本体は未取得。 |
| C-KANEMATSU-G-030 | fact | FY2026H1 | finance,business | FY2026上期（2026年4〜9月）は収益5,719億円（+11.4%）、親会社帰属中間利益244億円（+51.3%）で、ICT・半導体部品・製造装置、食品、畜産、エネルギー等が寄与した。 | S-KANEMATSU-G-002@事業の状況(support) | 上期のみで通期保証ではない。 |
| C-KANEMATSU-G-031 | fact | 2026-10 | finance,business,external | 2026年10月27日の取締役会で、兼松エレクトロニクスの持分法適用会社GSXの株式について、アクセンチュアによる公開買付けに応募せず、成立後のGSX自己株式取得に応じる契約を決議し、成立・売却時に当期利益が約145億円増加する見込みとされた。 | S-KANEMATSU-G-002@後発事象(support) | 成立は開示時点で未確定。 |
| C-KANEMATSU-G-032 | fact | 2026-01 | market | 2026年1月1日付で普通株式1株を2株に分割した。 | S-KANEMATSU-G-002@注記(support) |  |
| C-KANEMATSU-G-033 | fact | FY2010-2014 | finance | J-GAAP時代の連結売上高はFY2010の9,369億円からFY2014の1兆1,171億円、当期純利益は92億円から115億円、自己資本比率は8.5%から19.6%へ改善した。 | S-KANEMATSU-G-003@【主要な経営指標等の推移】(support) | 基準はJ-GAAP。 |
| C-KANEMATSU-G-034 | fact | FY2014-2016 | finance | IFRS移行後、FY2014の収益は7,042億円となる一方、同年の売上高（従来指標）は1兆1,082億円と併記され、収益の定義差により長期比較に連続性がない。 | S-KANEMATSU-G-004@【主要な経営指標等の推移】(support) | 差の内訳（純額表示等）は未確認。 |
| C-KANEMATSU-G-035 | fact | FY2020-2024 | finance,employment | FY2020〜FY2024の連結収益は6,491億円→7,680→9,114→9,860→1兆509億円、親会社帰属当期利益は133億円→160→186→232→275億円と5期連続で増加し、従業員数は7,296名→8,644名に増えた。 | S-KANEMATSU-G-001@【主要な経営指標等の推移】(support) | M&A・連結範囲変更の寄与は未分解。 |
| C-KANEMATSU-G-036 | fact | FY2020-2024 | finance | 親会社所有者帰属持分はFY2020の1,439億円、FY2021の1,595億円から、FY2022（2023年3月期）に1,285億円へ減少し比率は19.0%に低下したのち、FY2023は1,593億円、FY2024は1,739億円となった。 | S-KANEMATSU-G-001@【主要な経営指標等の推移】(support) | FY2022の減少要因は未確認（有報本体未精読）。 |
| C-KANEMATSU-G-037 | fact | 2017-2025 | leaders,governance | 取締役会長谷川薫（1981年入社、電子・デバイス部門長を経て2017年社長）と代表取締役社長宮部佳也（1983年入社、電子機器部長・車両・航空部門長を経て2021年社長）はいずれも兼松江商入社で、電子・IT系と車両・航空系の営業部門出身である。 | S-KANEMATSU-G-001@【役員の状況】(support) | 公開役員。2名のみで一般化は不可。 |
| C-KANEMATSU-G-038 | fact | 2025 | governance,leaders | 財務・経理担当の取締役は財務部長・営業経理部長の経歴を持つ者で、企画・IT企画担当の取締役常務執行役員は財務部長・主計部長出身であるなど、管理部門出身の取締役が経営企画を担う。 | S-KANEMATSU-G-001@【役員の状況】(support) |  |
| C-KANEMATSU-G-039 | fact | 2014 | governance | 2014年6月に執行役員制度の拡充に伴い取締役が退任して執行役員となる扱いが行われ、現社長・会長もその際に取締役を退任し常務執行役員に就いた経歴を持つ。 | S-KANEMATSU-G-001@【役員の状況】略歴(support) | 制度拡充の目的は本文未確認。 |
| C-KANEMATSU-G-040 | fact | 2025-06 | governance | 2025年6月26日現在の取締役・監査役の構成は男性9名女性2名で、社外取締役は田原祐子（経営コンサル・大学教授）、田中一弘（元日本興業銀行・一橋大学教授）、笹宏行（元オリンパス社長）で、社外監査役2名を置く。 | S-KANEMATSU-G-001@【役員の状況】(support) | 取締役会全体の定員は未集計。 |
| C-KANEMATSU-G-041 | fact | 1999-2021 | leaders | 1999年の再建時の社長は東京三菱銀行（主取引銀行）出身者で、その後の社長として2004年三輪徳泰、2010年下嶋政幸、2017年谷川薫、2021年宮部佳也が挙げられている。 | S-KANEMATSU-G-006@歴代社長(support) | 二次情報。三輪・下嶋の経歴は未確認。 |
| C-KANEMATSU-G-042 | fact | 2025-03-31 | market,governance | 大株主は2025年3月末で日本マスタートラスト信託銀行（信託口）17.20%、日本カストディ銀行（信託口）5,743千株、ステート・ストリート関連等の機関投資家・信託口で、特定の親会社・事業会社筆頭株主は見られない。 | S-KANEMATSU-G-001@【大株主の状況】(support) | 信託口の実質保有者は不明。上位全10位は未集計。 |
| C-KANEMATSU-G-043 | fact | 2001-2026 | market | 株価（8020.T、分割・配当調整済み月次終値）は2001年1月の392.5円から2026年12月4日の2,639円、年率約7.65%の上昇、2001年5月〜2009年10月に最大約85%下落した。 | S-CORE-007@RUN-CORE-MARKET-001/summary.csv(support) | 二次集約データ。配当は含まれない価格。 |
| C-KANEMATSU-G-044 | fact | FY2020-2024 | market,finance | FY2024末の連結ベースPERは7.65倍（FY2020は9.32倍）、親会社所有者帰属持分当期利益率は16.5%（FY2020は9.7%）であった。 | S-KANEMATSU-G-001@【主要な経営指標等の推移】(support) | PER算定の株価基準日は有報記載のとおり。 |
| C-KANEMATSU-G-045 | fact | FY2024 | employment,culture | 人的資本KPIとして、女性管理職比率5.9%（目標10%へ上方修正）、男性育児休業取得率85.7%、女性・外国籍の採用比率34.7%（2年平均、目標35%維持）、エンゲージメントスコア62.0%（グローバル上位10%平均を目標、2024年実績72%）、有給取得率71.2%、フルフレックス利用率80.3%が開示されている。 | S-KANEMATSU-G-001@【サステナビリティ】人的資本(support) | 提出会社ベースと記載。離職率は確認していない。 |
| C-KANEMATSU-G-046 | fact | FY2024 | employment,mid,young | 人材育成として、2007年からのビジネスプラン策定研修（約半年のチーム課題と社内発表）、DX研修（受講割合57.6%、目標70%）、グループ内ICT企業との人材交流、GXアクセラレーターの組織、属人的配置から脱却するタレントマネジメントの導入が記載されている。 | S-KANEMATSU-G-001@【サステナビリティ】人材育成方針(support) | 実際の配属・異動の実績データは未取得。 |
| C-KANEMATSU-G-047 | fact | FY2024 | culture | 経営の基本理念は創業主意「わが国の福利を増進するの分子を播種栽培す」と1967年制定の「われらの信条」（開拓者精神、適正利潤、組織とルール、人間理解）で、組織づくりのコアバリューとして個性を活かす・フラット&リスペクト・チャレンジをサポート・働き方に選択肢の4つを定める。 | S-KANEMATSU-G-001@【経営方針…】、環境整備方針(support) | 理念と実際の行動の一致は別途評価。 |
| C-KANEMATSU-G-048 | fact | FY2024 | technology,business | 研究開発費はFY2024に1,232百万円で、ICTソリューションのセキュリティ・マネージドサービスや生成AI・データ利活用のサービス開発が中心である。 | S-KANEMATSU-G-001@【研究開発活動】(support) | 特許・共同研究は未調査。 |
| C-KANEMATSU-G-049 | fact | 2016 | external,business,supplement | 2016年の国会質疑で、兼松と福井精米とのSBS（売買同時契約）米契約をめぐり、福井精米が品質保証に係る債務不履行に基づく損害賠償を求める民事訴訟の意向を持つことを農林水産省担当者が把握していたと議員が指摘した。 | S-KANEMATSU-G-007@村岡敏英委員発言(support) | 質疑の結論・訴訟結果は未確認。食料（米）取引が制度（TPP・SBS）の影響を受ける例として文脈的に扱う。 |
| C-KANEMATSU-G-050 | fact | 2026 | young,employment,business | 採用公式ページは新卒採用（2026年度選考開始）とキャリア採用（原則人材紹介経由）を設け、事業部は食品第一・第二部、畜産第一〜第三部、穀物部、鉄鋼貿易部、特殊鋼貿易部、半導体装置部、電子材料部、航空宇宙部、車両・車載部品第一・第二部などから成る。 | S-KANEMATSU-G-008@採用情報・事業紹介メニュー(support) | 初期配属方針・職種区分・研修の詳細ページは未取得。 |
| C-KANEMATSU-G-051 | interpretation | 2025-2026 | business,history | 子会社主体の事業構造では、鉄鋼貿易系子会社の売却（2025年）と持分法適用会社GSXの売却見込み（2026年）は、事業ポートフォリオの重心を電子・ICT系へ寄せる方向の動きと整合するが、同一方向への意図は有報から断定できない。 | S-KANEMATSU-G-001@注記37(support); S-KANEMATSU-G-002@後発事象(support) | GSX売却は電子・ICT系の資産の現金化であり、重心移動とは逆方向とも読める。 |
| C-KANEMATSU-G-052 | inference | FY2024 | business,governance,employment | 公式の計画はICT中心のDX関連に約400億円を配分するとしている一方、提出会社の従業員に占めるICTソリューション配属は5名にとどまり、ICT事業は子会社（兼松エレクトロニクス）に集約されている。 | S-KANEMATSU-G-001@資本配分方針と【従業員の状況】(2)(support) | 連結ICT従業員1,589名との区別が必要。配分が子会社投資か出資かは未確認。 |
| C-TRS-G-001 | fact | FY2025 | finance | 兼松の第132期（FY2025）有報では中期経営計画の名称が「integration 1.1」となり、最終年度（2027年3月期）目標は当期利益350億円・ROE16〜18%程度・ROIC8%以上・ネットDER1.0倍程度、FY2025実績は325億円・17.0%・9.1%・0.45倍である。 | S-TRS-G-001@経営方針 定量目標表 p.12(support) | 計画名称変更（1.0→1.1）の理由は未確認。 |
| C-TRS-G-002 | fact | FY2025 |  | FY2025のセグメント別親会社帰属当期利益はICTソリューション10,293、電子・デバイス10,916、食料5,374、鉄鋼・素材・プラント2,545、車両・航空3,548（計32,678百万円）、食料の収益合計は358,867百万円である。 | S-TRS-G-007@セグメント情報 Ⅱ当連結会計年度 p.14(support); S-TRS-G-001@注記 セグメント情報(support) | S-TRS-G-007とS-TRS-G-001は同一発行体の同系統資料。 |
| C-TRS-G-003 | inference | FY2020-FY2025 |  | 親会社帰属当期利益ベースの電子・IT系（FY2020-2022は電子・デバイス、FY2023以降はICT＋電子・デバイス）の利益構成比はFY2020 62.7%、FY2021 52.3%、FY2022 47.5%、FY2023 63.7%、FY2024 62.4%、FY2025 64.9%で、50%を下回ったのはFY2022のみ、40%を下回った期はない。 | S-TRS-G-003@注記 セグメント情報 前連結会計年度(support); S-TRS-G-004@注記 セグメント情報(support); S-TRS-G-007@セグメント情報 p.13-14(support); S-KANEMATSU-G-001@注記6 セグメント情報（FY2023組替後）(support) | 2024年にセグメント区分変更（ICT分離、航空の移管）。FY2023は組替後値。 |
| C-TRS-G-004 | fact | FY2022 |  | FY2022のセグメント別親会社帰属当期利益は電子・デバイス8,776、食料2,192、鉄鋼・素材・プラント6,694、車両・航空803百万円で、鉄鋼・素材・プラントが前期3,259百万円から倍増し電子・デバイスの構成比を押し下げた。 | S-TRS-G-004@注記 セグメント情報 当連結会計年度(support) | 鉄鋼・素材・プラントの増益要因（エネルギー価格等）は本セグメント表のみでは特定していない。 |
| C-TRS-G-005 | inference | FY2009-FY2019 |  | 営業利益ベースの電子・IT系セグメントの利益構成比はFY2009 48.9%、FY2010 53.4%（J-GAAP、電子・ITは航空機を含む）、FY2015 57.8%、FY2016 65.6%、FY2018 62.9%、FY2019 68.8%（IFRS電子・デバイス）で、食料（食品・食糧）の営業利益/収益は0.64〜1.61%であった。 | S-TRS-G-005@セグメント情報 p.87-88(support); S-KANEMATSU-G-004@注記 セグメント情報 p.59-60(support); S-TRS-G-002@注記 セグメント情報 p.73-74(support) | 会計基準（J-GAAP/IFRS）・区分・利益定義が期間で異なるため水準比較は近似。FY2011-2014・FY2017は未取得。 |
| C-TRS-G-006 | fact | FY2009-FY2025 |  | セグメント区分と利益定義は、2010年度の5区分（電子・IT、食品・食糧、鉄鋼、機械・プラント、環境・素材、営業利益ベース）、FY2015-2023の4区分（電子・デバイス、食料、鉄鋼・素材・プラント、車両・航空）、2024年度からの5区分（ICTソリューション分離）と変遷し、FY2019有報までセグメント利益は営業活動に係る利益、FY2021有報では親会社帰属当期利益もセグメント利益として開示される。 | S-TRS-G-005@【セグメント情報】報告セグメントの概要(support); S-TRS-G-002@注記 セグメント情報(support); S-TRS-G-003@注記 セグメント情報(support); S-KANEMATSU-G-001@【事業の内容】・注記6(support) | FY2020有報（第127期）は未取得のため、当期利益ベースの開示開始年は確定していない。 |
| C-TRS-G-007 | fact | 2006-06 |  | 第112期（FY2005）有報の役員の状況では、代表取締役社長三輪徳泰は1969年兼松江商入社、航空機部長・電子機器・半導体本部長、2001年常務（IT部門〔半導体部・半導体装置部・航空機部〕担当）を経て2004年に社長、代表取締役会長倉地正は東京銀行出身（東京三菱銀行専務）で1999年に顧問を経て社長・2004年会長、代表取締役副社長浜川雅春は東京三菱銀行常務執行役員から2004年に就任した。 | S-TRS-G-006@【役員の状況】(support) | 略歴は会社記載の要約で、部門の利益寄与との関係は含まない。 |
| C-TRS-G-008 | fact | 2011-06 |  | 第117期（FY2010）有報の役員の状況では、代表取締役社長下嶋政幸は1974年兼松江商入社、東京本社IT統括室長・兼松米国会社社長、2006年取締役プラント部門担当、2009年常務（鉄鋼部門・人事・総務等）を経て2010年社長、代表取締役会長樫沢利博は東京銀行出身で三菱証券常勤監査役から2010年に当社代表取締役専務（企画・財務等）・2011年会長、代表取締役専務重元和夫は経理部長・主計部長・財務担当の経歴である。 | S-TRS-G-005@【役員の状況】(support) | 2011年6月時点の記載。 |
| C-TRS-G-009 | inference | 1999-2026 |  | 2004年以降の内部昇格社長4名（三輪2004、下嶋2010、谷川2017、宮部2021）はいずれも電子・IT系（航空機・半導体・IT統括を含む）の営業経歴を持ち、食料・鉄鋼を主経歴とする者や財務・経理出身の社長・会長はいない。財務出身者は代表取締役専務等にとどまり、1999〜2011年は主取引銀行出身者が社長または会長を占めた。 | S-TRS-G-006@【役員の状況】(support); S-TRS-G-005@【役員の状況】(support); S-KANEMATSU-G-001@【役員の状況】(support); S-KANEMATSU-G-006@歴代社長(support) | n=4の極小標本。下嶋はプラント・鉄鋼担当の経歴も併せ持つ混合型。2017年以前の会長の全数は未確認。 |
| C-TRS-G-010 | fact | FY2024-FY2025 |  | FY2024末に売却目的保有に分類された処分グループ（兼松トレーディング）の資産は18,076百万円で、うち営業債権及びその他の債権9,217百万円、FY2025末は残高なし。 | S-TRS-G-001@注記37 売却目的で保有する処分グループ(support) |  |
| C-TRS-G-011 | fact | FY2022 | finance,M&A | FY2022（2023年3月期）に兼松は兼松エレクトロニクス・兼松サステックの完全子会社化を目的とする公開買付け（2023年1〜3月）を実施し、短期借入金の増加で有利子負債が844億円増の2,279億円、ネット有利子負債が967億円増の1,479億円、親会社所有者帰属持分は資本剰余金の減少等で310億円減の1,285億円となり、ネットDERは1.15倍となった。 | S-TRS-G-004@財政状態の分析・公開買付けの記載(support) |  |
| C-TRS-G-012 | fact | FY2020-FY2025 |  | 兼松の営業債権及びその他の債権（流動）・棚卸資産・営業債務（百万円）はFY2020 207,285/99,711/182,980、FY2021 236,453/121,018/214,822、FY2022 245,890/156,071/206,609、FY2023 287,119/158,784/239,563、FY2024 254,127/155,597/208,695、FY2025 258,204/161,010/232,215である。 | S-TRS-G-003@連結財政状態計算書(support); S-TRS-G-004@連結財政状態計算書(support); S-TRS-G-008@連結財政状態計算書 前期列(support); S-TRS-G-001@連結財政状態計算書(support) | FY2024はC-TRS-G-010の処分グループ分が営業債権から除かれている。 |
| C-TRS-G-013 | fact | FY2024-FY2025 |  | FY2025の投資活動CFは△11,929百万円（FY2024は+1,363百万円）で、有形固定資産取得△4,425（前期△9,068）、子会社取得△6,370（前期△3,352）、その他の投資の売却+1,509（前期+12,113）等。期末ネット有利子負債は前期比257億円減の946億円、ネットDERは0.45倍。 | S-TRS-G-001@連結キャッシュ・フロー計算書 p.79、キャッシュ・フローの状況 p.31、財政状態(support) |  |
| C-TRS-G-014 | inference | FY2024-FY2025 | finance | 中計の3年累計配分方針（DX関連約400億円、強み分野約200億円、基盤事業約330億円）に対し、最初の2年（FY2024-2025）の投資的支出の総額（有形・無形資産取得、その他の投資取得、子会社取得、事業譲受、貸付）は約321億円で、ネットDERは目標1.0倍程度に対し0.45倍まで低下しており、計画された投資規模の実行は計画ペースを下回っている。 | S-TRS-G-001@連結キャッシュ・フロー計算書 p.79・定量目標表(support); S-KANEMATSU-G-001@経営方針 資本配分方針(support) | 「投資」の範囲が計画側で定義されておらず、運転資本投資・リース・FY2026予定分（GSX売却対価を含む）が未反映。基盤事業約330億円の内訳不明。 |
| C-TRS-G-015 | fact | 2026-03-31 | employment | 2026年3月末の連結従業員はICTソリューション1,652名、電子・デバイス3,857名、食料809名、鉄鋼・素材・プラント982名、車両・航空771名（計8,604名）、提出会社は861名でICTソリューション5名、電子・デバイス66名、食料231名である。 | S-TRS-G-001@【従業員の状況】p.69-70(support) |  |
| C-TRS-G-016 | fact | FY2015-FY2025 |  | 兼松の売上総利益/販管費（百万円）はFY2015 86,238/68,577、FY2016 100,139/76,163、FY2018 110,014/80,393、FY2019 110,904/82,716、FY2020 101,515/78,893、FY2021 111,801/85,103、FY2024 155,007/115,138、FY2025 168,914/123,100で、粗利が減少したのはFY2020（−8.5%、販管費−4.6%）のみである。 | S-KANEMATSU-G-004@連結損益計算書(support); S-TRS-G-002@連結損益計算書(support); S-TRS-G-003@連結損益計算書(support); S-TRS-G-001@連結損益計算書(support) | FY2017・FY2022・FY2023の販管費は本検証で未抽出。FY2019とFY2020は別資料間比較。 |

## 数値（174）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-025 | share_price_first_available_monthly_close | 2001-01-31 | 392.5 | JPY | listed share (ticker 8020.T) | S-CORE-007@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-026 | share_price_latest_monthly_close | 2026-12-04 | 2639.0 | JPY | listed share (ticker 8020.T) | S-CORE-007@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-027 | share_price_max_drawdown_monthly | 2001-05-31→2009-10-31 | -0.8507 | ratio | listed share (ticker 8020.T) | S-CORE-007@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-028 | share_price_cagr_ex_dividend | 2001-01-31〜2026-12-04 | 0.0765 | ratio/yr | listed share (ticker 8020.T) | S-CORE-007@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-KANEMATSU-G-001 | revenue | FY2020 (2020-04-01〜2021-03-31) | 649142 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-002 | gross_profit | FY2020 (2020-04-01〜2021-03-31) | 101515 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-003 | net_income_attributable_to_owners | FY2020 (2020-04-01〜2021-03-31) | 13315 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-004 | equity_attributable_to_owners | FY2020 (2020-04-01〜2021-03-31) | 143926 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-005 | operating_cash_flow | FY2020 (2020-04-01〜2021-03-31) | 36984 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-006 | employees_consolidated | FY2020 (2020-04-01〜2021-03-31) | 7296 | 人 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | 就業人員（臨時除く） |
| M-KANEMATSU-G-007 | revenue | FY2021 (2021-04-01〜2022-03-31) | 767963 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-008 | gross_profit | FY2021 (2021-04-01〜2022-03-31) | 111801 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-009 | net_income_attributable_to_owners | FY2021 (2021-04-01〜2022-03-31) | 15986 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-010 | equity_attributable_to_owners | FY2021 (2021-04-01〜2022-03-31) | 159484 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-011 | operating_cash_flow | FY2021 (2021-04-01〜2022-03-31) | 15382 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-012 | employees_consolidated | FY2021 (2021-04-01〜2022-03-31) | 7446 | 人 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | 就業人員（臨時除く） |
| M-KANEMATSU-G-013 | revenue | FY2022 (2022-04-01〜2023-03-31) | 911408 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-014 | gross_profit | FY2022 (2022-04-01〜2023-03-31) | 130894 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-015 | net_income_attributable_to_owners | FY2022 (2022-04-01〜2023-03-31) | 18575 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-016 | equity_attributable_to_owners | FY2022 (2022-04-01〜2023-03-31) | 128525 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-017 | operating_cash_flow | FY2022 (2022-04-01〜2023-03-31) | -296 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-018 | employees_consolidated | FY2022 (2022-04-01〜2023-03-31) | 7866 | 人 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | 就業人員（臨時除く） |
| M-KANEMATSU-G-019 | revenue | FY2023 (2023-04-01〜2024-03-31) | 985993 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-020 | gross_profit | FY2023 (2023-04-01〜2024-03-31) | 142557 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-021 | net_income_attributable_to_owners | FY2023 (2023-04-01〜2024-03-31) | 23218 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-022 | equity_attributable_to_owners | FY2023 (2023-04-01〜2024-03-31) | 159318 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-023 | operating_cash_flow | FY2023 (2023-04-01〜2024-03-31) | 35582 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-024 | employees_consolidated | FY2023 (2023-04-01〜2024-03-31) | 8353 | 人 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | 就業人員（臨時除く） |
| M-KANEMATSU-G-025 | revenue | FY2024 (2024-04-01〜2025-03-31) | 1050936 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-026 | gross_profit | FY2024 (2024-04-01〜2025-03-31) | 155007 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-027 | net_income_attributable_to_owners | FY2024 (2024-04-01〜2025-03-31) | 27469 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-028 | equity_attributable_to_owners | FY2024 (2024-04-01〜2025-03-31) | 173942 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-029 | operating_cash_flow | FY2024 (2024-04-01〜2025-03-31) | 58329 | 百万円 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | IFRS 原値 |
| M-KANEMATSU-G-030 | employees_consolidated | FY2024 (2024-04-01〜2025-03-31) | 8644 | 人 | 連結 | S-KANEMATSU-G-001@【主要な経営指標等の推移】表 | 就業人員（臨時除く） |
| M-KANEMATSU-G-031 | revenue | FY2025 (2025-04-01〜2026-03-31) | 1067665 | 百万円 | 連結 | S-KANEMATSU-G-002@【主要な経営指標等】比較列 | IFRS 原値 |
| M-KANEMATSU-G-032 | net_income_attributable_to_owners | FY2025 (2025-04-01〜2026-03-31) | 32523 | 百万円 | 連結 | S-KANEMATSU-G-002@【主要な経営指標等】比較列 | IFRS 原値 |
| M-KANEMATSU-G-033 | total_assets | FY2025 (2025-04-01〜2026-03-31) | 733009 | 百万円 | 連結 | S-KANEMATSU-G-002@【主要な経営指標等】比較列 | IFRS 原値 |
| M-KANEMATSU-G-034 | operating_cash_flow | FY2025 (2025-04-01〜2026-03-31) | 57663 | 百万円 | 連結 | S-KANEMATSU-G-002@【主要な経営指標等】比較列 | IFRS 原値 |
| M-KANEMATSU-G-035 | revenue | FY2026上期 (2026-04-01〜2026-09-30) | 571910 | 百万円 | 連結 | S-KANEMATSU-G-002@【主要な経営指標等】 | IFRS 原値 |
| M-KANEMATSU-G-036 | net_income_attributable_to_owners | FY2026上期 (2026-04-01〜2026-09-30) | 24414 | 百万円 | 連結 | S-KANEMATSU-G-002@【主要な経営指標等】 | IFRS 原値 |
| M-KANEMATSU-G-037 | net_income_attributable_to_owners | FY2010 (2010-04-01〜2011-03-31) | 9175 | 百万円 | 連結 | S-KANEMATSU-G-003@【主要な経営指標等の推移】 | J-GAAP 当期純利益 |
| M-KANEMATSU-G-038 | net_income_attributable_to_owners | FY2014 (2014-04-01〜2015-03-31) | 11470 | 百万円 | 連結 | S-KANEMATSU-G-003@【主要な経営指標等の推移】 | J-GAAP 当期純利益 |
| M-KANEMATSU-G-039 | sales_jgaap | FY2014 (2014-04-01〜2015-03-31) | 1117096 | 百万円 | 連結 | S-KANEMATSU-G-003@【主要な経営指標等の推移】 | J-GAAP 売上高（総額） |
| M-KANEMATSU-G-040 | equity_ratio | FY2010 (2010-04-01〜2011-03-31) | 8.5 | % | 連結 | S-KANEMATSU-G-003@【主要な経営指標等の推移】 | J-GAAP 自己資本比率 |
| M-KANEMATSU-G-041 | equity_ratio | FY2014 (2014-04-01〜2015-03-31) | 19.6 | % | 連結 | S-KANEMATSU-G-003@【主要な経営指標等の推移】 | J-GAAP 自己資本比率 |
| M-KANEMATSU-G-042 | employees_consolidated | FY2010 (2010-04-01〜2011-03-31) | 4770 | 人 | 連結 | S-KANEMATSU-G-003@【主要な経営指標等の推移】 | 就業人員 |
| M-KANEMATSU-G-043 | employees_consolidated | FY2014 (2014-04-01〜2015-03-31) | 6002 | 人 | 連結 | S-KANEMATSU-G-003@【主要な経営指標等の推移】 | 就業人員 |
| M-KANEMATSU-G-044 | revenue | FY2014 (2014-04-01〜2015-03-31) | 704211 | 百万円 | 連結 | S-KANEMATSU-G-004@【主要な経営指標等の推移】 | IFRS 収益（J-GAAP売上高と非連続） |
| M-KANEMATSU-G-045 | revenue | FY2016 (2016-04-01〜2017-03-31) | 675579 | 百万円 | 連結 | S-KANEMATSU-G-004@【主要な経営指標等の推移】 | IFRS 収益 |
| M-KANEMATSU-G-046 | net_income_attributable_to_owners | FY2016 (2016-04-01〜2017-03-31) | 8049 | 百万円 | 連結 | S-KANEMATSU-G-004@【主要な経営指標等の推移】 | IFRS |
| M-KANEMATSU-G-047 | segment_profit_ict_solution | FY2024 (2024-04-01〜2025-03-31) | 9970 | 百万円 | セグメント | S-KANEMATSU-G-001@注記6 セグメント情報 | 親会社帰属セグメント利益、IFRS |
| M-KANEMATSU-G-048 | segment_profit_electronics_devices | FY2024 (2024-04-01〜2025-03-31) | 7031 | 百万円 | セグメント | S-KANEMATSU-G-001@注記6 セグメント情報 | 親会社帰属セグメント利益、IFRS |
| M-KANEMATSU-G-049 | segment_profit_food | FY2024 (2024-04-01〜2025-03-31) | 3063 | 百万円 | セグメント | S-KANEMATSU-G-001@注記6 セグメント情報 | 親会社帰属セグメント利益、IFRS |
| M-KANEMATSU-G-050 | segment_profit_steel_materials_plant | FY2024 (2024-04-01〜2025-03-31) | 4015 | 百万円 | セグメント | S-KANEMATSU-G-001@注記6 セグメント情報 | 親会社帰属セグメント利益、IFRS |
| M-KANEMATSU-G-051 | segment_profit_vehicles_aerospace | FY2024 (2024-04-01〜2025-03-31) | 3184 | 百万円 | セグメント | S-KANEMATSU-G-001@注記6 セグメント情報 | 親会社帰属セグメント利益、IFRS |
| M-KANEMATSU-G-052 | segment_profit_ict_solution | FY2023 (2023-04-01〜2024-03-31) | 9336 | 百万円 | セグメント | S-KANEMATSU-G-001@注記6 セグメント情報（組替後） | 親会社帰属セグメント利益、IFRS |
| M-KANEMATSU-G-053 | segment_profit_electronics_devices | FY2023 (2023-04-01〜2024-03-31) | 5318 | 百万円 | セグメント | S-KANEMATSU-G-001@注記6 セグメント情報（組替後） | 親会社帰属セグメント利益、IFRS |
| M-KANEMATSU-G-054 | segment_profit_food | FY2023 (2023-04-01〜2024-03-31) | 3480 | 百万円 | セグメント | S-KANEMATSU-G-001@注記6 セグメント情報（組替後） | 親会社帰属セグメント利益、IFRS |
| M-KANEMATSU-G-055 | segment_profit_steel_materials_plant | FY2023 (2023-04-01〜2024-03-31) | 1927 | 百万円 | セグメント | S-KANEMATSU-G-001@注記6 セグメント情報（組替後） | 親会社帰属セグメント利益、IFRS |
| M-KANEMATSU-G-056 | segment_profit_vehicles_aerospace | FY2023 (2023-04-01〜2024-03-31) | 2951 | 百万円 | セグメント | S-KANEMATSU-G-001@注記6 セグメント情報（組替後） | 親会社帰属セグメント利益、IFRS |
| M-KANEMATSU-G-057 | employees_unconsolidated | 2025-03-31 | 821 | 人 | 単体 | S-KANEMATSU-G-001@【従業員の状況】(2) | 提出会社、臨時除く |
| M-KANEMATSU-G-058 | average_age_parent | 2025-03-31 | 38.2 | 歳 | 単体 | S-KANEMATSU-G-001@【従業員の状況】(2) |  |
| M-KANEMATSU-G-059 | average_tenure_parent | 2025-03-31 | 12.7 | 年 | 単体 | S-KANEMATSU-G-001@【従業員の状況】(2) |  |
| M-KANEMATSU-G-060 | average_annual_salary_parent | 2025-03-31 | 11434.189 | 千円 | 単体 | S-KANEMATSU-G-001@【従業員の状況】(2) | 賞与・時間外含む |
| M-KANEMATSU-G-061 | female_manager_ratio | FY2024 | 5.9 | % | 単体 | S-KANEMATSU-G-001@人的資本 環境整備方針KPI | 提出会社 |
| M-KANEMATSU-G-062 | male_parental_leave_rate | FY2024 | 85.7 | % | 単体 | S-KANEMATSU-G-001@人的資本 環境整備方針KPI | 提出会社 |
| M-KANEMATSU-G-063 | roe | FY2024 (2024-04-01〜2025-03-31) | 16.5 | % | 連結 | S-KANEMATSU-G-001@経営方針 目標表 | IFRS |
| M-KANEMATSU-G-064 | roic | FY2024 (2024-04-01〜2025-03-31) | 7.6 | % | 連結 | S-KANEMATSU-G-001@経営方針 目標表 | 当期利益/(有利子負債+自己資本) |
| M-KANEMATSU-G-065 | r_and_d_expense | FY2024 (2024-04-01〜2025-03-31) | 1232 | 百万円 | 連結 | S-KANEMATSU-G-001@【研究開発活動】 |  |
| M-KANEMATSU-G-066 | strategic_shareholdings_ratio | FY2024末 | 8.9 | % | 連結 | S-KANEMATSU-G-001@政策保有株式 | 連結資本合計比 |
| M-TRS-G-001 | segment_profit_lead_group_operating | FY2009 (2009-04-01〜2010-03-31) | 5783 | 百万円 | セグメント（電子・IT） | S-TRS-G-005@セグメント情報 前連結会計年度(平成21年度) p.87-88 | J-GAAP営業利益ベース（電子・ITは航空機を含む） |
| M-TRS-G-002 | segment_profit_reportable_total_operating | FY2009 (2009-04-01〜2010-03-31) | 11834 | 百万円 | 報告セグメント計 | S-TRS-G-005@セグメント情報 前連結会計年度(平成21年度) p.87-88 | J-GAAP営業利益ベース（電子・ITは航空機を含む） |
| M-TRS-G-003 | segment_profit_food_operating | FY2009 (2009-04-01〜2010-03-31) | 3622 | 百万円 | セグメント（食料/食品・食糧） | S-TRS-G-005@セグメント情報 前連結会計年度(平成21年度) p.87-88 | J-GAAP営業利益ベース（電子・ITは航空機を含む） |
| M-TRS-G-004 | segment_revenue_food_total | FY2009 (2009-04-01〜2010-03-31) | 264248 | 百万円 | セグメント（食料/食品・食糧） | S-TRS-G-005@セグメント情報 前連結会計年度(平成21年度) p.87-88 | J-GAAPは売上高計、IFRSは収益合計（セグメント間含む） |
| M-TRS-G-005 | segment_profit_lead_group_operating | FY2010 (2010-04-01〜2011-03-31) | 9488 | 百万円 | セグメント（電子・IT） | S-TRS-G-005@セグメント情報 当連結会計年度(平成22年度) p.88 | J-GAAP営業利益ベース（電子・ITは航空機を含む） |
| M-TRS-G-006 | segment_profit_reportable_total_operating | FY2010 (2010-04-01〜2011-03-31) | 17775 | 百万円 | 報告セグメント計 | S-TRS-G-005@セグメント情報 当連結会計年度(平成22年度) p.88 | J-GAAP営業利益ベース（電子・ITは航空機を含む） |
| M-TRS-G-007 | segment_profit_food_operating | FY2010 (2010-04-01〜2011-03-31) | 2835 | 百万円 | セグメント（食料/食品・食糧） | S-TRS-G-005@セグメント情報 当連結会計年度(平成22年度) p.88 | J-GAAP営業利益ベース（電子・ITは航空機を含む） |
| M-TRS-G-008 | segment_revenue_food_total | FY2010 (2010-04-01〜2011-03-31) | 271867 | 百万円 | セグメント（食料/食品・食糧） | S-TRS-G-005@セグメント情報 当連結会計年度(平成22年度) p.88 | J-GAAPは売上高計、IFRSは収益合計（セグメント間含む） |
| M-TRS-G-009 | segment_profit_lead_group_operating | FY2015 (2015-04-01〜2016-03-31) | 10658 | 百万円 | セグメント（電子・デバイス） | S-KANEMATSU-G-004@注記 セグメント情報 前連結会計年度 p.59-60 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-010 | segment_profit_reportable_total_operating | FY2015 (2015-04-01〜2016-03-31) | 18439 | 百万円 | 報告セグメント計 | S-KANEMATSU-G-004@注記 セグメント情報 前連結会計年度 p.59-60 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-011 | segment_profit_food_operating | FY2015 (2015-04-01〜2016-03-31) | 1427 | 百万円 | セグメント（食料/食品・食糧） | S-KANEMATSU-G-004@注記 セグメント情報 前連結会計年度 p.59-60 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-012 | segment_revenue_food_total | FY2015 (2015-04-01〜2016-03-31) | 222579 | 百万円 | セグメント（食料/食品・食糧） | S-KANEMATSU-G-004@注記 セグメント情報 前連結会計年度 p.59-60 | 収益合計（セグメント間含む） |
| M-TRS-G-013 | segment_profit_lead_group_operating | FY2016 (2016-04-01〜2017-03-31) | 14348 | 百万円 | セグメント（電子・デバイス） | S-KANEMATSU-G-004@注記 セグメント情報 当連結会計年度 p.60 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-014 | segment_profit_reportable_total_operating | FY2016 (2016-04-01〜2017-03-31) | 21881 | 百万円 | 報告セグメント計 | S-KANEMATSU-G-004@注記 セグメント情報 当連結会計年度 p.60 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-015 | segment_profit_food_operating | FY2016 (2016-04-01〜2017-03-31) | 2489 | 百万円 | セグメント（食料/食品・食糧） | S-KANEMATSU-G-004@注記 セグメント情報 当連結会計年度 p.60 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-016 | segment_revenue_food_total | FY2016 (2016-04-01〜2017-03-31) | 227769 | 百万円 | セグメント（食料/食品・食糧） | S-KANEMATSU-G-004@注記 セグメント情報 当連結会計年度 p.60 | 収益合計（セグメント間含む） |
| M-TRS-G-017 | segment_profit_lead_group_operating | FY2018 (2018-04-01〜2019-03-31) | 18533 | 百万円 | セグメント（電子・デバイス） | S-TRS-G-002@注記 セグメント情報 前連結会計年度 p.73 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-018 | segment_profit_reportable_total_operating | FY2018 (2018-04-01〜2019-03-31) | 29472 | 百万円 | 報告セグメント計 | S-TRS-G-002@注記 セグメント情報 前連結会計年度 p.73 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-019 | segment_profit_food_operating | FY2018 (2018-04-01〜2019-03-31) | 3951 | 百万円 | セグメント（食料/食品・食糧） | S-TRS-G-002@注記 セグメント情報 前連結会計年度 p.73 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-020 | segment_revenue_food_total | FY2018 (2018-04-01〜2019-03-31) | 244860 | 百万円 | セグメント（食料/食品・食糧） | S-TRS-G-002@注記 セグメント情報 前連結会計年度 p.73 | 収益合計（セグメント間含む） |
| M-TRS-G-021 | segment_profit_lead_group_operating | FY2019 (2019-04-01〜2020-03-31) | 18963 | 百万円 | セグメント（電子・デバイス） | S-TRS-G-002@注記 セグメント情報 当連結会計年度 p.74 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-022 | segment_profit_reportable_total_operating | FY2019 (2019-04-01〜2020-03-31) | 27547 | 百万円 | 報告セグメント計 | S-TRS-G-002@注記 セグメント情報 当連結会計年度 p.74 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-023 | segment_profit_food_operating | FY2019 (2019-04-01〜2020-03-31) | 2381 | 百万円 | セグメント（食料/食品・食糧） | S-TRS-G-002@注記 セグメント情報 当連結会計年度 p.74 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-024 | segment_revenue_food_total | FY2019 (2019-04-01〜2020-03-31) | 251406 | 百万円 | セグメント（食料/食品・食糧） | S-TRS-G-002@注記 セグメント情報 当連結会計年度 p.74 | 収益合計（セグメント間含む） |
| M-TRS-G-025 | segment_profit_lead_group_operating | FY2020 (2020-04-01〜2021-03-31) | 17575 | 百万円 | セグメント（電子・デバイス） | S-TRS-G-003@注記 セグメント情報 前連結会計年度 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-026 | segment_profit_reportable_total_operating | FY2020 (2020-04-01〜2021-03-31) | 22969 | 百万円 | 報告セグメント計 | S-TRS-G-003@注記 セグメント情報 前連結会計年度 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-027 | segment_profit_food_operating | FY2020 (2020-04-01〜2021-03-31) | 1498 | 百万円 | セグメント（食料/食品・食糧） | S-TRS-G-003@注記 セグメント情報 前連結会計年度 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-028 | segment_revenue_food_total | FY2020 (2020-04-01〜2021-03-31) | 244618 | 百万円 | セグメント（食料/食品・食糧） | S-TRS-G-003@注記 セグメント情報 前連結会計年度 | 収益合計（セグメント間含む） |
| M-TRS-G-029 | segment_profit_lead_group_net | FY2020 (2020-04-01〜2021-03-31) | 8484 | 百万円 | セグメント（電子・デバイス） | S-TRS-G-003@注記 セグメント情報 前連結会計年度 | IFRS 親会社所有者帰属当期利益（セグメント定義はその期の区分） |
| M-TRS-G-030 | segment_profit_reportable_total_net | FY2020 (2020-04-01〜2021-03-31) | 13538 | 百万円 | 報告セグメント計 | S-TRS-G-003@注記 セグメント情報 前連結会計年度 | IFRS 親会社所有者帰属当期利益（セグメント定義はその期の区分） |
| M-TRS-G-031 | segment_profit_food_net | FY2020 (2020-04-01〜2021-03-31) | 1495 | 百万円 | セグメント（食料） | S-TRS-G-003@注記 セグメント情報 前連結会計年度 | IFRS 親会社所有者帰属当期利益（セグメント定義はその期の区分） |
| M-TRS-G-032 | segment_profit_lead_group_operating | FY2021 (2021-04-01〜2022-03-31) | 19064 | 百万円 | セグメント（電子・デバイス） | S-TRS-G-004@注記 セグメント情報 前連結会計年度 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-033 | segment_profit_reportable_total_operating | FY2021 (2021-04-01〜2022-03-31) | 28321 | 百万円 | 報告セグメント計 | S-TRS-G-004@注記 セグメント情報 前連結会計年度 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-034 | segment_profit_food_operating | FY2021 (2021-04-01〜2022-03-31) | 3541 | 百万円 | セグメント（食料/食品・食糧） | S-TRS-G-004@注記 セグメント情報 前連結会計年度 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-035 | segment_revenue_food_total | FY2021 (2021-04-01〜2022-03-31) | 285285 | 百万円 | セグメント（食料/食品・食糧） | S-TRS-G-004@注記 セグメント情報 前連結会計年度 | 収益合計（セグメント間含む） |
| M-TRS-G-036 | segment_profit_lead_group_net | FY2021 (2021-04-01〜2022-03-31) | 7944 | 百万円 | セグメント（電子・デバイス） | S-TRS-G-004@注記 セグメント情報 前連結会計年度 | IFRS 親会社所有者帰属当期利益（セグメント定義はその期の区分） |
| M-TRS-G-037 | segment_profit_reportable_total_net | FY2021 (2021-04-01〜2022-03-31) | 15180 | 百万円 | 報告セグメント計 | S-TRS-G-004@注記 セグメント情報 前連結会計年度 | IFRS 親会社所有者帰属当期利益（セグメント定義はその期の区分） |
| M-TRS-G-038 | segment_profit_food_net | FY2021 (2021-04-01〜2022-03-31) | 2519 | 百万円 | セグメント（食料） | S-TRS-G-004@注記 セグメント情報 前連結会計年度 | IFRS 親会社所有者帰属当期利益（セグメント定義はその期の区分） |
| M-TRS-G-039 | segment_profit_lead_group_operating | FY2022 (2022-04-01〜2023-03-31) | 20331 | 百万円 | セグメント（電子・デバイス） | S-TRS-G-004@注記 セグメント情報 当連結会計年度 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-040 | segment_profit_reportable_total_operating | FY2022 (2022-04-01〜2023-03-31) | 38219 | 百万円 | 報告セグメント計 | S-TRS-G-004@注記 セグメント情報 当連結会計年度 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-041 | segment_profit_food_operating | FY2022 (2022-04-01〜2023-03-31) | 4063 | 百万円 | セグメント（食料/食品・食糧） | S-TRS-G-004@注記 セグメント情報 当連結会計年度 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-042 | segment_revenue_food_total | FY2022 (2022-04-01〜2023-03-31) | 340450 | 百万円 | セグメント（食料/食品・食糧） | S-TRS-G-004@注記 セグメント情報 当連結会計年度 | 収益合計（セグメント間含む） |
| M-TRS-G-043 | segment_profit_lead_group_net | FY2022 (2022-04-01〜2023-03-31) | 8776 | 百万円 | セグメント（電子・デバイス） | S-TRS-G-004@注記 セグメント情報 当連結会計年度 | IFRS 親会社所有者帰属当期利益（セグメント定義はその期の区分） |
| M-TRS-G-044 | segment_profit_reportable_total_net | FY2022 (2022-04-01〜2023-03-31) | 18467 | 百万円 | 報告セグメント計 | S-TRS-G-004@注記 セグメント情報 当連結会計年度 | IFRS 親会社所有者帰属当期利益（セグメント定義はその期の区分） |
| M-TRS-G-045 | segment_profit_food_net | FY2022 (2022-04-01〜2023-03-31) | 2192 | 百万円 | セグメント（食料） | S-TRS-G-004@注記 セグメント情報 当連結会計年度 | IFRS 親会社所有者帰属当期利益（セグメント定義はその期の区分） |
| M-TRS-G-046 | segment_profit_lead_group_operating | FY2024 (2024-04-01〜2025-03-31) | 26074 | 百万円 | セグメント（ICT+電子・デバイス） | S-TRS-G-007@セグメント情報 Ⅰ前連結会計年度 p.13-14 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-047 | segment_profit_reportable_total_operating | FY2024 (2024-04-01〜2025-03-31) | 42243 | 百万円 | 報告セグメント計 | S-TRS-G-007@セグメント情報 Ⅰ前連結会計年度 p.13-14 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-048 | segment_profit_food_operating | FY2024 (2024-04-01〜2025-03-31) | 7842 | 百万円 | セグメント（食料/食品・食糧） | S-TRS-G-007@セグメント情報 Ⅰ前連結会計年度 p.13-14 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-049 | segment_revenue_food_total | FY2024 (2024-04-01〜2025-03-31) | 357635 | 百万円 | セグメント（食料/食品・食糧） | S-TRS-G-007@セグメント情報 Ⅰ前連結会計年度 p.13-14 | 収益合計（セグメント間含む） |
| M-TRS-G-050 | segment_profit_lead_group_operating | FY2025 (2025-04-01〜2026-03-31) | 31303 | 百万円 | セグメント（ICT+電子・デバイス） | S-TRS-G-007@セグメント情報 Ⅱ当連結会計年度 p.14 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-051 | segment_profit_reportable_total_operating | FY2025 (2025-04-01〜2026-03-31) | 49005 | 百万円 | 報告セグメント計 | S-TRS-G-007@セグメント情報 Ⅱ当連結会計年度 p.14 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-052 | segment_profit_food_operating | FY2025 (2025-04-01〜2026-03-31) | 8844 | 百万円 | セグメント（食料/食品・食糧） | S-TRS-G-007@セグメント情報 Ⅱ当連結会計年度 p.14 | IFRS「営業活動に係る利益」（セグメント定義はその期の区分） |
| M-TRS-G-053 | segment_revenue_food_total | FY2025 (2025-04-01〜2026-03-31) | 358867 | 百万円 | セグメント（食料/食品・食糧） | S-TRS-G-007@セグメント情報 Ⅱ当連結会計年度 p.14 | 収益合計（セグメント間含む） |
| M-TRS-G-054 | segment_profit_lead_group_net | FY2025 (2025-04-01〜2026-03-31) | 21209 | 百万円 | セグメント（ICT+電子・デバイス） | S-TRS-G-007@セグメント情報 Ⅱ当連結会計年度 p.14 | IFRS 親会社所有者帰属当期利益（セグメント定義はその期の区分） |
| M-TRS-G-055 | segment_profit_reportable_total_net | FY2025 (2025-04-01〜2026-03-31) | 32678 | 百万円 | 報告セグメント計 | S-TRS-G-007@セグメント情報 Ⅱ当連結会計年度 p.14 | IFRS 親会社所有者帰属当期利益（セグメント定義はその期の区分） |
| M-TRS-G-056 | segment_profit_food_net | FY2025 (2025-04-01〜2026-03-31) | 5374 | 百万円 | セグメント（食料） | S-TRS-G-007@セグメント情報 Ⅱ当連結会計年度 p.14 | IFRS 親会社所有者帰属当期利益（セグメント定義はその期の区分） |
| M-TRS-G-057 | trade_and_other_receivables_current | FY2020 (2020-04-01〜2021-03-31) | 207285 | 百万円 | 連結 | S-TRS-G-003@連結財政状態計算書 前連結会計年度末 | IFRS 流動 営業債権及びその他の債権（期末） |
| M-TRS-G-058 | inventories | FY2020 (2020-04-01〜2021-03-31) | 99711 | 百万円 | 連結 | S-TRS-G-003@連結財政状態計算書 前連結会計年度末 | IFRS 棚卸資産（期末） |
| M-TRS-G-059 | trade_and_other_payables_current | FY2020 (2020-04-01〜2021-03-31) | 182980 | 百万円 | 連結 | S-TRS-G-003@連結財政状態計算書 前連結会計年度末 | IFRS 流動 営業債務及びその他の債務（期末） |
| M-TRS-G-060 | trade_and_other_receivables_current | FY2021 (2021-04-01〜2022-03-31) | 236453 | 百万円 | 連結 | S-TRS-G-004@連結財政状態計算書 前連結会計年度末 | IFRS 流動 営業債権及びその他の債権（期末） |
| M-TRS-G-061 | inventories | FY2021 (2021-04-01〜2022-03-31) | 121018 | 百万円 | 連結 | S-TRS-G-004@連結財政状態計算書 前連結会計年度末 | IFRS 棚卸資産（期末） |
| M-TRS-G-062 | trade_and_other_payables_current | FY2021 (2021-04-01〜2022-03-31) | 214822 | 百万円 | 連結 | S-TRS-G-004@連結財政状態計算書 前連結会計年度末 | IFRS 流動 営業債務及びその他の債務（期末） |
| M-TRS-G-063 | trade_and_other_receivables_current | FY2022 (2022-04-01〜2023-03-31) | 245890 | 百万円 | 連結 | S-TRS-G-004@連結財政状態計算書 当連結会計年度末 | IFRS 流動 営業債権及びその他の債権（期末） |
| M-TRS-G-064 | inventories | FY2022 (2022-04-01〜2023-03-31) | 156071 | 百万円 | 連結 | S-TRS-G-004@連結財政状態計算書 当連結会計年度末 | IFRS 棚卸資産（期末） |
| M-TRS-G-065 | trade_and_other_payables_current | FY2022 (2022-04-01〜2023-03-31) | 206609 | 百万円 | 連結 | S-TRS-G-004@連結財政状態計算書 当連結会計年度末 | IFRS 流動 営業債務及びその他の債務（期末） |
| M-TRS-G-066 | trade_and_other_receivables_current | FY2023 (2023-04-01〜2024-03-31) | 287119 | 百万円 | 連結 | S-TRS-G-008@連結財政状態計算書 前連結会計年度末 | IFRS 流動 営業債権及びその他の債権（期末） |
| M-TRS-G-067 | inventories | FY2023 (2023-04-01〜2024-03-31) | 158784 | 百万円 | 連結 | S-TRS-G-008@連結財政状態計算書 前連結会計年度末 | IFRS 棚卸資産（期末） |
| M-TRS-G-068 | trade_and_other_payables_current | FY2023 (2023-04-01〜2024-03-31) | 239563 | 百万円 | 連結 | S-TRS-G-008@連結財政状態計算書 前連結会計年度末 | IFRS 流動 営業債務及びその他の債務（期末） |
| M-TRS-G-069 | trade_and_other_receivables_current | FY2024 (2024-04-01〜2025-03-31) | 254127 | 百万円 | 連結 | S-TRS-G-001@連結財政状態計算書 前連結会計年度末 | IFRS 流動 営業債権及びその他の債権（期末） |
| M-TRS-G-070 | inventories | FY2024 (2024-04-01〜2025-03-31) | 155597 | 百万円 | 連結 | S-TRS-G-001@連結財政状態計算書 前連結会計年度末 | IFRS 棚卸資産（期末） |
| M-TRS-G-071 | trade_and_other_payables_current | FY2024 (2024-04-01〜2025-03-31) | 208695 | 百万円 | 連結 | S-TRS-G-001@連結財政状態計算書 前連結会計年度末 | IFRS 流動 営業債務及びその他の債務（期末） |
| M-TRS-G-072 | trade_and_other_receivables_current | FY2025 (2025-04-01〜2026-03-31) | 258204 | 百万円 | 連結 | S-TRS-G-001@連結財政状態計算書 当連結会計年度末 | IFRS 流動 営業債権及びその他の債権（期末） |
| M-TRS-G-073 | inventories | FY2025 (2025-04-01〜2026-03-31) | 161010 | 百万円 | 連結 | S-TRS-G-001@連結財政状態計算書 当連結会計年度末 | IFRS 棚卸資産（期末） |
| M-TRS-G-074 | trade_and_other_payables_current | FY2025 (2025-04-01〜2026-03-31) | 232215 | 百万円 | 連結 | S-TRS-G-001@連結財政状態計算書 当連結会計年度末 | IFRS 流動 営業債務及びその他の債務（期末） |
| M-TRS-G-075 | net_der | FY2020 (2020-04-01〜2021-03-31) | 0.3 | 倍 | 連結 | S-TRS-G-003@MD&A 財政状態/KPI表 | ネット有利子負債/親会社所有者帰属持分（リース負債除く） |
| M-TRS-G-076 | net_der | FY2021 (2021-04-01〜2022-03-31) | 0.32 | 倍 | 連結 | S-TRS-G-004@KPI表 前期 | ネット有利子負債/親会社所有者帰属持分（リース負債除く） |
| M-TRS-G-077 | net_der | FY2022 (2022-04-01〜2023-03-31) | 1.15 | 倍 | 連結 | S-TRS-G-004@MD&A 財政状態（公開買付けに伴う借入増） | ネット有利子負債/親会社所有者帰属持分（リース負債除く） |
| M-TRS-G-078 | net_der | FY2024 (2024-04-01〜2025-03-31) | 0.69 | 倍 | 連結 | S-TRS-G-008@財政状態の概況 | ネット有利子負債/親会社所有者帰属持分（リース負債除く） |
| M-TRS-G-079 | net_der | FY2025 (2025-04-01〜2026-03-31) | 0.45 | 倍 | 連結 | S-TRS-G-001@経営方針 定量目標表・MD&A | ネット有利子負債/親会社所有者帰属持分（リース負債除く） |
| M-TRS-G-080 | held_for_sale_receivables | FY2024 (2024-04-01〜2025-03-31) | 9217 | 百万円 | 連結（処分グループ：兼松トレーディング） | S-TRS-G-001@注記37 売却目的で保有する処分グループ | 前連結会計年度末の売却目的保有資産のうち営業債権 |
| M-TRS-G-081 | gross_investment_outflows_selected | FY2024 (2024-04-01〜2025-03-31) | -15105 | 百万円 | 連結 | S-TRS-G-001@連結キャッシュ・フロー計算書 投資活動 p.79 | 有形固定資産取得+無形資産取得+その他の投資取得+子会社取得+事業譲受+貸付の支出の合計（本検証での集計、符号は支出） |
| M-TRS-G-082 | gross_investment_outflows_selected | FY2025 (2025-04-01〜2026-03-31) | -16971 | 百万円 | 連結 | S-TRS-G-001@連結キャッシュ・フロー計算書 投資活動 p.79 | 有形固定資産取得+無形資産取得+その他の投資取得+子会社取得+事業譲受+貸付の支出の合計（本検証での集計、符号は支出） |
| M-TRS-G-083 | investing_cash_flow | FY2024 (2024-04-01〜2025-03-31) | 1363 | 百万円 | 連結 | S-TRS-G-001@連結キャッシュ・フロー計算書 p.79 | IFRS |
| M-TRS-G-084 | investing_cash_flow | FY2025 (2025-04-01〜2026-03-31) | -11929 | 百万円 | 連結 | S-TRS-G-001@連結キャッシュ・フロー計算書 p.79 | IFRS |
| M-TRS-G-085 | employees_consolidated_ict_segment | FY2025 (2025-04-01〜2026-03-31) | 1652 | 人 | 連結 ICTソリューション | S-TRS-G-001@【従業員の状況】(1) p.69 | 就業人員（臨時除く） |
| M-TRS-G-086 | employees_parent_ict_segment | FY2025 (2025-04-01〜2026-03-31) | 5 | 人 | 単体 ICTソリューション | S-TRS-G-001@【従業員の状況】(2) p.69-70 | 就業人員 |
| M-TRS-G-087 | employees_parent_food_segment | FY2025 (2025-04-01〜2026-03-31) | 231 | 人 | 単体 食料 | S-TRS-G-001@【従業員の状況】(2) p.69-70 | 就業人員 |
| M-TRS-G-088 | employees_consolidated | FY2025 (2025-04-01〜2026-03-31) | 8604 | 人 | 連結 | S-TRS-G-001@【従業員の状況】(1) p.69 | 就業人員（臨時除く） |
| M-TRS-G-089 | gross_profit | FY2025 (2025-04-01〜2026-03-31) | 168914 | 百万円 | 連結 | S-TRS-G-001@【主要な経営指標等の推移】 | IFRS |
| M-TRS-G-090 | gross_profit | FY2015 (2015-04-01〜2016-03-31) | 86238 | 百万円 | 連結 | S-KANEMATSU-G-004@連結損益計算書 前連結会計年度 | IFRS |
| M-TRS-G-091 | sga_expenses | FY2015 (2015-04-01〜2016-03-31) | 68577 | 百万円 | 連結 | S-KANEMATSU-G-004@連結損益計算書 前連結会計年度 | IFRS 販売費及び一般管理費 |
| M-TRS-G-092 | gross_profit | FY2016 (2016-04-01〜2017-03-31) | 100139 | 百万円 | 連結 | S-KANEMATSU-G-004@連結損益計算書 当連結会計年度 | IFRS |
| M-TRS-G-093 | sga_expenses | FY2016 (2016-04-01〜2017-03-31) | 76163 | 百万円 | 連結 | S-KANEMATSU-G-004@連結損益計算書 当連結会計年度 | IFRS 販売費及び一般管理費 |
| M-TRS-G-094 | gross_profit | FY2018 (2018-04-01〜2019-03-31) | 110014 | 百万円 | 連結 | S-TRS-G-002@連結損益計算書 前連結会計年度 | IFRS |
| M-TRS-G-095 | sga_expenses | FY2018 (2018-04-01〜2019-03-31) | 80393 | 百万円 | 連結 | S-TRS-G-002@連結損益計算書 前連結会計年度 | IFRS 販売費及び一般管理費 |
| M-TRS-G-096 | gross_profit | FY2019 (2019-04-01〜2020-03-31) | 110904 | 百万円 | 連結 | S-TRS-G-002@連結損益計算書 当連結会計年度 | IFRS |
| M-TRS-G-097 | sga_expenses | FY2019 (2019-04-01〜2020-03-31) | 82716 | 百万円 | 連結 | S-TRS-G-002@連結損益計算書 当連結会計年度 | IFRS 販売費及び一般管理費 |
| M-TRS-G-098 | gross_profit | FY2020 (2020-04-01〜2021-03-31) | 101515 | 百万円 | 連結 | S-TRS-G-003@連結損益計算書 前連結会計年度 | IFRS |
| M-TRS-G-099 | sga_expenses | FY2020 (2020-04-01〜2021-03-31) | 78893 | 百万円 | 連結 | S-TRS-G-003@連結損益計算書 前連結会計年度 | IFRS 販売費及び一般管理費 |
| M-TRS-G-100 | gross_profit | FY2021 (2021-04-01〜2022-03-31) | 111801 | 百万円 | 連結 | S-TRS-G-003@連結損益計算書 当連結会計年度 | IFRS |
| M-TRS-G-101 | sga_expenses | FY2021 (2021-04-01〜2022-03-31) | 85103 | 百万円 | 連結 | S-TRS-G-003@連結損益計算書 当連結会計年度 | IFRS 販売費及び一般管理費 |
| M-TRS-G-102 | gross_profit | FY2024 (2024-04-01〜2025-03-31) | 155007 | 百万円 | 連結 | S-TRS-G-001@連結損益計算書 前連結会計年度 | IFRS |
| M-TRS-G-103 | sga_expenses | FY2024 (2024-04-01〜2025-03-31) | 115138 | 百万円 | 連結 | S-TRS-G-001@連結損益計算書 前連結会計年度 | IFRS 販売費及び一般管理費 |
| M-TRS-G-104 | sga_expenses | FY2025 (2025-04-01〜2026-03-31) | 123100 | 百万円 | 連結 | S-TRS-G-001@連結損益計算書 当連結会計年度 | IFRS 販売費及び一般管理費 |

## 仮説（全版・全状態 9）

- **H-KANEMATSU-G-01** v1 状態=candidate 置換元=- 作成=KANEMATSU-general-W1 企業=KANEMATSU
  - 主張：1999年の債務免除を伴う構造改革で専門商社化し、事業を子会社に分権した結果、連結利益はICT・電子系の少数高収益セグメントに集中し、規模最大の食料は低収益のまま残る構造が持続している。
  - 予測：FY2020-2025でICT+電子・デバイスの利益構成比は50%以上で推移する; 食料の利益/収益は2%未満で安定する; 収益拡大局面でも利益構成比は大きく変わらない ／ 反証条件：ICT+電子・デバイスの利益構成比が連続2期で40%を下回る、または食料の利益率が3%を超えて持続する
- **H-KANEMATSU-G-02** v1 状態=candidate 置換元=- 作成=KANEMATSU-general-W1 企業=KANEMATSU
  - 主張：公式の資本配分方針（ICT・DX重視）は、親会社人員配分ではなく子会社の投資・出資とポートフォリオ入替（売却を含む）として実行される。
  - 予測：親会社のICT配属人員は小さいまま、連結ICT人員は増える; 投資CFは計画期間に事業売却と相殺される ／ 反証条件：親会社のICT人員が増加し連結ICT人員との差が縮小する、または計画期間の事業投資支出が計画の半分未満にとどまる
- **H-KANEMATSU-G-03** v1 状態=candidate 置換元=- 作成=KANEMATSU-general-W1 企業=KANEMATSU
  - 主張：経営幹部（社長・会長）は電子・ICT系を中心とする営業部門と、財務・経理の管理部門から昇任する傾向がある。
  - 予測：次期社長・取締役も利益貢献の大きい部門または財務出身である; 食料・鉄鋼出身の社長は少ない ／ 反証条件：次の社長・複数取締役が食料または鉄鋼出身である
- **H-TRS-G-01** v2 状態=registered 置換元=H-KANEMATSU-G-01 作成=XFER-general-TRS-W2 企業=KANEMATSU
  - 主張：兼松の連結利益は、少なくともFY2009以降、電子・IT系（区分名は時期により電子・IT／電子・デバイス／ICT＋電子・デバイス）のセグメントが報告セグメント利益の約半分以上を占め、収益規模最大の食料セグメントの利益率は低位（当期利益ベース2%未満）にとどまるという構造が、区分変更・会計基準変更・M&Aをまたいで持続している。ただし資源・エネルギー価格の急騰期には鉄鋼・素材・プラントの一時的増益で構成比が50%を割り込みうる。
  - 予測：FY2026通期・FY2027通期の当期利益ベースのICT＋電子・デバイス構成比は、GSX株式売却益（約145億円見込み、C-KANEMATSU-G-031）を除いた値で50%以上となる; 食料セグメントの当期利益/収益合計はFY2026・FY2027とも2.0%未満; 構成比が50%を下回る期は、鉄鋼・素材・プラント利益が前年比50%以上増加した期に限られる ／ 反証条件：一過性益を除いた当期利益ベースの構成比が連続2期で40%未満となる、または食料の当期利益/収益が連続2期で3%以上となる、または資源価格ショックを伴わない期に構成比が50%未満となる場合は棄却。
  - 改訂理由：V-TRS-G-001/002の結果：構造の持続はFY2009-2025の未使用期間で概ね支持（FY2022のみ47.5%）されたが、原仮説の因果部分（1999年改革・子会社分権が構造を「決める」）は1999年以前のセグメント値が無く検定不能のため削除。予測「収益拡大局面でも構成比は大きく変わらない」はFY2022（資源高）で不成立だったため、資源ショック条件を明示した。利益定義（営業利益/当期利益）と区分変更を明記。
- **H-TRS-G-02** v2 状態=registered 置換元=H-KANEMATSU-G-02 作成=XFER-general-TRS-W2 企業=KANEMATSU
  - 主張：兼松の中期経営計画（integration 1.0/1.1）が掲げた成長投資配分（3年でDX関連約400億円＋強み分野約200億円）は計画ペースで実行されず、営業CFと資産売却による資金は負債削減と株主還元に向かい、ネットDERは目標水準（1.0倍程度）を大きく下回ったまま推移する。
  - 予測：FY2024-FY2026の3年累計の投資的支出（有形・無形資産取得、その他の投資取得、子会社取得、事業譲受、貸付）は600億円未満となる（FY2024-2025実績約321億円）; FY2026期末のネットDERは0.7倍未満; GSX株式売却（約145億円の利益見込み）による資金は同年度内に同規模の新規事業投資へ再配分されない ／ 反証条件：FY2024-FY2026累計の投資的支出が600億円以上となる、またはFY2026期末ネットDERが0.9倍以上となる場合は棄却。
  - 改訂理由：V-TRS-G-003の結果：原仮説の予測1（親会社ICT人員は小さく連結ICT人員は大きい）はICT事業が100%子会社に置かれた法的構造から自明に成立し反証不能（FY2025も単体5名・連結1,652名）、反証条件の「計画の半分」は分母が未定義だった。公式方針と実行の乖離という原仮説の意図を、CF計算書で測れる量と閾値に置き換えた。
- **H-TRS-G-03** v2 状態=registered 置換元=H-KANEMATSU-G-03 作成=XFER-general-TRS-W2 企業=KANEMATSU
  - 主張：兼松の内部昇格の社長は、当該期に利益構成比が最大の部門系統（電子・IT系、航空・車両を含む営業部門）の営業経歴者から選ばれ、財務・経理出身者は代表取締役（専務・取締役）までにとどまる。危機後の再建期（1999〜2011年）には主取引銀行出身者が社長または会長を占めた。
  - 予測：宮部社長（2021年就任）の後任社長は電子・ICT系または車両・航空系の営業経歴を持つ; 後任社長は食料・鉄鋼を主経歴とする者でも財務・経理出身者でもない; 平時（危機でない期）に銀行出身者が社長・会長に就かない ／ 反証条件：次期社長が食料・鉄鋼を主経歴とする者、または財務・経理出身者である場合は棄却。
  - 改訂理由：V-TRS-G-004の結果：FY2005・FY2010有報で2004年・2010年就任社長を確認し、内部昇格4名全員が電子・IT系経歴であることは支持されたが、原仮説の「財務・経理の管理部門から（社長・会長へ）昇任」は2004-2026年の社長・会長に該当者がおらず不支持。再建期の銀行出身トップという原仮説に無い構造を追加。部門の頭数（単体最大は食料231名）ではなく利益構成比と対応する点を変数化。
- **H-TRS-G-07** v1 状態=registered 置換元=- 作成=XFER-general-TRS-W2 企業=KANEMATSU,MISI
  - 主張：専門・中堅商社（兼松・伊藤忠丸紅鉄鋼）では、2021〜2023年の価格・供給ショックで膨らんだ運転資本と負債がFY2024以降に縮小・返済され、ネットDERは両社とも過去水準・自社目標を大きく下回る水準まで低下した。放出された資金は成長投資より負債削減・還元・内部留保に向かう（資本の「容量」は増えたが「流れ」に変換されていない）。
  - 予測：FY2026通期のネットDERは兼松0.69倍未満、MISI 0.95倍未満（いずれもFY2024水準未満）にとどまる; FY2026通期の両社の投資的支出は営業CFの50%未満; 大型買収（1件で自己資本の10%超）が発表された場合はネットDERが目標水準へ戻る ／ 反証条件：FY2026通期でいずれかのネットDERがFY2024水準以上に戻り、その原因が運転資本ではなく成長投資（買収・設備）である場合、または投資的支出が営業CFを上回る場合は棄却（クラスタ共通構造でなく企業別の一時現象とみなす）。
- **H-TRS-G-08** v1 状態=registered 置換元=- 作成=XFER-general-TRS-W2 企業=KANEMATSU,MISI
  - 主張：専門・中堅商社では、連結利益の大半を少数の高マージン事業（兼松：電子・ICT系、MISI：北米建材・エネルギー鋼管と推定）が稼ぎ、取扱高（収益）が最大の事業は低マージンの基盤として量と顧客接点を担う「並列経路」構造をとる。高マージン経路は外部ショックの種類（半導体・IT需要／北米建設・エネルギー需要）が異なるため、両社の利益の年次変化は同期しない。
  - 予測：兼松とMISIの親会社帰属利益の前年比の符号はFY2021-2026で半数以上の期で一致しない（観測：FY2023-2025は兼松増益・MISI減益）; MISIで地域別利益が開示・推計されれば、北米関連の利益構成比は50%以上 ／ 反証条件：MISIの地域別・事業別利益が得られ、北米関連の構成比が30%未満と判明した場合、または両社の利益の符号がFY2021-2026でほぼ全期一致し共通の市況要因で説明できる場合は棄却。
- **H-XG-03** v1 状態=registered 置換元=- 作成=XFER-general-CROSS-W4 企業=TAKASAGO,SANKI,SHIMIZU,OBAYASHI,KANEMATSU
  - 主張：中期経営計画の成長投資の実行率は、投資の受け皿（不動産開発・再エネ等の資産パイプライン）を持つか否かで分かれる。受け皿を持つ総合建設は計画を経過按分でおおむね実行し（0.7〜1.0）、資産軽量の専門工事・専門商社は計画の3〜5割にとどまり、資金を配当・自己株式・負債返済に回す。
  - 予測：清水の中計2024-2026は期間終了時に成長投資計画の80%以上を実行する; 高砂・三機・兼松の現中計は期間終了時に成長投資計画の60%未満; 次期中計でも受け皿のない資産軽量企業の経過按分実行率は0.6未満 ／ 反証条件：資産軽量企業（高砂・三機・兼松）のいずれかが計画期間終了時に成長投資計画の70%以上を実行する、または清水・大林が経過按分0.5未満にとどまる場合。

## 検証（8）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|
| V-TRS-G-001 | H-KANEMATSU-G-01 | mixed | True | FY2009-FY2025 | XFER-general-TRS-W2 (opus/high) | 未使用期間（FY2009-2010 J-GAAP、FY2015-2022 IFRS、FY2025）でのセグメント利益構成比と食料利益率の再計算（RUN-TRS-G-02）。利益定義別に算出。 | 予測1（FY2020-2025で構成比≥50%）：当期利益ベースで6期中5期成立、FY2022は47.5%で不成立（鉄鋼・素材・プラントが資源高で倍増）。反証条件（連続2期<40%）は全期間で不発。営業利益ベースではFY2009 48.9%を除きFY2010-2025で53.2〜76.5%。予測2（食料<2%）：当期利益ベース0.61〜1.50%で成立、ただし営業利益ベースはFY2024 2.19%、FY2025 2.46%と上昇傾向。予測3（収益拡大局面でも構成比が大きく変わらない）はFY2022で不成立。競合仮説「M&A・連結範囲変更による一時的構造」は、2023年の完全子会社化以前のFY | K-TRS-G-001 |
| V-TRS-G-002 | H-KANEMATSU-G-01 | inconclusive | False | 1999-2010 | XFER-general-TRS-W2 (opus/high) | 因果部分（1999年の債務免除・専門商社化と子会社分権が構造を決める）のプロセストレーシング：1999年前後のセグメント値・権限配置資料の有無を確認。 | 取得できた最古のセグメント値はFY2009（電子・IT 48.9%）で、1999年以前の部門別利益は無い。電子・IT系の優位は1999年改革の結果か改革以前からの継続かを区別できず、子会社分権の程度を測る変数も未取得。改革の内容自体（C-KANEMATSU-G-006/008）は二次情報で原典未照合のまま。因果主張は現データでは検定不能。 |  |
| V-TRS-G-003 | H-KANEMATSU-G-02 | inconclusive | True | FY2024-FY2025 | XFER-general-TRS-W2 (opus/high) | 予測と反証条件の反証可能性の点検、およびFY2025有報（W1未取得）による更新：セグメント別人員、投資CF、中計進捗。 | 予測1（親会社ICT人員は小さいまま、連結ICT人員は大きい）はFY2025も単体5名・連結1,652名で成立するが、ICT事業を100%子会社に置く法的構造から必然的に成立し、仮説の真偽を区別しない（反証不能）。予測2（投資CFは事業売却と相殺）：FY2024は政策保有株売却等で投資CF+13.6億円、FY2025は△119億円で、2年累計△106億円。反証条件「計画の半分未満」は分母（DX400億円か配分合計930億円か）が未定義。投資的支出総額は2年で約321億円、ネットDERは0.45倍（目標1.0倍程度）で、方針の『実行経路』より『実行規模の不足』が観察される。原仮説は検定不能な形式 | K-TRS-G-007 |
| V-TRS-G-004 | H-KANEMATSU-G-03 | mixed | True | 2004-2026 | XFER-general-TRS-W2 (opus/high) | 未使用期間の役員略歴（FY2005有報・FY2010有報）による社長・会長の出身部門のプロセストレーシング（n=4の内部昇格社長＋銀行出身トップ）。 | 内部昇格社長4名（2004三輪：航空機・電子機器・半導体、2010下嶋：IT統括室長・米国・プラント/鉄鋼担当、2017谷川：電子・デバイス、2021宮部：電子機器・車両・航空）はいずれも電子・IT系経歴を持ち、予測「食料・鉄鋼出身の社長は少ない」は成立。単体で最大の部門は食料（FY2025 231名）だが社長を出しておらず、人数基数による説明は支持されない。一方、仮説の「財務・経理の管理部門から（社長・会長へ）昇任」は2004-2026年に該当者がおらず（財務出身は代表取締役専務止まり）、1999〜2011年は東京銀行系出身者が社長・会長・副社長を占めた。電子・IT系は2009年以降一貫して | K-TRS-G-006 |
| V-TRS-G-010 | H-KANEMATSU-G-01 | inconclusive | True | FY2021-FY2026上期 | XFER-general-TRS-W2 (opus/high) | 他社転用：MISIで「少数の高マージン事業への利益集中と、収益最大事業の低マージン」構造を検定できるか。 | MISIはセグメント・事業別の損益を開示せず、兼松型の構成比計算は不可能。会社説明（北米建材の利幅縮小が売上総利益減少の主因とされたFY2025など）は少数事業への利益依存と整合的だが定量化できない。転用は検定中（データ待ち）。 |  |
| V-XG-010 | H-HVC-G-009 | mixed | True | FY2019〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：総合建設（清水・大林）と専門商社（兼松）の中計投資実行率を経過按分で比較（RUN-XG-03 [C]）。 | 空調設備の経過按分実行率0.29〜0.40に対し、清水0.98、大林0.72と総合建設は計画に近いペースで実行。兼松は3年配分計画約930億円に対し2年で約321億円（経過按分約0.52）で中間。低実行は資産軽量・受け皿のない企業の条件付き現象とみられる（H-XG-03）。 | K-XG-006 |
| V-XG-024 | H-TRS-G-07 | mixed | True | FY2014〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：低レバレッジ化（ネットDERの過去水準・目標未満への低下）が総合商社にも生じたかを、伊藤忠のネットDER・株主資本系列（台帳値、TRS-W2は未使用）で点検。 | 伊藤忠のネットDERはFY2020 0.78→FY2021 0.54→FY2025 0.46と低下し、豊田通商もFY2025 0.3で、低レバレッジ化は専門・中堅商社に固有ではない。ただし伊藤忠の低下は株主資本の倍増（FY2020→FY2025）による分母側が主で、運転資本の放出と投資の抑制という兼松・MISIの機構は本タスクのデータでは確認できない（伊藤忠の投資実行の系列は未作成）。 |  |
| V-XG-025 | H-TRS-G-08 | mixed | True | FY2015〜FY2025 | XFER-general-CROSS-W4 (opus/high) | 異業種転用：「利益は少数の高マージン経路、取扱高最大の事業は低マージン基盤」という並列経路構造を、三機のセグメント（建築設備・機械・環境・不動産）で点検。 | 三機FY2025のセグメント利益は建築設備28,054、機械△918、環境1,146、不動産837百万円で、利益の約96%を建築設備が稼ぐ（少数経路への集中は成立）。しかし建築設備は受注でも全社の約9割を占める最大事業で、「取扱高最大の事業は低マージン基盤」という部分は成立しない。並列経路の非同期性（機械の恒常赤字を環境・不動産が相殺）は観察される。 |  |

## 転用（8）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|
| X-TRS-G-001 | H-MISI-G-01 | MISI | KANEMATSU | partially_supported | V-TRS-G-006 | 適用条件：価格高騰・供給制約期に取扱額とともに運転資本が膨張する商流型事業。差分：兼松は利益ピークなしに運転資本がFY2023ピーク→FY2024圧縮（利益起点の遅れは不成立）、ネットDERの急変は公開買付け（資本取引）由来。改訂版 H-TRS-G-04 とクラスタ仮説 H-TRS-G-07 に反映。 |
| X-TRS-G-002 | H-MISI-G-03 | MISI | KANEMATSU | partially_supported | V-TRS-G-009 | 兼松FY2020（粗利−8.5%、販管費−4.6%）で比例未満の減少＝部分的硬直。MISIのような減益下の販管費増加は兼松では未観察。兼松は店舗網（携帯販売）等の変動費的人員を含み、構造が異なる。 |
| X-TRS-G-003 | H-KANEMATSU-G-01 | KANEMATSU | MISI | testing | V-TRS-G-010 | MISIは単一商品（鉄鋼）で区分は地域・用途（北米建材、エネルギー鋼管、国内加工）。事業別損益が非開示のため、親会社開示等の代理変数取得まで検定中。クラスタ仮説 H-TRS-G-08 として登録。 |
| X-TRS-G-004 | H-KANEMATSU-G-03 | KANEMATSU | MISI | proposed |  | MISIは伊藤忠商事・丸紅の50:50合弁で、社長の選任は親会社間の人事慣行（出身親会社の交互など）という別メカニズムが働く可能性がある（未確認、公開検索では社長の出身母体を確認できず）。部門別利益も非開示。検定には歴代社長の出身親会社・出身部門の一覧と、親会社側の人事リリースが必要。 |
| X-TRS-G-005 | H-MISI-G-02 | MISI | KANEMATSU | not_applicable |  | 兼松の利益集中は地域ではなく商品・サービス（電子・ICT）単位で、海外現地法人は独立区分として小さい。地域集中仮説の直接移植は不適。対応する構造は H-TRS-G-01／H-TRS-G-08 で扱う。 |
| X-TRS-G-006 | H-KANEMATSU-G-02 | KANEMATSU | MISI | not_applicable |  | MISIは中計（第七次等）の金額配分を公表しておらず、親会社の資本政策の下にある非上場合弁のため「公表方針と実行の乖離」の比較対象が無い。運転資本・負債削減側面はクラスタ仮説 H-TRS-G-07 で扱う。 |
| X-XG-043 | H-TRS-G-07 | TRS | TRG | partially_supported | V-XG-024 | 低DERは共通、機構（運転資本放出・投資抑制）は未確認で分母（資本増）主導。 |
| X-XG-044 | H-TRS-G-08 | TRS | HVC | partially_supported | V-XG-025 | 集中は成立、最大事業＝高利益で構造は逆。 |

## 反例（4）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
| K-TRS-G-001 | H-KANEMATSU-G-01 | KANEMATSU | KANEMATSU | returned | KANEMATSU-general-validation | FY2022（収益+18.7%の拡大局面）に当期利益ベースの電子・デバイス構成比が47.5%へ低下（鉄鋼・素材・プラントが3,259→6,694百万円）。予測1（≥50%）と予測3（拡大局面でも構成比不変）に対する反例。反証条件（連続2期<40%）には該当しない。 |
| K-TRS-G-003 | H-MISI-G-01 | KANEMATSU | MISI,KANEMATSU | returned | MISI-general-validation,KANEMATSU-general-validation | 兼松では利益が6期連続で増加する中、運転資本がFY2023ピーク→FY2024に−8.1%（処分グループ調整後−6.0%）と、MISIと同時期に圧縮。運転資本圧縮は利益ピークからの遅れを必要としない。 |
| K-TRS-G-006 | H-KANEMATSU-G-03 | KANEMATSU | KANEMATSU | returned | KANEMATSU-general-validation | 2004-2026年の社長・会長に財務・経理出身者はおらず（財務出身は代表取締役専務止まり）、1999〜2011年は東京銀行系出身者が社長・会長・副社長を占めた。「幹部（社長・会長）は管理部門から昇任」部分への反例。 |
| K-TRS-G-007 | H-KANEMATSU-G-02 | KANEMATSU | KANEMATSU | returned | KANEMATSU-general-validation | 中計最初の2年で投資的支出約321億円、ネットDERは目標1.0倍程度に対し0.45倍へ低下。資本配分方針が「子会社経由で実行される」以前に、計画規模で実行されていない可能性を示す。 |
