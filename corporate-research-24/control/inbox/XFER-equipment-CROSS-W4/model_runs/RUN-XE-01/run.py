"""RUN-XE-01: cross-cluster margin-driver test (H-HVC-E-01 vs H-EIC-E-11 vs H-GCN-E-09).
Usage: python3 run.py  (reads input_margin_panel.csv in the same dir; writes output_*.)"""
import csv, json, math, os, statistics as st
D=os.path.dirname(os.path.abspath(__file__))
rows=list(csv.DictReader(open(os.path.join(D,'input_margin_panel.csv'))))
def f(x):
    try: return float(x)
    except: return None
by={}
for r in rows: by.setdefault(r['company'],[]).append(r)
def corr(a,b):
    p=[(x,y) for x,y in zip(a,b) if x is not None and y is not None]
    if len(p)<4: return None,len(p)
    xs,ys=zip(*p); mx,my=st.mean(xs),st.mean(ys)
    sx=math.sqrt(sum((x-mx)**2 for x in xs)); sy=math.sqrt(sum((y-my)**2 for y in ys))
    return (round(sum((x-mx)*(y-my) for x,y in p)/(sx*sy),3) if sx and sy else None), len(p)
out={}; lines=[]
for co,rs in by.items():
    rs=sorted(rs,key=lambda r:int(r['fy']))
    fy=[int(r['fy']) for r in rs]; m=[f(r['margin']) for r in rs]; o=[f(r['orders']) for r in rs]; c=[f(r['completed']) for r in rs]; b=[f(r['backlog']) for r in rs]
    br=[(bb/cc if bb and cc else None) for bb,cc in zip(b,c)]
    dm=[None]+[(m[i]-m[i-1])*100 if m[i] is not None and m[i-1] is not None else None for i in range(1,len(m))]
    og=[None]+[(o[i]/o[i-1]-1) if o[i] and o[i-1] else None for i in range(1,len(o))]
    sg=[None]+[(c[i]/c[i-1]-1) if c[i] and c[i-1] else None for i in range(1,len(c))]
    br_l1=[None]+br[:-1]; dbr=[None]+[(br[i]-br[i-1]) if br[i] is not None and br[i-1] is not None else None for i in range(1,len(br))]
    dbr_l1=[None]+dbr[:-1]; dbr_l2=[None,None]+dbr[:-2]
    # exclude accounting break FY2021 (revenue recognition) for Japanese filers
    keep=[i for i in range(len(fy)) if fy[i]!=2021]
    pick=lambda a:[a[i] for i in keep]
    res={'n_years':len(fy),'fy':f"{fy[0]}-{fy[-1]}",
         'corr_dm_ordergrowth_t':corr(pick(dm),pick(og)),
         'corr_dm_backlogratio_t-1':corr(pick(dm),pick(br_l1)),
         'corr_dm_dbacklogratio_t-1':corr(pick(dm),pick(dbr_l1)),
         'corr_dm_dbacklogratio_t-2':corr(pick(dm),pick(dbr_l2)),
         'corr_dm_salesgrowth_t':corr(pick(dm),pick(sg)),
         'margin_change_2022_to_last_pt':(round((m[-1]-m[fy.index(2022)])*100,2) if 2022 in fy and m[-1] is not None and m[fy.index(2022)] is not None else None),
         'margin_change_2019_to_2023_pt':(round((m[fy.index(2023)]-m[fy.index(2019)])*100,2) if 2019 in fy and 2023 in fy and m[fy.index(2019)] is not None else None)}
    out[co]=res
    lines.append(co+' '+json.dumps(res,ensure_ascii=False))
# year-difference co-movement of margins across HVC firms 2022-2024 (incl. out-of-sample peer)
def dmap(co):
    rs=sorted(by[co],key=lambda r:int(r['fy'])); return {int(r['fy']):f(r['margin']) for r in rs}
tk,sk,dd=dmap('TAKASAGO'),dmap('SANKI'),dmap('DAIDAN(peer,out-of-sample)')
yrs=[2022,2023,2024]
d=lambda mp:[(mp[y]-mp[y-1])*100 for y in yrs]
out['peer_sync']={'years':yrs,'d_takasago':[round(x,2) for x in d(tk)],'d_sanki':[round(x,2) for x in d(sk)],'d_daidan':[round(x,2) for x in d(dd)],
 'corr_daidan_takasago':corr(d(dd)+[None],d(tk)+[None])[0] if False else round(st.correlation(d(dd),d(tk)),3),'corr_daidan_sanki':round(st.correlation(d(dd),d(sk)),3),
 'daidan_change_2022_2024_pt':round((dd[2024]-dd[2022])*100,2),'takasago_change_2022_2024_pt':round((tk[2024]-tk[2022])*100,2),'sanki_change_2022_2024_pt':round((sk[2024]-sk[2022])*100,2)}
# GCN vs specialists in the input-inflation window 2021->2023
gc={co:dmap(co) for co in ['KAJIMA','TAISEI','OBAYASHI','TAKENAKA']}
spec={'TAKASAGO':tk,'SANKI':sk,'KANDENKO':dmap('KANDENKO'),'DAIDAN':dd}
out['inflation_window_2021_2023']={'gcn_ordinary_margin_change_pt':{k:round((v[2023]-v[2021])*100,2) for k,v in gc.items() if 2023 in v and 2021 in v},
 'specialist_margin_change_pt':{k:round((v[2023]-v[2021])*100,2) for k,v in spec.items() if 2023 in v and 2021 in v and v[2021] is not None}}
json.dump(out,open(os.path.join(D,'output.json'),'w'),ensure_ascii=False,indent=1)
open(os.path.join(D,'output.txt'),'w').write('\n'.join(lines)+'\n'+json.dumps(out['peer_sync'],ensure_ascii=False)+'\n'+json.dumps(out['inflation_window_2021_2023'],ensure_ascii=False)+'\n')
print(open(os.path.join(D,'output.txt')).read())
