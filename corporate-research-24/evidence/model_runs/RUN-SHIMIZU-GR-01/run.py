# RUN-SHIMIZU-GR-01: SHIMIZU-general-W5 validation computations (python3 -I run.py <dir>)
import csv, sys, math, os
D = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
def corr(x, y):
    n=len(x); mx=sum(x)/n; my=sum(y)/n
    sx=math.sqrt(sum((a-mx)**2 for a in x)); sy=math.sqrt(sum((b-my)**2 for b in y))
    return sum((a-mx)*(b-my) for a,b in zip(x,y))/(sx*sy) if sx and sy else float('nan')
seg=[r for r in csv.DictReader(open(os.path.join(D,'input','shimizu_segments.csv'),encoding='utf-8'))]
c={int(r['fy']):float(r['construction']) for r in seg}; v={int(r['fy']):float(r['invdev']) for r in seg}
print('[A] 当社建設 vs 当社投資開発 セグメント利益（億円）と前年比')
rows=[]
for fy in sorted(c):
    if fy-1 in c:
        dc=c[fy]-c[fy-1]; dv=v[fy]-v[fy-1]
        rows.append((fy,dc,dv))
        print(f'  FY{fy}: 建設 {c[fy]:7.1f} ({dc/c[fy-1]*100:+6.1f}%)  投資開発 {v[fy]:6.1f} ({dv/v[fy-1]*100:+6.1f}%)  相殺率 Δ開発/|Δ建設| = {dv/abs(dc):+.2f}')
def r_of(sel): 
    s=[x for x in rows if x[0] in sel]; return corr([a[1] for a in s],[a[2] for a in s]), len(s)
print('  r(Δ建設,Δ投資開発) FY2016-FY2025（FY2023を含む全期）: r=%.2f n=%d' % r_of(range(2016,2026)))
print('  同 FY2023を除く（W2の系列と同じ年集合）: r=%.2f n=%d' % r_of([y for y in range(2016,2026) if y!=2023]))
print('  同 FY2021を除く: r=%.2f n=%d' % r_of([y for y in range(2016,2026) if y!=2021]))
big=[x for x in rows if c[x[0]-1] and x[1]/c[x[0]-1] <= -0.30]
print('  建設−30%以上の減少年:', [(x[0], round(x[1]/c[x[0]-1]*100,1), round(x[2]/v[x[0]-1]*100,1)) for x in big])
print('[B] FY2022→FY2023 の連結営業利益の分解（億円, 百万円表から）')
s={int(r['fy']):r for r in seg}
a,b=s[2022],s[2023]
for k in ['construction','invdev','road','other','adjustment','consolidated_op']:
    print(f'  {k:16s} {float(a[k]):9.2f} -> {float(b[k]):9.2f}  Δ={float(b[k])-float(a[k]):+9.2f}')
nc=lambda r: float(r['invdev'])+float(r['road'])+float(r['other'])
dcons=float(b['consolidated_op'])-float(a['consolidated_op'])
print(f'  非建設3区分合計 {nc(a):.2f} -> {nc(b):.2f}  Δ={nc(b)-nc(a):+.2f}')
print(f'  建設＋調整額のΔ = {float(b["construction"])-float(a["construction"])+float(b["adjustment"])-float(a["adjustment"]):+.2f} / 連結営業利益Δ {dcons:+.2f}')
print(f'  非建設の相殺率（Δ非建設/|Δ建設＋調整額|）= {(nc(b)-nc(a))/abs(float(b["construction"])-float(a["construction"])+float(b["adjustment"])-float(a["adjustment"])):.2f}')
print('[C] 特命比率と単体経常利益率（5社年次平均を除いた清水の残差）')
P=[r for r in csv.DictReader(open(os.path.join(D,'input','gcn_panel_RUN-GCN-G-01.csv'),encoding='utf-8'))]
seen=set(); Q=[]
for r in P:
    k=(r['company'],r['fy'])
    if k in seen: continue
    seen.add(k); Q.append(r)
tok={}; mar={}
for r in Q:
    fy=int(r['fy'])
    if r['tokumei_building']: tok[(r['company'],fy)]=float(r['tokumei_building'])
    if r['sol_sales'] and r['sol_ordinary']: mar[(r['company'],fy)]=float(r['sol_ordinary'])/float(r['sol_sales'])*100
yrs=sorted({k[1] for k in tok})
def avg(d,fy): 
    xs=[val for (co,y),val in d.items() if y==fy]; return sum(xs)/len(xs) if xs else None
print('  年  清水特命  5社平均特命  清水利益率  5社平均利益率')
for fy in yrs:
    print(f'  {fy} {tok.get(("SHIMIZU",fy),float("nan")):7.1f} {avg(tok,fy):9.1f} {mar.get(("SHIMIZU",fy),float("nan")):9.2f} {avg(mar,fy):9.2f}')
res_t={fy: tok[('SHIMIZU',fy)]-avg(tok,fy) for fy in yrs if ('SHIMIZU',fy) in tok}
res_m={fy: mar[('SHIMIZU',fy)]-avg(mar,fy) for fy in yrs if ('SHIMIZU',fy) in mar}
for k in (0,1,2):
    xs=[];ys=[]
    for fy in yrs:
        if fy-1 in res_t and fy in res_t and fy+k in res_m and fy+k-1 in res_m:
            xs.append(res_t[fy]-res_t[fy-1]); ys.append(res_m[fy+k]-res_m[fy+k-1])
    print(f'  清水固有: r(Δ特命残差(t), Δ利益率残差(t+{k})) = {corr(xs,ys):+.2f} (n={len(xs)})')
print('[D] 中計2024-2026 成長投資の実行率（C-SHIMIZU-G-013）')
plan=3600; act=2350; ma=897; elapsed=2/3
print(f'  成長投資 {act}/{plan} = {act/plan:.3f}; 経過按分比 = {act/plan/elapsed:.2f}')
print(f'  M&A枠を加えた場合 {(act+ma)}/{plan} = {(act+ma)/plan:.3f}; 経過按分比 = {(act+ma)/plan/elapsed:.2f}')
print(f'  期末80%到達に必要な最終年度の実行額 = {0.8*plan-act:.0f}億円（3年平均ペース {act/2:.0f}億円/年）')
print('[E] 政策保有株式等の売却収入と株主還元（連結CF, 億円）')
for r in csv.DictReader(open(os.path.join(D,'input','shimizu_cash_returns.csv'),encoding='utf-8')):
    print('  ', {k:r[k] for k in r if k!='src'})
