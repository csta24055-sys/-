"""RUN-SANKI-GR-01: 三機工業の受注→受注残→売上の遅れ（年次・四半期）、利益変化の建築設備寄与、経常利益率とデフレーターの遅れ相関。
入力は同ディレクトリのCSVのみ。実行: python3 run.py"""
import csv, math, statistics as st, os
D = os.path.dirname(os.path.abspath(__file__))
def rows(f): return list(csv.DictReader(open(os.path.join(D, f), encoding='utf-8')))
def num(x): return float(x) if x not in ('', None) else None
def corr(x, y):
    mx, my = st.mean(x), st.mean(y)
    sx = math.sqrt(sum((a-mx)**2 for a in x)); sy = math.sqrt(sum((b-my)**2 for b in y))
    return sum((a-mx)*(b-my) for a, b in zip(x, y))/(sx*sy)
A = {int(r['fy']): r for r in rows('input_annual.csv')}
S = {y: num(r['sales']) for y, r in A.items() if num(r['sales'])}
O = {y: num(r['orders']) for y, r in A.items() if num(r['orders'])}
P = {y: num(r['ordinary_profit']) for y, r in A.items() if num(r['ordinary_profit'])}
DF = {y: num(r['deflator_kenchiku']) for y, r in A.items()}
# [1] 受注残の恒等式（期末受注残 = 前期末 + 受注 − 売上）でFY2020を起点に前後へ延長
B = {2020: num(A[2020]['backlog_end_reported'])}
for y in range(2021, 2026): B[y] = B[y-1] + O[y] - S[y]
for y in range(2019, 2008, -1): B[y] = B[y+1] - O[y+1] + S[y+1]
print('[1] 恒等式の再現（FY2021–FY2025 報告値との差）:', {y: round(B[y]-num(A[y]['backlog_end_reported'])) for y in range(2021, 2026)})
cov = {y: B[y-1]/S[y] for y in S if y-1 in B}
print('    期首受注残/売上:', {y: round(v, 2) for y, v in sorted(cov.items())})
print('    FY2011–FY2024平均 =', round(st.mean([cov[y] for y in range(2011, 2025)]), 2))
g = {y: S[y]/S[y-1]-1 for y in S if y-1 in S}
og = {y: O[y]/O[y-1]-1 for y in O if y-1 in O}
btb = {y: O[y]/S[y] for y in S}
for name, X in (('受注成長率', og), ('受注/売上(book-to-bill)', btb)):
    for k in (0, 1, 2):
        ys = [y for y in sorted(X) if (y+k) in g and y >= 2011]
        print(f'[2] {name}(t) vs 売上成長率(t+{k}): r={corr([X[y] for y in ys],[g[y+k] for y in ys]):+.2f} n={len(ys)}')
# [3] 四半期（建築設備）
Q = rows('input_quarterly_building.csv')
qs = [num(r['building_sales']) for r in Q]; qo = [num(r['building_orders']) for r in Q]
for k in range(0, 5):
    print(f'[3] 建築設備 四半期 水準 受注(t) vs 売上(t+{k}Q): r={corr(qs[k:], qo[:len(qo)-k]):+.2f} n={len(qs)-k}')
sy = [qs[i]/qs[i-4]-1 for i in range(4, len(qs))]; oy = [qo[i]/qo[i-4]-1 for i in range(4, len(qo))]
for k in range(0, 2):
    print(f'[3] 建築設備 四半期 前年同期比 受注(t) vs 売上(t+{k}Q): r={corr(sy[k:], oy[:len(oy)-k]):+.2f} n={len(sy)-k}')
# [4] 利益変化の建築設備寄与
SG = {r['period']: r for r in rows('input_segments.csv')}
for a, b in (('FY2023', 'FY2024'), ('FY2024', 'FY2025'), ('H1FY2025', 'H1FY2026')):
    dp = num(SG[b]['ordinary_or_operating']) - num(SG[a]['ordinary_or_operating'])
    db = num(SG[b]['building']) - num(SG[a]['building'])
    print(f'[4] {a}->{b}: 全社変化{dp:+.0f} 建築設備変化{db:+.0f} 寄与率={db/dp:.2f}')
for p in ('FY2024', 'FY2025'):
    r = SG[p]; me = num(r['machinery'])+num(r['environment'])
    print(f'[4] {p} 機械+環境/セグメント合計 = {100*me/num(r["segment_total"]):+.1f}%')
print('[4] 環境システム 上期 vs 通期 FY2025:', SG['H1FY2025']['environment'], '/', SG['FY2025']['environment'], '（季節性）')
# [5] 経常利益率とデフレーター
om = {y: 100*P[y]/S[y] for y in S}
dm = {y: om[y]-om[y-1] for y in om if y-1 in om}
dl = {y: math.log(DF[y]/DF[y-1]) for y in DF if y-1 in DF and DF[y] and DF[y-1]}
for k in (0, 1, 2):
    ys = [y for y in sorted(dm) if (y-k) in dl]
    print(f'[5] Δ経常利益率(t) vs Δlnデフレーター(t-{k}): r={corr([dm[y] for y in ys],[dl[y-k] for y in ys]):+.2f} n={len(ys)}')
print('[5] 経常利益率:', {y: round(v, 2) for y, v in sorted(om.items())})
print(f'[5] FY2020→FY2022 {om[2022]-om[2020]:+.2f}pt, FY2021→FY2022 {om[2022]-om[2021]:+.2f}pt, FY2020→FY2023 {om[2023]-om[2020]:+.2f}pt')
