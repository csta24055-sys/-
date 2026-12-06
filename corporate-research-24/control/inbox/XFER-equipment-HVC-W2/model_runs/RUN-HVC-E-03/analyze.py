"""RUN-HVC-E-03: 産業空調受注の変動性と2社同期性（H-SANKI-E-02、H-TAKASAGO-E-01の顧客集中予測の補助）。外部の半導体投資指標は未取得のため、同業2社の産業受注の同期性と、非産業受注との変動幅比較で代替。ネットワーク不使用。"""
import csv, os, json, statistics as st, math
D=os.path.dirname(os.path.abspath(__file__))
P=[r for r in csv.DictReader(open(os.path.join(D,'input_panel.csv')))]
def f(x): return float(x) if x not in ('',None) else None
def corr(a,b):
    ma,mb=st.mean(a),st.mean(b); return sum((x-ma)*(y-mb) for x,y in zip(a,b))/(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))**0.5
out={}; g={}
for co in ('TK','SK'):
    d={int(r['fy']):r for r in P if r['company']==co}
    yrs=sorted(d)
    ind={y:f(d[y]['ind_orders']) for y in yrs}; tot={y:f(d[y]['par_orders']) for y in yrs if f(d[y]['par_orders'])}
    non={y:tot[y]-ind[y] for y in tot}
    gi=[math.log(ind[y]/ind[y-1]) for y in yrs if y-1 in ind]; gn=[math.log(non[y]/non[y-1]) for y in yrs if y in non and y-1 in non]
    g[co]={y:math.log(ind[y]/ind[y-1]) for y in yrs if y-1 in ind}
    out[co]={'years':[yrs[0],yrs[-1]],'sd_logyoy_industrial_orders':round(st.pstdev(gi),3),'sd_logyoy_nonindustrial_orders':round(st.pstdev(gn),3),
             'ratio':round(st.pstdev(gi)/st.pstdev(gn),2),'industrial_orders':{y:ind[y] for y in yrs},
             'peak_to_trough':[(y,round(math.exp(g[co][y])-1,3)) for y in sorted(g[co]) if abs(g[co][y])>0.15]}
ys=sorted(set(g['TK'])&set(g['SK']))
out['sync']={'corr_logyoy_ind_orders_TK_SK':round(corr([g['TK'][y] for y in ys],[g['SK'][y] for y in ys]),3),'n':len(ys),'years':[ys[0],ys[-1]],
             'same_sign_years':sum(1 for y in ys if g['TK'][y]*g['SK'][y]>0)}
json.dump(out,open(os.path.join(D,'output.json'),'w'),ensure_ascii=False,indent=1)
print(json.dumps(out,ensure_ascii=False))
