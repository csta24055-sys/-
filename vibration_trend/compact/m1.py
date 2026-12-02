"""M experiments: simplified merged scan."""
from math import log
from bisect import insort
ABS, QH, D, SPK, REC, TAIL, RISE = 0.2, 0.8, 0.06, 0.18, 0.5, 7.0, 0.15
TOPQ = 0.02
LO1 = 0      # 1: sustained test with suffix min instead of 2nd smallest
CTOP = 1     # C-tail test against robust prefix max (0: none)
RS = 1       # restart handling
RUN = 1      # 1: full run; 0: 3 readings
MIDM = 0     # 1: M = median of post (index), 0: time window
BK = 1
BMED = 1
GAP = 5.0
RQ = 0.8


def classify(T, V):
    try:
        return _c(T, V)
    except Exception:
        return 'no_change', None


def _c(T, V):
    t, y, lr = [], [], []
    g = 0; last = -1e9
    for a, v in zip(T, V):
        if v < ABS:
            g = 1; continue
        if t and (g or a - t[-1] > GAP):
            last = a
        lr.append(last); t.append(a); y.append(log(v)); g = 0
    n = len(t)
    if n < 15 or t[-1] - t[0] < 14:
        return 'insufficient_data', None
    md, hi, top, p = [0] * n, [0] * n, [0] * n, []
    for k in range(n):
        if p:
            md[k], hi[k], top[k] = p[k // 2], p[int(QH * k)], p[max(0, k - 2 - int(TOPQ * k))]
        insort(p, y[k])
    lo, l1, q = [0] * n, [0] * n, []
    for k in range(n - 1, -1, -1):
        insort(q, y[k])
        lo[k], l1[k] = q[min(1 - LO1, len(q) - 1)], q[0]
    end = t[-1]
    for k in range(6, n - 1):
        h = hi[k] + D
        if t[k - 1] - t[0] < 10 or y[k] <= h or RS and t[k] - lr[k] < 1 and y[k] - hi[k] < .47:
            continue
        lng = n - k >= 7 and end - t[k] >= 14
        sus = lng and lo[k] > h or CTOP and l1[k] > top[k] + D
        if RUN:
            j = k
            while j < n and y[j] > hi[k] + SPK:
                j += 1
            spk = j - k > 2 and j < n
        else:
            spk = k + 3 < n and min(y[k:k + 3]) > hi[k] + SPK
        if sus or lng and spk:
            break
    else:
        return 'no_change', None
    o, c, best = k, 0, 0
    for i in (range(k - 1, 5, -1) if BK else ()):
        c += y[i] - hi[k]
        if c > best:
            best, o = c, i
        elif c < best - .01:
            break
    on = (t[o - 1] + t[o]) / 2
    if end - (t[k - 1] + t[k]) / 2 < TAIL:
        return ('insufficient_data', None) if sus else ('no_change', None)
    b = md[k] if BMED else hi[k]
    po = sorted(y[k:])
    P = po[-3]
    F = sorted(y[-3:])[1]
    if F - b < REC * (P - b):
        return 'spike_recovery', on
    if MIDM == 2:
        M = RQ * F + 1; F = F + sum(x < F for x in y[k:]) / (n - k)
    elif MIDM == 3:
        w = sorted(y[k + (n - k) // 3:n - (n - k) // 3]); M = w[len(w) // 2]
    elif MIDM:
        M = po[len(po) // 2]
    else:
        S = end - t[k]
        w = sorted(y[i] for i in range(k, n) if t[k] + .35 * S <= t[i] <= t[k] + .65 * S) or [y[(k + n) // 2]]
        M = w[len(w) // 2]
    if F - M > RISE * (F - b):
        return 'sustained_rise', on
    return 'step_stable', on
