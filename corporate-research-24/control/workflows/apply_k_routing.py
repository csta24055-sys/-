"""Coordinator: apply W6V k_routing.json -> K statuses + routing table.
valid & routed to <CID>-<layer>-W7FIX or ALL-<layer>-W7: open -> returned (by W6V task, ref route).
invalid: stays open; recorded in control/k_routing_<layer>.json as rejected-by-validator (resolution by W7 integrator/fixer).
Writes control/k_routing_<layer>.json (append-merge by k_id) and prints per-company K lists for W7FIX args."""
import json, subprocess, sys, collections
from pathlib import Path
ROOT = Path('/home/user/-/corporate-research-24')
layer = sys.argv[1]
task = f'XFER-{layer}-W6V'
src = ROOT / f'control/inbox/{task}/k_routing.json'
routes = json.loads(src.read_text(encoding='utf-8'))
K = {json.loads(l)['id']: json.loads(l) for l in open(ROOT / 'shared/counterexamples.jsonl') if l.strip()}
out_p = ROOT / f'control/k_routing_{layer}.json'
table = {r['k_id']: r for r in (json.loads(out_p.read_text()) if out_p.exists() else [])}
per = collections.defaultdict(list)
for r in routes:
    k = r['k_id']
    if k not in K:
        print('UNKNOWN', k); continue
    table[k] = {**r, 'by': task}
    if r.get('valid') and K[k]['status'] == 'open':
        subprocess.run([sys.executable, str(ROOT / 'tools/update_status.py'), k, 'returned', '--by', task, '--ref', ';'.join(r.get('route_to') or [])], check=True, capture_output=True)
    for t in r.get('route_to') or []:
        if t.endswith('-W7FIX'):
            per[t[:-len(f'-{layer}-W7FIX')]].append(k)
out_p.write_text(json.dumps(sorted(table.values(), key=lambda x: x['k_id']), ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(json.dumps(per, ensure_ascii=False))
