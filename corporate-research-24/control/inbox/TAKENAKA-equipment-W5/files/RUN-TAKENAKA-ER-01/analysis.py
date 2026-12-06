"""RUN-TAKENAKA-ER-01: Takenaka equipment-layer checks (H-XE-03, H-GCN-E-04 bounds, H-TAKENAKA-E-03 crisis period, cohort counts).
Inputs: input_series.csv (S-TAKENAKA-E-004 p.1-3 2026/08/07 edition; R&D/sales from M-TAKENAKA-E2-*, M-GCN-E-*, M-TAKENAKA-E-*).
Run: python3 -I analysis.py input_series.csv"""
import csv, sys, math
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
f = lambda r, k: float(r[k]) if r[k] not in ('', None) else None
R = {int(r['year']): r for r in rows}
def corr(x, y):
    n = len(x); mx = sum(x)/n; my = sum(y)/n
    sxy = sum((a-mx)*(b-my) for a, b in zip(x, y)); sx = math.sqrt(sum((a-mx)**2 for a in x)); sy = math.sqrt(sum((b-my)**2 for b in y))
    return sxy/(sx*sy)
print('== 1. Scope1+2 basis check (group) ==')
for y in range(2019, 2026):
    r = R[y]; s1 = f(r,'scope1_group_t'); loc = f(r,'scope2_location_group_t'); mk = f(r,'scope2_market_group_t'); rep = f(r,'scope12_reported_t')
    print(y, 'S1+loc=', s1+loc, 'S1+mkt=', (s1+mk) if mk else None, 'reported=', rep)
s19 = f(R[2019],'scope12_reported_t'); loc25 = f(R[2025],'scope1_group_t')+f(R[2025],'scope2_location_group_t')
print('2025 location-basis total', loc25, 'vs2019 %.1f%%' % (100*(loc25/s19-1)), '; reported basis %.1f%%' % (100*(f(R[2025],'scope12_reported_t')/s19-1)))
print('== 2. YoY >5% changes and co-moving drivers ==')
for y in range(2020, 2026):
    a = f(R[y-1],'scope12_reported_t'); b = f(R[y],'scope12_reported_t')
    print(y, 'scope12 yoy %.1f%%' % (100*(b/a-1)), 'scope1 yoy %.1f%%' % (100*(f(R[y],'scope1_group_t')/f(R[y-1],'scope1_group_t')-1)),
          'diesel yoy %.1f%%' % (100*(f(R[y],'single_diesel_km3')/f(R[y-1],'single_diesel_km3')-1)),
          'area yoy %.1f%%' % (100*(f(R[y],'single_floor_area_kM2')/f(R[y-1],'single_floor_area_kM2')-1)))
d25 = f(R[2025],'scope12_reported_t')-f(R[2024],'scope12_reported_t')
basis = f(R[2025],'scope2_market_group_t')-f(R[2025],'scope2_location_group_t')
print('2024->2025 change', d25, 'of which basis switch', basis, 'share %.0f%%' % (100*basis/d25), 'scope1 part', f(R[2025],'scope1_group_t')-f(R[2024],'scope1_group_t'))
ys = list(range(2019, 2026))
print('corr(group scope1, single diesel) = %.2f' % corr([f(R[y],'scope1_group_t') for y in ys],[f(R[y],'single_diesel_km3') for y in ys]))
print('corr(group scope1, single floor area) = %.2f' % corr([f(R[y],'scope1_group_t') for y in ys],[f(R[y],'single_floor_area_kM2') for y in ys]))
for y in ys:
    print(y, 'construction CO2 per area kg/m2 = %.1f' % (1000*f(R[y],'single_construction_co2_kt')/f(R[y],'single_floor_area_kM2')),
          'site green power share of construction electricity = %.0f%%' % (100*f(R[y],'site_green_power_kwh')/1e6/f(R[y],'single_electricity_gwh')))
print('== 3. H-GCN-E-04 bounds (adjusted ratio 2025/2019 from C-GCN-E-002) ==')
ratio = 1.06/2.69
print('adjusted ratio %.3f (decline %.1f%%)' % (ratio, 100*(1-ratio)))
print('factor ratio needed so remaining decline <40%%: < %.3f (factor fall > %.1f%%)' % (ratio/0.6, 100*(1-ratio/0.6)))
print('combined factor*mix ratio needed so remaining decline <20%%: < %.3f (fall > %.1f%%)' % (ratio/0.8, 100*(1-ratio/0.8)))
print('if factor fell as electricity sector FY2022->FY2023 (0.437->0.421): remaining decline %.1f%%' % (100*(1-ratio/(0.421/0.437))))
print('if factor fell 28.7%% (sector 2013->2023 contribution): remaining decline %.1f%%' % (100*(1-ratio/(1-0.287))))
print('== 4. 2025 cohort counts (yoy) ==')
for k in ['zeb_planned','casbee_s_count','casbee_sa_count','env_cert_projects','opco2_delivered_t']:
    print(k, '2024->2025 %.0f%%' % (100*(f(R[2025],k)/f(R[2024],k)-1)))
print('== 5. R&D vs sales in crisis period 2008-2013 ==')
for y in [2008,2009,2010,2011,2012,2013]:
    print(y, 'rd', f(R[y],'rd_expense_mjpy'), 'sales', f(R[y],'net_sales_mjpy'), 'rd/sales %.2f%%' % (100*f(R[y],'rd_expense_mjpy')/f(R[y],'net_sales_mjpy')))
print('2008->2013 rd %.1f%%, sales %.1f%%' % (100*(f(R[2013],'rd_expense_mjpy')/f(R[2008],'rd_expense_mjpy')-1), 100*(f(R[2013],'net_sales_mjpy')/f(R[2008],'net_sales_mjpy')-1)))
yy=[2009,2010,2011,2012,2013]
print('corr(rd growth, sales growth) 2009-2013 = %.2f' % corr([f(R[y],'rd_expense_mjpy')/f(R[y-1],'rd_expense_mjpy')-1 for y in yy],[f(R[y],'net_sales_mjpy')/f(R[y-1],'net_sales_mjpy')-1 for y in yy]))
