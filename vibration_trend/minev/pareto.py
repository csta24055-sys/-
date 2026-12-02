"""Joint accuracy/size search (Phase 05/06).  Each config renders ONE body text used both as main.py
(official size, file I/O) and as an in-process function (accuracy on dev cases) -> exact equivalence.
usage: python3 pareto.py N_CONFIGS [seed]   (appends to pareto.jsonl)"""
import sys, os, json, random, subprocess, collections
from multiprocessing import Pool
import fam

HEAD = "import json,glob\nfor a in glob.glob('/input/*'):\n o,r=zip(*[s for s in zip(*json.load(open(a)).values())if s[1]>.2]or[[0,0]]);l='insufficient_data';j=None\n"
TAIL = " json.dump(dict(label=l,onset_time=j),open('/output'+a[6:-2]+'out','w'))\n"
FHEAD = "def f(T,V):\n o,r=zip(*[s for s in zip(T,V)if s[1]>.2]or[[0,0]]);l='insufficient_data';j=None\n"
FTAIL = " return l,j\n"

SPACE = dict(s=[6, 8, 10, 12], q=['3*i//4', 'i*4//5', 'i*7//10', 'i*5//6', 'i*2//3'], w=[3, 4, 5], c=['1.08', '1.1', '1.12', '1.15'],
             back=[1, 1, 0], C=['', '7', '10', '12', '10', '10'], E=['r[-1]', 'r[-1]', 'sorted(r[-3:])[1]'],
             sp=['{E}*4<max(r[i:])+3*b', '{E}*3<max(r[i:])+2*b', '{E}*5<max(r[i:])+4*b', '{E}<max(r[i:i+9])*.7', '{E}<b*1.1', '{E}<b*1.05'],
             K=['9', '9', '5', '12', '15', '(len(r)-i)//3+1'], g=['', '*1.05', '*1.1', '*1.1', '*1.2'])


def body(P):
    E = P['E']
    L = [" if o[-1]-o[0]>=14<len(r):", "  l='no_change'",
         "  for i in range(%d,len(r),len(r)//200+1):" % P['s'],
         "   b=sorted(r[:i])[%s]" % P['q'],
         "   if min(r[i:i+%d])>b*%s:" % (P['w'], P['c'])]
    if P['back']: L.append("    while r[i-1]>b:i-=1")
    L.append("    l='step_stable';j=o[i]")
    kw = 'if'
    if P['C']:
        L.append("    if o[-1]-o[i]<%s:l='insufficient_data';j=None" % P['C']); kw = 'elif'
    L.append("    %s %s:l='spike_recovery'" % (kw, P['sp'].format(E=E)))
    L.append("    elif %s>max(r[i:i+%s])%s:l='sustained_rise'" % (E, P['K'], P['g']))
    L.append("    break")
    return '\n'.join(L) + '\n'


def src(P): return HEAD + body(P) + TAIL


C = None


def job(P):
    g = {}
    exec(FHEAD + body(P) + FTAIL, g)
    f = g['f']; per = collections.defaultdict(list)
    try:
        pub = sum(fam.score(T, l, o, f(T, V))[0] for T, V, l, o in fam.PUB)
        for T, V, lab, on, sub in C: per[lab].append(fam.score(T, lab, on, f(T, V))[0])
    except Exception as e:
        return None
    return sum(sum(v) for v in per.values()) / len(C), pub, P, {k[:4]: round(100 * sum(v) / len(v), 1) for k, v in per.items()}


if __name__ == '__main__':
    N = int(sys.argv[1]); rnd = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    C = fam.cases('dev', int(os.environ.get('N', 2000)))
    sys.path.insert(0, '../compact/golf'); sys.path.insert(0, '../compact')
    import auto
    Ps = [{k: rnd.choice(v) for k, v in SPACE.items()} for _ in range(N)]
    with Pool(4) as pool, open('pareto.jsonl', 'a') as out:
        for r in pool.imap_unordered(job, Ps, chunksize=2):
            if r is None: continue
            a, pub, P, pl = r
            out.write(json.dumps(dict(acc=round(100 * a, 2), pub=pub, size=auto.size(src(P)), P=P, per=pl)) + '\n'); out.flush()
