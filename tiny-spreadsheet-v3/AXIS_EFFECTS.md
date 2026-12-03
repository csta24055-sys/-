# AXIS_EFFECTS — what each of the 15 axes does to size and correctness

Numbers come from `WORLD_SUMMARY.md` (made by `lab/report.mjs` from `WORLD_RESULTS.csv`); this file is the reading of them.
"Bytes" are entry sizes as the contest counts them (file bytes + 7 for the path `main.ts`), in the self-extracting Brotli form
unless said otherwise. "Official" means workbooks drawn by the kit's generator from our own seeds (dev2 = 1,000 workbooks,
val = 1,000 workbooks in the control table). The all-zero world (level 0 on every axis) is 1,246 B and exact on both.

## How to read the controls

Each row of section 3 of the summary moves **one** axis level away from the all-zero world. Three kinds of level exist:

- **R** — a real program switch. The row is a measurement of a different program under the real rules.
- **RC / S** — a virtual condition: program parts are removed (or nothing changes) and only the workbooks or cells that satisfy
  the condition are scored. The byte difference is then the *price of the feature under the real rules*; the exactness says
  whether the condition really isolates the feature. Such a row never transfers as it is.
- **NOT_IMPLEMENTED** — nothing was measured (three levels; see `UNTESTED.md`).

## Axis by axis

| axis | what the levels showed | decision for ENTRY |
|---|---|---|
| value_space | Removing text (level 1) saves 76 B and stays exact on text-free cells: the whole text layer costs 76 B. Errors as `#`-strings (+7) and typed constants (+29) are exact and larger. | level 0: JavaScript values; a constant is evaluated and kept as text if that fails |
| dependency | No cycle handling saves 34 B on the 51% of workbooks without cycles. The SPEC's static rule costs +93 B and is the only level that is good on dense dependencies (81/100 against 36/100). The dynamic marker is the smallest exact level on official workbooks (−23 B) and the worst on dense ones (16/100). | level 3 (dynamic marker), limit documented |
| syntax | A real parser costs about +300 B (tree +298, postfix +322) and does not help on the dense family (its failures are cycle semantics, not syntax). Rewriting at load time is +11 B. | level 0: regular expressions at evaluation time |
| evaluation | Thunks +72, trampoline +65, dataflow +38; all exact on official workbooks. The trampoline loops on formulas that throw something else (57 time-out chunks on the cross family). | level 0: recursion |
| reference | Unit ranges +33 (and best on dense: 48/100, because `COUNT` of a single error cell becomes right), integer addresses +79, row matrix +42. | level 0: cells and ranges on different paths |
| errors | One error state saves 48 B when codes are not compared: telling seven codes apart costs 48 B. A separate error channel +46, ordered integer codes +15. | level 0: code strings |
| functions | Fold kernel +17, map/select kernels +29, spec strings +30: sharing code between functions makes the packed program *larger*, because Brotli already encodes the repetition. | level 0: every function written out |
| branch | Removing IF saves 64 B on IF-free cells: lazy IF costs 64 B. Thunk selection +13. Evaluating both arms (+67) is exact only with cycle ownership, and best-but-one on dense (60/100). | level 0: IF rewritten to `?:` by a comma scan |
| arithmetic | Dropping the 15-digit rule saves 19 B but fails 11–16% of workbooks even on "integer-only" cells: the condition does not isolate anything, because division and percent leave the integers. Rounding only where a number becomes text is exact and 2 B smaller. | level 3: rounding at the text boundary |
| comparison | A total-order key (+26) is wrong on 27% of workbooks with regular expressions (it needs the parser). Rank comparison is exact (+64). Normalising only (−5) fails 7% (the `number<"text"` form). | level 0: case folding beside `=`/`<>` plus one template |
| dates | The 1900 rule costs 5 B. Getters +11, integer civil arithmetic +112. | level 0: ISO text of a Date |
| text | ASCII-only is a vacuous condition (all official text is ASCII). Dictionary codes and ropes: not implemented. | level 0 |
| storage | Caching ranges +9. No cache −3 B but 4.5 times slower on official workbooks and 51 time-out chunks on dense ones. Text-keyed cache: same size here, 4 B smaller on the marker configuration (1,212 against 1,216 B). | level 3: cache keyed by formula text |
| compression | Plain text 2,063 B; dictionary packer 1,665 B; Brotli 1,246 B; Brotli payload alone 1,143 B. The decoder stub is 103 B: the floor of any self-extracting form. | level 2 (Brotli) as the packed candidate, level 0 as the readable one |
| workbook | Single-feature subsets, dense dependencies and cross-feature stress are measurement conditions, not program choices. | the entry is tuned to the official distribution only |

## Main effects over the 1,024 planned worlds (section 2 of the summary)

The planned worlds are a sample of the 4^15 grid, so every level is averaged over random settings of the other 14 axes. The
averages agree with the controls in direction: on every program axis level 0 has the smallest median text size and the highest
share of exact worlds (51–67%), with one exception that the controls explain — `dependency 1` (55.7% against 54.2%: workbooks
without cycles are easier). `reference 1` has the highest cell accuracy of its axis (92.4%). On the workbook axis no world is
exact on the cross-feature family (0 of 80; 31% of cells) and 21% are on the dense family. The lowest shares are `arithmetic 1` (11.4%), `comparison 1`
(17.7%), `comparison 3` (22.8%) and `branch 3` (24.3%): the four levels that are wrong by themselves under official rules.

## Interactions found (not visible in one-axis controls)

- **branch 3 × dependency**: evaluating both IF arms is exact only with cycle ownership (level 0) or the static rule; with the
  dynamic marker it marks cells circular through arms that are not taken (209/300 on dev).
- **comparison 1 × syntax**: the total-order key is exact with the parser and 72% without.
- **storage 2 × evaluation 2/3 and × dependency preset**: contradictions of the implementations (INCOMPATIBLE, 131 worlds).
- **functions × compression**: kernels shorten the text (−6 B in the plain-text line) and lengthen the packed form (+17 B).
  The same sign flip appears for a table-driven rewrite loop (−73 B text, +11 B packed) and split range arguments (−17/+9).

## Single rules (every one is needed)

Switching off one coercion/edge rule at a time on 1,000 official workbooks leaves this many exact: quoted numbers 776,
percent 232, `^0` 893, boolean concatenation 913, `COUNT` literals 929, `number<"text"` 935, division codes 670, blank as 0
845, double minus 806, 15-digit rule 854, case folding 916. The W3 children repeat this on five different parents: the same
16 switches lose exactness on every exact parent, plus `cyc.preset` and `iff.both` where the parent's other switches allow
them (`WORLD_SUMMARY.md` section 5).

One W3 column is an artefact and must not be read as a finding: `fsvar.stub` builds a program that expects the stub to bind
`f`; under the standard packer used for the children it has no `f` and fails. With the matching stub it is exact (hand line,
level 3).

## What moves the size, in order

1. Compression form: 2,063 → 1,246 B (−817).
2. Architecture (regular expressions instead of a parser): −300 B.
3. Cycle rule (dynamic marker instead of the static graph): −116 B between the two extremes.
4. Stub binding (−10) and text-level search on the fixed program (line order, alternatives, identifier letters; −28): 1,201 → 1,163 B in the hand line.
5. Everything else on the axes: within ±30 B, and almost always level 0 is already the smallest.
