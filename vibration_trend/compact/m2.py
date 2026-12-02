"""M experiments: s7 + optional restart skip / C restart exclusion / robust C top."""
from bisect import insort
R = 1.2; RD = 1.06; QH = 0.8
RS = 0      # restart skip (floor or >5 d gap before; within 1 d; below x1.6)
CTOP = 0    # C tail must clear 2nd largest of prefix
FL = 1
RT = 0
RQ = 0.07
BKM = 0
ST = 0.01


def classify(T, V):
    t, y, r = [], [], []
    g = 0; L = -99
    for a, v in zip(T, V):
        if v < .2:
            g = 1; continue
        if t and (g or a - t[-1] > 5):
            L = a
        r.append(L); t.append(a); y.append(v); g = 0
    n = len(y)
    if not (n > 14 and t[-1] - t[0] >= 14):
        return 'insufficient_data', None
    p = sorted(y[:6])
    for k in range(6, n - 1):
        h = p[int(QH * k)]
        if t[k - 1] - t[0] >= 10 and y[k] > h * RD and not (RS and t[k] - r[k] < 1 and y[k] < h * 1.6) \
                and (min(y[k:]) > h * RD or min(y[k:k + 3]) > h * R):
            o = k
            if BKM:
                c = b = 0
                for i in range(k - 1, 5, -1):
                    c += y[i] / h - 1
                    if c > b: b, o = c, i
                    elif c < b - ST: break
            else:
                while y[o - 1] > h:
                    o -= 1
            F = sorted(y[-3:])[1] if FL else y[-1]
            if t[-1] - t[k] < 7:
                if CTOP and min(y[k:]) < p[-2] * RD:
                    return 'no_change', None
                return ('insufficient_data', None) if min(y[k:]) > h * RD else ('no_change', None)
            if F < (p[k // 2] + sorted(y[k:])[-3]) / 2:
                return 'spike_recovery', t[o]
            q = sorted(y[k:])
            if (F > max(y[k:(k + n) // 2])) if RT == 0 else (F > sorted(y[k:(k + n) // 2])[-2]) if RT == 1 else (F - q[len(q) // 2] > RQ * (F - p[k // 2])):
                return 'sustained_rise', t[o]
            return 'step_stable', t[o]
        insort(p, y[k])
    return 'no_change', None
