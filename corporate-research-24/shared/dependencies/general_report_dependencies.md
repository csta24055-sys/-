# 総合｜報告書の依存関係（XFER-general-CROSS-W4 時点）

作成：XFER-general-CROSS-W4（opus/high）、2026-12-06。対象は第一層（総合）の24社の個別報告書 `reports/general/NN_<company>.md`（W5）と統合報告書 `reports/general/25_ALL.md`。依存先は evidence/hypotheses.jsonl の登録済み仮説（XFER-general-* が作成した status registered の67件）と、本タスクの新規仮説 H-XG-01〜05。版は hypotheses.jsonl の `version`。

## 1. 会社別の依存表と、本タスクで検証しなかった仮説

「未検証」の列は、本タスクで独立検証できなかった登録済み仮説（主に単一企業の改訂版）。W5の各社報告書担当が、自社の validation で検証する（自己改訂を検証しない規則に従い、作成タスクと別のタスクで）。

| 会社 | 依存する登録済み仮説（版） | 本タスクで検証済み（検証ID） | 本タスクで未検証（W5で検証） | 本タスクの新規仮説（v1、未検証） | 還元された反例 |
|---|---|---|---|---|---|
| TEPCO | H-PWR-G-01(v2), H-PWR-G-02(v2), H-PWR-G-03(v2), H-PWR-G-04(v2), H-PWR-G-05(v2), H-PWR-G-06(v1), H-PWR-G-07(v2), H-PWR-G-10(v2) | H-PWR-G-02(V-XG-014); H-PWR-G-04(V-XG-016); H-PWR-G-10(V-XG-003) | H-PWR-G-01, H-PWR-G-03, H-PWR-G-05, H-PWR-G-06, H-PWR-G-07 | H-XG-02, H-XG-04 | K-XG-011 |
| KEPCO | H-PWR-G-02(v2), H-PWR-G-03(v2), H-PWR-G-04(v2), H-PWR-G-05(v2), H-PWR-G-07(v2), H-PWR-G-10(v2) | H-PWR-G-02(V-XG-014); H-PWR-G-04(V-XG-016); H-PWR-G-10(V-XG-003) | H-PWR-G-03, H-PWR-G-05, H-PWR-G-07 | H-XG-02, H-XG-04, H-XG-05 | K-XG-011 |
| CHUBU | H-PWR-G-02(v2), H-PWR-G-03(v2), H-PWR-G-04(v2), H-PWR-G-05(v2), H-PWR-G-06(v1), H-PWR-G-07(v2), H-PWR-G-10(v2) | H-PWR-G-02(V-XG-014); H-PWR-G-04(V-XG-016); H-PWR-G-10(V-XG-003) | H-PWR-G-03, H-PWR-G-05, H-PWR-G-06, H-PWR-G-07 | H-XG-02, H-XG-04, H-XG-05 | K-XG-011 |
| JPOWER | H-PWR-G-07(v2), H-PWR-G-08(v1), H-PWR-G-09(v2), H-PWR-G-10(v2) | H-PWR-G-09(V-XG-021); H-PWR-G-10(V-XG-003) | H-PWR-G-07, H-PWR-G-08 | H-XG-02, H-XG-04 | — |
| SOJITZ | H-TRG-G-01(v2), H-TRG-G-02(v2), H-TRG-G-03(v2), H-TRG-G-04(v2), H-TRG-G-05(v2), H-TRG-G-10(v1), H-TRG-G-11(v2) | H-TRG-G-03(V-XG-012); H-TRG-G-04(V-XG-011); H-TRG-G-05(V-XG-013); H-TRG-G-10(V-XG-001/V-XG-002); H-TRG-G-11(V-XG-022) | H-TRG-G-01, H-TRG-G-02 | H-XG-02, H-XG-04 | K-XG-003, K-XG-004, K-XG-005 |
| MARUBENI | H-TRG-G-03(v2), H-TRG-G-04(v2), H-TRG-G-05(v2), H-TRG-G-10(v1), H-TRG-G-11(v2) | H-TRG-G-03(V-XG-012); H-TRG-G-04(V-XG-011); H-TRG-G-05(V-XG-013); H-TRG-G-10(V-XG-001/V-XG-002); H-TRG-G-11(V-XG-022) | — | H-XG-02, H-XG-04 | K-XG-003, K-XG-004, K-XG-005 |
| KANEMATSU | H-TRS-G-01(v2), H-TRS-G-02(v2), H-TRS-G-03(v2), H-TRS-G-07(v1), H-TRS-G-08(v1) | H-TRS-G-07(V-XG-024); H-TRS-G-08(V-XG-025) | H-TRS-G-01, H-TRS-G-02, H-TRS-G-03 | H-XG-03 | — |
| TOYOTA_TSUSHO | H-TRG-G-03(v2), H-TRG-G-04(v2), H-TRG-G-05(v2), H-TRG-G-08(v2), H-TRG-G-10(v1), H-TRG-G-11(v2) | H-TRG-G-03(V-XG-012); H-TRG-G-04(V-XG-011); H-TRG-G-05(V-XG-013); H-TRG-G-10(V-XG-001/V-XG-002); H-TRG-G-11(V-XG-022) | H-TRG-G-08 | H-XG-02, H-XG-04 | K-XG-003, K-XG-004, K-XG-005 |
| SUMITOMO_CORP | H-TRG-G-03(v2), H-TRG-G-04(v2), H-TRG-G-05(v2), H-TRG-G-10(v1), H-TRG-G-12(v2) | H-TRG-G-03(V-XG-012); H-TRG-G-04(V-XG-011); H-TRG-G-05(V-XG-013); H-TRG-G-10(V-XG-001/V-XG-002) | H-TRG-G-12 | H-XG-02, H-XG-04 | K-XG-003, K-XG-004, K-XG-005 |
| ITOCHU | H-TRG-G-03(v2), H-TRG-G-04(v2), H-TRG-G-05(v2), H-TRG-G-06(v2), H-TRG-G-07(v2), H-TRG-G-10(v1) | H-TRG-G-03(V-XG-012); H-TRG-G-04(V-XG-011); H-TRG-G-05(V-XG-013); H-TRG-G-10(V-XG-001/V-XG-002) | H-TRG-G-06, H-TRG-G-07 | H-XG-02, H-XG-04 | K-XG-003, K-XG-004, K-XG-005 |
| MISI | H-TRS-G-04(v2), H-TRS-G-06(v2), H-TRS-G-07(v1), H-TRS-G-08(v1) | H-TRS-G-07(V-XG-024); H-TRS-G-08(V-XG-025) | H-TRS-G-04, H-TRS-G-06 | — | — |
| TOBU_REAL_ESTATE | H-RED-G-006(v2), H-RED-G-007(v2), H-RED-G-009(v1), H-RED-G-010(v1), H-RED-G-011(v1) | H-RED-G-010(V-XG-004); H-RED-G-011(V-XG-020) | H-RED-G-006, H-RED-G-007, H-RED-G-009 | — | K-XG-008, K-XG-009 |
| MEC | H-RED-G-001(v2), H-RED-G-002(v2), H-RED-G-004(v2), H-RED-G-010(v1), H-RED-G-011(v1) | H-RED-G-010(V-XG-004); H-RED-G-011(V-XG-020) | H-RED-G-001, H-RED-G-002, H-RED-G-004 | H-XG-02 | K-XG-008, K-XG-009 |
| MJD | H-RED-G-003(v2), H-RED-G-004(v2), H-RED-G-005(v1), H-RED-G-007(v2), H-RED-G-010(v1) | H-RED-G-010(V-XG-004) | H-RED-G-003, H-RED-G-004, H-RED-G-005, H-RED-G-007 | — | K-XG-008 |
| SHIMIZU | H-GCN-G-001(v2), H-GCN-G-002(v2), H-GCN-G-004(v2), H-GCN-G-006(v2), H-GCN-G-007(v2), H-GCN-G-009(v1), H-GCN-G-011(v2), H-GCN-G-012(v2), H-GCN-G-016(v1) | H-GCN-G-004(V-XG-006); H-GCN-G-006(V-XG-015); H-GCN-G-007(V-XG-019); H-GCN-G-009(V-XG-005); H-GCN-G-011(V-XG-008) | H-GCN-G-001, H-GCN-G-002, H-GCN-G-012, H-GCN-G-016 | H-XG-01, H-XG-02, H-XG-03, H-XG-05 | K-XG-001, K-XG-007 |
| KAJIMA | H-GCN-G-004(v2), H-GCN-G-005(v2), H-GCN-G-006(v2), H-GCN-G-007(v2), H-GCN-G-009(v1), H-GCN-G-011(v2), H-GCN-G-012(v2), H-GCN-G-016(v1) | H-GCN-G-004(V-XG-006); H-GCN-G-006(V-XG-015); H-GCN-G-007(V-XG-019); H-GCN-G-009(V-XG-005); H-GCN-G-011(V-XG-008) | H-GCN-G-005, H-GCN-G-012, H-GCN-G-016 | H-XG-01, H-XG-02, H-XG-05 | K-XG-001, K-XG-007 |
| TAISEI | H-GCN-G-004(v2), H-GCN-G-006(v2), H-GCN-G-007(v2), H-GCN-G-009(v1), H-GCN-G-011(v2), H-GCN-G-012(v2), H-GCN-G-016(v1) | H-GCN-G-004(V-XG-006); H-GCN-G-006(V-XG-015); H-GCN-G-007(V-XG-019); H-GCN-G-009(V-XG-005); H-GCN-G-011(V-XG-008) | H-GCN-G-012, H-GCN-G-016 | H-XG-01, H-XG-02, H-XG-05 | K-XG-001, K-XG-007 |
| OBAYASHI | H-GCN-G-004(v2), H-GCN-G-006(v2), H-GCN-G-007(v2), H-GCN-G-009(v1), H-GCN-G-011(v2), H-GCN-G-012(v2), H-GCN-G-016(v1) | H-GCN-G-004(V-XG-006); H-GCN-G-006(V-XG-015); H-GCN-G-007(V-XG-019); H-GCN-G-009(V-XG-005); H-GCN-G-011(V-XG-008) | H-GCN-G-012, H-GCN-G-016 | H-XG-01, H-XG-02, H-XG-03, H-XG-05 | K-XG-001, K-XG-007 |
| TAKENAKA | H-GCN-G-004(v2), H-GCN-G-007(v2), H-GCN-G-009(v1), H-GCN-G-011(v2), H-GCN-G-012(v2), H-GCN-G-014(v2), H-GCN-G-015(v2), H-GCN-G-016(v1) | H-GCN-G-004(V-XG-006); H-GCN-G-007(V-XG-019); H-GCN-G-009(V-XG-005); H-GCN-G-011(V-XG-008) | H-GCN-G-012, H-GCN-G-014, H-GCN-G-015, H-GCN-G-016 | H-XG-01, H-XG-02 | K-XG-001 |
| TAKASAGO | H-HVC-G-001(v2), H-HVC-G-002(v2), H-HVC-G-008(v1), H-HVC-G-009(v1) | H-HVC-G-002(V-XG-009); H-HVC-G-008(V-XG-007); H-HVC-G-009(V-XG-010) | H-HVC-G-001 | H-XG-01, H-XG-02, H-XG-03 | K-XG-002, K-XG-006, K-XG-010 |
| SHINRYO | H-HVC-G-002(v2), H-HVC-G-003(v2), H-HVC-G-005(v2), H-HVC-G-008(v1) | H-HVC-G-002(V-XG-009); H-HVC-G-008(V-XG-007) | H-HVC-G-003, H-HVC-G-005 | H-XG-01 | K-XG-002, K-XG-010 |
| SANKI | H-HVC-G-002(v2), H-HVC-G-006(v2), H-HVC-G-007(v2), H-HVC-G-008(v1), H-HVC-G-009(v1) | H-HVC-G-002(V-XG-009); H-HVC-G-008(V-XG-007); H-HVC-G-009(V-XG-010) | H-HVC-G-006, H-HVC-G-007 | H-XG-01, H-XG-02, H-XG-03 | K-XG-002, K-XG-006, K-XG-010 |
| KANDENKO | H-EIC-G-002(v2), H-EIC-G-003(v2), H-EIC-G-004(v2), H-EIC-G-009(v1), H-EIC-G-010(v1) | H-EIC-G-003(V-XG-023); H-EIC-G-009(V-XG-018); H-EIC-G-010(V-XG-017) | H-EIC-G-002, H-EIC-G-004 | H-XG-01, H-XG-02 | — |
| EXEO | H-EIC-G-005(v2), H-EIC-G-006(v2), H-EIC-G-007(v2), H-EIC-G-008(v2), H-EIC-G-009(v1), H-EIC-G-010(v1) | H-EIC-G-009(V-XG-018); H-EIC-G-010(V-XG-017) | H-EIC-G-005, H-EIC-G-006, H-EIC-G-007, H-EIC-G-008 | H-XG-01, H-XG-02 | — |

## 2. 転用記録が影響する報告書

| 転用 | 仮説 | 元→先 | 状態 | 影響する報告書 |
|---|---|---|---|---|
| X-XG-001 | H-TRG-G-10 | TRG→GCN | refuted | general-SHIMIZU, general-KAJIMA, general-TAISEI, general-OBAYASHI, general-TAKENAKA, general-SOJITZ, general-MARUBENI, general-TOYOTA_TSUSHO, general-SUMITOMO_CORP, general-ITOCHU |
| X-XG-002 | H-TRG-G-10 | TRG→HVC | refuted | general-TAKASAGO, general-SANKI, general-SOJITZ, general-MARUBENI, general-TOYOTA_TSUSHO, general-SUMITOMO_CORP, general-ITOCHU |
| X-XG-003 | H-TRG-G-10 | TRG→EIC | partially_supported | general-EXEO, general-KANDENKO, general-SOJITZ, general-MARUBENI, general-TOYOTA_TSUSHO, general-SUMITOMO_CORP, general-ITOCHU |
| X-XG-004 | H-TRG-G-10 | TRG→RED | refuted | general-MEC, general-SOJITZ, general-MARUBENI, general-TOYOTA_TSUSHO, general-SUMITOMO_CORP, general-ITOCHU |
| X-XG-005 | H-TRG-G-10 | TRG→TRS | refuted | general-MISI, general-KANEMATSU, general-SOJITZ, general-MARUBENI, general-TOYOTA_TSUSHO, general-SUMITOMO_CORP, general-ITOCHU |
| X-XG-006 | H-PWR-G-10 | PWR→RED | supported | general-MEC, general-MJD, general-TEPCO, general-KEPCO, general-CHUBU, general-JPOWER |
| X-XG-007 | H-PWR-G-10 | PWR→EIC | supported | general-EXEO, general-TEPCO, general-KEPCO, general-CHUBU, general-JPOWER |
| X-XG-008 | H-PWR-G-10 | PWR→HVC | supported | general-TAKASAGO, general-TEPCO, general-KEPCO, general-CHUBU, general-JPOWER |
| X-XG-009 | H-RED-G-010 | RED→GCN | refuted | general-SHIMIZU, general-KAJIMA, general-TAISEI, general-OBAYASHI, general-TAKENAKA, general-MEC, general-MJD, general-TOBU_REAL_ESTATE |
| X-XG-010 | H-RED-G-010 | RED→HVC | refuted | general-TAKASAGO, general-SANKI, general-MEC, general-MJD, general-TOBU_REAL_ESTATE |
| X-XG-011 | H-RED-G-010 | RED→EIC | partially_supported | general-KANDENKO, general-EXEO, general-MEC, general-MJD, general-TOBU_REAL_ESTATE |
| X-XG-012 | H-RED-G-010 | RED→TRG | partially_supported | general-SOJITZ, general-MARUBENI, general-TOYOTA_TSUSHO, general-SUMITOMO_CORP, general-ITOCHU, general-MEC, general-MJD, general-TOBU_REAL_ESTATE |
| X-XG-013 | H-GCN-G-009 | GCN→HVC | refuted | general-TAKASAGO, general-SANKI, general-SHIMIZU, general-KAJIMA, general-TAISEI, general-OBAYASHI, general-TAKENAKA |
| X-XG-014 | H-GCN-G-009 | GCN→EIC | refuted | general-KANDENKO, general-EXEO, general-SHIMIZU, general-KAJIMA, general-TAISEI, general-OBAYASHI, general-TAKENAKA |
| X-XG-015 | H-GCN-G-004 | GCN→HVC | partially_supported | general-TAKASAGO, general-SANKI, general-SHINRYO, general-SHIMIZU, general-KAJIMA, general-TAISEI, general-OBAYASHI, general-TAKENAKA |
| X-XG-016 | H-GCN-G-004 | GCN→EIC | partially_supported | general-KANDENKO, general-EXEO, general-SHIMIZU, general-KAJIMA, general-TAISEI, general-OBAYASHI, general-TAKENAKA |
| X-XG-017 | H-HVC-G-008 | HVC→EIC | partially_supported | general-KANDENKO, general-EXEO, general-TAKASAGO, general-SANKI, general-SHINRYO |
| X-XG-018 | H-HVC-G-008 | HVC→GCN | refuted | general-SHIMIZU, general-KAJIMA, general-TAISEI, general-OBAYASHI, general-TAKENAKA, general-TAKASAGO, general-SANKI, general-SHINRYO |
| X-XG-019 | H-GCN-G-011 | GCN→HVC | supported | general-TAKASAGO, general-SANKI, general-SHIMIZU, general-KAJIMA, general-TAISEI, general-OBAYASHI, general-TAKENAKA |
| X-XG-020 | H-HVC-G-002 | HVC→EIC | partially_supported | general-KANDENKO, general-EXEO, general-TAKASAGO, general-SANKI, general-SHINRYO |
| X-XG-021 | H-HVC-G-002 | HVC→GCN | partially_supported | general-TAISEI, general-TAKASAGO, general-SANKI, general-SHINRYO |
| X-XG-022 | H-HVC-G-009 | HVC→GCN | refuted | general-SHIMIZU, general-OBAYASHI, general-TAKASAGO, general-SANKI |
| X-XG-023 | H-HVC-G-009 | HVC→TRS | partially_supported | general-KANEMATSU, general-TAKASAGO, general-SANKI |
| X-XG-024 | H-TRG-G-04 | TRG→PWR | partially_supported | general-TEPCO, general-CHUBU, general-SOJITZ, general-MARUBENI, general-TOYOTA_TSUSHO, general-SUMITOMO_CORP, general-ITOCHU |
| X-XG-025 | H-TRG-G-03 | TRG→PWR | refuted | general-TEPCO, general-KEPCO, general-CHUBU, general-SOJITZ, general-MARUBENI, general-TOYOTA_TSUSHO, general-SUMITOMO_CORP, general-ITOCHU |
| X-XG-026 | H-TRG-G-05 | TRG→PWR | partially_supported | general-TEPCO, general-KEPCO, general-CHUBU, general-SOJITZ, general-MARUBENI, general-TOYOTA_TSUSHO, general-SUMITOMO_CORP, general-ITOCHU |
| X-XG-027 | H-TRG-G-05 | TRG→GCN | partially_supported | general-SHIMIZU, general-KAJIMA, general-TAISEI, general-OBAYASHI, general-TAKENAKA, general-SOJITZ, general-MARUBENI, general-TOYOTA_TSUSHO, general-SUMITOMO_CORP, general-ITOCHU |
| X-XG-028 | H-PWR-G-02 | PWR→GCN | partially_supported | general-SHIMIZU, general-KAJIMA, general-TAISEI, general-OBAYASHI, general-TAKENAKA, general-TEPCO, general-KEPCO, general-CHUBU |
| X-XG-029 | H-PWR-G-02 | PWR→HVC | refuted | general-TAKASAGO, general-SANKI, general-TEPCO, general-KEPCO, general-CHUBU |
| X-XG-030 | H-GCN-G-006 | GCN→PWR | not_applicable | general-CHUBU, general-KEPCO, general-KAJIMA, general-TAISEI, general-OBAYASHI, general-SHIMIZU |
| X-XG-031 | H-PWR-G-04 | PWR→GCN | partially_supported | general-SHIMIZU, general-KAJIMA, general-TAISEI, general-OBAYASHI, general-TAKENAKA, general-KEPCO, general-CHUBU, general-TEPCO |
| X-XG-032 | H-EIC-G-010 | EIC→HVC | testing | general-SANKI, general-KANDENKO, general-EXEO |
| X-XG-033 | H-EIC-G-010 | EIC→TRG | testing | general-TOYOTA_TSUSHO, general-KANDENKO, general-EXEO |
| X-XG-034 | H-EIC-G-009 | EIC→TRG | supported | general-TOYOTA_TSUSHO, general-KANDENKO, general-EXEO |
| X-XG-035 | H-EIC-G-009 | EIC→RED | supported | general-MJD, general-KANDENKO, general-EXEO |
| X-XG-036 | H-GCN-G-007 | GCN→EIC | refuted | general-KANDENKO, general-EXEO, general-SHIMIZU, general-KAJIMA, general-TAISEI, general-OBAYASHI, general-TAKENAKA |
| X-XG-037 | H-GCN-G-007 | GCN→HVC | partially_supported | general-TAKASAGO, general-SHIMIZU, general-KAJIMA, general-TAISEI, general-OBAYASHI, general-TAKENAKA |
| X-XG-038 | H-RED-G-011 | RED→PWR | refuted | general-CHUBU, general-MEC, general-TOBU_REAL_ESTATE |
| X-XG-039 | H-PWR-G-09 | PWR→RED | supported | general-MEC, general-JPOWER |
| X-XG-040 | H-TRG-G-11 | TRG→RED | supported | general-MEC, general-MARUBENI, general-SOJITZ, general-TOYOTA_TSUSHO |
| X-XG-041 | H-TRG-G-11 | TRG→HVC | supported | general-SANKI, general-MARUBENI, general-SOJITZ, general-TOYOTA_TSUSHO |
| X-XG-042 | H-EIC-G-003 | EIC→HVC | partially_supported | general-TAKASAGO, general-SANKI, general-KANDENKO |
| X-XG-043 | H-TRS-G-07 | TRS→TRG | partially_supported | general-ITOCHU, general-TOYOTA_TSUSHO, general-KANEMATSU, general-MISI |
| X-XG-044 | H-TRS-G-08 | TRS→HVC | partially_supported | general-SANKI, general-KANEMATSU, general-MISI |

## 3. 何が変われば何が stale になるか

- **H-XG-01（層構造のリスク配分）を改訂・棄却した場合**：総合建設5社・空調設備3社・関電工・エクシオの報告書で、2021〜2025年の採算の変化を説明する節が stale になる。H-GCN-G-009・H-HVC-G-008 の解釈と、K-XG-001・K-XG-002 の扱いも同時に見直す。
- **H-XG-02（人員弾性は成長経路で決まる）を改訂した場合**：総合商社5社・総合建設5社・高砂・三機・関電工・エクシオ・三菱地所・電力4社の人員と組織の節（young/mid/senior/employment）が stale になる。H-TRG-G-10・H-PWR-G-10・H-RED-G-010 の記述と連動する。
- **H-XG-03 を改訂した場合**：高砂・三機・清水・大林・兼松の資本配分の節が stale になる。
- **H-XG-04 を改訂した場合**：電力4社・総合商社5社の財務（資本の回復）の節が stale になる。
- **H-XG-05 を改訂した場合**：鹿島・大成・大林・清水・中部・関電のガバナンス・外部評価（処分）の節が stale になる。
- **元仮説が版上げされた場合**：本タスクの検証（V-XG-*）は、対象とした版でのみ有効。H-TRG-G-10（v1）、H-GCN-G-009（v1）、H-HVC-G-008（v1）、H-HVC-G-009（v1）、H-RED-G-010（v1）、H-RED-G-011（v1）、H-EIC-G-009/010（v1）、H-TRS-G-07/08（v1）が W5 で改訂された場合、対応する転用記録（X-XG-*）の状態は再判定が必要（stale）。v2の仮説（H-PWR-G-02/04/09/10、H-TRG-G-03/04/05/11、H-GCN-G-004/006/007/011、H-HVC-G-002、H-EIC-G-003）も同様。
- **資料・数値が訂正された場合**：S-XG-001（デフレーターの暫定値 FY2024〜FY2025 の改定）は RUN-XG-02 と C-XG-001〜003 を stale にする。S-XG-002 は C-XG-007/008/014 と RUN-XG-03[B] を stale にする。他クラスタのラン入力（RUN-GCN-G-01、RUN-HVC-G-01/03、RUN-EIC-G-01/02、RUN-TRG-G-01）が訂正された場合は、RUN-XG-01〜04 を再実行する（入力スナップショットは各ランの input/ に保存済み）。
- **統合報告書 25_ALL.md** は本書（shared/models/general_cross_industry.md）の共通モデルと適用限界に依存する。上の新規仮説のいずれかが変われば stale になる。
