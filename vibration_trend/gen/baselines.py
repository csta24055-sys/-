"""Reference baselines for the algorithm comparison (evaluate with gen/evaluate.py --fn NAME).

All three share the same simple front end (floor readings = values below 20 % of the median; rules A/B on
the rest) and the same shape read-out after a change point is found; they differ in the change detector:
  cusum    - one-sided CUSUM on log values, robust z-scores (median / MAD of the first third)
  lsq      - least-squares single change point (max between-segment contrast), median levels
  persist  - persistence window: end level vs start level, onset = first sustained window above the start level
"""
import math

CH = ('sustained_rise', 'step_stable', 'spike_recovery')


def _med(a):
    a = sorted(a)
    return a[len(a) // 2] if a else 0.0


def _front(T, V):
    m = _med(V)
    A = [(t, math.log(v)) for t, v in zip(T, V) if v >= 0.2 * m]
    if len(A) < 15 or A[-1][0] - A[0][0] < 14:
        return None
    return [a[0] for a in A], [a[1] for a in A]


def _shape(t, y, k):
    """label for a change at active index k (rule C when the post-onset period is short)"""
    n = len(y)
    o = (t[k - 1] + t[k]) / 2
    if t[-1] - o < 7 or n - k < 3:
        return 'insufficient_data', None
    b = _med(y[:k])
    post = sorted(y[k:])
    peak = post[int(0.9 * (len(post) - 1))]
    F = _med(y[n - max(3, (n - k) // 5):])
    S = t[-1] - t[k]
    M = _med([y[i] for i in range(k, n) if t[k] + 0.35 * S <= t[i] <= t[k] + 0.65 * S] or [y[(k + n) // 2]])
    if F - b < 0.5 * (peak - b):
        return 'spike_recovery', o
    if F - M > 0.2 * (F - b):
        return 'sustained_rise', o
    return 'step_stable', o


def _scale(y):
    m = _med(y)
    return max(1.4826 * _med([abs(v - m) for v in y]), 0.01)


def cusum(T, V):
    f = _front(T, V)
    if not f:
        return 'insufficient_data', None
    t, y = f
    n = len(y)
    ref = y[:max(6, n // 3)]
    mu, sd = _med(ref), _scale(ref)
    S, last0 = 0.0, 0
    for i in range(n):
        S = max(0.0, S + (y[i] - mu) / sd - 0.5)
        if S == 0:
            last0 = i + 1
        elif S > 6 and last0 >= 6:
            return _shape(t, y, last0)
    return 'no_change', None


def lsq(T, V):
    f = _front(T, V)
    if not f:
        return 'insufficient_data', None
    t, y = f
    n = len(y)
    c = [0.0]
    for v in y:
        c.append(c[-1] + v)
    best, kb = 0.0, None
    for k in range(6, n - 1):
        d = (c[n] - c[k]) / (n - k) - c[k] / k
        g = d * d * k * (n - k) / n
        if d > 0 and g > best:
            best, kb = g, k
    if kb is None:
        return 'no_change', None
    sd = _scale([y[i] - y[i - 1] for i in range(1, kb)] or [0.0]) / math.sqrt(2)
    lift = _med(y[kb:]) - _med(y[:kb])
    peak = sorted(y[kb:])[int(0.9 * (n - kb - 1))] - _med(y[:kb])
    if max(lift, peak) > max(0.1, 4 * sd):
        return _shape(t, y, kb)
    return 'no_change', None


def persist(T, V):
    f = _front(T, V)
    if not f:
        return 'insufficient_data', None
    t, y = f
    n = len(y)
    q = max(6, n // 4)
    start = _med(y[:q])
    thr = start + max(0.1, 3 * _scale(y[:q]))
    W = 5
    for k in range(6, n - 1):
        w = y[k:k + W]
        if len(w) >= 2 and min(w) > thr:
            return _shape(t, y, k)
    return 'no_change', None
