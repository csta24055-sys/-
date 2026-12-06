"""RUN-ALL-E-03: own-emission (Scope1+2) decomposition for general contractors (H-XE-03 / K-OBAYASHI-ER-001,
with K-KAJIMA-ER-001, K-TAKENAKA-ER-001) and Obayashi Category-11 parent share (H-GCN-E-02 / K-OBAYASHI-ER-002).
Inputs: input_obayashi.csv (values transcribed from claims listed in source_ids), input_kajima.csv (= RUN-KAJIMA-ER-01/input.csv),
input_takenaka.csv (= RUN-TAKENAKA-ER-01/input_series.csv), input_disclosed_events.csv (coded from the cited claims).
Usage: python3 run.py"""
import csv, json, math, pathlib
here = pathlib.Path(__file__).parent
def load(n):
    return [{k: (float(v) if v not in ('', None) and k not in ('source_ids',) and v.replace('.', '', 1).replace('-', '', 1).isdigit() else v) for k, v in r.items()} for r in csv.DictReader(open(here/n, encoding='utf-8'))]
ob = {int(r['fy']): r for r in load('input_obayashi.csv')}
kj = {int(r['fy']): r for r in load('input_kajima.csv')}
tk = {int(r['year']): r for r in load('input_takenaka.csv') if r.get('scope1_group_t') not in ('', None)}
ev = {(r['company'], int(r['fy'])): r for r in csv.DictReader(open(here/'input_disclosed_events.csv', encoding='utf-8'))}
def dln(a, b): return math.log(b / a) if a and b else None
def corr(a, b):
    p = [(x, y) for x, y in zip(a, b) if x is not None and y is not None]; n = len(p)
    if n < 3: return [None, n]
    mx = sum(x for x, _ in p) / n; my = sum(y for _, y in p) / n
    sx = math.sqrt(sum((x - mx) ** 2 for x, _ in p)); sy = math.sqrt(sum((y - my) ** 2 for _, y in p))
    return [round(sum((x - mx) * (y - my) for x, y in p) / (sx * sy), 3), n]
out = {}
# --- Obayashi 2021->2022 decomposition
a, b = ob[2021], ob[2022]
tot = (b['cons_scope1_kt'] + b['cons_scope2_kt']) - (a['cons_scope1_kt'] + a['cons_scope2_kt'])
d_s2 = b['cons_scope2_kt'] - a['cons_scope2_kt']; d_ps1 = b['parent_scope1_kt'] - a['parent_scope1_kt']
d_os1 = (b['cons_scope1_kt'] - b['parent_scope1_kt']) - (a['cons_scope1_kt'] - a['parent_scope1_kt'])
site_s2 = {y: ob[y]['parent_site_co2_kt'] - ob[y]['parent_site_scope1_kt'] for y in ob}
impl = {y: ob[y]['parent_site_co2_kt'] / ob[y]['site_intensity_t_per_100m_yen'] for y in ob}  # implied construction volume (100m yen /1000)
lo = (b['parent_site_co2_kt'] / (b['site_intensity_t_per_100m_yen'] + 0.5)) / (a['parent_site_co2_kt'] / (a['site_intensity_t_per_100m_yen'] - 0.5)) - 1
hi = (b['parent_site_co2_kt'] / (b['site_intensity_t_per_100m_yen'] - 0.5)) / (a['parent_site_co2_kt'] / (a['site_intensity_t_per_100m_yen'] + 0.5)) - 1
out['OBAYASHI_2021_2022'] = {
 'cons_scope12_change_kt': round(tot, 1), 'cons_scope12_change_pct': round(tot / (a['cons_scope1_kt'] + a['cons_scope2_kt']) * 100, 1),
 'share_scope2_procurement': round(d_s2 / tot, 3), 'share_parent_scope1': round(d_ps1 / tot, 3), 'share_other_group_scope1': round(d_os1 / tot, 3),
 'parent_diesel_change_pct': round((b['parent_diesel_kkl'] / a['parent_diesel_kkl'] - 1) * 100, 1),
 'parent_site_scope1_change_pct': round((b['parent_site_scope1_kt'] / a['parent_site_scope1_kt'] - 1) * 100, 1),
 'site_scope2_kt': {y: round(v, 1) for y, v in site_s2.items()},
 'site_co2_change_kt': b['parent_site_co2_kt'] - a['parent_site_co2_kt'],
 'share_of_site_co2_change_from_site_scope2': round((site_s2[2022] - site_s2[2021]) / (b['parent_site_co2_kt'] - a['parent_site_co2_kt']), 3),
 'implied_construction_volume_change_pct': round((impl[2022] / impl[2021] - 1) * 100, 1), 'implied_volume_change_range_pct_(intensity_rounding_±0.5)': [round(lo * 100, 1), round(hi * 100, 1)],
 'lmdi_site_co2': {'activity_ln': round(dln(impl[2021], impl[2022]), 3), 'intensity_ln': round(dln(a['site_intensity_t_per_100m_yen'], b['site_intensity_t_per_100m_yen']), 3), 'total_ln': round(dln(a['parent_site_co2_kt'], b['parent_site_co2_kt']), 3)},
 'note': 'site intensity (t/100m yen) includes site electricity (Scope2): its fall 14->11 mixes procurement attribute with fuel efficiency.'}
# --- year-on-year table for three GCs
def table(co, d, s1, s2, fuel, act, act_name):
    yrs = sorted(d); rows = []
    for i in range(1, len(yrs)):
        t0, t1 = yrs[i - 1], yrs[i]
        e0 = d[t0][s1] + d[t0][s2]; e1 = d[t1][s1] + d[t1][s2]
        r = {'fy': t1, 'd_scope12_pct': round((e1 / e0 - 1) * 100, 1), 'dln_scope1': round(dln(d[t0][s1], d[t1][s1]), 3),
             'dln_fuel': round(dln(d[t0][fuel], d[t1][fuel]), 3), f'dln_{act_name}': round(dln(d[t0][act], d[t1][act]), 3)}
        e = ev.get((co, t1)); r['disclosed_event'] = e['disclosed_event_same_year'] if e else 'not coded'
        r['gt5pct'] = abs(r['d_scope12_pct']) > 5
        r['share_of_change_from_scope2'] = round((d[t1][s2] - d[t0][s2]) / (e1 - e0), 2) if e1 != e0 else None
        r['fuel_same_sign'] = (r['dln_fuel'] > 0) == (r['dln_scope1'] > 0)  # fuel vs Scope1
        r['activity_same_sign'] = (r[f'dln_{act_name}'] > 0) == (r['dln_scope1'] > 0)  # activity proxy vs Scope1
        rows.append(r)
    big = [r for r in rows if r['gt5pct']]
    return {'rows': rows, 'corr_dln_scope1_vs_fuel': corr([r['dln_scope1'] for r in rows], [r['dln_fuel'] for r in rows]),
            f'corr_dln_scope1_vs_{act_name}': corr([r['dln_scope1'] for r in rows], [r[f'dln_{act_name}'] for r in rows]),
            'n_gt5pct': len(big), 'n_gt5pct_without_disclosed_event': sum(1 for r in big if not str(r['disclosed_event']).startswith('yes')),
            'n_gt5pct_fuel_same_sign': sum(r['fuel_same_sign'] for r in big), 'n_gt5pct_activity_same_sign': sum(r['activity_same_sign'] for r in big)}
out['OBAYASHI_yoy'] = table('OBAYASHI', ob, 'cons_scope1_kt', 'cons_scope2_kt', 'parent_diesel_kkl', 'cons_net_sales_mjpy', 'sales')
out['KAJIMA_yoy'] = table('KAJIMA', kj, 'group_scope1_10kt', 'group_scope2_10kt', 'parent_site_fossil_10kMWh', 'parent_sales_mjpy', 'sales')
out['TAKENAKA_yoy'] = table('TAKENAKA', tk, 'scope1_group_t', 'scope2_location_group_t', 'single_diesel_km3', 'single_floor_area_kM2', 'floor_area')
tk_sales = table('TAKENAKA', tk, 'scope1_group_t', 'scope2_location_group_t', 'single_diesel_km3', 'net_sales_mjpy', 'sales')
out['TAKENAKA_scope1_vs_sales'] = tk_sales['corr_dln_scope1_vs_sales']
allbig = [r for k in ('OBAYASHI_yoy', 'KAJIMA_yoy', 'TAKENAKA_yoy') for r in out[k]['rows'] if r['gt5pct']]
out['pooled_gt5pct'] = {'n': len(allbig), 'without_disclosed_event': sum(1 for r in allbig if not str(r['disclosed_event']).startswith('yes')),
                        'fuel_same_sign': sum(r['fuel_same_sign'] for r in allbig), 'activity_same_sign': sum(r['activity_same_sign'] for r in allbig)}
# --- Obayashi Cat11 parent share (K-OBAYASHI-ER-002)
inc_c = ob[2025]['cons_cat11_kt'] - ob[2021]['cons_cat11_kt']; inc_p = ob[2025]['parent_cat11_kt'] - ob[2021]['parent_cat11_kt']
out['OBAYASHI_cat11'] = {'parent_share_by_year': {y: round(ob[y]['parent_cat11_kt'] / ob[y]['cons_cat11_kt'], 3) for y in ob},
                         'increase_2021_2025_cons_kt': round(inc_c, 1), 'increase_parent_kt': round(inc_p, 1), 'parent_share_of_increase': round(inc_p / inc_c, 3),
                         'corr_dln_cat11_cons_vs_sales': corr([dln(ob[y - 1]['cons_cat11_kt'], ob[y]['cons_cat11_kt']) for y in range(2022, 2026)], [dln(ob[y - 1]['cons_net_sales_mjpy'], ob[y]['cons_net_sales_mjpy']) for y in range(2022, 2026)])}
json.dump(out, open(here/'output.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(here/'output.txt', 'w', encoding='utf-8') as f:
    for k, v in out.items(): f.write(k + ' ' + json.dumps(v, ensure_ascii=False) + '\n')
print(open(here/'output.txt', encoding='utf-8').read())
