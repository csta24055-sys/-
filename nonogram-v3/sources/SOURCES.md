# External sources (what was taken, when, how reliable, how reproducible)

| # | Source | Retrieved (UTC) | What it gives | Reliability | Reproduced here? |
|---|---|---|---|---|---|
| S1 | make.fun `GET /api/competitions/nonogram-solver-01-run-20261202` (11,681 submission titles) → `board_titles_2026-12-03T0717Z.csv` | 2026-12-03 07:17 | each entrant's self-chosen title per submission = method keywords + self-reported size and out-of-sample rate; practice score is official | score: official (practice set only). Method, size-in-title, "OOS %": **self-reported** | methods: independently re-derived below, not copied (sources are withheld by the site) |
| S2 | make.fun `GET …/leaderboard` → `leaderboard_2026-12-03T0904Z.csv` | 2026-12-03 09:04 | official `size_bytes` per entry; 2,756 entrants at 1,000,000 on practice; size frontier 474 / 489 / 495 / 496 / 519 / 524 / 526 …, 50th = 699 B | official for score and size on the practice set; says nothing about the scored set | n/a |
| S3 | V. Elser, "Learning without loss" arXiv:1911.00493, App. A (via Tavily excerpt) | 2026-12-03 | RRR x' = (1−β/2)x + (β/2)R_B(R_A x) is relaxed Douglas–Rachford; unrelaxed ADMM with indicator functions ≡ RRR at β=1; they differ for β≠1 | peer-level preprint by the method's author | consistent with H2/H3 tests |
| S4 | Elser course page (uuuuuu.lassp.cornell.edu/courses/animations) | 2026-12-03 | Elser's own nonogram demo: divide-and-concur with row-moving and column-moving copies; his concur step there is a min-weight bipartite matching (a different variable model from cell replicas) | author's page | not the model used here (cell replicas, averaging concur) |
| S5 | Themelis & Patrinos, "Douglas–Rachford splitting and ADMM for nonconvex optimization" (Kyushu Univ. repository PDF excerpt) | 2026-12-03 | two distinct relaxations of ADMM: over-relaxation λ and a separate dual step θβ, classical convex range θ ∈ (0,(1+√5)/2) (Fortin–Glowinski) | published paper | motivates H9: the measured optimum γ/α≈1.5 sits just under the golden-ratio bound; failure beyond ≈3 |
| S6 | Derbinsky, Bento, Elser, Yedidia, "An improved three-weight message-passing algorithm" (abstract via alphaxiv listing) | 2026-12-03 | ADMM/divide-and-concur with per-message weights "certain / standard / no-opinion" improves non-convex problems | published | to test as H10 (confidence-weighted concur) |
| S7 | O'Donoghue/Vandenberghe et al., "On the equivalence of PDHG and Douglas–Rachford" (UCLA PDF excerpt) | 2026-12-03 | PDHG (Chambolle–Pock) is DR in a transformed space; step sizes τ,σ play the role of the primal/dual split | published | explains why board titles "Primal-Dual", "Chambolle-Pock", "PDHG" and our (α,γ) split are one family |

Reading of S1/S2 (inference, not confirmed implementations): the sub-600 B group is one family — two cell replicas
("2N"), exact 1-D best-arrangement DP in the slack form, a primal/dual split update, optional dual decay ("leaky",
"smooth decay", "self-restoring"), optional Gauss–Seidel order, optional deterministic step modulation ("chaotic 81%2.2",
"periodic damped", "prime-mod cycle breaker"), then Brotli/Zopfli packing. Claimed set-level OOS: 95.75 % (474 B),
98 % (489 B), 91.7 % (495 B), 99.0 % (519 B), 99.4 % (526 B), 99.5–99.7 % (597–717 B).
