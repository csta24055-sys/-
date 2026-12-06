"""RUN-RED-E-01: 三菱地所グループ GHG の分解（ネットワーク呼出しなし、入力CSVのみ）。
実行: python3 analyze.py （このディレクトリで）
"""
import csv, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
rows = {int(r['fy']): r for r in csv.DictReader(open(os.path.join(HERE, 'input_mec_ghg_energy.csv'), encoding='utf-8'))}
par = {r['parameter']: r for r in csv.DictReader(open(os.path.join(HERE, 'input_parameters.csv'), encoding='utf-8'))}
f = lambda fy, k: float(rows[fy][k])
out = {}
# 1. Scope1+2 削減の内訳
d1 = f(2019, 'scope1_t') - f(2025, 'scope1_t'); d2 = f(2019, 'scope2_t') - f(2025, 'scope2_t')
out['scope12_reduction_t'] = d1 + d2
out['share_of_scope12_reduction_from_scope2'] = round(d2 / (d1 + d2), 4)
out['scope1_share_of_scope12_fy2025'] = round(f(2025, 'scope1_t') / (f(2025, 'scope1_t') + f(2025, 'scope2_t')), 4)
# 2. 購入熱の暗黙排出係数（FY2025は再エネ100%なのでScope2=熱のみと仮定）
heat = {fy: f(fy, 'steam_GJ') + f(fy, 'hotwater_GJ') + f(fy, 'chilled_GJ') for fy in rows}
ef_heat = f(2025, 'scope2_t') / heat[2025]
out['implied_heat_ef_t_per_GJ_fy2025'] = round(ef_heat, 5)
# 3. 電力部分のScope2と、非再エネ電力の暗黙排出係数（熱係数一定の仮定）
elec = {}
for fy in sorted(rows):
    s2e = f(fy, 'scope2_t') - heat[fy] * ef_heat
    nonre = f(fy, 'electricity_MWh') - f(fy, 're_electricity_MWh')
    elec[fy] = {'scope2_heat_t_est': round(heat[fy] * ef_heat), 'scope2_elec_t_est': round(s2e),
                'nonre_MWh': nonre, 'implied_ef_t_per_MWh': (round(s2e / nonre, 3) if nonre > 0 else None),
                're_ratio': round(f(fy, 're_electricity_MWh') / f(fy, 'electricity_MWh'), 4),
                'elec_kWh_per_m2_total_floor': round(f(fy, 'electricity_MWh') * 1000 / f(fy, 'total_floor_m2'), 1),
                'boundary': rows[fy]['electricity_boundary']}
out['electricity_by_year'] = elec
# 4. 同一境界（FY2021→FY2025）での電力Scope2変化の分解（逐次代入）
E21, E25 = f(2021, 'electricity_MWh'), f(2025, 'electricity_MWh')
r21 = f(2021, 're_electricity_MWh') / E21
ef21 = elec[2021]['implied_ef_t_per_MWh']
base = elec[2021]['scope2_elec_t_est']; act = elec[2025]['scope2_elec_t_est']
cons_eff = (E25 - E21) * (1 - r21) * ef21
out['decomp_fy2021_fy2025'] = {'scope2_elec_change_t': act - base, 'consumption_effect_t': round(cons_eff),
                               'procurement_and_factor_effect_t': round((act - base) - cons_eff),
                               'electricity_change_pct': round((E25 / E21 - 1) * 100, 1),
                               'heat_change_pct': round((heat[2025] / heat[2021] - 1) * 100, 1)}
# 5. 丸の内熱供給の都市ガスがScope1ガスに占める比率（推定、感度）
vol = float(par['dhc_cn_city_gas_volume']['value'])
gas25 = f(2025, 'scope1_gas_GJ')
for k in ('city_gas_heating_value_hhv', 'city_gas_heating_value_low'):
    hv = float(par[k]['value']); gj = vol * hv / 1000
    out[f'dhc_gas_share_of_scope1_gas_{k}'] = round(gj / gas25, 3)
    out[f'dhc_gas_share_of_scope12_{k}'] = round(gj / gas25 * f(2025, 'scope1_t') / (f(2025, 'scope1_t') + f(2025, 'scope2_t')), 3)
# 6. 総排出削減のカテゴリー寄与（FY2019→FY2025）
tot = float(par['total_ghg_2019']['value']) - float(par['total_ghg_2025']['value'])
contrib = {k: f(2019, k) - f(2025, k) for k in ('scope1_t', 'scope2_t', 'cat2_t', 'cat11_t', 'cat13_t')}
out['total_reduction_t'] = tot
out['reduction_share'] = {k: round(v / tot, 4) for k, v in contrib.items()}
out['share_electricity_linked_(scope2+cat11+cat13)'] = round((contrib['scope2_t'] + contrib['cat11_t'] + contrib['cat13_t']) / tot, 4)
# 7. オフィス原単位の境界断絶
out['office_energy_intensity_GJ_per_m2'] = {fy: round(f(fy, 'office_energy_GJ') / (f(fy, 'office_floor_km2') * 1000), 3) for fy in sorted(rows)}
json.dump(out, open(os.path.join(HERE, 'output_summary.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
