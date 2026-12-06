"""RUN-GCN-E-02: R&D sensitivity to profit downturns, Takenaka (unlisted) vs listed GCN peers.
Input: input_rd_fin.csv (values transcribed from EDINET 有報 PDFs; see rd_source_note). No network."""
import csv, json, math, collections
rows = [r for r in csv.DictReader(open('input_rd_fin.csv', encoding='utf-8'))]
by = collections.defaultdict(dict)
for r in rows:
    by[r['company']][int(r['fy'])] = dict(rd=float(r['rd_mjpy']), s=float(r['sales_mjpy']),
                                         o=float(r['ordinary_mjpy']) if r['ordinary_mjpy'] else None)
res = {}
for c, d in by.items():
    ys = sorted(d)
    inten = {y: round(100*d[y]['rd']/d[y]['s'], 3) for y in ys}
    # year-on-year pairs only where consecutive years exist
    pairs = [(y, d[y-1], d[y]) for y in ys if y-1 in d]
    g = {y: math.log(b['rd']/a['rd']) for y, a, b in pairs}
    # downturn years: ordinary profit fell >=20% vs previous year (or turned negative)
    down = [y for y, a, b in pairs if a['o'] and b['o'] is not None and (b['o'] < 0.8*a['o'])]
    # R&D growth in downturn year t and t+1 (response)
    resp = {y: [round(g[t], 4) for t in (y, y+1) if t in g] for y in down}
    nondown = [round(g[y], 4) for y in g if y not in down and (y-1) not in down]
    # Pearson corr of R&D growth(t) with ordinary-profit log change(t-1), where both positive
    xs, zs = [], []
    for y in g:
        if y-1 in d and y-2 in d and d[y-1]['o'] and d[y-2]['o'] and d[y-1]['o'] > 0 and d[y-2]['o'] > 0:
            xs.append(math.log(d[y-1]['o']/d[y-2]['o'])); zs.append(g[y])
    def corr(a, b):
        if len(a) < 3: return None
        ma, mb = sum(a)/len(a), sum(b)/len(b)
        va = sum((x-ma)**2 for x in a); vb = sum((x-mb)**2 for x in b)
        return round(sum((x-ma)*(y-mb) for x, y in zip(a, b))/math.sqrt(va*vb), 3) if va and vb else None
    cagr = lambda y0, y1: round(100*((d[y1]['rd']/d[y0]['rd'])**(1/(y1-y0))-1), 2) if y0 in d and y1 in d else None
    res[c] = dict(years=[ys[0], ys[-1]], rd_to_sales_pct=inten, downturn_years=down, rd_growth_in_downturn_t_t1=resp,
                  rd_growth_nondownturn_mean=round(sum(nondown)/len(nondown), 4) if nondown else None,
                  corr_rdgrowth_vs_lag_profitgrowth=corr(xs, zs), n_corr=len(xs),
                  rd_cagr_2019_2024_pct=cagr(2019, 2024), rd_cagr_2014_2019_pct=cagr(2014, 2019))
json.dump(res, open('output_summary.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for c, v in res.items():
    print(c, 'CAGR14-19', v['rd_cagr_2014_2019_pct'], 'CAGR19-24', v['rd_cagr_2019_2024_pct'], 'down', v['rd_growth_in_downturn_t_t1'],
          'nondown_mean', v['rd_growth_nondownturn_mean'], 'corr', v['corr_rdgrowth_vs_lag_profitgrowth'], 'n', v['n_corr'])
    print('   intensity', {k: v['rd_to_sales_pct'][k] for k in list(v['rd_to_sales_pct'])[-6:]})
