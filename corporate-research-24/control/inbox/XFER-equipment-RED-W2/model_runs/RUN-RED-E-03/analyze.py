"""RUN-RED-E-03: 三菱地所設計の親会社向け売上比率と、クラスタ内の空調特許の所在。入力CSVのみ使用。"""
import csv, json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
R = list(csv.DictReader(open(os.path.join(HERE, 'input_mjd_revenue.csv'), encoding='utf-8')))
out = {'parent_share_of_design_revenue': {}, 'non_parent_revenue_mjpy': {}}
for r in R:
    rev = float(r['mec_design_supervision_revenue_mjpy']); ps = float(r['mjd_sales_to_parent_kjpy']) / 1000
    out['parent_share_of_design_revenue'][r['fy']] = round(ps / rev, 3)
    out['non_parent_revenue_mjpy'][r['fy']] = round(rev - ps)
a, b = R[0], R[-1]
g = lambda k: float(b[k]) / float(a[k]) - 1
out['growth_fy2016_fy2025'] = {'parent_sales': round(g('mjd_sales_to_parent_kjpy'), 3), 'design_revenue': round(g('mec_design_supervision_revenue_mjpy'), 3),
    'non_parent': round(out['non_parent_revenue_mjpy'][b['fy']] / out['non_parent_revenue_mjpy'][a['fy']] - 1, 3), 'mec_capex': round(g('mec_consolidated_capex_mjpy'), 3)}
out['elasticity_parent_sales_to_capex_log'] = round(math.log(float(b['mjd_sales_to_parent_kjpy']) / float(a['mjd_sales_to_parent_kjpy'])) / math.log(float(b['mec_consolidated_capex_mjpy']) / float(a['mec_consolidated_capex_mjpy'])), 3)
P = list(csv.DictReader(open(os.path.join(HERE, 'input_patents.csv'), encoding='utf-8')))
out['patents'] = {p['company_id']: {'total': int(p['patents_2013_2022']), 'hvac_f24_f25': int(p['f24_patents']) + int(p['f25_patents']),
                  'hvac_share': (round((int(p['f24_patents']) + int(p['f25_patents'])) / int(p['patents_2013_2022']), 3) if int(p['patents_2013_2022']) else None)} for p in P}
json.dump(out, open(os.path.join(HERE, 'output_summary.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
