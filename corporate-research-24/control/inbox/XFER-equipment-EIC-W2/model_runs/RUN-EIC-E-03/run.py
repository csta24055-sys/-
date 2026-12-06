"""RUN-EIC-E-03: 自社排出（Scope1/2）の削減要因分解とScope3 Cat11の版間（算定ヴィンテージ）比較。
ネットワーク呼出しなし。実行: python3 run.py"""
import csv, os
H = os.path.dirname(os.path.abspath(__file__))
R = list(csv.DictReader(open(os.path.join(H, 'input_ghg.csv'), encoding='utf-8')))
S = {int(r['fy']): float(r['consolidated_sales_mn_jpy']) for r in csv.DictReader(open(os.path.join(H, 'input_sales.csv'), encoding='utf-8'))}
f = lambda x: float(x) if x not in ('', None) else None
out = []
def dec(cid, vint, y0, y1, s2key):
    a = [r for r in R if r['company_id'] == cid and r['vintage'] == vint and int(r['fy']) == y0][0]
    b = [r for r in R if r['company_id'] == cid and r['vintage'] == vint and int(r['fy']) == y1][0]
    d1 = f(b['scope1']) - f(a['scope1']); d2 = f(b[s2key]) - f(a[s2key]); tot = d1 + d2
    return d1, d2, tot, (f(a['scope1']) + f(a[s2key]))
out.append('# Scope1+2 削減の分解（基準年→最新）')
d1, d2, tot, base = dec('EXEO', 'TCFD2026-06', 2020, 2024, 'scope2_market')
out.append(f'EXEO FY2020→FY2024: Scope1+2 {tot:+,.0f}t ({tot/base:+.1%}); Scope1寄与 {d1:+,.0f}t ({d1/tot:.0%}), Scope2寄与 {d2:+,.0f}t ({d2/tot:.0%})')
d1, d2, tot, base = dec('KANDENKO', '有報FY2025', 2020, 2024, 'scope2_market')
out.append(f'KANDENKO FY2020→FY2024 (マーケット基準): Scope1+2 {tot:+,.0f}t ({tot/base:+.1%}); Scope1寄与 {d1:+,.0f}t ({d1/tot:.0%}), Scope2寄与 {d2:+,.0f}t ({d2/tot:.0%})')
l1, l2, ltot, lbase = dec('KANDENKO', '有報FY2025', 2020, 2024, 'scope2_location')
out.append(f'KANDENKO FY2020→FY2024 (ロケーション基準): Scope1+2 {ltot:+,.0f}t ({ltot/lbase:+.1%}); Scope2寄与 {l2:+,.0f}t')
out.append(f'KANDENKO Scope2削減のうち電力証書・調達係数選択（マーケット−ロケーション差）に帰属: {d2-l2:+,.0f}t ({(d2-l2)/d2:.0%} of マーケット基準Scope2削減)')
k24 = [r for r in R if r['company_id'] == 'KANDENKO' and r['fy'] == '2024'][0]
out.append(f"KANDENKO FY2024 Scope3比率（ロケーション基準Scope1+2に対し）: {f(k24['scope3_total'])/(f(k24['scope3_total'])+f(k24['scope1'])+f(k24['scope2_location'])):.1%}")
out.append('\n# EXEO Scope3 Cat11 の版間比較（同一年度の値が版で変わるか）')
for fy in (2020, 2021, 2022, 2023):
    vs = [(r['vintage'], f(r['scope3_cat11'])) for r in R if r['company_id'] == 'EXEO' and int(r['fy']) == fy]
    out.append(f'FY{fy}: ' + '; '.join(f'{v} {x:,.0f}' for v, x in vs))
latest = {}
for r in R:
    if r['company_id'] == 'EXEO': latest[int(r['fy'])] = r  # file order = vintage order
out.append('\n# EXEO Cat11 最新版系列と売上（強度 t/百万円）')
prev = None
for fy in sorted(latest):
    c = f(latest[fy]['scope3_cat11']); s = S[fy]
    line = f"FY{fy} [{latest[fy]['vintage']}]: Cat11 {c:,.0f}t / 売上 {s:,.0f} / 強度 {c/s:.3f}"
    if prev: line += f" / Cat11前年比 {c/prev[0]-1:+.1%} / 売上前年比 {s/prev[1]-1:+.1%}"
    prev = (c, s); out.append(line)
a = [r for r in R if r['vintage'] == 'TCFD2026-06' and r['fy'] == '2020'][0]; b = [r for r in R if r['vintage'] == 'TCFD2026-06' and r['fy'] == '2024'][0]
dS3 = f(b['scope3_total']) - f(a['scope3_total']); dC11 = f(b['scope3_cat11']) - f(a['scope3_cat11'])
out.append(f'EXEO Scope3 FY2020→FY2024 {dS3:+,.0f}t のうち Cat11 {dC11:+,.0f}t ({dC11/dS3:.0%})')
old = [r for r in R if r['vintage'] == 'TCFD2024-06' and r['fy'] == '2020'][0]
out.append(f"基準年Cat11の再表示: {f(old['scope3_cat11']):,.0f} → {f(a['scope3_cat11']):,.0f} ({f(a['scope3_cat11'])/f(old['scope3_cat11'])-1:+.1%}); Scope3基準年 {f(old['scope3_total']):,.0f} → {f(a['scope3_total']):,.0f}")
r23 = [r for r in R if r['vintage'] == 'TCFD2026-06' and r['fy'] == '2023'][0]
out.append(f"FY2023 Scope3削減率: 再表示後基準 {f(r23['scope3_total'])/f(a['scope3_total'])-1:+.1%} / 旧基準 {f(r23['scope3_total'])/f(old['scope3_total'])-1:+.1%}")
txt = '\n'.join(out); print(txt); open(os.path.join(H, 'output_summary.txt'), 'w', encoding='utf-8').write(txt + '\n')
