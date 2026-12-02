"""Golf harness.  python3 auto.py <main.py> [ref=R|S|M|none] [full|small]
size (official model, LICENSE w/o newline) + public x/8 (real file path) + equivalence vs reference + val acc.
Shards live in 6-char dirs (/tmp/a..) so '/input' -> '/tmp/a' keeps slicing like f[6:-2] valid."""
import sys, os, json, glob, shutil, subprocess, collections, pickle
H = os.path.dirname(os.path.abspath(__file__)); C = os.path.dirname(H)
sys.path.insert(0, C); sys.path.insert(0, os.path.join(C, '..', 'gen'))
import ev
from evaluate import score
LIC = 'SPDX-License-Identifier: MIT'
SETS = {'full': ('abcd', 20000), 'small': ('stuv', 2000)}
PUB = sorted(glob.glob(os.path.join(C, '..', 'public', '*.in')))
_ms = None
def size(src, lic=LIC, extra=()):
    global _ms
    if _ms is None:
        _ms = subprocess.Popen(['node', os.path.join(H, 'msz.mjs')], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    fs = [{'path': 'main.py', 'text': src}, {'path': 'LICENSE', 'text': lic}] + [{'path': p, 'text': t} for p, t in extra]
    _ms.stdin.write(json.dumps(fs) + '\n'); _ms.stdin.flush()
    return float(_ms.stdout.readline())
def cases(which):
    return ev.cases('val', 20000)[:SETS[which][1]]
def prep(which):
    L, N = SETS[which]; mark = '/tmp/golfmark_%s' % L[0]
    if os.path.exists(mark): return
    CS = cases(which)
    for j, l in enumerate(L):
        shutil.rmtree('/tmp/' + l, True); os.makedirs('/tmp/' + l)
    for i, c in enumerate(CS):
        with open('/tmp/%s/c%d.in' % (L[i % 4], i), 'w') as f: f.write(json.dumps({'timestamps': c[0], 'values': c[1]}) + '\n')
    for p in PUB: shutil.copy(p, '/tmp/%s/%s' % (L[0], os.path.basename(p)))
    open(mark, 'w').close(); os.remove(mark); open(mark + 'x', 'w').close()
def run(src, which='small', env_mode=False):
    """returns dict stem -> (label, onset) or '?'"""
    L, N = SETS[which]
    if not os.path.exists('/tmp/golfmark_%sx' % L[0]): prep(which)
    ps = []
    for l in L:
        o = '/tmp/o' + l; shutil.rmtree(o, True); os.makedirs(o)
        s = src if env_mode else src.replace('/input', '/tmp/' + l).replace('/output', o)
        fn = '/tmp/cand_%s.py' % l; open(fn, 'w').write(s)
        e = dict(os.environ)
        if env_mode: e['MAKEFUN_INPUT_DIR'] = '/tmp/' + l; e['MAKEFUN_OUTPUT_DIR'] = o
        ps.append(subprocess.Popen(['python3', '-P', '-s', fn], env=e, stderr=subprocess.PIPE, cwd='/tmp'))
    err = b''
    for p in ps: err += p.communicate()[1]
    R = {}
    for l in L:
        for f in os.listdir('/tmp/o' + l):
            try:
                g = json.load(open('/tmp/o%s/%s' % (l, f))); assert list(g) == ['label', 'onset_time']; R[f[:-4]] = (g['label'], g['onset_time'])
            except Exception: R[f[:-4]] = ('?', None)
    return R, err.decode()[-500:]
def evaluate(src, ref=None, which='small', env_mode=False):
    R, err = run(src, which, env_mode); CS = cases(which)
    pub = 0
    for p in PUB:
        d = json.load(open(p)); e = json.load(open(p[:-2] + 'out'))
        pub += score(d['timestamps'], e['label'], e['onset_time'], R.get(os.path.basename(p)[:-3], ('?', None)))[0]
    per = collections.defaultdict(list); dif = 0
    for i, c in enumerate(CS):
        g = R.get('c%d' % i, ('?', None)); per[c[2]].append(score(c[0], c[2], c[3], g)[0])
        if ref is not None:
            r = ref.get('c%d' % i)
            dif += r[0] != g[0] or (r[1] is None) != (g[1] is None) or (r[1] is not None and abs(r[1] - g[1]) > 1e-9)
    if ref is not None:
        for p in PUB:
            k = os.path.basename(p)[:-3]; r, g = ref[k], R.get(k, ('?', None))
            dif += r[0] != g[0] or (r[1] is None) != (g[1] is None) or (r[1] is not None and abs(r[1] - g[1]) > 1e-9)
    acc = 100 * sum(sum(v) for v in per.values()) / len(CS)
    pl = {k[:4]: round(100 * sum(v) / len(v), 2) for k, v in sorted(per.items())}
    return dict(size=size(src), pub=pub, acc=round(acc, 2), per=pl, dif=dif if ref is not None else None, err=err)
def refout(name, which):
    p = os.path.join('/tmp', 'golfref_%s_%s.pkl' % (name, which))
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    R, err = run(open(os.path.join(C, name, 'main.py')).read(), which)
    pickle.dump(R, open(p, 'wb')); return R
if __name__ == '__main__':
    a = sys.argv[1:]; src = open(a[0]).read(); ref = a[1] if len(a) > 1 else 'none'; w = a[2] if len(a) > 2 else 'small'
    r = evaluate(src, None if ref == 'none' else refout(ref, w), w, env_mode='env' in a)
    print(r)
