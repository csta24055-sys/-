# nonogram-v3 — independent research worktree (make.fun "nonogram-solver-01-run-20261202")

Self-contained: move this directory to a new repository and everything below reproduces. Not integrated with anything
else in the surrounding repository. **No formal submission has been or will be made from here.**

- `docs/brief/` — the V3 instruction documents as received; `docs/RULES_LOCK.md` — requirements locked from the official kit.
- `lab/` — LAB (research only): world plan (`WORLD_AXES.json`, `WORLDS_1024.jsonl`, `generate_worlds.py`), the switchable
  C++ engine (`engine.cpp`, registry in `AXIS_IMPL.md`), kernel oracle tests, generators, drivers, raw results (`out/`).
- `entry/` — ENTRY candidates (Node 22 `main.ts` only) and their development sources; never shares code with LAB.
- Management files at this level: `STATUS.json`, `USAGE.csv`, `HYPOTHESES.jsonl`, `EXPERIMENTS.csv`, … (see `HANDOFF.md`).

## Reproduce
```bash
lab/fetch_kit.sh /tmp/kit && export KIT=/tmp/kit/nonogram-solver-01-run-20261202-kit      # official kit (not committed)
g++ -O2 -march=native -std=c++17 -o /tmp/engine lab/engine.cpp && export ENGINE=/tmp/engine
g++ -O2 -std=c++17 -o /tmp/tk lab/test_kernels.cpp && /tmp/tk                              # brute-force kernel tests
export LABDATA=/tmp/labdata; for g in 0 1 2 3; do node lab/gen.mjs w1 0 2 $LABDATA/w1_g$g geo=$g; done
python3 lab/worlds.py w0  lab/WORLDS_1024.jsonl                 # W0 classification -> lab/out/W0_STATUS.csv
python3 lab/worlds.py run lab/WORLDS_1024.jsonl w1 budget=1e8   # W1 (cached in lab/out/cache.jsonl)
python3 lab/analyze.py w1 budget=1e8                            # top worlds, main effects, interactions
```
LAB seeds are `sha256("nonogram-lab/<split>/<n>")`; splits: `w1` (world benchmark), `dev` (development),
`cmp` (candidate comparison), `audit` (held out until the final audit). The scored drand round is never used.
