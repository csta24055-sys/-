"""S2: S plus the sustained suffix-min test (mirror of S2/main.py): departure = y[k] > 1.06 h and
(min(y[k:]) > 1.06 h or 3-run above 1.2 h), raw ratio space.
active = v > 0.2; A/B on active readings.  Scan k (>= 10 d of data before it) with h = 80 % quantile
of y[:k] (kept sorted with insort): first run of 3 readings above 1.1 h is the departure.
Onset: walk back while the reading is above h.  Tail < 7 d -> rule C.  End reading below the
midpoint of prefix median and post peak -> spike; above all of the first half of the change -> rise;
else step.  No restart, floor-gap or sustained-separation logic."""
from bisect import insort


def classify(T, V):
    t, y = zip(*([(a, b) for a, b in zip(T, V) if b > .2] or [(0, 0)]))
    n = len(y)
    if not (n > 14 and t[-1] - t[0] >= 14):
        return 'insufficient_data', None
    p = sorted(y[:6])
    for k in range(6, n - 1):
        h = p[k * 4 // 5]
        if t[k - 1] - t[0] >= 10 and y[k] > h * 1.06 and (min(y[k:]) > h * 1.06 or min(y[k:k + 3]) > h * 1.2):
            o = k
            F = y[-1]
            while y[o - 1] > h:
                o -= 1
            if t[-1] - t[k] < 7:
                return 'insufficient_data', None
            if F < (p[k // 2] + sorted(y[k:] + (0, 0))[-3]) / 2:
                return 'spike_recovery', t[o]
            if F > max(y[k:(k + n) // 2]):
                return 'sustained_rise', t[o]
            return 'step_stable', t[o]
        insort(p, y[k])
    return 'no_change', None
