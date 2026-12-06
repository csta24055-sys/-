import csv, statistics as st, sys, os
d={}
here=os.path.dirname(os.path.abspath(__file__))
for r in csv.DictReader(open(os.path.join(here,'input.csv'),encoding='utf-8')):
    d.setdefault(r['series'],{})[r['fy']]=float(r['value'])
out=[]
def add(k,v,note): out.append((k,round(v,4),note))
imp=d['capex_improvement']; tot=d['capex_total']
yrs=[f'FY{y}' for y in range(2018,2026)]
for y in yrs: add(f'improvement_share_{y}',imp[y]/tot[y],'既存設備改良工事費/連結設備投資')
add('improvement_cagr_FY2018_FY2024',(imp['FY2024']/imp['FY2018'])**(1/6)-1,'年率')
add('improvement_cagr_FY2018_FY2025',(imp['FY2025']/imp['FY2018'])**(1/7)-1,'年率')
for a,b,lab in [(2018,2024,'FY2018-2024'),(2018,2025,'FY2018-2025')]:
    w=[f'FY{y}' for y in range(a,b+1)]
    add(f'improvement_cv_{lab}',st.pstdev([imp[y] for y in w])/st.mean([imp[y] for y in w]),'変動係数（母標準偏差/平均）同一窓')
    add(f'capex_total_cv_{lab}',st.pstdev([tot[y] for y in w])/st.mean([tot[y] for y in w]),'変動係数（母標準偏差/平均）同一窓')
for i in range(1,len(yrs)):
    add(f'chg_improvement_{yrs[i]}',imp[yrs[i]]/imp[yrs[i-1]]-1,'前年比')
add('chg_capex_total_FY2025',tot['FY2025']-tot['FY2024'],'百万円差')
for s in ['seg_generation','seg_transmission','seg_overseas','seg_peripheral']:
    add(f'delta_{s}_FY2025',d[s]['FY2025']-d[s]['FY2024'],'百万円差（FY2025-FY2024）')
    add(f'share_of_total_increase_{s}',(d[s]['FY2025']-d[s]['FY2024'])/(tot['FY2025']-tot['FY2024']),'総額増加への寄与比')
    add(f'share_{s}_FY2025',d[s]['FY2025']/tot['FY2025'],'総額比')
for y in ['FY2023','FY2024','FY2025']:
    add(f'ash_per_coal_{y}',d['coal_ash'][y]/d['coal_use'][y],'石炭灰/石炭使用量')
with open(os.path.join(here,'output.csv'),'w',encoding='utf-8',newline='') as f:
    w=csv.writer(f); w.writerow(['key','value','note']); w.writerows(out)
for k,v,n in out: print(k,v,n)
