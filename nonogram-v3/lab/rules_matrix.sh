#!/bin/sh
# Per-puzzle solve matrix of several update rules on one bundle (which puzzles stay unsolved under which rule?).
#   sh lab/rules_matrix.sh <dnc binary> <bundle> <outdir> <iters>     (rules on stdin: "<name> <dnc args>")
# Writes <outdir>/<name>.txt with the program's per-puzzle "D sid idx W H solved iters ms" lines.
BIN=$1; BUNDLE=$2; OUT=$3; IT=$4
while read name args; do [ -z "$name" ] && continue; [ -s "$OUT/$name.txt" ] || "$BIN" "$BUNDLE" iters=$IT $args > "$OUT/$name.tmp" 2>&1 && mv "$OUT/$name.tmp" "$OUT/$name.txt"; tail -1 "$OUT/$name.txt" | sed "s/^/$name /"; done
