"""RUN-KANDENKO-ER-01: re-test of H-EIC-E-11 after K-XE-006 with a margin definition aligned to HVC
(parent completed-works gross margin) and check of H-XE-02 lag structure. No network. python3 run.py"""
import csv, json, math, os
D = os.path.dirname(os.path.abspath(__file__))
gm = {int(r['fy']): r for r in csv.DictReader(open(os.path.join(D, 'input_gross_margin.csv'), encoding='utf-8'))}
iw = {int(r['fy']): r for r in csv.DictReader(open(os.path.join(D, 'input_kandenko_iw_from_RUN-EIC-E-01.csv'), encoding='utf-8'))}
def pearson(x, y):
    p = [(a, b) for a, b in zip(x, y) if a is not None and b is not None]
    n = len(p)
    if n < 3: return None, n
    mx = sum(a for a, _ in p) / n; my = sum(b for _, b in p) / n
    sx = math.sqrt(sum((a - mx) ** 2 for a, _ in p)); sy = math.sqrt(sum((b - my) ** 2 for _, b in p))
    return (round(sum((a - mx) * (b - my) for a, b in p) / (sx * sy), 3) if sx and sy else None), n
def rank(v):
    s = sorted((x, i) for i, x in enumerate(v)); r = [0] * len(v)
    for k, (_, i) in enumerate(s): r[i] = k + 1
    return r
def spearman(x, y):
    p = [(a, b) for a, b in zip(x, y) if a is not None and b is not None]
    if len(p) < 3: return None, len(p)
    return pearson(rank([a for a, _ in p]), rank([b for _, b in p]))
yrs = sorted(gm)
rows = []
for y in yrs:
    g = gm[y]; w = iw[y]
    pm = float(g['parent_gross_profit']) / float(g['parent_completed_sales'])
    cm = float(g['cons_gross_profit']) / float(g['cons_completed_sales'])
    om = float(w['cons_ordinary_profit']) / float(w['cons_sales'])
    br = float(w['iw_carry_out']) / float(w['iw_completed'])
    rows.append(dict(fy=y, parent_gm=pm, cons_gm=cm, cons_om=om, backlog_ratio=br, orders=float(w['iw_orders'])))
by = {r['fy']: r for r in rows}
excl = {2021}  # revenue-recognition change (C-EIC-E-004)
out = []
for y in yrs:
    r = by[y]; p = by.get(y - 1); pp = by.get(y - 2); ppp = by.get(y - 3)
    ok = p is not None and y not in excl
    d = dict(fy=y, parent_gm_pct=round(100 * r['parent_gm'], 2), cons_gm_pct=round(100 * r['cons_gm'], 2),
             cons_om_pct=round(100 * r['cons_om'], 2), backlog_ratio=round(r['backlog_ratio'], 3))
    d['d_parent_gm_pt'] = round(100 * (r['parent_gm'] - p['parent_gm']), 2) if ok else None
    d['d_cons_gm_pt'] = round(100 * (r['cons_gm'] - p['cons_gm']), 2) if ok else None
    d['order_growth'] = round(r['orders'] / p['orders'] - 1, 4) if ok else None
    d['backlog_ratio_t-1'] = round(p['backlog_ratio'], 3) if p else None
    d['d_backlog_ratio_t-1'] = round(p['backlog_ratio'] - pp['backlog_ratio'], 3) if (p and pp) else None
    d['d_backlog_ratio_t-2'] = round(pp['backlog_ratio'] - ppp['backlog_ratio'], 3) if (pp and ppp) else None
    out.append(d)
with open(os.path.join(D, 'output_panel.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
res = {}
for m in ['d_parent_gm_pt', 'd_cons_gm_pt']:
    y_ = [d[m] for d in out]
    res[m] = {k: {'pearson': pearson([d[k] for d in out], y_), 'spearman': spearman([d[k] for d in out], y_)}
              for k in ['order_growth', 'backlog_ratio_t-1', 'd_backlog_ratio_t-1', 'd_backlog_ratio_t-2']}
res['parent_gm_change_2022_to_2025_pt'] = round(by[2025]['parent_gm'] * 100 - by[2022]['parent_gm'] * 100, 2)
res['parent_gm_change_2019_to_2023_pt'] = round(by[2023]['parent_gm'] * 100 - by[2019]['parent_gm'] * 100, 2)
res['h1_fy2026_note'] = 'H1 FY2026 (S-KANDENKO-ER-002): consolidated ordinary margin 12.81% vs 11.43% in H1 FY2025; equipment-segment orders +12.4%, completed +3.3% (not used in correlations).'
json.dump(res, open(os.path.join(D, 'output.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
for d in out: print(d)
