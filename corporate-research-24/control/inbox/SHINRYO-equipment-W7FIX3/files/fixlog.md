# 修正記録（最終監査）｜SHINRYO｜equipment

修正：SHINRYO-equipment-W7FIX3（opus/high）・2026-12-06。対象：reports/equipment/21_SHINRYO.md。全社統合の最終監査（AUDIT-final、audit/reviews/final_audit.md 第160行付近）の指摘 AUD-FIN-ALL-04 に対応した。この報告書を対象とする未解決の指摘は、ほかに audit/issues.csv にない。後継版確認ブロック（SUCCESSOR-CHECK）と監査状況ブロック（AUDIT-STATUS）は統括が再生成するため変更していない。V記録は作成していない。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs | status |
|---|---|---|---|---|---|
| AUD-FIN-ALL-04 | minor | 設備層の主張 C-SHINRYO-ER-013・C-SHINRYO-ER-014・C-SHINRYO-EF-003 が、総合層の登録資料 S-SHINRYO-G-027（新本社ビル竣工ニュース）を根拠とする。主張の rationale は「原文を再読」とするが、設備層の査読記録がなかった（査読は総合層の R-SHINRYO-G-027 のみ。範囲は本文冒頭〜主要段落の部分査読）。資料→査読→主張の追跡の欠落で、内容の誤りは指摘されていない | (1) 記録：2026-12-06 に原本 https://www.shinryo.com/news/20261111.html を設備層で再取得し（HTTP 200）、本文全文を読んで査読記録 R-SHINRYO-EF3-001（coverage full、範囲・所在を節単位で記載、図1〜3は画像のため数値未読と明記）を追加した。3件の主張の記述は原文と一致した。施主名、所在地、工期、規模、認証、制御方式、防食システム、施工体制が一致した。資本関係、持株会社であるか、所有・賃貸関係、移転元・方式・時期、LCA・WLC値は原文に記載がないことも確認した。(2) 出典・証拠ID・独立監査：総合層の登録資料を設備層で査読した旨、範囲、結果、推論部分は引き続き未確認であることを追記した。独立監査の段落に、最終監査の指摘と本修正を追記した。(3) 事業価値・都市/施設との接続（関係）：「新菱とグループ会社が設備を担った」に共同企業体・電気設備の主体を明記し、グループ会社であることの根拠 C-SHINRYO-E-019 を付した。issue外の軽微な補強である。 | R-SHINRYO-EF3-001、S-SHINRYO-G-027、R-SHINRYO-G-027、C-SHINRYO-ER-013、C-SHINRYO-ER-014、C-SHINRYO-EF-003、C-SHINRYO-E-019 | fixed |

その他
- 状態行を「W7修正版（最終監査の指摘対応・再検証待ち）」に改めた。自動出典表（AUTO-SOURCES）ブロックを削除した（統括が再生成する）。
- 既存の主張記録（C-SHINRYO-ER-013 等）は正本にあり、本タスクでは変更していない。主張の rationale「本タスクで原文を再読」には、今回の査読記録 R-SHINRYO-EF3-001 が対応する記録として加わった。
- 未解消の限界（変更なし）：新菱ホールディングスの資本関係、持株会社であるか、不動産の移転の相手方・方式は確認できていない。METI資料 S-SHINRYO-E-024 は not_retrieved（meti.go.jp は取得禁止ホスト）で、登記と株主構成も未取得のためである。
