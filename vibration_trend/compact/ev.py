"""Fast evaluator: caches generated cases (pickle in $VTCACHE or /tmp) and scores classify(T,V).
usage: python3 ev.py module.py [dev|val] [count] [NAME=VAL ...]"""
import sys, os, pickle, collections, time, importlib.util
from multiprocessing import Pool
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, '..', 'gen'))
from evaluate import score  # noqa
CD = os.environ.get('VTCACHE', '/tmp/vtcache')
SETS = {'dev': 0, 'val': 100000}

def _gen(s):
    from generator import make_case
    c = make_case(s)
    return (c['timestamps'], c['values'], c['label'], c['onset'], c['meta']['sub'])

def cases(st, count):
    os.makedirs(CD, exist_ok=True)
    p = os.path.join(CD, '%s_%d.pkl' % (st, count))
    if os.path.exists(p):
        return pickle.load(open(p, 'rb'))
    with Pool(4) as pool:
        C = pool.map(_gen, range(SETS[st], SETS[st] + count), chunksize=200)
    pickle.dump(C, open(p, 'wb'))
    return C

def load(path):
    spec = importlib.util.spec_from_file_location('cand', path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

_C = None; _f = None
def _init(path, params):
    global _f
    m = load(path)
    for k, v in params:
        setattr(m, k, __import__('ast').literal_eval(v))
    _f = m.classify

def _run(i):
    T, V, lab, on, sub = _C[i]
    t = time.perf_counter()
    try:
        g = _f(list(T), list(V)); g = (g[0], g[1])
    except Exception:
        g = ('?', None)
    dt = time.perf_counter() - t
    return lab, sub, score(T, lab, on, g)[0], g[0], dt, len(T)

def run(path, st='dev', count=20000, params=()):
    global _C
    _C = cases(st, count)
    with Pool(4, initializer=_init, initargs=(path, tuple(params))) as p:
        R = p.map(_run, range(len(_C)), chunksize=100)
    per = collections.defaultdict(list)
    for r in R: per[r[0]].append(r[2])
    acc = sum(r[2] for r in R) / len(R)
    pl = {k[:4]: round(100 * sum(v) / len(v), 2) for k, v in sorted(per.items())}
    return acc, pl, R

if __name__ == '__main__':
    a = sys.argv[1:]
    path = a[0]; st = a[1] if len(a) > 1 else 'dev'; n = int(a[2]) if len(a) > 2 else 20000
    params = [x.split('=') for x in a[3:]]
    acc, pl, R = run(path, st, n, params)
    mx = max(R, key=lambda r: r[4])
    print('%.2f' % (100 * acc), pl, 'max %.3fs n=%d' % (mx[4], mx[5]))
    if os.environ.get('SUB'):
        sub = collections.defaultdict(list)
        for r in R: sub[r[0][:4] + '/' + r[1]].append(r[2])
        print({k: round(100 * sum(v) / len(v), 1) for k, v in sorted(sub.items())})
    if os.environ.get('CONF'):
        print(collections.Counter((r[0][:4], r[3][:4]) for r in R if not r[2]).most_common(12))

def fails(R, lab):
    c = collections.Counter((r[1], r[3][:4]) for r in R if r[0].startswith(lab) and not r[2])
    return c.most_common(12)
