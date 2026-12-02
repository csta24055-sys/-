"""e2e.py <entry_dir> <set> <count> [module.py]: write cases to /input, run main.py once (all files),
score outputs with the official rule; optionally count disagreements with module.classify.
Also runs the 8 public examples through the official checker semantics."""
import sys, os, json, shutil, subprocess, collections, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ev
from evaluate import score
d, st, cnt = sys.argv[1], sys.argv[2], int(sys.argv[3])
C = ev.cases(st, cnt)
def run(items):
    shutil.rmtree('/input', True); shutil.rmtree('/output', True); os.makedirs('/input'); os.makedirs('/output')
    for i, (T, V) in enumerate(items):
        with open('/input/c%d.in' % i, 'w') as f:
            f.write(json.dumps({'timestamps': T, 'values': V}) + '\n')
    subprocess.run(['python3', '-P', '-s', os.path.join(d, 'main.py')], check=True)
    out = []
    for i in range(len(items)):
        try:
            g = json.load(open('/output/c%d.out' % i)); out.append((g['label'], g['onset_time']))
        except Exception as e:
            out.append(('?', None))
    return out
# public
pub = sorted(glob.glob(os.path.join(ev.H, '..', 'public', '*.in')))
items = [tuple(json.load(open(p)).values()) for p in pub]
out = run(items); ok = 0
for p, (T, V), g in zip(pub, items, out):
    e = json.load(open(p[:-2] + 'out'))
    ok += score(T, e['label'], e['onset_time'], g)[0]
print('public %d/8' % ok)
out = run([(c[0], c[1]) for c in C])
per = collections.defaultdict(list)
for c, g in zip(C, out):
    per[c[2]].append(score(c[0], c[2], c[3], g)[0])
tot = sum(sum(v) for v in per.values()) / len(C)
print('%s %d main.py acc %.2f' % (st, cnt, 100 * tot), {k[:4]: round(100 * sum(v) / len(v), 2) for k, v in sorted(per.items())})
if len(sys.argv) > 4:
    m = ev.load(sys.argv[4]); dif = 0
    for c, g in zip(C, out):
        r = m.classify(list(c[0]), list(c[1]))
        dif += r[0] != g[0] or (r[1] is None) != (g[1] is None) or (r[1] is not None and abs(r[1] - g[1]) > 1e-6)
    print('disagreements with module:', dif)
