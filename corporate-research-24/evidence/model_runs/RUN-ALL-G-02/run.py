"""RUN-ALL-G-02: 財務×人材×組織×事業の連関（会社横断の順位相関）と、経営者の出自×資本配分の層別置換検定。
入力: input/matrix_latest.csv, input/matrix_history.csv（RUN-ALL-G-01の出力の写し）, input/leader_origin_coding.csv（本タスクの符号化、根拠の主張ID付き）
方法: Spearman順位相関（欠測は対ごとに除外）、置換p値（10,000回、seed=7）。クラスタ構成の影響は、クラスタ中央値を引いた残差の順位相関で確認。
出自の検定: L1=事業ライン内部昇進、L2=全社横断機能経由、L3=外部（取引先・他社）出身。L1とL2+L3の差をクラスタ内置換（ラベルをクラスタ内で入れ替え）で検定。
手順: python3 run.py > output.txt"""
import csv, random, statistics, collections, itertools
from pathlib import Path
D = Path(__file__).parent / 'input'
L = {r['company_id']: r for r in csv.DictReader(open(D/'matrix_latest.csv', encoding='utf-8'))}
Hh = {r['company_id']: r for r in csv.DictReader(open(D/'matrix_history.csv', encoding='utf-8'))}
LO = {r['company_id']: r for r in csv.DictReader(open(D/'leader_origin_coding.csv', encoding='utf-8'))}
def f(x):
    try: return float(x)
    except (TypeError, ValueError): return None
VARS = {'finance': ['equity_ratio', 'roe', 'margin'], 'hr': ['avg_salary', 'avg_age', 'avg_tenure', 'female_mgr'],
        'org': ['parent_share'], 'business': ['rev_per_emp'], 'market': ['px_cagr', 'mdd']}
X = {c: {v: f(L[c].get(v)) for g in VARS.values() for v in g} for c in L}
for c in X: X[c]['revenue_cagr'] = f(Hh[c].get('revenue_cagr'))
cl = {c: L[c]['cluster'] for c in L}
allv = [v for g in VARS.values() for v in g] + ['revenue_cagr']
def rank(xs):
    o = sorted(range(len(xs)), key=lambda i: xs[i]); r = [0.0] * len(xs); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and xs[o[j+1]] == xs[o[i]]: j += 1
        for k in range(i, j+1): r[o[k]] = (i + j) / 2 + 1
        i = j + 1
    return r
def pearson(a, b):
    ma, mb = statistics.mean(a), statistics.mean(b)
    sa = sum((x-ma)**2 for x in a) ** .5; sb = sum((y-mb)**2 for y in b) ** .5
    return None if sa == 0 or sb == 0 else sum((x-ma)*(y-mb) for x, y in zip(a, b)) / (sa*sb)
def spear(a, b): return pearson(rank(a), rank(b))
rng = random.Random(7)
def perm_p(a, b, n=10000):
    r0 = spear(a, b)
    if r0 is None: return None, None
    ra, rb = rank(a), rank(b); cnt = 0
    for _ in range(n):
        rb2 = rb[:]; rng.shuffle(rb2)
        if abs(pearson(ra, rb2)) >= abs(r0) - 1e-12: cnt += 1
    return r0, (cnt + 1) / (n + 1)
def resid(v):
    med = {}
    for k in set(cl.values()):
        xs = [X[c][v] for c in X if cl[c] == k and X[c][v] is not None]
        med[k] = statistics.median(xs) if xs else None
    return {c: (X[c][v] - med[cl[c]]) if X[c][v] is not None and med[cl[c]] is not None else None for c in X}
print('# 1. 連関行列（Spearman、会社横断。|ρ|≥0.5かつp<0.05のみ表示。n=両変数が揃う社数）')
rows = []
for a, b in itertools.combinations(allv, 2):
    cs = [c for c in X if X[c][a] is not None and X[c][b] is not None]
    if len(cs) < 8: continue
    r, p = perm_p([X[c][a] for c in cs], [X[c][b] for c in cs])
    ra, rb = resid(a), resid(b)
    cs2 = [c for c in cs if ra[c] is not None and rb[c] is not None]
    rr, pr = perm_p([ra[c] for c in cs2], [rb[c] for c in cs2]) if len(cs2) >= 8 else (None, None)
    rows.append((a, b, len(cs), r, p, rr, pr))
for a, b, n, r, p, rr, pr in sorted(rows, key=lambda x: -abs(x[3] or 0)):
    if r is not None and abs(r) >= 0.5 and p < 0.05:
        print(f'{a} × {b}: n={n} ρ={r:+.2f} p={p:.4f} | クラスタ中央値を除いた残差 ρ={rr if rr is None else round(rr,2)} p={pr if pr is None else round(pr,4)}')
with open(Path(__file__).parent/'linkage_matrix.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['var_a', 'var_b', 'n', 'rho', 'p_perm', 'rho_within_cluster', 'p_within_cluster'])
    for r in rows: w.writerow([x if not isinstance(x, float) else round(x, 4) for x in r])
print('\n# 2. 業種構成で説明される連関（全体で|ρ|≥0.5・p<0.05だが、残差で|ρ|<0.3）')
for a, b, n, r, p, rr, pr in rows:
    if r is not None and abs(r) >= 0.5 and p < 0.05 and (rr is None or abs(rr) < 0.3): print(f'{a} × {b}: 全体ρ={r:+.2f} → 残差ρ={rr if rr is None else round(rr,2)}')
print('\n# 3. 会社内で残る連関（残差で|ρ|≥0.4・p<0.10）')
for a, b, n, r, p, rr, pr in rows:
    if rr is not None and abs(rr) >= 0.4 and pr < 0.10: print(f'{a} × {b}: 残差ρ={rr:+.2f} p={pr:.4f}（全体ρ={r:+.2f}）')
print('\n# 4. 経営者の出自 × 資本配分・構造（クラスタ内置換、10,000回）')
coded = [c for c in X if LO.get(c, {}).get('leader_class') in ('L1', 'L2', 'L3')]
print('符号化', len(coded), '社:', dict(collections.Counter(LO[c]['leader_class'] for c in coded)), '未確認:', [c for c in X if c not in coded])
def strat_test(v):
    cs = [c for c in coded if X[c][v] is not None]
    g = {c: LO[c]['leader_class'] == 'L1' for c in cs}
    def diff(lbl):
        a = [X[c][v] for c in cs if lbl[c]]; b = [X[c][v] for c in cs if not lbl[c]]
        return None if not a or not b else statistics.median(a) - statistics.median(b)
    d0 = diff(g)
    if d0 is None: return None
    rv = resid(v); cs_r = [c for c in cs if rv[c] is not None]
    def rdiff(lbl):
        a = [rv[c] for c in cs_r if lbl[c]]; b = [rv[c] for c in cs_r if not lbl[c]]
        return None if not a or not b else statistics.median(a) - statistics.median(b)
    r0 = rdiff(g); cnt = 0; N = 10000
    by = collections.defaultdict(list)
    for c in cs_r: by[cl[c]].append(c)
    for _ in range(N):
        lbl = {}
        for k, members in by.items():
            vals = [g[c] for c in members]; rng.shuffle(vals); lbl.update(dict(zip(members, vals)))
        d = rdiff(lbl)
        if d is not None and r0 is not None and abs(d) >= abs(r0) - 1e-12: cnt += 1
    return len(cs), d0, r0, (cnt + 1) / (N + 1)
for v in ['equity_ratio', 'roe', 'parent_share', 'px_cagr', 'revenue_cagr', 'margin']:
    res = strat_test(v)
    if res: print(f'{v}: n={res[0]} 中央値差(L1−他)={res[1]:+.3f} クラスタ残差の差={res[2]:+.3f} p(クラスタ内置換)={res[3]:.3f}')
print('\n# 5. 取引・親会社関係の強い相手方からの経営層（counterparty_top）とクラスタ')
for k in sorted(set(cl.values())):
    print(k, [(c, LO.get(c, {}).get('counterparty_top')) for c in X if cl[c] == k])
