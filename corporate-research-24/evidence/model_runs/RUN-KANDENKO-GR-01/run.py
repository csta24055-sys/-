# RUN-KANDENKO-GR-01: KANDENKO-general-W5 out-of-sample checks for H-XG-01, H-XG-02, H-EIC-G-002
import csv, math, sys, os
d = os.path.dirname(os.path.abspath(__file__))
def rd(f): return list(csv.DictReader(open(os.path.join(d, f), encoding='utf-8')))
P = {int(r['fy']): r for r in rd('input_kandenko_panel_RUN-EIC-G-01.csv')}
D = {int(r['fy']): float(r['kenchiku_sogo']) for r in rd('input_mlit_deflator_RUN-XG-02.csv')}
N = {(r['item'], r['period']): float(r['value']) for r in rd('input_new_W5.csv')}
m = {t: 100*float(P[t]['op_cons'])/float(P[t]['sales_cons']) for t in P}
dp = {t: math.log(D[t]/D[t-1]) for t in D if t-1 in D}
def rank(x):
    s = sorted(range(len(x)), key=lambda i: x[i]); r=[0]*len(x)
    for k,i in enumerate(s): r[i]=k+1
    return r
def corr(a,b):
    n=len(a); ma=sum(a)/n; mb=sum(b)/n
    sa=math.sqrt(sum((x-ma)**2 for x in a)); sb=math.sqrt(sum((y-mb)**2 for y in b))
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/(sa*sb) if sa*sb else float('nan')
print('[A] H-XG-01 out-of-sample (FY2005-FY2010; author window was FY2011-FY2025)')
print('  KANDENKO OPM:', ' '.join(f'{t}:{m[t]:.2f}' for t in range(2004, 2012)))
print('  deflator dlnP (kenchiku_sogo):', ' '.join(f'{t}:{100*dp[t]:+.1f}%' for t in range(2005, 2012)))
for k in (0,1,2):
    ts=[t for t in range(2005,2011) if t-k in dp and t-k-1>=2004]
    a=[m[t]-m[t-1] for t in ts]; b=[dp[t-k] for t in ts]
    print(f'  k={k}: years={ts[0]}-{ts[-1]} n={len(ts)} pearson r={corr(a,b):+.2f} spearman={corr(rank(a),rank(b)):+.2f}')
G = {}
for r in rd('input_gcn_panel_RUN-GCN-G-01.csv'):
    try: G.setdefault(r['company'],{})[int(r['fy'])]=100*float(r['con_ordinary'])/float(r['con_sales'])
    except: pass
print('  calm years (dlnP<2%): GCN median d(ordinary margin) vs KANDENKO dOPM')
for t in (2009, 2010, 2011, 2012):
    ch=sorted(G[c][t]-G[c][t-1] for c in G if t in G[c] and t-1 in G[c])
    med=ch[len(ch)//2] if len(ch)%2 else (ch[len(ch)//2-1]+ch[len(ch)//2])/2
    print(f'   FY{t}: dlnP={100*dp[t]:+.1f}% GCN n={len(ch)} median={med:+.2f}pt KANDENKO={m[t]-m[t-1]:+.2f}pt same_sign={ (med>0)==(m[t]-m[t-1]>0)}')
print('[B] H-XG-02 out-of-sample (FY2004-FY2008; author window FY2008-FY2025)')
ec={t:N[('emp_cons',f'FY{t}')] for t in range(2004,2009)}
ep={t:float(P[t]['emp_parent']) if P[t]['emp_parent'] else N[('emp_parent',f'FY{t}')] for t in range(2004,2009)}
for a,b in ((2004,2007),):
    e=math.log(ep[b]/ep[a])/math.log(ec[b]/ec[a])
    print(f'  FY{a}->FY{b} internal growth: dln cons={math.log(ec[b]/ec[a]):+.3f} dln parent={math.log(ep[b]/ep[a]):+.3f} elasticity={e:+.2f}; sales {float(P[a]["sales_cons"]):.0f}->{float(P[b]["sales_cons"]):.0f} ({100*(float(P[b]["sales_cons"])/float(P[a]["sales_cons"])-1):+.1f}%)')
print(f'  FY2008 (Kawasaki Setsubi TOB, 2 companies newly consolidated): cons {100*(ec[2008]/ec[2007]-1):+.1f}% parent {100*(ep[2008]/ep[2007]-1):+.1f}% (non-parent increment {ec[2008]-ep[2008]-(ec[2007]-ep[2007]):+.0f})')
print('  parent share of consolidated:', ' '.join(f'{t}:{100*ep[t]/ec[t]:.1f}%' for t in range(2004,2009)))
print('[C] H-EIC-G-002 interim (FY2026 H1, S-EIC-G-018)')
s=N[('h1_sales','2026H1')]
print(f'  PPE acquisition / sales = {100*N[("h1_ppe","2026H1")]/s:.2f}%  buyback={N[("h1_buyback","2026H1")]:.0f}  dividends paid={N[("h1_div","2026H1")]:.0f}')
sh=N[('issued_shares','2026-09-30')]-N[('treasury_shares','2026-09-30')]
dv=N[('fy2026_dps_forecast','FY2026')]*sh/1e6
print(f'  FY2026 forecast dividend total ~= {dv:,.0f} mn yen / NP forecast {N[("fy2026_np_forecast","FY2026")]:,.0f} = payout {100*dv/N[("fy2026_np_forecast","FY2026")]:.1f}%')
print(f'  H1 OPM {100*N[("h1_op","2025H1")]/N[("h1_sales","2025H1")]:.2f}% -> {100*N[("h1_op","2026H1")]/s:.2f}%; sales {100*(s/N[("h1_sales","2025H1")]-1):+.1f}%')
