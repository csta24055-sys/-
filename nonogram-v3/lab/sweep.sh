#!/bin/bash
# sweep.sh <binary> <bundle> <logfile> <common args>; stdin: one "k=v ..." config per line -> appends "config | SUM ..." lines
BIN=$1; B=$2; LOG=$3; COMMON=$4
while read -r cfg; do [ -z "$cfg" ] && continue; echo "$cfg | $($BIN $B $COMMON $cfg quiet=1)" >> $LOG; done
