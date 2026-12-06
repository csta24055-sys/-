"""RUN-GCN-G-03: 単体建築受注の急増・急減と、その後の単体経常利益率・売上高（H-TAISEI-G-01 / H-OBAYASHI-G-01 の検証と転用）。
入力: input_panel.csv（有報「受注工事高、完成工事高及び次期繰越工事高」等の建築・当期受注高、単体売上高・経常利益）。ネットワーク不使用。
出力: output.txt
注: 大林組の建築受注は国内官公庁・民間・海外の内訳表の計（単体）。
"""
import csv, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, 'input_panel.csv'), encoding='utf-8')))
F = ['SHIMIZU', 'KAJIMA', 'TAISEI', 'OBAYASHI', 'TAKENAKA']
m, s, o = {}, {}, {}
for r in rows:
    k = (r['company'], int(r['fy']))
    if r['sol_sales'] and r['sol_ordinary']:
        m[k] = float(r['sol_ordinary']) / float(r['sol_sales']) * 100
        s[k] = float(r['sol_sales'])
    if r['orders_building_sol']:
        o[k] = float(r['orders_building_sol'])
g = {(f, t): o[(f, t)] / o[(f, t - 1)] - 1 for (f, t) in o if (f, t - 1) in o}
ym = {t: st.mean(m[(f, t)] for f in F if (f, t) in m) for t in range(2009, 2026)}
out = []; p = out.append

def corr(a, b):
    ma, mb = st.mean(a), st.mean(b)
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    den = (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5
    return num / den if den else float('nan')

p('[A] 建築受注 前年比+20%超の年（H-TAISEI-G-01 予測: t+2〜t+3で利益率3pt以上低下）')
p('    Δm = m(t+k)-m(t)、Δrel = 同期間の5社平均変化を差し引いた値')
hits = 0; n = 0
for (f, t), v in sorted(g.items()):
    if v > 0.20:
        line = f'  {f:9s} {t} g={v * 100:+.1f}% m(t)={m.get((f, t), float("nan")):.2f}'
        drops = []
        for k in (2, 3):
            if (f, t + k) in m:
                d = m[(f, t + k)] - m[(f, t)]
                rel = d - (ym[t + k] - ym[t])
                drops.append(d)
                line += f' | k={k} Δm={d:+.2f} Δrel={rel:+.2f}'
        if drops:
            n += 1; hits += any(d <= -3 for d in drops)
        p(line)
p(f'  判定可能 {n} 件中、t+2〜t+3 のいずれかで3pt以上低下: {hits} 件')
p('\n[B] 建築受注 前年比-20%超の減少年（H-OBAYASHI-G-01 予測: 同期の利益率は低下せず、t+1の売上が減る）')
for (f, t), v in sorted(g.items()):
    if v < -0.20:
        dm = m[(f, t)] - m[(f, t - 1)] if (f, t - 1) in m and (f, t) in m else float('nan')
        ds = s[(f, t + 1)] / s[(f, t)] - 1 if (f, t + 1) in s else float('nan')
        p(f'  {f:9s} {t} g={v * 100:+.1f}% Δm(t)={dm:+.2f} (年平均Δ {ym[t] - ym[t - 1]:+.2f}) 売上(t+1)/売上(t)-1={ds * 100:+.1f}%')
p('\n[C] 分布ラグ相関: g(t) と Δm(t+k)=m(t+k)-m(t+k-1)、5社年平均Δを除去')
for k in range(0, 4):
    xs, ys = [], []
    for (f, t), v in g.items():
        if (f, t + k) in m and (f, t + k - 1) in m:
            xs.append(v)
            ys.append((m[(f, t + k)] - m[(f, t + k - 1)]) - (ym[t + k] - ym[t + k - 1]))
    p(f'  k={k} n={len(xs)} r={corr(xs, ys):+.3f}')
p('\n[D] g(t) と 売上成長(t+1), (t+2)')
for k in (1, 2):
    xs, ys = [], []
    for (f, t), v in g.items():
        if (f, t + k) in s and (f, t + k - 1) in s:
            xs.append(v); ys.append(s[(f, t + k)] / s[(f, t + k - 1)] - 1)
    p(f'  k={k} n={len(xs)} r={corr(xs, ys):+.3f}')
open(os.path.join(HERE, 'output.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
