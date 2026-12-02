"""R: single merged scan on log-amplitudes of active readings.
active = v >= 0.2; restart = first active reading after a floor reading or a >5 d gap.
For each candidate onset k (>=6 readings, >=10 d before), with prefix order statistics of y[:k]
(hi = 80 % quantile, md = median, top = robust max) and suffix order statistics of y[k:]
(lo = 2nd smallest, l1 = min), a departure is
  sustained : lo > hi + D (long post) or l1 > top + D (any post, rule-C tail)
  spike run : >= 3 consecutive readings above hi + SPK that end before the series does
unless it is a restart transient (within 1 d of a restart and < +60 %).
Onset = backtracked cumulative excess over hi.  Post-onset shape: short tail -> rule C;
final level F recovered below half the peak -> spike; F - mid-level M large -> rise; else step."""
from math import log
from bisect import insort
ABS, GAP, QH, D, TOPQ, SPK, REC, TR, RSD = 0.2, 5.0, 0.8, 0.06, 0.02, 0.18, 0.5, 0.47, 1.0
RT = 2
BH = 0
TAIL, RISE, RN, R2, STOP = 7.0, 0.15, 1.0, 3.0, 0.01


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
        if v < ABS:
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
        if t[k - 1] - t[0] < 10 or y[k] <= h or t[k] - lr[k] < RSD and y[k] - hi[k] < TR:
            continue
        lng = n - k >= 7 and end - t[k] >= 14
        sus = lng and lo[k] > h or l1[k] > top[k] + D
        j = k
        while j < n and y[j] > hi[k] + SPK:
            j += 1
        if sus or lng and j - k > 2 and j < n:
            break
    else:
        return 'no_change', None
    o, c, best = k, 0, 0
    for i in range(k - 1, 5, -1):
        c += y[i] - hi[k]
        if c > best:
            best, o = c, i
        elif c < best - STOP:
            break
    on = (t[o - 1] + t[o]) / 2
    if end - (t[k - 1] + t[k]) / 2 < TAIL:
        return ('insufficient_data', None) if sus else ('no_change', None)
    b = hi[k] if BH else md[k]
    P = sorted(y[k:])[-3:][0]
    F = sorted(y[-3:])[1]
    if F - b < REC * (P - b):
        return 'spike_recovery', on
    S = end - t[k]

    def lev(a, z):
        w = sorted(y[i] for i in range(k, n) if t[k] + a * S <= t[i] <= t[k] + z * S) or [y[(k + n) // 2]]
        return w[len(w) // 2]
    M = lev(.35, .65)
    nz = hi[k] - b
    if RT == 1 and F > max(y[k:(k + n) // 2]) or RT == 2 and F > sorted(y[k:(k + n) // 2])[-2] or RT == 3 and F - M > RISE * (F - b) or RT == 0 and (F - M > RISE * (F - b) or F - M > R2 * nz and M - lev(0, .3) > R2 * nz):
        return 'sustained_rise', on
    return 'step_stable', on
