"""RUN-SHINRYO-ER-01: 新菱冷熱の受注・売上・粗利率とScope1-3の比率・遅れ相関（SHINRYO-equipment-W5）。
財務のfy_labelは9月決算期（N年=前年10月〜N年9月）、GHG・電力のfy_labelは統合報告書の表記（N年度=前年4月〜N年3月）。両者は6か月重なるだけで期間が一致しない。
使い方: python3 run.py input.csv > output.txt"""
import csv, sys, statistics as st
rows=[r for r in csv.DictReader(open(sys.argv[1]))]
f=lambda r,k: float(r[k]) if r[k] else None
def corr(x,y):
    p=[(a,b) for a,b in zip(x,y) if a is not None and b is not None]
    if len(p)<3: return None,len(p)
    xs,ys=zip(*p); mx,my=st.mean(xs),st.mean(ys)
    num=sum((a-mx)*(b-my) for a,b in p); den=(sum((a-mx)**2 for a in xs)*sum((b-my)**2 for b in ys))**0.5
    return round(num/den,3),len(p)
out=[]
for r in rows:
    o,s,g=f(r,'orders_mjpy'),f(r,'sales_mjpy'),f(r,'gross_profit_mjpy')
    s3,c11=f(r,'scope3_t'),f(r,'cat11_t'); s1,s2,el=f(r,'scope1_t'),f(r,'scope2_t'),f(r,'electricity_mwh')
    out.append(dict(fy=r['fy_label'],b2b=o/s,gm=g/s*100,s3_per_sales=s3/s if s3 else None,s3_per_orders=s3/o if s3 else None,
        cat11_share=c11/s3 if c11 else None,s12=(s1+s2) if s1 is not None else None,s2_per_kwh=s2/el if s2 else None,orders=o,sales=s,s3=s3))
print("fy  b2b   gm%   S3/sales(kt/bn) S3/orders(kt/bn) cat11share  S1+2(t)  S2/kWh(kg)")
for d in out:
    fmt=lambda v,n=3: ('%.*f'%(n,v)) if v is not None else '-'
    print(d['fy'],fmt(d['b2b']),fmt(d['gm'],1),fmt(d['s3_per_sales'],2),fmt(d['s3_per_orders'],2),fmt(d['cat11_share']),fmt(d['s12'],0),fmt(d['s2_per_kwh'],4))
print("\n# 年変化")
for a,b in zip(out,out[1:]):
    ch=lambda k:(b[k]/a[k]-1)*100 if a[k] and b[k] else None
    print(b['fy'],'orders %+.1f%%'%ch('orders'),'sales %+.1f%%'%ch('sales'),'S3',('%+.1f%%'%ch('s3')) if ch('s3') is not None else '-',
          'S1+2',('%+.1f%%'%ch('s12')) if ch('s12') is not None else '-','dGM %+.2fpt'%(b['gm']-a['gm']))
# 比率の安定性（2023〜2025、3点）
for k in ('s3_per_sales','s3_per_orders'):
    v=[d[k] for d in out if d['fy'] in ('2023','2024','2025')]
    print(k,'2023-25 mean %.2f cv %.3f'%(st.mean(v),st.pstdev(v)/st.mean(v)))
for k in ('s3_per_sales','s3_per_orders'):
    v=[d[k] for d in out if d[k] is not None]
    print(k,'2020-25 cv %.3f'%(st.pstdev(v)/st.mean(v)))
# 遅れ相関: 粗利率の年差分 dGM(t) と b2b(t-1), b2b(t-2), b2bの変化(t-1)
dgm={out[i]['fy']:out[i]['gm']-out[i-1]['gm'] for i in range(1,len(out))}
b2b={d['fy']:d['b2b'] for d in out}
yrs=[d['fy'] for d in out]
def lagged(L):
    x=[];y=[]
    for i,yv in enumerate(yrs):
        if yv in dgm and i-L>=0: x.append(b2b[yrs[i-L]]); y.append(dgm[yv])
    return corr(x,y)
print('corr(b2b(t-1),dGM(t))',lagged(1)); print('corr(b2b(t-2),dGM(t))',lagged(2)); print('corr(b2b(t),dGM(t))',lagged(0))
db2b={yrs[i]:b2b[yrs[i]]-b2b[yrs[i-1]] for i in range(1,len(yrs))}
x=[];y=[]
for i,yv in enumerate(yrs):
    if yv in dgm and i-1>=1: x.append(db2b[yrs[i-1]]); y.append(dgm[yv])
print('corr(d_b2b(t-1),dGM(t))',corr(x,y))
x=[];y=[]
for i,yv in enumerate(yrs):
    if yv in dgm and i-2>=1: x.append(db2b[yrs[i-2]]); y.append(dgm[yv])
print('corr(d_b2b(t-2),dGM(t))',corr(x,y))
cum=0
print('\n# 受注−売上の累積（FY2020起点、受注残の増分の代理。期首受注残は非開示）')
for d in out:
    cum+=d['orders']-d['sales']; print(d['fy'],int(cum))
