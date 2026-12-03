# Axis registry — what each of the 15×4 levels actually does in `lab/engine.cpp`

Digits of a world = levels in this order. Every level has a real code path; none is NOT_IMPLEMENTED. Where a level is
mathematically inert in a context, `worlds.py classify()` maps it to a canonical world (reason recorded in W0_STATUS.csv).

| # | Axis | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|
|0|variables (VAR)|state rounded to {0,1} after every update|state clipped to [0,1]|state left as signed reals|state re-projected to a legal block arrangement (row-legal / col-legal) every update|
|1|coupling (CPL)|one board; A = rows, B = columns|rows and columns never exchange (diagnostic)|two replicas (row copy, column copy) + consensus by averaging|two replicas stored as (mean, half-difference): exact reparametrisation of 2|
|2|line (LIN)|block DP, block cost by direct summation|gap/slack DP over (block, extra shift)|finite automaton, cell by cell|block DP with prefix sums. All four: same optimum + same canonical tie-break (brute-force tested)|
|3|objective (OBJ)|legality only: line operator ignores the soft state (uniform weights + known cells)|Hamming cost to the rounded state|squared distance (fill cost 1−2x)|log-probability energy (fill cost log((1−x)/x))|
|4|relaxation (RLX)|discrete exact: best legal arrangement (min-plus)|convex-hull point: sum-product marginals at fixed T1|tempered: marginals with T annealed Thi→Tlo|staged: first 30 % only the fill count per line is enforced, then exact|
|5|update (UPD)|synchronous/averaged: x += β((P_A+P_B)/2 − x)|sequential: x += β(P_B(P_A x) − x)|dual residual (scaled ADMM)|reflect-project (RRR): x += β(P_B(2P_A x − x) − P_A x)|
|6|information (INF)|clues only|oracle bias toward the planted grid (diagnostic)|prior from independent-line uniform marginals|probing: contradiction information added to the known-cell grid|
|7|initial (INI)|neutral 0.5|clue densities (odds product of row and column fill ratio)|seeded uniform random|planted grid with 20 % flips (diagnostic)|
|8|search (SRC)|after the soft phase: exact DFS, first unknown cell, filled first|exact DFS on the most confident cell, soft value first|min-conflict line repair from the rounded state|partition: decimate the most confident cells, propagate, re-solve the rest|
|9|geometry (GEO)|official distribution|density +0.15 (small slack)|left-right symmetric planted grid|Markov run-lengthened rows (block-length stress). Chosen by the bundle, scored separately|
|10|constraints (CON)|all lines|rows only (diagnostic)|most-constrained 30 % first, growing to all by half time|30 % first, then the most violated inactive lines added every 20 iterations|
|11|budget (BUD)|same iteration count per puzzle (ops ∝ size)|8× budget (diagnostic)|equal ops per puzzle|25 % first pass, the rest pooled to unsolved puzzles ∝ residual|
|12|restart (RST)|none|every `period` iterations|on stagnation / fixed point / state-hash cycle|on stagnation switch to a repair burst and continue from the repaired board|
|13|precision (PRC)|double|fixed point 2^-10 (exact arithmetic)|quantised 2^-3|long double|
|14|decomposition (DEC)|whole board|determined lines skipped (components decouple through known cells)|sliding window of 1/3 of rows and columns|window scale 1/4 → 1/2 → full|

Common to all worlds: exact line propagation first (known cells are hard-wired into every operator with cost ±1e6); a
candidate is accepted only if every row and column clue matches; `worlds.py` re-verifies every dumped grid with an
independent Python checker. Work unit: one line-operator call on a line of length L with k blocks = L·(k+1) "ops",
whatever the representation, so budgets are deterministic and comparable.
