# RUN-JPOWER-ER-01: ratios used in JPOWER equipment W5 report. Usage: python3 run.py (reads input.csv, writes output.csv)
import csv, math, statistics as st
d={}
for r in csv.DictReader(open('input.csv',encoding='utf-8')):
    d[(r['series'],r['fy'])]=float(r['value'])
out=[]
def add(k,v,note): out.append((k,round(v,4),note))
for fy in ['FY2018','FY2019','FY2020','FY2021','FY2022','FY2024']:
    add(f'improvement_share_{fy}', d[('capex_improvement',fy)]/d[('capex_total',fy)], '既存設備改良工事費/連結設備投資')
add('improvement_cagr_FY2018_FY2024',(d[('capex_improvement','FY2024')]/d[('capex_improvement','FY2018')])**(1/6)-1,'年率')
imp=[d[('capex_improvement',f)] for f in ['FY2018','FY2019','FY2020','FY2021','FY2022','FY2024']]
add('improvement_cv',st.pstdev(imp)/st.mean(imp),'変動係数（FY2023欠測）')
tot=[d[('capex_total',f)] for f in ['FY2018','FY2019','FY2020','FY2021','FY2022','FY2023','FY2024','FY2025']]
add('capex_total_cv',st.pstdev(tot)/st.mean(tot),'FY2018-2025')
for fy in ['FY2023','FY2024','FY2025']:
    c=d[('coal_use',fy)]
    add(f'nox_per_coal_{fy}', d[('nox',fy)]*1e3/(c*1e4)*1e3,'kg/t')
    add(f'sox_per_coal_{fy}', d[('sox',fy)]*1e3/(c*1e4)*1e3,'kg/t')
    add(f'dust_per_coal_{fy}', d[('dust',fy)]*1e3/(c*1e4)*1e3,'kg/t')
    add(f'co2dom_per_coal_{fy}', d[('scope1_domestic',fy)]/c,'t/t')
    add(f'scope12_loc_{fy}', d[('scope1_total',fy)]+d[('scope2_location',fy)],'万t')
for a,b in [('FY2023','FY2024'),('FY2024','FY2025')]:
    for s in ['scope1_total','scope1_domestic','scope1_overseas','scope3_cat11','coal_use','generation']:
        add(f'chg_{s}_{a}_{b}', d[(s,b)]/d[(s,a)]-1,'前年比')
    s12a=d[('scope1_total',a)]+d[('scope2_location',a)]; s12b=d[('scope1_total',b)]+d[('scope2_location',b)]
    add(f'chg_scope12_loc_{a}_{b}', s12b/s12a-1,'前年比')
add('jstage_hvac_share_all', d[('jstage_hvac','ALL')]/d[('jstage_all','ALL')],'空調/全件')
add('jstage_hvac_share_2015_2025', d[('jstage_hvac','2015-2025')]/d[('jstage_all','2015-2025')],'空調/全件')
for s in ['dam','boiler','gasification','pumped','coalash','desulf']:
    add(f'jstage_{s}_over_hvac', d[(f'jstage_{s}','ALL')]/d[('jstage_hvac','ALL')],'倍')
w=csv.writer(open('output.csv','w',encoding='utf-8',newline='')); w.writerow(['key','value','note']); w.writerows(out)
for o in out: print(*o)
