"""S experiments 4: crudest fixed-baseline family."""
from math import log
K0 = 6; QB = 4; D = 0.1; W = 3
FM = 1      # F: 1 median of last 3, 0 last reading
RT = 1      # rise test: 0 none, 1 F > max(first half of post), 2 F-median(post) > RISE*(F-b)
RISE = 0.07
BK = 0      # backtrack while y[o-1] > baseline median
SPX = 0     # spike: 0 F<h ; 1 F < (h + P)/2 midway
TL = 7


def classify(T, V):
    try:
        return _c(T, V)
    except Exception:
        return 'no_change', None


def _c(T, V):
    P = [(a, log(v)) for a, v in zip(T, V) if v > .2]
    n = len(P)
    if n < 15 or P[-1][0] - P[0][0] < 14:
        return 'insufficient_data', None
    t, y = zip(*P)
    s = sorted(y[:K0])
    h = s[QB] + D
    for k in range(6, n - 1):
        if min(y[k:k + W]) > h:
            break
    else:
        return 'no_change', None
    o = k
    if BK:
        while o > 1 and y[o - 1] > s[K0 // 2] + (BK - 1) * D: o -= 1
    on = t[o]
    if t[-1] - t[k] < TL:
        return 'insufficient_data', None
    F = sorted(y[-3:])[1] if FM else y[-1]
    if F < (h if SPX == 0 else (h + sorted(y[k:])[-3]) / 2):
        return 'spike_recovery', on
    if RT == 1 and F > max(y[k:(k + n) // 2]) or RT == 2 and F - sorted(y[k:])[(n - k) // 2] > RISE * (F - s[K0 // 2]):
        return 'sustained_rise', on
    return 'step_stable', on
