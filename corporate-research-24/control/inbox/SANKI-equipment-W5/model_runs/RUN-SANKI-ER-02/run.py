# RUN-SANKI-ER-02: Cat11 / Cat1 intensity path and Scope1+2 year-on-year changes (SANKI-equipment-W5)
import csv, json, os
here=os.path.dirname(os.path.abspath(__file__))
rows=list(csv.DictReader(open(os.path.join(here,'input.csv'))))
out={'cat11_intensity_t_per_mjpy':{},'cat1_intensity':{},'cat11_yoy':{},'cat11_share_of_scope3':{},'scope12_yoy':{},'scope2_yoy':{},'scope1_yoy':{},'energy_yoy':{}}
prev=None
for r in rows:
    y=r['fy']; s=float(r['sales_consolidated_mjpy'])
    out['cat11_intensity_t_per_mjpy'][y]=round(float(r['cat11_t'])/s,2)
    out['cat1_intensity'][y]=round(float(r['cat1_t'])/s,3)
    out['cat11_share_of_scope3'][y]=round(float(r['cat11_t'])/float(r['scope3_t']),4)
    if prev:
        for k,col in [('cat11_yoy','cat11_t'),('scope12_yoy','scope12_t'),('scope2_yoy','scope2_t'),('scope1_yoy','scope1_t'),('energy_yoy','energy_mwh')]:
            if r[col] and prev[col]: out[k][y]=round(float(r[col])/float(prev[col])-1,3)
    prev=r
ci=list(out['cat11_intensity_t_per_mjpy'].values())
out['cat11_intensity_monotone_decreasing']=all(b<a for a,b in zip(ci,ci[1:]))
out['cat11_intensity_change_2020_2025']=round(ci[-1]/ci[0]-1,3)
out['scope12_years_abs_change_gt_5pct']=[y for y,v in out['scope12_yoy'].items() if abs(v)>0.05]
json.dump(out,open(os.path.join(here,'output.json'),'w'),ensure_ascii=False,indent=1)
print(json.dumps(out,ensure_ascii=False))
