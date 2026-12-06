"""RUN-PWR-E-01: J-STAGE所属機関別の空調関連文献数の期間推移（差分の差分）。ネットワーク不使用。
入力: input_jstage_counts.csv（J-STAGE検索API service=3, affil=<社名>, text=空調 / 全件 の結果。2026-12-06取得）
"""
import csv, collections, pathlib
here = pathlib.Path(__file__).parent
rows = list(csv.DictReader(open(here/'input_jstage_counts.csv', encoding='utf-8')))
P = [(1995,1999),(2000,2004),(2005,2009),(2010,2014),(2015,2019),(2020,2024)]
cnt = collections.Counter()
for r in rows:
    if not r['pubyear']: continue
    y = int(r['pubyear'])
    for a,b in P:
        if a <= y <= b: cnt[(r['affil'], r['query'], f'{a}-{b}')] += 1
out = []
for co in ['東京電力','関西電力','中部電力']:
    for a,b in P:
        p=f'{a}-{b}'; h=cnt[(co,'空調',p)]; t=cnt[(co,'ALL',p)]
        out.append({'affil':co,'period':p,'hvac_n':h,'all_n':t,'hvac_share':round(h/t,3) if t else ''})
with open(here/'output_period_counts.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
def g(co,p,k): return [o for o in out if o['affil']==co and o['period']==p][0][k]
print('affil,period,hvac_n,all_n,hvac_share'); [print(','.join(str(o[k]) for k in o)) for o in out]
# 差分の差分（事故前2005-09→事故後2010-14、対数比）
import math
res={}
for co in ['東京電力','関西電力','中部電力']:
    res[co]={k: math.log(g(co,'2010-2014',k)/g(co,'2005-2009',k)) for k in ('hvac_n','all_n')}
    res[co]['later']=math.log(g(co,'2020-2024','hvac_n')/g(co,'2010-2014','hvac_n'))
ctrl = {k:(res['関西電力'][k]+res['中部電力'][k])/2 for k in ('hvac_n','all_n','later')}
print('\nlog change 2005-09 -> 2010-14 (hvac, all) and 2010-14 -> 2020-24 (hvac)')
for co,v in res.items(): print(co, {k:round(x,3) for k,x in v.items()})
print('DiD TEPCO - mean(KEPCO,CHUBU):', {k: round(res['東京電力'][k]-ctrl[k],3) for k in ctrl})
