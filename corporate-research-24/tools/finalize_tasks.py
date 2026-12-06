"""Coordinator-only finalization of registry statuses (docs/04 lifecycle: planned → running → reviewed → verified → done).

A row is promoted to `done` only on a stated basis, which is written into its notes; rows that do not meet it are
left as they are and printed with the reason (check.py --mode final then reports them honestly).

- reports (registry/reports.csv): reviewer = the latest independent re-check task (audit/reviews/<layer>_<CID>_recheck3.md for
  fixes of final-audit issues, else _recheck2.md for fixes of successor-check issues, else _recheck.md), else the independent audit task (audit/reviews/<layer>_<CID>.md). done iff an audit record exists, the reviewer differs
  from the author (last writer), and no critical/major issue owned by the report's writer/fixer is unresolved.
  Applied through tools/update_report_registry.py (--set-reviewer/--done), which also moves the <CID>-<layer>-report task.
- company-layer tasks (areas, snapshot, hypotheses, validation, model): done iff the company-layer report is done.
- <CID>-ID: done iff companies/<CID>/identity.json has status verified and two agreeing W1 checks. Fields that were
  not obtained (e.g. corporate_number) stay null: missing is not zero and is not filled in here.
- XFER-<layer>-<cluster>: done iff already verified and the layer's integration report (25_ALL) is done.
- AUDIT-<layer>-individual: done iff audit/reviews/<layer>_individual_audit.md exists and all 24 individual reports are done.
- AUDIT-final: done iff its artifact (audit/reviews/final_audit.md) exists and states a verdict, and no coordinator-owned
  critical/major is unresolved. A report named in the target of an unresolved coordinator-owned critical/major is not done.
Usage: python3 tools/finalize_tasks.py [--apply]     (default: dry run)
"""
from pathlib import Path
import argparse, collections, json, re, subprocess, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, csvrows, write_csv
from append_audit_status import writer_of, verdict

ap = argparse.ArgumentParser()
ap.add_argument('--apply', action='store_true')
a = ap.parse_args()

issues = csvrows('audit/issues.csv')
reports = csvrows('registry/reports.csv')
blocked = collections.OrderedDict()
rev_args, done_args, rep_basis = [], [], {}

for r in reports:
    layer, cid = r['layer'], r['company_id']
    rid = f'{layer}_{cid}'
    a_p, r_p = ROOT / f'audit/reviews/{rid}.md', ROOT / f'audit/reviews/{rid}_recheck.md'
    if not a_p.is_file():
        blocked[r['report_id']] = 'no independent audit record'
        continue
    r2_p, r3_p = ROOT / f'audit/reviews/{rid}_recheck2.md', ROOT / f'audit/reviews/{rid}_recheck3.md'
    reviewer = writer_of(f'audit/reviews/{rid}_recheck3.md') if r3_p.is_file() else None
    reviewer = reviewer or (writer_of(f'audit/reviews/{rid}_recheck2.md') if r2_p.is_file() else None)
    reviewer = reviewer or (writer_of(f'audit/reviews/{rid}_recheck.md') if r_p.is_file() else None)
    reviewer = reviewer or writer_of(f'audit/reviews/{rid}.md')
    if not reviewer:
        blocked[r['report_id']] = 'audit record not traceable to a merged task'
        continue
    if reviewer == r['author']:
        blocked[r['report_id']] = f'reviewer equals author ({reviewer})'
        continue
    owners = {f'ALL-{layer}-W7', f'ALL-{layer}-W7FIX'} if cid == 'ALL' else {f'{cid}-{layer}-W5', f'{cid}-{layer}-W7FIX', f'{cid}-{layer}-W7FIX2', f'{cid}-{layer}-W7FIX3'}
    open_major = [i['id'] for i in issues if i['owner'] in owners and i['severity'].lower() in ('critical', 'major')
                  and i['status'] != 'resolved']
    # coordinator-owned critical/major naming this report in its target also block it (AUD-FIN-ALL-05)
    open_major += [i['id'] for i in issues if i['owner'] == 'coordinator' and i['severity'].lower() in ('critical', 'major')
                   and i['status'] != 'resolved' and r['path'] in i['target']]
    rev_args.append(f'{r["report_id"]}={reviewer}')
    if open_major:
        blocked[r['report_id']] = 'unresolved critical/major: ' + ', '.join(open_major)
        continue
    done_args.append(r['report_id'])
    rep_basis[(cid, layer)] = f'{reviewer}; audit {verdict(a_p)}' + (f', recheck {verdict(r_p)}' if r_p.is_file() else '') + (f', recheck2 {verdict(r2_p)}' if r2_p.is_file() else '') + (f', recheck3 {verdict(r3_p)}' if r3_p.is_file() else '')

done_reports = {(r['company_id'], r['layer']) for r in reports if r['report_id'] in done_args}
tasks = csvrows('registry/tasks.csv')
tfields = list(tasks[0].keys())
promote = {}
for t in tasks:
    tid, cid, layer, area = t['task_id'], t['company_id'], t['layer'], t['area']
    if t['status'] == 'done' or area == 'report':
        continue  # report tasks follow the report row (update_report_registry)
    if layer == 'identity':
        ident = json.loads((ROOT / f'companies/{cid}/identity.json').read_text(encoding='utf-8'))
        ver = [v for v in ident.get('verification') or [] if v.get('result') == 'agree']
        if ident.get('status') == 'verified' and len({v['task_id'] for v in ver}) >= 2:
            nulls = [k for k in ('corporate_number', 'securities_code', 'legal_name_en') if ident.get(k) in (None, '')]
            promote[tid] = ('identity verified by ' + ' + '.join(v['task_id'] for v in ver)
                            + (f'; not obtained (left null, not zero): {", ".join(nulls)}' if nulls else ''))
        else:
            blocked[tid] = 'identity not verified by two agreeing tasks'
    elif cid != 'ALL' and layer in ('general', 'equipment'):
        if (cid, layer) in done_reports:
            promote[tid] = f'report {layer}-{cid} done (independent review {rep_basis[(cid, layer)]})'
        else:
            blocked[tid] = f'report {layer}-{cid} not done'
    elif tid.startswith('XFER-'):
        if t['status'] == 'verified' and ('ALL', layer) in done_reports:
            promote[tid] = f'verified; integration report {layer}-ALL done (independent review {rep_basis[("ALL", layer)]})'
        else:
            blocked[tid] = f'needs verified + integration report {layer}-ALL done'
    elif tid.startswith('AUDIT-') and area == 'audit' and layer in ('general', 'equipment'):
        ok = (ROOT / t['artifact']).is_file() and all((cid2, layer) in done_reports for cid2 in
                                                      {r['company_id'] for r in reports if r['company_id'] != 'ALL'})
        if ok:
            promote[tid] = f'individual audits, fixes and re-checks summarised in {t["artifact"]}; all 24 {layer} reports done'
        else:
            blocked[tid] = 'summary missing or not all individual reports done'
    elif tid == 'AUDIT-final':
        p = ROOT / t['artifact']
        coord = [i['id'] for i in issues if i['owner'] == 'coordinator' and i['severity'].lower() in ('critical', 'major') and i['status'] != 'resolved']
        if coord:
            blocked[tid] = 'unresolved coordinator critical/major: ' + ', '.join(coord)
        elif p.is_file() and verdict(p) not in (None, '（判定の記載なし）'):
            promote[tid] = f'final independent audit {writer_of(t["artifact"]) or ""} verdict {verdict(p)}'
        else:
            blocked[tid] = 'final audit record missing or without verdict'
    else:
        blocked[tid] = 'no finalization rule'

out = {'reports_done': len(done_args), 'reports_reviewer_set': len(rev_args), 'tasks_promoted': len(promote),
       'blocked': len(blocked), 'blocked_detail': dict(list(blocked.items())[:80])}
if a.apply:
    for t in tasks:
        if t['task_id'] in promote:
            t['status'] = 'done'
            t['notes'] = (t['notes'] + ';' if t['notes'] else '') + 'done:' + promote[t['task_id']]
    write_csv('registry/tasks.csv', tasks, tfields)
    res = subprocess.run([sys.executable, str(ROOT / 'tools/update_report_registry.py'), '--set-reviewer', *rev_args,
                          '--done', *done_args], capture_output=True, text=True, check=True)
    out['update_report_registry'] = res.stdout.strip()
print(json.dumps(out, ensure_ascii=False, indent=1))
