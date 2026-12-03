#!/usr/bin/env python3
"""Build a diagnostic copy of entry/robust/main.ts that keeps iterating after the first time the row copy `a`
satisfies every column, and reports when (if ever) a == c is reached (cap: 30000 sweeps per puzzle).
Question answered: can the cheap test `a == c` replace the direct column-clue test?  (multi-solution puzzles)
  python3 entry/dev/eqtest.py > /tmp/eqtest.ts ; MAKEFUN_TRACE=1 MAKEFUN_INPUT_DIR=.. MAKEFUN_OUTPUT_DIR=.. node /tmp/eqtest.ts
trace line: id WxH first=<sweep of first colsOk(a)> eq=<sweep of first a==c or -1> end=<colsOk(a) at exit>"""
import sys, os
s = open(os.path.join(os.path.dirname(__file__), '..', 'robust', 'main.ts')).read()
old = s[s.index("    const ok = colsOk(a, W, H, cols);"):s.index("    for (let i = 0; i < N; i++) {\n      const m")]
new = """    const ok = colsOk(a, W, H, cols); if (ok && first < 0) first = it;
    let diff = 0; for (let i = 0; i < N; i++) diff += a[i] ^ c[i];
    if (!diff || it >= 30000) return { grid: a, it, ok, first, eq: diff ? -1 : it };
"""
s = s.replace(old, new).replace("  for (let it = 0; ; it++) {", "  let first = -1;\n  for (let it = 0; ; it++) {")
s = s.replace("r.ok ? 'ok' : 'FAIL', 'it=' + r.it, 'work=' + work", "'first=' + r.first, 'eq=' + r.eq, 'end=' + r.ok")
sys.stdout.write(s)
