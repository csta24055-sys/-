# 設備層 報告書依存表（仮説ID・版）

作成：XFER-equipment-CROSS-W4・2026-12-06。各社の設備層報告書（W5）が依存する仮説をIDと版で示す。版は本タスク時点の正本 evidence/hypotheses.jsonl のもの。H-XE-01〜05（版1）は本タスクが登録した層横断仮説で、マージ後に正本へ入る。

記号：
- 「検証」列は本タスクの V-XE 記録と判定。「—」は本タスクで検証していない（W5で発見元が検証）。
- 「反例」列は本タスクの K-XE 記録（open、還元先は returns.md）。
- rejected・untestable の仮説は、報告書が否定・未検定として言及する場合に限り依存とみなす。

## 1. 変更時に陳腐化する範囲（共通）

- H-XE-01（知識所在）が改版された場合：全24社の「研究・知識の所在」節。特に H-PWR-E-12、H-RED-E-09、H-TRG-E-09 に依拠する記述。
- H-XE-02（採算の分担）が改版された場合：総合建設5社・空調設備3社・電気通信工事2社の採算節。H-HVC-E-01、H-EIC-E-11、H-GCN-E-09 との関係記述。
- H-XE-03（会計回路）が改版された場合：全社の排出（Scope1+2・Scope3）節。H-EIC-E-07、H-TRG-E-10、H-TRS-E-008、H-GCN-E-01、H-HVC-E-05 の解釈。
- H-XE-04（アンカー二重構造）が改版された場合：TEPCO・KEPCO・CHUBU・KANDENKO・EXEO の顧客構造節（H-PWR-E-11、H-EIC-E-08、H-EIC-E-09）。
- H-XE-05（運用価値の帰属）が改版された場合：KAJIMA・KEPCO・MEC・MJD・TAKASAGO・SANKI・KANDENKO・EXEO・SOJITZ・ITOCHU の事業モデル節（H-EIC-E-10、H-TRG-E-09）。
- 発見元仮説が K-XE を受けて改版された場合（version 2→3 または 1→2）：その仮説に依存する報告書の記述と、本タスクの対応する V-XE・X-XE（version 不一致で陳腐化扱い）。

## 2. 企業別依存表

### TEPCO

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-PWR-E-01 | 2 | registered | — |  |
| H-PWR-E-04 | 2 | registered | — |  |
| H-PWR-E-05 | 2 | registered | V-XE-004(mixed) | K-XE-003 |
| H-PWR-E-07 | 1 | registered | V-XE-005(inconclusive) |  |
| H-PWR-E-08 | 2 | registered | V-XE-003(contradicts) | K-XE-001 |
| H-PWR-E-09 | 2 | registered | — |  |
| H-PWR-E-11 | 1 | registered | V-XE-001(supports) |  |
| H-PWR-E-12 | 1 | registered | V-XE-002(mixed) | K-XE-002 |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |
| H-XE-04 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-PWR-E-01、H-PWR-E-04、H-PWR-E-09

### KEPCO

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-PWR-E-02 | 2 | registered | — |  |
| H-PWR-E-05 | 2 | registered | V-XE-004(mixed) | K-XE-003 |
| H-PWR-E-06 | 2 | untestable | — |  |
| H-PWR-E-07 | 1 | registered | V-XE-005(inconclusive) |  |
| H-PWR-E-08 | 2 | registered | V-XE-003(contradicts) | K-XE-001 |
| H-PWR-E-09 | 2 | registered | — |  |
| H-PWR-E-11 | 1 | registered | V-XE-001(supports) |  |
| H-PWR-E-12 | 1 | registered | V-XE-002(mixed) | K-XE-002 |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |
| H-XE-04 | 1 | registered（本タスク） | 未検証 | |
| H-XE-05 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-PWR-E-02、H-PWR-E-09

### CHUBU

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-PWR-E-03 | 2 | registered | — |  |
| H-PWR-E-05 | 2 | registered | V-XE-004(mixed) | K-XE-003 |
| H-PWR-E-07 | 1 | registered | V-XE-005(inconclusive) |  |
| H-PWR-E-08 | 2 | registered | V-XE-003(contradicts) | K-XE-001 |
| H-PWR-E-09 | 2 | registered | — |  |
| H-PWR-E-11 | 1 | registered | V-XE-001(supports) |  |
| H-PWR-E-12 | 1 | registered | V-XE-002(mixed) | K-XE-002 |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |
| H-XE-04 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-PWR-E-03、H-PWR-E-09

### JPOWER

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-PWR-E-07 | 1 | registered | V-XE-005(inconclusive) |  |
| H-PWR-E-09 | 2 | registered | — |  |
| H-PWR-E-10 | 2 | registered | — |  |
| H-PWR-E-12 | 1 | registered | V-XE-002(mixed) | K-XE-002 |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-PWR-E-09、H-PWR-E-10

### SOJITZ

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-TRG-E-01 | 2 | registered | — |  |
| H-TRG-E-05 | 2 | registered | — |  |
| H-TRG-E-09 | 1 | registered | V-XE-018(supports) |  |
| H-TRG-E-10 | 1 | registered | V-XE-019(mixed) | K-XE-010 |
| H-TRG-E-11 | 1 | registered | V-XE-020(supports) |  |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |
| H-XE-05 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-TRG-E-01、H-TRG-E-05

### MARUBENI

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-TRG-E-02 | 2 | registered | — |  |
| H-TRG-E-06 | 2 | registered | — |  |
| H-TRG-E-09 | 1 | registered | V-XE-018(supports) |  |
| H-TRG-E-10 | 1 | registered | V-XE-019(mixed) | K-XE-010 |
| H-TRG-E-11 | 1 | registered | V-XE-020(supports) |  |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-TRG-E-02、H-TRG-E-06

### TOYOTA_TSUSHO

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-TRG-E-07 | 2 | registered | — |  |
| H-TRG-E-09 | 1 | registered | V-XE-018(supports) |  |
| H-TRG-E-10 | 1 | registered | V-XE-019(mixed) | K-XE-010 |
| H-TRG-E-11 | 1 | registered | V-XE-020(supports) |  |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-TRG-E-07

### SUMITOMO_CORP

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-TRG-E-08 | 2 | registered | — |  |
| H-TRG-E-09 | 1 | registered | V-XE-018(supports) |  |
| H-TRG-E-10 | 1 | registered | V-XE-019(mixed) | K-XE-010 |
| H-TRG-E-11 | 1 | registered | V-XE-020(supports) |  |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-TRG-E-08

### ITOCHU

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-TRG-E-03 | 2 | registered | — |  |
| H-TRG-E-04 | 2 | rejected | — |  |
| H-TRG-E-09 | 1 | registered | V-XE-018(supports) |  |
| H-TRG-E-10 | 1 | registered | V-XE-019(mixed) | K-XE-010 |
| H-TRG-E-11 | 1 | registered | V-XE-020(supports) |  |
| H-TRG-E-12 | 1 | registered | — |  |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |
| H-XE-05 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-TRG-E-03、H-TRG-E-12

### KANEMATSU

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-TRS-E-001 | 2 | registered | — |  |
| H-TRS-E-002 | 2 | registered | — |  |
| H-TRS-E-003 | 2 | registered | — |  |
| H-TRS-E-004 | 2 | rejected | — |  |
| H-TRS-E-008 | 1 | registered | V-XE-015(mixed) | K-XE-009 |
| H-TRS-E-009 | 1 | registered | V-XE-016(contradicts) | K-XE-008 |
| H-TRS-E-010 | 1 | registered | V-XE-017(mixed) |  |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-TRS-E-001、H-TRS-E-002、H-TRS-E-003

### MISI

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-TRS-E-005 | 2 | registered | — |  |
| H-TRS-E-006 | 2 | registered | — |  |
| H-TRS-E-007 | 2 | registered | — |  |
| H-TRS-E-008 | 1 | registered | V-XE-015(mixed) | K-XE-009 |
| H-TRS-E-009 | 1 | registered | V-XE-016(contradicts) | K-XE-008 |
| H-TRS-E-010 | 1 | registered | V-XE-017(mixed) |  |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-TRS-E-005、H-TRS-E-006、H-TRS-E-007

### TOBU_REAL_ESTATE

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-RED-E-06 | 2 | registered | — |  |
| H-RED-E-07 | 2 | registered | — |  |
| H-RED-E-08 | 2 | registered | — |  |
| H-RED-E-09 | 1 | registered | V-XE-021(mixed) | K-XE-004 |
| H-RED-E-10 | 1 | registered | — |  |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-RED-E-06、H-RED-E-07、H-RED-E-08、H-RED-E-10

### MEC

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-RED-E-01 | 2 | registered | — |  |
| H-RED-E-02 | 2 | registered | — |  |
| H-RED-E-07 | 2 | registered | — |  |
| H-RED-E-09 | 1 | registered | V-XE-021(mixed) | K-XE-004 |
| H-RED-E-10 | 1 | registered | — |  |
| H-RED-E-11 | 1 | registered | — |  |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |
| H-XE-05 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-RED-E-01、H-RED-E-02、H-RED-E-07、H-RED-E-10、H-RED-E-11

### MJD

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-RED-E-03 | 2 | registered | — |  |
| H-RED-E-04 | 2 | registered | — |  |
| H-RED-E-05 | 2 | rejected | — |  |
| H-RED-E-09 | 1 | registered | V-XE-021(mixed) | K-XE-004 |
| H-RED-E-11 | 1 | registered | — |  |
| H-RED-E-12 | 1 | registered | — |  |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |
| H-XE-05 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-RED-E-03、H-RED-E-04、H-RED-E-11、H-RED-E-12

### SHIMIZU

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-GCN-E-01 | 1 | registered | V-XE-012(mixed) |  |
| H-GCN-E-05 | 2 | registered | V-XE-014(supports) |  |
| H-GCN-E-07 | 1 | registered | V-XE-010(mixed) |  |
| H-GCN-E-09 | 2 | registered | V-XE-009(supports) |  |
| H-GCN-E-10 | 2 | registered | V-XE-025(supports) |  |
| H-GCN-E-11 | 2 | registered | — |  |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-02 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-GCN-E-11

### KAJIMA

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-GCN-E-01 | 1 | registered | V-XE-012(mixed) |  |
| H-GCN-E-03 | 2 | registered | — |  |
| H-GCN-E-05 | 2 | registered | V-XE-014(supports) |  |
| H-GCN-E-07 | 1 | registered | V-XE-010(mixed) |  |
| H-GCN-E-09 | 2 | registered | V-XE-009(supports) |  |
| H-GCN-E-10 | 2 | registered | V-XE-025(supports) |  |
| H-GCN-E-12 | 2 | registered | — |  |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-02 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |
| H-XE-05 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-GCN-E-03、H-GCN-E-12

### TAISEI

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-GCN-E-01 | 1 | registered | V-XE-012(mixed) |  |
| H-GCN-E-05 | 2 | registered | V-XE-014(supports) |  |
| H-GCN-E-07 | 1 | registered | V-XE-010(mixed) |  |
| H-GCN-E-09 | 2 | registered | V-XE-009(supports) |  |
| H-GCN-E-10 | 2 | registered | V-XE-025(supports) |  |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-02 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：なし（登録済みの所属仮説はすべて本タスクで検証した）

### OBAYASHI

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-GCN-E-01 | 1 | registered | V-XE-012(mixed) |  |
| H-GCN-E-02 | 2 | registered | — |  |
| H-GCN-E-05 | 2 | registered | V-XE-014(supports) |  |
| H-GCN-E-07 | 1 | registered | V-XE-010(mixed) |  |
| H-GCN-E-08 | 2 | registered | — |  |
| H-GCN-E-09 | 2 | registered | V-XE-009(supports) |  |
| H-GCN-E-10 | 2 | registered | V-XE-025(supports) |  |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-02 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-GCN-E-02、H-GCN-E-08

### TAKENAKA

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-GCN-E-01 | 1 | registered | V-XE-012(mixed) |  |
| H-GCN-E-04 | 2 | registered | — |  |
| H-GCN-E-05 | 2 | registered | V-XE-014(supports) |  |
| H-GCN-E-06 | 2 | rejected | — |  |
| H-GCN-E-07 | 1 | registered | V-XE-010(mixed) |  |
| H-GCN-E-09 | 2 | registered | V-XE-009(supports) |  |
| H-GCN-E-10 | 2 | registered | V-XE-025(supports) |  |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-02 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-GCN-E-04

### TAKASAGO

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-HVC-E-01 | 2 | registered | V-XE-007(supports); V-XE-008(contradicts) | K-XE-007 |
| H-HVC-E-02 | 2 | registered | — |  |
| H-HVC-E-03 | 2 | registered | — |  |
| H-HVC-E-04 | 2 | registered | — |  |
| H-HVC-E-05 | 2 | registered | V-XE-013(mixed) |  |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-02 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |
| H-XE-05 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-HVC-E-02、H-HVC-E-03、H-HVC-E-04

### SHINRYO

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-HVC-E-01 | 2 | registered | V-XE-007(supports); V-XE-008(contradicts) | K-XE-007 |
| H-HVC-E-03 | 2 | registered | — |  |
| H-HVC-E-05 | 2 | registered | V-XE-013(mixed) |  |
| H-HVC-E-06 | 2 | rejected | — |  |
| H-HVC-E-07 | 2 | untestable | — |  |
| H-HVC-E-08 | 2 | untestable | — |  |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-02 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-HVC-E-03

### SANKI

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-HVC-E-01 | 2 | registered | V-XE-007(supports); V-XE-008(contradicts) | K-XE-007 |
| H-HVC-E-03 | 2 | registered | — |  |
| H-HVC-E-04 | 2 | registered | — |  |
| H-HVC-E-05 | 2 | registered | V-XE-013(mixed) |  |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-02 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |
| H-XE-05 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-HVC-E-03、H-HVC-E-04

### KANDENKO

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-EIC-E-01 | 2 | registered | — |  |
| H-EIC-E-02 | 2 | registered | — |  |
| H-EIC-E-03 | 2 | registered | — |  |
| H-EIC-E-07 | 1 | registered | V-XE-011(mixed) |  |
| H-EIC-E-08 | 1 | registered | V-XE-023(mixed) |  |
| H-EIC-E-09 | 1 | registered | V-XE-022(contradicts) | K-XE-005 |
| H-EIC-E-10 | 1 | registered | V-XE-024(supports) |  |
| H-EIC-E-11 | 1 | registered | V-XE-006(contradicts) | K-XE-006 |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-02 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |
| H-XE-04 | 1 | registered（本タスク） | 未検証 | |
| H-XE-05 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-EIC-E-01、H-EIC-E-02、H-EIC-E-03

### EXEO

| 仮説 | 版 | 状態 | 検証 | 反例 |
|---|---|---|---|---|
| H-EIC-E-04 | 2 | rejected | — |  |
| H-EIC-E-05 | 2 | registered | — |  |
| H-EIC-E-06 | 2 | registered | — |  |
| H-EIC-E-07 | 1 | registered | V-XE-011(mixed) |  |
| H-EIC-E-08 | 1 | registered | V-XE-023(mixed) |  |
| H-EIC-E-09 | 1 | registered | V-XE-022(contradicts) | K-XE-005 |
| H-EIC-E-10 | 1 | registered | V-XE-024(supports) |  |
| H-EIC-E-11 | 1 | registered | V-XE-006(contradicts) | K-XE-006 |
| H-XE-01 | 1 | registered（本タスク） | 未検証 | |
| H-XE-02 | 1 | registered（本タスク） | 未検証 | |
| H-XE-03 | 1 | registered（本タスク） | 未検証 | |
| H-XE-04 | 1 | registered（本タスク） | 未検証 | |
| H-XE-05 | 1 | registered（本タスク） | 未検証 | |

本タスクで検証していない登録仮説：H-EIC-E-05、H-EIC-E-06

