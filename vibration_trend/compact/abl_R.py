"""R: single merged scan on log-amplitudes of active readings (mirror of R/main.py).
active = v >= 0.2; restart = first active reading after a floor reading or a >5 d gap.
For each candidate onset k (>= 6 readings and >= 10 d before it), with prefix order statistics of y[:k]
(hi = 80 % quantile, top = robust max) and suffix order statistics of y[k:] (lo = 2nd smallest, l1 = min),
a departure is
  sustained : lo > hi + D (post >= 7 readings and >= 14 d)  or  l1 > top + D (any post: rule-C tail)
  spike run : 3 consecutive readings above hi + SPK (post >= 7 readings and >= 14 d)
unless it is a restart transient (within 1 d of a restart and < hi + 0.47).
Onset = backtracked cumulative excess over hi.  Post-onset shape: tail < 7 d -> rule C (if sustained);
final level F (median of last 3) below half the post peak above the prefix median -> spike;
F above the 2nd largest reading of the first half of the change -> rise; else step."""
from math import log
from bisect import insort
A_RS=A_BK=A_SP=A_C=A_TL=A_LNG=A_ABS=A_T10=1
ABS, GAP, QH, D, TOPQ, SPK, TR, RSD, TAIL, STOP = 0.2, 5.0, 0.8, 0.06, 0.02, 0.18, 0.47, 1.0, 7.0, 0.01


def classify(T, V):
    try:
        return _c(T, V)
    except Exception:
        return 'no_change', None


def _c(T, V):
    t, y, lr = [], [], []
    g = 0
    last = -1e9
    for a, v in zip(T, V):
        if A_ABS and v < ABS:
            g = 1
            continue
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
        lo[k], l1[k] = q[min(1, len(q) - 1)], q[0]
    end = t[-1]
    for k in range(6, n - 1):
        h = hi[k] + D
        if A_T10 and t[k - 1] - t[0] < 10 or y[k] <= h or A_RS and t[k] - lr[k] < RSD and y[k] - hi[k] < TR:
            continue
        lng = n - k >= 7 and end - t[k] >= 14
        sus = (lng or not A_LNG) and lo[k] > h or A_C and l1[k] > top[k] + D
        if sus or A_SP and lng and min(y[k:k + 3]) > hi[k] + SPK:
            break
    else:
        return 'no_change', None
    o, c, best = k, 0, 0
    for i in (range(k - 1, 5, -1) if A_BK else ()):
        c += y[i] - hi[k]
        if c > best:
            best, o = c, i
        elif c < best - STOP:
            break
    on = (t[o - 1] + t[o]) / 2
    if A_TL and end - (t[k - 1] + t[k]) / 2 < TAIL:
        return ('insufficient_data', None) if sus else ('no_change', None)
    b = md[k]
    F = sorted(y[-3:])[1]
    if F - b < (sorted(y[k:])[-3:][0] - b) / 2:
        return 'spike_recovery', on
    if F > sorted(y[k:(k + n) // 2])[-2:][0]:
        return 'sustained_rise', on
    return 'step_stable', on
