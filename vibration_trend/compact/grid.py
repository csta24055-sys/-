"""grid.py module.py set count 'P1=a,b' 'P2=c,d' ... : full-factorial parameter grid, prints sorted."""
import sys, itertools, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ev
mod, st, cnt = sys.argv[1], sys.argv[2], int(sys.argv[3])
axes = [(a.split('=')[0], a.split('=')[1].split(',')) for a in sys.argv[4:]]
res = []
for combo in itertools.product(*[v for _, v in axes]):
    ps = [(axes[i][0], combo[i]) for i in range(len(axes))]
    acc, pl, R = ev.run(mod, st, cnt, ps)
    res.append((acc, ps, pl))
    print('%.2f' % (100 * acc), ' '.join('%s=%s' % p for p in ps), pl, flush=True)
print('BEST')
for r in sorted(res, key=lambda r: -r[0])[:5]:
    print('%.2f' % (100 * r[0]), ' '.join('%s=%s' % p for p in r[1]), r[2])
