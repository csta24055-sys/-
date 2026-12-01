"""Conservative coverage: independent origin groups, per required claim and direction."""
import csv, json, math
from collections import defaultdict
from pathlib import Path
W=Path(__file__).resolve().parents[1]
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def score(rows):
    groups=defaultdict(dict)
    for r in rows:
        if r['assessment_state']!='ELIGIBLE' or r['independence_confirmed']!='YES':continue
        if r['direction'] not in ('SUPPORT','COUNTER'):raise ValueError('invalid direction')
        w=float(r['weight'])
        if not math.isfinite(w) or not 0<=w<=1 or not r['origin_group'] or not r['source_id'] or not r['model_version']:raise ValueError('invalid evidence')
        key=(r['query_id'],r['claim_id'],r['direction'])
        g=r['origin_group']
        groups[key][g]=max(groups[key].get(g,0),w)
    return {k:sum(v.values()) for k,v in groups.items()}
def main():
    q=read(W.parent/'original_20261109/registry/search_queries_candidates.csv')
    req=read(W/'coverage/required_claims.csv')
    ev=read(W/'evidence/assessments.csv')
    ids={r['suggestion_id'] for r in q}
    assert len(q)==len(ids)==896
    requirements=defaultdict(set)
    for r in req:
        if r['query_id'] not in ids or not r['claim_id'] or r['required_direction'] not in ('SUPPORT','COUNTER'):raise ValueError('invalid requirement')
        requirements[r['query_id']].add((r['claim_id'],r['required_direction']))
    totals=score(ev)
    out=[]
    for r in q:
        i=r['suggestion_id'];needs=requirements[i]
        c=min((min(1,totals.get((i,cl,d),0)) for cl,d in needs),default=0)
        out.append({'query_id':i,'axis_id':r['axis_id'],'topic_id':r['topic_id'],'coverage':c,'state':'UNREGISTERED' if not needs else 'FILLED' if c>=1 else 'PARTIAL' if c else 'EMPTY','counter_evidence':sum(v for (j,cl,d),v in totals.items() if j==i and d=='COUNTER')})
    with (W/'coverage/query_coverage.csv').open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(out[0]));writer.writeheader();writer.writerows(out)
    print(json.dumps({'queries':len(out),'registered':sum(r['state']!='UNREGISTERED' for r in out),'filled':sum(r['state']=='FILLED' for r in out),'coverage':sum(r['coverage'] for r in out)/len(out),'warning':'Coverage is not truth probability; review material counterevidence separately.'}))
if __name__=='__main__':main()
