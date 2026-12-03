#!/usr/bin/env python3
"""Deterministic variant list for lab/dnc.cpp (seed 20261203). Prints 'id<TAB>parent<TAB>config' lines."""
import random
R = random.Random(20261203)
out = []
def add(parent, cfg): out.append((f'V{len(out):03d}', parent, cfg))
f = lambda v: f'{v:.4g}'
for a in (0.4, 0.5, 0.6, 0.7, 0.8, 0.9):                        # fine (alpha, gamma/alpha) neighbourhood
    for r in (1.2, 1.3, 1.4, 1.5, 1.6, 1.8): add('grid', f'alpha={f(a)} gamma={f(a*r)}')
BASES = {'B1': (0.5, 0.75), 'B2': (0.7, 1.05), 'B3': (0.35, 0.7)}  # best three of sweep2
def sw(g):
    return {
     'theta':  [f'theta={t}' for t in (0.1, 0.25, 0.5, -0.2)],
     'leak':   [f'leak={t}' for t in (0.002, 0.005, 0.01)],
     'hdecay': [f'hdecay={t}' for t in (10, 50, 200)],
     'period': [f'period={p} damp={d}' for p, d in ((50, 0.5), (100, 0.7), (200, 0.5), (500, 0.3))],
     'modg':   ['modp=0.618 modq=1 modamp=0.3', 'modp=0.618 modq=1 modamp=0.6', 'modp=81 modq=2.2 modamp=0.5', 'modp=7 modq=11 modamp=0.5'],
     'moda':   ['modp=0.618 modq=1 modamp=0.3 modt=1', 'modp=81 modq=2.2 modamp=0.5 modt=1', 'modp=0.618 modq=1 modamp=0.3 modt=2'],
     'parity': ['parity=1'],
     'wconf':  [f'wconf={t}' for t in (1, 3, 10)],
     'asym':   [f'ga={f(g*u)} gc={f(g*v)}' for u, v in ((1.2, 0.8), (0.8, 1.2), (1.4, 0.6), (0.6, 1.4))],
     'sched':  ['sched=2000 alpha2=A07 gamma2=G07', 'sched=2000 gamma2=G115', 'sched=3000 gamma2=G085', 'sched=1000 alpha2=A13 gamma2=G13'],
    }
for b, (a, g) in BASES.items():
    for name, lst in sw(g).items():
        for s in lst:
            s = s.replace('A07', f(a*0.7)).replace('G07', f(g*0.7)).replace('G115', f(g*1.15)).replace('G085', f(g*0.85)).replace('A13', f(a*1.3)).replace('G13', f(g*1.3))
            add(f'{b}+{name}', f'alpha={f(a)} gamma={f(g)} {s}')
    add(f'{b}+parity', f'alpha={f(a*1.5)} gamma={f(g*1.5)} parity=1')
for k in range(48):                                              # random multi-switch combinations
    a = R.choice((0.4, 0.5, 0.6, 0.7)); g = round(a * R.choice((1.3, 1.4, 1.5, 1.6)), 4)
    names = R.sample(['theta', 'leak', 'hdecay', 'period', 'modg', 'moda', 'parity', 'wconf', 'asym', 'sched'], R.choice((2, 2, 3)))
    if 'modg' in names and 'moda' in names: names.remove('moda')
    if 'leak' in names and 'hdecay' in names: names.remove('hdecay')
    parts = []
    for n in names:
        s = R.choice(sw(g)[n])
        s = s.replace('A07', f(a*0.7)).replace('G07', f(g*0.7)).replace('G115', f(g*1.15)).replace('G085', f(g*0.85)).replace('A13', f(a*1.3)).replace('G13', f(g*1.3))
        parts.append(s)
    add('rand:' + '+'.join(names), f'alpha={f(a)} gamma={f(g)} ' + ' '.join(parts))
for i, p, c in out: print(f'{i}\t{p}\t{c}')
