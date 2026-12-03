#!/usr/bin/env python3
"""var_csv.py <variants.tsv> <runner log> <out.csv>: joins generated variants with their SUM lines."""
import csv, sys, re
V = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open(sys.argv[1]) if l.strip()}
res = {}
for l in open(sys.argv[2]):
    i, c, s = l.rstrip('\n').split('|', 2); res[i] = s
w = csv.writer(open(sys.argv[3], 'w', newline='')); w.writerow(['id', 'parent', 'config', 'solved', 'n', 'q25', 'q50', 'q75', 'q90', 'cpu_s'])
for i, (i_, p, c) in V.items():
    m = re.search(r'solved (\d+)/(\d+) q25 (-?\d+) q50 (-?\d+) q75 (-?\d+) q90 (-?\d+) max -?\d+ cpu (\d+)s', res.get(i, ''))
    w.writerow([i, p, c] + (list(m.groups()) if m else ['NA'] * 7))
