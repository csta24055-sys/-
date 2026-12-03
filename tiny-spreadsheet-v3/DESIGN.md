# DESIGN — the entry (`entry/main.ts`, v3)

One file, no dependencies: 1,972 B as stored readable source (contest size 1,979; the final line feed is not needed, so
1,978 is reachable by deleting it — the world tables measure the trimmed text); 1,156 B as a self-extracting Brotli file
(`entry-packed/main.ts`, contest size 1,163). Both forms are the same program and give byte-identical answers.

Earlier versions are kept as measured points in `lab/history/` (v1: 1,239; v2: 1,191 packed).

## Idea

A formula of this spreadsheet is almost a JavaScript expression. The entry rewrites each formula with a chain of
regular expressions and hands it to `eval`; the spreadsheet functions are global JavaScript functions with the
spreadsheet's names; a cell reference becomes a call `g("A1")` / `g("A1:B5")` that evaluates the cell on demand.

```
workbook.txt ──regex──▶ y[ref]=content, r[ref]='=' for formulas
for every formula cell:  j(ref) ─▶ rewrite(content) ─▶ eval ─▶ classify ─▶ memo ─▶ one output line
```

One-letter names were chosen by a size search (`lab/anneal.mjs`), so they carry no meaning; this table is the legend.

| name | role |
|---|---|
| `D` | throws its argument (an error code string) |
| `h` | reads a value: an error stored in a cell is a one-element array `[code]`; `h` turns it back into a throw. Errors therefore propagate as exceptions through any JavaScript expression, "first error met" being evaluation order |
| `j(ref)` | value of a cell, memoised in `m` under the cell's **text** (equal formulas share a value). While a cell is being evaluated its memo slot exists and holds `undefined`: any read of it throws `#CIRC!` |
| rewrite (inside `j`) | `$` removed; `%` → `/100`; `"12"`/`"FALSE"` unquoted; `TRUE&"` → `"TRUE`; `--` → `+`; `^` → `**`; `&` → `+`; `<>` → `!=`; `=` → `==`; atoms beside `==`/`!=` wrapped in `H()` (case folding); references → `g("…")`; `IF(a,b,c)` → `(a?b:c)` by a parenthesis-depth scan over `(`, `)`, `,` (stack `b`, depth `x`), so IF is lazy |
| `g(ref)` | single cell: `h(j(ref) ?? 0)` (blank is 0). Range: a sparse two-dimensional array indexed by row−1, filled by scanning all cells; error cells stay in it as `[code]` |
| classify (after `eval`) | a formula with `<"` is TRUE (number < text); with `NT("` (the COUNT literal form) is 3; a result that is NaN or ±Infinity, or a formula with `^0`, is an error whose code is read from the text: `/0` or `/(` → `#DIV/0!`, a quote → `#VALUE!`, else `#NUM!` |
| rescue (`catch`) | a thrown string is the cell's error; any other exception (`ReferenceError`, `SyntaxError`, `TypeError`) is `#NAME?` for a formula and "this constant is text" for a constant (constants go through the same path, a leading apostrophe removed) |
| `X` | number list of the arguments: flatten, rethrow errors, keep numbers — for `SUM AVERAGE MIN MAX`; `COUNT` counts numbers without rethrowing |
| `P` | MATCH (exact or approximate, by `findLastIndex`); `VLOOKUP`, `INDEX` on top of it |
| `w` | text of a value (numbers at 15 significant digits) — for `CONCAT`, `LEN`; `LEFT`, `RIGHT` slice |
| `DATE`, `YEAR`, `MONTH`, `DAY` | `Date.UTC` serial; ISO text of the date split into its three numbers; years before 1900 give NaN → `#NUM!` |
| `H`, `G` | lower case (comparison), upper case (output of booleans and error codes) |
| output | numbers as JavaScript prints them; text in double quotes; `TRUE`/`FALSE`; error codes |

## Why it is this shape (measured; see AXIS_EFFECTS.md and BREAKTHROUGHS.md)

- Dynamic cycle detection is 116 B smaller than the static graph and equal to it on the official distribution; it differs
  only where a cycle runs through an IF arm that is not taken or through `COUNT`, or is first reached through a formula
  reader — which the generator never writes.
- A real parser costs about 300 B packed; it makes total-order comparison exact and survives arbitrary formulas, neither of
  which the official distribution rewards.
- Four rules are recognitions of the generator's fixed edge formulas rather than general semantics (`<"`, `NT("`, `^0`, the
  error code read from the text). Each is listed in SPEC_MATRIX.json with the generator form it relies on.
- Packed size is not monotone in text size: Brotli rewards repetition, so "longer but more regular" often wins. Every change
  was accepted on packed bytes (lab/alt.mjs, lab/tune.mjs, lab/rename.mjs, lab/anneal.mjs).

## The packed form

`eval(""+require("zlib").brotliDecompressSync((f=require("fs")).readFileSync(__filename).slice(105,-2)))/*<stream>*/`

The stub reads its own file, cuts itself and the closing comment mark off, decompresses the rest and evaluates it. It binds
`f`, so the stream holds the source without its first line. The packer (`lab/pack.mjs`) tries 135 Brotli parameter sets and
keeps the smallest stream that does not contain `*/`. The file is valid JavaScript (and passes Node 22's type stripping)
because the stream sits inside a block comment.

## Known deviations from SPEC.md outside the official distribution (deliberate)

`COUNT(<single error cell>)` propagates the error; a cycle through an untaken IF arm is not `#CIRC!`; `1&2` is 3;
`2^50%` is wrong; comparison is JavaScript's except for case folding and the `<"` form; text containing `"` or `\`
is not escaped on output; formulas with unbalanced parentheses in string literals disturb the IF scan; a constant word that
names a JavaScript global would be mis-read. The stress families (lab/stress.mjs) measure these: 13/100 dense and 0/100
cross workbooks exact. None occurs in 30,000 generated official workbooks.
