"""RUN-ITOCHU-ER-01: ITOCHU group Scope1+2 year-on-year steps (FY2021-FY2025) decomposed into
Scope1 / Scope2, and Scope2 into electricity-volume and emission-factor terms; Cat14 vs group Scope2.
Usage: python3 run.py  (no network). Input: input_itochu_ghg.csv. Output: output.json"""
import csv, json, os
D = os.path.dirname(os.path.abspath(__file__))
v = {}
for r in csv.DictReader(open(os.path.join(D, 'input_itochu_ghg.csv'), encoding='utf-8')):
    v.setdefault(r['item'], {})[int(r['fy'])] = float(r['value'])
yrs = sorted(v['s1_group'])
out = {'steps': [], 'notes': []}
for a, b in zip(yrs, yrs[1:]):
    s12a = v['s1_group'][a] + v['s2_group'][a]; s12b = v['s1_group'][b] + v['s2_group'][b]
    fa = v['s2_group'][a] * 1000 / v['elec_group'][a]; fb = v['s2_group'][b] * 1000 / v['elec_group'][b]  # t/MWh
    vol = (v['elec_group'][b] - v['elec_group'][a]) * fa / 1000        # kt, volume term at old factor
    fac = v['elec_group'][b] * (fb - fa) / 1000                          # kt, factor term at new volume
    out['steps'].append({
        'from': a, 'to': b, 's12_from_kt': s12a, 's12_to_kt': s12b,
        'd_s12_kt': s12b - s12a, 'd_s12_pct': round((s12b - s12a) / s12a * 100, 1),
        'd_s1_kt': v['s1_group'][b] - v['s1_group'][a], 'd_s2_kt': v['s2_group'][b] - v['s2_group'][a],
        'd_domestic_kt': v['s12_domestic_group'][b] - v['s12_domestic_group'][a],
        'd_overseas_kt': v['s12_overseas_group'][b] - v['s12_overseas_group'][a],
        'implied_s2_factor_from_t_per_MWh': round(fa, 3), 'implied_s2_factor_to_t_per_MWh': round(fb, 3),
        's2_volume_term_kt': round(vol, 1), 's2_factor_term_kt': round(fac, 1),
        'over_5pct': abs(s12b - s12a) / s12a > 0.05})
y0, y1 = yrs[0], yrs[-1]
f0 = v['s2_group'][y0] * 1000 / v['elec_group'][y0]; f1 = v['s2_group'][y1] * 1000 / v['elec_group'][y1]
out['fy2021_fy2025'] = {
    'elec_change_pct': round((v['elec_group'][y1] / v['elec_group'][y0] - 1) * 100, 1),
    's2_change_pct': round((v['s2_group'][y1] / v['s2_group'][y0] - 1) * 100, 1),
    'implied_factor_change_pct': round((f1 / f0 - 1) * 100, 1),
    's2_volume_term_kt': round((v['elec_group'][y1] - v['elec_group'][y0]) * f0 / 1000, 1),
    's2_factor_term_kt': round(v['elec_group'][y1] * (f1 - f0) / 1000, 1)}
out['parent_share_of_s12_pct'] = {y: round(v['s12_parent_domestic'][y] / (v['s1_group'][y] + v['s2_group'][y]) * 100, 3) for y in yrs}
out['cat14_over_s12'] = {y: round(v['cat14'][y] * 1000 / (v['s1_group'][y] + v['s2_group'][y]), 2) for y in yrs}
out['cat14_min_Mt'] = min(v['cat14'].values())
out['group_s2_always_below_familymart_s2_2025'] = all(v['s2_group'][y] < v['familymart_s2'][2025] for y in yrs)
out['notes'] = ['implied factor = group Scope2 / group electricity; mixes domestic adjusted supplier factors (incl. certificates) and IEA factors for overseas; not a physical factor',
                'Cat14 is published to 1 significant figure in Mt (0.5-1.5 Mt band)',
                'FY2022 drop coincides with deconsolidation note (※1 industrial steam) and partial site sale note (※2 chilled water) on p.134; FY2025 includes estimates for some subsidiaries (p.135)']
json.dump(out, open(os.path.join(D, 'output.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
