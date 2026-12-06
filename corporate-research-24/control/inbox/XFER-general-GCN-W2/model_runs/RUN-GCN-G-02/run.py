"""RUN-GCN-G-02: 建築特命比率と単体経常利益率の時間遅れ関係（H-TAKENAKA-G-01の検証と4社への転用）。
入力: input_panel.csv（有報「受注工事高の受注方法別比率」建築・特命％、単体の売上高・経常利益）。ネットワーク不使用。
出力: output.txt
"""
import csv, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, 'input_panel.csv'), encoding='utf-8')))
F = ['SHIMIZU', 'KAJIMA', 'TAISEI', 'OBAYASHI', 'TAKENAKA']
m, tok = {}, {}
for r in rows:
    k = (r['company'], int(r['fy']))
    if r['sol_sales'] and r['sol_ordinary']:
        m[k] = float(r['sol_ordinary']) / float(r['sol_sales']) * 100
    if r['tokumei_building']:
        tok[k] = float(r['tokumei_building'])
out = []; p = out.append

def corr(a, b):
    ma, mb = st.mean(a), st.mean(b)
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    den = (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5
    return num / den if den else float('nan')

def panel(lag):
    """x=tok(t), y=m(t+lag)-m(t). returns list of (f,t,x,y)."""
    obs = []
    for (f, t), x in tok.items():
        if (f, t) in m and (f, t + lag) in m:
            obs.append((f, t, x, m[(f, t + lag)] - m[(f, t)]))
    return obs

def twoway(obs):
    """remove firm and year means (one pass approximation via iterative demeaning)."""
    xs = {(f, t): x for f, t, x, y in obs}; ys = {(f, t): y for f, t, x, y in obs}
    for _ in range(50):
        for d in (xs, ys):
            for f in F:
                ks = [k for k in d if k[0] == f]
                if ks:
                    mu = st.mean(d[k] for k in ks)
                    for k in ks: d[k] -= mu
            for t in set(k[1] for k in d):
                ks = [k for k in d if k[1] == t]
                mu = st.mean(d[k] for k in ks)
                for k in ks: d[k] -= mu
    keys = sorted(xs)
    return [xs[k] for k in keys], [ys[k] for k in keys]

for lag in (1, 2):
    obs = panel(lag)
    x = [o[2] for o in obs]; y = [o[3] for o in obs]
    xw, yw = twoway(obs)
    p(f'[lag {lag}] n={len(obs)} pooled r={corr(x, y):+.3f} | 企業・年次効果除去後 r={corr(xw, yw):+.3f}')
    hi = [o[3] for o in obs if o[2] > 50]; lo = [o[3] for o in obs if o[2] <= 50]
    p(f'   特命>50%: n={len(hi)} Δm>0の割合={sum(v > 0 for v in hi) / len(hi):.2f} 平均Δm={st.mean(hi):+.2f} | 特命<=50%: n={len(lo)} 割合={sum(v > 0 for v in lo) / len(lo):.2f} 平均Δm={st.mean(lo):+.2f}')
    for f in F:
        o = [q for q in obs if q[0] == f]
        if len(o) >= 4:
            p(f'   {f:9s} n={len(o)} r={corr([q[2] for q in o], [q[3] for q in o]):+.3f}')
# 逆因果: m(t) -> tok(t+1)
obs = [(f, t, m[(f, t)], tok[(f, t + 1)]) for (f, t) in m if (f, t + 1) in tok]
xw, yw = twoway(obs)
p(f'[逆方向] m(t)→特命(t+1) n={len(obs)} pooled r={corr([o[2] for o in obs], [o[3] for o in obs]):+.3f} | 二方向除去後 r={corr(xw, yw):+.3f}')
# 特命>50%の年の一覧
p('\n特命>50%の年（単体経常利益率 t, t+1, t+2）')
for (f, t), x in sorted(tok.items()):
    if x > 50:
        p(f'  {f:9s} {t} 特命{x:.1f}% m(t)={m.get((f, t), float("nan")):.2f} m(t+1)={m.get((f, t + 1), float("nan")):.2f} m(t+2)={m.get((f, t + 2), float("nan")):.2f}')
p('\n年次の5社平均特命比率')
for t in range(2011, 2026):
    v = [tok[(f, t)] for f in F if (f, t) in tok]
    if v: p(f'  {t} n={len(v)} mean={st.mean(v):.1f}')
open(os.path.join(HERE, 'output.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
