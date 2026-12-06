# 証拠パック｜SUMITOMO_CORP｜general（正本台帳からの自動生成・引用は各レコードIDで行う）

## 法人同定

```json
{
 "status": "unverified",
 "legal_name": null,
 "legal_name_en": null,
 "corporate_number": null,
 "securities_code": null,
 "listed": null,
 "established": null,
 "headquarters": null,
 "boundaries": [],
 "consolidation_notes": null,
 "single_source_fields": null,
 "verification_issues": null,
 "source_ids": []
}
```

## 資料（8）

| ID | 種別 | 発行者 | 発行日 | 対象期 | アクセス | 重複元 | 表題 | 所在 |
|---|---|---|---|---|---|---|---|---|
| S-CORE-009 | market_data_aggregator | Yahoo Finance (二次集約データ) | None | 2000-01-31〜2026-12-04 | full |  | Yahoo Finance chart API 月次株価 8053.T (Sumitomo Corporation) | https://query1.finance.yahoo.com/v8/finance/chart/8053.T?range=max&interval=1mo&events=div,split |
| S-SUMITOMO_CORP-G-001 | securities_report | 関東財務局提出（EDINET） | 2026-06-12 | FY2025 (2025-04〜2026-03) | partial |  | 住友商事株式会社 有価証券報告書 第158期（2025年4月〜2026年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YARD.pdf |
| S-SUMITOMO_CORP-G-002 | securities_report | 関東財務局提出（EDINET） | 2019-06-21 | FY2018 (2018-04〜2019-03); 5年指標はFY2014〜FY | partial |  | 住友商事株式会社 有価証券報告書 第151期（2018年4月〜2019年3月） | https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100G2LA.pdf |
| S-SUMITOMO_CORP-G-003 | diet_record | 国立国会図書館 国会会議録検索システム | 1996-06-20 | 1996年6月（銅不正取引判明直後） | partial |  | 参議院 決算委員会 会議録（1996年6月20日）住友商事銅地金取引に関する質疑 | https://kokkai.ndl.go.jp/txt/113614103X00119960620/133 |
| S-SUMITOMO_CORP-G-004 | diet_record | 国立国会図書館 国会会議録検索システム | 2001-11-28 | 2001年11月（事件・代表訴訟・和解の事後言及） | partial |  | 衆議院 法務委員会 会議録（2001年11月28日 住友商事銅不正取引事件の言及） | https://kokkai.ndl.go.jp/txt/115305206X01420011128/218 |
| S-SUMITOMO_CORP-G-005 | diet_record | 国立国会図書館 国会会議録検索システム | 2017-02-08 | 2017年2月（資源事業の損失への言及） | partial |  | 参議院 資源エネルギーに関する調査会 会議録（2017年2月8日） | https://kokkai.ndl.go.jp/txt/119314396X00120170208/12 |
| S-SUMITOMO_CORP-G-006 | diet_record | 国立国会図書館 国会会議録検索システム | 2001-11-27 | 2001年11月 | partial |  | 衆議院 法務委員会 会議録（2001年11月27日）住友商事銅不正取引事件・代表訴訟への言及 | https://kokkai.ndl.go.jp/txt/115305206X01320011127/30 |
| S-SUMITOMO_CORP-G-007 | recruitment | 住友商事 | None | 現行 | not_retrieved |  | 住友商事 採用情報ページ（取得試行） | https://www.sumitomocorp.com/ja/jp/careers |

## 査読記録の範囲と限界（7）

| ID | 資料 | 範囲 | 限界 |
|---|---|---|---|
| R-SUMITOMO_CORP-G-001 | S-SUMITOMO_CORP-G-001 | partial | 288頁中の財務諸表注記・リスク全文・ガバナンス詳細・報酬・子会社一覧・図表（画像）は未読。キャッシュ・フロー・アロケーション図は画像のため数値未取得。役員一覧は一部のみ。 |
| R-SUMITOMO_CORP-G-002 | S-SUMITOMO_CORP-G-002 | partial | 199頁中の大半（リスク、役員、注記）は未読。FY2014赤字の個別原因は本資料で未確認。 |
| R-SUMITOMO_CORP-G-003 | S-SUMITOMO_CORP-G-003 | excerpt | 会議録の該当発言のみ。事件全体の経緯・原因分析は別資料が必要。議員の「1960億円」等は発言者の換算。 |
| R-SUMITOMO_CORP-G-004 | S-SUMITOMO_CORP-G-004 | excerpt | 国会議員の発言であり当事者資料ではない。和解額『四億三千万円』は発言のまま（単位・内容の確認は未了）。 |
| R-SUMITOMO_CORP-G-005 | S-SUMITOMO_CORP-G-005 | excerpt | 議員による報道引用であり、損失の内訳・事業名は未確認。独立検証は未了。 |
| R-SUMITOMO_CORP-G-006 | S-SUMITOMO_CORP-G-006 | excerpt | 発言の一部のみ。裁判記録自体は未取得。 |
| R-SUMITOMO_CORP-G-007 | S-SUMITOMO_CORP-G-007 | metadata | 採用区分・初期配属・研修の公式記述は取得できず。有報の人的資本記述で代替。 |

## 主張（50）

| ID | 種別 | 期間 | タグ | 主張 | 証拠 | 限界 |
|---|---|---|---|---|---|---|
| C-SUMITOMO_CORP-G-001 | fact | 1919 | history | 1919年12月24日に大阪北港株式会社として設立され、大阪北港地帯の埋立・整地・港湾修築と不動産経営を行った。 | S-SUMITOMO_CORP-G-001@【沿革】p.4(support) | 有報の沿革記述に基づく。 |
| C-SUMITOMO_CORP-G-002 | fact | 1944 | history,business | 1944年に株式会社住友ビルデイングを合併し住友土地工務株式会社と改称、長谷部竹腰建築事務所の営業を譲り受け不動産経営と土木建築の設計・監理を営む総合不動産会社となった。 | S-SUMITOMO_CORP-G-001@【沿革】p.4(support) |  |
| C-SUMITOMO_CORP-G-003 | fact | 1945-1952 | history | 1945年11月に終戦後の新分野として商事部門へ進出し日本建設産業株式会社と改称、1952年6月に住友商事株式会社へ改称した。住友連系各社の製品と各業界大手生産会社の製品を扱った。 | S-SUMITOMO_CORP-G-001@【沿革】p.4(support) |  |
| C-SUMITOMO_CORP-G-004 | fact | 1950 | history,business | 1950年7月に土木建築の設計監理部門を日建設計工務株式会社（現・日建設計）として独立させた。 | S-SUMITOMO_CORP-G-001@【沿革】p.4(support) | 現在の資本関係は未確認。 |
| C-SUMITOMO_CORP-G-005 | fact | 1962-2001 | history,governance | 1962年に大阪・東京の営業部門を一体化して商品本部制（9本部）を導入し、1979年に4営業部門制、2001年に6グループのコーポレート部門と9事業部門28本部へ再編した。 | S-SUMITOMO_CORP-G-001@【沿革】p.4(support) |  |
| C-SUMITOMO_CORP-G-006 | fact | 2014-2024 | history,governance | 2014年に国内ブロック制を廃止、2015年にコーポレート部門のグループ制を廃止して担当役員制を導入、2024年4月に営業部門を戦略ビジネスユニット（SBU）に再編し9営業グループを設置した。 | S-SUMITOMO_CORP-G-001@【沿革】p.4(support) |  |
| C-SUMITOMO_CORP-G-007 | fact | 1969-2026 | history,business,finance | 1969年に住商コンピューターサービス（現SCSK）、1995年にジュピターテレコム（現JCOM）を設立した。2026年3月にSCSKは連結子会社SCインベストメンツ・マネジメントを通じた公開買付けで上場廃止となった。 | S-SUMITOMO_CORP-G-001@【沿革】p.4(support) | 買付価格・総額は未確認。 |
| C-SUMITOMO_CORP-G-008 | fact | 1996 | history,supplement,governance | 1996年6月、担当大臣は国会答弁で、住友商事職員の無許可の銅地金取引により会社が負担するおそれのある金額が約18億ドル程度と予想されると報告を受けていると述べた。米CFTCと英当局の調査に同社が協力する過程で判明したとされる。 | S-SUMITOMO_CORP-G-003@発言133（塚原国務大臣答弁）(support) | 最終損失額は別資料（未取得）。 |
| C-SUMITOMO_CORP-G-009 | fact | 1985-2001 | history,supplement,governance | 2001年の国会審議で議員は、同事件を、部長が銅地金の簿外取引による米国銀行への債務返済のため1985年から無許可の会社名義取引を続け約2,850億円の損害を与えた事件で、取締役の監督義務違反を理由とする代表訴訟を経て和解したと説明した。 | S-SUMITOMO_CORP-G-004@発言218(support); S-SUMITOMO_CORP-G-006@発言030(support) | 同じ国会会議録系統の複数発言のため独立証拠は1系統として扱う。原典（判決・和解文書）未確認。 |
| C-SUMITOMO_CORP-G-010 | fact | 2016-2017 | history,external,supplement | 2017年の国会調査会で議員が、日経新聞朝刊を引用して住友金属鉱山・住友商事の損失1,100億円に触れ、資源の評価能力の問題だと指摘した。 | S-SUMITOMO_CORP-G-005@発言012(support) | 損失の事業名はこの資料から確定できない。有報側との照合が必要。 |
| C-SUMITOMO_CORP-G-011 | fact | FY2014-FY2015 | history,finance | FY2014（2015年3月期）は親会社の所有者に帰属する当期損失△731.7億円（IFRS連結）で、翌FY2015は745.5億円の利益に回復した。 | S-SUMITOMO_CORP-G-002@【主要な経営指標等の推移】p.2(support) | 赤字の個別原因は本資料内で未確認。 |
| C-SUMITOMO_CORP-G-012 | fact | FY2017-FY2018 | history,finance,business | 2018年度にマダガスカルニッケル事業で約104億円の減損損失を計上した。前期（2017年度）はインドネシア商業銀行で151億円の減損があった。 | S-SUMITOMO_CORP-G-002@業績説明（減損）(support) | 金額は有報本文の記述（億円）。 |
| C-SUMITOMO_CORP-G-013 | fact | 2018-2026 | history,finance | 2018年5月に『中期経営計画2020』（2020年度までの3か年）、2024年度から『中期経営計画2026』（テーマ『No.1事業群』）を実施している。 | S-SUMITOMO_CORP-G-002@経営方針 中計2020(support); S-SUMITOMO_CORP-G-001@経営方針 pp.12-13(support) |  |
| C-SUMITOMO_CORP-G-014 | fact | 2022-2024 | history,governance,market | 2022年4月に東京証券取引所プライム市場へ移行し、2024年4月から監査等委員会設置会社となった。 | S-SUMITOMO_CORP-G-001@【沿革】p.4／ガバナンスの概要(support) | 監査等委員会設置会社への移行時期は『2024年4月よりスタートした中計2026において…移行』との記述による。 |
| C-SUMITOMO_CORP-G-015 | fact | FY2025-FY2026 | finance | FY2025の親会社の所有者に帰属する当期利益は6,003億円で過去最高。FY2026は6,300億円の過去最高更新を計画している（中東情勢等に備えた△300億円のバッファーを含む）。 | S-SUMITOMO_CORP-G-001@【経営方針】pp.12,20(support) | 計画は会社見通しであり実績ではない。 |
| C-SUMITOMO_CORP-G-016 | fact | FY2025 | finance,business | FY2025のセグメント別当期利益は、エネルギートランスフォーメーション1,024億円、輸送機・建機889億円、資源823億円、都市総合開発815億円、鉄鋼743億円、自動車632億円、化学品・エレクトロニクス・農業265億円、メディア・デジタル512億円、ライフスタイル△36億円、消去又は全社335億円（合計6,003億円）。 | S-SUMITOMO_CORP-G-001@pp.81-82 事業セグメント別当期利益(support) | 消去又は全社に繰越欠損金等への税効果計上が含まれる。 |
| C-SUMITOMO_CORP-G-017 | fact | FY2024-FY2025 | finance,business | FY2025の資源セグメント当期利益は823億円で前期911億円から88億円減（豪州石炭の価格下落・原料炭販売減、南ア鉄鉱石の価格下落、銅は価格上昇で増益）。 | S-SUMITOMO_CORP-G-001@p.82(support) |  |
| C-SUMITOMO_CORP-G-018 | fact | FY2024-FY2025 | finance | 親会社所有者帰属持分比率は2024年度末の40.0%から2025年度末の33.9%へ低下し、総資産は11.63兆円から13.64兆円へ増加した。 | S-SUMITOMO_CORP-G-001@【主要な経営指標等の推移】p.2(support) | 増加の要因別内訳は本調査では未取得。 |
| C-SUMITOMO_CORP-G-019 | fact | FY2026-FY2028 | finance | 会社は、財務健全性を大型投資実行前（2024年度末）の水準まで2028年度末までの3年間で戻す計画で、一方で株主還元方針は継続し戦略的投資も例年と同規模で実施するとしている。 | S-SUMITOMO_CORP-G-001@p.21(support) | 計画値であり実現は将来の検証対象。 |
| C-SUMITOMO_CORP-G-020 | fact | FY2025-FY2026 | finance,market | 株主還元方針は総還元性向40%以上、累進配当で、2026年5月に800億円（うち2025年度追加100億円、2026年度700億円）を上限とする自己株式取得を決定し、2026年7月1日付で1株を4株に分割する。 | S-SUMITOMO_CORP-G-001@p.22／配当政策(support) |  |
| C-SUMITOMO_CORP-G-021 | fact | FY2024-FY2025 | finance | FY2025の営業CFは8,135億円、投資CFは△1,559億円、財務CFは△2,525億円で、前年度（営業6,123億円、投資△4,614億円）に比べ投資支出が縮小した。 | S-SUMITOMO_CORP-G-001@【主要な経営指標等の推移】p.2(support) |  |
| C-SUMITOMO_CORP-G-022 | fact | FY2025 | finance,technology,business | FY2025の設備投資等の概要の記述は、都市総合開発グループでの国内オフィスビルの売却と国内オフィスビル土地建物の取得に限られ、研究開発活動は『特記事項なし』とされている。 | S-SUMITOMO_CORP-G-001@p.92-93 研究開発活動・設備投資等の概要(support) | 総合商社の主な投資は事業投資（金融資産）であり、設備投資記述は投資の全体像を示さない。 |
| C-SUMITOMO_CORP-G-023 | fact | FY2025-FY2026 | finance,business,history | 会社は2025年度に政策保有株式、ティーガイア、マイダス、北米メロン事業、Sekal ASの売却等の資産入替を進め、アンバトビーニッケル事業は2026年5月に全出資持分の譲渡契約を締結したとする。 | S-SUMITOMO_CORP-G-001@p.13(support) | 譲渡完了や損益影響は未確認。 |
| C-SUMITOMO_CORP-G-024 | fact | 2026-03-31 | market | 2026年3月末の大株主は日本マスタートラスト信託銀行（信託口）15.83%、STATE STREET BANK 505104 9.78%、日本カストディ銀行（信託口）5.40%、住友生命保険2.64%、ADR預託銀行1.85%（上位5件を確認）。 | S-SUMITOMO_CORP-G-001@【大株主の状況】(support) | 上位5件のみ確認。名義と実質所有は一致しない。 |
| C-SUMITOMO_CORP-G-025 | fact | FY2025 | market | 株主総利回りはFY2025で406.5%（比較指標TOPIX配当込み202.2%）で、5期前基準で前年から上昇。最高株価6,755円、最低2,786.5円（分割前）。 | S-SUMITOMO_CORP-G-001@【提出会社の経営指標等】p.3(support) | 算定起点は会社開示による。 |
| C-SUMITOMO_CORP-G-026 | fact | 2000-2026 | market | 東証8053.Tの月次終値データ（Yahoo由来の二次集約）が既存のS-CORE-009/M-CORE-033〜036にあり、2000年以降の最大ドローダウンは2007年6月→2008年11月の△66.5%。 | S-CORE-009@M-CORE-035(support) | 他の指標詳細は本タスクでは再取得しない。 |
| C-SUMITOMO_CORP-G-027 | fact | 1982-2024 | leaders,governance | 現社長上野真吾は1982年入社、2013年執行役員、2023年6月代表取締役副社長執行役員（金属事業部門、資源・化学品事業部門及びエネルギーイノベーション・イニシアチブ管掌）、2024年4月に社長執行役員CEOとなった。 | S-SUMITOMO_CORP-G-001@【役員の状況】(support) | 有報掲載の公的役員情報。 |
| C-SUMITOMO_CORP-G-028 | fact | 1984-2024 | leaders,governance | 取締役会長の兵頭誠之は1984年入社、2018年4月に社長執行役員CEO、2018年6月代表取締役社長、2024年4月取締役会長となった。 | S-SUMITOMO_CORP-G-001@【役員の状況】(support) | 在任中の事業部門の出身は抜粋範囲では未確認。 |
| C-SUMITOMO_CORP-G-029 | fact | 2019-2024 | leaders,business | 取締役副会長の南部智一は1982年入社で、2019年からメディア・デジタル事業部門長（CDO）、2022年に副社長（メディア・デジタル事業部門及び生活・不動産事業部門管掌）を務めた。 | S-SUMITOMO_CORP-G-001@【役員の状況】(support) |  |
| C-SUMITOMO_CORP-G-030 | fact | 2023-2026 | leaders,governance | 社長付取締役の清島隆之は2023年に人材・総務・法務担当役員（CAO・CCO）、2024年に企画・サステナビリティ・人材等の管掌副社長、副社長執行役員諸岡礼二は財務・経理・リスクマネジメントグループ長（CFO）を務め、コーポレート部門出身役員が経営中枢に存在する。 | S-SUMITOMO_CORP-G-001@【役員の状況】(support) | 全役員の出身部門の集計は未実施。 |
| C-SUMITOMO_CORP-G-031 | fact | 2026-06 | governance,leaders | 取締役15名のうち過半数の8名が独立社外取締役で、指名・報酬諮問委員会は過半数が社外取締役で社外取締役が委員長を務める。役員15名中女性3名（20%）。 | S-SUMITOMO_CORP-G-001@【役員の状況】／コーポレート・ガバナンスの概要(support) |  |
| C-SUMITOMO_CORP-G-032 | fact | 2026-06 | governance | 社外取締役の経歴には他社の元経営者（元NTT代表取締役社長、元日本航空、ユニ・チャーム社長等）が含まれる。 | S-SUMITOMO_CORP-G-001@【役員の状況】(support) | 有報の記述を要約。個別の氏名は記載しない。 |
| C-SUMITOMO_CORP-G-033 | fact | FY2025 | business,governance | 事業は9つの営業グループ（鉄鋼、自動車、輸送機・建機、都市総合開発、メディア・デジタル、ライフスタイル、資源、化学品・エレクトロニクス・農業、エネルギートランスフォーメーション）に区分され、戦略ビジネスユニット（SBU）が基本単位である。 | S-SUMITOMO_CORP-G-001@【事業の内容】p.5(support) | 2026年4月にメディア・デジタルはコミュニケーションサービスに改称、DX・ITグループをデジタル・AIグループとして営業グループ化。 |
| C-SUMITOMO_CORP-G-034 | fact | FY2025 | business,history | 不動産は都市総合開発グループ（不動産・工業団地・サステナブルシティ・基幹インフラ・デジタルインフラの開発・運営・アセットマネジメント、建設資材、機電設備、物流・保険）に属し、FY2025は資産回転の積極促進と大口案件の引渡しで当期利益815億円（前期771億円）。 | S-SUMITOMO_CORP-G-001@p.5, p.82(support) | 不動産単独の利益は未開示（グループ合計）。 |
| C-SUMITOMO_CORP-G-035 | fact | 2026-03-31 | business,employment,governance | 連結従業員数は82,488人（臨時22,032人）で、ライフスタイル16,885人（臨時12,710人）、メディア・デジタル21,583人が大きい。連結セグメント別従業員の大半はグループ会社（サミット、SCSK等）に所属する。 | S-SUMITOMO_CORP-G-001@【従業員の状況】p.177(support) | 『大半がグループ会社所属』は有報の主要関係会社表からの推論を含む。 |
| C-SUMITOMO_CORP-G-036 | fact | FY2025 | business,history | 三井住友ファイナンス＆リース、JCOM、ショップチャンネル等は持分法適用会社、SCSK・サミット・住友商事グローバルメタルズ等は連結子会社として主要関係会社に挙げられる（住友グループ他社との合弁を含む）。 | S-SUMITOMO_CORP-G-001@【事業の内容】p.5(support) |  |
| C-SUMITOMO_CORP-G-037 | fact | FY2026 | business,finance | FY2026の利益計画は成長8分野（デジタル、リース、不動産、エネルギーソリューション、鉄鋼、ヘルスケア、建機、アグリ）の積み上げで6,600億円、前年度比790億円増をSCSK・米国航空機リース会社の貢献等で見込む。 | S-SUMITOMO_CORP-G-001@pp.13,20(support) | 計画であり実績ではない。 |
| C-SUMITOMO_CORP-G-038 | fact | FY2026 | external,business | 有報は中東情勢（ホルムズ海峡の航行困難）による供給途絶と価格上昇を足元の経営環境として記載し、鉄鋼・自動車等のセグメント見通しに織り込んでいる。 | S-SUMITOMO_CORP-G-001@pp.16-17(support) | 同環境の独立確認は未実施（会社記述）。 |
| C-SUMITOMO_CORP-G-039 | fact | 2026-03-31 | employment,mid,senior,young | 提出会社の従業員数は4,938人、平均年齢43.3歳、平均勤続18年3か月、平均年間給与18,402,971円（前年度比5.5%増、嘱託除く18,906,975円）。うち他社への出向者は1,639人、嘱託は366人。 | S-SUMITOMO_CORP-G-001@【従業員の状況】p.177(support) | 個人情報なし。『出向者』は営業グループ等の出向先別の内訳は未確認。 |
| C-SUMITOMO_CORP-G-040 | fact | FY2018-FY2025 | employment,senior,mid | 単体の従業員数は2019年3月5,126人（平均42.6歳、勤続18年2か月、年間給与13,895,582円）から2026年3月4,938人（43.3歳、18年3か月、18,402,971円）へ、人数微減・給与は約32%増となった。 | S-SUMITOMO_CORP-G-001@p.177(support); S-SUMITOMO_CORP-G-002@提出会社の従業員状況(support) | 賞与・手当の算入基準が年により異なる可能性。 |
| C-SUMITOMO_CORP-G-041 | fact | 2026-03-31 | employment,culture,mid | 管理職に占める女性従業員の割合は11.2%、男性育休取得率79.6%、男女間賃金差異は全労働者63.1%（正規62.6%）。会社は差異の主因を、従来採用時に2つの職掌区分があり女性の多くが転居を伴う転勤のない事務職掌に属していたことと説明し、2022年に職掌を一本化した。 | S-SUMITOMO_CORP-G-001@p.178(support) | 会社の説明であり独立検証ではない。 |
| C-SUMITOMO_CORP-G-042 | fact | FY2025 | young,employment,culture,technology | 人材育成として、階層別研修と別子銅山訪問研修で住友の事業精神に触れる機会を設け、営業グループごとの研修、海外トレイニー派遣や事業会社への出向による現場経験、e-learning、2026年度からのデジタルスキル認定制度『Dグレード』を整備している。 | S-SUMITOMO_CORP-G-001@p.56(support) | 制度の実施規模・参加率は未取得。 |
| C-SUMITOMO_CORP-G-043 | fact | FY2025 | mid,senior,employment | 職務等級制度は、組織マネジメントを担うマネジメント職群と、専門性でプロジェクトを牽引するエキスパート職群の複線型で、Pay for Job, Pay for Performanceの考え方に基づく。 | S-SUMITOMO_CORP-G-001@pp.56-57, p.178(support) | 制度の運用実態（昇格比率等）は未確認。 |
| C-SUMITOMO_CORP-G-044 | fact | FY2025 | leaders,mid,governance,employment | 次世代経営人財については、社長・グループCEO・地域組織長によるタレントレビュー、グループ越境異動や異なるセグメントでの経験付与、Job Grading導入を進めており、有報は年功や属性にとらわれた配置から脱却できない場合に経営人財パイプラインが枯渇するリスクを明記している。 | S-SUMITOMO_CORP-G-001@pp.55-56(support) | リスクの自己認識であり、現状の実態を示すわけではない。 |
| C-SUMITOMO_CORP-G-045 | fact | FY2025 | culture,governance | 会社は『住友の事業精神』と経営理念を企業倫理のバックボーンとし、コーポレートガバナンス原則を策定している。 | S-SUMITOMO_CORP-G-001@ガバナンスの概要(support) | 理念の実際の行動への反映は別途検証が必要。 |
| C-SUMITOMO_CORP-G-046 | fact | FY2025 | technology,business | DX・AI面では、SCSKの完全子会社化を経てデジタル・AI戦略（DAIS）を策定し、事業現場でのデジタル・AI活用による収益性向上を掲げる。 | S-SUMITOMO_CORP-G-001@p.13(support) | 成果は未確認。 |
| C-SUMITOMO_CORP-G-047 | inference | FY2025 | governance,employment,mid | 【推論】単体従業員4,938人に対し連結82,488人であり、単体の約3分の1（1,639人）が他社へ出向しているため、人材形成と収益の多くは子会社・関連会社の現場を通じて行われていると推察される。 | S-SUMITOMO_CORP-G-001@p.177(support) | 出向先の構成・業務の実態は未確認。要検証。 |
| C-SUMITOMO_CORP-G-048 | inference | FY2014-FY2025 | history,finance,business | 【推論】FY2014赤字（△732億円）、FY2017のインドネシア銀行減損（151億円）、FY2018のマダガスカルニッケル減損（104億円）、2025年度のアンバトビー譲渡契約は、大型・海外・資源/金融系出資の評価時点の遅れが損益に現れる傾向を示唆する。 | S-SUMITOMO_CORP-G-001@p.13, p.2(support); S-SUMITOMO_CORP-G-002@業績説明(support) | 各案件の個別原因は未確認で、単一原因とは断定できない。 |
| C-SUMITOMO_CORP-G-049 | inference | 2014-2024 | governance,history | 【推論】2014年以降、国内ブロック制廃止（2014）、グループ制から担当役員制（2015）、SBU再編（2024）と、組織階層を簡素化し戦略単位へ権限を寄せる方向の再編が続いている。 | S-SUMITOMO_CORP-G-001@【沿革】p.4(support) | 組織図・権限規程は未取得。 |
| C-SUMITOMO_CORP-G-050 | interpretation | FY2025 | finance | 2025年度は自己資本比率が低下した一方で営業CFは過去5期で最大の8,135億円であり、財務健全性の低下を営業CFが補う構図が同時に観察される。 | S-SUMITOMO_CORP-G-001@p.2(support) | 営業CFと配当・投資の対応は未分解。 |

## 数値（70）

| ID | 指標 | 期間 | 値 | 単位 | 範囲 | 資料@所在 | 基準 |
|---|---|---|---|---|---|---|---|
| M-CORE-033 | share_price_first_available_monthly_close | 2000-01-31 | 304.5 | JPY | listed share (ticker 8053.T) | S-CORE-009@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-034 | share_price_latest_monthly_close | 2026-12-04 | 1648.0 | JPY | listed share (ticker 8053.T) | S-CORE-009@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-035 | share_price_max_drawdown_monthly | 2007-06-30→2008-11-30 | -0.6652 | ratio | listed share (ticker 8053.T) | S-CORE-009@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-CORE-036 | share_price_cagr_ex_dividend | 2000-01-31〜2026-12-04 | 0.0649 | ratio/yr | listed share (ticker 8053.T) | S-CORE-009@evidence/model_runs/RUN-CORE-MARKET-001/summary.cs | 分割調整済み月末終値（配当調整なし）。二次データ、取引所公式値と未照合。 |
| M-SUMITOMO_CORP-G-001 | revenue | FY2014 (2014-04-01〜2015-03-31) | 3762236 | 百万円 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-002 | net_income_attributable_to_owners | FY2014 (2014-04-01〜2015-03-31) | -73170 | 百万円 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-003 | operating_cash_flow | FY2014 (2014-04-01〜2015-03-31) | 243695 | 百万円 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-004 | employees_consolidated | FY2014 (2014-04-01〜2015-03-31) | 75448 | 人 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | 期末就業人員、臨時除く |
| M-SUMITOMO_CORP-G-005 | revenue | FY2015 (2015-04-01〜2016-03-31) | 4010808 | 百万円 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-006 | net_income_attributable_to_owners | FY2015 (2015-04-01〜2016-03-31) | 74546 | 百万円 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-007 | operating_cash_flow | FY2015 (2015-04-01〜2016-03-31) | 599708 | 百万円 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-008 | employees_consolidated | FY2015 (2015-04-01〜2016-03-31) | 66860 | 人 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | 期末就業人員、臨時除く |
| M-SUMITOMO_CORP-G-009 | revenue | FY2018 (2018-04-01〜2019-03-31) | 5339238 | 百万円 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-010 | net_income_attributable_to_owners | FY2018 (2018-04-01〜2019-03-31) | 320523 | 百万円 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-011 | operating_cash_flow | FY2018 (2018-04-01〜2019-03-31) | 268883 | 百万円 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-012 | employees_consolidated | FY2018 (2018-04-01〜2019-03-31) | 65662 | 人 | 連結 | S-SUMITOMO_CORP-G-002@p.2 連結経営指標等 | 期末就業人員、臨時除く |
| M-SUMITOMO_CORP-G-013 | revenue | FY2023 (2023-04-01〜2024-03-31) | 6910302 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-014 | net_income_attributable_to_owners | FY2023 (2023-04-01〜2024-03-31) | 386352 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-015 | total_assets | FY2023 (2023-04-01〜2024-03-31) | 11032583 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-016 | equity_ratio_attributable_to_owners | FY2023 (2023-04-01〜2024-03-31) | 40.3 | % | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-017 | roe_attributable_to_owners | FY2023 (2023-04-01〜2024-03-31) | 9.4 | % | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-018 | operating_cash_flow | FY2023 (2023-04-01〜2024-03-31) | 608850 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-019 | investing_cash_flow | FY2023 (2023-04-01〜2024-03-31) | -219210 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-020 | employees_consolidated | FY2023 (2023-04-01〜2024-03-31) | 79692 | 人 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | 期末就業人員、臨時除く |
| M-SUMITOMO_CORP-G-021 | revenue | FY2024 (2024-04-01〜2025-03-31) | 7292084 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-022 | net_income_attributable_to_owners | FY2024 (2024-04-01〜2025-03-31) | 561859 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-023 | total_assets | FY2024 (2024-04-01〜2025-03-31) | 11631161 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-024 | equity_ratio_attributable_to_owners | FY2024 (2024-04-01〜2025-03-31) | 40.0 | % | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-025 | roe_attributable_to_owners | FY2024 (2024-04-01〜2025-03-31) | 12.4 | % | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-026 | operating_cash_flow | FY2024 (2024-04-01〜2025-03-31) | 612281 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-027 | investing_cash_flow | FY2024 (2024-04-01〜2025-03-31) | -461386 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-028 | employees_consolidated | FY2024 (2024-04-01〜2025-03-31) | 83327 | 人 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | 期末就業人員、臨時除く |
| M-SUMITOMO_CORP-G-029 | revenue | FY2025 (2025-04-01〜2026-03-31) | 7337259 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-030 | net_income_attributable_to_owners | FY2025 (2025-04-01〜2026-03-31) | 600334 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-031 | total_assets | FY2025 (2025-04-01〜2026-03-31) | 13638338 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-032 | equity_ratio_attributable_to_owners | FY2025 (2025-04-01〜2026-03-31) | 33.9 | % | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-033 | roe_attributable_to_owners | FY2025 (2025-04-01〜2026-03-31) | 12.9 | % | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-034 | operating_cash_flow | FY2025 (2025-04-01〜2026-03-31) | 813456 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-035 | investing_cash_flow | FY2025 (2025-04-01〜2026-03-31) | -155892 | 百万円 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | IFRS、原値、名目、分割前株数基準 |
| M-SUMITOMO_CORP-G-036 | employees_consolidated | FY2025 (2025-04-01〜2026-03-31) | 82488 | 人 | 連結 | S-SUMITOMO_CORP-G-001@p.2 連結経営指標等 | 期末就業人員、臨時除く |
| M-SUMITOMO_CORP-G-037 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 743 | 億円 | 鉄鋼 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値 |
| M-SUMITOMO_CORP-G-038 | segment_net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 684 | 億円 | 鉄鋼 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値、前期比較欄 |
| M-SUMITOMO_CORP-G-039 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 632 | 億円 | 自動車 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値 |
| M-SUMITOMO_CORP-G-040 | segment_net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 512 | 億円 | 自動車 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値、前期比較欄 |
| M-SUMITOMO_CORP-G-041 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 889 | 億円 | 輸送機・建機 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値 |
| M-SUMITOMO_CORP-G-042 | segment_net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 1015 | 億円 | 輸送機・建機 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値、前期比較欄 |
| M-SUMITOMO_CORP-G-043 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 815 | 億円 | 都市総合開発 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値 |
| M-SUMITOMO_CORP-G-044 | segment_net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 771 | 億円 | 都市総合開発 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値、前期比較欄 |
| M-SUMITOMO_CORP-G-045 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 512 | 億円 | メディア・デジタル | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値 |
| M-SUMITOMO_CORP-G-046 | segment_net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 452 | 億円 | メディア・デジタル | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値、前期比較欄 |
| M-SUMITOMO_CORP-G-047 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | -36 | 億円 | ライフスタイル | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値 |
| M-SUMITOMO_CORP-G-048 | segment_net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 141 | 億円 | ライフスタイル | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値、前期比較欄 |
| M-SUMITOMO_CORP-G-049 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 823 | 億円 | 資源 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値 |
| M-SUMITOMO_CORP-G-050 | segment_net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 911 | 億円 | 資源 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値、前期比較欄 |
| M-SUMITOMO_CORP-G-051 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 265 | 億円 | 化学品・エレクトロニクス・農業 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値 |
| M-SUMITOMO_CORP-G-052 | segment_net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 214 | 億円 | 化学品・エレクトロニクス・農業 | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値、前期比較欄 |
| M-SUMITOMO_CORP-G-053 | segment_net_income_attributable | FY2025 (2025-04-01〜2026-03-31) | 1024 | 億円 | エネルギートランスフォーメーション | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値 |
| M-SUMITOMO_CORP-G-054 | segment_net_income_attributable | FY2024 (2024-04-01〜2025-03-31) | 964 | 億円 | エネルギートランスフォーメーション | S-SUMITOMO_CORP-G-001@p.82 事業セグメント別当期利益 | IFRS、原値、前期比較欄 |
| M-SUMITOMO_CORP-G-055 | employees_non_consolidated | FY2025 (2025-04-01〜2026-03-31) | 4938 | 人 | 単体（提出会社） | S-SUMITOMO_CORP-G-001@p.177 | 他社への出向者1,639人を含む |
| M-SUMITOMO_CORP-G-056 | average_age_non_consolidated | FY2025 (2025-04-01〜2026-03-31) | 43.3 | 歳 | 単体（提出会社） | S-SUMITOMO_CORP-G-001@p.177 |  |
| M-SUMITOMO_CORP-G-057 | average_tenure_non_consolidated | FY2025 (2025-04-01〜2026-03-31) | 18.25 | 年 | 単体（提出会社） | S-SUMITOMO_CORP-G-001@p.177 | 18年3か月を小数換算 |
| M-SUMITOMO_CORP-G-058 | average_annual_salary_non_consolidated | FY2025 (2025-04-01〜2026-03-31) | 18402971 | 円 | 単体（提出会社） | S-SUMITOMO_CORP-G-001@p.177 | 賞与・時間外・在宅勤務手当を含む。単位は円 |
| M-SUMITOMO_CORP-G-059 | average_annual_salary_non_consolidated | FY2018 (2018-04-01〜2019-03-31) | 13895582 | 円 | 単体（提出会社） | S-SUMITOMO_CORP-G-002@提出会社の状況 | 賞与・時間外を含む。単位は円 |
| M-SUMITOMO_CORP-G-060 | female_manager_ratio | FY2025 (2025-04-01〜2026-03-31) | 11.2 | % | 単体（提出会社） | S-SUMITOMO_CORP-G-001@p.178 |  |
| M-SUMITOMO_CORP-G-061 | male_childcare_leave_rate | FY2025 (2025-04-01〜2026-03-31) | 79.6 | % | 単体（提出会社） | S-SUMITOMO_CORP-G-001@p.178 | 育児休業等及び育児目的休暇の取得割合 |
| M-SUMITOMO_CORP-G-062 | gender_pay_gap_all_workers_ratio | FY2025 (2025-04-01〜2026-03-31) | 63.1 | % | 単体（提出会社） | S-SUMITOMO_CORP-G-001@p.178 | 男性賃金に対する女性賃金の割合 |
| M-SUMITOMO_CORP-G-063 | shareholder_return_ratio_floor_policy | FY2026- | 40 | % | 連結 | S-SUMITOMO_CORP-G-001@p.22 | 方針の下限値（総還元性向40%以上） |
| M-SUMITOMO_CORP-G-064 | treasury_stock_buyback_cap | 2026-05-01決議 | 800 | 億円 | 連結 | S-SUMITOMO_CORP-G-001@p.22 | 上限額 |
| M-SUMITOMO_CORP-G-065 | top_shareholder_ratio_master_trust | 2026-03-31 | 15.83 | % | 大株主 | S-SUMITOMO_CORP-G-001@【大株主の状況】 | 自己株式除く発行済株式総数に対する割合 |
| M-SUMITOMO_CORP-G-066 | total_shareholder_return_5y_index | FY2025 | 406.5 | % | 提出会社 | S-SUMITOMO_CORP-G-001@p.3 | 会社開示、比較指標TOPIX 202.2% |

## 仮説（全版・全状態 3）

- **H-SUMITOMO_CORP-G-01** v1 状態=candidate 置換元=- 作成=SUMITOMO_CORP-general-W1 企業=SUMITOMO_CORP
  - 主張：住友商事の資本配分は『大型投資で自己資本比率が低下→資産入替で回復』の循環で動き、回復には2〜3年の時間遅れがある（投資が先行し、売却益が後追いする）。
  - 予測：大型投資の翌年度に持分比率が低下し、2〜3年後までに投資前水準へ戻る（会社計画は2028年度末）; 資産入替益の大きい年度に投資CFが縮小する ／ 反証条件：2028年度末までに持分比率が投資前（40%前後）に戻らず、かつ資産入替が増えない場合、または過去期に同様の低下→回復の対がない場合
- **H-SUMITOMO_CORP-G-02** v1 状態=candidate 置換元=- 作成=SUMITOMO_CORP-general-W1 企業=SUMITOMO_CORP
  - 主張：同社の大きな損失は、不正・統制事案（1996年）と大型海外資源・金融出資の評価遅れ（2014年以降）に二分され、後者は出資後数年で減損として顕在化する。
  - 予測：大型出資から5〜10年内に減損・譲渡が発生する; 事件後（1996〜2001）に統制強化が開示されるが、2010年代の損失は別系統である ／ 反証条件：主要な減損が小型案件や単年度の市況のみで説明でき、大型出資との関係がない場合
- **H-SUMITOMO_CORP-G-03** v1 状態=candidate 置換元=- 作成=SUMITOMO_CORP-general-W1 企業=SUMITOMO_CORP
  - 主張：単体の人員は小さく（約4,900人）で約3分の1が出向中であり、収益と人材形成の実質的な場は子会社・関連会社にあるため、本社の権限は組織再編（SBU化等）で戦略単位へ集約される方向に動く。
  - 予測：単体人員は連結の伸びに比べ横ばい（5,126→4,938）; 再編後も出向比率は低下しない; SBU単位のROIC管理が強まる ／ 反証条件：出向比率が低下し連結従業員に占める単体比率が上昇する、またはSBU再編後に権限規程が分散化する場合

## 検証（0）

| ID | 仮説 | 判定 | 標本外 | 期間 | 検証者 | 方法 | 結果 | 反例 |
|---|---|---|---|---|---|---|---|---|

## 転用（0）

| ID | 仮説 | 発 | 着 | 状態 | 検証 | 注記 |
|---|---|---|---|---|---|---|

## 反例（0）

| ID | 仮説 | 発見先 | 影響企業 | 状態 | 還元先 | 内容 |
|---|---|---|---|---|---|---|
