"""RUN-XE-04: sensitivity of the cross-industry model conclusions to evidence weighting.
Score per claim = direction. Unweighted: one vote per claim. Weighted: claim vote = mean over its evidence of
(independence/3)*(reliability/3) [missing weight -> 1/3 each], then each origin_family's total contribution within a
conclusion is capped at the weight of one item (duplicates of the same original family are not independent).
Also a 'drop-own-sources' variant removes evidence first registered by this task (S-XE-*) to see dependence on new data.
Usage: python3 run.py"""
import csv, json, os, collections
D=os.path.dirname(os.path.abspath(__file__))
rows=list(csv.DictReader(open(os.path.join(D,'input_evidence_items.csv'))))
def f(x,d=1): 
    try: return float(x)
    except: return d
def score(rs):
    claims=collections.defaultdict(list)
    for r in rs: claims[r['claim_id']].append(r)
    unw=sum(int(v[0]['direction']) for v in claims.values())
    fam=collections.defaultdict(list)
    for cid,v in claims.items():
        wv=sum((f(r['independence'])/3)*(f(r['reliability'])/3) for r in v)/len(v)
        fam[(v[0]['origin_family'] or cid, v[0]['direction'])].append(wv)
    wsum=sum(int(dirn)*max(ws) for (fm,dirn),ws in fam.items())
    pos=sum(1 for v in claims.values() if int(v[0]['direction'])>0); neg=len(claims)-pos
    return dict(claims=len(claims),support=pos,contra=neg,unweighted_net=unw,unweighted_share=round(pos/len(claims),2),weighted_net=round(wsum,2),families=len(fam),
                weighted_share=round(sum(max(ws) for (fm,d),ws in fam.items() if int(d)>0)/sum(max(ws) for ws in fam.values()),2))
out={}
by=collections.defaultdict(list)
for r in rows: by[r['conclusion']].append(r)
for k,rs in by.items():
    a=score(rs); b=score([r for r in rs if not r['source_id'].startswith('S-XE-')]) if any(not r['source_id'].startswith('S-XE-') for r in rs) else None
    out[k]=dict(all_evidence=a,without_new_XE_sources=b,robust=(a['weighted_share']>=0.6 and a['unweighted_share']>=0.6))
json.dump(out,open(os.path.join(D,'output.json'),'w'),ensure_ascii=False,indent=1)
print(json.dumps(out,ensure_ascii=False,indent=1))
