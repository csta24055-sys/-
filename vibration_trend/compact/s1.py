"""S experiments: one prefix quantile + suffix min, minimal shape logic."""
from math import log
from bisect import insort
QH, D, SPK, REC, RISE, TAIL = 0.8, 0.06, 0.18, 0.5, 0.07, 7.0
BK = 1        # 0 none, 1 cumsum w/ stop, 2 walk back while above md, 3 while above hi
STOP = 0.01
RS = 0
LF = 0
TOPC = 0
GP = 99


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
    m = []; z = 99
    for x in y[::-1]:
        z = min(z, x); m += [z]
    m = m[::-1]
    p = sorted(y[:6])
    for k in range(6, n - 1):
        h = p[int(QH * k)]
        if t[k - 1] - t[0] >= 10 and y[k] > h + D and (m[k] > h + D or min(y[k:k + 3]) > h + SPK):
            break
        insort(p, y[k])
    else:
        return 'no_change', None
    o = k
    if BK == 1:
        c = b = 0
        for i in range(k - 1, 5, -1):
            c += y[i] - h
            if c > b: b, o = c, i
            elif c < b - STOP: break
    elif BK == 2:
        while o > 6 and y[o - 1] > p[k // 2]: o -= 1
    elif BK == 3:
        while o > 6 and y[o - 1] > h: o -= 1
    on = (t[o - 1] + t[o]) / 2
    b = p[k // 2]
    po = sorted(y[k:])
    F = sorted(y[-3:])[1]
    if t[-1] - t[k] < TAIL:
        lf = max([a for a, v in zip(T, V) if v <= .2] + [-1])
        if LF and (lf > t[k - 1] or t[k] - t[k - 1] > GP):
            return 'no_change', None
        if TOPC and m[k] <= p[-2] + D:
            return 'no_change', None
        return ('insufficient_data', None) if m[k] > h + D else ('no_change', None)
    if F - b < REC * (po[-3] - b):
        return 'spike_recovery', on
    if F - po[len(po) // 2] > RISE * (F - b):
        return 'sustained_rise', on
    return 'step_stable', on
