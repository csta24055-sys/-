#!/usr/bin/env python3
"""cmp_summary.py <out_dir> : reads cmp_iters_<id>.csv (sid,idx,tier,seed,solved,iters,config) -> cmp_summary.csv.
Set model: each cmp set's 2 mid (idx 5-6) + 4 large (idx 7-10) puzzles run in idx order, each until solved, sharing
one budget B of large-equivalent iterations (mid iteration = 0.45). Unsolved within the 20000 cap = set failure.
p_set_actual uses the real 50 sets x 2 seeds; p_set_resampled draws 20000 synthetic sets (2 mid + 4 large, seeded)."""
import csv, glob, os, random, sys
D = sys.argv[1]; CUTS = (3000, 6000, 10000, 15000, 20000); BUD = (40000, 60000, 80000); MIDC = 0.45
rows = []
for f in sorted(glob.glob(os.path.join(D, 'cmp_iters_*.csv'))):
    cid = os.path.basename(f)[10:-4]; R = list(csv.DictReader(open(f)))
    if not R: continue
    cost = lambda r: (int(r['iters']) if r['solved'] == '1' else float('inf')) * (MIDC if r['tier'] == 'mid' else 1)
    out = {'id': cid, 'config': R[0]['config']}
    for t in ('large', 'mid'):
        T = [r for r in R if r['tier'] == t]; out[f'{t}_n'] = len(T)
        for c in CUTS: out[f'{t}_le{c}'] = round(sum(r['solved'] == '1' and int(r['iters']) <= c for r in T) / len(T), 4)
    sets = {}
    for r in R: sets.setdefault((r['sid'], r['seed']), []).append(r)
    rng = random.Random(7); L = [r for r in R if r['tier'] == 'large']; M = [r for r in R if r['tier'] == 'mid']
    synth = [rng.sample(M, 2) + rng.sample(L, 4) for _ in range(20000)]
    for B in BUD:
        ok = [sum(cost(r) for r in s) <= B for s in sets.values() if len(s) == 6]
        out[f'p_set_actual_B{B}'] = round(sum(ok) / len(ok), 4); out[f'n_sets'] = len(ok)
        out[f'p_set_resampled_B{B}'] = round(sum(sum(cost(r) for r in s) <= B for s in synth) / len(synth), 4)
    rows.append(out)
rows.sort(key=lambda o: -o['p_set_resampled_B60000'])
with open(os.path.join(D, 'cmp_summary.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
for o in rows: print(o['id'], o['large_le6000'], o['large_le10000'], o['large_le20000'], o['mid_le6000'], o['p_set_actual_B60000'], o['p_set_resampled_B60000'])
