"""RUN-EIC-G-03: 人員容量（従業員・売上/人・給与・外注費比率・平均年齢）。H-KANDENKO-G-03, H-EXEO-G-03, H-EXEO-G-02の検証と相互転用。ネットワーク呼出しなし。"""
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
f = lambda x: float(x) if x not in ('', None) else None
def load(n): return {int(r['fy']): r for r in csv.DictReader(open(os.path.join(D, n), encoding='utf-8'))}
K, E = load('kandenko_panel.csv'), load('exeo_panel.csv')
def rank(v):
    s = sorted(range(len(v)), key=lambda i: v[i]); r = [0]*len(v)
    for k, i in enumerate(s): r[i] = k+1
    return r
def sp(x, y):
    rx, ry = rank(x), rank(y); n = len(x); mx = my = (n+1)/2
    num = sum((a-mx)*(b-my) for a, b in zip(rx, ry)); den = (sum((a-mx)**2 for a in rx)*sum((b-my)**2 for b in ry))**.5
    return num/den
g = lambda P, y, k: 100*(f(P[y][k])/f(P[y-1][k])-1)
out = []
# 1) 関電工：単体従業員増加率 vs 連結売上増加率（FY2005-2025、欠測年除外）
yrs = [y for y in range(2005, 2026) if f(K[y]['emp_parent']) and f(K[y-1]['emp_parent']) and y != 2021]
slower = sum(1 for y in yrs if g(K, y, 'emp_parent') < g(K, y, 'sales_cons'))
out.append(f"KANDENKO 単体人員増加率<連結売上増加率 の年: {slower}/{len(yrs)}（FY2021除外）")
c = lambda a, b, P: (100*((f(P[b]['emp_parent'])/f(P[a]['emp_parent']))-1), 100*((f(P[b]['sales_cons'])/f(P[a]['sales_cons']))-1))
for a, b in ((2004, 2014), (2014, 2024), (2015, 2025)):
    e, s = c(a, b, K); out.append(f"KANDENKO FY{a}→FY{b}: 単体人員 {e:+.1f}% / 連結売上 {s:+.1f}%")
# 2) 給与の説明：Δ給与 vs ΔOPM（同年）と Δ給与 vs 売上/人の伸び（0-2年遅れ）
sy = [y for y in range(2005, 2026) if f(K[y]['salary_parent_kyen']) and f(K[y-1]['salary_parent_kyen'])]
opm = lambda y: 100*f(K[y]['op_cons'])/f(K[y]['sales_cons'])
x1 = [opm(y)-opm(y-1) for y in sy]; ysal = [g(K, y, 'salary_parent_kyen') for y in sy]
out.append(f"KANDENKO Δ給与% vs ΔOPM（同年） n={len(sy)} spearman={sp(x1, ysal):.3f}")
for lag in (0, 1, 2):
    pairs = [(y-lag, y) for y in sy if (y-lag-1) in K and f(K[y-lag]['emp_parent']) and f(K[y-lag-1]['emp_parent'])]
    spe = lambda y: f(K[y]['sales_cons'])/f(K[y]['emp_parent'])
    xs = [100*(spe(a)/spe(a-1)-1) for a, b in pairs]; ys = [g(K, b, 'salary_parent_kyen') for a, b in pairs]
    out.append(f"KANDENKO Δ給与% vs Δ(連結売上/単体人員)%（{lag}年遅れ） n={len(xs)} spearman={sp(xs, ys):.3f}")
out.append('KANDENKO 単体外注費比率(%): ' + ' '.join(f"FY{y}:{K[y]['subcontract_ratio_parent_pct']}" for y in sorted(K)))
gy = [y for y in range(2005, 2026) if y not in (2021,)]
out.append(f"KANDENKO Δ外注費比率 vs 連結売上成長率 n={len(gy)} spearman={sp([g(K, y, 'sales_cons') for y in gy], [f(K[y]['subcontract_ratio_parent_pct'])-f(K[y-1]['subcontract_ratio_parent_pct']) for y in gy]):.3f}")
# 3) EXEO：単体/連結、人員、平均年齢、外注費比率
for a, b in ((2009, 2017), (2017, 2025), (2018, 2025)):
    out.append(f"EXEO FY{a}→FY{b}: 連結売上 {100*(f(E[b]['sales_cons'])/f(E[a]['sales_cons'])-1):+.1f}% 単体売上 {100*(f(E[b]['sales_parent'])/f(E[a]['sales_parent'])-1):+.1f}% "
               f"連結人員 {100*(f(E[b]['emp_cons'])/f(E[a]['emp_cons'])-1):+.1f}% 単体人員 {100*(f(E[b]['emp_parent'])/f(E[a]['emp_parent'])-1):+.1f}%")
out.append('EXEO 連結売上/連結人員(百万円/人): ' + ' '.join(f"FY{y}:{f(E[y]['sales_cons'])/f(E[y]['emp_cons']):.1f}" for y in sorted(E)))
out.append('KANDENKO 連結売上/連結人員(百万円/人): ' + ' '.join(f"FY{y}:{f(K[y]['sales_cons'])/f(K[y]['emp_cons']):.1f}" for y in sorted(K) if f(K[y]['emp_cons'])))
out.append('EXEO 単体平均年齢: ' + ' '.join(f"FY{y}:{E[y]['age_parent']}" for y in sorted(E) if E[y]['age_parent']))
out.append('KANDENKO 単体平均年齢: ' + ' '.join(f"FY{y}:{K[y]['age_parent']}" for y in sorted(K) if K[y]['age_parent']))
out.append('EXEO 単体外注費比率(%): ' + ' '.join(f"FY{y}:{E[y]['subcontract_ratio_parent_pct']}" for y in sorted(E) if E[y]['subcontract_ratio_parent_pct']))
# 非買収（大型）期間の有機的成長：FY2019→FY2025の連結成長のうち単体寄与
d_c = f(E[2025]['sales_cons'])-f(E[2019]['sales_cons']); d_p = f(E[2025]['sales_parent'])-f(E[2019]['sales_parent'])
out.append(f"EXEO FY2019→FY2025 連結売上増 {d_c:,.0f} のうち単体寄与 {d_p:,.0f}（{100*d_p/d_c:.0f}%）・子会社側 {d_c-d_p:,.0f}（内部取引控除前の概算）")
open(os.path.join(D, 'output.txt'), 'w', encoding='utf-8').write('\n'.join(out)+'\n'); print('\n'.join(out))
