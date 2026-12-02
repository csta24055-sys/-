"""M: one forward scan with a prefix 80 % quantile, raw ratio space (mirror of M/main.py).
active = v >= 0.2; restart = first active reading after a floor reading or a >5 d gap.
Candidate onset k (>= 10 d of data before it): y[k] > 1.06 h (h = 80 % quantile of y[:k]),
not a restart transient (within 1 d of a restart and below 1.6 h), and either
  sustained: min(y[k:]) > 1.06 h        or   spike run: min(y[k:k+3]) > 1.2 h.
Onset: walk back while the reading is above h.  Tail shorter than 7 d -> rule C if sustained.
End level F (median of last 3) below the midpoint of prefix median and post peak -> spike;
F above every reading of the first half of the change -> rise; else step."""
from bisect import insort


def classify(T, V):
    t, y, r = [], [], []
    g = 0
    L = -9
    for a, v in zip(T, V):
        if v < .2:
            g = 1
            continue
        if t and (g or a - t[-1] > 5):
            L = a
        r.append(L); t.append(a); y.append(v); g = 0
    n = len(y)
    if not (n > 14 and t[-1] - t[0] >= 14):
        return 'insufficient_data', None
    p = sorted(y[:6])
    for k in range(6, n - 1):
        h = p[k * 4 // 5]
        if t[k - 1] - t[0] >= 10 and y[k] > h * 1.06 and (t[k] - r[k] >= 1 or y[k] > h * 1.6) \
                and ((s := min(y[k:]) > h * 1.06) or min(y[k:k + 3]) > h * 1.2):
            o = k
            while y[o - 1] > h:
                o -= 1
            F = sorted(y[-3:])[1]
            if t[-1] - t[k] < 7:
                return ('insufficient_data' if s else 'no_change'), None
            if F < (p[k // 2] + sorted(y[k:] + [0, 0])[-3]) / 2:
                return 'spike_recovery', t[o]
            if F > max(y[k:(k + n) // 2]):
                return 'sustained_rise', t[o]
            return 'step_stable', t[o]
        insort(p, y[k])
    return 'no_change', None
