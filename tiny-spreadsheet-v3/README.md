# tiny-spreadsheet-v3

Independent research workspace for make.fun's "Build a tiny spreadsheet, 1 December 2026" bounty
(`tiny-spreadsheet-01-run-20261201`). Nothing here depends on the rest of the repository: the whole directory can be
moved into a new repository as it is, and every path below is relative to it. **No entry was submitted from here.**

Start with `HANDOFF.md` (what exists, what is the best candidate, what is open), then `AUDIT.md`.

## Layout

| path | what it holds |
|---|---|
| `plan/` | the V3 instruction sheet (with the survey of the leaders' public notes), the 15 axes, the 1,024 planned worlds and their generator, as received |
| `entry/` | the candidate as readable source: `main.ts` (hand-written) and the kit's starter `LICENSE`, nothing else |
| `entry-packed/` | the same program as a self-extracting file made by `lab/pack.mjs` (smaller; see the risk in `AUDIT.md`) |
| `lab/` | research programs only; nothing in it is part of an entry |
| `RULES_LOCK.md` | the contest rules as locked from the official kit, LAB/ENTRY separation, what is prohibited here |
| `DESIGN.md`, `SPEC_MATRIX.json` | how the entry works; feature by feature what is general and what leans on the generator |
| `WORLD_RESULTS.csv`, `WORLD_TREE.jsonl` | one row per world (1,024 planned + children): axes, switches, validity, seeds, score, bytes, time, failures |
| `WORLD_SUMMARY.md`, `TRANSFER_MATRIX.csv` | tables made from the results by `lab/report.mjs` |
| `AXIS_EFFECTS.md`, `BREAKTHROUGHS.md`, `UNTESTED.md` | findings per axis, the few results that changed the design, what was not tested |
| `HYPOTHESES.jsonl`, `EXPERIMENTS.csv`, `COUNTERFACTUALS.csv`, `FAILURES.jsonl` | research log |
| `TRANSFER.md` | what moved from LAB to ENTRY and how it was re-verified |
| `AUDIT.md` | final verification on untouched seeds, real-process runs, determinism, size, open risks |
| `STATUS.json`, `USAGE.csv`, `HANDOFF.md` | state, usage record, next steps |

## Tools (`lab/`)

| program | purpose |
|---|---|
| `fetch_kit.sh` | download the official kit into `lab/.kit` (git-ignored, never committed) |
| `gen.mjs` | draw workbook sets with the official generator; seed of a set = sha256 of `lab/<family>/<n>` |
| `stress.mjs` | two synthetic families (`dense` dependencies, `cross` feature mixes) keyed by the kit's reference evaluator |
| `practice.mjs` | the kit's practice set in the same corpus format |
| `difftest.mjs` | run a source in-process on a corpus and score it with the kit's checker |
| `proc.mjs` | run an entry directory as real processes the way the judge does (cwd `/`, `/input`, `/output`, twice, 60 s) |
| `build.mjs` | the LAB builder: one program text per configuration of ~25 switches (the implemented axis levels) |
| `try.mjs`, `variant.mjs` | measure builder configurations / textual variants of a source (sizes and exactness; never print source) |
| `pack.mjs`, `crush.mjs` | self-extracting Brotli packer; dictionary packer with plain JavaScript output |
| `cost.mjs`, `alt.mjs`, `tune.mjs`, `rename.mjs` | packed cost per line; single alternatives; line-order + alternative search; identifier search |
| `anneal.mjs` | joint search over line order, equivalent spellings (`notes/alternatives.json`) and identifier letters; prints sizes and the recipe, never source |
| `worlds.mjs` | the world runner: `plan` (classify), `work <shard> <of>` (measure), `assemble` (write the result files) |
| `workers.sh` | `sh lab/workers.sh [N]`: N measuring workers, each restarted after 60 jobs (the in-process runner's memory grows) |
| `stages.mjs` | generates the child worlds of W2 (re-tests, controls), W3 (parent lines) and W4 (deep lines) into `lab/children/` |
| `report.mjs` | `WORLD_SUMMARY.md` and `TRANSFER_MATRIX.csv` from `WORLD_RESULTS.csv` |
| `history/entry-v1.ts`, `history/entry-v2.ts` | earlier complete entries, kept as measured points of the hand-written line (v2 is also the base text of the joint search) |
| `children/`, `notes/` | the child worlds of W2–W4 as data; the alternative list and the counterfactual notes used by the tools |

## Reproduce

Node 22 is enough; nothing is installed. `lab/.kit` and `lab/.cache` are created by the commands and are git-ignored.
`lab/proc.mjs` creates and removes `/input` and `/output`, so it needs a disposable machine or container.

```sh
sh lab/fetch_kit.sh                                            # official kit -> lab/.kit
node lab/gen.mjs dev 0 100 lab/.cache/dev-0-100.jsonl          # 1,000 workbooks (design seeds)
node lab/gen.mjs dev 100 900 lab/.cache/dev-100-1000.jsonl     # 9,000 more
node lab/gen.mjs val 0 1000 lab/.cache/val-0-1000.jsonl        # 10,000 validation workbooks
node lab/gen.mjs val 1000 1000 lab/.cache/val-1000-2000.jsonl  # 10,000 more
node lab/gen.mjs audit 0 1000 lab/.cache/audit-0-1000.jsonl    # 10,000 audit workbooks (final check only)
node lab/stress.mjs dense 0 300 lab/.cache/dense-0-300.jsonl   # synthetic families
node lab/stress.mjs cross 0 300 lab/.cache/cross-0-300.jsonl
node lab/practice.mjs lab/.cache/practice.jsonl                # the kit's practice set

node lab/difftest.mjs entry/main.ts lab/.cache/dev-0-100.jsonl # the candidate, in-process
node lab/proc.mjs entry lab/.cache/practice.jsonl              # the candidate as the judge runs it
node lab/pack.mjs entry/main.ts --stub-fs --out entry-packed/main.ts   # rebuild the packed form
node lab/proc.mjs entry-packed lab/.cache/audit-0-1000.jsonl --max 1000

node lab/worlds.mjs plan                                       # W0: classify the 1,024 worlds (+ children)
sh lab/workers.sh 4                                            # W1..W4: measure every world not yet measured
node lab/worlds.mjs assemble && node lab/report.mjs            # result files and tables
node lab/stages.mjs w2 && node lab/stages.mjs w2x && node lab/stages.mjs w3   # regenerate child worlds from W1
for l in packed plain crush general cycles; do node lab/stages.mjs w4 $l; done
```

Measurements are cached by program hash in `lab/.cache/worldruns/`; deleting that directory forces a full re-run
(about one CPU-hour). Wall-clock numbers in the result files were taken under parallel load and are indicative only.
