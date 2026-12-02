"""Vibration Trend Classification and Onset Estimation - full (uncompressed) reference model.

Model:  y(t) = b(t) + s(t) + u(t) + e(t)   on the log-amplitude of the *active* readings
  b  baseline regime(s) before the onset
  s  sustained state change (step / rise) or its decaying form (spike)
  u  temporary disturbances (restart transients, operating-level switches, glitches)
  e  observation noise

Decision structure (one order-statistic operator, applied at every candidate onset k):
  hi_k = upper quantile of the pre-onset set  y[:k]   (what the baseline regimes can reach)
  lo_k = second-smallest of the post-onset set y[k:]  (what the new state never falls below)
  sustained departure at k  <=>  lo_k - hi_k > DELTA        (state-space separation)
The earliest admissible k is the onset.  Its post-onset span decides rule C, and the shape of the
post-onset response (peak / final / mid levels - the "participation" of step, ramp and decay modes)
decides step_stable / sustained_rise / spike_recovery.
"""
import math
from bisect import insort

# ---- parameters (dimensionless: ratios, counts and days from the brief) ----
G_HI = 3.0        # a value gap this large always separates inactive floor from active readings
G_LO = 1.5        # a smaller gap separates them only when the low state recurs (duty cycling)
RET = 3           # ... at least this many returns to the low state
QH = 0.80         # pre-onset upper quantile
DELTA = 0.06      # log-margin of the sustained separation
MIN_ACTIVE = 15   # rule A
MIN_SPAN = 14.0   # rule B
PRE_N, PRE_SPAN = 6, 10.0     # confirmed change: readings / days strictly before onset
TAIL_SPAN = 10.0  # post-onset span below this is rule C (brief: <7 is C, >=14 is confirmed)
SPK = 0.26        # log-margin a spike run must clear above hi (x1.3)
SPK_N, SPK_DAYS = 3, 1.5      # multi-reading, multi-day
REC = 0.5         # recovered fraction of the peak elevation that makes a spike
RISE = 0.2        # late growth as a fraction of the total elevation that makes a rise


def floor_cut(V):
    """Threshold below which a reading is an inactive floor reading (0 when there is none)."""
    n = len(V)
    s = sorted(V)
    cut = 0.0
    for a, b in zip(s, s[1:]):
        r = b / a
        if r >= G_LO:
            ret = sum(1 for i in range(1, n) if V[i] < b <= V[i - 1])
            if r >= G_HI or ret >= RET:
                cut = b
                break
    if cut:
        up = [x for x in s if x >= cut]
        for j in (1, 2, 3):  # up to three stragglers (ramp-up / ramp-down readings) above the floor
            if j < len(up) and up[j] / up[j - 1] >= G_LO:
                cut = up[j]
    return cut


def classify(T, V):
    cut = floor_cut(V)
    A = [(t, math.log(v)) for t, v in zip(T, V) if v >= cut]
    n = len(A)
    if n < MIN_ACTIVE or A[-1][0] - A[0][0] < MIN_SPAN:
        return 'insufficient_data', None
    t = [a[0] for a in A]
    y = [a[1] for a in A]
    # prefix statistics: hi[k], top2[k] (second largest), med[k] over y[:k]
    hi = [0.0] * (n + 1)
    top2 = [0.0] * (n + 1)
    med = [0.0] * (n + 1)
    p = []
    for k in range(n):
        insort(p, y[k])
        hi[k + 1] = p[int(QH * (k + 1))] if int(QH * (k + 1)) < k + 1 else p[-1]
        top2[k + 1] = p[-2] if k else p[-1]
        med[k + 1] = p[(k + 1) // 2]
    # suffix statistics: lo1[k] (min), lo2[k] (second smallest) over y[k:]
    lo1 = [0.0] * (n + 1)
    lo2 = [0.0] * (n + 1)
    q = []
    for k in range(n - 1, -1, -1):
        insort(q, y[k])
        lo1[k] = q[0]
        lo2[k] = q[1] if len(q) > 1 else q[0]

    def admissible(k):
        return k >= PRE_N and t[k - 1] - t[0] >= PRE_SPAN

    end = t[-1]
    onset = None
    for k in range(PRE_N, n - 1):
        if not admissible(k) or y[k] <= hi[k] + DELTA:
            continue
        long_post = n - k >= 7 and end - t[k] >= MIN_SPAN
        if (long_post and lo2[k] > hi[k] + DELTA) or lo1[k] > top2[k] + DELTA:
            onset = k
            break

    def mid(k):
        return (t[k - 1] + t[k]) / 2

    if onset is not None and end - mid(onset) >= TAIL_SPAN:
        k = onset
        b = med[k]
        post = sorted(y[k:])
        m = n - k
        tail = sorted(y[n - max(3, m // 5):])
        F = tail[len(tail) // 2]
        peak = post[int(0.85 * m)]
        if F - b < REC * (peak - b):
            return 'spike_recovery', mid(k)
        S = end - t[k]
        w = [y[i] for i in range(k, n) if t[k] + 0.35 * S <= t[i] <= t[k] + 0.65 * S]
        if not w:  # a gap covers the middle: take the reading nearest to the midpoint
            i = min(range(k, n), key=lambda i: abs(t[i] - t[k] - S / 2))
            w = [y[i]]
        w.sort()
        M = w[len(w) // 2]
        if F - M > RISE * (F - b):
            return 'sustained_rise', mid(k)
        return 'step_stable', mid(k)

    # spike: a clearly elevated multi-reading, multi-day run that later recovers
    for k in range(PRE_N, n - 1):
        if not admissible(k) or n - k < 7 or end - t[k] < MIN_SPAN:
            continue
        thr = hi[k] + SPK
        j = k
        while j < n and y[j] > thr:
            j += 1
        if j - k >= SPK_N and j < n and t[j - 1] - t[k] >= SPK_DAYS:
            run = sorted(y[k:j])
            rest = sorted(y[j:])
            if rest[len(rest) // 2] - med[k] < REC * (run[len(run) // 2] - med[k]):
                return 'spike_recovery', mid(k)

    if onset is not None:
        return 'insufficient_data', None
    return 'no_change', None
