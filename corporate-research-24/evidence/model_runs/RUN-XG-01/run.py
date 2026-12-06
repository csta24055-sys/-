"""RUN-XG-01: 提出会社（本体）人員の連結人員に対する弾性と本体人員シェアの異業種比較。
検定対象: H-TRG-G-10（商社5社: 弾性<0.2）、H-RED-G-010（労働は子会社）、H-PWR-G-10（グループ内境界変更で連結保存）、
H-HVC-G-002（人員は粘着的ストック）。入力は input/ のスナップショットのみ。
"""
import csv, math, statistics as st
from pathlib import Path
D = Path(__file__).parent / 'input'
CL = {'TEPCO':'PWR','KEPCO':'PWR','CHUBU':'PWR','JPOWER':'PWR','SOJITZ':'TRG','MARUBENI':'TRG','TOYOTA_TSUSHO':'TRG',
      'SUMITOMO_CORP':'TRG','ITOCHU':'TRG','KANEMATSU':'TRS','MISI':'TRS','MEC':'RED','SHIMIZU':'GCN','KAJIMA':'GCN',
      'TAISEI':'GCN','OBAYASHI':'GCN','TAKENAKA':'GCN','TAKASAGO':'HVC','SANKI':'HVC','SHINRYO':'HVC','KANDENKO':'EIC','EXEO':'EIC'}
C, P = {}, {}
def put(d, c, fy, v):
    if v not in (None, ''): d.setdefault(c, {})[int(fy)] = float(v)
for r in csv.DictReader(open(D / 'ledger_headcount.csv', encoding='utf-8')):
    put(C if r['scope'] == 'C' else P, r['company'], r['fy'], r['value'])
for r in csv.DictReader(open(D / 'trg_panel_RUN-TRG-G-01.csv', encoding='utf-8')):  # panel overrides ledger
    put(C, r['company_id'], r['fy'], r['emp_cons']); put(P, r['company_id'], r['fy'], r['emp_parent'])
for f, c in (('kandenko_RUN-EIC-G-01.csv', 'KANDENKO'), ('exeo_RUN-EIC-G-02.csv', 'EXEO')):
    for r in csv.DictReader(open(D / f, encoding='utf-8')):
        put(C, c, r['fy'], r['emp_cons']); put(P, c, r['fy'], r['emp_parent'])
for r in csv.DictReader(open(D / 'hvc_headcount_RUN-HVC-G-03.csv', encoding='utf-8')):
    if r['company'] == 'SANKI' and r['scope'] == '連結': put(C, 'SANKI', r['period'][2:], r['employees'])
# 境界変更（グループ内再編・連結除外）を含まない窓。年はFY末。
WIN = {'TEPCO': (2016, 2025), 'KEPCO': (2020, 2025), 'CHUBU': (2020, 2023), 'JPOWER': (2020, 2025), 'MEC': (2007, 2025),
       'SHIMIZU': (2024, 2025), 'KAJIMA': (2016, 2025), 'TAISEI': (2015, 2025), 'OBAYASHI': (2015, 2025), 'TAKENAKA': (2015, 2025),
       'TAKASAGO': (2014, 2025), 'SANKI': (2012, 2025), 'KANDENKO': (2008, 2025), 'EXEO': (2009, 2025), 'KANEMATSU': (2024, 2025),
       'MISI': None}
EVENTS = [('TEPCO', 2015, 2016, 'HD化（グループ内）'), ('KEPCO', 2019, 2020, '送配電法的分離（グループ内）'),
          ('CHUBU', 2019, 2020, '送配電・販売分社（グループ内）'), ('JPOWER', 2019, 2020, '送変電分社（グループ内）'),
          ('CHUBU', 2023, 2024, 'トーエネック一部売却・連結除外（グループ外）'), ('EXEO', 2017, 2018, '株式交換による2社買収（グループ外→内）'),
          ('TAKASAGO', 2024, 2025, '海外子会社等の連結化（M&A）')]
def ln(a, b): return math.log(b / a)
print('[A] 長期差分の弾性 ε = Δln(本体)/Δln(連結)（境界変更を含まない窓）と本体シェア')
res = []
for c in sorted(set(C) & set(P), key=lambda x: (CL.get(x, 'Z'), x)):
    yrs = sorted(set(C[c]) & set(P[c]))
    if len(yrs) < 2: continue
    w = WIN.get(c)
    if c in CL and CL[c] == 'TRG': a, b = yrs[0], yrs[-1]
    elif w: 
        cand = [y for y in yrs if w[0] <= y <= w[1]]
        if len(cand) < 2: continue
        a, b = cand[0], cand[-1]
    else: continue
    dc, dp = ln(C[c][a], C[c][b]), ln(P[c][a], P[c][b])
    eps = dp / dc if abs(dc) > 0.02 else None
    share = P[c][b] / C[c][b]
    res.append((CL.get(c), c, a, b, dc, dp, eps, share))
    print(f'  {CL.get(c)} {c:14s} FY{a}->FY{b}: Δln連結={dc:+.3f} Δln本体={dp:+.3f} ε={"n/a(|Δln連結|≤0.02)" if eps is None else f"{eps:+.2f}"}  本体シェア(FY{b})={share:.1%}')
print('\n[B] 年次弾性（連続2年の対が5組以上ある企業、境界変更年を除外）: Δln本体 を Δln連結 に回帰した傾き')
excl = {(e[0], e[2]) for e in EVENTS}
for c in sorted(set(C) & set(P), key=lambda x: (CL.get(x, 'Z'), x)):
    pr = [(ln(C[c][t-1], C[c][t]), ln(P[c][t-1], P[c][t])) for t in sorted(C[c]) if t-1 in C[c] and t in P[c] and t-1 in P[c] and (c, t) not in excl]
    if len(pr) < 5: continue
    xs, ys = zip(*pr); mx, my = st.mean(xs), st.mean(ys)
    sxx = sum((x-mx)**2 for x in xs)
    if sxx == 0: continue
    b = sum((x-mx)*(y-my) for x, y in pr)/sxx
    big = [(round(x,3), round(y,3)) for x, y in pr if x > 0.095]
    print(f'  {CL.get(c)} {c:14s} n={len(pr):2d} 傾き={b:+.2f}  連結+10%超の年(Δln連結,Δln本体)={big}')
print('\n[C] 境界変更イベントでの人員変化（Δln）')
for c, a, b, lab in EVENTS:
    if a in C.get(c, {}) and b in C.get(c, {}):
        dp = f'{ln(P[c][a], P[c][b]):+.3f}' if a in P.get(c, {}) and b in P.get(c, {}) else 'n/a'
        print(f'  {c:9s} FY{a}->FY{b} {lab}: Δln連結={ln(C[c][a], C[c][b]):+.3f} Δln本体={dp}')
print('\n[D] クラスタ別要約（[A]の ε と本体シェア）')
for cl in ('PWR', 'TRG', 'TRS', 'RED', 'GCN', 'HVC', 'EIC'):
    rr = [r for r in res if r[0] == cl]
    if not rr: continue
    es = [r[6] for r in rr if r[6] is not None]
    print(f'  {cl}: ε={[f"{r[1]}:{r[6]:+.2f}" for r in rr if r[6] is not None]}  中央値={st.median(es):+.2f}' if es else f'  {cl}: ε n/a', ' 本体シェア=', [f'{r[1]}:{r[7]:.0%}' for r in rr])
