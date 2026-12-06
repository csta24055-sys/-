import csv, json, sys, os
"""print args for the next audit batch per layer (reports merged but not yet in an audit batch); record it"""
st_p = '/tmp/claude-0/s/525046745842/scratchpad/audit_batches.json'
st = json.load(open(st_p)) if os.path.exists(st_p) else {'general': {'done': [], 'idx': 0}, 'equipment': {'done': [], 'idx': 0}}
size = int(sys.argv[1]) if len(sys.argv) > 1 else 4
force = len(sys.argv) > 2 and sys.argv[2] == 'force'
rows = list(csv.DictReader(open('/home/user/-/corporate-research-24/registry/reports.csv')))
out = []
for L in ('general', 'equipment'):
    ready = [r for r in rows if r['layer'] == L and r['company_id'] != 'ALL' and r['status'] != 'planned' and r['company_id'] not in st[L]['done']]
    while len(ready) >= size or (force and ready):
        chunk, ready = ready[:size], ready[size:]
        st[L]['idx'] += 1
        st[L]['done'] += [r['company_id'] for r in chunk]
        out.append({'layer': L, 'idx': st[L]['idx'], 'items': [{'cid': r['company_id'], 'path': r['path']} for r in chunk]})
json.dump(st, open(st_p, 'w'))
print(json.dumps({'batches': out}, ensure_ascii=False))
