#!/bin/bash
# emit one line per newly finished agent (any workflow), including null/failed results
B=/root/.claude/projects/-home-user--/e9c7cd03-575f-52b9-bed5-4dc606d7900f/subagents/workflows
S=/tmp/claude-0/s/525046745842/scratchpad/w1_seen.txt
touch $S
while true; do
  for j in $B/wf_*/journal.jsonl; do
    wf=$(basename $(dirname $j))
    grep '"type":"result"' $j 2>/dev/null | python3 -c "
import sys,json
seen=set(open('$S').read().split())
out=[]
for i,l in enumerate(sys.stdin):
    try:
        d=json.loads(l); r=d.get('result')
    except Exception: continue
    if isinstance(r,dict) and r.get('task_id'):
        key=r['task_id']; msg=f\"DONE {key} {r.get('status') or r.get('verdict') or ''} dry_err={r.get('dry_run_errors')}\"
    else:
        key='$wf#'+str(i); msg=f'NULL-OR-UNKEYED result in $wf index {i}'
    if key not in seen:
        out.append((key,msg))
with open('$S','a') as f:
    for k,m in out:
        f.write(k+'\n'); print(m, flush=True)
"
  done
  sleep 20
done
