"""RUN-EIC-G-04: 主要顧客（EXEO:NTT東・西・ドコモ、関電工:東京電力グループ）比率の分子・分母分解。
Δln(比率) = Δln(顧客向け売上) − Δln(連結売上)。H-EXEO-G-01の検証と関電工への転用。ネットワーク呼出しなし。"""
import csv, os, math
D = os.path.dirname(os.path.abspath(__file__))
f = lambda x: float(x) if x not in ('', None) else None
def load(n): return {int(r['fy']): r for r in csv.DictReader(open(os.path.join(D, n), encoding='utf-8'))}
K, E = load('kandenko_panel.csv'), load('exeo_panel.csv')
out = []
def dec(label, num, den, a, b):
    dn, dd = math.log(num(b)/num(a)), math.log(den(b)/den(a))
    r_a, r_b = 100*num(a)/den(a), 100*num(b)/den(b)
    share = (-dd)/(dn-dd) if (dn-dd) != 0 else float('nan')
    out.append(f"{label} FY{a}→FY{b}: 比率 {r_a:.1f}→{r_b:.1f}% | Δln分子={dn:+.3f} Δln分母={dd:+.3f} | 分母要因の寄与={100*share:.0f}%")
# EXEO: 東＋ドコモ（毎年開示）と東・西・ドコモ（西は10%未満の年に非開示：FY2014-2016欠測）
ed = lambda y: f(E[y]['ntt_east'])+f(E[y]['ntt_docomo'])
n3 = lambda y: ed(y)+f(E[y]['ntt_west'])
S = lambda y: f(E[y]['sales_cons'])
for a, b in ((2012, 2017), (2017, 2018), (2018, 2019), (2019, 2023), (2023, 2025), (2017, 2025)):
    dec('EXEO NTT3', n3, S, a, b)
for a, b in ((2012, 2017), (2017, 2019), (2019, 2023), (2023, 2025)):
    dec('EXEO NTT東+ドコモ', ed, S, a, b)
out.append('EXEO NTT3合計（百万円）: ' + ' '.join(f"FY{y}:{n3(y):,.0f}" for y in sorted(E) if E[y]['ntt_west']))
out.append('EXEO ドコモ（百万円）: ' + ' '.join(f"FY{y}:{f(E[y]['ntt_docomo']):,.0f}" for y in sorted(E) if E[y]['ntt_docomo']))
# 事前登録予測1：非（大型）買収年度に比率は横ばい〜上昇
for y in (2020, 2021, 2022, 2023):
    out.append(f"EXEO FY{y}: NTT3比率 {100*n3(y-1)/S(y-1):.1f}→{100*n3(y)/S(y):.1f}%  NTT3売上 {100*(n3(y)/n3(y-1)-1):+.1f}%  連結売上 {100*(S(y)/S(y-1)-1):+.1f}%")
# 関電工（報告値／FY2021以降は有償支給材料を総額に戻した近似）
t = lambda y: f(K[y]['tepco_sales']); s = lambda y: f(K[y]['sales_cons'])
m = lambda y: f(K[y]['tepco_pg_paid_supply_material']) or 0.0
tg = lambda y: t(y)+(m(y) if y >= 2021 else 0.0); sg = lambda y: s(y)+(m(y) if y >= 2021 else 0.0)
for a, b in ((2004, 2014), (2014, 2020), (2015, 2024)):
    dec('KANDENKO 東電(報告値)', t, s, a, b)
dec('KANDENKO 東電(総額近似)', tg, sg, 2015, 2024)
dec('KANDENKO 東電(総額近似)', tg, sg, 2020, 2025)
open(os.path.join(D, 'output.txt'), 'w', encoding='utf-8').write('\n'.join(out)+'\n'); print('\n'.join(out))

# 転用検証（H-KANDENKO-G-01 → EXEO）：NTT比率（東＋ドコモ、毎年開示）の変化と営業利益率の変化
def rank(v):
    s = sorted(range(len(v)), key=lambda i: v[i]); r = [0]*len(v)
    for k, i in enumerate(s): r[i] = k+1
    return r
def sp(x, y):
    rx, ry = rank(x), rank(y); n = len(x); mx = (n+1)/2
    num = sum((a-mx)*(b-mx) for a, b in zip(rx, ry)); den = (sum((a-mx)**2 for a in rx)*sum((b-mx)**2 for b in ry))**.5
    return num/den
opm = lambda y: 100*f(E[y]['op_cons'])/S(y)
rat = lambda y: 100*ed(y)/S(y)
yrs = list(range(2013, 2026))
x = [rat(y)-rat(y-1) for y in yrs]; yv = [opm(y)-opm(y-1) for y in yrs]
agree = sum(1 for a, b in zip(x, yv) if a*b < 0)
o2 = [f"--- 転用：EXEO Δ(NTT東+ドコモ比率) vs ΔOPM FY2013-2025 n={len(x)} spearman={sp(x, yv):.3f} 符号一致(比率低下↔利益率上昇)={agree}/{len(x)}",
      'EXEO OPM(%): ' + ' '.join(f"FY{y}:{opm(y):.2f}" for y in range(2012, 2026)),
      f"EXEO FY2017→FY2025: NTT東+ドコモ比率 {rat(2017):.1f}→{rat(2025):.1f}%, OPM {opm(2017):.2f}→{opm(2025):.2f}%"]
open(os.path.join(D, 'output.txt'), 'a', encoding='utf-8').write('\n'.join(o2)+'\n'); print('\n'.join(o2))
