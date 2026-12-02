"""rt.py <entry_dir> ...: worst-case wall time of `python3 -P -s main.py` on single n~30000 cases
(adversarial synthetic: noisy no_change, step, rise, spike, all-elevated-at-end; plus generator large-n cases)."""
import sys, os, json, random, math, shutil, subprocess, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gen'))
from generator import make_case
def synth(kind, n=30000, sig=0.12, seed=1):
    r = random.Random(seed); T = sorted(r.uniform(0, 3650) for _ in range(n)); T = [round(x, 6) for x in T]
    out = []
    for i, t in enumerate(T):
        g = {'noise': 0, 'step': (t > 1800) * 0.3, 'rise': max(0, t - 1800) / 1850, 'spike': 0.5 * (1800 < t < 1830),
             'endtail': (i > n - 4) * 0.5, 'saw': 0.3 * ((i // 7) % 2), 'floor': 0}[kind]
        v = math.exp(math.log(3) + g + sig * r.gauss(0, 1) * (1 if r.random() > .1 else 4))
        if kind == 'floor' and (i // 50) % 2: v = 0.05
        out.append(min(v, 1e6))
    return T, out
cases = [synth(k) for k in ('noise', 'step', 'rise', 'spike', 'endtail', 'saw', 'floor')] + [synth('noise', sig=0.01)]
big = []
s = 100000
while len(big) < 6 and s < 160000:
    c = make_case(s); s += 1
    if len(c['timestamps']) > 25000: big.append((c['timestamps'], c['values']))
cases += big
for d in sys.argv[1:]:
    worst = 0
    for T, V in cases:
        shutil.rmtree('/input', True); shutil.rmtree('/output', True); os.makedirs('/input'); os.makedirs('/output')
        json.dump({'timestamps': T, 'values': V}, open('/input/x.in', 'w'))
        t0 = time.perf_counter(); subprocess.run(['python3', '-P', '-s', os.path.join(d, 'main.py')], check=True)
        worst = max(worst, time.perf_counter() - t0)
        json.load(open('/output/x.out'))
    print(d, 'worst %.2fs over %d cases (n>=25000)' % (worst, len(cases)))
