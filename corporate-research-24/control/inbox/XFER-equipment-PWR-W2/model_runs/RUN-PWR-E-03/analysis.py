"""RUN-PWR-E-03: 電力系設備工事会社（持分法関連会社）の工事種別ごとの電力グループ依存度。ネットワーク不使用。
問い: H-CHUBU-E-01 予測3「他の電力会社でも設備工事会社の空調管の電力グループ依存は配電系より低い」を
関電工（東電系）・きんでん（関電系）へ転用し、関電工は期間外（FY2014-2019）でも検証する。
注意: 関電工の区分は『屋内線・環境設備工事』で空調以外（屋内電気）を含む。きんでんは工事種別×得意先の表が無く上限推定のみ。
"""
import csv, pathlib
here = pathlib.Path(__file__).parent
rows = list(csv.DictReader(open(here/'input_contractor_works.csv', encoding='utf-8')))
out=[]
for r in rows:
    if r['contractor'] in ('KANDENKO','TOENEC'):
        out.append({'contractor':r['contractor'],'fy':r['fy'],'work_type':r['work_type'],
                    'utility_share':round(int(r['utility_group_mjpy'])/int(r['total_mjpy']),4)})
k={r['work_type']:int(r['utility_group_mjpy']) for r in rows if r['contractor']=='KINDEN'}
# きんでん: 関電(送配電含む)向け完成工事高のうち配電以外に残る上限 = 関電向け計 - 配電請負契約受注額（配電は実質関電送配電向けとみなす下限）
resid_upper = k['all_works_kepco_incl_td'] - k['distribution_contract_orders_kepco']
out.append({'contractor':'KINDEN','fy':'FY2025','work_type':'env_related_upper_bound',
            'utility_share':round(resid_upper/k['env_related_works_all_customers'],4)})
out.append({'contractor':'KINDEN','fy':'FY2025','work_type':'kepco_share_all_works',
            'utility_share':round(k['all_works_kepco_incl_td']/612505,4)})
with open(here/'output_shares.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
for o in out: print(o)
bld=[o['utility_share'] for o in out if o['work_type'] in ('interior_and_env_equipment','hvac_piping')]
dist=[o['utility_share'] for o in out if o['work_type']=='distribution_line']
print('building-services share range', min(bld), max(bld), '| distribution share range', min(dist), max(dist))
print('prediction (bldg < 0.20 and bldg < distribution in every year):', max(bld)<0.20 and max(bld)<min(dist))
