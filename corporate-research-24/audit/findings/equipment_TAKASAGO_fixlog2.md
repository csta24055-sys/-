# 修正記録（後継版確認）｜TAKASAGO｜equipment

修正担当：TAKASAGO-equipment-W7FIX2（opus/high）・2026-12-06。対象：reports/equipment/20_TAKASAGO.md。根拠：独立の後継版確認（audit/findings/equipment_TAKASAGO_successor.md、XFER-equipment-W7S2）。新しい資料の取得、仮説の再検証、V記録の作成は行っていない。台帳（evidence/hypotheses.jsonl、evidence/validations.jsonl、shared/counterexamples.jsonl）と照合して記述を改めた。

| issue id | severity | what was wrong | what was changed (section) | evidence IDs | status |
|---|---|---|---|---|---|
| AUD-EQU-TAKASAGO-S-01 | major | 「WLC・LCA・LCC」の検証の状況がH-HVC-E-03を「2026年11月時点で反証条件は成立していない」とし、系譜表もinconclusiveとしていた。反証条件は「3社のいずれか」で、新菱のイノベーションハブ本館のWLC段階別公表により期限前に成立し（contradicts）、H-SHINRYO-ER-02に置換されている。シナリオEの引き金（自社施工建物のLCA公表）も後継版の反証条件に合わない | 「WLC・LCA・LCC」検証の状況：旧版は新菱の公表で反証、H-SHINRYO-ER-02（registered・未確立、V-VAL-E-055 inconclusive、判定期日2028-06-30、2026-12以降の新データでのみ検定）に改訂と明記。高砂の観察（V-TAKASAGO-ER-007）は高砂の資料に限る範囲で維持し、後継版登録以前のデータなので支持に数えないこと、自社保有施設の表彰・ニュース経路の公表は後継版の反証にならないことを追記。「仮説・検証・反例」：系譜表のH-HVC-E-03行を反証済に改め、H-SHINRYO-ER-02行を追加。反例の一覧にK-SHINRYO-ER-001（V-SHINRYO-ER-004・V-ALL-E-004：contradicts、高砂分の経路点検は未実施＝未確認）を追加。「条件付き将来像」シナリオE：引き金を後継版の反証条件（顧客の施工物件の段階別結果の公表、または統合報告書での建物WLCの定常KPI化）に読み替え、帰結をH-SHINRYO-ER-02の棄却とし、自社施設の表彰経路の公表は引き金に当たらないと明記。「結論」気候・WLCに旧版反証・後継版未確立の1項を追加。「出典・証拠ID・独立監査」に判定待ちのH-SHINRYO-ER-02と本対応の記録を追加 | H-HVC-E-03、H-SHINRYO-ER-02、V-SHINRYO-ER-004、V-ALL-E-004、K-SHINRYO-ER-001、C-SHINRYO-ER-010、V-VAL-E-055、V-SANKI-EF-001、V-TAKASAGO-ER-007 | fixed |

## 対応しなかった事項（指摘外）
- 後継版確認で「限定」とされた H-HVC-E-01→H-SANKI-ER-01、H-XE-02→H-ALL-E-02、H-XE-05→H-ALL-EF-05 の読み替え（系譜表・シナリオB・シナリオD）は issues.csv の指摘になっておらず、統括が再生成する後継版確認ブロックで注記されるため、本修正では本文を変えていない。
- 高砂が表彰・認証資料の経路で自社施設（研究・実証施設）のWLCを開示しているかの点検（K-SHINRYO-ER-001が求めるもの）は行っていない。本文では未確認と記した。
