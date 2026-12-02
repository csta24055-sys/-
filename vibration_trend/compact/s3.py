"""S experiments 3: crude fixed-baseline family (mirrors golfable logic)."""
from math import log
from bisect import insort
K0 = 6; QB = 4      # baseline = sorted(y[:K0])[QB]  (QB index)
PREF = 0           # 1: prefix quantile (insort) instead of fixed baseline
QH = 0.8
D = 0.1
W = 3
BK = 1             # walk back while y[o-1] > med
RISE = 0.07
SP = 0.5
SPM = 0            # spike test: 0 F-b<SP*(P-b), 1 F<thr
RT = 0             # rise test: 0 median post, 1 F-y[mid]
CT = 0             # C test: tail min above prefix max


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
    p = sorted(y[:K0])
    h = p[QB] + D
    for k in range(6, n - 1):
        if PREF:
            h = p[int(QH * len(p))] + D
        if t[k - 1] - t[0] >= 10 and min(y[k:k + W]) > h:
            break
        if PREF:
            insort(p, y[k])
    else:
        return 'no_change', None
    m = p[len(p) // 2]
    o = k
    if BK:
        while o > 6 and y[o - 1] > m: o -= 1
    on = t[o]
    if t[-1] - t[k] < 7:
        if CT and min(y[k:]) <= max(y[:k]):
            return 'no_change', None
        return 'insufficient_data', None
    q = sorted(y[k:])
    F = sorted(y[-3:])[1]
    if (F < h) if SPM else (F - m < SP * (q[-3] - m)):
        return 'spike_recovery', on
    if (F - y[(k + n) // 2] if RT else F - q[len(q) // 2]) > RISE * (F - m):
        return 'sustained_rise', on
    return 'step_stable', on
