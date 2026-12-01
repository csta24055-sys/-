"""Build per-axis references from original ledgers, without altering them."""
import csv, json, re
from pathlib import Path
W=Path(__file__).resolve().parents[1]
R=W.parent/'registry'
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))
def write(p, rows, fields):
    with p.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(rows)
def main():
    topics=read(R/'research_axes.csv')
    sources=read(R/'source_evidence.csv')
    mappings=read(R/'source_topic_map.csv')
    axis={r['topic_id']:r['axis_id'] for r in topics}
    known={r['source_id'] for r in sources}
    refs={a:set() for a in set(axis.values())}
    unmatched=0
    for r in sources+mappings:
        sid=r.get('source_id','')
        ids=set()
        for k,v in r.items():
            if k and ('topic' in k.lower() or 'unit' in k.lower() or 'axis' in k.lower()):
                ids.update(re.findall(r'AXIS_\d{2}_T\d{2}',str(v)))
        if not ids or sid not in known:
            unmatched+=1;continue
        for tid in ids:
            if tid in axis:refs[axis[tid]].add((tid,sid))
    for a, pairs in refs.items():
        write(W/'axes'/a/'evidence_refs.csv',[{'topic_id':tid,'source_id':sid} for tid,sid in sorted(pairs)],['topic_id','source_id'])
    print(json.dumps({'source_rows':len(sources),'mapping_rows':len(mappings),'axes':len(refs),'references':sum(map(len,refs.values())),'unmatched_rows_for_manual_review':unmatched},ensure_ascii=False))
if __name__=='__main__':main()
