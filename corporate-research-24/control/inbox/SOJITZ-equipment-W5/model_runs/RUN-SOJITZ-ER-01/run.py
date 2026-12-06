"""RUN-SOJITZ-ER-01: SOJITZ Scope1+2 year changes, attribute term, electrification.
Usage: python3 -I run.py input.csv > output.json  (stdlib only)"""
import csv, json, sys
rows = list(csv.DictReader(open(sys.argv[1] if len(sys.argv) > 1 else 'input.csv')))
v = {(r['year'], r['item']): float(r['value']) for r in rows}
yrs = ['FY2019','FY2020','FY2021','FY2022','FY2023','FY2024','FY2025']
out = {'s12_location_changes': [], 'attribute_term': {}, 'electrification': {}, 'hfc_share': {}}
for a, b in zip(yrs, yrs[1:]):
    x, y = v[(a,'s12_location')], v[(b,'s12_location')]
    s1a, s1b = v[(a,'s1')], v[(b,'s1')]
    s2a = v.get((a,'s2_location'), v.get((a,'s2'))); s2b = v.get((b,'s2_location'), v.get((b,'s2')))
    out['s12_location_changes'].append({'from': a, 'to': b, 'delta_kt': round(y-x,1), 'pct': round((y-x)/x*100,1),
        'delta_s1_kt': round(s1b-s1a,1), 'delta_s2_kt': round(s2b-s2a,1), 'gt5pct': abs(y-x)/x > 0.05,
        'note': 'FY2019-2020 from FY2022 yuho vintage (CO2, pre-restatement); FY2021+ from ESG2025 assured series' if a in ('FY2019','FY2020') else ''})
for y in ['FY2023','FY2024','FY2025']:
    loc, mkt = v[(y,'s12_location')], v[(y,'s12_market')]
    out['attribute_term'][y] = {'location_minus_market_kt': round(loc-mkt,1), 'share_of_location_pct': round((loc-mkt)/loc*100,2)}
out['attribute_term']['parent_market_FY2023_to_FY2024_pct'] = round((v[('FY2024','parent_s12_market')]-v[('FY2023','parent_s12_market')])/v[('FY2023','parent_s12_market')]*100,1)
e21, e25 = v[('FY2021','elec_mwh')], v[('FY2025','elec_mwh')]
t21, t25 = v[('FY2021','energy_tj')], v[('FY2025','energy_tj')]
out['electrification'] = {'elec_change_FY2021_25_pct': round((e25-e21)/e21*100,1), 'elec_change_FY2024_25_pct': round((e25-v[('FY2024','elec_mwh')])/v[('FY2024','elec_mwh')]*100,1),
    'energy_change_FY2021_25_pct': round((t25-t21)/t21*100,1), 's1_change_FY2021_25_pct': round((v[('FY2025','s1')]-v[('FY2021','s1')])/v[('FY2021','s1')]*100,1),
    's2loc_change_FY2024_25_pct': round((v[('FY2025','s2_location')]-v[('FY2024','s2_location')])/v[('FY2024','s2_location')]*100,1),
    's2mkt_change_FY2024_25_pct': round((v[('FY2025','s2_market')]-v[('FY2024','s2_market')])/v[('FY2024','s2_market')]*100,1),
    'implied_s2loc_per_mwh_FY2025_kg': round(v[('FY2025','s2_location')]*1e6/e25,0),
    'caveat': 'electricity includes self-generated; implied factor is a rough ratio, not an emission factor'}
out['hfc_share'] = {y: round(v[(y,'s1_hfc')]/v[(y,'s12_location')]*100,2) for y in ['FY2024','FY2025']}
out['nox_change_FY2022_25_pct'] = round((v[('FY2025','nox_t')]-v[('FY2022','nox_t')])/v[('FY2022','nox_t')]*100,1)
out['sox_change_FY2022_25_pct'] = round((v[('FY2025','sox_t')]-v[('FY2022','sox_t')])/v[('FY2022','sox_t')]*100,1)
print(json.dumps(out, ensure_ascii=False, indent=1))
