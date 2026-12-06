"""RUN-RED-G-02: MJD dependence on parent. (A) design segment group-internal revenue share FY2004-FY2019 and
lead-lag Spearman vs MEC total capex; (B) MJD public notices FY2016-FY2025: parent-share upper bound,
deposit/parent-AR substitution, implied distributions, parent sales vs MEC stock capex. stdlib only, no network."""
import csv, json, statistics as st
from pathlib import Path
D = Path(__file__).resolve().parent
def load(n): return list(csv.DictReader(open(D/'input'/n, encoding='utf-8')))
def f(x): return float(x) if x not in ('',None) else None
def rank(v):
    s=sorted(range(len(v)),key=lambda i:v[i]); r=[0]*len(v); i=0
    while i<len(s):
        j=i
        while j+1<len(s) and v[s[j+1]]==v[s[i]]: j+=1
        for k in range(i,j+1): r[s[k]]=(i+j)/2+1
        i=j+1
    return r
def spearman(a,b):
    ra,rb=rank(a),rank(b); return st.correlation(ra,rb)
def perm_p(a,b,n=5000,seed=7):
    import random; rnd=random.Random(seed); obs=abs(spearman(a,b)); c=0; bb=list(b)
    for _ in range(n):
        rnd.shuffle(bb)
        if abs(spearman(a,bb))>=obs: c+=1
    return (c+1)/(n+1)
out={}
ds=load('design_segment.csv')
A=[r for r in ds if r['total_rev']]
shares=[{'fy':r['fy'],'internal_rev':f(r['total_rev'])-f(r['external_rev']),'internal_share':round(1-f(r['external_rev'])/f(r['total_rev']),3)} for r in A]
out['design_internal_share']={'min':min(s['internal_share'] for s in shares),'max':max(s['internal_share'] for s in shares),
    'mean':round(st.mean(s['internal_share'] for s in shares),3),'n':len(shares),'years_external_majority':sum(1 for s in shares if s['internal_share']<0.5)}
cap={int(r['fy']):f(r['mec_total_capex']) for r in ds}
ll={}
for k in range(0,4):
    xs=[s['internal_rev'] for s in shares if int(s['fy'])+k in cap]
    ys=[cap[int(s['fy'])+k] for s in shares if int(s['fy'])+k in cap]
    rho=spearman(xs,ys); ll[f'internal_rev(t)_vs_capex(t+{k})']={'n':len(xs),'rho':round(rho,3),'perm_p':round(perm_p(xs,ys),3)}
# also design OP vs capex
for k in range(0,4):
    pts=[(f(r['segment_op']),cap[int(r['fy'])+k]) for r in A if r['segment_op'] and int(r['fy'])+k in cap]
    xs,ys=zip(*pts); ll[f'design_op(t)_vs_capex(t+{k})']={'n':len(xs),'rho':round(spearman(xs,ys),3),'perm_p':round(perm_p(list(xs),list(ys)),3)}
out['lead_lag']=ll

# robustness: first differences (removes common upward trend)
fd={}
iv={int(s['fy']):s['internal_rev'] for s in shares}
for k in range(0,4):
    pts=[(iv[y]-iv[y-1],cap[y+k]-cap[y+k-1]) for y in iv if y-1 in iv and y+k in cap and y+k-1 in cap]
    xs,ys=zip(*pts); fd[f'd_internal_rev(t)_vs_d_capex(t+{k})']={'n':len(xs),'rho':round(spearman(xs,ys),3),'perm_p':round(perm_p(list(xs),list(ys)),3)}
out['lead_lag_first_diff']=fd
mj=load('mjd_notices.csv'); rows=[]
for i,r in enumerate(mj):
    d={'fy':r['fy']}
    d['deposit_plus_parent_ar']=f(r['deposit_cms'])+f(r['ar_parent'])
    d['deposit_over_cash']=round(f(r['deposit_cms'])/f(r['cash']),2)
    d['parent_ar_days']=round(f(r['ar_parent'])/f(r['sales_to_parent'])*365)
    d['parent_share_upper_bound']=round(f(r['sales_to_parent'])/f(r['progress_revenue']),3) if r['progress_revenue'] else ''
    if i>0:
        dist=f(r['net_income'])-(f(r['net_assets'])-f(mj[i-1]['net_assets']))
        d['implied_distribution']=round(dist); d['implied_payout']=round(dist/f(r['net_income']),2)
    rows.append(d)
with open(D/'output'/'mjd_derived.csv','w',encoding='utf-8',newline='') as fh:
    keys=['fy','deposit_plus_parent_ar','deposit_over_cash','parent_ar_days','parent_share_upper_bound','implied_distribution','implied_payout']
    w=csv.DictWriter(fh,fieldnames=keys,lineterminator='\n'); w.writeheader(); [w.writerow({k:x.get(k,'') for k in keys}) for x in rows]
dep=[f(r['deposit_cms']) for r in mj]; par=[f(r['ar_parent']) for r in mj]
out['mjd']={'deposit_vs_parent_ar_pearson':round(st.correlation(dep,par),3),'deposit_vs_parent_ar_spearman':round(spearman(dep,par),3),
 'perm_p':round(perm_p(dep,par),3),
 'sum_cv':round(st.pstdev([a+b for a,b in zip(dep,par)])/st.mean([a+b for a,b in zip(dep,par)]),3),
 'deposit_cv':round(st.pstdev(dep)/st.mean(dep),3),'parent_ar_cv':round(st.pstdev(par)/st.mean(par),3),
 'deposit_gt_cash_years':sum(1 for r in mj if f(r['deposit_cms'])>f(r['cash'])),'n':len(mj),
 'sales_to_parent_range':[min(f(r['sales_to_parent']) for r in mj),max(f(r['sales_to_parent']) for r in mj)],
 'secondee_burden_years_reported':sum(1 for r in mj if r['secondee_bonus_burden'])}
sp={}
for k in range(-1,3):
    pts=[(f(r['sales_to_parent']),f(s['mec_stock_capex'])) for r in mj for s in mj if int(s['fy'])==int(r['fy'])+k]
    xs,ys=zip(*pts); sp[f'parent_sales(t)_vs_stock_capex(t+{k})']={'n':len(xs),'rho':round(spearman(xs,ys),3),'perm_p':round(perm_p(list(xs),list(ys)),3)}
out['mjd_parent_sales_vs_mec_stock_capex']=sp
json.dump(out,open(D/'output'/'summary.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(json.dumps(out,ensure_ascii=False,indent=1)); print(open(D/'output'/'mjd_derived.csv').read())
