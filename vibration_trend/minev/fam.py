"""Minimal-evidence classifier family ("sustained window") and a mechanical search over it.

Evidence used (all dimensionless, relative to a baseline level b taken from the first m active readings):
  1. departure  : first index i whose next w readings all exceed c*b          (relative change + persistence)
  2. tail span  : t_end - t_i  < TC  -> rule C                                 (time after the departure)
  3. return     : end level F < s*b  -> spike_recovery                        (recovery to baseline)
  4. growth     : F > max(y[i:i+K])  -> sustained_rise, else step_stable       (post-change stability)
usage: python3 fam.py search [N_CONFIGS] | python3 fam.py eval key=val ...
"""
import sys, os, json, glob, pickle, random, itertools, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gen'))
from evaluate import score

BASE = dict(fl=.2, m=6, j=3, s=6, w=3, c=1.2, sp=1.2, K=9, g=1.0, Fm='last', on='t', TC=7, D=0, bstat='idx', q=.2, bt=0, spr='abs', sr=.5, a=.05)


def classify(T, V, P):
    A = [(a, b) for a, b in zip(T, V) if b > P['fl']]
    if len(A) < 15 or A[-1][0] - A[0][0] < 14:
        return 'insufficient_data', None
    t, y = zip(*A)
    n = len(y)
    m = P['m']
    if P['bstat'] == 'idx': b = sorted(y[:m])[P['j']]
    elif P['bstat'] == 'mean': b = sum(y[:m]) / m
    else: b = sorted(y)[int(n * P['q'])]
    w, c = P['w'], P['c'] * b
    pre = P['bstat'] == 'pre'
    if pre: from bisect import insort; p = sorted(y[:P['s']])
    for i in range(P['s'], n - w + 1):
        if pre:
            if i > P['s']: insort(p, y[i - 1])
            b = p[int(i * P['q'])]; c = P['c'] * b
        elif P['bstat'] in ('ema', 'env'):
            if i == P['s']: b = sum(y[:i]) / i if P['bstat'] == 'ema' else max(y[:i])
            else: b = b + (y[i - 1] - b) * P['a'] if P['bstat'] == 'ema' else max(y[i - 1], b * (1 - P['a']))
            c = P['c'] * b
        if P['D'] and t[i - 1] - t[0] < P['D']:
            continue
        if min(y[i:i + w]) > c:
            F = y[-1] if P['Fm'] == 'last' else sorted(y[-3:])[1]
            if t[-1] - t[i] < P['TC']:
                return 'insufficient_data', None
            k = i
            if P['bt']:
                while k > 1 and y[k - 1] > P['bt'] * b: k -= 1
            o = t[k] if P['on'] == 't' else (t[k - 1] + t[k]) / 2
            if (F < P['sp'] * b) if P['spr'] == 'abs' else (F - b < P['sr'] * (max(y[i:]) - b)):
                return 'spike_recovery', o
            K = P['K'] if P['K'] > 0 else max(1, (n - i) // -P['K'])
            if F > P['g'] * max(y[i:i + K]):
                return 'sustained_rise', o
            return 'step_stable', o
    return 'no_change', None


H = os.path.dirname(os.path.abspath(__file__))
PUB = []
for p in sorted(glob.glob(os.path.join(H, '..', 'public', '*.in'))):
    d = json.load(open(p)); e = json.load(open(p[:-2] + 'out'))
    PUB.append((d['timestamps'], d['values'], e['label'], e['onset_time']))
C = None


def cases(st, N):
    return pickle.load(open('/tmp/vtcache/%s_20000.pkl' % st, 'rb'))[:N]


def ev(P, CS):
    per = collections.defaultdict(list)
    for T, V, lab, on, *_ in CS:
        try:
            g = classify(T, V, P)
        except Exception:
            g = ('?', None)
        per[lab].append(score(T, lab, on, g)[0])
    acc = sum(sum(v) for v in per.values()) / len(CS)
    return acc, {k[:4]: round(100 * sum(v) / len(v), 1) for k, v in sorted(per.items())}


def job(P):
    pub = sum(score(T, l, o, classify(T, V, P))[0] for T, V, l, o in PUB)
    a, pl = ev(P, C)
    return a, pub, P, pl


SPACE = dict(m=[3, 4, 5, 6, 8, 10], j=[0, 1, 2, 3, 4, 5], s=[3, 4, 5, 6, 8], w=[2, 3, 4, 5, 6], c=[1.1, 1.15, 1.2, 1.25, 1.3, 1.4, 1.5],
             sp=[1.0, 1.1, 1.15, 1.2, 1.3, 1.4, 1.5], K=[3, 5, 7, 9, 12, 15, 20, -2, -3, -4], g=[1.0], Fm=['last', 'med3'],
             on=['t', 'mid'], TC=[5, 7, 10], D=[0, 10], bstat=['idx', 'mean', 'glob', 'pre', 'ema', 'env'], a=[.01, .02, .05, .1, .2, .3],
             q=[.05, .1, .15, .2, .3, .4, .5, .6, .7, .75, .8, .85, .9], bt=[0, 1.0, 1.05, 1.1, 1.15], spr=['abs', 'rel'], sr=[.3, .4, .5, .6, .7])

def climb(P, rounds=4):
    from multiprocessing import Pool
    obj = lambda r: r[0] + float(os.environ.get('PW', .01)) * r[1]
    with Pool(4) as pool:
        best = job(P); print('start', round(100 * best[0], 2), best[1], best[3], flush=True)
        for _ in range(rounds):
            cand = []
            for k, vs in SPACE.items():
                for v in vs:
                    if v != best[2][k]:
                        Q = dict(best[2]); Q[k] = v; cand.append(Q)
            R = pool.map(job, cand, chunksize=2)
            r = max(R, key=obj)
            if obj(r) <= obj(best): break
            best = r
            print(round(100 * best[0], 2), best[1], best[3], {k: best[2][k] for k in SPACE}, flush=True)
    return best


if __name__ == '__main__':
    from multiprocessing import Pool
    a = sys.argv[1:]
    if a[0] == 'eval':
        P = dict(BASE); import ast; P.update({k: v if isinstance(BASE[k], str) else ast.literal_eval(v) for k, v in (x.split('=') for x in a[1:])})
        C = cases(os.environ.get('SET', 'val'), int(os.environ.get('N', 20000)))
        print(job(P))
    elif a[0] == 'climb':
        C = cases('dev', int(os.environ.get('N', 4000)))
        P = dict(BASE); P.update(json.loads(a[1]) if len(a) > 1 else {})
        fx = json.loads(os.environ.get('FIX', '{}'))
        for k, v in fx.items(): P[k] = v; SPACE[k] = [v]
        b = climb(P, int(os.environ.get('R', 6)))
        open(os.environ.get('OUT', 'climb.jsonl'), 'a').write(json.dumps([b[0], b[1], b[2], b[3], fx]) + '\n')
    else:
        N = int(a[1]) if len(a) > 1 else 400
        C = cases('dev', int(os.environ.get('N', 4000)))
        rnd = random.Random(int(os.environ.get('SEED', 1)))
        Ps = []
        for _ in range(N):
            P = dict(BASE); P.update({k: rnd.choice(v) for k, v in SPACE.items()})
            if P['j'] >= P['m']: P['j'] = P['m'] // 2
            if P['s'] < P['m'] // 2: P['s'] = P['m']
            Ps.append(P)
        with Pool(4) as pool:
            R = pool.map(job, Ps, chunksize=4)
        R.sort(key=lambda r: (-r[1] >= -7, r[0]), reverse=True)
        out = os.environ.get('OUT', 'search.jsonl')
        with open(out, 'a') as f:
            for r in R: f.write(json.dumps([r[0], r[1], r[2], r[3]]) + '\n')
        for r in sorted(R, key=lambda r: -r[0])[:8]: print(round(100 * r[0], 2), r[1], r[3], {k: r[2][k] for k in SPACE})
        print('-- best with pub 8/8')
        for r in sorted([r for r in R if r[1] == 8], key=lambda r: -r[0])[:8]: print(round(100 * r[0], 2), r[1], r[3], {k: r[2][k] for k in SPACE})
