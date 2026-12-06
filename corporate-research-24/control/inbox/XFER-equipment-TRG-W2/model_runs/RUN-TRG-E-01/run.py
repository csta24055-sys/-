"""RUN-TRG-E-01: 総合商社5社の排出構造比較（入力CSVのみ使用、ネットワーク不使用）"""
import csv, json, os
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, 'input_emissions.csv'), encoding='utf-8')))
v = {}
for r in rows:
    v[(r['company_id'], r['item'])] = float(r['value_kt'])
out = []
def add(cid, fy, s12, s12_basis, s3, s3_basis, parent=None, note=''):
    ratio = s3 / s12 if s12 else None
    out.append({'company_id': cid, 'fy': fy, 's12_kt': round(s12, 1), 's12_basis': s12_basis,
                's3_kt': s3, 's3_basis': s3_basis, 's3_over_s12': round(ratio, 1) if ratio else None,
                'parent_share_of_s12_pct': round(100 * parent / s12, 3) if parent is not None else None,
                'note': note})
g = lambda c, i: v[(c, i)]
add('TOYOTA_TSUSHO', 'FY2025', g('TOYOTA_TSUSHO','scope1')+g('TOYOTA_TSUSHO','scope2_location'), 'location', g('TOYOTA_TSUSHO','scope3_total'), 'all categories')
add('TOYOTA_TSUSHO', 'FY2025', g('TOYOTA_TSUSHO','scope1')+g('TOYOTA_TSUSHO','scope2_market'), 'market', g('TOYOTA_TSUSHO','scope3_total'), 'all categories')
add('ITOCHU', 'FY2025', g('ITOCHU','scope1')+g('ITOCHU','scope2_market_or_adjusted'), 'adjusted/IEA', g('ITOCHU','scope3_total'), 'all categories', parent=g('ITOCHU','parent_domestic_sites_s12'))
add('MARUBENI', 'FY2025', g('MARUBENI','scope1')+g('MARUBENI','scope2_market'), 'market', g('MARUBENI','scope3_total'), 'cats 1-13,15')
add('MARUBENI', 'FY2025', g('MARUBENI','scope1')+g('MARUBENI','scope2_location'), 'location', g('MARUBENI','scope3_total'), 'cats 1-13,15')
add('SOJITZ', 'FY2025', g('SOJITZ','scope1')+g('SOJITZ','scope2_location'), 'location', g('SOJITZ','scope3_total'), 'all categories', parent=g('SOJITZ','parent_s12_location'))
add('SOJITZ', 'FY2025', g('SOJITZ','scope1')+g('SOJITZ','scope2_market'), 'market', g('SOJITZ','scope3_total'), 'all categories')
add('SUMITOMO_CORP', 'FY2024', g('SUMITOMO_CORP','scope1_plus_2'), 'target base', g('SUMITOMO_CORP','scope3_cat13_plus_15'), 'cat13+15 only => ratio is a LOWER BOUND', note='Scope3全カテゴリ合計は未取得')
# 建物設備起因の境界外排出（伊藤忠：フランチャイズ店舗）
itochu_s12 = g('ITOCHU','scope1')+g('ITOCHU','scope2_market_or_adjusted')
fm = g('ITOCHU','familymart_scope2_own_report')
building = {
  'itochu_group_s12_kt': itochu_s12,
  'itochu_group_scope2_kt': g('ITOCHU','scope2_market_or_adjusted'),
  'familymart_scope2_kt': fm,
  'familymart_s2_exceeds_itochu_group_s2': fm > g('ITOCHU','scope2_market_or_adjusted'),
  'cat14_franchise_kt': g('ITOCHU','scope3_cat14_franchise'),
  'cat14_over_group_s12_pct': round(100*g('ITOCHU','scope3_cat14_franchise')/itochu_s12, 1),
  'cat14_over_scope3_pct': round(100*g('ITOCHU','scope3_cat14_franchise')/g('ITOCHU','scope3_total'), 2),
  'hq_over_group_s12_pct': round(100*g('ITOCHU','parent_domestic_sites_s12')/itochu_s12, 3),
}
peer = [r['s3_over_s12'] for r in out if r['company_id'] in ('TOYOTA_TSUSHO','ITOCHU','MARUBENI','SOJITZ')]
summary = {'ratio_range_4firms': [min(peer), max(peer)], 'rows': out, 'itochu_building_boundary': building}
with open(os.path.join(here, 'output.json'), 'w', encoding='utf-8') as f:
    json.dump(summary, f, ensure_ascii=False, indent=1)
with open(os.path.join(here, 'output_table.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
print(json.dumps(summary, ensure_ascii=False, indent=1))
