# tiny-spreadsheet-v3

Independent research workspace for make.fun's "Build a tiny spreadsheet, 1 December 2026" bounty
(`tiny-spreadsheet-01-run-20261201`). Nothing here depends on the rest of the repository: the whole directory can be
moved into a new repository as it is. No entry is submitted from here.

| path | what it holds |
|---|---|
| `plan/` | the V3 instruction sheet, the 15 axes, the 1,024 planned worlds and their generator, as received |
| `lab/` | research programs (generator wrapper, differential tester, packer, world experiments) |
| `entry/` | the submission candidate: `main.ts` and the kit's starter `LICENSE`, nothing else |
| `*.md`, `*.json`, `*.csv`, `*.jsonl` at the root | rules lock, design, experiment logs, audit, handoff |

## Reproduce

Node 22 and Python 3 are enough; nothing is installed.

```sh
sh lab/fetch_kit.sh                                   # official kit -> lab/.kit (git-ignored)
node lab/gen.mjs dev 0 100 lab/.cache/dev-0-100.jsonl # 100 sets = 1,000 workbooks from the official generator
node lab/difftest.mjs entry/main.ts lab/.cache/dev-0-100.jsonl
node lab/pack.mjs entry/main.ts --out /tmp/main.ts    # self-extracting form and its size
```

All paths are relative to this directory. `lab/.kit` and `lab/.cache` are never committed.
