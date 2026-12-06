"""RUN-GCN-E-01: Structure of Scope3 Category 11 (operational CO2 of delivered buildings) in GCN.
Questions: (a) is Cat11 year-to-year variation larger than activity (sales) variation? (b) does Cat11 track
floor area (OBAYASHI-E-01) and sales (KAJIMA-E-02)? (c) TAKENAKA-E-02 decomposition: does per-area
operational CO2 still fall >=55% after fixing coverage and floor area?  Input: input_cat11.csv. No network."""
import csv, json, math, collections
R = collections.defaultdict(list)
for r in csv.DictReader(open('input_cat11.csv', encoding='utf-8')):
    R[r['company']].append(r)
f = lambda v: float(v) if v not in ('', None) else None
def corr(a, b):
    a, b = zip(*[(x, y) for x, y in zip(a, b) if x is not None and y is not None])
    ma, mb = sum(a)/len(a), sum(b)/len(b)
    va = sum((x-ma)**2 for x in a); vb = sum((y-mb)**2 for y in b)
    return round(sum((x-ma)*(y-mb) for x, y in zip(a, b))/math.sqrt(va*vb), 3), len(a)
def sd(xs):
    m = sum(xs)/len(xs); return math.sqrt(sum((x-m)**2 for x in xs)/(len(xs)-1))
out = {}
for c, rows in R.items():
    rows.sort(key=lambda r: int(r['year']))
    cat11 = [f(r['cat11_t']) for r in rows]; sales = [f(r['sales_mjpy']) for r in rows]; cat1 = [f(r['cat1_t']) for r in rows]
    dl = lambda xs: [math.log(xs[i]/xs[i-1]) for i in range(1, len(xs))]
    o = dict(years=[rows[0]['year'], rows[-1]['year']],
             sd_dlog_cat11=round(sd(dl(cat11)), 3), sd_dlog_sales=round(sd(dl(sales)), 3), sd_dlog_cat1=round(sd(dl(cat1)), 3),
             corr_cat11_sales=corr(cat11, sales), corr_dlog_cat11_dlog_sales=corr(dl(cat11), dl(sales)))
    o['volatility_ratio_cat11_to_sales'] = round(o['sd_dlog_cat11']/o['sd_dlog_sales'], 2)
    area = [f(r['area_km2']) for r in rows]
    if any(area):
        o['corr_cat11_area'] = corr(cat11, area)
        o['cat11_per_area_t_per_m2'] = {r['year']: round(f(r['cat11_t'])/(f(r['area_km2'])*1000), 3) for r in rows if f(r['area_km2'])}
    if c == 'TAKENAKA':
        dec = {}
        for r in rows:
            oc, cov, a = f(r['opco2_delivered_t']), f(r['coverage_pct']), f(r['area_km2'])
            dec[r['year']] = dict(raw_t_per_m2=round(oc/(a*1000), 3), coverage_adj_t_per_m2=round(oc/(cov/100)/(a*1000), 3))
        o['decomposition'] = dec
        y0, y1 = rows[0]['year'], rows[-1]['year']
        o['change_2019_2025_pct'] = dict(
            opco2_total=round(100*(f(rows[-1]['opco2_delivered_t'])/f(rows[0]['opco2_delivered_t'])-1), 1),
            per_area_raw=round(100*(dec[y1]['raw_t_per_m2']/dec[y0]['raw_t_per_m2']-1), 1),
            per_area_coverage_adj=round(100*(dec[y1]['coverage_adj_t_per_m2']/dec[y0]['coverage_adj_t_per_m2']-1), 1))
        # log-linear trend of coverage-adjusted intensity (all 7 years) to avoid endpoint selection
        xs = [int(r['year']) for r in rows]; ys = [math.log(dec[r['year']]['coverage_adj_t_per_m2']) for r in rows]
        mx, my = sum(xs)/len(xs), sum(ys)/len(ys)
        b = sum((x-mx)*(y-my) for x, y in zip(xs, ys))/sum((x-mx)**2 for x in xs)
        o['trend_coverage_adj_pct_per_year'] = round(100*(math.exp(b)-1), 1)
        o['trend_implied_change_6y_pct'] = round(100*(math.exp(6*b)-1), 1)
        resid = [y-(my+b*(x-mx)) for x, y in zip(xs, ys)]
        o['trend_resid_sd_log'] = round(sd(resid), 3)
        o['corr_zebcount_vs_cov_adj_intensity'] = corr([f(r['zeb_indicator']) for r in rows], [dec[r['year']]['coverage_adj_t_per_m2'] for r in rows])
        o['ratio_cat11_to_opco2'] = {r['year']: round(f(r['cat11_t'])/f(r['opco2_delivered_t']), 3) for r in rows}
    out[c] = o
json.dump(out, open('output_summary.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
