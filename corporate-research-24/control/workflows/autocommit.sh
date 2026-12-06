#!/bin/bash
# periodic checkpoint commits of in-progress worker output (coordinator-owned; explicit path staging)
cd /home/user/-
end=$((SECONDS+14400))
while [ $SECONDS -lt $end ]; do
  sleep 90
  flock /tmp/claude-0/s/525046745842/scratchpad/git.lock bash -c '
    if [ -n "$(git status --porcelain corporate-research-24)" ]; then
      git add corporate-research-24 && git commit -q -m "Auto-checkpoint in-progress worker output (unmerged inboxes)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01T9jSCpc3bHCZtM8Lhbi8Xv" && git push -q origin claude/jolly-archimedes-iqt4ns 2>&1 | tail -1
    fi'
done
