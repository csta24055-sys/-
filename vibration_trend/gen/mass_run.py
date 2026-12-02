"""Final mass run: vt_full on dev and the whole val set, baselines on part of val; writes results/*.json."""
import hashlib, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from evaluate import evaluate, summarize  # noqa: E402


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def run(path, lo, hi, fn='classify'):
    t = time.time()
    res = summarize(evaluate(path, list(range(lo, hi)), fn))
    res['seed_range'] = [lo, hi - 1]
    res['wall_s'] = round(time.time() - t, 1)
    return res


if __name__ == '__main__':
    os.makedirs(os.path.join(ROOT, 'results'), exist_ok=True)
    vt = os.path.join(ROOT, 'full', 'vt_full.py')
    hashes = {'vt_full.py': sha(vt), 'generator.py': sha(os.path.join(HERE, 'generator.py')),
              'evaluate.py': sha(os.path.join(HERE, 'evaluate.py')), 'baselines.py': sha(os.path.join(HERE, 'baselines.py'))}
    nb = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    out = {'sha256': hashes, 'note': 'val = 100000..159999 (60000 seeds: the whole val range); dev = 0..39999',
           'dev': run(vt, 0, 40000), 'val': run(vt, 100000, 160000)}
    json.dump(out, open(os.path.join(ROOT, 'results', 'mass_full.json'), 'w'), indent=1)
    print('vt_full dev %.4f val %.4f' % (out['dev']['accuracy'], out['val']['accuracy']))
    bl = os.path.join(HERE, 'baselines.py')
    b = {'sha256': hashes, 'vt_full_same_seeds': run(vt, 100000, 100000 + nb)}
    for fn in ('cusum', 'lsq', 'persist'):
        b[fn] = run(bl, 100000, 100000 + nb, fn)
    json.dump(b, open(os.path.join(ROOT, 'results', 'baselines.json'), 'w'), indent=1)
    for k in ('vt_full_same_seeds', 'cusum', 'lsq', 'persist'):
        r = b[k]
        print('%-20s %.4f %s onset_med %s max_s %s' % (k, r['accuracy'], r['per_label'], r.get('onset_err', {}).get('median_abs'), r['runtime']['max_s']))
