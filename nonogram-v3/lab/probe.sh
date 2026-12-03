#!/bin/bash
# probe.sh <bundle> <budget> <logfile> then lines "digits k=v ..." on stdin; one summary line per config.
B=$1; BUD=$2; LOG=$3
while read -r d rest; do [ -z "$d" ] && continue
  echo -n "$d $rest | " >> $LOG
  $ENGINE $B $d budget=$BUD $rest | awk '{s+=$6; n++; o+=$9; t+=$13; it+=$10} END{printf "solved %d/%d meanops %.2e iters %.0f cpu %.0fs\n", s,n,o/n,it/n,t/1000}' >> $LOG
done
