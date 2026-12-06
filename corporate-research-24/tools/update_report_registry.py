"""Coordinator-only: sync registry/reports.csv (and the matching report tasks) with merged formal reports,
and advance counterexample status after origin re-validation.

- author      = task that merged the current report file (from control/merge_log.jsonl, last writer wins)
- evidence_ids= up to 25 most-cited S-/C-/M- IDs of the report body that resolve in the ledgers
- status      = 'reviewed' once a non-placeholder report is merged (W7 sets reviewer/done separately)
- K records   : 'returned' -> 'revalidated' when a merged V record lists the K in counterexample_ids
               and was written by a report-writer/fix/integration task (origin or routed re-validation)
Usage: python3 tools/update_report_registry.py [--set-reviewer report_id=TASK ...] [--done report_id ...]
"""
from pathlib import Path
import argparse, collections, json, subprocess, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, KINDS, TEXT_ID_RE, read_jsonl, csvrows, write_csv

ap = argparse.ArgumentParser()
ap.add_argument('--set-reviewer', nargs='*', default=[])
ap.add_argument('--done', nargs='*', default=[])
a = ap.parse_args()

led = {}
for k, (p, _) in KINDS.items():
    rows, _e = read_jsonl(p)
    led[k] = {r['id']: r for r in rows}
allids = set().union(*[set(v) for v in led.values()])

writer = {}
for line in (ROOT / 'control/merge_log.jsonl').read_text(encoding='utf-8').splitlines():
    if not line.strip():
        continue
    m = json.loads(line)
    man = ROOT / 'control/inbox' / m['task_id'] / 'manifest.json'
    if not man.is_file():
        continue
    for o in json.loads(man.read_text(encoding='utf-8')).get('outputs') or []:
        if str(o.get('dest', '')).startswith('reports/'):
            writer[o['dest']] = m['task_id']

reports = csvrows('registry/reports.csv')
fields = list(reports[0].keys())
tasks = csvrows('registry/tasks.csv')
tfields = list(tasks[0].keys())
tmap = {t['task_id']: t for t in tasks}
rev = dict(x.split('=', 1) for x in a.set_reviewer)
changed = []
for r in reports:
    p = ROOT / r['path']
    if not p.is_file():
        continue
    text = p.read_text(encoding='utf-8')
    if '状態：未開始' in text or r['path'] not in writer:
        continue
    body = text.split('<!-- AUTO-SOURCES-START -->')[0]
    cnt = collections.Counter(x for x in TEXT_ID_RE.findall(body) if x[0] in 'SCM' and x in allids)
    r['evidence_ids'] = ';'.join(x for x, _ in cnt.most_common(25))
    r['author'] = writer[r['path']]
    if r['status'] == 'planned':
        r['status'] = 'reviewed'
    if r['report_id'] in rev:
        r['reviewer'] = rev[r['report_id']]
    if r['report_id'] in a.done:
        r['status'] = 'done'
    t = tmap.get(f'{r["company_id"]}-{r["layer"]}-report')
    if t:
        t['status'] = r['status']
    changed.append(r['report_id'])
write_csv('registry/reports.csv', reports, fields)
write_csv('registry/tasks.csv', tasks, tfields)

reval = []
for v in led['validations'].values():
    prov = v.get('provenance_task') or ''
    # origin re-validation: report writers (W5), fixers (W7FIX) and integration writers (ALL-<layer>-W7),
    # the routed destinations of counterexamples (control/k_routing_<layer>.json), and the independent K re-validators (W7K, plan §5g)
    if not (prov.endswith('-W5') or 'W7FIX' in prov or prov.endswith('-W7K') or (prov.startswith('ALL-') and prov.endswith('-W7'))):
        continue
    for k in v.get('counterexample_ids') or []:
        kr = led['counterexamples'].get(k)
        # independence: a V record by the task that raised the counterexample does not count as the origin's re-validation
        if kr and kr.get('provenance_task') == prov:
            continue
        # lineage: the integration revision (ALL-<layer>-W7FIX*) re-testing a counterexample raised by the integration
        # (ALL-<layer>-W7) is the same lineage, not an independent re-validation (AUD-ALL-EQU-R-02, plan §5i)
        kp = str((kr or {}).get('provenance_task') or '')
        if kp.startswith('ALL-') and prov.startswith(kp):
            continue
        if kr and kr['status'] in ('open', 'returned'):
            if kr['status'] == 'open':
                subprocess.run([sys.executable, str(ROOT / 'tools/update_status.py'), k, 'returned', '--by', 'coordinator'], check=True,
                               capture_output=True)
            subprocess.run([sys.executable, str(ROOT / 'tools/update_status.py'), k, 'revalidated', '--by', prov, '--ref', v['id']],
                           check=True, capture_output=True)
            kr['status'] = 'revalidated'
            reval.append(k)
print(json.dumps({'reports_synced': len(changed), 'counterexamples_revalidated': len(reval)}, ensure_ascii=False))
