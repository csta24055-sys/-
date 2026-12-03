# DESIGN (Phase 01) — hypotheses, series, complexity, comparison with the public board

Status of every statement is marked: **[measured]** by this study, **[public claim]** (self-reported titles on the
leaderboard, not reproduced), **[hypothesis]**.

## 1. Classification of the real constraints
| Class | Items |
|---|---|
| External rules (cannot change) | Node 22 `main.ts`, 60 s / 1 CPU / 512 MB for 10 puzzles, byte-identical double run, all-or-nothing 1000 points per puzzle, size tie-break = len(main.ts)+7, clues-only input |
| Facts of the input | i.i.d. planted grids, density 0.49–0.66 by tier, sides 15–70, not line-solvable; large tier: mean slack 16.2, mean 16.4 blocks per line **[measured, 80 puzzles]** |
| Internal representation (free) | cell vs block variables, number of replicas, cost semiring, update rule, precision, schedules, search |
| Implementation convenience (free) | DP layout, tie-breaks, budget unit, puzzle order |

## 2. Three implementation series (max 3 heavy series at a time; worlds are not limited)
- **Series A — projection dynamics (divide-and-concur family).** Two copies of every cell (row copy x, column copy y);
  each line is projected exactly onto its legal arrangements (min-plus DP, O(k·slack) in the gap form); copies are
  reconciled by a reflect-project update. Per iteration cost ≈ Σ_lines k·(slack+1) ≈ 130·16·17 ≈ 3.5e4 DP states at 65×65.
- **Series B — inference + exact search.** Exact tri-state line propagation, probing, DFS guided by marginals
  (sum-product on the same line automaton), decimation. Complete in principle, exponential on the large tier **[measured: DFS
  solves 0/12 large in W1 baseline world]**.
- **Series C — unified line kernel.** One DP skeleton with the semiring switched (boolean / min-plus / sum-product with
  temperature), used to test whether "soft" (tempered) dynamics beat hard projections at equal work.

## 3. Own principle candidates (to be tested, not assumed)
1. *Mean/half-difference form.* With m=(x+y)/2, e=(x−y)/2 the RRR update is m += β((a+c)/2 − m), e += β(a−c)/2 with
   a=P_rows(m−e), c=P_cols(m+e): m is a smoothed primal estimate and e an integrated row/column disagreement (a dual).
   Splitting the two step sizes (α for m, γ for e) is a strictly larger family than RRR **[hypothesis H3]**.
2. *Divide-first ≡ concur-first* for two replicas up to the sign of e **[hypothesis H2, exact-arithmetic test planned]**.
3. *Constant-shift invariance*: every legal arrangement of a line has the same number of filled cells, so adding a
   constant to all cell costs of a line never changes the projection; fill cost −x is equivalent to 1−2x **[proved, used for size]**.
4. *Sequential (Gauss–Seidel) use of the fresh row result by the column projection* **[hypothesis H4]**.
5. *Budget by one global work counter*: P(all ten solved) is maximised by letting hard puzzles consume what easy ones leave **[hypothesis H7]**.

## 4. Public board vs. this design
Top self-reported entries (530–700 B, "99 % OOS") are all two-replica ("2N") divide-and-concur with a 1-D optimal
projection, differing in update details (Gauss–Seidel, soft RRR, slack DP, momentum, primal-dual). BP/DFS entries are
larger (780–1170 B) with similar claimed rates. Series A is therefore the size frontier; Series B/C are kept as
diagnostics and as a source of principles, and are measured in the same world table.
