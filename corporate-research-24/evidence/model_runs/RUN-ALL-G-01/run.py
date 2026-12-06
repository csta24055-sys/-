"""RUN-ALL-G-01: 24社×変数マトリクス（歴史的全期間と最新年度）とクラスタ要約。
入力: input/metrics_snapshot.csv（evidence/metrics.jsonl の総合層から変数の同義語で抽出）, input/companies.csv
手順: python3 run.py > output.txt  （出力: matrix_latest.csv, matrix_history.csv, cluster_summary.csv）
規則: 半期・予想・目標値は除外。FY2026以降（未確定期）は除外。連結変数は scope に「連結」、本体変数は提出会社/単体。
同一(会社,変数)で複数系列があれば年数が最多の系列を採用（同数なら最新年度が新しい系列）。金額は百万円に換算。"""
import csv, math, re, statistics, collections
from pathlib import Path
D = Path(__file__).parent
rows = list(csv.DictReader(open(D/'input/metrics_snapshot.csv', encoding='utf-8')))
comp = {r['company_id']: r for r in csv.DictReader(open(D/'input/companies.csv', encoding='utf-8'))}
HALF = re.compile(r'中間|上期|上半期|4-9|4〜9|4～9|半期|第2四半期|第１四半期|第2四|H1|interim|6か月|2Q|予想|計画|目標|見通し')
def fy(p):
    for pat, adj in ((r'FY\s?(\d{4})', 0), (r'(\d{4})年度', 0), (r'(\d{4})年3月期', -1)):
        m = re.search(pat, p)
        if m: return int(m.group(1)) + adj
    m = re.search(r'(\d{4})[-/年](\d{1,2})', p)
    if m: return int(m.group(1)) - (1 if int(m.group(2)) < 4 else 0)
    m = re.match(r'^(\d{4})年?$', p.strip())
    return int(m.group(1)) if m else None
def num(v):
    try: return float(str(v).replace(',', '').replace('%', '').replace('△', '-').replace('▲', '-'))
    except ValueError: return None
MONEY = {'百万円': 1, '億円': 100, '千円': 0.001, '円': 1e-6, '十億円': 1000}
CONS = {'equity_ratio', 'emp_cons', 'revenue', 'profit', 'op_profit', 'net_income', 'roe', 'total_assets', 'opcf', 'invcf'}
PARENT = {'emp_parent', 'avg_salary', 'avg_age', 'avg_tenure', 'female_mgr', 'male_leave'}
series = collections.defaultdict(lambda: collections.defaultdict(dict))
for r in rows:
    if r['var'] in ('mdd', 'px_cagr'):
        series[(r['company_id'], r['var'])][('px', '', '')].setdefault(0, (float(r['value']), r['id'] + '|' + r['period']))
        continue
    if HALF.search(r['period'] or '') or HALF.search(r['metric']): continue
    y = fy(r['period'] or '')
    if y is None or y >= 2026: continue
    v = num(r['value'])
    if v is None: continue
    sc = r['scope'] or ''
    if r['var'] in CONS and r['var'] not in ('roe',) and sc and '連結' not in sc and r['var'] != 'equity_ratio': continue
    if r['var'] == 'equity_ratio' and '単体' in sc: continue
    if r['var'] in PARENT and r['var'] != 'female_mgr' and '連結' in sc: continue
    if r['var'] == 'emp_cons' and r['metric'] == 'employees' and '連結' not in sc: continue
    unit = r['unit']
    if unit in MONEY and r['var'] not in ('avg_salary',):
        v = v * MONEY[unit]; unit = '百万円'
    if r['var'] == 'avg_salary':
        v = v * {'千円': 1, '円': 0.001, '万円': 10}.get(unit, 1); unit = '千円'
    key = (r['metric'], re.sub(r'[（）()\s]', '', sc)[:6], unit)
    series[(r['company_id'], r['var'])][key].setdefault(y, (v, r['id']))
best, latest_obs = {}, {}
for k, groups in series.items():
    # 履歴：年数が最多の系列（同数なら最新年度が新しい系列）
    g = max(groups.items(), key=lambda kv: (len(kv[1]), max(kv[1])))
    best[k] = dict(sorted(g[1].items()))
    # 最新：全系列のうち最新年度の観測（同年なら年数の多い系列）
    gl = max(groups.items(), key=lambda kv: (max(kv[1]), len(kv[1])))
    y = max(gl[1]); latest_obs[k] = (y, gl[1][y][0], gl[1][y][1])
def last(c, v):
    s = best.get((c, v)); 
    if not s: return None
    y = max(s); return (y, s[y][0], s[y][1])
VARS = ['margin_direct', 'equity_ratio', 'roe', 'revenue', 'profit', 'op_profit', 'net_income', 'total_assets', 'emp_cons', 'emp_parent', 'avg_salary', 'avg_age', 'avg_tenure', 'female_mgr', 'male_leave', 'rd', 'opcf', 'invcf', 'mdd', 'px_cagr']
lat, hist = [], []
for c in comp:
    L = {'company_id': c, 'cluster': comp[c]['cluster']}
    H = {'company_id': c, 'cluster': comp[c]['cluster']}
    for v in VARS:
        s = best.get((c, v))
        if not s: continue
        y, val, rid = latest_obs[(c, v)]; L[v] = round(val, 3); L[v+'_fy'] = y; L[v+'_id'] = rid
        ys = sorted(s); H[v+'_n'] = len(ys); H[v+'_span'] = f'{ys[0]}-{ys[-1]}'
        vals = [s[t][0] for t in ys]
        H[v+'_min'] = round(min(vals), 3); H[v+'_max'] = round(max(vals), 3)
        H[v+'_first_id'] = s[ys[0]][1]
    # derived
    rv, pr, op, ec, ep = (best.get((c, x)) for x in ('revenue', 'profit', 'op_profit', 'emp_cons', 'emp_parent'))
    num_s = pr or op
    md = best.get((c, 'margin_direct'))
    if md:
        y = max(md); L['margin'] = round(md[y][0], 2); L['margin_fy'] = y; L['margin_basis'] = 'ordinary(direct)'; L['margin_id'] = md[y][1]
        H['margin_n'] = len(md); H['margin_min'] = round(min(x[0] for x in md.values()), 2); H['margin_max'] = round(max(x[0] for x in md.values()), 2); H['margin_span'] = f'{min(md)}-{max(md)}'
    elif rv and num_s:
        common = sorted(set(rv) & set(num_s))
        if common:
            m = {y: 100 * num_s[y][0] / rv[y][0] for y in common if rv[y][0]}
            y = max(m); L['margin'] = round(m[y], 2); L['margin_fy'] = y; L['margin_basis'] = 'ordinary' if pr else 'operating'
            H['margin_n'] = len(m); H['margin_min'] = round(min(m.values()), 2); H['margin_max'] = round(max(m.values()), 2)
            H['margin_span'] = f'{min(m)}-{max(m)}'
    if rv and len(rv) >= 2:
        y0, y1 = min(rv), max(rv)
        if y1 - y0 >= 5 and rv[y0][0] > 0:
            H['revenue_cagr'] = round((rv[y1][0] / rv[y0][0]) ** (1 / (y1 - y0)) - 1, 4)
    if rv and ec:
        common = sorted(set(rv) & set(ec))
        if common:
            y = max(common); L['rev_per_emp'] = round(rv[y][0] / ec[y][0], 1); L['rev_per_emp_fy'] = y
    if ep and ec:
        common = sorted(set(ep) & set(ec))
        if common:
            y = max(common); L['parent_share'] = round(ep[y][0] / ec[y][0], 3); L['parent_share_fy'] = y
            if len(common) >= 2 and common[-1] - common[0] >= 5:
                a, b = common[0], common[-1]
                dc = math.log(ec[b][0] / ec[a][0]); dp = math.log(ep[b][0] / ep[a][0])
                if abs(dc) > 0.02: H['elasticity_long'] = round(dp / dc, 2); H['elasticity_window'] = f'{a}-{b}'
    er = best.get((c, 'equity_ratio'))
    if er and len(er) >= 4:
        ys = sorted(er); worst = (0, None, None, None)
        for i, y in enumerate(ys):
            peak = max(er[t][0] for t in ys[:i+1])
            dd = er[y][0] - peak
            if dd < worst[0]:
                pk_y = max(t for t in ys[:i+1] if er[t][0] == peak)
                worst = (dd, pk_y, y, peak)
        if worst[1] is not None:
            dd, pk_y, tr_y, peak = worst
            rec = next((t for t in ys if t > tr_y and er[t][0] >= peak - 1e-9), None)
            H['er_max_drop_pt'] = round(dd, 2); H['er_peak_fy'] = pk_y; H['er_trough_fy'] = tr_y
            H['er_recovery_fy'] = rec; H['er_recovery_years_from_trough'] = (rec - tr_y) if rec else None
            H['er_years_observed'] = f'{ys[0]}-{ys[-1]} (n={len(ys)})'
    lat.append(L); hist.append(H)
def dump(name, recs):
    keys = []
    for r in recs:
        for k in r:
            if k not in keys: keys.append(k)
    with open(D/name, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(recs)
dump('matrix_latest.csv', lat); dump('matrix_history.csv', hist)
# coverage matrix
print('# 変数の被覆（24社中、最新値のある社数）')
for v in VARS + ['margin', 'rev_per_emp', 'parent_share']:
    n = sum(1 for L in lat if v in L); print(f'{v}\t{n}')
print('\n# 履歴の被覆（5年以上の系列を持つ社数）')
for v in VARS:
    n = sum(1 for H in hist if H.get(v+'_n', 0) >= 5); print(f'{v}\t{n}')
# cluster summary
cl = collections.defaultdict(list)
for L in lat: cl[L['cluster']].append(L)
summ = []
print('\n# クラスタ別中央値（最新年度、値のある社のみ。n=社数）')
for k in ['PWR', 'TRG', 'TRS', 'RED', 'GCN', 'HVC', 'EIC']:
    rec = {'cluster': k, 'companies': ';'.join(L['company_id'] for L in cl[k])}
    for v in ['equity_ratio', 'roe', 'margin', 'rev_per_emp', 'parent_share', 'avg_salary', 'avg_age', 'avg_tenure', 'female_mgr']:
        xs = [L[v] for L in cl[k] if v in L]
        rec[v] = round(statistics.median(xs), 2) if xs else ''; rec[v+'_n'] = len(xs)
    summ.append(rec)
    print(k, {v: (rec[v], rec[v+'_n']) for v in ['equity_ratio', 'roe', 'margin', 'rev_per_emp', 'parent_share', 'avg_salary', 'avg_age', 'avg_tenure', 'female_mgr']})
dump('cluster_summary.csv', summ)
hl = {H['company_id']: H for H in hist}
print('\n# 会社別：自己資本比率の最大低下と回復（台帳の観測年のみ）')
for c in comp:
    H = hl[c]
    if 'er_max_drop_pt' in H:
        print(c, H['er_years_observed'], 'drop', H['er_max_drop_pt'], 'peak', H['er_peak_fy'], 'trough', H['er_trough_fy'], 'recovered', H['er_recovery_fy'], 'yrs', H['er_recovery_years_from_trough'])
print('\n# 会社別：長期弾性（本体/連結人員の対数差比）と本体人員比率（最新）')
for L in lat:
    H = hl[L['company_id']]
    print(L['company_id'], 'parent_share', L.get('parent_share'), L.get('parent_share_fy'), 'elasticity', H.get('elasticity_long'), H.get('elasticity_window'), 'revCAGR', H.get('revenue_cagr'))
print('\n# 会社別：最新年度の主要値')
for L in lat:
    print(L['company_id'], L['cluster'], {v: (L.get(v), L.get(v+'_fy')) for v in ['equity_ratio', 'roe', 'margin', 'rev_per_emp', 'avg_salary', 'avg_age', 'female_mgr', 'mdd', 'px_cagr']})
