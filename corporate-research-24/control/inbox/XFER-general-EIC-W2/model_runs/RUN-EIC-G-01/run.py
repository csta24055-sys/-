"""RUN-EIC-G-01: 関電工 東電向け比率の変化と営業利益率の変化（H-KANDENKO-G-01の検証）。ネットワーク呼出しなし。"""
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
rows = [r for r in csv.DictReader(open(os.path.join(D, 'kandenko_panel.csv'), encoding='utf-8'))]
f = lambda x: float(x) if x not in ('', None) else None
P = {int(r['fy']): r for r in rows}

def rank(v):
    s = sorted(range(len(v)), key=lambda i: v[i]); r = [0]*len(v); i = 0
    while i < len(s):
        j = i
        while j+1 < len(s) and v[s[j+1]] == v[s[i]]: j += 1
        for k in range(i, j+1): r[s[k]] = (i+j)/2+1
        i = j+1
    return r
def spearman(x, y):
    rx, ry = rank(x), rank(y); n = len(x); mx, my = sum(rx)/n, sum(ry)/n
    num = sum((a-mx)*(b-my) for a, b in zip(rx, ry)); den = (sum((a-mx)**2 for a in rx)*sum((b-my)**2 for b in ry))**.5
    return num/den if den else float('nan')

def series(gross=False):
    out = {}
    for y, r in P.items():
        s, op, t = f(r['sales_cons']), f(r['op_cons']), f(r['tepco_sales'])
        m = f(r['tepco_pg_paid_supply_material'])
        if gross and y >= 2021 and m is not None:   # 収益認識基準(FY2021〜)の有償支給純額化を東電PG有償支給材料額で総額に戻す近似
            s, t = s+m, t+m
        out[y] = (100*t/s, 100*op/s)
    return out
lines = []
def test(label, ser, years, lag):
    x, y = [], []
    for t in years:
        if t-1 in ser and t+lag in ser and t+lag-1 in ser:
            x.append(ser[t][0]-ser[t-1][0]); y.append(ser[t+lag][1]-ser[t+lag-1][1])
    rho = spearman(x, y)
    agree = sum(1 for a, b in zip(x, y) if a*b < 0)  # 仮説の符号（比率低下↔利益率上昇）
    lines.append(f"{label}\tlag={lag}\tn={len(x)}\tspearman={rho:.3f}\tsign_agree(neg)={agree}/{len(x)}")
rep = series(False); gro = series(True)
oos = list(range(2005, 2015))            # 形成に使われていない期間 FY2005–FY2014
post = [y for y in range(2016, 2026) if y != 2021]   # FY2021は会計基準変更で除外
for lag in (0, 1):
    test('OOS FY2005-2014 reported', rep, oos, lag)
    test('FY2016-2025 excl2021 reported', rep, post, lag)
    test('FY2005-2025 excl2021 reported', rep, [y for y in range(2005, 2026) if y != 2021], lag)
lines.append('--- 反証条件チェック：東電比率が上昇した年度と同年度の営業利益率変化(pt)')
for t in range(2005, 2026):
    d_r = rep[t][0]-rep[t-1][0]; d_m = rep[t][1]-rep[t-1][1]
    if d_r > 0: lines.append(f"FY{t}\tΔratio=+{d_r:.2f}\tΔOPM={d_m:+.2f}")
h = list(csv.DictReader(open(os.path.join(D, 'kandenko_halfyear.csv'), encoding='utf-8')))
a, b = h[0], h[1]
r0, r1 = 100*f(a['tepco_sales'])/f(a['sales_cons']), 100*f(b['tepco_sales'])/f(b['sales_cons'])
m0, m1 = 100*f(a['op_cons'])/f(a['sales_cons']), 100*f(b['op_cons'])/f(b['sales_cons'])
lines.append(f"--- 未使用期間（2026年4–9月 vs 2025年4–9月）：東電比率 {r0:.2f}→{r1:.2f}%（{r1-r0:+.2f}pt）、営業利益率 {m0:.2f}→{m1:.2f}%（{m1-m0:+.2f}pt）")
lines.append('--- 会計基準調整（FY2021〜は東電PG有償支給材料額を売上・東電売上に加算した総額近似）')
for y in (2015, 2020, 2022, 2023, 2024, 2025):
    lines.append(f"FY{y}\treported ratio={rep[y][0]:.1f}% OPM={rep[y][1]:.2f}%\tgross-approx ratio={gro[y][0]:.1f}% OPM={gro[y][1]:.2f}%")
d_rep = rep[2015][0]-rep[2024][0]; d_gro = gro[2015][0]-gro[2024][0]
lines.append(f"FY2015→FY2024 比率低下: reported {d_rep:.1f}pt, gross-approx {d_gro:.1f}pt（会計要因の寄与 約{d_rep-d_gro:.1f}pt）")
t15, t24 = f(P[2015]['tepco_sales']), f(P[2024]['tepco_sales'])+f(P[2024]['tepco_pg_paid_supply_material'])
lines.append(f"東電向け売上（総額近似）FY2015 {t15:.0f} → FY2024 {t24:.0f} 百万円（{100*(t24/t15-1):+.1f}%）")
open(os.path.join(D, 'output.txt'), 'w', encoding='utf-8').write('\n'.join(lines)+'\n')
print('\n'.join(lines))

# 競合仮説：営業利益率の変化は売上成長（操業度・需給）で説明されるか
lines2 = ['--- 競合仮説：ΔOPM と 売上成長率（%）の順位相関（同年度）']
for label, yrs in (('OOS FY2005-2014', oos), ('FY2016-2025 excl2021', post), ('FY2005-2025 excl2021', [y for y in range(2005, 2026) if y != 2021])):
    x = [100*(f(P[t]['sales_cons'])/f(P[t-1]['sales_cons'])-1) for t in yrs]
    y = [rep[t][1]-rep[t-1][1] for t in yrs]
    lines2.append(f"{label}\tn={len(x)}\tspearman={spearman(x, y):.3f}")
open(os.path.join(D, 'output.txt'), 'a', encoding='utf-8').write('\n'.join(lines2)+'\n')
print('\n'.join(lines2))

# 追加の競合仮説：ΔOPM と 東電向け売上（絶対額）の成長率
lines3 = ['--- 競合仮説：ΔOPM と 東電向け売上成長率（%）の順位相関（同年度）']
for label, yrs in (('OOS FY2005-2014', oos), ('FY2016-2025 excl2021', post), ('FY2005-2025 excl2021', [y for y in range(2005, 2026) if y != 2021])):
    x = [100*(f(P[t]['tepco_sales'])/f(P[t-1]['tepco_sales'])-1) for t in yrs]
    y = [rep[t][1]-rep[t-1][1] for t in yrs]
    lines3.append(f"{label}\tn={len(x)}\tspearman={spearman(x, y):.3f}")
open(os.path.join(D, 'output.txt'), 'a', encoding='utf-8').write('\n'.join(lines3)+'\n')
print('\n'.join(lines3))
