import json,sys
sys.path.insert(0,'/home/user/-/corporate-research-24/tools')
from common import layer_of_id
R='/home/user/-/corporate-research-24/evidence/'
src=[json.loads(l) for l in open(R+'sources.jsonl') if l.strip()]
rev={json.loads(l).get('source_id') for l in open(R+'reviews.jsonl') if l.strip()}
out={'general':[],'equipment':[]}
for s in src:
    if s['id'] in rev or s.get('duplicate_of') or s['id'].startswith('S-CORE-') or s.get('access_status') not in ('full','partial'): continue
    l=layer_of_id(s['id'])
    if l in out: out[l].append(s['id'])
print(json.dumps(out))
