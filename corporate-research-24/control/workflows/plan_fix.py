"""Coordinator: W7FIX targets for a layer = reports with open critical/major audit issues (owner <CID>-<layer>-W5)
+ reports with counterexamples routed by W6V (control/k_routing_<layer>.json, valid, route_to <CID>-<layer>-W7FIX).
Prints Workflow args {layer, batches:[{idx, items:[{cid, nn, ks}]}]} with batch size N (default 4)."""
import csv, json, sys, collections
from pathlib import Path
ROOT = Path('/home/user/-/corporate-research-24')
layer = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 4
start = int(sys.argv[3]) if len(sys.argv) > 3 else 1
reps = {r['company_id']: r for r in csv.DictReader(open(ROOT / 'registry/reports.csv')) if r['layer'] == layer and r['company_id'] != 'ALL'}
need = collections.OrderedDict()
for r in csv.DictReader(open(ROOT / 'audit/issues.csv')):
    o = r['owner']
    if o.endswith(f'-{layer}-W5') and r['status'] == 'open' and r['severity'] in ('critical', 'major'):
        need.setdefault(o[:-len(f'-{layer}-W5')], [])
kp = ROOT / f'control/k_routing_{layer}.json'
if kp.exists():
    for r in json.loads(kp.read_text()):
        if not r.get('valid'): continue
        for t in r.get('route_to') or []:
            if t.endswith(f'-{layer}-W7FIX'):
                need.setdefault(t[:-len(f'-{layer}-W7FIX')], []).append(r['k_id'])
items = []
for cid, ks in need.items():
    if cid not in reps: print('skip unknown', cid, file=sys.stderr); continue
    nn = Path(reps[cid]['path']).name.split('_')[0]
    items.append({'cid': cid, 'nn': nn, 'ks': sorted(set(ks))})
items.sort(key=lambda x: x['nn'])
batches = [{'idx': start + i // N, 'items': items[i:i + N]} for i in range(0, len(items), N)]
print(json.dumps({'layer': layer, 'batches': batches}, ensure_ascii=False))
print(len(items), 'reports', file=sys.stderr)
