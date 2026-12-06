"""RUN-CHUBU-ER-01: 中部電力の設備投資・研究開発費に占めるネットワーク（送配電）比率の長期系列（FY2015〜FY2025）。
H-PWR-E-09（JERA移管と送配電比率）と H-CHUBU-E-02（研究開発配分）の検証用。標準ライブラリのみ。"""
import csv, sys, pathlib
d = pathlib.Path(__file__).resolve().parent
rows = list(csv.DictReader(open(d / 'input_series.csv', encoding='utf-8')))
out = []
for r in rows:
    net = float(r['network_mjpy']); post = float(r['total_post_elim_mjpy']); pre = float(r['total_pre_elim_mjpy'])
    dem = float(r['miraiz_or_sales_mjpy']) if r['miraiz_or_sales_mjpy'] else None
    o = {'fy': r['fy'], 'item': r['item'], 'network_mjpy': int(net),
         'share_post_elim': round(net / post, 4), 'share_pre_elim': round(net / pre, 4),
         'demand_side_share': round(dem / post, 4) if dem is not None else '',
         'thermal_in_consolidation': r['thermal_in_consolidation']}
    out.append(o)
with open(d / 'output_shares.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
for o in out:
    print(o)
cap = [o for o in out if o['item'] == 'capex']
pre = [o for o in cap if o['fy'] == 'FY2015'][0]
post = [o for o in cap if o['fy'] in ('FY2024', 'FY2025')]
print('H-PWR-E-09 pred1 (FY2015 share < FY2024-25 share):', all(pre['share_pre_elim'] < p['share_pre_elim'] for p in post))
print('falsifier (FY2015 share >= 0.60):', pre['share_pre_elim'] >= 0.60)
print('post-transfer years below 0.50 (pre-elim basis):', [o['fy'] for o in cap if o['thermal_in_consolidation'].startswith('no') and o['share_pre_elim'] < 0.50])
rd = [o for o in out if o['item'] == 'rd']
print('R&D network share >0.60 since split (FY2020-):', all(o['share_post_elim'] > 0.60 for o in rd if o['fy'] >= 'FY2020'))
print('R&D demand-side share <=0.11 all years:', all(o['demand_side_share'] <= 0.11 for o in rd))
