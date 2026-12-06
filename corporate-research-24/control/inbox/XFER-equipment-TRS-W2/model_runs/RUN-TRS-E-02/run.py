#!/usr/bin/env python3
"""RUN-TRS-E-02: MISI profit (Itochu equity share) vs steel price indices.
Tests H-MISI-E-02 (pre-registered predictions: same-sign co-movement, lag 0-1 year).
No network access. Inputs are snapshots in this directory.
Usage: python3 run.py  (writes output.json and output.md next to this file)
"""
import csv, json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))


def fy_avg(rows, key_fn, val_fn):
    """Fiscal year (Apr-Mar) averages; FY t = Apr t .. Mar t+1. Only complete FYs (12 months)."""
    acc = {}
    for r in rows:
        y, m = key_fn(r)
        fy = y if m >= 4 else y - 1
        acc.setdefault(fy, []).append(val_fn(r))
    return {fy: sum(v) / len(v) for fy, v in acc.items() if len(v) == 12}


def pearson(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    sxx = sum((a - mx) ** 2 for a in x)
    syy = sum((b - my) ** 2 for b in y)
    return sxy / math.sqrt(sxx * syy)


def ranks(v):
    o = sorted(range(len(v)), key=lambda i: v[i])
    r = [0] * len(v)
    for k, i in enumerate(o):
        r[i] = k + 1
    return r


def spearman(x, y):
    return pearson(ranks(x), ranks(y))


def main():
    boj = list(csv.DictReader(open(os.path.join(HERE, 'input_boj_cgpi_steel_monthly.csv'))))
    fred = list(csv.DictReader(open(os.path.join(HERE, 'input_fred_wpu1017_monthly.csv'))))
    prof = list(csv.DictReader(open(os.path.join(HERE, 'input_misi_profit.csv'))))
    jp = fy_avg(boj, lambda r: (int(r['yyyymm'][:4]), int(r['yyyymm'][4:])), lambda r: float(r['boj_cgpi_steel_2020eq100']))
    us = fy_avg(fred, lambda r: (int(r['date'][:4]), int(r['date'][5:7])), lambda r: float(r['wpu1017_1982eq100']))
    fx_rows = list(csv.DictReader(open(os.path.join(HERE, 'input_fred_exjpus_monthly.csv'))))
    fx = fy_avg(fx_rows, lambda r: (int(r['date'][:4]), int(r['date'][5:7])), lambda r: float(r['usdjpy_monthly_avg']))
    p = {int(r['fiscal_year']): float(r['itochu_equity_share_100m_jpy']) for r in prof}
    years = sorted(p)
    out = {'years': years, 'profit_100m_jpy': [p[y] for y in years],
           'jp_steel_cgpi_fy': {y: round(jp[y], 2) for y in years if y in jp},
           'us_steel_ppi_fy': {y: round(us[y], 2) for y in years if y in us}, 'tests': {}}
    usjpy = {y: us[y] * fx[y] / 100 for y in us if y in fx}  # US steel price in yen terms (confounder check)
    out['usdjpy_fy'] = {y: round(fx[y], 2) for y in years if y in fx}
    for name, idx in (('JP_BOJ_CGPI_steel', jp), ('US_PPI_WPU1017', us), ('USDJPY_only', fx), ('US_PPI_in_JPY', usjpy)):
        for lag in (0, 1):
            ys = [y for y in years if (y - lag) in idx]
            x = [idx[y - lag] for y in ys]
            yv = [p[y] for y in ys]
            # sign agreement between consecutive observations
            agree, total = 0, 0
            for a, b in zip(range(len(ys) - 1), range(1, len(ys))):
                dp = yv[b] - yv[a]
                dx = x[b] - x[a]
                total += 1
                agree += (dp > 0) == (dx > 0)
            # log-level elasticity (OLS slope of ln profit on ln index)
            lx = [math.log(v) for v in x]
            ly = [math.log(v) for v in yv]
            mx, my = sum(lx) / len(lx), sum(ly) / len(ly)
            slope = sum((a - mx) * (b - my) for a, b in zip(lx, ly)) / sum((a - mx) ** 2 for a in lx)
            # leave-one-out: does correlation survive dropping the FY2023 peak?
            ys2 = [y for y in ys if y != 2023]
            r_wo = pearson([idx[y - lag] for y in ys2], [p[y] for y in ys2])
            out['tests'][f'{name}_lag{lag}'] = {
                'n': len(ys), 'pearson_r': round(pearson(x, yv), 3), 'spearman_rho': round(spearman(x, yv), 3),
                'sign_agreement': f'{agree}/{total}', 'loglog_elasticity': round(slope, 2),
                'pearson_r_without_FY2023': round(r_wo, 3)}
    # pre-registered decision rule (written before running):
    # supports if for at least one index, lag0 or lag1: pearson_r>=0.7 AND sign_agreement>=5/6
    # contradicts if for both indices and both lags |r|<0.5
    pre = {k: v for k, v in out['tests'].items() if k.startswith(('JP_', 'US_PPI_WPU'))}
    sup = any(t['pearson_r'] >= 0.7 and int(t['sign_agreement'].split('/')[0]) >= 5 for t in pre.values())
    con = all(abs(t['pearson_r']) < 0.5 for t in pre.values())
    out['decision'] = 'supports' if sup else ('contradicts' if con else 'mixed')
    json.dump(out, open(os.path.join(HERE, 'output.json'), 'w'), ensure_ascii=False, indent=1)
    with open(os.path.join(HERE, 'output.md'), 'w') as f:
        f.write('| test | n | r | rho | sign | elasticity | r w/o FY2023 |\n|---|---|---|---|---|---|---|\n')
        for k, t in out['tests'].items():
            f.write(f"| {k} | {t['n']} | {t['pearson_r']} | {t['spearman_rho']} | {t['sign_agreement']} | {t['loglog_elasticity']} | {t['pearson_r_without_FY2023']} |\n")
        f.write(f"\nUSDJPY FY: {out['usdjpy_fy']}\n(decision uses only the pre-registered JP/US steel indices; USDJPY rows are confounder diagnostics)\n")
        f.write(f"\nFY averages JP: {out['jp_steel_cgpi_fy']}\nFY averages US: {out['us_steel_ppi_fy']}\nprofit: {dict(zip(years, out['profit_100m_jpy']))}\ndecision: {out['decision']}\n")
    print(open(os.path.join(HERE, 'output.md')).read())


if __name__ == '__main__':
    main()
