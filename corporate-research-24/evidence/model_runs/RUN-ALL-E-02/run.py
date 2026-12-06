"""RUN-ALL-E-02: re-analysis of profit-margin lead indicators across specialist contractors and general contractors
(H-XE-02, counterexample K-EXEO-ER-002, branch hypothesis H-VAL-E-007). Full period vs sub-periods vs latest years.
Inputs (copied unchanged): input_margin_panel.csv (= evidence/model_runs/RUN-XE-01/input_margin_panel.csv),
input_exeo_segments.csv (= evidence/model_runs/RUN-EIC-E-01/input_exeo_segments.csv). Usage: python3 run.py"""
import csv, json, math, pathlib
here = pathlib.Path(__file__).parent
rows = list(csv.DictReader(open(here/'input_margin_panel.csv', encoding='utf-8')))
def f(x):
    try: return float(x)
    except: return None
P = {}
for r in rows:
    P.setdefault(r['company'].split('(')[0], {})[int(r['fy'])] = {k: f(r[k]) for k in ('orders', 'completed', 'backlog', 'margin')}
def corr(a, b):
    pts = [(x, y) for x, y in zip(a, b) if x is not None and y is not None]
    n = len(pts)
    if n < 4: return [None, n]
    mx = sum(x for x, _ in pts) / n; my = sum(y for _, y in pts) / n
    sx = math.sqrt(sum((x - mx) ** 2 for x, _ in pts)); sy = math.sqrt(sum((y - my) ** 2 for _, y in pts))
    return [round(sum((x - mx) * (y - my) for x, y in pts) / (sx * sy), 3) if sx and sy else None, n]
def series(co, years):
    d = P[co]; out = {'dm': [], 'og': [], 'og1': [], 'br1': []}
    for t in years:
        if t not in d or t - 1 not in d or t == 2021: continue  # FY2021: revenue-recognition change excluded
        a, b = d[t], d[t - 1]
        out['dm'].append(a['margin'] - b['margin'] if a['margin'] is not None and b['margin'] is not None else None)
        out['og'].append(a['orders'] / b['orders'] - 1 if a['orders'] and b['orders'] else None)
        c = d.get(t - 2)
        out['og1'].append(b['orders'] / c['orders'] - 1 if c and b['orders'] and c['orders'] else None)
        out['br1'].append(b['backlog'] / b['completed'] if b['backlog'] and b['completed'] else None)
    return out
windows = {'full': range(2000, 2030), 'early_le2019': range(2000, 2020), 'late_ge2020': range(2020, 2030), 'excl_latest2_le2023': range(2000, 2024)}
res = {}
for co in ('SANKI', 'TAKASAGO', 'KANDENKO'):
    res[co] = {}
    for w, yrs in windows.items():
        s = series(co, yrs)
        res[co][w] = {'corr_dm_og_t': corr(s['dm'], s['og']), 'corr_dm_og_t-1': corr(s['dm'], s['og1']), 'corr_dm_br_t-1': corr(s['dm'], s['br1'])}
# EXEO urban infrastructure (n=3 changes)
ex = {int(r['fy']): {k: f(v) for k, v in r.items() if k not in ('fy', 'source_id')} for r in csv.DictReader(open(here/'input_exeo_segments.csv', encoding='utf-8'))}
exo = []
cum = 0.0
for t in sorted(ex):
    d = ex[t]
    m = d['urban_profit'] / d['urban_sales'] if d['urban_profit'] and d['urban_sales'] else None
    if d['urban_orders']: cum += d['urban_orders'] - d['urban_sales']
    exo.append({'fy': t, 'margin': round(m, 4) if m else None, 'orders': d['urban_orders'], 'sales': d['urban_sales'], 'backlog_proxy_ratio': round(cum / d['urban_sales'], 3) if d['urban_orders'] else None})
dm = []; og = []; bp1 = []
for i in range(1, len(exo)):
    a, b = exo[i], exo[i - 1]
    if a['orders'] and b['orders']:
        dm.append(a['margin'] - b['margin']); og.append(a['orders'] / b['orders'] - 1); bp1.append(b['backlog_proxy_ratio'])
def corr_small(a, b):
    n = len(a); mx = sum(a) / n; my = sum(b) / n
    sx = math.sqrt(sum((x - mx) ** 2 for x in a)); sy = math.sqrt(sum((y - my) ** 2 for y in b))
    return [round(sum((x - mx) * (y - my) for x, y in zip(a, b)) / (sx * sy), 3), n]
res['EXEO_urban'] = {'table': exo, 'corr_dm_og_t': corr_small(dm, og), 'corr_dm_backlogproxy_t-1': corr_small(dm, bp1), 'note': 'n=3; not statistically informative'}
# Phase comparison: general contractors vs specialists (H-XE-02 falsifier: same direction & similar size in >=2 phases)
def chg(co, a, b):
    d = P.get(co, {})
    return round((d[b]['margin'] - d[a]['margin']) * 100, 2) if a in d and b in d and d[a]['margin'] is not None and d[b]['margin'] is not None else None
GC = ['KAJIMA', 'TAISEI', 'OBAYASHI', 'TAKENAKA']; SP = ['TAKASAGO', 'SANKI', 'KANDENKO', 'DAIDAN']
phases = {'2019->2023': (2019, 2023), '2022->2025': (2022, 2025), '2022->2024': (2022, 2024)}
ph = {}
for name, (a, b) in phases.items():
    g = {c: chg(c, a, b) for c in GC}; s = {c: chg(c, a, b) for c in SP}
    gv = [v for v in g.values() if v is not None]; sv = [v for v in s.values() if v is not None]
    med = lambda v: sorted(v)[len(v) // 2] if v else None
    same_dir = bool(gv and sv) and ((all(x > 0 for x in gv) and all(x > 0 for x in sv)) or (all(x < 0 for x in gv) and all(x < 0 for x in sv)))
    ratio = round(med(gv) / med(sv), 2) if gv and sv and med(sv) else None
    ph[name] = {'gc_pt': g, 'specialist_pt': s, 'all_same_direction': same_dir, 'median_ratio_gc_over_sp': ratio,
                'same_direction_and_similar_size(0.5<=ratio<=2)': bool(same_dir and ratio is not None and 0.5 <= ratio <= 2)}
res['phases'] = ph
res['margin_definition_warning'] = 'TAKASAGO/SANKI: parent gross margin on completed works; KANDENKO and GCs: consolidated ordinary margin; DAIDAN: consolidated gross margin. Levels not comparable; only changes are compared.'
json.dump(res, open(here/'output.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(here/'output.txt', 'w', encoding='utf-8') as fo:
    for k, v in res.items(): fo.write(k + ' ' + json.dumps(v, ensure_ascii=False) + '\n')
print(open(here/'output.txt', encoding='utf-8').read())
