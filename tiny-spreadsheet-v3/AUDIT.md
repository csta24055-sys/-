# AUDIT — final verification of the frozen candidate (W5)

Date of the audit: 2026-12-03 (UTC). **Nothing was submitted.** The candidate was frozen first (no search or edit was
running or allowed afterwards); the audit seeds were then used once. No design decision was taken from any number below.

## 1. What was audited

| file | bytes | contest size (bytes + 7 for the path `main.ts`) | sha256 |
|---|---|---|---|
| `entry/main.ts` (readable, hand-written; v3) | 1,972 | 1,979 | `6bd1d2c004965de7df47e04a98b69235d41e9474925deb6c7ef1482ebc5fed52` |
| `entry-packed/main.ts` (self-extracting Brotli of the same text) | 1,156 | 1,163 | `09e739a7849afc10e109c432988fa0a40eed16bb67f4f88c3ff0fe08155c0d45` |
| `entry/LICENSE` = `entry-packed/LICENSE` (the kit's starter file, unchanged) | 1,065 | 0 | `e3b276fea38dd0896be15e76449046e9f6730ba2299f3149f478aa156d5c5cc4` |

`entry/main.ts` ends with a line feed that the program does not need; without it the readable form is 1,971 B (contest
size 1,978). It was left in place so that the audited file is the frozen file.

`node lab/pack.mjs entry/main.ts --stub-fs --out <file>` rebuilds `entry-packed/main.ts` byte for byte (checked with `cmp`
after the audit).

Node used for every run: v22.23.5 (the contest names Node 22; the exact patch version of the judge is unknown).

## 2. Seed sets and their roles

| set | made by | used for | used for decisions? |
|---|---|---|---|
| practice | the kit's own practice instances (`lab/practice.mjs`) | official practice score | yes (it is public) |
| dev (`dev/0-999`), dev2 | kit generator, seeds `sha256("lab/dev/<n>")` | design, search, world measurements | yes |
| val (`val/0-1999`) | same generator, other seeds | validation of a finished version | only accept/reject |
| dense, cross (+ dense2, cross2) | `lab/stress.mjs`, keyed by the kit's reference evaluator | failure boundaries off the official distribution | no (limits are documented, not fixed) |
| audit (`audit/0-999`, 10,000 workbooks) | same generator, seeds never drawn before | this audit, once | **no** |

## 3. Results

| check | command | result |
|---|---|---|
| in-process, design + validation seeds | `node lab/difftest.mjs entry/main.ts <corpus>` | 30,000 / 30,000 workbooks exact |
| official practice set (10 workbooks = one run), real processes, readable form | `node lab/proc.mjs entry lab/.cache/practice.jsonl` | 10 / 10 workbooks exact: 10,000 of 10,000 points (1,000,000 on the kit's score scale); identical twice |
| official practice set, real processes, packed form | `node lab/proc.mjs entry-packed lab/.cache/practice.jsonl` | 10 / 10 workbooks exact: 10,000 of 10,000 points; identical twice |
| house baseline on the practice set | same runner, the kit's baseline | 3 / 10 workbooks: 3,000 of 10,000 points (300,000 on the score scale) |
| **audit seeds, in-process, readable form** | `node lab/difftest.mjs entry/main.ts lab/.cache/audit-0-1000.jsonl` | **10,000 / 10,000 workbooks exact** |
| **audit seeds 0–99 (1,000 workbooks), real processes, packed form** | `node lab/proc.mjs entry-packed lab/.cache/audit-0-1000.jsonl --max 1000` | **1,000,000 / 1,000,000 points; 100 / 100 runs perfect; outputs byte-identical twice in 100 / 100; slowest run 181 ms** |
| **audit seeds 100–199 (1,000 workbooks), real processes, readable form** | `node lab/proc.mjs entry lab/.cache/audit-0-1000.jsonl --skip 1000 --max 1000` | **1,000,000 / 1,000,000; 100 / 100; identical twice; slowest run 224 ms** |
| house baseline on audit seeds 0–19 (200 workbooks) | same runner | 60,000 / 200,000 |
| the two forms against each other | 30 runs (300 validation workbooks), real processes, outputs compared byte for byte | identical in 30 / 30 runs |
| other time zones (judge: UTC) | `PROC_TZ=Asia/Tokyo` and `PROC_TZ=America/Los_Angeles` | perfect, unchanged |

A "run" is what the judge does: 10 workbooks in `/input/i001…i010`, `node /bot/main.ts` with working directory `/`, started
twice, both outputs compared byte for byte, 60 s limit, then scored with the kit's checker (1,000 per workbook whose every
formula cell matches).

## 4. Rule checks

| rule | state |
|---|---|
| entry point `main.ts`, JavaScript only, no dependency, no network, no file read except `/input` (the packed form also reads itself) | holds |
| run time: 60 s for 10 workbooks | slowest observed run 0.22 s under parallel load |
| memory 512 MB | runs were started with `--max-old-space-size=512`; the container limit itself was not imitated |
| determinism | no clock, no randomness, no iteration over unordered data that reaches the output; verified twice per run |
| repository size ≤ 8,192 B | `entry/`: 1,972 + 1,065 = 3,037 B; `entry-packed/`: 1,156 + 1,065 = 2,221 B |
| LICENSE identical to the starter file (counts 0) | same sha256 as the kit's file |
| score strictly above the house baseline | 1,000,000 against 300,000 on the practice set; 1,000,000 against 300,000 (per-workbook scale) on 200 audit workbooks |
| no code copied from the kit, the baseline or other entrants | the entry was written from the SPEC; the kit's generator and evaluator were used as oracle only; the leaders' code was never seen |
| unused data | the entry contains no table of answers; four recognitions of generator forms are documented in `SPEC_MATRIX.json` |

## 5. Authorship path (for the transcript rule)

`entry/main.ts` was created with the coding agent's Write tool; the search programs print only sizes and recipes (line
order, chosen alternatives, identifier map), never candidate source, and the final text was typed from the recipe and
then compared with the search output (`cmp`: identical). `entry-packed/main.ts` is written by a program
(`lab/pack.mjs`) and is mostly binary.

## 6. Open risks (not resolved here; a human has to decide before any submission)

1. **Packed form and the authorship gate.** The rules count program-written files as absent and the kit's own packer
   refuses Node entries. Whether a self-extracting `main.ts` is accepted could not be tested without submitting. Leaders
   publicly describe Brotli entries with public scores (self-reports). The safe form is `entry/` (1,979); the small
   form is `entry-packed/` (1,163).
2. **Rank.** Public self-reported sizes of the leaders are 954–1,016 B. Neither form would be first by size; a perfect
   score ties on score and loses the size tie-break.
3. **The scored set** is drawn after the deadline. The candidate is exact on 40,000 generated workbooks and on the
   practice set, and leans on four generator forms; a workbook outside those forms can cost 1,000 points
   (`DESIGN.md`, "Known deviations").
4. **Judge container**: single CPU, memory limit, read-only mounts and the exact Node build were not imitated.
5. **Repository requirement**: a real submission needs a new public repository created after the opening, holding only
   `main.ts` and `LICENSE`, plus the session transcripts — none of which was done here.
6. **Two W3 worlds** were exact in-process while the real-process check of their packed file did not reproduce the
   answers (`WORLD_SUMMARY.md` section 1); they are LAB builder programs, not the candidate, and the cause was not
   investigated.
