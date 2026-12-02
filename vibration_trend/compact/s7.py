"""S experiments 7 (s6 + suffix-min sustained test): prefix 80 % quantile (insort) in raw ratio space."""
from bisect import insort
R = 1.2; RD = 1.06; QH = 0.8; W = 3
T10 = 0     # require 10 d before candidate
SPB = 0     # spike midpoint base: 0 h, 1 prefix median
FL = 0
LOG = 0


def classify(T, V):
    P = [(a, v) for a, v in zip(T, V) if v > .2] or [(0, 0)]
    t, y = zip(*P)
    n = len(y)
    if not (n > 14 and t[-1] - t[0] >= 14):
        return 'insufficient_data', None
    p = sorted(y[:6])
    for k in range(6, n - 1):
        h = p[int(QH * k)]
        if (not T10 or t[k - 1] - t[0] >= 10) and y[k] > h * RD and (min(y[k:]) > h * RD or min(y[k:k + W]) > h * R):
            o = k
            while y[o - 1] > h:
                o -= 1
            F = sorted(y[-3:])[1] if FL else y[-1]
            if t[-1] - t[k] < 7:
                return 'insufficient_data', None
            if F < ((p[k // 2] if SPB else h) + sorted(y[k:])[-3]) / 2:
                return 'spike_recovery', t[o]
            if F > max(y[k:(k + n) // 2]):
                return 'sustained_rise', t[o]
            return 'step_stable', t[o]
        insort(p, y[k])
    return 'no_change', None
