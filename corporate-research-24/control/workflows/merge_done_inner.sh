#!/bin/bash
# merge every inbox whose worker reported a result in a workflow journal and is not yet merged
B=/root/.claude/projects/-home-user--/e9c7cd03-575f-52b9-bed5-4dc606d7900f/subagents/workflows
cd /home/user/-/corporate-research-24
done_tasks=$(cat $B/wf_*/journal.jsonl 2>/dev/null | grep '"type":"result"' | python3 -c "
import sys,json
for l in sys.stdin:
    try:
        r=json.loads(l).get('result') or {}
        t=r.get('task_id') if isinstance(r,dict) else None
        if t: print(t)
    except Exception: pass
" | sort -u)
merged=$(python3 -c "
import json
for l in open('control/merge_log.jsonl'):
    if l.strip():
        d=json.loads(l)
        if d.get('status')=='merged': print(d['task_id'])
")
for t in $done_tasks; do
  if ! grep -qx "$t" <<<"$merged" && [ -f control/inbox/$t/manifest.json ]; then
    python3 tools/merge_inbox.py $t | python3 -c "import sys,json; d=json.loads(sys.stdin.read()); print(d['task_id'], d.get('counts'), 'ERR:'+str(len(d['errors'])) if d['errors'] else 'OK', d['errors'][:5] if d['errors'] else '')"
  fi
done
python3 tools/check.py | grep -E 'error_count'
