"""Vibration Trend Classification and Onset Estimation - full (uncompressed) reference model.

Model:  y(t) = b(t) + s(t) + u(t) + e(t)   on the log-amplitude of the *active* readings
  b  baseline regime(s) before the onset
  s  sustained state change (step / rise) or its decaying form (spike)
  u  temporary disturbances (restart transients, operating-level switches, glitches)
  e  observation noise

Decision structure (one order-statistic operator, applied at every candidate onset k):
  hi_k = upper quantile of the pre-onset set  y[:k]   (what the baseline regimes can reach)
  lo_k = low order statistic (2nd smallest, rank grows 1 % of count) of y[k:] (what the new state stays above)
  sustained departure at k  <=>  lo_k - hi_k > DELTA        (state-space separation)
  (a short tail must instead clear a robust pre-onset maximum: rule C)
The earliest admissible k is the detection; the reported onset is backtracked to where the cumulative
excess over hi_k starts to build up.  The post-onset span decides rule C, and the shape of the
post-onset response (peak / final / mid / early levels) decides step_stable / sustained_rise / spike_recovery.
A separate scan finds multi-reading, multi-day elevated runs that recover (spikes without a sustained part).
Restarts (a floor reading or a long gap before an active reading) explain short elevations below TRMAX:
restart transients are neither spikes nor rule-C tails.
"""
import math
from bisect import insort, bisect_left, bisect_right

# ---- parameters (dimensionless: ratios, counts and days from the brief) ----
ABS = 0.2         # floor readings are absolutely low (public: 0.02-0.12; baselines >= 0.25)
G_BIG = 10.0      # a value gap this large separates floor from active readings at any level
KN = 500          # one more reading allowed inside the floor gap per KN readings
G_LO = 1.5        # minimal value gap between floor and active readings
RET = 3           # ... or this many returns to the low state (duty cycling)
LOQ = 0.01        # post-onset low order statistic: rank 1 + LOQ * count (second smallest at LOQ=0)
TOPQ = 0.02       # share of the highest pre-onset readings a short tail may ignore (glitches, tails)
GAP_R = 5.0       # days without readings that always mark an inactive period (sampling gaps are shorter)
GAP_F = 6.0       # ... as does a gap this many times the median sampling interval
TRMAX = 0.47      # restart transients stay below +60 %
RS_DAYS = 1.0     # a departure this soon after a restart is a restart transient
QH = 0.80         # pre-onset upper quantile
DELTA = 0.06      # log-margin of the sustained separation
MIN_ACTIVE = 15   # rule A
MIN_SPAN = 14.0   # rule B
PRE_N, PRE_SPAN = 6, 10.0     # confirmed change: readings / days strictly before onset
TAIL_SPAN = 10.0  # post-onset span below this is rule C (brief: <7 is C, >=14 is confirmed)
SPK = 0.18        # log-margin a spike run must clear above hi (x1.2)
SPK_N, SPK_DAYS = 3, 1.0      # multi-reading, multi-day
REC = 0.5         # recovered fraction of the peak elevation that makes a spike
STOPL = 0.01      # onset backtracking stops once the excess falls this far (log) below its best
RN = 1.0          # late growth must also exceed this many pre-onset spreads
R2 = 3.0          # ... or steady growth: both halves of the post period rise by this many spreads
RISE = 0.15 
F_FLOOR=0
F_RS=1
F_BACK=1
F_SPK=1
F_C=1
F_RISE=1
F_TOP=1
F_LOQ=1
F_TAIL=1
F_GAP=1
F_SPK1=1
      # late growth as a fraction of the total elevation that makes a rise


def floor_cut(V):
    """Threshold below which a reading is an inactive floor reading (0 when there is none).
    Candidate separations are value gaps (sorted ratio >= G_LO).  The floor is the topmost gap whose lower
    side is absolutely low (< ABS); failing that, the lowest gap that is very large (>= G_BIG) or recurs
    (>= RET returns to the low state: duty cycling).  A step never returns to its lower state, so a single
    moderate gap between two absolutely active levels is a change, not a floor."""
    n = len(V)
    s = sorted(V)
    g = 1 + n // KN   # with many readings the separating gap may hold a few readings (ramp readings)
    cut = 0.0
    for a, b in zip(s, s[g:]):
        if b >= G_LO * a and a < ABS:
            cut = b
    if not cut:
        cb = [b for a, b in zip(s, s[1:]) if b >= G_LO * a]
        ret = [0] * (len(cb) + 1)   # returns to the low state across each candidate threshold
        for a, b in zip(V, V[1:]):
            if b < a:
                ret[bisect_right(cb, b)] += 1
                ret[bisect_right(cb, a)] -= 1
        c = 0
        for i, b in enumerate(cb):
            c += ret[i]
            a = s[bisect_left(s, b) - 1]
            if b >= G_BIG * a or c >= RET:
                cut = b
                break
    if cut:
        up = [x for x in s if x >= cut]
        for j in (1, 2, 3):  # up to three stragglers (ramp-up / ramp-down readings) above the floor
            if j < len(up) and up[j] / up[j - 1] >= G_LO:
                cut = up[j]
    return cut


def classify(T, V):
    """(label, onset_or_None); never raises (falls back to no_change)."""
    try:
        return _classify(T, V)
    except Exception:
        return 'no_change', None


def _classify(T, V):
    cut = floor_cut(V) if F_FLOOR==0 else (ABS if F_FLOOR==1 else 0)
    d = sorted(b - a for a, b in zip(T, T[1:]))
    gr = min(GAP_R, GAP_F * d[len(d) // 2])   # a gap this long is an inactive period
    t, y, rs = [], [], []   # active times, log values, restart flags
    gap = False             # an inactive (floor) reading since the last active one
    for ti, v in zip(T, V):
        if v < cut:
            gap = True
            continue
        rs.append(F_RS and bool(t) and (gap or (F_GAP and ti - t[-1] > gr)))
        t.append(ti)
        y.append(math.log(v))
        gap = False
    n = len(t)
    if n < MIN_ACTIVE or t[-1] - t[0] < MIN_SPAN:
        return 'insufficient_data', None
    # prefix statistics over y[:k]: hi (upper quantile), top (robust maximum), med
    hi = [0.0] * (n + 1)
    top = [0.0] * (n + 1)
    med = [0.0] * (n + 1)
    p = []
    for k in range(n):
        insort(p, y[k])
        m = k + 1
        hi[m] = p[min(m - 1, int(QH * m))]
        top[m] = p[max(0, m - 2 - int(TOPQ * m))] if F_TOP else p[-1]
        med[m] = p[m // 2]
    # suffix statistics over y[k:]: lo1 (min), lo2 (second smallest)
    lo1 = [0.0] * (n + 1)
    lo2 = [0.0] * (n + 1)
    q = []
    for k in range(n - 1, -1, -1):
        insort(q, y[k])
        lo1[k] = q[0]
        lo2[k] = q[min(len(q) - 1, 1 + int(LOQ * len(q)))] if F_LOQ else q[min(len(q)-1,1)]
    # last restart (reactivation after an inactive period) at or before each reading
    lr = [-1e9] * n
    for i in range(n):
        lr[i] = t[i] if rs[i] else (lr[i - 1] if i else -1e9)

    def admissible(k):
        return k >= PRE_N and t[k - 1] - t[0] >= PRE_SPAN

    end = t[-1]
    onset = None
    for k in range(PRE_N, n - 1):
        if not admissible(k) or y[k] <= hi[k] + DELTA:
            continue
        long_post = n - k >= 7 and end - t[k] >= MIN_SPAN
        if (long_post and lo2[k] > hi[k] + DELTA) or lo1[k] > top[k] + DELTA:
            onset = k
            break

    def mid(k):
        return (t[k - 1] + t[k]) / 2

    def back(k):
        # the departure begins where the cumulative excess over the pre-onset upper quantile builds up
        best = c = 0.0
        j = k
        for i in range(k - 1, PRE_N - 1, -1):
            c += y[i] - hi[k]
            if c > best:
                best, j = c, i
            elif c < best - STOPL:
                break
        return j

    if onset is not None and (end - mid(onset) >= TAIL_SPAN or not F_C):
        k = onset
        o = mid(back(k)) if F_BACK else mid(k)
        b = med[k]
        post = sorted(y[k:])
        m = n - k
        tail = sorted(y[n - max(3, m // 5):])
        F = tail[len(tail) // 2]
        peak = post[-3] if m >= 3 else post[-1]   # robust peak (a spike may be only a few readings)
        if F_SPK1 and F - b < REC * (peak - b) and not (t[k] - lr[k] < RS_DAYS and peak - F < TRMAX):
            return 'spike_recovery', o   # (a decay after a restart is a restart transient, not a spike)
        nz = hi[k] - b
        S = end - t[k]
        def level(a, z):   # median level of the post-onset readings in [a, z] of the post period
            w = sorted(y[i] for i in range(k, n) if t[k] + a * S <= t[i] <= t[k] + z * S)
            if not w:  # a gap covers the window: take the reading nearest to its centre
                c = t[k] + (a + z) / 2 * S
                w = [y[min(range(k, n), key=lambda i: abs(t[i] - c))]]
            return w[len(w) // 2]
        M = level(0.35, 0.65)
        if F_RISE==0 and F - M > RISE*(F-b) or F_RISE and F - M > max(RISE * (F - b), RN * nz) or (F - M > R2 * nz and M - level(0, 0.3) > R2 * nz):
            return 'sustained_rise', o
        return 'step_stable', o

    # spike: a clearly elevated multi-reading, multi-day run that later recovers (not a restart transient)
    work = 0
    for k in (range(PRE_N, n - 1) if F_SPK else ()):
        if not admissible(k) or n - k < 7 or end - t[k] < MIN_SPAN:
            continue
        thr = hi[k] + SPK
        if y[k] <= thr or (y[k - 1] > thr and work > 20 * n):
            continue   # past a work budget, runs are tested from their first reading only (linear time)
        j = k
        while j < n and y[j] > thr:
            j += 1
        work += j - k
        if j - k >= SPK_N and j < n and t[j - 1] - t[k] >= SPK_DAYS:
            run = sorted(y[k:j])
            if t[k] - lr[k] < RS_DAYS and run[len(run) // 2] - med[k] < TRMAX:
                continue   # a restart transient
            rest = sorted(y[j:])
            if rest[len(rest) // 2] - med[k] < REC * (run[len(run) // 2] - med[k]):
                return 'spike_recovery', mid(k)

    if F_C and onset is not None and (t[onset] - lr[onset] >= RS_DAYS or lo1[onset] - med[onset] > TRMAX):
        return 'insufficient_data', None   # rule C: a departure only at the very end
    return 'no_change', None
