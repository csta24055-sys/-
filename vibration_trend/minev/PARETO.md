# Pareto candidates (minimal-evidence family)

Size: official size model, main.py + LICENSE (`SPDX-License-Identifier: MIT`, no newline).
Accuracy: own generator, val seeds 100000-119999 (20000 cases), official pass rule. Public: the 8 official examples.
Fuzz: 3000 adversarial edge inputs (n=4.., all-floor, constant, extreme values) - number of missing/invalid outputs.

| file | bytes | public | val acc | insu / no_c / spik / step / sust | fuzz |
|---|---|---|---|---|---|
| front/p274g.py | 272.069 | 8/8 | 60.34 | 65.0 / 69.8 / 52.9 / 77.7 / 36.1 | 0 |
| front/p279g.py | 277.657 | 8/8 | 69.34 | 93.6 / 71.9 / 59.1 / 76.2 / 45.1 | 0 |
| front/p286.py | 285.673 | 8/8 | 71.42 | 94.1 / 75.1 / 79.5 / 60.4 / 46.9 | 0 |
| **best_balanced.py** | **297.681** | 8/8 | **77.58** | 93.9 / 75.9 / 85.0 / 69.2 / 62.9 | 0 |
| compact/S (old) | 361.4 | 8/8 | 78.05 | | |
| compact/R (old) | 598.6 | 8/8 | 83.56 | | |
| full (old) | ~3265 | 8/8 | 83.74 | | |

Search: 2500 random configs of the template in pareto.py (dev 2000 cases); 484 passed public 8/8.
Smallest public-8/8 program found: 272.069 B. Nothing below 268 B passes public 8/8 in this family.
Removing the all-floor guard `or[[0,0]]` (-5.3 B) makes the program crash on inputs whose readings are all
below the floor (frequent in the generator) - rejected.
best_balanced.py worst runtime (n=30000): 0.36 s in this container.

Restore point before the minimal-evidence redesign: commit 9cfc127 (local tag vt-before-minimal-evidence; tags cannot be pushed from this session).
