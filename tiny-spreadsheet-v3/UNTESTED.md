# UNTESTED — what this study did not measure, and why

Nothing in this file may be read as a result. Each item says what is missing and what would be needed.

## Axis levels with no implementation (worlds recorded as PARTIAL_NOT_IMPLEMENTED)

| axis level | planned meaning | why it was not built | what it would take |
|---|---|---|---|
| arithmetic 2 | exact rational arithmetic | formulas run as JavaScript expressions; a rational type needs every operator emitted as a function call, i.e. the parser syntax plus an operator library (estimated +400 B) | `syn=ast` emitter writing `add(a,b)`…, BigInt pairs, conversion at output |
| text 2 | dictionary codes for text | LEFT/RIGHT/LEN/CONCAT/& work on characters; interned codes would be decoded at every use | an intern table and decode at each text function |
| text 3 | lazy string/length pairs (ropes) | no formula of the generator builds long text; nothing to gain was visible | a rope type with length cache |

410 of the 1,024 planned worlds contain at least one of these levels. Their rows in `WORLD_RESULTS.csv` hold the projection
onto the implemented axes (flagged in `validity` and `reason`); they are counted neither as executed nor as measured.

## Axis levels realised only as a condition on the corpus (the program is not specialised)

`text 1` (ASCII only) is checked on the corpus; the program is unchanged, so its worlds say nothing about a specialised
program. `value_space 1`, `dependency 1`, `branch 1`, `arithmetic 1`, `dates 1`, `errors 1`, `workbook 1` remove program
parts **and** restrict scoring to the workbooks/cells that satisfy the condition: they are statements about a subset, not
about the contest, and cannot transfer as they are (see `COUNTERFACTUALS.csv`).

## Combinations the builder refuses (INCOMPATIBLE)

Error channel + hash tags, error channel + preset cycles, no memo with dataflow/trampoline evaluation, no memo + preset
cycles. They are contradictions of the implementations, not of the ideas; none was rewritten to make them work.

## Not measured at all

- **The real scored set.** It is drawn after the deadline from a drand round. Everything here is measured on sets drawn
  with the same generator from our own seeds, and on the kit's practice set.
- **The real judge container.** `lab/proc.mjs` imitates it (real `node`, cwd `/`, `/input`, `/output`, two runs, TZ=UTC)
  but not the memory limit, the single-CPU limit, the read-only mounts or the exact Node 22 patch version.
  Node here: see `AUDIT.md`.
- **The transcript/authorship check on a packed entry.** `makefun compress` refuses Node entries; whether a
  self-extracting file made by our own packer passes was not tested (it needs a submission, which is prohibited here).
  The leaders' public notes mention Brotli-packed entries with public scores of 1,000,000, which suggests it is accepted;
  that is their self-report, not a verified fact.
- **The leaders' programs.** Only their public self-reported sizes and one-line notes were read (in `plan/`); no code of
  theirs was seen, run or copied. Their sizes (954–1,016 B) were not reproduced here.
- **Structures that were thought through but not built**: an "error register" (a global first-error slot instead of
  exceptions); references as global getters; a one-pass rewrite that also converts IF and comparisons (only the
  operator part was tried: exact, 49 B shorter as text, 35 B larger packed — E30); a text-size-optimised
  (unpacked) entry built from the findings that shorten text but lengthen the packed form (table-driven rewrite loop
  −73 B text, split range arguments −17 B text, list-style ranges −20 B, fold kernel −6 B).
- **A better Brotli encoder.** Only Node's own encoder was used (quality 11, every window size, three modes, three block
  sizes). An optimal-parse encoder could shrink the same program further.
- **Search depth.** The joint order/alternative/identifier search (`lab/anneal.mjs`) ran for minutes, not hours; its
  results are local optima.
- **Windows/macOS line endings, Node versions other than the one installed here.** (Two other time zones were run and
  change nothing — E37 — but the judge's zone is UTC anyway.)
- **Workbooks outside the generator's forms** beyond the two synthetic families: escaped quotes in text, nested
  percent/power, text that names a JavaScript global, formulas longer than the generator's depth 3.
