#!/usr/bin/env python3
"""Read the per-puzzle matrices written by lab/rules_matrix.sh and report, per rule and per pair of rules:
unsolved puzzles, overlap of the unsolved sets, and how many puzzles a two-rule portfolio (rule A for K sweeps,
then rule B from a fresh start) would leave unsolved within a total sweep cap.
  python3 lab/rules_portfolio.py <dir> [cap=30000] [switch=6000]"""
import sys, os, itertools
d = sys.argv[1]; kv = dict(a.split('=') for a in sys.argv[2:]); cap = int(kv.get('cap', 30000)); sw = int(kv.get('switch', 6000))
R = {}
for f in sorted(os.listdir(d)):
    if not f.endswith('.txt'): continue
    m = {}
    for l in open(os.path.join(d, f)):
        p = l.split()
        if p and p[0] == 'D': m[(p[1], p[2])] = int(p[6]) if p[5] == '1' else None
    R[f[:-4]] = m
keys = sorted(next(iter(R.values())))
large = [k for k in keys if int(k[1]) >= 7]
print(f'puzzles {len(keys)} (large {len(large)}), cap {cap}')
for n, m in R.items():
    it = sorted(v for k, v in m.items() if v is not None and int(k[1]) >= 7)
    uns = [k for k in keys if m[k] is None or m[k] > cap]
    print(f'{n:16s} unsolved {len(uns):3d} (large {sum(int(k[1])>=7 for k in uns):3d})  large median {it[len(it)//2]}  solved<=2000/6000/10000: ' +
          '/'.join(f'{sum(v<=c for v in it)/len(large):.3f}' for c in (2000, 6000, 10000)))
print(f'\npair overlap of unsolved sets and portfolio (A for {sw} sweeps then B, total cap {cap}):')
names = list(R)
for a, b in itertools.permutations(names, 2):
    ua = {k for k in keys if R[a][k] is None}; ub = {k for k in keys if R[b][k] is None}
    left = sum(1 for k in keys if not ((R[a][k] is not None and R[a][k] <= sw) or (R[b][k] is not None and R[b][k] <= cap - sw)))
    if a < b: print(f'  {a:16s} {b:16s} both-unsolved {len(ua & ub):3d}', end='')
    else: print(f'  {a:16s} {b:16s}                  ', end='')
    print(f'   portfolio A->B leaves {left}')
allu = set(keys)
for n in names: allu &= {k for k in keys if R[n][k] is None}
print('\nunsolved under every rule:', sorted(allu))
