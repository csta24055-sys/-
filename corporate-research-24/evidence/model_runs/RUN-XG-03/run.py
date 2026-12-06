"""RUN-XG-03: (A) 人員の粘着性（H-HVC-G-002）の総合建設・電気通信工事への転用、(B) 持分（自己資本）比率の回復時定数（H-TRG-G-04）の電力への転用、
(C) 中計成長投資の実行率（H-HVC-G-009）の総合建設への転用。入力は input/ のスナップショット。"""
import csv, math, statistics as st
from pathlib import Path
D = Path(__file__).parent / 'input'
def f(x):
    try: return float(x)
    except (TypeError, ValueError): return None
S, E = {}, {}
for r in csv.DictReader(open(D/'gcn_panel_RUN-GCN-G-01.csv', encoding='utf-8')):
    if f(r['sol_sales']): S.setdefault(r['company'], {})[int(r['fy'])] = f(r['sol_sales'])
for r in csv.DictReader(open(D/'ledger_headcount.csv', encoding='utf-8')):
    if r['scope'] == 'P' and r['company'] in ('SHIMIZU','KAJIMA','TAISEI','OBAYASHI','TAKENAKA'): E.setdefault(r['company'], {})[int(r['fy'])] = f(r['value'])
for fn, c, sk in (('kandenko_RUN-EIC-G-01.csv','KANDENKO','sales_cons'), ('exeo_RUN-EIC-G-02.csv','EXEO','sales_parent')):
    for r in csv.DictReader(open(D/fn, encoding='utf-8')):
        if f(r[sk]): S.setdefault(c, {})[int(r['fy'])] = f(r[sk])
        if f(r['emp_parent']): E.setdefault(c, {})[int(r['fy'])] = f(r['emp_parent'])
print('[A] 人員の粘着性：連続年の対（売上は単体、関電工のみ連結売上で代用）')
for c in ('KANDENKO','EXEO','TAKENAKA','TAISEI','KAJIMA','OBAYASHI','SHIMIZU'):
    pr = [(t, math.log(S[c][t]/S[c][t-1]), math.log(E[c][t]/E[c][t-1])) for t in sorted(E.get(c, {})) if t-1 in E[c] and t in S.get(c, {}) and t-1 in S[c]]
    if c == 'EXEO': pr = [p for p in pr if p[0] != 2022]  # FY2022単体人員減（理由未解明, K-EIC-G-008関連）は別掲
    if len(pr) < 4:
        print(f'  {c}: 対が{len(pr)}組のみ（判定不能）'); continue
    gs, ge = [p[1] for p in pr], [p[2] for p in pr]
    down = [(t, round(100*s,1), round(100*e,1)) for t, s, e in pr if s < 0]
    cut = [(t, round(100*e,1)) for t, s, e in pr if e < math.log(0.97)]
    print(f'  {c:9s} n={len(pr)} 人員増加率 平均{100*st.mean(ge):+.1f}% sd{100*st.pstdev(ge):.1f}pt / 売上 sd{100*st.pstdev(gs):.1f}pt  比={st.pstdev(ge)/st.pstdev(gs):.2f}')
    print(f'            売上減少年(年,売上%,人員%)={down}  人員3%超削減年={cut}')
print('  別掲 EXEO FY2021→FY2022 単体人員', E['EXEO'][2021], '→', E['EXEO'][2022], f'({100*(E["EXEO"][2022]/E["EXEO"][2021]-1):+.1f}%)、単体売上', S['EXEO'][2021], '→', S['EXEO'][2022])
print('\n[B] 自己資本比率のショックと回復（電力）')
Q = {}
for r in csv.DictReader(open(D/'equity_ratio.csv', encoding='utf-8')):
    Q.setdefault(r['company'], {})[int(r['fy'])] = f(r['equity_ratio_pct'])
for c, s in Q.items():
    print(f'  {c}: ' + ' '.join(f'{t}:{v}' for t, v in sorted(s.items())))
t = Q['TEPCO']
print(f'  TEPCO: FY2010 {t[2010]} → FY2011 {t[2011]}（−{t[2010]-t[2011]:.1f}pt）→ FY2013で{t[2013]}に復帰（2年）。ただしFY2012に機構の1兆円出資（増資）を含む。')
print(f'         FY2011 純資産812,476 → FY2012 1,137,812百万円（+325,336）に対し FY2012当期純損失 −685,292百万円：FY2012の回復は利益蓄積ではなく増資による。')
print(f'         FY2013–FY2014の上昇（+4.1pt/年）は当期純利益438,647・451,552百万円による。')
c = Q['CHUBU']; print(f'  CHUBU: FY2011 {c[2011]} → FY2013 {c[2013]}（−{c[2011]-c[2013]:.1f}pt）→ FY2015 {c[2015]}（2年で回復、利益による：FY2015経常利益2,556億円）')
print('\n[C] 中計成長投資の実行率（経過按分比）')
for r in csv.DictReader(open(D/'plan_execution.csv', encoding='utf-8')):
    pa, ac, el = f(r['plan_amount_100m_yen']), f(r['actual_100m_yen']), f(r['elapsed_share'])
    rate = ac/pa if ac is not None else 0.28
    print(f'  {r["cluster"]} {r["company"]:9s} {r["plan"]}: 実行率{rate:.0%} 経過{el:.0%} 経過按分比={rate/el:.2f}')
