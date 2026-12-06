"""Usage proxy from workflow subagent transcripts (coordinator-only).

The weekly usage percentage is not observable from this environment, so this tool records
observable token components per workflow run, de-duplicated by API message id:
  input, output, cache_creation (cw), cache_read (cr)
and two derived figures:
  notice_equiv = input + output + cw   (matches the workflow notice `subagent_tokens`;
                                         checked: probe 82,487 notice vs 83,903 here)
  cost_weighted = input + 1.25*cw + 0.1*cr + 5*output  (relative token-price ratios; model price
                                         differences are NOT applied - report per model instead)
Usage: python3 tools/usage_proxy.py <workflows_dir> [--labels control/workflow_labels.json]
Writes control/usage_proxy.csv (overwrites) and prints totals.
"""
import collections, csv, glob, json, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    wdir = sys.argv[1]
    labels = {}
    lp = ROOT / 'control/workflow_labels.json'
    if lp.exists():
        labels = json.loads(lp.read_text(encoding='utf-8'))
    rows = []
    for wf in sorted(glob.glob(os.path.join(wdir, 'wf_*'))):
        name = os.path.basename(wf)
        c = collections.Counter()
        models = collections.Counter()
        agents = 0
        for f in glob.glob(os.path.join(wf, 'agent-*.jsonl')):
            agents += 1
            seen = set()
            for line in open(f, encoding='utf-8'):
                try:
                    d = json.loads(line)
                except Exception:
                    continue
                m = d.get('message') if isinstance(d, dict) else None
                if not isinstance(m, dict) or not m.get('usage') or m.get('id') in seen:
                    continue
                seen.add(m.get('id'))
                u = m['usage']
                models[m.get('model', '?')] += 1
                c['input'] += u.get('input_tokens', 0) or 0
                c['output'] += u.get('output_tokens', 0) or 0
                c['cw'] += u.get('cache_creation_input_tokens', 0) or 0
                c['cr'] += u.get('cache_read_input_tokens', 0) or 0
        lab = labels.get(name, {})
        rows.append({'run_id': name, 'wave': lab.get('wave', ''), 'label': lab.get('label', ''), 'agents': agents,
                     'models': ';'.join(sorted(models)), 'input': c['input'], 'output': c['output'], 'cache_write': c['cw'],
                     'cache_read': c['cr'], 'notice_equiv': c['input'] + c['output'] + c['cw'],
                     'cost_weighted': round(c['input'] + 1.25 * c['cw'] + 0.1 * c['cr'] + 5 * c['output'])})
    out = ROOT / 'control/usage_proxy.csv'
    with open(out, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ['run_id'])
        w.writeheader()
        w.writerows(rows)
    by = collections.defaultdict(collections.Counter)
    for r in rows:
        for k in ('agents', 'notice_equiv', 'cache_read', 'cost_weighted'):
            by[r['wave'] or '?'][k] += r[k]
    for wave, v in sorted(by.items()):
        print(wave, dict(v))
    print('TOTAL', {k: sum(v[k] for v in by.values()) for k in ('agents', 'notice_equiv', 'cache_read', 'cost_weighted')})


if __name__ == '__main__':
    main()
