# Five-family calculation (production path since 2026-12-01)

Source of the definitions: research commit 0c989abe640e349009eba75211a6623401af74d5 (exact copies of `five_families.py` and the
four registries). The 667-formula audit is structural metadata only; no third-party formula text or restricted coefficient is used.

| File | Role |
|---|---|
| `units.py` | the 70 independent evaluation units over the engine input scenario, with F1–F5 and G only; same result keys as before |
| `ops.py` | float operations of F1–F5 (summation order of the frozen reference) and the tri-state row applicability 1 / 0 / UNKNOWN |
| `app_engine.py` | `FiveFamilyService`: lcaapp's storage, import, conversion and view are reused; only `calculate` is replaced. Missing required values become UNKNOWN (rows held, never 0); `pending_summary` lists each missing input once with every unit that needs it |
| `engine_model.py` | imports only the input data model (09 synth), not the legacy engine |
| `parity.py` | differential test against the frozen reference (09 refcalc) and the legacy unified System (kept for this test only) |
| `test_units.py`, `test_core.py` | tests |

Layers (registry/units70.csv): G 9, auxiliary 15, direct 21, final aggregation 4, derived R 5 (F1 on totals, not a sixth family),
breakdown 6, reference 10. Only the 21 direct units enter the stage vector (22-row composition, B2-01 as +B2 / −B6).

Applicability per row = product of its conditions: any 0 → not computed (structural choice: excluded; domain violation G-xx:
invalid, listed), else any UNKNOWN → pending (the missing input is listed), all 1 → computed. Independent rows of the same unit
are still computed. The result screen shows 「算定済み排出量（暫定）」 and an input box for each missing screen field; saving one
recalculates.

Verification (2026-12-01):
- `python3 -B -m wlcstudio.five_family.parity --legacy`: 1,293 scenario × period pairs × 70 units = 90,510 unit results equal to the
  frozen reference (relative 1e-9), and SUM-03 / X-02 equal to the legacy System on every pair (0 mismatches; 2 pairs outside the
  domain excluded as in chapter 11).
- Demo project through the app: all 70 units equal to the legacy System at T = 30, 47.5, 60, 100.
- `python3 -B -m unittest wlcstudio.five_family.test_units wlcstudio.five_family.test_core`: 19 tests OK.
- `python3 -B -m unittest discover -s tests -t .`: 438 tests OK (skipped 1). Ten assertions that expected 「計算していない」 for a
  missing required input were changed to the new contract (status ok, provisional, the missing inputs listed); one UI test now
  finds the missing-input card by its heading.
