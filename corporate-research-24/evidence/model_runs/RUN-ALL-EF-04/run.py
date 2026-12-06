"""RUN-ALL-EF-04 (ALL-equipment-W7FIX): statistical check of RUN-ALL-E-02 (sub-period correlation differences, Fisher z;
multiple comparisons) and re-computation of the phase comparison with (a) a same-definition comparator (consolidated ordinary
margin: general contractors vs Kandenko), (b) the true median, (c) Shimizu added from equipment-layer claims.
Sub-periods are calendar splits FY<=2019 / FY>=2020 (no input-price index is used). Usage: python3 run.py"""
import json, math, csv, statistics, pathlib
here = pathlib.Path(__file__).parent
E = json.load(open(here/'input_e02_output.json', encoding='utf-8'))
def p_norm(z): return math.erfc(abs(z)/math.sqrt(2))
def fisher(r1, n1, r2, n2):
    z = (math.atanh(r1) - math.atanh(r2)) / math.sqrt(1/(n1-3) + 1/(n2-3)); return round(z, 2), round(p_norm(z), 3)
def p_t_df3(t):  # two-sided, exact CDF for df=3
    x = t/math.sqrt(3); F = 0.5 + (x/(1+x*x) + math.atan(x))/math.pi; return round(2*(1-F), 3)
out = {'subperiod_differences(late_ge2020 vs early_le2019)': {}}
for co in ('TAKASAGO', 'SANKI'):
    for ind in ('corr_dm_br_t-1', 'corr_dm_og_t-1', 'corr_dm_og_t'):
        (r2, n2), (r1, n1) = E[co]['early_le2019'][ind], E[co]['late_ge2020'][ind]
        z, p = fisher(r1, n1, r2, n2)
        out['subperiod_differences(late_ge2020 vs early_le2019)'][f'{co}|{ind}'] = {'late': [r1, n1], 'early': [r2, n2], 'z': z, 'p_two_sided': p}
r, n = E['TAKASAGO']['late_ge2020']['corr_dm_br_t-1']; t = r*math.sqrt((n-2)/(1-r*r))
out['TAKASAGO_late_r_alone'] = {'r': r, 'n': n, 't': round(t, 2), 'df': n-2, 'p_two_sided': p_t_df3(t)}
out['n_comparisons_in_RUN-ALL-E-02'] = '2 companies x 3 indicators x 4 periods = 24 correlations (Bonferroni alpha 0.05/24 = 0.0021)'
ph = E['phases']; sh = {int(r['fy']): float(r['consolidated_ordinary_margin_pct']) for r in csv.DictReader(open(here/'input_shimizu.csv', encoding='utf-8'))}
res = {}
for name, (a, b) in (('2019->2023', (2019, 2023)), ('2022->2025', (2022, 2025)), ('2022->2024', (2022, 2024))):
    gc = {k: v for k, v in ph[name]['gc_pt'].items() if v is not None}
    gc_sh = dict(gc); gc_sh['SHIMIZU'] = round(sh[b] - sh[a], 2) if a in sh and b in sh else None
    sp = {k: v for k, v in ph[name]['specialist_pt'].items() if v is not None}
    md = lambda d: statistics.median([v for v in d.values() if v is not None])
    res[name] = {'gc_pt_with_shimizu': gc_sh, 'specialist_pt': sp, 'w7_code_ratio(upper median)': ph[name]['median_ratio_gc_over_sp'],
                 'true_median_ratio_w7_set': round(md(gc)/md(sp), 2), 'true_median_ratio_with_shimizu': round(md(gc_sh)/md(sp), 2),
                 'same_definition_ratio_vs_KANDENKO(cons. ordinary)': round(md(gc)/sp['KANDENKO'], 2) if 'KANDENKO' in sp else None,
                 'same_definition_ratio_vs_KANDENKO_with_shimizu': round(md(gc_sh)/sp['KANDENKO'], 2) if 'KANDENKO' in sp else None}
out['phases_recomputed'] = res
out['bands'] = {'RUN-ALL-E-02 code band for similar size': [0.5, 2.0], 'H-ALL-E-02 falsifier band': [0.7, 1.4], 'note': 'bands were set after seeing the data (post hoc); phases 2022->2024 and 2022->2025 overlap'}
out['not_in_equipment_ledger'] = 'Takenaka FY2025 consolidated ordinary margin (not used here; layer restriction)'
json.dump(out, open(here/'output.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(here/'output.txt', 'w', encoding='utf-8') as fo:
    for k, v in out.items(): fo.write(k + ' ' + json.dumps(v, ensure_ascii=False) + '\n')
print(open(here/'output.txt', encoding='utf-8').read())
