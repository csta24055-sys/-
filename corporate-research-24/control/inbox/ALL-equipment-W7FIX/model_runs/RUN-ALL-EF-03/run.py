"""RUN-ALL-EF-03 (ALL-equipment-W7FIX): split the yearly change of Scope1 into an activity term and an intensity term,
dln(Scope1) = dln(A) + dln(Scope1/A), with A = Kajima parent completed construction revenue (C-KAJIMA-EF-001), Takenaka parent floor
area, Obayashi consolidated net sales; site fuel is treated as a component of Scope1 (not as activity). Re-counts the +-5% events
with the re-coded disclosed-event table. Usage: python3 run.py"""
import csv, json, math, pathlib
here = pathlib.Path(__file__).parent
def load(n): return list(csv.DictReader(open(here/n, encoding='utf-8')))
def f(x): return float(x) if x not in ('', None) else None
def corr(a, b):
    n = len(a); ma, mb = sum(a)/n, sum(b)/n
    sa = math.sqrt(sum((x-ma)**2 for x in a)); sb = math.sqrt(sum((y-mb)**2 for y in b))
    return round(sum((x-ma)*(y-mb) for x, y in zip(a, b))/(sa*sb), 3) if sa and sb else None
kc = {int(r['fy']): f(r['parent_construction_completed_100m_jpy']) for r in load('input_kajima_completed.csv')}
series = {}
series['KAJIMA'] = {int(r['fy']): {'s1': f(r['group_scope1_10kt']), 's12': f(r['group_scope1_10kt']) + f(r['group_scope2_10kt']), 'fuel': f(r['parent_site_fossil_10kMWh']), 'A': kc[int(r['fy'])], 'A_name': 'parent completed construction revenue'} for r in load('input_kajima.csv')}
series['TAKENAKA'] = {int(r['year']): {'s1': f(r['scope1_group_t']), 's12': f(r['scope1_group_t']) + f(r['scope2_location_group_t']), 'fuel': f(r['single_diesel_km3']), 'A': f(r['single_floor_area_kM2']), 'A_name': 'parent floor area'} for r in load('input_takenaka.csv') if r['scope1_group_t']}
series['OBAYASHI'] = {int(r['fy']): {'s1': f(r['cons_scope1_kt']), 's12': f(r['cons_scope1_kt']) + f(r['cons_scope2_kt']), 'fuel': f(r['parent_diesel_kkl']), 'A': f(r['cons_net_sales_mjpy']), 'A_name': 'consolidated net sales'} for r in load('input_obayashi.csv')}
EV = {(r['company'], int(r['fy'])): r for r in load('input_events_ef.csv')}
rows = []; out = {}
for co, s in series.items():
    ys = sorted(s); dS = []; dA = []
    for y0, y1 in zip(ys, ys[1:]):
        a, b = s[y0], s[y1]
        d = {'company': co, 'fy': y1, 'd_s12_pct': round((b['s12']/a['s12']-1)*100, 1), 'dln_s1': round(math.log(b['s1']/a['s1']), 3),
             'dln_A': round(math.log(b['A']/a['A']), 3), 'dln_s1_per_A': round(math.log(b['s1']/a['s1']) - math.log(b['A']/a['A']), 3),
             'dln_fuel': round(math.log(b['fuel']/a['fuel']), 3), 'dln_fuel_per_A': round(math.log(b['fuel']/a['fuel']) - math.log(b['A']/a['A']), 3)}
        d['gt5pct'] = abs(d['d_s12_pct']) > 5
        d['activity_same_sign'] = (d['dln_A'] > 0) == (d['dln_s1'] > 0)
        d['activity_term_dominant'] = d['activity_same_sign'] and abs(d['dln_A']) > abs(d['dln_s1_per_A'])
        e = EV.get((co, y1)) or {}
        d['event_w7'] = e.get('disclosed_event_same_year'); d['event_effective_ef'] = e.get('effective_on_computed_value')
        rows.append(d); dS.append(d['dln_s1']); dA.append(d['dln_A'])
    out[co] = {'activity': s[ys[0]]['A_name'], 'corr_dln_s1_vs_A': [corr(dS, dA), len(dS)]}
g = [d for d in rows if d['gt5pct']]
out['events_gt5pct'] = [{k: d[k] for k in ('company', 'fy', 'd_s12_pct', 'dln_s1', 'dln_A', 'dln_s1_per_A', 'dln_fuel_per_A', 'activity_same_sign', 'activity_term_dominant', 'event_w7', 'event_effective_ef')} for d in g]
out['pooled'] = {'n_gt5pct': len(g), 'activity_same_sign': sum(d['activity_same_sign'] for d in g), 'activity_term_dominant': sum(d['activity_term_dominant'] for d in g),
                 'intensity_term_larger_abs': sum(abs(d['dln_s1_per_A']) > abs(d['dln_A']) for d in g),
                 'events_w7_yes': sum((d['event_w7'] or '').startswith('yes') for d in g),
                 'events_ef_effective_yes': sum(d['event_effective_ef'] == 'yes' for d in g),
                 'events_ef_range': [sum(d['event_effective_ef'] == 'yes' for d in g), sum((d['event_w7'] or '').startswith('yes') for d in g)]}
out['note'] = 'dln(Scope1) = dln(A) + dln(Scope1/A) is an identity; the split shows which term carries the yearly change, it does not identify causes. Fuel is a component of Scope1, so its co-movement with Scope1 is near-definitional. Takenaka 2019 (CO2) vs 2025 (GHG) differ in gas scope (C-GCN-E-021).'
json.dump({'rows': rows, **out}, open(here/'output.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(here/'output.txt', 'w', encoding='utf-8') as fo:
    for k, v in out.items(): fo.write(k + ' ' + json.dumps(v, ensure_ascii=False) + '\n')
print(open(here/'output.txt', encoding='utf-8').read())
