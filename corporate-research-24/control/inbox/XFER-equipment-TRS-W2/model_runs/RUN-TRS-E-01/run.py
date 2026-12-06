#!/usr/bin/env python3
"""RUN-TRS-E-01: Kanematsu energy/emission decoupling (FY2021-2025) and KANEMATSU-MISI structure comparison.
No network. Input: input_metrics.csv (values copied from ledger metric IDs listed in column ref).
Usage: python3 run.py -> output.json, output.md
"""
import csv, json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, 'input_metrics.csv'))))
D = {}
for r in rows:
    D.setdefault(r['company_id'], {}).setdefault(int(r['fiscal_year']), {})[r['variable']] = float(r['value'])
K, M = D['KANEMATSU'], D['MISI']
yrs = [2021, 2022, 2023, 2024, 2025]
out = {'kanematsu_by_year': {}, 'elasticities_fy2021_2025': {}, 'cluster_fy2025': {}}
for y in yrs:
    k = K[y]; s12 = k['scope1'] + k['scope2']
    out['kanematsu_by_year'][y] = {
        'scope12': s12, 'scope2_share_pct': round(100 * k['scope2'] / s12, 1),
        'scope2_per_MWh_t': round(k['scope2'] / k['electricity'], 3),
        't_per_100m_jpy_revenue': round(s12 / (k['revenue'] / 100), 3),
        't_per_employee': round(s12 / k['employees'], 2),
        'MWh_per_employee': round(k['electricity'] / k['employees'], 2),
        # energy consistency: electricity converted at 8.64 GJ/MWh (Japan primary factor from FY2024 rev.) and 9.76 (older)
        'elec_share_of_energy_pct_8.64': round(100 * k['electricity'] * 8.64 / k['energy'], 1),
        'elec_share_of_energy_pct_9.76': round(100 * k['electricity'] * 9.76 / k['energy'], 1)}
def el(var, base):
    return round(math.log(K[2025][var] / K[2021][var]) / math.log(K[2025][base] / K[2021][base]), 2)
for var in ('electricity', 'energy', 'scope1', 'scope2'):
    out['elasticities_fy2021_2025'][var] = {'vs_revenue': el(var, 'revenue'), 'vs_employees': el(var, 'employees'),
                                           'pct_change': round(100 * (K[2025][var] / K[2021][var] - 1), 1)}
out['elasticities_fy2021_2025']['scope12'] = {'pct_change': round(100 * ((K[2025]['scope1'] + K[2025]['scope2']) / (K[2021]['scope1'] + K[2021]['scope2']) - 1), 1)}
out['elasticities_fy2021_2025']['revenue_pct_change'] = round(100 * (K[2025]['revenue'] / K[2021]['revenue'] - 1), 1)
out['elasticities_fy2021_2025']['employees_pct_change'] = round(100 * (K[2025]['employees'] / K[2021]['employees'] - 1), 1)
k5 = K[2025]
k_s12 = k5['scope1'] + k5['scope2']
k_s2_nonre = k5['scope2'] / (k5['electricity'] - k5['renewable_electricity'])
m = M[2025]
m_s12 = m['scope1'] + m['scope2']
m_s3 = sum(v for kk, v in m.items() if kk.startswith('scope3_cat'))
base = M[2030]['scope12_target'] * 2
out['cluster_fy2025'] = {
    'KANEMATSU': {'scope12': k_s12, 'scope2_share_pct': round(100 * k5['scope2'] / k_s12, 1),
                  'scope12_over_scope3_pct': round(100 * k_s12 / k5['scope3_total'], 3),
                  'cat1_t_per_million_jpy': round(k5['scope3_cat1'] / k5['revenue'], 2),
                  'scope12_t_per_100m_jpy': round(k_s12 / (k5['revenue'] / 100), 2),
                  'scope12_t_per_employee': round(k_s12 / k5['employees'], 2),
                  'avoided_over_scope12_x': round(k5['avoided_emissions'] / k_s12, 1),
                  'scope2_per_nonRE_MWh_t': round(k_s2_nonre, 3),
                  'jcm_refrigeration_share_of_avoided_pct': round(100 * k5['jcm_refrigeration_projects_est_reduction'] / k5['avoided_emissions'], 3)},
    'MISI': {'scope12': m_s12, 'scope2_share_pct': round(100 * m['scope2'] / m_s12, 1),
             'scope3_reported_sum': m_s3, 'scope12_over_scope3_pct': round(100 * m_s12 / m_s3, 3),
             'cat1_t_per_million_jpy': round(m['scope3_cat1'] / m['revenue'], 2),
             'scope12_t_per_100m_jpy': round(m_s12 / (m['revenue'] / 100), 2),
             'scope12_t_per_employee': round(m_s12 / m['employees'], 2),
             'implied_fy2020_base_from_target_t': base,
             'reduction_vs_base_check_pct': round(100 * (1 - m_s12 / base), 1)}}
json.dump(out, open(os.path.join(HERE, 'output.json'), 'w'), ensure_ascii=False, indent=1)
with open(os.path.join(HERE, 'output.md'), 'w') as f:
    f.write('## KANEMATSU FY2021-2025\n| FY | S1+2 | S2 share% | S2 t/MWh | t/億円 | t/人 | MWh/人 | elec%energy(8.64) | (9.76) |\n|---|---|---|---|---|---|---|---|---|\n')
    for y, v in out['kanematsu_by_year'].items():
        f.write(f"| {y} | {v['scope12']:.0f} | {v['scope2_share_pct']} | {v['scope2_per_MWh_t']} | {v['t_per_100m_jpy_revenue']} | {v['t_per_employee']} | {v['MWh_per_employee']} | {v['elec_share_of_energy_pct_8.64']} | {v['elec_share_of_energy_pct_9.76']} |\n")
    f.write('\n## elasticities FY2021->FY2025\n```\n' + json.dumps(out['elasticities_fy2021_2025'], ensure_ascii=False, indent=1) + '\n```\n')
    f.write('\n## cluster FY2025\n```\n' + json.dumps(out['cluster_fy2025'], ensure_ascii=False, indent=1) + '\n```\n')
print(open(os.path.join(HERE, 'output.md')).read())
