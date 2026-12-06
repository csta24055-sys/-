"""Aggregate research statistics from the canonical ledgers (RUNBOOK §9). Writes control/stats.json."""
from pathlib import Path
import collections, json, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, KINDS, read_jsonl, csvrows

d = {k: read_jsonl(ROOT / p)[0] for k, (p, _) in KINDS.items()}
C = collections.Counter
out = {
    'sources_total': len(d['sources']),
    'sources_distinct_originals': sum(1 for s in d['sources'] if not s.get('duplicate_of')),
    'sources_by_access_status': C(s['access_status'] for s in d['sources']),
    'sources_by_kind': C(s.get('kind') for s in d['sources']),
    'reviews_total': len(d['reviews']),
    'reviews_by_coverage': C(r['coverage'] for r in d['reviews']),
    'claims_total': len(d['claims']),
    'claims_by_layer': C(c['layer'] for c in d['claims']),
    'claims_by_kind': C(c['kind'] for c in d['claims']),
    'claims_with_contradicting_evidence': sum(1 for c in d['claims'] if any(e.get('relation') == 'contradict' for e in c['evidence'])),
    'metrics_total': len(d['metrics']),
    'metrics_null_values': sum(1 for m in d['metrics'] if m.get('value') is None),
    'hypotheses_total': len(d['hypotheses']),
    'hypotheses_by_status': C(h['status'] for h in d['hypotheses']),
    'hypotheses_superseded': len({h['supersedes'] for h in d['hypotheses'] if h.get('supersedes')}),
    'validations_total': len(d['validations']),
    'validations_by_verdict': C(v.get('verdict') for v in d['validations']),
    'validations_out_of_sample': sum(1 for v in d['validations'] if v.get('is_out_of_sample') is True),
    'transfers_by_status': C(x['status'] for x in d['transfers']),
    'counterexamples_by_status': C(k['status'] for k in d['counterexamples']),
    'claims_per_company_layer': C(f"{c['company_id']}/{c['layer']}" for c in d['claims']),
    'tasks_by_status': C(t['status'] for t in csvrows('registry/tasks.csv')),
    'reports_by_status': C(r['status'] for r in csvrows('registry/reports.csv')),
    'audit_issues_by_severity_status': C(f"{r['severity']}/{r['status']}" for r in csvrows('audit/issues.csv')),
    'model_runs': sorted(p.name for p in (ROOT / 'evidence/model_runs').iterdir() if p.is_dir()),
}
out = {k: (dict(v) if isinstance(v, C) else v) for k, v in out.items()}
(ROOT / 'control/stats.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(json.dumps({k: v for k, v in out.items() if k != 'claims_per_company_layer'}, ensure_ascii=False, indent=1))
