"""RUN-HVC-G-02: 三機工業 H-SANKI-G-01 の検証。(a) 受注→売上の時間遅れ (b) 機械・環境の利益寄与率。
ネットワーク呼び出しなし。入力: input_sanki.csv。出力: output.txt"""
import csv, math, os
here = os.path.dirname(os.path.abspath(__file__))
R = list(csv.DictReader(open(os.path.join(here, 'input_sanki.csv'), encoding='utf-8')))
Y = {int(r['period'][2:]): r for r in R if r['period'].startswith('FY')}
def f(x): return float(x) if x not in ('', None) else None
def pearson(a, b):
    n=len(a); ma=sum(a)/n; mb=sum(b)/n
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
out=[]
g = lambda k, fy: math.log(f(Y[fy][k])/f(Y[fy-1][k]))
yrs = sorted(Y)
for lag in (0,1,2):
    for lo,hi,lab in ((2012,2020,'形成期間外FY2012-2020'),(2012,2025,'全期間FY2012-2025')):
        pairs=[(g('orders',fy-lag), g('sales',fy)) for fy in yrs if lo<=fy<=hi and fy-lag-1 in Y and fy-1 in Y]
        out.append(f'(a) 売上成長率 vs 受注成長率(ラグ{lag}年) {lab}: r={pearson([p[0] for p in pairs],[p[1] for p in pairs]):.2f} n={len(pairs)}')
# profit lag: ordinary profit growth vs orders growth lag
for lag in (0,1,2):
    pairs=[(g('orders',fy-lag), g('ordinary_profit',fy)) for fy in yrs if fy-lag-1 in Y and fy-1 in Y]
    out.append(f'(a2) 経常利益成長率 vs 受注成長率(ラグ{lag}年) FY2012-2025: r={pearson([p[0] for p in pairs],[p[1] for p in pairs]):.2f} n={len(pairs)}')
out.append('(b) 機械+環境セグメント利益 / セグメント合計（調整前）')
mx=-1
for r in R:
    if r['seg_building']:
        segs=[f(r[k]) for k in ('seg_building','seg_machinery','seg_environment','seg_realestate')]
        tot=sum(segs); share=(segs[1]+segs[2])/tot*100; re_=segs[3]/tot*100
        mx=max(mx,share)
        out.append(f"  {r['period']}: 機械{segs[1]:+.0f} 環境{segs[2]:+.0f} 合計{tot:.0f} 機械+環境比率={share:+.1f}% 不動産比率={re_:.1f}% ({r['seg_basis']})")
out.append(f'  最大の機械+環境比率={mx:.1f}% -> 予測「10%未満」{"維持" if mx<10 else "破れ"}; 反証「3期連続15%超」{"未発動" if mx<15 else "要確認"}')
mach=[(r['period'],f(r['seg_machinery'])) for r in R if r['seg_machinery']]
out.append('  機械システム損益の推移: '+', '.join(f'{p}:{v:+.0f}' for p,v in mach))
open(os.path.join(here,'output.txt'),'w',encoding='utf-8').write('\n'.join(out)+'\n'); print('\n'.join(out))
