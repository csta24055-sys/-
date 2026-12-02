# Pareto candidates (minimal-evidence family)

Size: official size model, main.py + LICENSE (`SPDX-License-Identifier: MIT`, no newline).
Accuracy: own generator, val seeds 100000-119999 (20000 cases), official pass rule. Public: official 8 examples.

| file | bytes | public | val acc | insu / no_c / spik / step / sust | worst runtime n=30000 | fuzz (3000 edge inputs) |
|---|---|---|---|---|---|---|
| g6g.py | 298.959 | 8/8 | 77.58 | 93.9 / 75.9 / 85.0 / 69.2 / 62.9 | 0.36 s | 0 failures |

Reference: compact/S 361.4 B / 78.05; compact/R 598.6 B / 83.56; full ~3265 B / 83.74.
g3g.py (300.5 B) crashes when a late departure has <3 readings after it (empty max) - rejected.

Restore point before the minimal-evidence redesign: commit 9cfc127 (local tag vt-before-minimal-evidence; tags cannot be pushed from this session).
