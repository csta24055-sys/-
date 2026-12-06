"""RUN-ALL-EF-01 supplementary extraction (ALL-equipment-W7FIX). Rebuilds the extra inputs used by run_fix.py
from the canonical ledgers; snapshot.py (copied unchanged from RUN-ALL-E-01) rebuilds input_*.jsonl.
Usage: python3 snapshot.py <repo_root> && python3 extract_fix.py <repo_root>"""
import json, sys, pathlib
root = pathlib.Path(sys.argv[1]); here = pathlib.Path(__file__).parent
def rj(p): return [json.loads(l) for l in open(root/p, encoding='utf-8') if l.strip()]
H = rj('evidence/hypotheses.jsonl'); V = rj('evidence/validations.jsonl'); C = rj('evidence/claims.jsonl')
eqh = [h for h in H if h['layer'] == 'equipment']
with open(here/'input_hyp_text.jsonl', 'w', encoding='utf-8') as f:
    for h in eqh:
        f.write(json.dumps({k: h.get(k) for k in ('id', 'company_ids', 'status', 'supersedes', 'statement', 'falsifier', 'change_reason', 'provenance_task')}, ensure_ascii=False) + '\n')
eqid = {h['id'] for h in eqh}
with open(here/'input_validation_text.jsonl', 'w', encoding='utf-8') as f:
    for v in V:
        if v['hypothesis_id'] in eqid:
            f.write(json.dumps({k: v.get(k) for k in ('id', 'hypothesis_id', 'verdict', 'provenance_task', 'independent_reviewer', 'merged_at')}, ensure_ascii=False) + '\n')
# claim ids present in the frozen W7 snapshot (canonical RUN-ALL-E-01) vs now, for correction records (*-EF-*) of the equipment layer
old = {json.loads(l)['id'] for l in open(root/'evidence/model_runs/RUN-ALL-E-01/input_claims.jsonl', encoding='utf-8') if l.strip()}
with open(here/'input_correction_claims.jsonl', 'w', encoding='utf-8') as f:
    for c in C:
        if c.get('layer') == 'equipment' and '-EF-' in c['id']:
            f.write(json.dumps({'id': c['id'], 'company_id': c['company_id'], 'provenance_task': c.get('provenance_task'), 'merged_at': c.get('merged_at'), 'in_w7_snapshot': c['id'] in old}, ensure_ascii=False) + '\n')
print('ok', len(eqh))
