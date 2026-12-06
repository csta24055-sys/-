"""per report: cited hypotheses that have successors not cited in the body; full successor chains (to leaves)"""
import json, re, csv, collections, sys
ROOT='/home/user/-/corporate-research-24'
H={json.loads(l)['id']:json.loads(l) for l in open(f'{ROOT}/evidence/hypotheses.jsonl')}
succ=collections.defaultdict(set)
for h in H.values():
    s=h.get('supersedes')
    for x in ([s] if isinstance(s,str) else (s or [])): succ[x].add(h['id'])
def chain(x, seen=None):
    seen=seen or set(); out=[]
    for s in sorted(succ.get(x,())):
        if s in seen: continue
        seen.add(s); out.append(s); out+=chain(s,seen)
    return out
layer=sys.argv[1]; skip=set(sys.argv[2:])
res={}
for r in csv.DictReader(open(f'{ROOT}/registry/reports.csv')):
    if r['layer']!=layer or r['company_id'] in skip: continue
    t=open(f"{ROOT}/{r['path']}").read().split('<!-- AUTO-SOURCES-START -->')[0]
    t=re.sub(r'<!-- SUCCESSOR-CHECK-START -->.*?<!-- SUCCESSOR-CHECK-END -->','',t,flags=re.S)
    ids=set(re.findall(r'H-[A-Z0-9_\-]*[0-9]',t))
    pairs=[]
    for x in sorted(ids):
        if x in succ:
            c=chain(x)
            if not (succ[x] & ids):
                pairs.append([x,c])
    if pairs: res[r['company_id']]={'path':r['path'],'pairs':pairs}
print(json.dumps(res,ensure_ascii=False))
