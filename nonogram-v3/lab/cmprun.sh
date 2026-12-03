#!/bin/bash
S=/tmp/claude-0/-home-user--/47098369-7a29-5905-a81b-de1b3920745b/scratchpad
IFS=$'\t' read -r id tier seed b cfg <<< "$1"
o=$S/cmpout/${id}_${tier}_${seed}.txt; [ -s $o ] && grep -q SUM $o && exit 0
$S/bin/dnc $S/cmp/$b.txt iters=20000 seed=$seed $cfg > $o.tmp && mv $o.tmp $o
