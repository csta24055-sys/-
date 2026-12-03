# HANDOFF — nonogram-solver-01-run-20261202 (state at 2026-12-03 20:50 JST)

Work stopped by the branch's router rule (weekly-limit warning present, remaining allowance not readable as a number).
**No formal submission was made.** All experiment processes are stopped. Everything needed to continue is in this directory.

## Candidates (all verified with the official checker, `lab/score.mjs`)

| Version | File | Size (bytes+7) | Practice | 101 fresh sets (split `ent`) | Worst-case time, idle, this machine |
|---|---|---|---|---|---|
| best / complete (recommended if the judge CPU is not slower than this machine) | `entry/best/main.ts` | 4,942 | 1,000,000 (1.3 s) | **99/101 perfect** (1007/1010 puzzles) | 50.3 s only on sets that fail anyway; perfect sets: 91% finish in ≤17 s, 96% in ≤42 s |
| safe (half the work budget) | `entry/safe/main.ts` | 4,942 | 1,000,000 | 92/101 perfect | ≈25 s |
| minimal (packed, self-extracting) | `entry/min/main.ts` (source `entry/min/src.js`) | **707** | 1,000,000 (5.8 s) | 77/101 perfect | 27.7 s |

- Two runs of `entry/best/main.ts` on the same set are byte-identical (work is counted, the clock is never read).
- The readable versions are not size-reduced; packing them was not attempted. The minimal version is ~4.5x slower per
  sweep than the readable one, which is why its set rate is lower; public frontier is 474 B (self-reported 95.75%).
- Time risk of `best`: a set that needs between 3e9 and 6e9 work units takes 25–50 s here. On a slower judge those sets
  time out instead of being solved; sets needing less are unaffected. `safe` caps everything at ≈25 s.
- The 101-set numbers are from one split of LAB seeds; with n=101 the 95% interval for 99/101 is roughly 93–99.8%.
- The held-out `audit` split has **not** been used and the independent audit (AUDIT.md) has **not** been done.

## Update rule in the entries
Two copies of the grid: x (given to the column constraints), y (given to the row constraints).
Each sweep: a = nearest legal rows to y, c = nearest legal columns to x (exact gap DP per line), then
mean (x+y)/2 moves by 0.5·((a+c)/2 − mean) and half-difference (x−y)/2 moves by 0.75·(a−c)/2.
Stop when a matches every column clue (direct test). Restart from a new random point after 4000 sweeps, then 8000,
16000, … One work counter is shared by the ten puzzles.

## What was learned (evidence in HYPOTHESES.jsonl, FAILURES.jsonl, AXIS_EFFECTS.md)
1. Working combination is a 5-way interaction (signed real state × two copies × squared distance × exact projection ×
   reflect-type update); W1 main effects are flat. Splitting the step (difference step 1.5× the mean step) is the
   largest single gain: 16 vs 99 unsolved of 1,010 puzzles at 30,000 sweeps.
2. What is left unsolved is governed by realised fill density, not luck: median sweeps ≈280 at ≥51.5%, ≈1,400 at 50%,
   ≈3,400 at 49%, >13,000 below 48.5% (2% of large puzzles). No tested rule changes this exponent.
3. Step modulation by the golden ratio (alpha=0.7, gamma=1.05, amplitude 0.3–0.6) cuts median/q75/q90 sweeps by about
   1.5–2× on 200 large puzzles × 2 seeds but solves no more puzzles at 20,000 sweeps. **Not yet in the entries** —
   the most promising next change (same budget buys 1.5–2× more sweeps on the slow tail).
4. A small decay of the difference (0.002 per sweep) leaves slightly fewer stuck runs (12 vs 16–27 of 1,010).
5. "Row copy equals column copy" is not a valid stop test (fails on 2.7–3.3% of puzzles); check the clues directly.
6. Short fixed restarts hurt; long or doubling restarts help a little.
7. Budget is the strongest lever at entry level: 92/101 at 3e9 work units, 99/101 at 6e9.

## Not done
- W1: 299 of 983 compatible worlds not executed (UNTESTED.md). W2–W5 world stages were replaced by the direct α/γ
  series; WORLD_TREE.jsonl, COUNTERFACTUALS.csv, TRANSFER_MATRIX.csv, BREAKTHROUGHS.md, AUDIT.md were not written.
- Worker's confirmation: 8 of 10 configurations complete (`lab/out/cmp/SUMMARY.txt`); V050 seed 2 and V096 large are
  missing; its `docs/VARIANTS.md` and set-level summary were not produced (it was stopped under the router rule).
- H2 (divide-first ≡ concur-first) untested. Leaderboard not re-fetched after 2026-12-03 09:04 UTC.
- Modulated steps / decay in the entry; faster minimal version (locals for the main loop, typed arrays); packing of
  the readable version; calibration against the real judge speed (unknown).

## Next steps, in order
1. Put the modulated rule (H9) into `entry/best/main.ts`, re-run the 101-set evaluation, keep it only if perfect sets
   do not drop and total work falls.
2. Rebuild the minimal version from that rule; spend ~40 bytes on making the main loop's variables local (2× speed).
3. Independent audit on `audit` split (200 sets), then decide which file to submit. Submission is the user's decision.

## Reproduce
```
sh lab/fetch_kit.sh <dir>; export KIT=<dir>/nonogram-solver-01-run-20261202-kit
node lab/gen.mjs ent 0 100 <data>/ent_g0                      # LAB sets (never the scored round)
node entry/dev/evalsets.mjs entry/best/main.ts <data>/ent_g0/sets 0 100 csv=out.csv   # set-level, official checker
MAKEFUN_INPUT_DIR=$KIT/practice/input MAKEFUN_OUTPUT_DIR=out node entry/best/main.ts && node lab/score.mjs $KIT/practice/input out
node entry/min/pack.mjs entry/min/src.js entry/min/main.ts    # minimal version; sh entry/min/devcopy.sh for local paths
g++ -O2 -std=c++17 -o dnc lab/dnc.cpp; sh lab/rules_matrix.sh ./dnc <data>/ent_g0/bundle.txt lab/out/rules_ent 30000 < rules
python3 lab/rules_portfolio.py lab/out/rules_ent
```
