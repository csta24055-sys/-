"""RUN-KEPCO-ER-02: Kansai Electric — accounting circuit of emissions (H-XE-03), capital-goods proration (H-PWR-E-07),
T&D capex share (H-PWR-E-09). Usage: python3 run.py (reads input_values.csv; writes output.json).
Values were transcribed by eye from table images in the securities reports (p.25 of S100YFXZ, p.26 of S100W38I)
and from text pages; overlapping years (2022, 2023) agree between the two filings."""
import csv, json, os, statistics as st
D = os.path.dirname(os.path.abspath(__file__))
v = {}
for r in csv.DictReader(open(os.path.join(D, 'input_values.csv'))):
    v.setdefault(r['variable'], {})[int(r['fy'])] = float(r['value'])
def chg(s, a, b): return round(s[b] / s[a] - 1, 4)
out = {}
out['scope1_change'] = {f'{y-1}->{y}': chg(v['scope1'], y - 1, y) for y in (2022, 2023, 2024)}
out['thermal_gen_change'] = {f'{y-1}->{y}': chg(v['thermal_gen'], y - 1, y) for y in (2023, 2024, 2025)}
out['scope1_per_thermal_MWh_t'] = {y: round(v['scope1'][y] * 1e4 / (v['thermal_gen'][y] * 1e3), 4) for y in (2022, 2023, 2024)}
out['scope12_share_of_total_1_2_3'] = {y: round((v['scope1'][y] + v['scope2'][y]) / (v['scope1'][y] + v['scope2'][y] + v['scope3'][y]), 3) for y in (2021, 2022, 2023, 2024)}
out['scope3_cat_change'] = {k: {f'{y-1}->{y}': chg(v[k], y - 1, y) for y in sorted(v[k]) if y - 1 in v[k]} for k in ('cat2', 'cat3', 'cat11', 'cat13')}
r_cap = {y: round(v['cat2'][y] * 1e4 / v['capex_consolidated'][y], 4) for y in (2023, 2024)}
r_cf = {y: round(v['cat2'][y] * 1e4 / v['cf_fixed_asset_acq'][y], 4) for y in (2022, 2023, 2024)}
cv = lambda d: round(st.stdev(d.values()) / st.mean(d.values()), 4)
out['cat2_t_per_million_yen_on_capex'] = r_cap; out['cv_capex_basis'] = cv(r_cap)
out['cat2_t_per_million_yen_on_cf_proxy'] = r_cf; out['cv_cf_proxy'] = cv(r_cf)
out['td_capex_share_pre_adjustment'] = {y: round(v['capex_td'][y] / v['capex_segment_sum'][y], 4) for y in (2023, 2024, 2025)}
out['notes'] = ['GHG boundary: 2021 = parent + T&D; 2022- adds Kenes, Kanden Realty, OPTAGE (cat13 from 2023 adds Kenes).',
                'cat2 boundary (5 companies) differs from consolidated capex; ratio is a proration check, not an emission factor.',
                'FY2025 GHG not yet disclosed (will appear in the 103rd report).']
json.dump(out, open(os.path.join(D, 'output.json'), 'w'), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
