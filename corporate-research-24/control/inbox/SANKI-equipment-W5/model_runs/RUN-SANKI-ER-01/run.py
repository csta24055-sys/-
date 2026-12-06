# RUN-SANKI-ER-01: origin re-validation of H-HVC-E-01 after K-XE-007 (SANKI-equipment-W5)
import csv, json, statistics as st, sys, os
here=os.path.dirname(os.path.abspath(__file__))
rows=list(csv.DictReader(open(os.path.join(here,'input_panel.csv'))))
d={}
for r in rows:
    d.setdefault(r['company'],{})[int(r['fy'])]=dict(o=float(r['orders']),c=float(r['completed']),b=float(r['backlog']),m=float(r['margin']))
def corr(a,b):
    ma,mb=st.mean(a),st.mean(b); num=sum((x-ma)*(y-mb) for x,y in zip(a,b)); den=(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))**.5
    return round(num/den,3) if den else None
out={}
for c,v in d.items():
    ys=sorted(v); res={'years':[],'BR':{},'dM_pt':{},'dBR':{},'order_growth':{}}
    for y in ys:
        res['BR'][y]=round(v[y]['b']/v[y]['c'],3)
        if y-1 in v:
            res['dM_pt'][y]=round(100*(v[y]['m']-v[y-1]['m']),2); res['dBR'][y]=round(res['BR'][y]-v[y-1]['b']/v[y-1]['c'],3); res['order_growth'][y]=round(v[y]['o']/v[y-1]['o']-1,3)
    tests={}
    for name,f in [('og_t',lambda y:res['order_growth'].get(y)),('og_t-1',lambda y:res['order_growth'].get(y-1)),('og_t-2',lambda y:res['order_growth'].get(y-2)),('dBR_t-1',lambda y:res['dBR'].get(y-1)),('BR_t-1',lambda y:res['BR'].get(y-1))]:
        A=[];B=[]
        for y in res['dM_pt']:
            if y==2021: continue  # revenue recognition standard change (as RUN-XE-01)
            x=f(y)
            if x is not None: A.append(res['dM_pt'][y]); B.append(x)
        tests[name]=[corr(A,B),len(A)] if len(A)>=3 else [None,len(A)]
    res['corr_dM_with']=tests; out[c]=res
# falsifier check of H-HVC-E-01: years where >=2 companies have falling BR AND >=2 companies have dM>=+2pt (same companies)
fz=[]
allyears=sorted(set(y for c in out for y in out[c]['dBR']))
for y in allyears:
    both=[c for c in out if out[c]['dBR'].get(y) is not None and out[c]['dBR'][y]<0 and out[c]['dM_pt'].get(y,0)>=2]
    if len(both)>=2: fz.append({'fy':y,'companies':both})
out['falsifier_hits']=fz
json.dump(out,open(os.path.join(here,'output.json'),'w'),ensure_ascii=False,indent=1,default=str)
for c in ('SANKI','TAKASAGO'): print(c,out[c]['corr_dM_with'])
print('falsifier_hits',fz)
