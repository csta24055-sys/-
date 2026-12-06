"""RUN-MARUBENI-ER-01: 丸紅Scope1・2の年次分解（燃料活動量・炭素強度・購入電力量・再エネ比率・暗黙排出係数）。
入力: input.csv（S-MARUBENI-E-004 環境データ5か年表の転記）。手順: python3 run.py → output.json"""
import csv, json, math, os
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, 'input.csv'), encoding='utf-8')))
out = {'years': {}, 'yoy': {}, 'scope2_logdecomp_FY2021_FY2025': {}, 'hq': {}}
f = lambda r, k: float(r[k]) if r[k] else None
for r in rows:
    y = r['year']; e = f(r, 'energy_kGJ'); mwh = f(r, 'purchased_MWh'); re = f(r, 're_share_pct') / 100
    elec_kGJ = mwh * 3.6 / 1000; fuel_kGJ = e - elec_kGJ
    nonre = mwh * (1 - re)
    out['years'][y] = {
        'fuel_kGJ': round(fuel_kGJ, 1),
        'energy_co2_per_fuel_GJ_kg': round(f(r, 'scope1_energy_co2') * 1000 / (fuel_kGJ * 1000), 2),
        'implied_nonRE_factor_t_per_MWh': round(f(r, 'scope2_market') / nonre, 4),
        'hfc_share_of_scope1_pct': round(100 * f(r, 'hfc') / f(r, 'scope1_total'), 4),
        'scope12_market': f(r, 'scope1_total') + f(r, 'scope2_market'),
    }
ys = [r['year'] for r in rows]
for a, b in zip(rows, rows[1:]):
    k = f"{a['year']}->{b['year']}"; ya, yb = out['years'][a['year']], out['years'][b['year']]
    pc = lambda x, z: round(100 * (z - x) / x, 2)
    out['yoy'][k] = {
        'scope12_pct': pc(ya['scope12_market'], yb['scope12_market']),
        'scope1_pct': pc(f(a, 'scope1_total'), f(b, 'scope1_total')),
        'scope1_energy_co2_pct': pc(f(a, 'scope1_energy_co2'), f(b, 'scope1_energy_co2')),
        'fuel_kGJ_pct': pc(ya['fuel_kGJ'], yb['fuel_kGJ']),
        'scope1_nonenergy_delta_t': f(b, 'scope1_nonenergy') - f(a, 'scope1_nonenergy'),
        'ch4_delta_t': f(b, 'ch4') - f(a, 'ch4'),
        'scope2_pct': pc(f(a, 'scope2_market'), f(b, 'scope2_market')),
        'purchased_MWh_pct': pc(f(a, 'purchased_MWh'), f(b, 'purchased_MWh')),
        'nonRE_factor_pct': pc(ya['implied_nonRE_factor_t_per_MWh'], yb['implied_nonRE_factor_t_per_MWh']),
        're_share_pt': f(b, 're_share_pct') - f(a, 're_share_pct'),
    }
# Scope2 = Q * (1-re) * F  -> log decomposition FY2021->FY2025
a, b = rows[0], rows[-1]
lq = math.log(f(b, 'purchased_MWh') / f(a, 'purchased_MWh'))
lr = math.log((1 - f(b, 're_share_pct') / 100) / (1 - f(a, 're_share_pct') / 100))
lf = math.log(out['years'][b['year']]['implied_nonRE_factor_t_per_MWh'] / out['years'][a['year']]['implied_nonRE_factor_t_per_MWh'])
tot = math.log(f(b, 'scope2_market') / f(a, 'scope2_market'))
out['scope2_logdecomp_FY2021_FY2025'] = {'total_log': round(tot, 4), 'quantity_log': round(lq, 4), 're_share_log': round(lr, 4), 'factor_log': round(lf, 4)}
# HQ (S-MARUBENI-ER-001): Tokyo plan baseline 8,111 t-CO2 vs group FY2025
s1 = f(b, 'scope1_total'); out['hq'] = {
    'hq_baseline_t': 8111,
    'share_of_group_market_pct_FY2025': round(100 * 8111 / (s1 + f(b, 'scope2_market')), 3),
    'share_of_group_location_pct_FY2025': round(100 * 8111 / (s1 + f(b, 'scope2_location')), 3),
    'hq_plan_target_t_after_33pct': round(8111 * 0.67),
    'share_target_location_pct': round(100 * 8111 * 0.67 / (s1 + f(b, 'scope2_location')), 3)}
json.dump(out, open(os.path.join(here, 'output.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
