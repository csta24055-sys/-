"""RUN-EIC-G-02: 資本配分（営業CF・有形固定資産取得・配当・自己株式取得）の期間集計。H-KANDENKO-G-02の検証とEXEOへの転用。ネットワーク呼出しなし。"""
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
f = lambda x: float(x) if x not in ('', None) else 0.0
def load(n): return {int(r['fy']): r for r in csv.DictReader(open(os.path.join(D, n), encoding='utf-8'))}
K, E = load('kandenko_panel.csv'), load('exeo_panel.csv')
out = []
def agg(P, label, y0, y1, note=''):
    ys = [y for y in range(y0, y1+1) if y in P and P[y]['div_paid'] != '']
    s = lambda k: sum(f(P[y][k]) for y in ys)
    ocf, ppe, div, bb, op = s('ocf'), s('ppe_capex'), s('div_paid'), s('buyback'), s('op_cons')
    sales = s('sales_cons')
    out.append(f"{label} FY{ys[0]}-FY{ys[-1]} (n={len(ys)}): OCF={ocf:,.0f} PPE={ppe:,.0f} 配当={div:,.0f} 自己株={bb:,.0f} 還元計={div+bb:,.0f} "
               f"還元/PPE={(div+bb)/ppe:.2f} 還元/OCF={(div+bb)/ocf:.2f} PPE/売上={100*ppe/sales:.2f}% {note}")
agg(K, 'KANDENKO', 2004, 2014, '（形成に未使用）')
agg(K, 'KANDENKO', 2015, 2024)
agg(K, 'KANDENKO', 2025, 2025, '（自己株式30,001は東電PGからのToSTNeT-3取得＝親会社持分売却の受け皿）')
# 自己株式取得を除いた FY2025
P2 = dict(K); r = dict(K[2025]); r['buyback'] = '0'; P2[2025] = r
agg(P2, 'KANDENKO(東電PG分の自己株取得を除く)', 2025, 2025)
agg(E, 'EXEO', 2012, 2017, '（大型買収前）')
agg(E, 'EXEO', 2018, 2025, '（2018年株式交換による3社子会社化以降；現金支出を伴う買収は別途、未集計）')
out.append('--- 年次 PPE/売上(%) と 配当性向の代理（配当/営業利益）')
for name, P in (('KANDENKO', K), ('EXEO', E)):
    seq = []
    for y in sorted(P):
        if P[y]['div_paid'] == '' or P[y]['op_cons'] == '': continue
        seq.append(f"FY{y}:{100*f(P[y]['ppe_capex'])/f(P[y]['sales_cons']):.1f}/{100*f(P[y]['div_paid'])/f(P[y]['op_cons']):.0f}")
    out.append(name+' '+' '.join(seq))
out.append('--- 事前登録予測2（利益急増年度に還元の伸び>設備投資の伸び）の判定')
for y in (2016, 2017, 2024, 2025):
    d_op = f(K[y]['op_cons'])-f(K[y-1]['op_cons'])
    d_ret = f(K[y]['div_paid'])+f(K[y]['buyback'])-f(K[y-1]['div_paid'])-f(K[y-1]['buyback'])
    d_ppe = f(K[y]['ppe_capex'])-f(K[y-1]['ppe_capex'])
    out.append(f"KANDENKO FY{y}: Δ営業利益={d_op:+,.0f} Δ還元={d_ret:+,.0f} Δ設備投資={d_ppe:+,.0f} → {'還元>投資' if d_ret > d_ppe else '投資>=還元'}")
open(os.path.join(D, 'output.txt'), 'w', encoding='utf-8').write('\n'.join(out)+'\n'); print('\n'.join(out))
