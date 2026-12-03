# HANDOFF — tiny-spreadsheet-v3

State at the end of the session, 2026-12-03 (UTC). **No entry was submitted; no fee was paid; no repository was created;
no transcript left this machine.** All experiment processes are stopped.

## 1. What exists

- **The candidate** in two forms of one program (v3):
  - `entry/` — readable, hand-written `main.ts`, contest size 1,979 (1,978 without its final line feed);
  - `entry-packed/` — the same text as a self-extracting Brotli file, contest size **1,163**.
  Both are exact on everything official that was measured: 40,000 generated workbooks in-process (dev, validation and the
  untouched audit seeds), 2,000 audit workbooks and the kit's practice set as real processes, twice, byte-identical.
  Details: `AUDIT.md`. How it works: `DESIGN.md`, `SPEC_MATRIX.json`.
- **The study**: 1,024 planned worlds classified (W0), every compatible one measured (W1), re-tests and one-axis controls
  (W2), 12 parent lines with single-switch children (W3), six deep lines (W4), restoration and audit (W5).

## 2. Counts (never to be mixed)

| | worlds |
|---|---|
| generated (planned 1,024 + 825 children) | 1,849 |
| incompatible (contradicting implementations; not run) | 131 |
| partial: at least one NOT_IMPLEMENTED axis level (projection run, **not counted**) | 422 |
| compatible | 1,296 |
| executed | 1,296 |
| measured success (every qualifying workbook exact, packed file reproduces it) | 617 |
| of these under real rules on official workbooks (no virtual condition) | 356 |
| of these only under a virtual condition (scored on a qualifying subset; cannot transfer as they are) | 261 |
| transferred to ENTRY and re-verified under real rules | 8 findings (`TRANSFER.md`); 4 axis levels `IN_ENTRY` of 42 in `TRANSFER_MATRIX.csv` |
| measured but deliberately not transferred | 1 world flagged `NOT_TRANSFERRED` (stub without the trailing cut) + the lines in `TRANSFER.md` |

Per stage: W1 1,024 / 490 executed / 242 success; W2 200 / 188 / 93; W3 599 / 592 / 259; W4 26 / 26 / 23
(`WORLD_SUMMARY.md` section 1).

## 3. What was learnt (one line each; evidence in the named files)

1. Rewrite-and-`eval` beats every parser architecture by about 300 B; the axes hold no further large win
   (`AXIS_EFFECTS.md`).
2. Cycle detection during evaluation equals the static rule on official workbooks and is 116 B smaller; it is wrong on
   dense dependencies (13/100) — a documented limit, not a bug to fix for this contest.
3. Packed size is not text size; all decisions were taken on packed bytes (`BREAKTHROUGHS.md` B4).
4. Meaning-free freedom (line order, spellings, identifier letters, who binds `fs`) gave 1,201 → 1,163 B.
5. Virtual conditions price the features (text 76 B, lazy IF 64 B, seven error codes 48 B, cycles 34 B, the 1900 rule
   5 B); none can be dropped under real rules.
6. The gap to the leaders' self-reported 954–1,016 B was **not** closed and is not on the 15 axes.

## 4. Open decisions for a human (nothing here was decided by the agent)

| decision | facts |
|---|---|
| submit at all? | prohibited in this study. Entries close 2026-12-03T22:00Z. A submission needs a new public repository created after the opening with only `main.ts` + `LICENSE`, the make.fun link in its About, and the session transcripts (`RULES_LOCK.md`) |
| which form? | `entry-packed` (1,163) is smaller but program-written and binary: acceptance by the authorship check is unknown. `entry` (1,979) is hand-written |
| is it worth it? | both forms score the maximum on everything measured, but the public leaders report smaller sizes; with equal scores the rank is decided by size |

## 5. Next work, in order of expected gain (none started)

1. Error register: one global first-error slot instead of exceptions and `[code]` arrays (touches `h`, `D`, the classify
   line, `X`, `COUNT`); the leaders name it. Judge on packed bytes with `lab/variant.mjs`.
2. One-pass conversion of IF + comparisons + operators in a single callback (the operator-only version was +35 B packed;
   the full version was not tried).
3. A stronger Brotli encoder (optimal parse) on the unchanged text; and longer runs of `lab/anneal.mjs` with new
   alternatives in `lab/notes/alternatives.json`.
4. A text-size entry for the readable form (table-driven rewrite −73 B, split range arguments −17 B, flat ranges −20 B).
5. The three NOT_IMPLEMENTED axis levels (`UNTESTED.md`) — expected to cost bytes, of research interest only.

## 6. How to continue

```sh
sh lab/fetch_kit.sh && node lab/gen.mjs dev 0 100 lab/.cache/dev-0-100.jsonl   # see README.md for all corpora
node lab/difftest.mjs entry/main.ts lab/.cache/dev-0-100.jsonl                 # must print 1000/1000
node lab/variant.mjs entry/main.ts <edits.json> --fs --corpus lab/.cache/dev-0-100.jsonl   # try a textual change
node lab/pack.mjs entry/main.ts --stub-fs --out entry-packed/main.ts           # rebuild the packed form
```

Rules of the workspace that must survive a move to another repository:

- Write every new line of `entry/main.ts` by hand in the coding agent (Write/Edit); tools print sizes and recipes only.
- Audit seeds are spent for v3. A new candidate needs new audit seeds (`node lab/gen.mjs audit2 …`), used once.
- Keep `lab/.kit`, `lab/.cache` and any session log out of git.
- `lab/proc.mjs` creates and deletes `/input` and `/output`: disposable machines only.

## 7. Where things are

`README.md` (layout, tools, reproduction) · `RULES_LOCK.md` · `DESIGN.md` · `SPEC_MATRIX.json` · `AUDIT.md` ·
`WORLD_RESULTS.csv` / `WORLD_TREE.jsonl` / `WORLD_SUMMARY.md` · `AXIS_EFFECTS.md` · `BREAKTHROUGHS.md` ·
`TRANSFER.md` / `TRANSFER_MATRIX.csv` · `COUNTERFACTUALS.csv` · `HYPOTHESES.jsonl` · `EXPERIMENTS.csv` ·
`FAILURES.jsonl` · `UNTESTED.md` · `USAGE.csv` · `STATUS.json` · `plan/` (the instruction sheet and the 1,024 worlds).
