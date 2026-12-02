"""Structure-level joint search (size x accuracy) over a grammar of whole programs.

Stages (ordinary programs only):  1. public 8/8 (in-process, cheap)  2. official size  3. dev accuracy
Each config renders one text used both as main.py and (same body lines) as an in-process function.
Structural switches beyond minev/pareto.py:
  F    input handling: zip+filter+guard | zip+filter (no guard) | no filter at all
  U    unified span rule: one test `o[-1]-t<14` (t = onset if a departure was found, else first time)
       covers rule B and rule C; the output onset is derived from the label (change labels sort after 's')
  A    rule A (count < 15) kept or dropped
usage: python3 search.py N_RANDOM [seed] [SIZE_LIMIT] [OUT]   -> appends to OUT (default search.jsonl)
"""
import sys, os, json, random, collections
from multiprocessing import Pool
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, '..', 'minev')); sys.path.insert(0, os.path.join(H, '..', 'compact', 'golf')); sys.path.insert(0, os.path.join(H, '..', 'compact'))
import fam

READ = {'zg': "o,r=zip(*[s for s in zip(*%s)if s[1]>.2]or[[0,0]])", 'z': "o,r=zip(*[s for s in zip(*%s)if s[1]>.2])", 'n': "o,r=%s"}
SPACE = dict(
    bm=['sq'], b0=['max(r[:S])', 'r[0]', 'sorted(r[:S])[S//2]', 'max(r[:S])'],
    ud=['1.03 if r[i]>b else.99', '1.04 if r[i]>b else.99', '1.02 if r[i]>b else.99', '1.06 if r[i]>b else.98', '1.05 if r[i]>b else.99',
        '1.03 if r[i]>b else.98', '1.02 if r[i]>b else.995', '1.01 if r[i]>b else.995', '1.1 if r[i]>b else.97', '1.02 if r[i]>b else.98'],
    F=['zg', 'zg', 'z', 'n'], U=[0, 1, 1], A=[0, 1], s=[6, 8, 10, 12], st=[1],
    q=['3*i//4', 'i*4//5', 'i*7//10', 'i*2//3', 'i*5//6', 'i//2'], w=[2, 3, 4, 5, 6], c=['', '*1.05', '*1.1', '*1.12', '*1.15', '*1.2', '*1.3'],
    back=[0, 1, 1], T=['', '7', '10', '14'],
    E=['r[-1]', 'r[-1]', 'max(r[-3:])', 'min(r[-3:])', 'sorted(r[-3:])[1]'],
    sp=['{E}*4<max(r[i:])+3*b', '{E}*3<max(r[i:])+2*b', '{E}*2<max(r[i:])+b', '{E}<max(r[i:i+{K}])*.7', '{E}<max(r[i:i+{K}])*.8', '{E}<b*1.1', '{E}<b*1.05', '{E}<b{c}', '{E}<max(r[i:])/2'],
    K=['9', '9', '5', '7', '12', '15'], g=['', '*1.05', '*1.1', '*1.2', '*1.3'])


def parts(P):
    """(init, body lines, final line or '', onset expression)"""
    L = []
    U = P['U']
    ind = ' ' if U else '  '
    if not U:
        L += [" if o[-1]-o[0]>=14%s:" % ('<len(r)' if P['A'] else ''), "  l='no_change'"]
    bm = P.get('bm', 'sq')
    if bm == 'sq':
        rng = "range(%d,len(r)%s)" % (P['s'], ',len(r)//200+1' if P['st'] else '')
        L.append(ind + "for i in %s:" % rng)
        L.append(ind + " b=sorted(r[:i])[%s]" % P['q'])
    else:   # sequential quantile tracker (Robbins-Monro, multiplicative): O(n), no sort, no stride
        L.append(ind + "b=%s" % P['b0'].replace('S', str(P['s'])))
        L.append(ind + "for i in range(%d,len(r)):" % P['s'])
    L.append(ind + " if min(r[i:i+%d])>b%s:" % (P['w'], P['c']))
    if P['back']: L.append(ind + "  while r[i-1]>b:i-=1")
    L.append(ind + ("  l='step_stable';t=o[i]" if U else "  l='step_stable';j=o[i]"))
    kw = 'if'
    if not U and P['T']:
        L.append(ind + "  if o[-1]-o[i]<%s:l='insufficient_data';j=None" % P['T']); kw = 'elif'
    L.append(ind + "  %s %s:l='spike_recovery'" % (kw, P['sp'].format(E=P['E'], K=P['K'], c=P['c'])))
    L.append(ind + "  elif %s>max(r[i:i+%s])%s:l='sustained_rise'" % (P['E'], P['K'], P['g']))
    L.append(ind + "  break")
    if bm != 'sq': L.append(ind + " b*=%s" % P['ud'])
    if U:
        init = "l='no_change';t=o[0]"
        fin = " if o[-1]-t<14%s:l='insufficient_data'" % (' or len(r)<15' if P['A'] else '')
        ons = "(l>'s'or None)and t"
    else:
        init = "l='insufficient_data';j=None"; fin = ''; ons = 'j'
    return init, L, fin, ons


def src(P):
    init, L, fin, ons = parts(P)
    s = "import json,glob\nfor a in glob.glob('/input/*'):\n " + READ[P['F']] % "json.load(open(a)).values()" + ";" + init + "\n"
    s += '\n'.join(L) + '\n' + (fin + '\n' if fin else '')
    return s + " json.dump(dict(label=l,onset_time=%s),open('/output'+a[6:-2]+'out','w'))\n" % ons


def func(P):
    init, L, fin, ons = parts(P)
    s = "def f(T,V):\n " + READ[P['F']] % "(T,V)" + ";" + init + "\n" + '\n'.join(L) + '\n' + (fin + '\n' if fin else '') + " return l,%s\n" % ons
    g = {}; exec(s, g); return g['f']


def canon(P):
    Q = dict(P)
    if Q['U']: Q['T'] = ''
    if Q['bm'] == 'sq': Q['b0'] = Q['ud'] = ''
    else: Q['q'] = ''; Q['st'] = 0
    if '{K}' not in Q['sp'] and 0: pass
    if '{c}' not in Q['sp'] and 0: pass
    return json.dumps(Q, sort_keys=True)


def pub(P):
    try:
        f = func(P); return sum(fam.score(T, l, o, f(T, V))[0] for T, V, l, o in fam.PUB)
    except Exception:
        return -1


C = None


def acc(P):
    f = func(P); per = collections.defaultdict(list); err = 0
    for T, V, lab, on, sub in C:
        try: g = f(T, V)
        except Exception: g = ('?', None); err += 1
        per[lab].append(fam.score(T, lab, on, g)[0])
    return round(100 * sum(sum(v) for v in per.values()) / len(C), 2), {k[:4]: round(100 * sum(v) / len(v), 1) for k, v in per.items()}, err


if __name__ == '__main__':
    N = int(sys.argv[1]); rnd = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1); LIM = float(sys.argv[3]) if len(sys.argv) > 3 else 280
    seen = set(); Ps = []
    while len(Ps) < N:
        P = {k: rnd.choice(v) for k, v in SPACE.items()}; k = canon(P)
        if k not in seen: seen.add(k); Ps.append(json.loads(k))
    with Pool(4) as pool:
        pb = pool.map(pub, Ps, chunksize=50)
    ok = [P for P, p in zip(Ps, pb) if p == 8]
    print('configs', N, 'public 8/8:', len(ok), flush=True)
    import auto
    sized = sorted(((auto.size(src(P)), P) for P in ok), key=lambda x: x[0])
    print('smallest 8/8 sizes:', [round(s, 1) for s, _ in sized[:10]], flush=True)
    todo = [(s, P) for s, P in sized if s < LIM]
    print('under limit', LIM, ':', len(todo), flush=True)
    C = fam.cases('dev', int(os.environ.get('N', 2000)))
    with Pool(4) as pool, open(os.path.join(H, sys.argv[4] if len(sys.argv) > 4 else 'search.jsonl'), 'a') as out:
        for (s, P), (a, per, err) in zip(todo, pool.imap(acc, [P for _, P in todo], chunksize=2)):
            out.write(json.dumps(dict(size=s, acc=a, err=err, per=per, P=P)) + '\n'); out.flush()
    print('done', flush=True)
