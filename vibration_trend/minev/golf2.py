"""greedy golf: python3 golf.py base.py ref out.py [subs.py]
tries identifier renames + textual substitutions (subs.py defines SUBS=[(old,new),...]); accepts if size drops
and small-set equivalence (dif==0, pub unchanged) holds."""
import sys, re, io, tokenize, keyword, builtins, time
sys.path.insert(0, "../compact/golf"); sys.path.insert(0, "../compact")
from auto import size, evaluate, refout
base, refn, out = sys.argv[1:4]
SUBS = []
if len(sys.argv) > 4: exec(open(sys.argv[4]).read())
src = open(base).read()
ref = None if refn == 'none' else refout(refn, 'small')
cur = size(src); r0 = evaluate(src, ref); print('start', cur, r0['pub'], r0['dif'], r0['acc'], flush=True)
PROT = set(dir(builtins)) | set(keyword.kwlist) | {'json', 'os', 'glob', 'log', 'insort', 'getenv', 'listdir', 'environ', 'path', 'load', 'dump', 'values', 'exp', 'sqrt', 'e', 'pi', 'inf', 'nan', 'bisect', 'math', 'label', 'onset_time'}
def names(s):
    ns = set()
    for tk in tokenize.generate_tokens(io.StringIO(s).readline):
        if tk.type == tokenize.NAME and tk.string not in PROT: ns.add(tk.string)
    return ns
def rename(s, a, b):
    outt = []
    toks = list(tokenize.generate_tokens(io.StringIO(s).readline))
    # replace NAME tokens by position (attribute names excluded)
    lines = s.split('\n'); res = []
    rep = {}
    prev = None
    for tk in toks:
        if tk.type == tokenize.NAME and tk.string == a and not (prev and prev.string == '.'):
            rep.setdefault(tk.start[0], []).append(tk.start[1])
        prev = tk
    for i, ln in enumerate(lines, 1):
        for c in sorted(rep.get(i, []), reverse=True): ln = ln[:c] + b + ln[c + len(a):]
        res.append(ln)
    return '\n'.join(res)
def ok(s):
    r = evaluate(s, ref)
    return (r['dif'] == 0 if ref is not None else r['acc'] >= r0['acc'] - 0.3) and r['pub'] >= r0['pub'], r
POOL = list('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ') + ['_']
improved = True
while improved:
    improved = False
    cands = []
    for a, b in SUBS:
        if a in src:
            s2 = src.replace(a, b, 1) if not a.startswith('ALL:') else None
            for s2 in ([src.replace(a, b, 1), src.replace(a, b)] if src.count(a) > 1 else [src.replace(a, b)]):
                z = size(s2)
                if z < cur - 0.001: cands.append((z, 'sub %r->%r' % (a, b), s2))
    used = names(src)
    for a in used:
        for b in POOL:
            if b in used or b == a or b in PROT: continue
            s2 = rename(src, a, b); z = size(s2)
            if z < cur - 0.001: cands.append((z, 'ren %s->%s' % (a, b), s2))
    # swap two names
    ul = sorted(used)
    for i in range(len(ul)):
        for j in range(i + 1, len(ul)):
            s2 = rename(rename(rename(src, ul[i], '@@'), ul[j], ul[i]), '@@', ul[j]) if False else None
    cands.sort(key=lambda c: c[0])
    for z, what, s2 in cands[:60]:
        try: compile(s2, 'x', 'exec')
        except SyntaxError: continue
        g, r = ok(s2)
        if g:
            print('%.3f -> %.3f  %s  pub %d dif %s acc %.2f' % (cur, z, what, r['pub'], r['dif'], r['acc']), flush=True)
            open('/tmp/g/hist_' + out.split('/')[-1] + '.log', 'a').write('%s\t%s\t%.3f\t%.3f\t%d\t%.2f\n' % (out, what, cur, z, r['pub'], r['acc']))
            cur = z; src = s2; improved = True; open(out, 'w').write(src); break
print('final', cur)
open(out, 'w').write(src)
