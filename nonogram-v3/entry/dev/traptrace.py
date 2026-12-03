#!/usr/bin/env python3
"""Diagnostic copy of entry/robust/main.ts that prints, every 500 sweeps, how far the state is from a solution:
violated columns of the row copy a, cells where a != c, and how many cells of `a` changed since the last print.
Used to look at puzzles that stay unsolved (trap or slow drift?).  python3 entry/dev/traptrace.py > t.ts"""
import sys, os
s = open(os.path.join(os.path.dirname(__file__), '..', 'robust', 'main.ts')).read()
s = s.replace("    const ok = colsOk(a, W, H, cols);", """    const ok = colsOk(a, W, H, cols);
    if (it % 500 === 0) { let bad = 0, diff = 0, ch = 0;
      for (let q = 0; q < W; q++) bad += !colsOk(a.subarray(0), W, H, cols.map((cl, j) => j === q ? cl : null)) ? 0 : 0;
      for (let q = 0; q < W; q++) { const cl = cols[q]; let j = 0, run = 0, good = true; for (let t = 0, i = q; t <= H; t++, i += W) { if (t < H && a[i]) run++; else if (run) { if (cl[j++] !== run) good = false; run = 0; } } if (j !== cl.length) good = false; bad += !good; }
      for (let i = 0; i < N; i++) { diff += a[i] ^ c[i]; ch += a[i] ^ (prev[i] || 0); prev[i] = a[i]; }
      console.error('T', it, 'badcols=' + bad, 'a!=c=' + diff, 'changed=' + ch); }""")
s = s.replace("let work = 0;", "let work = 0; const prev = [];")
s = s.replace("j === q ? cl : null)) ? 0 : 0;", "cl)) ? 0 : 0;")
sys.stdout.write(s)
