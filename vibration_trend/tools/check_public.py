"""Run a classify(T,V) implementation on the 8 public examples with the official pass rule."""
import json, sys, importlib.util, glob, os
def load(path):
    spec = importlib.util.spec_from_file_location('m', path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
def passes(T, exp, got):
    if got[0] != exp['label']: return False
    if exp['onset_time'] is None: return got[1] is None
    if got[1] is None or not (T[0] <= got[1] <= T[-1]): return False
    w = exp['onset_time']; lo, hi = T[0], T[-1]
    for x in T:
        if x == w: lo = hi = w; break
        if x < w: lo = x
        else: hi = x; break
    return lo - 4 - 1e-9 <= got[1] <= hi + 4 + 1e-9
if __name__ == '__main__':
    m = load(sys.argv[1]); here = os.path.dirname(os.path.abspath(__file__)); ok = 0
    for f in sorted(glob.glob(os.path.join(here, '..', 'public', '*.in'))):
        d = json.load(open(f)); exp = json.load(open(f[:-2] + 'out'))
        got = m.classify(d['timestamps'], d['values']); p = passes(d['timestamps'], exp, got); ok += p
        print(os.path.basename(f), 'PASS' if p else 'FAIL', got, exp)
    print(f'{ok}/8')
