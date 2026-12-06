"""RUN-RED-G-03: capital/labour legal separation across the RED cluster (FY2025 cross-section),
TOBU_REAL_ESTATE asset/geography series FY2016-FY2025, MEC parent/consolidated headcount ratio FY1999-FY2025.
stdlib only, no network."""
import csv, json, statistics as st
from pathlib import Path
D = Path(__file__).resolve().parent
def load(n): return list(csv.DictReader(open(D/'input'/n, encoding='utf-8')))
out={}
cl=[]
for r in load('capital_labour.csv'):
    h=float(r['headcount_unit'])/float(r['headcount_ref']); v=float(r['revenue_unit'])/float(r['revenue_ref']); a=float(r['fixed_assets_unit'])/float(r['assets_ref'])
    cl.append({'unit':r['unit'],'headcount_share':round(h,3),'revenue_share':round(v,3)+(0 if r['revenue_is_lower_bound']=='0' else 0),'revenue_share_is_lower_bound':r['revenue_is_lower_bound']=='1',
               'fixed_asset_share':round(a,3),'labour_minus_capital':round(h-a,3),'ordering':'H>R>A' if h>v>a else ('A>R>H' if a>v>h else 'other')})
out['capital_labour']=cl
ta=load('tobu_re_assets.csv'); rows=[]
for r in ta:
    rows.append({'fy':r['fy'],'land_bv_per_m2_mJPY':round(float(r['land_bv'])/float(r['land_area_m2']),3),'owned_fixed_bv':int(r['land_bv'])+int(r['building_bv']),
                 'leased_land_m2':int(r['leased_land_m2']),'main_location':r['main_location'],'segment_employees':int(r['segment_employees']),'segment_temps':int(r['segment_temps'])})
with open(D/'output'/'tobu_re_derived.csv','w',encoding='utf-8',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=rows[0].keys(),lineterminator='\n'); w.writeheader(); w.writerows(rows)
out['tobu_re']={'land_bv_per_m2_multiple_FY2016_to_FY2025':round(rows[-1]['land_bv_per_m2_mJPY']/rows[0]['land_bv_per_m2_mJPY'],2),
  'owned_area_growth':round(float(ta[-1]['land_area_m2'])/float(ta[0]['land_area_m2'])-1,3),
  'leased_land_multiple_FY2020_to_FY2025':round(float(ta[-1]['leased_land_m2'])/float(ta[4]['leased_land_m2']),1),
  'years_owned_bv_declined':[r['fy'] for i,r in enumerate(rows) if i>0 and r['owned_fixed_bv']<rows[i-1]['owned_fixed_bv']],
  'segment_employees_FY2019_2025_range':[min(r['segment_employees'] for r in rows[3:]),max(r['segment_employees'] for r in rows[3:])],
  'segment_temps_FY2016_2025_range':[min(r['segment_temps'] for r in rows),max(r['segment_temps'] for r in rows)]}
mh=load('mec_headcount.csv')
out['mec_parent_ratio']=[{'fy':r['fy'],'ratio':round(int(r['parent_headcount'])/int(r['consolidated_headcount']),3)} for r in mh]
out['mec_parent_ratio_max']=max(x['ratio'] for x in out['mec_parent_ratio'])
json.dump(out,open(D/'output'/'summary.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(json.dumps(out,ensure_ascii=False,indent=1))
