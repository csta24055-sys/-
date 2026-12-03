#!/usr/bin/env python3
"""World driver: W0 classification, cached parallel execution, independent verification, aggregation.

Ordinary program only (no AI calls). A "world" is 15 axis levels; the engine implements every level (lab/AXIS_IMPL.md).
  worlds.py w0     <worlds.jsonl>                      -> out/W0_STATUS.csv
  worlds.py run    <worlds.jsonl> <stage> [k=v ...]    -> appends out/cache.jsonl (keyed by canonical world+bundle+params)
  worlds.py table  <worlds.jsonl> <stage> [k=v ...]    -> prints per-world rows as CSV to stdout
Environment: LABDATA (bundle root), ENGINE (binary).
"""
import csv, hashlib, json, os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / 'out'; OUT.mkdir(exist_ok=True)
AX = ['variables', 'coupling', 'line', 'objective', 'relaxation', 'update', 'information', 'initial', 'search',
      'geometry', 'constraints', 'budget', 'restart', 'precision', 'decomposition']
VAR, CPL, LIN, OBJ, RLX, UPD, INF, INI, SRC, GEO, CON, BUD, RST, PRC, DEC = range(15)
ENGINE = os.environ.get('ENGINE', ''); LABDATA = os.environ.get('LABDATA', '')
IMPL = hashlib.sha256((HERE / 'engine.cpp').read_bytes()).hexdigest()[:16]


def classify(lv):
    """Mechanical W0 check. Returns (status, canonical_levels, reasons)."""
    c = list(lv); why = []; status = 'RUNNABLE'
    if c[CPL] == 1 and c[CON] == 1:
        return 'REJECTED', c, ['independent lines AND one direction only: reduces to a single row DP, measures nothing beyond CPL=1']
    if c[OBJ] == 0:
        if c[RLX] in (2, 3):
            why.append('legality objective has uniform weights: temperature/count stage is void -> RLX mapped (2->1, 3->0)'); c[RLX] = 1 if c[RLX] == 2 else 0
        for a in (VAR, CPL, UPD, INI, RST, PRC):
            if c[a]:
                why.append(f'{AX[a]} is inert when the line operator ignores the soft state (OBJ=legality) -> 0'); c[a] = 0
    if c[RLX] in (1, 2) and c[LIN]:
        why.append('line representation only switches the min-plus kernel; marginal worlds share one kernel -> LIN=0'); c[LIN] = 0
    if c[CPL] == 1 and c[UPD]:
        why.append('update rule is inert without coupling -> UPD=0'); c[UPD] = 0
    if c[VAR] in (0, 3) and c[PRC] in (1, 2):
        why.append('binary state is already exactly representable: fixed-point/quantised precision inert -> PRC=0'); c[PRC] = 0
    diag = []
    if c[INF] == 1: diag.append('oracle bias (planted grid)')
    if c[INI] == 3: diag.append('oracle initial state')
    if c[BUD] == 1: diag.append('unlimited budget (8x)')
    if c[CON] == 1: diag.append('columns unconstrained')
    if c[CPL] == 1: diag.append('rows/columns never exchange')
    if diag: status = 'DIAGNOSTIC'; why.append('diagnostic only, not transferable as is: ' + ', '.join(diag))
    if c[GEO]: why.append('off-distribution geometry: scored separately from the official distribution')
    if c != list(lv) and status == 'RUNNABLE': status = 'MAPPED'
    elif c != list(lv): status += '+MAPPED'
    return status, c, why


def bundle_for(stage, geo):
    return os.path.join(LABDATA, f'{stage}_g{geo}', 'bundle.txt')


def clue_of(cells):
    out, run = [], 0
    for v in cells:
        if v: run += 1
        elif run: out.append(run); run = 0
    if run: out.append(run)
    return out


_bundles = {}
def load_bundle(path):
    if path in _bundles: return _bundles[path]
    d = {}; lines = open(path).read().split('\n'); i = 0
    while i < len(lines) and lines[i].startswith('P '):
        _, sid, idx, W, H, ls = lines[i].split(); W = int(W); H = int(H); i += 1
        cl = [[int(v) for v in lines[i + k].split() if v != '0'] for k in range(W + H)]
        d[(sid, int(idx))] = (W, H, cl); i += W + H + H
    _bundles[path] = d
    return d


def verify_sol(bundle, solpath):
    """Independent verifier: recompute every row and column clue from the dumped grids (never trusts the engine)."""
    ok = set(); b = load_bundle(bundle)
    if not os.path.exists(solpath): return ok
    lines = open(solpath).read().split('\n'); i = 0
    while i < len(lines) and lines[i].startswith('S '):
        _, sid, idx, W, H = lines[i].split(); W = int(W); H = int(H); g = lines[i + 1:i + 1 + H]; i += 1 + H
        w, h, cl = b[(sid, int(idx))]
        if (w, h) != (W, H) or any(len(r) != W or set(r) - set('#.') for r in g): continue
        rows = [clue_of([ch == '#' for ch in r]) for r in g]
        cols = [clue_of([g[y][x] == '#' for y in range(H)]) for x in range(W)]
        if rows + cols == cl: ok.add((sid, int(idx)))
    return ok


def key_of(canon, stage, params):
    return ''.join(map(str, canon)) + '|' + stage + '|' + ','.join(f'{k}={v}' for k, v in sorted(params.items())) + '|' + IMPL


def run_one(job):
    canon, stage, params, timeout = job
    digits = ''.join(map(str, canon)); bundle = bundle_for(stage, canon[GEO])
    sol = f'/tmp/sol_{os.getpid()}_{digits}_{stage}.txt'
    cmd = [ENGINE, bundle, digits, f'sol={sol}'] + [f'{k}={v}' for k, v in sorted(params.items())]
    t0 = time.time(); rec = {'key': key_of(canon, stage, params), 'digits': digits, 'stage': stage, 'params': params, 'impl': IMPL}
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        rows = [l.split() for l in p.stdout.split('\n') if l.startswith('R ')]
        ver = verify_sol(bundle, sol)
        rec.update(status='OK' if p.returncode == 0 and rows else 'CRASH', rc=p.returncode,
                   rows=[[r[1], int(r[2]), int(r[3]), int(r[4]), int(r[5]), int(r[6]), int(r[7]), float(r[8]), int(r[9]), int(r[10]), int(r[11]), float(r[12]),
                          1 if (r[1], int(r[2])) in ver else 0] for r in rows])
    except subprocess.TimeoutExpired:
        rec.update(status='TIMEOUT', rows=[])
    if os.path.exists(sol): os.remove(sol)
    rec['wall'] = round(time.time() - t0, 2)
    return rec


def load_cache():
    c = {}; f = OUT / 'cache.jsonl'
    if f.exists():
        for l in open(f):
            r = json.loads(l); c[r['key']] = r
    return c


def summarize(rec):
    """rows: sid idx W H solved relaxed phase ops iters restarts bad ms verified. Score uses the INDEPENDENT verifier."""
    rows = rec.get('rows', []); n = len(rows)
    if not n: return dict(n=0, solved=0, small=0, mid=0, large=0, sets=0, ops=0, cpu=0, mism=0, relaxed=0, bad=0)
    tier = lambda r: 'small' if r[1] <= 4 else 'mid' if r[1] <= 6 else 'large'
    s = dict(n=n, solved=sum(r[12] for r in rows), ops=sum(r[7] for r in rows) / n, cpu=sum(r[11] for r in rows) / 1000,
             mism=sum(1 for r in rows if r[4] != r[12]), relaxed=sum(r[5] for r in rows), bad=sum(max(r[10], 0) for r in rows if not r[12]) / max(1, sum(1 for r in rows if not r[12])))
    for t in ('small', 'mid', 'large'): s[t] = sum(r[12] for r in rows if tier(r) == t)
    by = {}
    for r in rows: by.setdefault(r[0], []).append(r[12])
    s['sets'] = sum(1 for v in by.values() if all(v))
    return s


def main():
    cmd, wfile = sys.argv[1], sys.argv[2]
    worlds = [json.loads(l) for l in open(wfile)]
    if cmd == 'w0':
        with open(OUT / 'W0_STATUS.csv', 'w', newline='') as f:
            w = csv.writer(f); w.writerow(['world_id', 'levels', 'status', 'canonical', 'reasons']); cnt = {}; canon = set()
            for x in worlds:
                st, c, why = classify(x['level_indices']); cnt[st] = cnt.get(st, 0) + 1
                if st != 'REJECTED': canon.add(tuple(c))
                w.writerow([x['world_id'], ''.join(map(str, x['level_indices'])), st, ''.join(map(str, c)), ' ; '.join(why)])
        print(json.dumps(cnt), 'distinct canonical runnable worlds:', len(canon)); return
    stage = sys.argv[3]; params = dict(a.split('=') for a in sys.argv[4:]); timeout = float(params.pop('timeout', 900)); jobsN = int(params.pop('jobs', 4))
    cache = load_cache()
    if cmd == 'run':
        todo = {}
        for x in worlds:
            st, c, _ = classify(x['level_indices'])
            if st == 'REJECTED': continue
            k = key_of(c, stage, params)
            if k not in cache: todo[k] = (c, stage, params, timeout)
        print(f'{len(todo)} canonical runs to execute ({len(worlds)} worlds, impl {IMPL})', flush=True)
        done = 0; t0 = time.time()
        with ThreadPoolExecutor(jobsN) as ex, open(OUT / 'cache.jsonl', 'a') as f:
            for rec in ex.map(run_one, todo.values()):
                f.write(json.dumps(rec) + '\n'); f.flush(); done += 1
                if done % 50 == 0: print(f'  {done}/{len(todo)} {time.time() - t0:.0f}s', flush=True)
        print('done', done, f'{time.time() - t0:.0f}s'); return
    if cmd == 'table':
        w = csv.writer(sys.stdout)
        w.writerow(['world_id', 'parent_id', 'depth', 'axes', 'changed_axes', 'canonical', 'w0_status', 'implementation_hash', 'validity', 'seed_set', 'score', 'n',
                    'small', 'mid', 'large', 'sets_perfect', 'mean_ops', 'cpu_s', 'failures', 'mean_bad_lines_unsolved', 'engine_vs_verifier_mismatch', 'run_status', 'transfer_status', 'reason'])
        for x in worlds:
            lv = x['level_indices']; st, c, why = classify(lv); base = x.get('base_levels') or [0] * 15
            ch = '+'.join(AX[i] for i in range(15) if lv[i] != base[i])
            if st == 'REJECTED':
                w.writerow([x['world_id'], x.get('parent_id'), x.get('depth', 0), ''.join(map(str, lv)), ch, '', st, IMPL, '', '', '', '', '', '', '', '', '', '', '', '', '', 'NOT_RUN', 'REJECTED', ' ; '.join(why)]); continue
            rec = cache.get(key_of(c, stage, params))
            if not rec:
                w.writerow([x['world_id'], x.get('parent_id'), x.get('depth', 0), ''.join(map(str, lv)), ch, ''.join(map(str, c)), st, IMPL, '', '', '', '', '', '', '', '', '', '', '', '', '', 'NOT_RUN', '', ' ; '.join(why)]); continue
            s = summarize(rec)
            tr = 'DIAGNOSTIC_ONLY' if 'DIAGNOSTIC' in st else 'OFF_DISTRIBUTION' if c[GEO] else 'LAB_ONLY'
            w.writerow([x['world_id'], x.get('parent_id'), x.get('depth', 0), ''.join(map(str, lv)), ch, ''.join(map(str, c)), st, IMPL, 'verified' if s['mism'] == 0 else 'MISMATCH',
                        f'{stage}_g{c[GEO]}', f"{s['solved'] / max(1, s['n']):.4f}", s['n'], s['small'], s['mid'], s['large'], s['sets'], f"{s['ops']:.0f}", f"{s['cpu']:.1f}",
                        s['n'] - s['solved'], f"{s['bad']:.1f}", s['mism'], rec['status'], tr, ' ; '.join(why)])


if __name__ == '__main__':
    main()
