"""pub.py module.py [K=V ...] -> public x/8 with parameter overrides"""
import sys, json, glob, os, importlib.util
H = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('m', sys.argv[1]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for kv in sys.argv[2:]:
    k, v = kv.split('='); setattr(m, k, eval(v))
src = open(os.path.join(H, '..', 'tools', 'check_public.py')).read().split('if __name__')[0]
exec(src)
ok = 0; bad = []
for f in sorted(glob.glob(os.path.join(H, '..', 'public', '*.in'))):
    d = json.load(open(f)); e = json.load(open(f[:-2] + 'out')); g = m.classify(d['timestamps'], d['values'])
    p = passes(d['timestamps'], e, g); ok += p
    if not p: bad.append(os.path.basename(f))
print('public %d/8' % ok, ' '.join(bad))
