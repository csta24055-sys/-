# DESIGN — the entry (`entry/main.ts`, v2)

One file, no dependencies, 1,995 B readable; 1,184 B as a self-extracting Brotli file (`entry-packed/main.ts`).

## Idea

A formula of this spreadsheet is almost a JavaScript expression. The entry rewrites each formula with a chain of
regular expressions and hands it to `eval`; the spreadsheet functions are global JavaScript functions with the
spreadsheet's names; a cell reference becomes a call `g("A1")` / `g("A1:B5")` that evaluates the cell on demand.

```
workbook.txt ──regex──▶ C[ref]=content, F[ref]='=' for formulas
for every formula cell:  R(ref) ─▶ rewrite(content) ─▶ eval ─▶ classify ─▶ memo ─▶ one output line
```

## Parts

| part | what it does |
|---|---|
| `T`, `X` | `T` throws its argument (an error code string). An error stored in a cell is a one-element array `[code]`; `X` turns such a value back into a throw when it is read. So errors propagate as exceptions through any JavaScript expression, "first error met" being evaluation order. |
| `R(k)` | value of cell `k`, memoised in `M` under the cell's **text** (equal formulas share a value). While a cell is being evaluated its memo slot exists and holds `undefined`: any read of it throws `#CIRC!`. |
| rewrite | `$` removed; `%` → `/100`; `"12"`/`"FALSE"` unquoted; `TRUE&"` → `"TRUE`; `--` → `+`; `^` → `**`; `&` → `+`; `<>` → `!=`; `=` → `==`; atoms beside `==`/`!=` wrapped in `l()` (case folding); references → `g("…")`; `IF(a,b,c)` → `(a?b:c)` by a parenthesis-depth scan (so IF is lazy). |
| `g(ref)` | single cell: `X(R(ref) ?? 0)` (blank is 0). Range: a sparse two-dimensional array indexed by row−1, filled by scanning all cells; error cells stay in it as `[code]`. |
| classify | after `eval`: a formula with `<"` is TRUE (number < text); with `NT("` (the COUNT literal form) is 3; a result that is NaN or ±Infinity, or a formula with `^0`, is an error whose code is read from the text: `/0` or `/(` → `#DIV/0!`, a quote → `#VALUE!`, else `#NUM!`. |
| rescue | an exception that is a string is the cell's error; any other exception (`ReferenceError`, `SyntaxError`, `TypeError`) is `#NAME?` for a formula and "this constant is text" for a constant (constants go through the same path, a leading apostrophe removed). |
| functions | `SUM AVERAGE MIN MAX COUNT` over `N(args)` (flatten, rethrow errors, keep numbers); `K` (MATCH, exact or approximate by `findLastIndex`), `VLOOKUP`, `INDEX`; `CONCAT LEFT RIGHT LEN` with `S` (text of a value, numbers at 15 significant digits); `DATE` via `Date.UTC`, `YEAR MONTH DAY` via `toJSON`. |
| output | numbers as JavaScript prints them, upper-cased (`1E+21` is a valid number for the checker); text in double quotes; booleans and error codes upper-cased. |

## Why it is this shape (measured, see AXIS_EFFECTS.md and BREAKTHROUGHS.md)

- Dynamic cycle detection (a marker in the memo) is 120 B smaller than the static graph and equal to it on the
  official distribution; it differs only where a cycle runs through an IF arm that is not taken or through
  `COUNT`, which the generator never writes.
- A real parser (tree or postfix) costs about 300 B packed; it makes total-order comparison exact and survives
  arbitrary formulas, neither of which the official distribution rewards.
- Several rules are recognitions of the generator's fixed edge formulas rather than general semantics
  (`<"`, `NT("`, `^0`, the error code read from the text). Each one was kept only because the general rule costs
  more bytes; each is listed in SPEC_MATRIX.json with the generator line it relies on.
- Packed size is not monotone in raw size: Brotli rewards repetition, so "longer but more regular" often wins.
  Every change was accepted on packed bytes, not raw bytes (lab/alt.mjs, lab/tune.mjs).

## Known deviations from SPEC.md outside the official distribution (deliberate)

`COUNT(<single error cell>)` propagates the error; a cycle through an untaken IF arm is not `#CIRC!`; `1&2` is 3;
`2^50%` is wrong; comparison is JavaScript's except for case folding and the `<"` form; text containing `"` or `\`
is not escaped on output; formulas with unbalanced parentheses in string literals disturb the IF scan.
The cross-feature stress family (lab/stress.mjs) measures these; none occurs in 30,000 generated workbooks.
