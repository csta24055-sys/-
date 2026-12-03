# WORLD_SUMMARY (made by lab/report.mjs from WORLD_RESULTS.csv; do not edit by hand)

Counts are kept apart on purpose: *generated* worlds are plans, *compatible* worlds have every axis level implemented and a builder
configuration that exists, *executed* worlds were run, *measured success* means every qualifying workbook of the world's seed set
was exact. A world with a NOT_IMPLEMENTED axis level is never counted as executed or measured: its row holds the projection onto the
implemented axes, flagged as such.

## 1. Counts by stage

| stage | generated | incompatible | partial (NOT_IMPLEMENTED) | compatible | executed | measured success | projections run (not counted) |
|---|---|---|---|---|---|---|---|
| W1 | 1024 | 124 | 410 | 490 | 490 | 242 | 410 |
| W2 | 200 | 0 | 12 | 188 | 188 | 93 | 12 |
| W3 | 599 | 7 | 0 | 592 | 592 | 259 | 0 |
| W4 | 26 | 0 | 0 | 26 | 26 | 23 | 0 |
| all | 1849 | 131 | 422 | 1296 | 1296 | 617 | 422 |

Not counted as success although every workbook was exact in-process: W3-W0240-cyc.static, W3-W0114-neg2.off (the real-process check of the packed file did not reproduce the in-process answers; cause not investigated). Later sections use the in-process verdict.

## 2. Main effect of every axis level over the W1 worlds

Only compatible, executed W1 worlds. "exact" = worlds whose every qualifying workbook is exact; "cells" = mean share of exact cells;
"raw bytes" = median program text size + 7 (the size rule) of the executed worlds at that level. The 1,024 worlds are a sample of the
4^15 grid, so these are averages over whatever the other axes happened to be, not controlled effects (those are in section 3).

| axis | level | planned meaning | realised as | worlds | compatible+executed | exact | cells | raw bytes (median) |
|---|---|---|---|---|---|---|---|---|
| value_space | 0 | 公式の異種型 | R: numbers, text, booleans, errors as JavaScript values (baseline) | 475 | 301 | 161 (53.5%) | 89.56% | 2229 |
| value_space | 1 | 数値のみ | RC: text functions and text coercion removed; only cells with no text anywhere in their dependency closure count | 178 | 73 | 35 (47.9%) | 80.22% | 2453 |
| value_space | 2 | 共通タグ付きスカラー | R: an error is a string scalar recognised by its '#', not a boxed value | 179 | 39 | 18 (46.2%) | 89.29% | 2620 |
| value_space | 3 | 型と値の独立チャネル | R: the type of a constant is decided by a classifier beside the value instead of by evaluating it | 192 | 77 | 28 (36.4%) | 81.84% | 2512 |
| dependency | 0 | 任意グラフ | R: arbitrary graph: a read that closes a cycle unwinds to the cell that was read; every cell on the way is circular | 455 | 260 | 141 (54.2%) | 91.80% | 2189 |
| dependency | 1 | DAGのみ | RC: no cycle handling at all; only workbooks whose key holds no #CIRC! count | 196 | 79 | 44 (55.7%) | 81.16% | 2419 |
| dependency | 2 | SCC縮約グラフ | R: membership of a cycle of the static reference graph, computed before evaluation (the SPEC rule) | 193 | 74 | 29 (39.2%) | 79.27% | 2847 |
| dependency | 3 | 動的な評価依存のみ | R: only what evaluation actually reads: reading a cell in progress is #CIRC! at the reader | 180 | 77 | 28 (36.4%) | 83.77% | 2418 |
| syntax | 0 | 元の数式 | R: the cell keeps its formula; regular expressions rewrite it each time the cell is evaluated | 445 | 267 | 149 (55.8%) | 90.85% | 2153 |
| syntax | 1 | 正規化AST | R: tokenizer and precedence parser build a tree; the tree is emitted as JavaScript | 208 | 79 | 29 (36.7%) | 79.25% | 2783 |
| syntax | 2 | 逆ポーランド命令列 | R: the parser writes a postfix instruction list; a string stack folds it into JavaScript | 194 | 82 | 35 (42.7%) | 82.83% | 2795 |
| syntax | 3 | 等価JS式 | R: every formula is rewritten to its JavaScript expression when the workbook is read; the cell keeps that | 177 | 62 | 29 (46.8%) | 85.27% | 2204 |
| evaluation | 0 | 通常の再帰 | R: recursion on demand | 438 | 273 | 154 (56.4%) | 90.92% | 2151 |
| evaluation | 1 | 全値遅延 | R: every function argument is a thunk | 182 | 84 | 37 (44.0%) | 82.23% | 2770 |
| evaluation | 2 | 継続・トランポリン | R: explicit stack: a cell that needs an unknown cell throws its name and is retried after it | 201 | 70 | 26 (37.1%) | 79.41% | 2550 |
| evaluation | 3 | データフロー伝播 | R: passes in file order until nothing changes | 203 | 63 | 25 (39.7%) | 84.27% | 2444 |
| reference | 0 | セルと範囲を区別 | R: a single cell and a range take different paths | 436 | 257 | 139 (54.1%) | 90.78% | 2193 |
| reference | 1 | セルを長さ1の列と仮定 | R: every reference is a table; a single cell is its 1x1 case, unwrapped by valueOf | 179 | 69 | 33 (47.8%) | 92.37% | 2530 |
| reference | 2 | 線形整数アドレス | R: cells are integers row*32+col; a range is a double loop over integers | 187 | 75 | 34 (45.3%) | 78.47% | 2783 |
| reference | 3 | 仮想疎行列 | R: a sparse matrix of rows; a range is two slices | 222 | 89 | 36 (40.4%) | 78.73% | 2543 |
| errors | 0 | 公式の全エラー | R: seven codes kept apart | 474 | 293 | 166 (56.7%) | 89.97% | 2200 |
| errors | 1 | 単一エラー状態 | RC: one error state; any error code matches any error code when scoring | 189 | 70 | 30 (42.9%) | 84.36% | 2563 |
| errors | 2 | エラーを別チャネル化 | R: errors live in a table of their own; the value slot of an error cell holds NaN | 175 | 50 | 21 (42.0%) | 73.73% | 2565 |
| errors | 3 | 順序付き結果型 | R: codes are small ordered integers with a name table at output | 186 | 77 | 25 (32.5%) | 86.27% | 2628 |
| functions | 0 | 個別関数 | R: every function written out | 454 | 285 | 160 (56.1%) | 92.03% | 2216 |
| functions | 1 | 共通fold核 | R: SUM/AVERAGE/MIN/MAX made by one fold kernel over the number list | 180 | 57 | 21 (36.8%) | 76.78% | 2550 |
| functions | 2 | 共通map/select核 | R: MIN/MAX and LEFT/RIGHT made by map/select kernels | 199 | 80 | 33 (41.3%) | 81.99% | 2565 |
| functions | 3 | 小型命令代数 | R: a spec string "NAME=expression over n" expanded at start-up | 191 | 68 | 28 (41.2%) | 79.89% | 2497 |
| branch | 0 | 公式の分岐 | R: IF becomes a JavaScript conditional expression | 465 | 279 | 156 (55.9%) | 88.30% | 2216 |
| branch | 1 | 分岐なしの部分集合 | RC: IF does not exist; only cells with no IF in their dependency closure count | 181 | 67 | 33 (49.3%) | 84.34% | 2543 |
| branch | 2 | 遅延選択 | R: IF(c,_=>a,_=>b): the chosen thunk is called | 186 | 70 | 35 (50.0%) | 88.11% | 2548 |
| branch | 3 | 条件付き依存グラフ | R: all arms are evaluated (their references are unconditional dependencies); the value is chosen afterwards | 192 | 74 | 18 (24.3%) | 83.02% | 2495 |
| arithmetic | 0 | 公式の数値 | R: doubles, 15 significant digits wherever a number is shown | 470 | 323 | 191 (59.1%) | 88.85% | 2229 |
| arithmetic | 1 | 整数のみ | RC: no digit rule; only cells whose dependency closure holds no fractional number count | 189 | 88 | 10 (11.4%) | 81.29% | 2690 |
| arithmetic | 2 | 有理数理想演算 | NOT_IMPLEMENTED: exact rationals: the operators are JavaScript operators inside an evaluated expression; a rational type needs every operator emitted as a call, which no syntax of the builder does | 185 | 0 | 0 (-) | - |  |
| arithmetic | 3 | 値域分割と境界補正 | R: raw doubles everywhere; the 15-digit correction only at the boundary where a number becomes text | 180 | 79 | 41 (51.9%) | 85.37% | 2548 |
| comparison | 0 | 公式比較 | R: case-fold beside = and <>, native comparison, plus the number<text template | 448 | 276 | 184 (66.7%) | 89.23% | 2199 |
| comparison | 1 | 全値の全順序キー | R: every compared atom becomes one totally ordered string key | 198 | 79 | 14 (17.7%) | 83.40% | 2530 |
| comparison | 2 | 型別順序と値別順序 | R: two steps: type rank, then value order | 181 | 56 | 26 (46.4%) | 85.56% | 2550 |
| comparison | 3 | 正規化後の比較 | R: normalise (case-fold), then compare natively; no cross-type rule | 197 | 79 | 18 (22.8%) | 83.41% | 2549 |
| dates | 0 | 公式シリアル | R: serial -> Date -> ISO text split | 448 | 281 | 155 (55.2%) | 87.80% | 2184 |
| dates | 1 | 理想的な連続日数 | RC: the day line has no 1900 rule; cells that depend on a DATE before 1900 do not count | 192 | 74 | 33 (44.6%) | 88.94% | 2583 |
| dates | 2 | 年月日分解 | R: year, month, day read by three getters | 189 | 60 | 27 (45.0%) | 88.28% | 2482 |
| dates | 3 | 日付を整数演算へ還元 | R: integer civil-from-days arithmetic, no Date object for YEAR/MONTH/DAY | 195 | 75 | 27 (36.0%) | 80.61% | 2716 |
| text | 0 | 公式文字列 | R: JavaScript strings (baseline) | 475 | 384 | 197 (51.3%) | 88.66% | 2242 |
| text | 1 | ASCIIのみの仮想部分集合 | S: ASCII-only text: checked on the corpus (cells with non-ASCII text in their closure do not count); the program is unchanged | 159 | 106 | 45 (42.5%) | 80.66% | 2582 |
| text | 2 | 辞書符号 | NOT_IMPLEMENTED: dictionary codes: LEFT/RIGHT/LEN/CONCAT/& work on characters, so interned codes would be decoded at every use; not written | 174 | 0 | 0 (-) | - |  |
| text | 3 | 文字列と長さの遅延表現 | NOT_IMPLEMENTED: lazy string/length pairs (ropes): not written | 216 | 0 | 0 (-) | - |  |
| storage | 0 | 通常のキャッシュ | R: one cache entry per cell | 455 | 285 | 155 (54.4%) | 89.62% | 2214 |
| storage | 1 | 無限キャッシュ仮定 | R: range tables are cached as well as cells | 198 | 79 | 28 (35.4%) | 80.17% | 2612 |
| storage | 2 | 完全再計算 | R: no cache: every read recomputes | 190 | 45 | 21 (46.7%) | 84.29% | 2260 |
| storage | 3 | 同値部分式の共有 | R: cache keyed by formula text: equal formulas share one evaluation | 181 | 81 | 38 (46.9%) | 85.53% | 2563 |
| compression | 0 | 無圧縮 | R: the program text as it is | 467 | 283 | 152 (53.7%) | 89.34% | 2204 |
| compression | 1 | 共通辞書 | R: dictionary packer (lab/crush.mjs), plain JavaScript output | 194 | 76 | 34 (44.7%) | 85.05% | 2607 |
| compression | 2 | 命令符号化 | R: self-extracting Brotli stream in a comment (lab/pack.mjs) | 190 | 65 | 27 (41.5%) | 78.15% | 2497 |
| compression | 3 | 理想圧縮の診断下界候補 | D: DIAGNOSTIC: the bare Brotli stream without any decoder; a lower-bound candidate, not an entry | 173 | 66 | 29 (43.9%) | 87.44% | 2570 |
| workbook | 0 | 公式分布 | C: official generator, seed family dev, sets 0-29 (300 workbooks) | 444 | 282 | 195 (69.1%) | 98.99% | 2200 |
| workbook | 1 | 機能単一の部分集合 | C: official generator; only cells whose closure uses at most one feature family count | 183 | 56 | 32 (57.1%) | 99.88% | 2497 |
| workbook | 2 | 密な依存の合成問題 | C: synthetic dense dependencies (lab/stress.mjs dense, seeds 0-99); key from the kit evaluator | 180 | 72 | 15 (20.8%) | 91.76% | 2585 |
| workbook | 3 | 複数機能の交差ストレス | C: synthetic cross-feature stress (lab/stress.mjs cross, seeds 0-99); key from the kit evaluator | 217 | 80 | 0 (0.0%) | 31.00% | 2607 |

## 3. Controlled effects: one axis level moved from the all-zero world (W2 controls)

Bytes are the self-extracting (Brotli) size + 7 unless the compression axis itself is moved. Seeds: dev2 = official generator sets
dev/100-199 (1,000 workbooks); val = val/0-99 (1,000); dense2, cross2 = the synthetic families, sets 100-199.

| axis level | bytes | diff from base | dev2 | val | dense2 | cross2 | ms per 10 (val) |
|---|---|---|---|---|---|---|---|
| all-zero world | 1246 | 0 | 1000/1000 | 1000/1000 | 36/100 | 0/100 T1 | 33 |
| all-zero world as plain text (compression 0) | 2063 | +817 | 1000/1000 | | | | |
| value_space 1 | 1170 | -76 | 1000/1000 (numeric) | 1000/1000 (numeric) | 37/100 (numeric) | 0/100 (numeric) | 33 |
| value_space 2 | 1253 | +7 | 1000/1000 | 1000/1000 | 36/100 | 0/100 | 35 |
| value_space 3 | 1275 | +29 | 1000/1000 | 1000/1000 | 36/100 | 0/100 | 29 |
| dependency 1 | 1212 | -34 | 514/514 (acyclic) | 515/515 (acyclic) | 5/5 (acyclic) | 0/77 (acyclic) T2 | 212 |
| dependency 2 | 1339 | +93 | 1000/1000 | 1000/1000 | 81/100 | 0/100 | 51 |
| dependency 3 | 1223 | -23 | 1000/1000 | 1000/1000 | 16/100 | 0/100 | 33 |
| syntax 1 | 1544 | +298 | 1000/1000 | 1000/1000 | 36/100 | 0/100 | 38 |
| syntax 2 | 1568 | +322 | 1000/1000 | 1000/1000 | 36/100 | 0/100 | 49 |
| syntax 3 | 1257 | +11 | 1000/1000 | 1000/1000 | 36/100 | 0/100 | 37 |
| evaluation 1 | 1318 | +72 | 1000/1000 | 1000/1000 | 36/100 | 0/100 | 42 |
| evaluation 2 | 1311 | +65 | 1000/1000 | 1000/1000 | 16/100 | 0/100 T57 | 42 |
| evaluation 3 | 1284 | +38 | 1000/1000 | 1000/1000 | 41/100 | 0/100 | 67 |
| reference 1 | 1279 | +33 | 1000/1000 | 1000/1000 | 48/100 | 0/100 | 83 |
| reference 2 | 1325 | +79 | 1000/1000 | 1000/1000 | 36/100 | 0/100 | 37 |
| reference 3 | 1288 | +42 | 1000/1000 | 1000/1000 | 36/100 | 0/100 | 38 |
| errors 1 | 1198 | -48 | 1000/1000 (onecode) | 1000/1000 (onecode) | 36/100 (onecode) | 0/100 (onecode) | 57 |
| errors 2 | 1292 | +46 | 1000/1000 | 1000/1000 | 36/100 | 0/100 | 50 |
| errors 3 | 1261 | +15 | 1000/1000 | 1000/1000 | 36/100 | 0/100 | 46 |
| functions 1 | 1263 | +17 | 1000/1000 | 1000/1000 | 36/100 | 0/100 | 57 |
| functions 2 | 1275 | +29 | 1000/1000 | 1000/1000 | 36/100 | 0/100 | 44 |
| functions 3 | 1276 | +30 | 1000/1000 | 1000/1000 | 36/100 | 0/100 | 49 |
| branch 1 | 1182 | -64 | 1000/1000 (noif) | 1000/1000 (noif) | 97/97 (noif) | 0/100 (noif) | 40 |
| branch 2 | 1259 | +13 | 1000/1000 | 1000/1000 | 36/100 | 0/100 | 48 |
| branch 3 | 1313 | +67 | 1000/1000 | 1000/1000 | 60/100 | 0/100 | 55 |
| arithmetic 1 | 1227 | -19 | 844/1000 (integer) | 890/1000 (integer) | 48/98 (integer) | 0/100 (integer) | 47 |
| arithmetic 2 |  |  | NOT_IMPLEMENTED | NOT_IMPLEMENTED | NOT_IMPLEMENTED | NOT_IMPLEMENTED | 33 |
| arithmetic 3 | 1244 | -2 | 1000/1000 | 1000/1000 | 36/100 | 0/100 | 50 |
| comparison 1 | 1272 | +26 | 721/1000 | 730/1000 | 36/100 | 0/100 | 50 |
| comparison 2 | 1310 | +64 | 1000/1000 | 1000/1000 | 36/100 | 0/100 | 52 |
| comparison 3 | 1241 | -5 | 931/1000 | 928/1000 | 36/100 | 0/100 | 56 |
| dates 1 | 1241 | -5 | 1000/1000 (idealdate) | 1000/1000 (idealdate) | 36/100 (idealdate) | 0/100 (idealdate) | 53 |
| dates 2 | 1257 | +11 | 1000/1000 | 1000/1000 | 36/100 | 0/100 | 50 |
| dates 3 | 1358 | +112 | 1000/1000 | 1000/1000 | 36/100 | 0/100 | 64 |
| text 1 | 1246 | 0 | 1000/1000 (ascii) | 1000/1000 (ascii) | 36/100 (ascii) | 0/100 (ascii) T1 | 33 |
| text 2 |  |  | NOT_IMPLEMENTED | NOT_IMPLEMENTED | NOT_IMPLEMENTED | NOT_IMPLEMENTED | 33 |
| text 3 |  |  | NOT_IMPLEMENTED | NOT_IMPLEMENTED | NOT_IMPLEMENTED | NOT_IMPLEMENTED | 33 |
| storage 1 | 1255 | +9 | 1000/1000 | 1000/1000 | 36/100 | 0/100 | 43 |
| storage 2 | 1243 | -3 | 1000/1000 | 1000/1000 | 16/100 T51 | 0/100 | 147 |
| storage 3 | 1246 | 0 | 1000/1000 | 1000/1000 | 36/100 | 0/100 | 57 |
| compression 1 | 1665 | +419 | 1000/1000 | not planned | not planned | not planned | 48 |
| compression 2 | 1246 | 0 | 1000/1000 | not planned | not planned | not planned | 48 |
| compression 3 | 1143 | -103 | 1000/1000 | not planned | not planned | not planned | 48 |

`T n` = chunks of ten workbooks that hit the 4 s limit. A condition in parentheses means only the workbooks/cells that satisfy the
virtual condition were scored (the world is then a statement about that subset, not about the contest).

## 4. Re-tests on other seeds (W2)

| re-test | parent | parent seeds | parent exact | re-test seeds | re-test exact | same verdict | why chosen |
|---|---|---|---|---|---|---|---|
| W2R00-W0083 | W0083 | dev/0-29 | 300/300 | dev/100-199 | 1000/1000 | yes | smallest exact (brotli) |
| W2R01-W0041 | W0041 | dev/0-29 | 300/300 | dev/100-199 | 1000/1000 | yes | smallest exact (brotli) |
| W2R02-W0494 | W0494 | dev/0-29 | 300/300 | dev/100-199 | 1000/1000 | yes | smallest exact (brotli) |
| W2R03-W0821 | W0821 | dev/0-29 | 300/300 | dev/100-199 | 1000/1000 | yes | smallest exact (brotli) |
| W2R04-W0578 | W0578 | dev/0-29 | 151/151 | dev/100-199 | 514/514 | yes | smallest exact (crush) |
| W2R05-W0928 | W0928 | dev/0-29 | 300/300 | dev/100-199 | 1000/1000 | yes | smallest exact (crush) |
| W2R06-W0593 | W0593 | dev/0-29 | 300/300 | dev/100-199 | 1000/1000 | yes | smallest exact (crush) |
| W2R07-W0318 | W0318 | dev/0-29 | 151/151 | dev/100-199 | 514/514 | yes | smallest exact (crush) |
| W2R08-W0279 | W0279 | dev/0-29 | 300/300 | dev/100-199 | 1000/1000 | yes | smallest exact (raw) |
| W2R09-W0848 | W0848 | dense/0-99 | 3/3 | dense/100-199 | 5/5 | yes | smallest exact (raw) |
| W2R10-W0591 | W0591 | dev/0-29 | 151/151 | dev/100-199 | 514/514 | yes | smallest exact (raw) |
| W2R11-W0328 | W0328 | dev/0-29 | 151/151 | dev/100-199 | 514/514 | yes | smallest exact (raw) |
| W2R12-W0986 | W0986 | dense/0-99 | 86/86 | dense/100-199 | 90/90 | yes | exact on a synthetic family |
| W2R13-W0749 | W0749 | dense/0-99 | 3/3 | dense/100-199 | 5/5 | yes | exact on a synthetic family |
| W2R14-W0497 | W0497 | dense/0-99 | 99/99 | dense/100-199 | 97/97 | yes | exact on a synthetic family |
| W2R15-W0252 | W0252 | dense/0-99 | 3/3 | dense/100-199 | 5/5 | yes | exact on a synthetic family |
| W2R16-W0381 | W0381 | dense/0-99 | 3/3 | dense/100-199 | 5/5 | yes | exact on a synthetic family |
| W2R17-W0379 | W0379 | dense/0-99 | 3/3 | dense/100-199 | 5/5 | yes | exact on a synthetic family |
| W2R18-W0030 | W0030 | dev/0-29 | 281/300 | dev/100-199 | 931/1000 | yes | failure boundary: under 0.5% of cells wrong on the official distribution |
| W2R19-W0091 | W0091 | dev/0-29 | 281/300 | dev/100-199 | 931/1000 | yes | failure boundary: under 0.5% of cells wrong on the official distribution |
| W2R20-W0215 | W0215 | dev/0-29 | 281/300 | dev/100-199 | 931/1000 | yes | failure boundary: under 0.5% of cells wrong on the official distribution |
| W2R21-W0293 | W0293 | dev/0-29 | 281/300 | dev/100-199 | 931/1000 | yes | failure boundary: under 0.5% of cells wrong on the official distribution |
| W2R22-W0298 | W0298 | dev/0-29 | 281/300 | dev/100-199 | 931/1000 | yes | failure boundary: under 0.5% of cells wrong on the official distribution |
| W2R23-W0446 | W0446 | dev/0-29 | 281/300 | dev/100-199 | 931/1000 | yes | failure boundary: under 0.5% of cells wrong on the official distribution |
| W2R24-W0536 | W0536 | dev/0-29 | 281/300 | dev/100-199 | 931/1000 | yes | failure boundary: under 0.5% of cells wrong on the official distribution |
| W2R25-W0564 | W0564 | dev/0-29 | 281/300 | dev/100-199 | 931/1000 | yes | failure boundary: under 0.5% of cells wrong on the official distribution |
| W2R26-W0941 | W0941 | dense/0-99 | 0/3 | dense/100-199 | 0/5 | yes | time-outs |
| W2R27-W0747 | W0747 | dense/0-99 | 2/3 | dense/100-199 | 1/5 | yes | time-outs |
| W2R28-W0975 | W0975 | cross/0-99 | 0/79 | cross/100-199 | 0/77 | yes | time-outs |
| W2R29-W0078 | W0078 | dense/0-99 | 92/93 | dense/100-199 | 94/98 | yes | best on dense dependencies |
| W2R30-W0101 | W0101 | dense/0-99 | 92/93 | dense/100-199 | 94/98 | yes | best on dense dependencies |
| W2R31-W1022 | W1022 | dense/0-99 | 92/93 | dense/100-199 | 94/98 | yes | best on dense dependencies |
| W2R32-W0677 | W0677 | cross/0-99 | 0/79 | cross/100-199 | 0/77 | yes | best on cross-feature stress |
| W2R33-W0286 | W0286 | cross/0-99 | 1/79 | cross/100-199 | 0/77 | yes | best on cross-feature stress |
| W2R34-W0056 | W0056 | cross/0-99 | 0/100 | cross/100-199 | 0/100 | yes | best on cross-feature stress |
| W2R35-W0664 | W0664 | dev/0-29 | 151/151 | dev/100-199 | 514/514 | yes | slowest exact |
| W2R36-W0253 | W0253 | dense/0-99 | 3/3 | dense/100-199 | 5/5 | yes | slowest exact |

Verdict (all exact / not all exact) unchanged in 37 of 37 executed re-tests.

## 5. Parent lines and their children (W3)

Children change one builder switch of the parent; bytes are Brotli self-extracting sizes + 7 on both sides (the parent is re-measured
with the same packer as child `…-self`, when present, or taken from the smallest child that keeps the parent's switches).

| parent | children | incompatible | executed | exact | parent exact | smallest exact child | bytes | switches that lose exactness |
|---|---|---|---|---|---|---|---|---|
| W0006 (dev/0-29) | 50 | 0 | 50 | 32 | 300/300 | prec15.edge | 1218 | numq.off pct.off pow0.off boolcat.off cnt3.off ltq.off div0.off blank0.off neg2.off prec15.off cyc.preset cyc.none cmp.plain cmp.key dchk.off iff.both iff.eager fsvar.stub |
| W0240 (dev/0-29) | 50 | 0 | 50 | 32 | 300/300 | agg.each | 1223 | numq.off pct.off pow0.off boolcat.off cnt3.off ltq.off div0.off blank0.off neg2.off prec15.off cyc.preset cyc.none cmp.plain cmp.key dchk.off iff.both iff.eager fsvar.stub |
| W0038 (dev/0-29) | 50 | 3 | 47 | 31 | 300/300 | cyc.marker | 1221 | numq.off pct.off pow0.off boolcat.off cnt3.off ltq.off div0.off blank0.off neg2.off prec15.off cyc.none cmp.plain cmp.key dchk.off iff.eager fsvar.stub |
| W0019 (dev/0-29) | 50 | 0 | 50 | 33 | 300/300 | cyc.marker | 1239 | numq.off pct.off pow0.off boolcat.off cnt3.off ltq.off div0.off blank0.off neg2.off prec15.off cyc.preset cyc.none cmp.plain cmp.key dchk.off iff.eager fsvar.stub |
| W0000 (dev/0-29) | 50 | 0 | 50 | 33 | 300/300 | cyc.marker | 1223 | numq.off pct.off pow0.off boolcat.off cnt3.off ltq.off div0.off blank0.off neg2.off prec15.off cyc.preset cyc.none cmp.plain cmp.key dchk.off iff.eager fsvar.stub |
| W0030 (dev/0-29) | 49 | 0 | 49 | 1 | 281/300 | cmp.rank | 1310 | (parent not exact) children that become exact: cmp.rank |
| W0091 (dev/0-29) | 49 | 0 | 49 | 1 | 281/300 | cmp.rank | 1381 | (parent not exact) children that become exact: cmp.rank |
| W0215 (dev/0-29) | 49 | 1 | 48 | 2 | 281/300 | cmp.key | 1702 | (parent not exact) children that become exact: cmp.key cmp.rank |
| W0848 (dense/0-99) | 51 | 1 | 50 | 49 | 3/3 | ev.rec | 1036 | fsvar.stub |
| W0114 (dense/0-99) | 49 | 0 | 49 | 47 | 3/3 | iff.eager | 1181 | memo.off fsvar.stub |
| W0286 (cross/0-99) | 52 | 1 | 51 | 0 | 1/79 | - |  | (parent not exact) children that become exact: none |
| W1019 (cross/0-99) | 50 | 1 | 49 | 0 | 0/100 | - |  | (parent not exact) children that become exact: none |

## 6. Deep lines (W4)

| world | parent | depth | seeds | packer | exact | cells | bytes | ms per 10 | step |
|---|---|---|---|---|---|---|---|---|---|
| W4-crush-d1 | W0000 | 1 | dev/0-29 | crush | 300/300 | 1.0000 | 1625 | 24 | smallest dictionary-packed program that stays exact on the official distribution; level 1: cyc=marker chosen among 62 single changes; bytes 1665 -> 1625; official cells 100.00% |
| W4-crush-d2 | W4-crush-d1 | 2 | dev/0-29 | crush | 300/300 | 1.0000 | 1615 | 100 | smallest dictionary-packed program that stays exact on the official distribution; level 2: memo=off chosen among 61 single changes; bytes 1625 -> 1615; official cells 100.00% |
| W4-crush-d3 | W4-crush-d2 | 3 | dev/0-29 | crush | 300/300 | 1.0000 | 1614 | 91 | smallest dictionary-packed program that stays exact on the official distribution; level 3: prec15=edge chosen among 57 single changes; bytes 1615 -> 1614; official cells 100.00% |
| W4-cycles-d1 | W0000 | 1 | dev/0-29 | brotli | 202/300 | 0.9931 | 1171 | 23 | from a program with no cycle handling and eager IF: which single changes buy exactness on the official distribution first; level 1: cyc=marker chosen among 60 single changes; bytes 1161 -> 1171; official cells 99.31% |
| W4-cycles-d2 | W4-cycles-d1 | 2 | dev/0-29 | brotli | 300/300 | 1.0000 | 1223 | 24 | from a program with no cycle handling and eager IF: which single changes buy exactness on the official distribution first; level 2: iff=scan chosen among 60 single changes; bytes 1171 -> 1223; official cells 100.00% |
| W4-cycles-d3 | W4-cycles-d2 | 3 | dev/0-29 | brotli | 300/300 | 1.0000 | 1218 | 43 | from a program with no cycle handling and eager IF: which single changes buy exactness on the official distribution first; level 3: prec15=edge chosen among 60 single changes; bytes 1223 -> 1218; official cells 100.00% |
| W4-general-d1 | W0000 | 1 | dev/0-29 | brotli | 300/300 | 1.0000 | 1574 | 93 | most cells right on dense + cross families while exact on the official distribution, then bytes; level 1: rng=unit chosen among 61 single changes; bytes 1544 -> 1574; general 0.7959; official cells 100.00% |
| W4-general-d2 | W4-general-d1 | 2 | dev/0-29 | brotli | 300/300 | 1.0000 | 1659 | 195 | most cells right on dense + cross families while exact on the official distribution, then bytes; level 2: cyc=static chosen among 60 single changes; bytes 1574 -> 1659; general 0.8161; official cells 100.00% |
| W4-general-d3 | W4-general-d2 | 3 | dev/0-29 | brotli | 300/300 | 1.0000 | 1697 | 127 | most cells right on dense + cross families while exact on the official distribution, then bytes; level 3: cmp=rank chosen among 59 single changes; bytes 1659 -> 1697; general 0.8194; official cells 100.00% |
| W4-general-d4 | W4-general-d3 | 4 | dev/0-29 | brotli | 300/300 | 1.0000 | 1705 | 97 | most cells right on dense + cross families while exact on the official distribution, then bytes; level 4: dates=getters chosen among 58 single changes; bytes 1697 -> 1705; general 0.8207; official cells 100.00% |
| W4-general-d5 | W4-general-d4 | 5 | dev/0-29 | brotli | 300/300 | 1.0000 | 1729 | 98 | most cells right on dense + cross families while exact on the official distribution, then bytes; level 5: konst=typed chosen among 57 single changes; bytes 1705 -> 1729; general 0.8209; official cells 100.00% |
| W4-hand-d1 | W0000 | 1 | dev/0-29 | brotli | 300/300 | 1.0000 | 1239 | 31 | hand line, level 1: the first complete hand-written entry (v1: pre-marked cycles, eager helpers), kept from git history as lab/history/entry-v1.ts |
| W4-hand-d2 | W4-hand-d1 | 2 | dev/0-29 | brotli | 300/300 | 1.0000 | 1201 | 21 | hand line, level 2: v2 = memo marker for cycles, memo keyed by cell text, definition lines ordered by a packed-size search, micro changes accepted on packed bytes only |
| W4-hand-d3 | W4-hand-d2 | 3 | dev/0-29 | brotli-fs | 300/300 | 1.0000 | 1191 | 21 | hand line, level 3: the stub binds f=require("fs") itself, so the payload drops its first line |
| W4-hand-d4 | W4-hand-d3 | 4 | dev/0-29 | brotli-fs | 300/300 | 1.0000 | 1163 | 27 | hand line, level 4: v3 = v2 after a joint search over line order, textual alternatives and a permutation of the one-letter identifiers (lab/anneal.mjs, seed 4), then rewritten by hand from the recipe; alternatives kept: shorter IF scan, SUM by joined expression, tagged-template tests, key concatenation at output |
| W4-hand-d5 | W4-hand-d4 | 5 | dev/0-29 | brotli-fs-tail | 300/300 | 1.0000 | 1160 | 27 | hand line, level 5 (counterfactual: a decoder that ignores trailing bytes): the stub does not cut the closing comment mark; true on this Node 22 build, not guaranteed by the zlib documentation, so not carried into ENTRY |
| W4-hand-d5-val | W4-hand-d4 | 5 | val/0-99 | brotli-fs | 1000/1000 | 1.0000 | 1163 | 27 | hand line, restoration: the level-4 candidate on validation seeds |
| W4-hand-d5-dense | W4-hand-d4 | 5 | dense/0-99 | brotli-fs | 13/100 | 0.8124 | 1163 | 26 | hand line, counterexample search: the level-4 candidate on dense dependencies (the static cycle rule matters there) |
| W4-hand-d5-cross | W4-hand-d4 | 5 | cross/0-99 | brotli-fs | 0/100 | 0.1655 | 1163 | 35 | hand line, counterexample search: the level-4 candidate on cross-feature stress formulas |
| W4-hand-d5-plain | W4-hand-d4 | 5 | dev/0-29 | raw | 300/300 | 1.0000 | 1978 | 27 | hand line, restoration under the strictest reading of the authorship rule: the level-4 candidate as readable text, no packing |
| W4-packed-d1 | W0000 | 1 | dev/0-29 | brotli | 300/300 | 1.0000 | 1223 | 24 | smallest self-extracting program that stays exact on the official distribution, from the all-zero world; level 1: cyc=marker chosen among 62 single changes; bytes 1246 -> 1223; official cells 100.00% |
| W4-packed-d2 | W4-packed-d1 | 2 | dev/0-29 | brotli | 300/300 | 1.0000 | 1218 | 43 | smallest self-extracting program that stays exact on the official distribution, from the all-zero world; level 2: prec15=edge chosen among 61 single changes; bytes 1223 -> 1218; official cells 100.00% |
| W4-plain-d1 | W0000 | 1 | dev/0-29 | raw | 300/300 | 1.0000 | 2020 | 24 | smallest readable program text (the authorship-safe form) that stays exact on the official distribution; level 1: cyc=marker chosen among 62 single changes; bytes 2063 -> 2020; official cells 100.00% |
| W4-plain-d2 | W4-plain-d1 | 2 | dev/0-29 | raw | 300/300 | 1.0000 | 2000 | 23 | smallest readable program text (the authorship-safe form) that stays exact on the official distribution; level 2: rng=list chosen among 61 single changes; bytes 2020 -> 2000; official cells 100.00% |
| W4-plain-d3 | W4-plain-d2 | 3 | dev/0-29 | raw | 300/300 | 1.0000 | 1987 | 98 | smallest readable program text (the authorship-safe form) that stays exact on the official distribution; level 3: memo=off chosen among 60 single changes; bytes 2000 -> 1987; official cells 100.00% |
| W4-plain-d4 | W4-plain-d3 | 4 | dev/0-29 | raw | 300/300 | 1.0000 | 1981 | 103 | smallest readable program text (the authorship-safe form) that stays exact on the official distribution; level 4: agg=kernel chosen among 56 single changes; bytes 1987 -> 1981; official cells 100.00% |
