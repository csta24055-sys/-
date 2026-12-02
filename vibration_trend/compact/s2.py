"""S experiments 2: running prefix statistic + short confirmation."""
from math import log
from bisect import insort
TH = 0       # threshold: 0 prefix max, 1 prefix 2nd max, 2 q80
D = 0.0
W = 3        # confirmation window (readings)
BK = 0       # backtrack: walk back while y[o-1] > b (median of first k)
RISE = 0.07
SPIKE = 0.5
TAIL = 7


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
    p = sorted(y[:6])
    for k in range(6, n - 1):
        h = (p[-1], p[-2], p[int(.8 * k)])[TH] + D
        if t[k - 1] - t[0] >= 10 and min(y[k:k + W]) > h:
            break
        insort(p, y[k])
    else:
        return 'no_change', None
    b = p[k // 2]
    o = k
    if BK:
        while o > 6 and y[o - 1] > b + BK * (h - b): o -= 1
    on = (t[o - 1] + t[o]) / 2
    if t[-1] - t[k] < TAIL:
        return 'insufficient_data', None
    q = sorted(y[k:])
    F = sorted(y[-3:])[1]
    if F - b < SPIKE * (q[-3] - b):
        return 'spike_recovery', on
    if F - q[len(q) // 2] > RISE * (F - b):
        return 'sustained_rise', on
    return 'step_stable', on
