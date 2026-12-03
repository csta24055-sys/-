#!/bin/sh
# Run every world job that is not measured yet: N worker processes, each restarted after 60 jobs (bounded memory).
# usage: sh lab/workers.sh [N=4]
HERE="$(cd "$(dirname "$0")" && pwd)"
N="${1:-4}"
i=0
while [ "$i" -lt "$N" ]; do
  ( while node "$HERE/worlds.mjs" work "$i" "$N" 60 | tee -a "$HERE/.cache/worldruns/log-$i.txt" | grep -q more; do :; done ) &
  i=$((i + 1))
done
wait
echo "workers: all done"
