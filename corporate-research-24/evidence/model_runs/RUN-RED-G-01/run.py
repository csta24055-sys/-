"""RUN-RED-G-01: MEC segment volatility & crisis-year capex allocation (FY2005-FY2025), Tobu segment transfer test.
No network. Reads input/*.csv, writes output/*.csv and output/summary.json. stdlib only."""
import csv, json, statistics as st
from pathlib import Path
D = Path(__file__).resolve().parent
def load(n): return list(csv.DictReader(open(D/'input'/n, encoding='utf-8')))
def f(x): return float(x) if x not in ('', None) else None
def detrended_cv(ys):
    n=len(ys); xs=list(range(n)); mx=st.mean(xs); my=st.mean(ys)
    b=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs); a=my-b*mx
    res=[y-(a+b*x) for x,y in zip(xs,ys)]
    return st.pstdev(res)/abs(my)
def max_decline(ys):
    peak=ys[0]; worst=0.0
    for y in ys:
        peak=max(peak,y)
        if peak>0: worst=min(worst,(y-peak)/peak)
    return worst
out={}
mec=load('mec_segments.csv')
segs=['stock_op','residential_op','overseas_op']
vol=[]
for s in segs:
    ys=[f(r[s]) for r in mec]
    vol.append({'segment':s,'n':len(ys),'mean':round(st.mean(ys)),'cv':round(st.pstdev(ys)/abs(st.mean(ys)),3),
                'detrended_cv':round(detrended_cv(ys),3),'max_decline_from_peak':round(max_decline(ys),3),
                'min':min(ys),'years_negative':sum(1 for y in ys if y<0)})
out['mec_volatility_FY2005_2025']=vol
# sub-period robustness: FY2010-2025 (post management approach)
sub=[r for r in mec if int(r['fy'])>=2010]
out['mec_volatility_FY2010_2025']=[{'segment':s,'cv':round(st.pstdev([f(r[s]) for r in sub])/st.mean([f(r[s]) for r in sub]),3),
    'detrended_cv':round(detrended_cv([f(r[s]) for r in sub]),3)} for s in segs]
by={int(r['fy']):r for r in mec}
def chg(a,b,k): return round(f(by[b][k])/f(by[a][k])-1,3)
crises={'GFC_FY2007_to_FY2009':(2007,2009),'GFC_FY2007_to_FY2008':(2007,2008),'COVID_FY2019_to_FY2020':(2019,2020)}
cr={}
for name,(a,b) in crises.items():
    cr[name]={'op_change':{k:chg(a,b,k) for k in ['stock_op','overseas_op','total_op']},
              'op_residential':[f(by[a]['residential_op']),f(by[b]['residential_op'])],
              'capex_change':{k:chg(a,b,k) for k in ['stock_capex','residential_capex','overseas_capex','total_capex']},
              'stock_capex_share':[round(f(by[a]['stock_capex'])/f(by[a]['total_capex']),3),round(f(by[b]['stock_capex'])/f(by[b]['total_capex']),3)],
              'overseas_capex_share':[round(f(by[a]['overseas_capex'])/f(by[a]['total_capex']),3),round(f(by[b]['overseas_capex'])/f(by[b]['total_capex']),3)]}
out['mec_crisis']=cr
# share series
rows=[]
for r in mec:
    t=f(r['total_capex'])
    rows.append({'fy':r['fy'],'regime':r['regime'],'stock_capex_share':round(f(r['stock_capex'])/t,3),'overseas_capex_share':round(f(r['overseas_capex'])/t,3),
                 'residential_capex_share':round(f(r['residential_capex'])/t,3),
                 'marunouchi_capex_share':round(f(r['marunouchi_capex'])/t,3) if r['marunouchi_capex'] else '',
                 'marunouchi_op_share_of_segments':round(f(r['marunouchi_op'])/(f(r['stock_op'])+f(r['residential_op'])+f(r['overseas_op'])),3) if r['marunouchi_op'] else ''})
with open(D/'output'/'mec_capex_shares.csv','w',encoding='utf-8',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=rows[0].keys(),lineterminator='\n'); w.writeheader(); w.writerows(rows)
# Tobu transfer test
tb=load('tobu_segments.csv'); tv=[]
for s in ['transport_op','leisure_op','realestate_op','retail_op','other_op']:
    ys=[f(r[s]) for r in tb]
    tv.append({'segment':s,'cv':round(st.pstdev(ys)/abs(st.mean(ys)),3),'covid_FY2020_vs_FY2019':round(ys[5]/ys[4]-1,3),'min':min(ys)})
out['tobu_volatility_FY2015_2025']=tv
json.dump(out,open(D/'output'/'summary.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(json.dumps(out,ensure_ascii=False,indent=1))
