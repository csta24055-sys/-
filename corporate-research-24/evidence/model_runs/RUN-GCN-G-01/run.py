"""RUN-GCN-G-01: 総合建設5社の経常利益率パネルにおける共通因子と企業固有残差。
入力: input_panel.csv（有報の主要な経営指標等の推移から抽出。ネットワーク不使用）
出力: output.txt
"""
import csv, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, 'input_panel.csv'), encoding='utf-8')))
F = ['SHIMIZU', 'KAJIMA', 'TAISEI', 'OBAYASHI', 'TAKENAKA']
Y = list(range(2011, 2026))
m = {}
for r in rows:
    if r['con_sales'] and r['con_ordinary']:
        m[(r['company'], int(r['fy']))] = float(r['con_ordinary']) / float(r['con_sales']) * 100
out = []
p = out.append

def corr(a, b):
    ma, mb = st.mean(a), st.mean(b)
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    den = (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5
    return num / den if den else float('nan')

p('連結経常利益率(%) FY2011-FY2025')
p('FY    ' + ' '.join(f'{f[:8]:>9}' for f in F))
for y in Y:
    p(f'{y}  ' + ' '.join(f'{m[(f, y)]:9.2f}' for f in F))
# 1) leave-one-out peer mean correlation (levels and first differences)
p('\n[1] 各社と他4社平均の相関（水準・前年差）')
for f in F:
    a = [m[(f, y)] for y in Y]
    b = [st.mean(m[(g, y)] for g in F if g != f) for y in Y]
    da = [a[i] - a[i - 1] for i in range(1, len(a))]
    db = [b[i] - b[i - 1] for i in range(1, len(b))]
    p(f'{f:9s} level r={corr(a, b):.3f} R2={corr(a, b) ** 2:.3f} | diff r={corr(da, db):.3f} R2={corr(da, db) ** 2:.3f} (n={len(a)},{len(da)})')
# 2) two-way variance decomposition
gm = st.mean(m[(f, y)] for f in F for y in Y)
fm = {f: st.mean(m[(f, y)] for y in Y) for f in F}
ym = {y: st.mean(m[(f, y)] for f in F) for y in Y}
tot = sum((m[(f, y)] - gm) ** 2 for f in F for y in Y)
ss_y = sum((ym[y] - gm) ** 2 for f in F for y in Y)
ss_f = sum((fm[f] - gm) ** 2 for f in F for y in Y)
res = {(f, y): m[(f, y)] - fm[f] - ym[y] + gm for f in F for y in Y}
ss_r = sum(v ** 2 for v in res.values())
p(f'\n[2] 分散分解: 年次共通={ss_y / tot:.3f} 企業固定={ss_f / tot:.3f} 残差(企業×年)={ss_r / tot:.3f}')
p('\n[3] 企業×年 残差 |e|>=1.5pt（共通因子・企業平均で説明できない局面）')
for (f, y), v in sorted(res.items(), key=lambda kv: (kv[0][0], kv[0][1])):
    if abs(v) >= 1.5:
        p(f'  {f:9s} {y} e={v:+.2f}pt (margin {m[(f, y)]:.2f}, 年平均 {ym[y]:.2f})')
# 3) KAJIMA-01: FY2014->FY2016 and FY2013->FY2016 changes
p('\n[4] FY2013/FY2014→FY2016 の経常利益率変化（pt）')
for f in F:
    p(f'  {f:9s} 13→16 {m[(f, 2016)] - m[(f, 2013)]:+.2f}  14→16 {m[(f, 2016)] - m[(f, 2014)]:+.2f}')
# 4) post-2019 trough timing
p('\n[5] FY2016-19ピークとFY2020-25トラフ')
for f in F:
    pk = max(range(2016, 2020), key=lambda y: m[(f, y)])
    tr = min(range(2020, 2026), key=lambda y: m[(f, y)])
    p(f'  {f:9s} peak {pk} {m[(f, pk)]:.2f} → trough {tr} {m[(f, tr)]:.2f} depth {m[(f, pk)] - m[(f, tr)]:.2f}pt')
open(os.path.join(HERE, 'output.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
