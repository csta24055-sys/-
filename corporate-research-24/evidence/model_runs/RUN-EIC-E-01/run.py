"""RUN-EIC-E-01: 施工容量（繰越・完成）と利益率の検証（関電工 屋内線・環境設備 FY2014-2025、エクシオ 都市インフラ FY2021-2025）。
ネットワーク呼出しなし。入力は同ディレクトリのCSV（有報からの転記）。実行: python3 run.py
"""
import csv, math, os
H = os.path.dirname(os.path.abspath(__file__))
def rd(n): return list(csv.DictReader(open(os.path.join(H, n), encoding='utf-8')))
def f(x): return None if x in ('', None) else float(x)
def pearson(a, b):
    n = len(a); ma, mb = sum(a)/n, sum(b)/n
    sa = math.sqrt(sum((x-ma)**2 for x in a)); sb = math.sqrt(sum((y-mb)**2 for y in b))
    return sum((x-ma)*(y-mb) for x, y in zip(a, b))/(sa*sb)
def spearman(a, b):
    def rk(v):
        s = sorted(range(len(v)), key=lambda i: v[i]); r = [0]*len(v)
        for k, i in enumerate(s): r[i] = k+1
        return r
    return pearson(rk(a), rk(b))
out = []
K = rd('input_kandenko_iw.csv'); K0 = rd('input_kandenko_cons_2011_2013.csv')
rows = []
prev = None
for r in K:
    fy = int(r['fy']); o, c, co = f(r['iw_orders']), f(r['iw_completed']), f(r['iw_carry_out'])
    d = dict(fy=fy, orders=o, completed=c, backlog=co, backlog_ratio=co/c, oc_ratio=o/c,
             tepco_order_share_pct=100*f(r['iw_orders_tepco'])/o, public_order_share_pct=100*f(r['iw_orders_public'])/o,
             cons_ord_margin_pct=100*f(r['cons_ordinary_profit'])/f(r['cons_sales']),
             parent_sales_per_emp=f(r['parent_sales'])/f(r['parent_employees']),
             tepco_share_parent_completed_pct=f(r['tepco_share_parent_completed_pct']))
    if prev:
        d['orders_g'] = o/prev['orders']-1; d['completed_g'] = c/prev['completed']-1
        d['margin_chg_pt'] = d['cons_ord_margin_pct']-prev['cons_ord_margin_pct']
        d['emp_g'] = f(r['parent_employees'])/prev['_pe']-1
    d['_pe'] = f(r['parent_employees'])
    d['acct_break'] = (fy == 2021)  # 収益認識基準適用（FY2021期首）
    rows.append(d); prev = d
with open(os.path.join(H, 'output_kandenko_iw.csv'), 'w', newline='', encoding='utf-8') as fo:
    keys = ['fy','orders','completed','backlog','backlog_ratio','oc_ratio','orders_g','completed_g','tepco_order_share_pct','public_order_share_pct','cons_ord_margin_pct','margin_chg_pt','parent_sales_per_emp','emp_g','tepco_share_parent_completed_pct','acct_break']
    w = csv.writer(fo); w.writerow(keys)
    for d in rows: w.writerow([('' if d.get(k) is None else (round(d[k],4) if isinstance(d.get(k), float) else d.get(k))) for k in keys])
out.append('# KANDENKO 屋内線・環境設備（提出会社）')
ts = [d['tepco_order_share_pct'] for d in rows]
out.append(f'P1 TEPCO受注比率 FY2014-2025: min {min(ts):.2f}% max {max(ts):.2f}% (予測: 数%以下)')
g = [d for d in rows if 'completed_g' in d and not d['acct_break']]
out.append('完成工事高伸び率（FY2021会計基準変更年を除く）: ' + ', '.join(f"FY{d['fy']} {100*d['completed_g']:+.1f}%" for d in g))
out.append(f"最大完成伸び {100*max(d['completed_g'] for d in g):.1f}%  最大受注伸び {100*max(d['orders_g'] for d in g):.1f}%")
hi = [d for d in g if d['orders_g'] > 0.10]
out.append('受注+10%超の年: ' + ', '.join(f"FY{d['fy']} 受注{100*d['orders_g']:+.1f}% 完成{100*d['completed_g']:+.1f}% 繰越比{d['backlog_ratio']:.2f}" for d in hi))
# backlog ratio(t-1) vs margin change(t)
pairs = [(rows[i-1]['backlog_ratio'], rows[i]['margin_chg_pt']) for i in range(1, len(rows)) if not rows[i]['acct_break']]
a, b = zip(*pairs)
out.append(f'繰越比(t-1) vs 経常利益率変化(t): n={len(a)} pearson={pearson(a,b):.2f} spearman={spearman(a,b):.2f}')
pairs2 = [(rows[i]['orders_g'], rows[i]['margin_chg_pt']) for i in range(1, len(rows)) if not rows[i]['acct_break']]
a2, b2 = zip(*pairs2)
out.append(f'受注伸び(t) vs 経常利益率変化(t): n={len(a2)} pearson={pearson(a2,b2):.2f} spearman={spearman(a2,b2):.2f}')
m0 = [100*f(r['cons_ordinary_profit'])/f(r['cons_sales']) for r in K0]
out.append('連結経常利益率 FY2011-2013: ' + ', '.join(f'{x:.1f}%' for x in m0) + ' / FY2014-2025: ' + ', '.join(f"{d['cons_ord_margin_pct']:.1f}%" for d in rows))
out.append('TEPCO向け完成比率（提出会社全体）: ' + ', '.join(f"FY{d['fy']} {d['tepco_share_parent_completed_pct']}%" for d in rows))
# EXEO
E = rd('input_exeo_segments.csv')
out.append('\n# EXEO 都市インフラ vs 通信キャリア（3区分ベース、FY2021は組替後）')
pe = None
for r in E:
    fy = int(r['fy']); um = 100*f(r['urban_profit'])/f(r['urban_sales']); cm = 100*f(r['carrier_profit'])/f(r['carrier_sales'])
    s = f"FY{fy}: 都市インフラ利益率 {um:.2f}% / 通信キャリア {cm:.2f}% / 差 {um-cm:+.2f}pt"
    if f(r['urban_orders']): s += f" / 受注-売上 {f(r['urban_orders'])-f(r['urban_sales']):+,.0f}百万円"
    if f(r['urban_employees']): s += f" / 一人当たり売上 {f(r['urban_sales'])/f(r['urban_employees']):.1f}百万円"
    if pe: s += f" / 売上伸び {100*(f(r['urban_sales'])/pe-1):+.1f}%"
    pe = f(r['urban_sales']); out.append(s)
txt = '\n'.join(out); print(txt)
open(os.path.join(H, 'output_summary.txt'), 'w', encoding='utf-8').write(txt + '\n')
