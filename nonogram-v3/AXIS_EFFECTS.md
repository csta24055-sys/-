# AXIS_EFFECTS — W1 (budget 1e8 line-ops per puzzle ≈ 1,200 iterations on a 65×65 board)

Counts (kept separate on purpose): generated 1,024 · rejected at W0 41 · compatible 983 (861 distinct canonical) ·
**executed and independently verified 684 worlds (564 canonical runs)** · not run 299 (the 2-hour background limit
stopped the batch; it was not restarted) · engine-vs-verifier mismatches 0. Benchmark: 3 sets = 30 puzzles per world
(12 small, 6 mid, 12 large), geometry-specific sets for GEO≠0. Raw: `lab/out/cache.jsonl`, table: `WORLD_RESULTS.csv`,
full printout: `lab/out/W1_analysis.txt`.

## What W1 measured
1. **No sampled non-diagnostic world solved a single large (60–70) puzzle on the official distribution** (0/12 in all
   226 such worlds). Scores sit in a narrow band 0.40–0.57, i.e. "all small + some mid".
2. **Main effects are flat** (per-axis means 0.40–0.53; table in `W1_analysis.txt`). The largest single-axis gain is
   probing as extra information (INF=3: 0.528 vs 0.452); partition/decimation search is the worst search level (0.396).
3. **The successful recipe is a 5-way interaction, invisible to a pairwise-covering plan.** Direct probes outside the
   1,024 sample (40 large dev puzzles, 3e8 ops, `lab/out/probe1_engine_devL40_3e8.txt`): signed-real state × two
   replicas × squared-distance cost × exact (hard) projection × reflect-project update → 19–21/40, while changing any
   one of the five to another level gives 0–7/40 (clipped state 0, single board 0, Hamming cost 0, averaged or
   sequential update 0, marginals 0–7). A random world hits that conjunction with probability ≈ (1/4)^5·2 ≈ 0.2 %.
   → W3 therefore branches from this parent instead of from W1's top list.
4. **Geometry** (non-diagnostic means): official 0.459 · small slack (density +0.15) **1.000** · symmetric 0.465 ·
   run-lengthened 0.696. Difficulty is driven by slack, not by size alone: the same engines that fail every large
   official puzzle solve every small-slack one. (Off-distribution; never mixed into official scores.)
5. **Diagnostics**: a persistent oracle bias toward the planted grid lifts the mean to 0.675 and solves 12/12 large
   even with plain DFS (information, not computation, is the bottleneck); an oracle *initial state* with 20 % flips
   does not help (0.484 vs 0.490) — being near the solution at t=0 is not sufficient, the dynamics forget it;
   8× budget adds only +0.04; relaxing to rows-only or independent lines never yields a real solution.
6. **Line representation**: all four give the same optimum and tie-break (60,000 brute-force cases); under exact
   arithmetic they are interchangeable, so the choice is purely cost: gap/slack DP has k·(slack+1) states versus
   (k+1)(L+1) — ≈3.7× fewer on the large tier, measured 2.5× faster end-to-end in Node.

## Confounding and limits
- 3 sets per world: one puzzle is 3.3 % of a score; differences below ≈0.05 between single worlds are noise.
- Budget is small relative to what Node can afford in 60 s (≈10× more); W1 ranks worlds for *cheap* success only.
- Axis levels are sampled jointly with 14 others, so each main effect is averaged over mostly-failing contexts.
