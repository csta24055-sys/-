"""v1.1 migration: add explicit stage tasks required by RUNBOOK waves 2-7.

Adds per company/layer: snapshot -> hypotheses -> validation -> model (report depends on model),
per cluster/layer transfer tasks, cross-industry transfer, audit tasks and W0 tasks.
Existing tasks are kept (report tasks get extra dependencies). Idempotent.
"""
from pathlib import Path
import json, sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import ROOT, csvrows, write_csv, load_json

F = ['task_id', 'company_id', 'layer', 'area', 'status', 'dependency', 'artifact', 'notes']
tasks = csvrows('registry/tasks.csv')
have = {t['task_id'] for t in tasks}
companies = [c['id'] for c in load_json('config/companies.json')]
areas = load_json('config/areas.json')
clusters = load_json('config/clusters.json')['clusters']
cluster_of = {m: k for k, v in clusters.items() for m in v['members']}
new = []

def add(tid, cid, layer, area, dep, artifact, notes=''):
    if tid in have:
        return
    p = ROOT / artifact
    if not p.exists():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(f'# {tid}\n状態：未開始\n', encoding='utf-8')
    new.append({'task_id': tid, 'company_id': cid, 'layer': layer, 'area': area, 'status': 'planned',
                'dependency': ';'.join(dep), 'artifact': artifact, 'notes': notes})
    have.add(tid)

add('W0-audit', 'ALL', 'control', 'audit', [], 'audit/scaffold_review.md', 'repository independent audit and fixes')
add('W0-plan', 'ALL', 'control', 'plan', ['W0-audit'], 'control/plan.md', 'plan, resources, assignments')
for layer in ('general', 'equipment'):
    for c in companies:
        base = f'companies/{c}/{layer}'
        area_tasks = [f'{c}-{layer}-{a["id"]}' for a in areas[layer]]
        add(f'{c}-{layer}-snapshot', c, layer, 'snapshot', area_tasks, f'{base}/independent_snapshot/README.md', 'freeze independent initial consideration (sha256 in control/freeze_log.csv)')
        add(f'{c}-{layer}-hypotheses', c, layer, 'hypotheses', [f'{c}-{layer}-snapshot'], f'{base}/hypotheses/README.md', 'pre-registered predictions and falsifiers')
    for k, v in clusters.items():
        add(f'XFER-{layer}-{k}', 'ALL', layer, 'transfer', [f'{m}-{layer}-hypotheses' for m in v['members']], f'shared/industry/{layer}_{k}.md', f'cluster transfer/validation: {v["title"]}')
    add(f'XFER-{layer}-CROSS', 'ALL', layer, 'transfer', [f'XFER-{layer}-{k}' for k in clusters], f'shared/models/{layer}_cross_industry.md', 'cross-industry transfer, counterexamples returned to origin')
    for c in companies:
        base = f'companies/{c}/{layer}'
        add(f'{c}-{layer}-validation', c, layer, 'validation', [f'{c}-{layer}-hypotheses', f'XFER-{layer}-{cluster_of[c]}', f'XFER-{layer}-CROSS'], f'{base}/validation/README.md', 'validations, counterexamples, revisions')
        add(f'{c}-{layer}-model', c, layer, 'model', [f'{c}-{layer}-validation'], f'{base}/models/README.md', 'company structure model')
    add(f'AUDIT-{layer}-individual', 'ALL', layer, 'audit', [f'{c}-{layer}-report' for c in companies], f'audit/reviews/{layer}_individual_audit.md', 'independent audit of 24 individual reports')
add('AUDIT-final', 'ALL', 'control', 'audit', ['ALL-general-report', 'ALL-equipment-report'], 'audit/final_audit.md', 'final independent audit of all 50 reports')

for t in tasks:
    if t['area'] == 'report':
        deps = [d for d in t['dependency'].split(';') if d]
        if t['company_id'] != 'ALL':
            extra = [f'{t["company_id"]}-{t["layer"]}-model']
        else:
            extra = [f'AUDIT-{t["layer"]}-individual', f'XFER-{t["layer"]}-CROSS']
        t['dependency'] = ';'.join(deps + [e for e in extra if e not in deps])
write_csv('registry/tasks.csv', tasks + new, F)
print(f'added {len(new)} tasks; total {len(tasks) + len(new)}')
