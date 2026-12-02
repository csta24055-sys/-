"""S ablation family (raw ratio space, prefix 80 % quantile)."""
from bisect import insort
R = 1.2; RD = 1.06; QH = 0.8
T10 = 1; SUS = 1; BK = 1; C = 1; SPK = 1; RISE = 1; FL = 0; Y0 = 0


def classify(T, V):
    P = [(a, v) for a, v in zip(T, V) if v > .2] or [(0, 0)]
    t, y = zip(*P)
    n = len(y)
    if not (n > 14 and t[-1] - t[0] >= 14):
        return 'insufficient_data', None
    p = sorted(y[:6])
    for k in range(6, n - 1):
        h = p[int(QH * k)]
        if (not T10 or t[k - 1] - t[0] >= 10) and y[k] > h * RD and (SUS and min(y[k:]) > h * RD or min(y[k:k + 3]) > h * R):
            o = k
            if BK:
                while y[o - 1] > h:
                    o -= 1
            F = sorted(y[-3:])[1] if FL else y[-1]
            if C and t[-1] - t[k] < 7:
                return 'insufficient_data', None
            if SPK and F < (p[k // 2] + sorted(y[k:])[-3]) / 2:
                return 'spike_recovery', t[o]
            if RISE and F > max(y[k:(k + n) // 2]):
                return 'sustained_rise', t[o]
            return 'step_stable', t[o]
        insort(p, y[k])
    return 'no_change', None
