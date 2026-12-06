"""RUN-PWR-E-05: J-POWER環境・GHG指標の比率検定（H-JPOWER-E-01/02/03 と WLC系仮説の資本財按分）。ネットワーク不使用。
注意: FY2022はINPUT/OUTPUT図の『CO2：燃料の燃焼』（国内、出資比率相当）でFY2023以降のScope1国内発電事業と定義が近いが同一でない。
"""
import csv, pathlib, statistics as st
here=pathlib.Path(__file__).parent
d={}
for r in csv.DictReader(open(here/'input_jpower.csv',encoding='utf-8')):
    d[(r['fy'],r['variable'])]=float(r['value'])
FY=['FY2022','FY2023','FY2024','FY2025']
out=[]
def add(fy,k,v): out.append({'fy':fy,'metric':k,'value':round(v,4)})
for fy in FY:
    co2=d.get((fy,'scope1_domestic')) or d.get((fy,'co2_fuel_combustion_domestic'))
    add(fy,'co2_per_coal_t_per_t',co2/d[(fy,'coal_use')])
    add(fy,'nox_kg_per_t_coal',d[(fy,'nox')]*1e6/(d[(fy,'coal_use')]*1e4))
    add(fy,'sox_kg_per_t_coal',d[(fy,'sox')]*1e6/(d[(fy,'coal_use')]*1e4))
    add(fy,'coal_ash_util_pct',d[(fy,'coal_ash_util')])
    if (fy,'scope3_cat2') in d:
        add(fy,'cat2_t_per_mjpy',d[(fy,'scope3_cat2')]*1e4/d[(fy,'capex_consolidated')])
for fy in ['FY2024','FY2025']:
    p={'FY2024':'FY2023','FY2025':'FY2024'}[fy]
    add(fy,'nox_intensity_change',d[(fy,'nox_intensity')]/d[(p,'nox_intensity')]-1)
    add(fy,'sox_intensity_change',d[(fy,'sox_intensity')]/d[(p,'sox_intensity')]-1)
add('FY2025','scope2_ex_pumping_change_vs_FY2024',(d[('FY2025','scope2_location')]-d[('FY2025','pumping_scope2_location')])/d[('FY2024','scope2_location')]-1)
with open(here/'output_metrics.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=['fy','metric','value']); w.writeheader(); w.writerows(out)
for o in out: print(o)
def ser(m): return [o['value'] for o in out if o['metric']==m]
for m in ['co2_per_coal_t_per_t','cat2_t_per_mjpy','nox_kg_per_t_coal','sox_kg_per_t_coal']:
    s=ser(m); print(m,'CV=',round(st.pstdev(s)/st.mean(s),4),'range',min(s),max(s))
