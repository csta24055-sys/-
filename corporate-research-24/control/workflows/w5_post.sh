#!/bin/bash
# merge finished workers, refresh source tables of merged reports, sync registry, commit+push
cd /home/user/-/corporate-research-24
/tmp/claude-0/s/525046745842/scratchpad/merge_done.sh 2>&1 | grep -v '^$' | grep -v 'error_count' | tail -12
paths=$(python3 -c "
import csv
print(' '.join(r['path'] for r in csv.DictReader(open('registry/reports.csv')) if r['status']!='planned'))")
python3 tools/update_report_registry.py
paths=$(python3 -c "
import csv
print(' '.join(r['path'] for r in csv.DictReader(open('registry/reports.csv')) if r['status']!='planned'))")
[ -n "$paths" ] && python3 tools/append_source_table.py $paths | grep -v 'unresolved=0' 
python3 tools/check.py | python3 -c "import json,sys; d=json.load(sys.stdin); print('check errors',d['error_count'], d['errors'][:5], 'warn', d['warnings'][:3])"
flock /tmp/claude-0/s/525046745842/scratchpad/git.lock bash -c 'git add -A . && git commit -q -m "W5: merge completed report writers; source tables; registry sync

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01T9jSCpc3bHCZtM8Lhbi8Xv" && git push -q origin claude/jolly-archimedes-iqt4ns' 2>&1 | tail -2
git log --oneline -1
