#!/usr/bin/env python3
"""Aggregate cached world runs: top worlds, per-axis main effects, pair interactions. Usage: analyze.py <stage> k=v.. [top=N]"""
import json, sys, itertools, collections
sys.path.insert(0, __import__('os').path.dirname(__file__))
import worlds as W
stage = sys.argv[1]; params = dict(a.split('=') for a in sys.argv[2:]); top = int(params.pop('top', 25)); mode = params.pop('mode', 'all')
cache = W.load_cache(); recs = []
for r in cache.values():
    if r['stage'] != stage or r['params'] != params or r['impl'] != W.IMPL or r['status'] != 'OK': continue
    lv = [int(ch) for ch in r['digits']]; s = W.summarize(r); s['lv'] = lv; s['digits'] = r['digits']; s['wall'] = r['wall']; recs.append(s)
print(f'{len(recs)} canonical runs for stage={stage} {params} impl={W.IMPL}')
diag = lambda lv: lv[W.INF] == 1 or lv[W.INI] == 3 or lv[W.BUD] == 1 or lv[W.CON] == 1 or lv[W.CPL] == 1
real = [s for s in recs if not diag(s['lv']) and s['lv'][W.GEO] == 0]
print(f'non-diagnostic official-geometry runs: {len(real)}; total cpu {sum(s["cpu"] for s in recs)/3600:.2f} h')
if mode in ('all', 'top'):
    print('--- top worlds (official geometry, non-diagnostic): digits solved/n small mid large sets ops/puzzle cpu')
    for s in sorted(real, key=lambda s: (-s['solved'], s['ops']))[:top]:
        print(f"{s['digits']} {s['solved']}/{s['n']} {s['small']} {s['mid']} {s['large']} sets={s['sets']} ops={s['ops']:.2e} cpu={s['cpu']:.1f}")
if mode in ('all', 'main'):
    print('--- main effects: mean solved fraction by axis level (official, non-diagnostic) [count]')
    for a in range(15):
        if a == W.GEO: continue
        row = []
        for v in range(4):
            g = [s['solved'] / s['n'] for s in real if s['lv'][a] == v]
            row.append(f'{sum(g)/len(g):.3f}[{len(g)}]' if g else '  -  ')
        print(f'{W.AX[a]:14s}', ' '.join(row))
    print('--- large-tier solved fraction by axis level')
    for a in range(15):
        if a == W.GEO: continue
        row = []
        for v in range(4):
            g = [s['large'] / (0.4 * s['n']) for s in real if s['lv'][a] == v]
            row.append(f'{sum(g)/len(g):.3f}' if g else '  -  ')
        print(f'{W.AX[a]:14s}', ' '.join(row))
if mode in ('all', 'geo'):
    print('--- geometry (all non-diagnostic): mean solved fraction')
    for v in range(4):
        g = [s['solved'] / s['n'] for s in recs if not diag(s['lv']) and s['lv'][W.GEO] == v]
        print(f'geo{v}: {sum(g)/max(1,len(g)):.3f} [{len(g)}]')
    print('--- diagnostics: mean solved fraction with the diagnostic switch on vs off (official geometry)')
    off0 = [s for s in recs if s['lv'][W.GEO] == 0]
    for name, f in [('oracle bias INF=1', lambda l: l[W.INF] == 1), ('oracle init INI=3', lambda l: l[W.INI] == 3), ('unlimited BUD=1', lambda l: l[W.BUD] == 1), ('rows only CON=1', lambda l: l[W.CON] == 1), ('independent CPL=1', lambda l: l[W.CPL] == 1)]:
        on = [s['solved'] / s['n'] for s in off0 if f(s['lv'])]; of = [s['solved'] / s['n'] for s in off0 if not f(s['lv'])]
        print(f'{name:20s} on={sum(on)/max(1,len(on)):.3f}[{len(on)}] off={sum(of)/max(1,len(of)):.3f}[{len(of)}]')
if mode in ('all', 'pairs'):
    print('--- strongest pair interactions (official, non-diag): mean solved of pair-state minus additive expectation, n>=4')
    mean = sum(s['solved'] / s['n'] for s in real) / max(1, len(real)); eff = {}
    for a in range(15):
        for v in range(4):
            g = [s['solved'] / s['n'] for s in real if s['lv'][a] == v]
            eff[(a, v)] = (sum(g) / len(g) - mean) if g else 0
    out = []
    for a, b in itertools.combinations([i for i in range(15) if i != W.GEO], 2):
        for v in range(4):
            for u in range(4):
                g = [s['solved'] / s['n'] for s in real if s['lv'][a] == v and s['lv'][b] == u]
                if len(g) >= 4: out.append((sum(g) / len(g) - (mean + eff[(a, v)] + eff[(b, u)]), len(g), sum(g) / len(g), f'{W.AX[a]}={v} x {W.AX[b]}={u}'))
    out.sort()
    for o in out[-12:][::-1] + out[:8]: print(f'{o[0]:+.3f} n={o[1]} mean={o[2]:.3f} {o[3]}')
