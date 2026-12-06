"""Create the input snapshot for RUN-ALL-E-01 from the canonical ledgers (equipment layer only).
Usage: python3 snapshot.py <repo_root>   (writes input_*.jsonl next to this file)"""
import json, sys, pathlib
root = pathlib.Path(sys.argv[1]); here = pathlib.Path(__file__).parent
def rj(p): return [json.loads(l) for l in open(root/p, encoding='utf-8') if l.strip()]
S = rj('evidence/sources.jsonl'); C = rj('evidence/claims.jsonl'); M = rj('evidence/metrics.jsonl')
H = rj('evidence/hypotheses.jsonl'); V = rj('evidence/validations.jsonl'); K = rj('shared/counterexamples.jsonl')
eqh = {h['id'] for h in H if h['layer'] == 'equipment'}
eqc = [c for c in C if c['layer'] == 'equipment']
def tags(c):
    t = c.get('tags', [])
    return [x.strip() for x in t.split(',')] if isinstance(t, str) else t
refs = set()
for v in V:
    if v['hypothesis_id'] in eqh: refs |= set(v.get('data_refs') or [])
for k_ in K:
    if k_.get('hypothesis_id') in eqh: refs |= set(k_.get('claim_ids') or [])
keepc = {c['id'] for c in eqc} | refs
out = {
 'sources': [{k: s.get(k) for k in ('id','company_ids','kind','origin_family','access_status','duplicate_of')} for s in S],
 'claims': [{'id': c['id'], 'company_id': c['company_id'], 'kind': c['kind'], 'tags': tags(c),
             'evidence': [{'source_id': e.get('source_id'), 'relation': e.get('relation','support'), 'weights': e.get('weights')} for e in c['evidence']]} for c in C if c['id'] in keepc],
 'metrics': [{'id': m['id'], 'company_id': m['company_id'], 'source_id': m['source_id']} for m in M if m['id'] in refs or m['company_id'] and '-E' in m['id']],
 'hypotheses': [{k: h.get(k) for k in ('id','company_ids','status','version','supersedes','provenance_task')} for h in H if h['id'] in eqh],
 'validations': [{k: v.get(k) for k in ('id','hypothesis_id','verdict','is_out_of_sample','data_refs','provenance_task','counterexample_ids')} for v in V if v['hypothesis_id'] in eqh],
 'counterexamples': [{k: k_.get(k) for k in ('id','hypothesis_id','status','affected_companies','claim_ids')} for k_ in K if k_.get('hypothesis_id') in eqh],
 'equipment_claim_ids': [c['id'] for c in eqc],
}
for k, rows in out.items():
    with open(here/f'input_{k}.jsonl', 'w', encoding='utf-8') as f:
        for r in rows: f.write(json.dumps(r, ensure_ascii=False) + '\n')
print({k: len(v) for k, v in out.items()})
