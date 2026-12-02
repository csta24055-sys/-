"""Evaluate any module exposing classify(T, V) on generated cases (official pass rule).

usage: python3 gen/evaluate.py MODULE.py [--set dev|val] [--start S] [--count N] [--fn classify]
                                [--json OUT] [--fails OUT]
Seed sets (keep them split):  dev = 0..39999 (tuning)   val = 100000..159999 (check only)
                              audit = 900000.. reserved for an independent auditor - refused here.
"""
import sys, os, time, json, argparse, importlib.util, statistics, collections, math
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from generator import make_case  # noqa: E402

SETS = {'dev': (0, 40000), 'val': (100000, 160000)}
CHANGES = ('sustained_rise', 'step_stable', 'spike_recovery')
_mod = None
_fn = None


def load(path):
    spec = importlib.util.spec_from_file_location('cand_%d' % (abs(hash(path)) % 10 ** 8), path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def bracket(T, w):
    lo, hi = T[0], T[-1]
    for x in T:
        if x == w:
            return w, w
        if x < w:
            lo = x
        else:
            hi = x
            break
    return lo, hi


def score(T, label, onset, got):
    """official rule: valid answer, right label, onset within 4 d of the bracket"""
    gl, go = got
    if gl not in CHANGES + ('no_change', 'insufficient_data'):
        return False, None
    if gl in CHANGES:
        if not isinstance(go, (int, float)) or not math.isfinite(go) or not (T[0] <= go <= T[-1]):
            return False, None
    elif go is not None:
        return False, None
    if gl != label:
        return False, None
    if onset is None:
        return True, None
    lo, hi = bracket(T, onset)
    err = 0.0 if lo <= go <= hi else (lo - go if go < lo else go - hi)
    return err <= 4 + 1e-9, (go - onset)


def _init(path, fn, params=()):
    global _mod, _fn
    _mod = load(path)
    for kv in params:
        k, v = kv.split('=')
        setattr(_mod, k, type(getattr(_mod, k))(v))
    _fn = getattr(_mod, fn)


def _run(seed):
    c = make_case(seed)
    T, V = c['timestamps'], c['values']
    t = time.perf_counter()
    exc = None
    try:
        got = _fn(list(T), list(V))
        got = (got[0], got[1])
    except Exception as e:  # noqa
        exc = repr(e)[:120]
        got = ('?', None)
    dt = time.perf_counter() - t
    ok, err = score(T, c['label'], c['onset'], got)
    m = c['meta']
    return (seed, c['label'], m['sub'], m['diff'], ok, got[0], err, dt, len(T), exc)


def evaluate(path, seeds, fn='classify', procs=None, params=()):
    with Pool(procs or os.cpu_count(), initializer=_init, initargs=(path, fn, tuple(params))) as p:
        return list(p.imap_unordered(_run, seeds, chunksize=64))


def summarize(rows):
    tot = len(rows)
    out = {'count': tot, 'accuracy': sum(r[4] for r in rows) / tot}
    per = collections.defaultdict(list)
    sub = collections.defaultdict(list)
    dif = collections.defaultdict(list)
    conf = collections.Counter()
    for r in rows:
        per[r[1]].append(r[4])
        sub[r[1] + '/' + r[2]].append(r[4])
        dif[r[3]].append(r[4])
        conf[(r[1], r[5])] += 1
    out['per_label'] = {k: round(sum(v) / len(v), 4) for k, v in sorted(per.items())}
    out['per_sub'] = {k: [round(sum(v) / len(v), 4), len(v)] for k, v in sorted(sub.items())}
    out['per_diff'] = {k: round(sum(v) / len(v), 4) for k, v in sorted(dif.items())}
    out['confusion'] = {'%s->%s' % k: v for k, v in sorted(conf.items()) if k[0] != k[1]}
    errs = [r[6] for r in rows if r[6] is not None]
    if errs:
        a = sorted(abs(e) for e in errs)
        out['onset_err'] = {'n': len(a), 'median_abs': round(a[len(a) // 2], 3), 'p90_abs': round(a[int(0.9 * len(a))], 3),
                            'mean': round(statistics.fmean(errs), 3), 'out_of_bracket': sum(1 for r in rows if r[6] is not None and not r[4])}
    out['label_right_onset_wrong'] = sum(1 for r in rows if r[1] == r[5] and not r[4])
    out['exceptions'] = sum(1 for r in rows if r[9])
    ex = [r for r in rows if r[9]][:3]
    out['exception_examples'] = [(r[0], r[9]) for r in ex]
    dts = [r[7] for r in rows]
    out['runtime'] = {'max_s': round(max(dts), 4), 'mean_s': round(statistics.fmean(dts), 5),
                      'max_n': max(r[8] for r in rows)}
    big = [r[7] for r in rows if r[8] >= 10000]
    if big:
        out['runtime']['max_s_n>=10000'] = round(max(big), 4)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('module')
    ap.add_argument('--set', default='dev', choices=list(SETS))
    ap.add_argument('--start', type=int, default=0)
    ap.add_argument('--count', type=int, default=5000)
    ap.add_argument('--fn', default='classify')
    ap.add_argument('--json')
    ap.add_argument('--fails')
    ap.add_argument('--quiet', action='store_true')
    ap.add_argument('-p', action='append', default=[], help='NAME=VALUE parameter override')
    a = ap.parse_args()
    lo, hi = SETS[a.set]
    s0 = lo + a.start
    seeds = list(range(s0, min(hi, s0 + a.count)))
    assert seeds and seeds[-1] < 900000
    t = time.time()
    rows = evaluate(a.module, seeds, a.fn, params=a.p)
    res = summarize(rows)
    res['set'] = a.set
    res['seed_range'] = [seeds[0], seeds[-1]]
    res['wall_s'] = round(time.time() - t, 1)
    if a.fails:
        with open(a.fails, 'w') as f:
            for r in sorted(rows):
                if not r[4]:
                    f.write(json.dumps(r) + '\n')
    if a.json:
        with open(a.json, 'w') as f:
            json.dump(res, f, indent=1)
    if not a.quiet:
        print('acc %.4f n=%d  wall %ss' % (res['accuracy'], res['count'], res['wall_s']))
        print('per_label', res['per_label'])
        print('per_diff', res['per_diff'])
        print('per_sub', {k: v[0] for k, v in res['per_sub'].items()})
        print('confusion', dict(sorted(res['confusion'].items(), key=lambda kv: -kv[1])[:14]))
        print('onset', res.get('onset_err'), 'label_ok_onset_bad', res['label_right_onset_wrong'])
        print('exc', res['exceptions'], res['exception_examples'], 'runtime', res['runtime'])
    return res


if __name__ == '__main__':
    main()
