"""RUN-XE-03: emissions-accounting structures across clusters.
(a) share of Scope1+2 reduction coming from Scope2 (H-EIC-E-07 transfer); (b) Cat11 volatility vs sales (H-GCN-E-01/H-HVC-E-05 transfer);
(c) Cat2/capex ratio stability (H-PWR-E-07 transfer to RED); (d) Scope1+2 / Scope3 (H-TRS-E-008 transfer to TRG).
Usage: python3 run.py. Inputs: input_metrics.csv (ledger snapshot), input_eic_ghg_vintages.csv (RUN-EIC-E-03 input copy)."""
import csv, json, math, os, re, statistics as st
D=os.path.dirname(os.path.abspath(__file__))
rows=list(csv.DictReader(open(os.path.join(D,'input_metrics.csv'))))
def fy(p):
    m=re.search(r'(?:FY|^)(20\d\d)',p) or re.search(r'(20\d\d)',p); return int(m.group(1))
S={}
for r in rows:
    if '上期' in r['period'] or '〜FY' in r['period']: continue
    S.setdefault((r['company'],r['metric']),{})[fy(r['period'])]=float(r['value'])
out={}
# (a) Scope decomposition
def decomp(name,s1,s2,y0,y1):
    d1=s1[y1]-s1[y0]; d2=s2[y1]-s2[y0]; tot=d1+d2
    return dict(case=name,period=f'{y0}->{y1}',d_scope1=d1,d_scope2=d2,scope2_share_of_change=round(d2/tot,3) if tot else None,scope1_pct=round(d1/s1[y0]*100,1),scope2_pct=round(d2/s2[y0]*100,1))
a=[]
a.append(decomp('MEC(RED)',S[('MEC','ghg_scope1')],S[('MEC','ghg_scope2')],2019,2025))
a.append(decomp('MEC(RED)',S[('MEC','ghg_scope1')],S[('MEC','ghg_scope2')],2021,2025))
a.append(decomp('KANEMATSU(TRS)',S[('KANEMATSU','scope1_emissions')],S[('KANEMATSU','scope2_emissions')],2021,2025))
a.append(decomp('TOBU group(RED)',S[('TOBU_REAL_ESTATE','ghg_scope1_group')],S[('TOBU_REAL_ESTATE','ghg_scope2_group')],2024,2025))
eic=list(csv.DictReader(open(os.path.join(D,'input_eic_ghg_vintages.csv'))))
ex={int(r['fy']):r for r in eic if r['company_id']=='EXEO' and r['vintage']=='TCFD2026-06'}
a.append(decomp('EXEO(EIC,in-sample ref)',{k:float(v['scope1']) for k,v in ex.items()},{k:float(v['scope2_market']) for k,v in ex.items()},2020,2024))
kd={int(r['fy']):r for r in eic if r['company_id']=='KANDENKO'}
a.append(decomp('KANDENKO(EIC,in-sample ref)',{k:float(v['scope1']) for k,v in kd.items()},{k:float(v['scope2_market']) for k,v in kd.items()},2020,2024))
out['a_scope_decomposition']=a
# (b) Cat11 volatility vs sales
def sdl(d):
    ys=sorted(d); ch=[math.log(d[ys[i]]/d[ys[i-1]]) for i in range(1,len(ys)) if ys[i]-ys[i-1]==1]
    return (round(st.pstdev(ch),3) if len(ch)>=2 else None), len(ch)
rd=list(csv.DictReader(open(os.path.join(D,'input_gcn_sales.csv'))))
sales={}
for r in rd: sales.setdefault(r['company'],{})[int(r['fy'])]=float(r['sales_mjpy'])
b=[]
for co,key,sk in [('KAJIMA',('KAJIMA','scope3_cat11_emissions'),('KAJIMA',None)),('OBAYASHI',('OBAYASHI','co2_scope3_cat11_consolidated'),('OBAYASHI',None)),('SANKI',('SANKI','scope3_cat11_emissions'),('SANKI','net_sales_consolidated')),('EXEO',('EXEO','ghg_scope3_cat11_use_of_sold_products'),('EXEO','net_sales')),('MEC',('MEC','ghg_scope3_cat11_use_of_sold_products'),None)]:
    c=S.get(key,{})
    sv=sales.get(co) if sk and sk[1] is None else (S.get(sk,{}) if sk else {})
    sc,nc=sdl(c); ss,ns=sdl({y:v for y,v in sv.items() if y in c or y-1 in c}) if sv else (None,0)
    ys=sorted(c); mono=all(c[ys[i]]<c[ys[i-1]] for i in range(1,len(ys)))
    b.append(dict(company=co,years=ys,sd_dln_cat11=sc,n_cat11=nc,sd_dln_sales=ss,n_sales=ns,ratio=round(sc/ss,1) if sc and ss else None,monotone_decline=mono,max_yoy_increase_pct=round(max([(c[ys[i]]/c[ys[i-1]]-1)*100 for i in range(1,len(ys))]),1)))
out['b_cat11_volatility']=b
# (c) Cat2 / capex
cat2=S[('MEC','ghg_scope3_cat2_capital_goods')]; cap=S[('MEC','capex_total')]
ratio={y:round(cat2[y]/cap[y],3) for y in sorted(cat2) if y in cap}
vals=list(ratio.values())
out['c_cat2_per_capex_MEC']=dict(ratio_t_per_mjpy=ratio,cv=round(st.pstdev(vals)/st.mean(vals),3),max_yoy_change_pct=round(max(abs(vals[i]/vals[i-1]-1) for i in range(1,len(vals)))*100,1),jpower_reference='M-PWR-E-010 3.32 (CV<1%)')
# (d) Scope1+2 / Scope3 Sumitomo (values recorded in kt in the ledger)
s12=S[('SUMITOMO_CORP','scope1_scope2_total')][2025]; s3=S[('SUMITOMO_CORP','scope3_total')][2025]
out['d_scope12_over_scope3']=dict(SUMITOMO_CORP_FY2025=round(s12/s3,4),scope3_over_scope12=round(s3/s12,1),threshold_H_TRS_E_008='5% falsifier')
json.dump(out,open(os.path.join(D,'output.json'),'w'),ensure_ascii=False,indent=1)
print(json.dumps(out,ensure_ascii=False,indent=1))
