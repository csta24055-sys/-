# RUN-MISI-GR-01: MISI-general-W5. Long-run profit level via parent pickup, FY2026H1 interim tests, FY2025 SGA decomposition check.
import csv, sys, os
d = {}
for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'input.csv'), encoding='utf-8')):
    d[(r['series'], r['period'])] = float(r['value'])
g = lambda s, p: d[(s, p)]
pct = lambda a, b: (a / b - 1) * 100
print('== A. Itochu 50% pickup x2 (approximate MISI profit, 億円; parent-side adjustments ignored)')
prev = None
for y in range(2010, 2019):
    v = g('itochu_pickup', f'FY{y}')
    print(f'FY{y} pickup={v:5.0f} x2={2*v:5.0f}' + (f' yoy={pct(v, prev):6.1f}%' if prev else ''))
    prev = v
a1114 = sum(2 * g('itochu_pickup', f'FY{y}') for y in range(2011, 2015)) / 4
a2125 = sum(g('misi_profit', f'FY{y}') for y in range(2021, 2026)) / 5
print(f'avg x2 FY2011-14={a1114:.1f}  avg MISI FY2021-25={a2125:.1f}  ratio={a2125/a1114:.2f}  FY2020={g("misi_profit","FY2020"):.1f}  FY2025/avg1114={g("misi_profit","FY2025")/a1114:.2f}')
print('== B. FY2026H1 interim (H-TRS-G-04 / H-TRS-G-07)')
print(f'revenue H1 yoy={pct(g("rev_h1","FY2026H1"), g("rev_h1","FY2025H1")):.2f}%')
print(f'WC vs FY start={pct(g("wc","FY2026H1end"), g("wc","FY2025end")):.2f}%')
ann = g('wc', 'FY2026H1end') / (2 * g('rev_h1', 'FY2026H1'))
print(f'WC / annualised H1 revenue={ann:.3f} (prediction range 0.35-0.42)')
de0 = g('debt_st', 'FY2025end') + g('debt_lt', 'FY2025end'); de1 = g('debt_st', 'FY2026H1end') + g('debt_lt', 'FY2026H1end')
print(f'interest-bearing debt {de0:.0f}->{de1:.0f} diff={de1-de0:.0f} ({pct(de1,de0):.2f}%)')
print(f'fixed assets diff={g("fixed_assets","FY2026H1end")-g("fixed_assets","FY2025end"):.0f}')
print(f'PL fx H1 yoy={pct(g("pl_fx","FY2026H1"), g("pl_fx","FY2025H1")):.2f}%  BS fx vs FY start={pct(g("bs_fx","FY2026H1end"), g("bs_fx","FY2025end")):.2f}%')
print('== C. SGA (H-TRS-G-06)')
print(f'FY2025: GP {pct(g("gp","FY2025"),g("gp","FY2024")):.2f}%  SGA {pct(g("sga","FY2025"),g("sga","FY2024")):.2f}%  PL fx {pct(g("pl_fx","FY2025"),g("pl_fx","FY2024")):.2f}%')
cagr = ((g('hc_single', '2026-04') / g('hc_single', '2022-04')) ** 0.25 - 1) * 100
print(f'single headcount CAGR 2022-04->2026-04={cagr:.2f}%/yr')
print(f'FY2026H1: GP {pct(g("gp","FY2026H1"),g("gp","FY2025H1")):.2f}%  SGA {pct(g("sga","FY2026H1"),g("sga","FY2025H1")):.2f}%')
