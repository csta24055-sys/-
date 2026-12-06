"""RUN-XE-02: where equipment (HVAC) knowledge sits, by the role of the legal body (J-STAGE affiliation counts 2015-2025).
Usage: python3 run.py. Inputs: input_jstage_affil_counts.csv (API totalResults; 'NA'/'0(status...)' = 0 hits), input_org_roles.csv."""
import csv, json, os, statistics as st
D=os.path.dirname(os.path.abspath(__file__))
def n(x):
    try: return int(x)
    except: return 0
cnt={}
for r in csv.DictReader(open(os.path.join(D,'input_jstage_affil_counts.csv'))):
    cnt.setdefault(r['affil'],{})[r['query']]=n(r['totalResults'])
roles=list(csv.DictReader(open(os.path.join(D,'input_org_roles.csv'))))
tab=[]
for r in roles:
    c=cnt.get(r['affil'],{})
    allp=c.get('all',0); h=c.get('hvac',0)
    tab.append(dict(affil=r['affil'],cluster=r['cluster'],role=r['body_role'],demand_side=r['demand_side_business'],all=allp,hvac=h,hvac_share=round(h/allp,3) if allp else None,dc=c.get('dc',0),storage=c.get('storage',0),storage_dr=c.get('storage_dr',0),storage_sc=c.get('storage_sc',0),storage_ps=c.get('storage_ps',0)))
# correction: 三菱地所 substring includes 三菱地所設計 -> body-only upper bound = difference
m=next(t for t in tab if t['affil']=='三菱地所'); d=next(t for t in tab if t['affil']=='三菱地所設計')
m['hvac_body_only_upper']=m['hvac']-d['hvac']; m['all_body_only_upper']=m['all']-d['all']
# role vs. presence of hvac research (>=5 hits)
def summ(key):
    g={}
    for t in tab:
        g.setdefault(t[key],[]).append(t)
    return {k:{'orgs':len(v),'with_hvac>=5':sum(1 for t in v if (t.get('hvac_body_only_upper',t['hvac']))>=5),'median_hvac':st.median([t.get('hvac_body_only_upper',t['hvac']) for t in v])} for k,v in g.items()}
by_role=summ('role'); by_demand=summ('demand_side')
# demand-side business present but body is capital holder -> counter to 'demand-side business drives body research'
dem_cap=[t['affil'] for t in tab if t['demand_side']=='yes' and t['role']=='capital_holder' and t.get('hvac_body_only_upper',t['hvac'])<5]
# storage vocabulary: utilities vs gas
def pool(names,k): return sum(next(t for t in tab if t['affil']==a)[k] for a in names)
U=['東京電力','関西電力','中部電力']; G=['東京ガス','大阪ガス','東邦ガス']
voc={g:{'storage':pool(x,'storage'),'dr':pool(x,'storage_dr'),'supply_demand_adj':pool(x,'storage_sc'),'load_leveling':pool(x,'storage_ps')} for g,x in (('utilities',U),('gas',G))}
for g in voc:
    s=voc[g]['storage']; voc[g].update({k+'_rate':round(voc[g][k]/s,3) for k in ('dr','supply_demand_adj','load_leveling')})
dc={t['affil']:t['dc'] for t in tab if t['dc']}
out=dict(table=tab,by_role=by_role,by_demand_side=by_demand,demand_side_but_capital_holder_without_hvac=dem_cap,storage_vocabulary=voc,dc_hvac_hits=dc)
json.dump(out,open(os.path.join(D,'output.json'),'w'),ensure_ascii=False,indent=1)
with open(os.path.join(D,'output_table.csv'),'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(tab[0].keys())+['hvac_body_only_upper','all_body_only_upper']); w.writeheader(); w.writerows(tab)
print(json.dumps({k:v for k,v in out.items() if k!='table'},ensure_ascii=False,indent=1))
