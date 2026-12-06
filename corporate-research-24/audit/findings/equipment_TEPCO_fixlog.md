# 修正記録｜TEPCO｜equipment

- 対象：reports/equipment/01_TEPCO.md（W5草稿）→ W7修正版。修正 TEPCO-equipment-W7FIX（opus/high）、2026-12-06。名前空間 TEPCO-EF。
- 根拠：独立監査 audit/reviews/equipment_TEPCO.md（AUDIT-equipment-B2-W7、needs_fix：critical 0／major 1／minor 5）、audit/issues.csv（owner=TEPCO-equipment-W5）。
- 再取得した原典：EDINET S100YIHR（東京電力HD第102期、S-TEPCO-G-001）、S100W4QX（第101期、S-TEPCO-E-008）、S100AP4S（第93期、S-TEPCO-E-001）、S100W0RO（関電工第111期、S-KANDENKO-E-001）。pdftotext -layout で確認（R-TEPCO-EF-001〜004）。
- 反映した共有記録：shared/models/equipment_w6_validation.md（V-VAL-E-019〜021）、shared/dependencies/equipment_hypothesis_branches.md（H-VAL-E-001〜003）。shared/record_corrections.md のうち本稿に関わるC-TEPCO-E-022・023の訂正は、W5草稿がすでにC-TEPCO-ER-004で反映済み。W6Vに本稿へ回付された反例はなかった。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs / re-opened location | status |
|---|---|---|---|---|---|
| AUD-EQU-TEPCO-01 | major | 「2007〜2010年の沿革に同種の株式譲渡の記載がない」は原典と矛盾していた（2007年8月に通信系2社を全数譲渡）。この誤った対照が V-TEPCO-ER-002・V-TEPCO-ER-009 の資本面の論拠になっていた | §歴史的全期間（観測事実・考察）、§事業価値（間接接続）、§知見と考察 3、§仮説・検証・反例（K-PWR-E-002行、H-PWR-E-04）、§結論 2、§主な限界 4、モデル（遅れ・検証状態）。沿革全期間の譲渡記載（2007年2件、2012年5件、2015〜2024年4件）を明記した。2012年の異例性は「1年5件」と「一部譲渡で関連会社化」の形式に限定した。H-PWR-E-04の予測1を再検定して inconclusive とし、V-TEPCO-ER-009 の supports は予測2に限定した | C-TEPCO-EF-001（C-TEPCO-ER-008の後段を訂正）、V-TEPCO-EF-001、R-TEPCO-EF-001／S-TEPCO-G-001 第１【企業の概況】２【沿革】pp.5-7 | fixed（台帳上のC-TEPCO-ER-008・V-TEPCO-ER-002・V-TEPCO-ER-009の訂正記録の追加は統括に依頼） |
| AUD-EQU-TEPCO-02 | minor | 構造モデル関係2の「廃炉・原子力（HD）＋送配電（PG）が9割超」は不正確だった（原子力・原子燃料＋PGは86.0%） | §構造モデル・適用限界 関係2、§結論 2、モデル 関係2・パラメータ表。「HD全体＋PGで91.7%（うち原子力・原子燃料33.4%、PG 52.6%）、原子力・原子燃料＋PGは86.0%」に修正した | C-TEPCO-EF-003、M-TEPCO-EF-001〜003／S-TEPCO-G-001 p.50 設備投資等の概要 | fixed |
| AUD-EQU-TEPCO-03 | minor | 責任主体の考察と結論1が、HDを「自社施設の運用者」と断定していた。題名で自社施設と判定できるのは126件中10件（7.9%）にすぎない | §責任主体（表の1行目、考察）、§結論 1、モデル（変数S、関係1、図）。題名で判定できる比率（自社10・他者7・不明101）を明記し、「仮説的な読み・本文未読」に格下げした | C-TEPCO-ER-011（書誌のみ） | fixed |
| AUD-EQU-TEPCO-04 | minor | 送配電比率の上昇を分子（PG絶対額）だけに帰していた | §知見と考察 4、§構造モデル 関係2、モデル 関係2・§7。「PGの伸び2.21倍がPG以外1.51倍（HD 1.31倍）を上回った」に修正した。FY2016基準の火力寄与5.1ポイントと残余9.5ポイントを明示した | C-TEPCO-EF-003、M-TEPCO-EF-004・005、R-TEPCO-EF-004／S-TEPCO-E-001 第93期 設備投資等の概要、S-TEPCO-G-001 p.50 | fixed |
| AUD-EQU-TEPCO-05 | minor | 関電工への資本関係（47.2%／46.35%／35.3%）の指標と時点が区別されていなかった | §最新年度（関係会社）、§事業価値（他社との関係に資本関係の項を新設）、§責任主体（表）、§仮説（H-XE-04）、§構造モデル 関係4、§条件付き将来像 E、§主な限界 6、モデル（E・関係4・パラメータ表）。議決権所有割合47.2%（2025-03末）・35.3%（2026-03末）と所有株式数割合46.35%（PG、2025-03末）を区別した。低下の経緯は未確認と明記した | C-TEPCO-EF-002、M-TEPCO-EF-006・007、R-TEPCO-EF-002・003／S-TEPCO-E-008・S-TEPCO-G-001 関係会社の状況、S-KANDENKO-E-001 大株主の状況 | fixed（低下の経緯は原典で特定できず未確認のまま） |
| AUD-EQU-TEPCO-06 | minor | 結論1の「施工は電力グループ外の民間市場に依存する」が、関電工の受注構成を東京電力側の施工調達の依存のように読ませていた | §結論 1、§事業価値（他社との関係）、モデル（図の施工行）。「関電工の建築設備工事の受注の98%以上がグループ外で、施工能力・人材は電力グループ外の民間市場で形成される」に修正した。東京電力側の施工調達先は未確認と明記した | C-PWR-E-008（S-KANDENKO-E-001 第111期 ｃ．完成工事高） | fixed |
| （W6V反映） | — | 本文が H-TEPCO-ER-01〜03 を「未検証」としていた | §仮説・検証・反例（その他の状態）、§構造モデル 関係1、§条件付き将来像 A〜C、§結論 3、モデル 検証状態。V-VAL-E-019（否定側のみ supports）・020（mixed）・021（inconclusive）と統合版 H-VAL-E-001〜003 を引用した | V-VAL-E-019〜021、H-VAL-E-001〜003 | fixed |
