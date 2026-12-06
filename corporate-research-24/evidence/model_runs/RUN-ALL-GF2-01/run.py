"""RUN-ALL-GF2-01（RUN-ALL-GF-01の訂正版、AUD-ALL-GEN-R-02：4月時点の値を前年度に帰属）: 24社×変数の最新年度マトリクス（年度の下限つき）、クラスタ中央値、財務×人材×組織の連関（多重比較の補正・単社クラスタ除外の感度）、経営者の出自。
RUN-ALL-G-01／RUN-ALL-G-02 の訂正版（AUD-ALL-GEN-02・06・10・16）。
入力: input/metrics_snapshot.csv（extract.py で正本台帳から再生成）, input/companies.csv, input/leader_origin_coding.csv（本タスクの符号化、根拠ID付き）
変更点: (1) 同一(社,変数)の複数系列を年ごとに統合（年数最多の系列を優先し、欠ける年を他系列で補う）。派生値は統合系列の共通年で計算。
        (2) 最新年度の下限 FLOOR=FY2023。下限より古い値は「旧年度」として最新値・中央値・相関から除外し、表に年度を残す。
        (3) 相関は Spearman・置換p（10,000回、seed=7）。全対にBonferroniとBenjamini–Hochberg（FDR）を付す。クラスタ内残差は、(a)全社、(b)当該変数の値が2社以上あるクラスタの社のみ（単社クラスタの残差0を除外）の2通り。
手順: python3 extract.py [--extra ...] && python3 run.py > output.txt"""
import csv, math, re, statistics, collections, itertools, random
from pathlib import Path
D = Path(__file__).parent
FLOOR = 2023
rows = list(csv.DictReader(open(D/'input/metrics_snapshot.csv', encoding='utf-8')))
comp = {r['company_id']: r['cluster'] for r in csv.DictReader(open(D/'input/companies.csv', encoding='utf-8'))}
LO = {r['company_id']: r for r in csv.DictReader(open(D/'input/leader_origin_coding.csv', encoding='utf-8'))}
HALF = re.compile(r'中間|上期|上半期|4-9|4〜9|4～9|半期|第2四半期|第１四半期|第2四|H1|interim|6か月|2Q|予想|計画|目標|見通し')
def fy(p):
    # RUN-ALL-GF2-01（AUD-ALL-GEN-R-02）：年度末直後の4月1日・4月時点の値（例 '2026-04'、'2026-04-01時点'）は前年度末の状態として前年度に帰属させる。
    # 旧版は fy('2026-04')=2026 で、FY2026の中間・予想を除く y>=2026 の規則により三機の女性管理職比率（M-SANKI-G-077）を落としていた。
    m = re.match(r'^\s*(\d{4})[-/年]0?4(?:[-/月]0?1日?)?月?\s*(?:時点|現在)?\s*$', p or '')
    if m: return int(m.group(1)) - 1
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
CONS = {'emp_cons', 'revenue', 'profit', 'op_profit', 'net_income', 'total_assets', 'opcf', 'invcf'}
PARENT = {'emp_parent', 'avg_salary', 'avg_age', 'avg_tenure', 'male_leave'}
groups = collections.defaultdict(lambda: collections.defaultdict(dict)); px = {}
for r in rows:
    if r['var'] in ('mdd', 'px_cagr'):
        px[(r['company_id'], r['var'])] = (float(r['value']), r['id']); continue
    if HALF.search(r['period'] or '') or HALF.search(r['metric']): continue
    y = fy(r['period'] or '')
    if y is None or y >= 2026: continue
    v = num(r['value'])
    if v is None: continue
    sc = r['scope'] or ''
    if r['var'] in CONS and sc and '連結' not in sc: continue
    if r['var'] == 'equity_ratio' and ('単体' in sc or '提出会社' in sc): continue
    if r['var'] in PARENT and '連結' in sc: continue
    if r['var'] == 'emp_cons' and r['metric'] == 'employees' and '連結' not in sc: continue
    unit = r['unit']
    if r['var'] == 'avg_salary':
        v = v * {'千円': 1, '円': 0.001, '万円': 10}.get(unit, 1)
    elif unit in MONEY: v = v * MONEY[unit]
    key = (r['metric'], re.sub(r'[（）()\s]', '', sc)[:6], unit)
    groups[(r['company_id'], r['var'])][key].setdefault(y, (v, r['id']))
S = {}
for k, gs in groups.items():
    order = sorted(gs.values(), key=lambda g: (-len(g), -max(g)))
    merged = {}
    for g in order:
        for y, val in g.items(): merged.setdefault(y, val)
    S[k] = dict(sorted(merged.items()))
VARS = ['equity_ratio', 'roe', 'avg_salary', 'avg_age', 'avg_tenure', 'female_mgr', 'male_leave']
lat = []
for c, k in comp.items():
    L = {'company_id': c, 'cluster': k}
    def put(name, y, val, rid):
        L[name + '_fy'] = y; L[name + '_id'] = rid
        if y >= FLOOR: L[name] = round(val, 3)
        else: L[name + '_old'] = round(val, 3)
    for v in VARS:
        s = S.get((c, v))
        if s: y = max(s); put(v, y, s[y][0], s[y][1])
    rv, pr, op, ec, ep, md = (S.get((c, x)) for x in ('revenue', 'profit', 'op_profit', 'emp_cons', 'emp_parent', 'margin_direct'))
    if md: y = max(md); put('margin', y, md[y][0], md[y][1])
    elif rv and (pr or op):
        ns = pr or op; com = [y for y in rv if y in ns and rv[y][0]]
        if com: y = max(com); put('margin', y, 100 * ns[y][0] / rv[y][0], ns[y][1] + ';' + rv[y][1])
    if rv and ec:
        com = [y for y in rv if y in ec]
        if com: y = max(com); put('rev_per_emp', y, rv[y][0] / ec[y][0], rv[y][1] + ';' + ec[y][1])
    if ep and ec:
        com = [y for y in ep if y in ec]
        if com: y = max(com); put('parent_share', y, ep[y][0] / ec[y][0], ep[y][1] + ';' + ec[y][1])
    if rv:
        ys = sorted(rv); y0, y1 = ys[0], ys[-1]
        if y1 - y0 >= 5 and rv[y0][0] > 0: L['revenue_cagr'] = round((rv[y1][0] / rv[y0][0]) ** (1 / (y1 - y0)) - 1, 4); L['revenue_cagr_fy'] = f'{y0}-{y1}'
    for v in ('mdd', 'px_cagr'):
        if (c, v) in px: L[v] = px[(c, v)][0]; L[v + '_id'] = px[(c, v)][1]
    lat.append(L)
keys = []
for r in lat:
    for k in r:
        if k not in keys: keys.append(k)
with open(D/'matrix_latest.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(lat)
MV = ['equity_ratio', 'roe', 'margin', 'rev_per_emp', 'parent_share', 'avg_salary', 'female_mgr']
print(f'# 1. 最新年度マトリクス（下限FY{FLOOR}。旧年度値は「旧」として除外）')
for L in lat:
    cells = []
    for v in MV:
        if v in L: cells.append(f"{v}={L[v]:.3g}(FY{L[v+'_fy']})")
        elif v + '_old' in L: cells.append(f"{v}=旧{L[v+'_old']:.3g}(FY{L[v+'_fy']})")
        else: cells.append(f'{v}=台帳になし')
    print(L['company_id'], L['cluster'], ' | '.join(cells))
print('\n# 1b. 最新値の指標ID（下限以降）')
for L in lat:
    print(L['company_id'], {v: L[v + '_id'] for v in MV if v in L})
print('\n# 2. クラスタ中央値（下限以降の値のみ。括弧は社数。3社未満は被覆不足）')
summ = []
for k in ['PWR', 'TRG', 'TRS', 'RED', 'GCN', 'HVC', 'EIC']:
    rec = {'cluster': k}
    for v in MV + ['avg_age', 'avg_tenure']:
        xs = [L[v] for L in lat if L['cluster'] == k and v in L]
        rec[v] = round(statistics.median(xs), 3) if xs else ''; rec[v + '_n'] = len(xs)
    summ.append(rec)
    print(k, ' '.join(f"{v}={rec[v]}({rec[v+'_n']})" for v in MV))
with open(D/'cluster_summary.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(summ[0])); w.writeheader(); w.writerows(summ)
print('\n# 2b. 旧年度で除外した値（社・変数・年度）')
print([(L['company_id'], v, L[v + '_fy']) for L in lat for v in MV + ['avg_age', 'avg_tenure', 'male_leave'] if v + '_old' in L])
# ---- 連関 ----
X = {L['company_id']: L for L in lat}; cl = {c: X[c]['cluster'] for c in X}
AV = ['equity_ratio', 'roe', 'margin', 'avg_salary', 'avg_age', 'avg_tenure', 'female_mgr', 'parent_share', 'rev_per_emp', 'px_cagr', 'mdd', 'revenue_cagr']
def g(c, v): return X[c].get(v)
def rank(xs):
    o = sorted(range(len(xs)), key=lambda i: xs[i]); r = [0.0] * len(xs); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and xs[o[j+1]] == xs[o[i]]: j += 1
        for q in range(i, j+1): r[o[q]] = (i + j) / 2 + 1
        i = j + 1
    return r
def pearson(a, b):
    ma, mb = statistics.mean(a), statistics.mean(b)
    sa = sum((x-ma)**2 for x in a) ** .5; sb = sum((y-mb)**2 for y in b) ** .5
    return None if sa == 0 or sb == 0 else sum((x-ma)*(y-mb) for x, y in zip(a, b)) / (sa*sb)
rng = random.Random(7)
def perm(a, b, n=10000):
    ra, rb = rank(a), rank(b); r0 = pearson(ra, rb)
    if r0 is None: return None, None
    cnt = 0
    for _ in range(n):
        rb2 = rb[:]; rng.shuffle(rb2)
        if abs(pearson(ra, rb2)) >= abs(r0) - 1e-12: cnt += 1
    return r0, (cnt + 1) / (n + 1)
def resid(v, drop_single):
    by = collections.defaultdict(list)
    for c in X:
        if g(c, v) is not None: by[cl[c]].append(g(c, v))
    out = {}
    for c in X:
        xs = by.get(cl[c], [])
        if g(c, v) is None or not xs or (drop_single and len(xs) < 2): out[c] = None
        else: out[c] = g(c, v) - statistics.median(xs)
    return out
res = []
for a, b in itertools.combinations(AV, 2):
    cs = [c for c in X if g(c, a) is not None and g(c, b) is not None]
    if len(cs) < 8: continue
    r, p = perm([g(c, a) for c in cs], [g(c, b) for c in cs])
    row = {'var_a': a, 'var_b': b, 'n': len(cs), 'rho': r, 'p': p}
    for tag, ds in (('w', False), ('w2', True)):
        ra, rb = resid(a, ds), resid(b, ds)
        c2 = [c for c in cs if ra[c] is not None and rb[c] is not None]
        rr, pr = perm([ra[c] for c in c2], [rb[c] for c in c2]) if len(c2) >= 8 else (None, None)
        row.update({f'n_{tag}': len(c2), f'rho_{tag}': rr, f'p_{tag}': pr})
    res.append(row)
def bh(ps):
    idx = sorted([i for i, p in enumerate(ps) if p is not None], key=lambda i: ps[i]); m = len(idx); q = [None] * len(ps); prev = 1.0
    for rnk in range(m, 0, -1):
        i = idx[rnk - 1]; prev = min(prev, ps[i] * m / rnk); q[i] = prev
    return q, m
for tag in ('', '_w', '_w2'):
    ps = [r['p' + tag] for r in res]; q, m = bh(ps)
    for r, qq in zip(res, q):
        r['q' + tag] = qq; r['bonf' + tag] = None if r['p' + tag] is None else min(1.0, r['p' + tag] * m)
    print(f"\n# 3{tag or '_all'}. 検定した対の数 m={m}。Bonferroni閾値={0.05/m:.5f}")
fmt = lambda x: '—' if x is None else f'{x:+.2f}'
fp = lambda x: '—' if x is None else f'{x:.4f}'
with open(D/'linkage.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(res[0])); w.writeheader()
    w.writerows([{k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()} for r in res])
print('\n# 4. 主要な対（旧稿で言及した5対）と、p<0.05の対（全体または残差）')
key5 = {('roe', 'px_cagr'), ('female_mgr', 'parent_share'), ('equity_ratio', 'avg_tenure'), ('avg_salary', 'rev_per_emp'), ('margin', 'px_cagr')}
for r in res:
    hit = (r['var_a'], r['var_b']) in key5 or any((r.get('p' + t) or 1) < 0.05 for t in ('', '_w', '_w2'))
    if hit:
        print(f"{r['var_a']}×{r['var_b']}: 全体 n={r['n']} ρ={fmt(r['rho'])} p={fp(r['p'])} q={fp(r['q'])} | 残差(a) n={r['n_w']} ρ={fmt(r['rho_w'])} p={fp(r['p_w'])} q={fp(r['q_w'])} | 残差(b,単社クラスタ除外) n={r['n_w2']} ρ={fmt(r['rho_w2'])} p={fp(r['p_w2'])} q={fp(r['q_w2'])}" + (' *旧稿の対' if (r['var_a'], r['var_b']) in key5 else ''))
print('\n# 5. 補正後に残る対（FDR q<0.10 または Bonferroni<0.05）')
for r in res:
    for t, lab in (('', '全体'), ('_w', '残差a'), ('_w2', '残差b')):
        if r['q' + t] is not None and (r['q' + t] < 0.10 or r['bonf' + t] < 0.05):
            print(f"{r['var_a']}×{r['var_b']} [{lab}] ρ={fmt(r['rho'+t])} p={fp(r['p'+t])} q={fp(r['q'+t])} bonf={fp(r['bonf'+t])}")
print('\n# 6. 経営者の出自（社長に統一）× 財務変数（クラスタ内置換、10,000回）')
coded = [c for c in X if LO.get(c, {}).get('leader_class') in ('L1', 'L2', 'L3')]
print('符号化', len(coded), '社:', dict(collections.Counter(LO[c]['leader_class'] for c in coded)), '未確認:', [c for c in X if c not in coded])
for v in ['equity_ratio', 'roe', 'parent_share', 'px_cagr', 'revenue_cagr', 'margin']:
    cs = [c for c in coded if g(c, v) is not None]; rv = resid(v, False); cs = [c for c in cs if rv[c] is not None]
    lab0 = {c: LO[c]['leader_class'] == 'L1' for c in cs}
    def rd(lbl):
        a = [rv[c] for c in cs if lbl[c]]; b = [rv[c] for c in cs if not lbl[c]]
        return None if not a or not b else statistics.median(a) - statistics.median(b)
    r0 = rd(lab0)
    if r0 is None: continue
    by = collections.defaultdict(list)
    for c in cs: by[cl[c]].append(c)
    cnt = 0
    for _ in range(10000):
        lbl = {}
        for k, mem in by.items():
            vals = [lab0[c] for c in mem]; rng.shuffle(vals); lbl.update(dict(zip(mem, vals)))
        d = rd(lbl)
        if d is not None and abs(d) >= abs(r0) - 1e-12: cnt += 1
    print(f'{v}: n={len(cs)} クラスタ残差の中央値差(L1−他)={r0:+.3f} p={(cnt+1)/10001:.3f}')
print('\n# 7. 主要取引先・親会社の出身者が会長・社長にいる社（counterparty_top）')
for t in ('yes', 'unconfirmed', 'no'):
    print(t, [c for c in X if LO.get(c, {}).get('counterparty_top') == t])
