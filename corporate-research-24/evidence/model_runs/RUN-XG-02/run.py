"""RUN-XG-02: 受注産業3層（総合建設GCN・空調設備HVC・電気通信工事EIC）の利益率と建設工事費デフレーター。
目的: H-GCN-G-009（固定価格手持ち工事×コスト急騰→採算急落）、H-GCN-G-004/H-HVC-G-008（共通局面支配）の
異業種（層）転用検定。入力はすべて input/ のスナップショット（各クラスタ検証ランの入力＋国交省デフレーター）。
"""
import csv, math, statistics as st
from pathlib import Path
D = Path(__file__).parent / 'input'

def rows(f): return list(csv.DictReader(open(D / f, encoding='utf-8')))
def fnum(x):
    try: return float(x)
    except (TypeError, ValueError): return None

defl = {int(r['fy']): fnum(r['kenchiku_sogo']) for r in rows('mlit_deflator_fy_2020base.csv')}
dl = {t: math.log(defl[t] / defl[t - 1]) for t in defl if t - 1 in defl}
m = {}  # (company, cluster) -> {fy: margin%}
for r in rows('gcn_panel_RUN-GCN-G-01.csv'):
    s, o = fnum(r['con_sales']), fnum(r['con_ordinary'])
    if s and o is not None: m.setdefault((r['company'], 'GCN'), {})[int(r['fy'])] = 100 * o / s
for r in rows('hvc_RUN-HVC-G-01.csv'):
    if not r['period'].startswith('FY'): continue
    s, g = fnum(r['revenue']), fnum(r['gross_profit'])
    if s and g is not None: m.setdefault((r['company'], 'HVC'), {})[int(r['period'][2:])] = 100 * g / s
for f, c in (('kandenko_RUN-EIC-G-01.csv', 'KANDENKO'), ('exeo_RUN-EIC-G-02.csv', 'EXEO')):
    for r in rows(f):
        s, o = fnum(r['sales_cons']), fnum(r['op_cons'])
        if s and o is not None: m.setdefault((c, 'EIC'), {})[int(r['fy'])] = 100 * o / s

def corr(x, y):
    if len(x) < 4: return None
    mx, my = st.mean(x), st.mean(y)
    sx = math.sqrt(sum((a - mx) ** 2 for a in x)); sy = math.sqrt(sum((b - my) ** 2 for b in y))
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sx * sy) if sx and sy else None

print('定義: GCN=連結経常利益率, HVC=粗利率(高砂単体/三機連結), EIC=連結営業利益率。デフレーター=国交省 建築総合(2020年度=100)')
print('\n[1] 利益率の変化Δm(t)と建築工事費上昇率Δln P(t-k)の相関（FY2011-FY2025で利用可能な年）')
pooled = {}
for (c, cl), s in sorted(m.items(), key=lambda x: (x[0][1], x[0][0])):
    out = []
    for k in (0, 1, 2):
        xs, ys = [], []
        for t in range(2011, 2026):
            if t in s and t - 1 in s and (t - k) in dl:
                xs.append(100 * dl[t - k]); ys.append(s[t] - s[t - 1])
                pooled.setdefault((cl, k), []).append((100 * dl[t - k], s[t] - s[t - 1]))
        r = corr(xs, ys); out.append(f'k={k}: r={r:+.2f} (n={len(xs)})' if r is not None else f'k={k}: n/a')
    print(f'  {cl} {c:10s}', ' | '.join(out))
print('\n  クラスタ・プール（企業を積み重ね）:')
for (cl, k), v in sorted(pooled.items()):
    xs, ys = zip(*v); r = corr(list(xs), list(ys))
    b = sum((a - st.mean(xs)) * (y - st.mean(ys)) for a, y in v) / sum((a - st.mean(xs)) ** 2 for a in xs)
    print(f'  {cl} k={k}: r={r:+.2f} 傾き={b:+.3f}pt/1%上昇 n={len(v)}')

print('\n[2] コスト急騰局面の採算変化（FY2020→FY2022、FY2020→FY2023、FY2023→FY2025、pt）')
print(f'  建築総合デフレーター: FY2020 {defl[2020]} → FY2022 {defl[2022]} → FY2023 {defl[2023]} → FY2025 {defl[2025]}')
for (c, cl), s in sorted(m.items(), key=lambda x: (x[0][1], x[0][0])):
    def d(a, b): return f'{s[b]-s[a]:+.1f}' if a in s and b in s else 'n/a'
    lvl = ' '.join(f'{t}:{s[t]:.1f}' for t in range(2019, 2026) if t in s)
    print(f'  {cl} {c:10s} 20→22 {d(2020,2022):>6} 20→23 {d(2020,2023):>6} 23→25 {d(2023,2025):>6}  水準 {lvl}')

print('\n[3] 分散分解（Δmを企業ごとに標準化、FY2012-FY2025の共通年）: 全体年次効果 vs クラスタ×年効果')
yrs = [t for t in range(2012, 2026) if all(t in s and t - 1 in s for s in m.values())]
z = {}
for key, s in m.items():
    v = [s[t] - s[t - 1] for t in yrs]; mu, sd = st.mean(v), st.pstdev(v)
    z[key] = {t: (s[t] - s[t - 1] - mu) / sd for t in yrs}
tot = sum(v ** 2 for s in z.values() for v in s.values())
yr_eff = {t: st.mean(z[k][t] for k in z) for t in yrs}
ss_year = sum(yr_eff[t] ** 2 for t in yrs) * len(z)
cl_eff = {}
for cl in ('GCN', 'HVC', 'EIC'):
    ks = [k for k in z if k[1] == cl]
    for t in yrs: cl_eff[(cl, t)] = st.mean(z[k][t] for k in ks) - yr_eff[t]
ss_cl = sum(cl_eff[(k[1], t)] ** 2 for k in z for t in yrs)
print(f'  年={yrs[0]}-{yrs[-1]} (n年={len(yrs)}), 企業数={len(z)}')
print(f'  全企業共通の年次成分 {100*ss_year/tot:.1f}% / クラスタ×年成分 {100*ss_cl/tot:.1f}% / 企業残差 {100*(tot-ss_year-ss_cl)/tot:.1f}%')
print('  クラスタ平均z(Δm)の年次相関:')
cm = {cl: [st.mean(z[k][t] for k in z if k[1] == cl) for t in yrs] for cl in ('GCN', 'HVC', 'EIC')}
for a, b in (('GCN', 'HVC'), ('GCN', 'EIC'), ('HVC', 'EIC')):
    print(f'    {a}-{b}: r={corr(cm[a], cm[b]):+.2f}')
print('  年ごとのクラスタ平均z:', ' '.join(f'{t}:G{cm["GCN"][i]:+.1f}/H{cm["HVC"][i]:+.1f}/E{cm["EIC"][i]:+.1f}' for i, t in enumerate(yrs)))
