"""RUN-KANEMATSU-EF-01: reproduce KANEMATSU-equipment-W5 calculations (C-KANEMATSU-ER-003/009/010)
and add Scope3 category 2 ratios (C-KANEMATSU-EF-003). Usage: python3 run.py input.csv > output.txt"""
import csv, sys, statistics as st
d = {}
for r in csv.DictReader(open(sys.argv[1] if len(sys.argv) > 1 else 'input.csv', encoding='utf-8')):
    d.setdefault(r['key'], {})[r['fy']] = float(r['value'])
FY = ['FY2021', 'FY2022', 'FY2023', 'FY2024', 'FY2025']
g = lambda k, y: d[k][y]
print('## 1. electricity per company (MWh/company)')
for y in FY:
    print(y, round(g('electricity', y) / g('companies', y), 1))
print('electricity change FY21->25 %', round((g('electricity', 'FY2025') / g('electricity', 'FY2021') - 1) * 100, 1),
      '| companies change %', round((g('companies', 'FY2025') / g('companies', 'FY2021') - 1) * 100, 1),
      '| per-company change %', round(((g('electricity', 'FY2025') / g('companies', 'FY2025')) / (g('electricity', 'FY2021') / g('companies', 'FY2021')) - 1) * 100, 1))
print('companies range rel. to min %', round((max(d['companies'].values()) / min(d['companies'].values()) - 1) * 100, 1))
print('## 2. Scope2/electricity (t/MWh) and year-on-year decomposition of Scope2')
for y in FY:
    print(y, round(g('scope2', y) / g('electricity', y), 3))
for a, b in zip(FY, FY[1:]):
    i0, i1 = g('scope2', a) / g('electricity', a), g('scope2', b) / g('electricity', b)
    vol = (g('electricity', b) - g('electricity', a)) * i0
    inten = g('electricity', b) * (i1 - i0)
    s12a, s12b = g('scope1', a) + g('scope2', a), g('scope1', b) + g('scope2', b)
    print(f'{a}->{b}: S1+2 {s12a:.0f}->{s12b:.0f} ({(s12b/s12a-1)*100:.1f}%), dS1 {g("scope1",b)-g("scope1",a):.0f}, '
          f'dS2 {g("scope2",b)-g("scope2",a):.0f} = volume {vol:.0f} + intensity {inten:.0f}')
print('NOTE: the intensity term mixes emission-factor vintage, domestic/overseas and supplier mix, company composition'
      ' and renewable procurement; the disclosure does not allow separating them (C-KANEMATSU-EF-001).')
print('## 3. environmental pile factor (t-CO2/m3)')
print('current', round(g('pile_ae', 'FY2025') / g('pile_vol', 'FY2025'), 4), 'cumulative', round(g('pile_ae_cum', 'FY2025') / g('pile_vol_cum', 'FY2025'), 4))
print('pile share of avoided %', round(g('pile_ae', 'FY2025') / g('avoided', 'FY2025') * 100, 2),
      '| JCM assumed / avoided % (different denominator basis, reference only)', round(g('jcm_assumed', 'FY2025') / g('avoided', 'FY2025') * 100, 3),
      '| undisclosed share %', round((1 - g('pile_ae', 'FY2025') / g('avoided', 'FY2025')) * 100, 1))
print('## 4. Scope3 category 2 (capital goods)')
c2 = [g('cat2', y) for y in FY]
for y in FY:
    s12 = g('scope1', y) + g('scope2', y)
    print(y, int(g('cat2', y)), 'cat2/(S1+2)=', round(g('cat2', y) / s12, 2))
print('cat2 mean', round(st.mean(c2)), 'CV', round(st.pstdev(c2) / st.mean(c2), 3), 'max/min', round(max(c2) / min(c2), 2))
print('yoy %', [round((b / a - 1) * 100, 1) for a, b in zip(c2, c2[1:])])
print('5yr sum cat2', int(sum(c2)), '| 5yr sum S1+2', int(sum(g('scope1', y) + g('scope2', y) for y in FY)))
