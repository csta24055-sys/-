"""Coordinator-only: apply W7 fixer results (fixes.json) and independent recheck results (rechecks.json)
from merged inboxes to audit/issues.csv.

fixer status fixed -> 'fixed', partial -> stays 'open' (resolution noted), wontfix -> 'wontfix'
recheck confirmed -> 'resolved' (recheck column records the rechecking task), not_confirmed -> 'open'
Usage: python3 tools/apply_issue_updates.py TASK_ID [TASK_ID ...]
"""
from pathlib import Path
import json, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, csvrows, write_csv

FIELDS = ['id', 'severity', 'target', 'evidence', 'finding', 'owner', 'status', 'resolution', 'recheck']
rows = csvrows('audit/issues.csv')
idx = {r['id']: r for r in rows}
n = {'fix': 0, 'recheck': 0, 'unknown': []}
for task in sys.argv[1:]:
    inbox = ROOT / 'control/inbox' / task
    for fn, kind in (('fixes.json', 'fix'), ('rechecks.json', 'recheck')):
        p = inbox / fn
        if not p.is_file():
            continue
        for u in json.loads(p.read_text(encoding='utf-8')):
            r = idx.get(u.get('issue_id'))
            if not r:
                n['unknown'].append(u.get('issue_id'))
                continue
            if kind == 'fix':
                st = u.get('status')
                r['resolution'] = (f'[{task}] {st}: ' + (u.get('resolution') or '')).strip()
                r['status'] = {'fixed': 'fixed', 'wontfix': 'wontfix'}.get(st, 'open')
            else:
                ok = u.get('result') == 'confirmed'
                r['recheck'] = f'[{task}] {u.get("result")}: ' + (u.get('note') or '')
                if ok and r['status'] in ('fixed', 'open', 'rechecked'):
                    r['status'] = 'resolved'
                elif ok and r['status'] == 'wontfix':
                    pass
                elif not ok:
                    r['status'] = 'open'
            n[kind] += 1
write_csv('audit/issues.csv', rows, FIELDS)
print(json.dumps(n, ensure_ascii=False))
