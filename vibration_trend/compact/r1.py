"""R1: merged single-scan model (readable)."""
from math import log
from bisect import insort
ABS = 0.2; GAP = 5.0; GF = 6.0
QH = 0.8; D = 0.06; TOPQ = 0.02; SPK = 0.18; REC = 0.5; TR = 0.47; RSD = 1.0
TAIL = 10.0; RISE = 0.15; RN = 1.0
MERGE = 1   # 1: spike test merged into the onset scan
BACK = 1
STOP = 0.01

def classify(T, V):
    try:
        return _c(T, V)
    except Exception:
        return 'no_change', None

def _c(T, V):
    d = sorted(b - a for a, b in zip(T, T[1:]))
    gr = min(GAP, GF * d[len(d) // 2])
    t, y, lr = [], [], []
    g = 0; last = -1e9
    for a, v in zip(T, V):
        if v < ABS:
            g = 1; continue
        if t and (g or a - t[-1] > gr):
            last = a
        lr.append(last); t.append(a); y.append(log(v)); g = 0
    n = len(t)
    if n < 15 or t[-1] - t[0] < 14:
        return 'insufficient_data', None
    hi = [0] * n; top = [0] * n; p = []
    for k in range(n):
        hi[k] = p[int(QH * k)] if p else 0
        top[k] = p[max(0, k - 2 - int(TOPQ * k))] if p else 0
        insort(p, y[k])
    lo = [0] * n; l1 = [0] * n; q = []
    for k in range(n - 1, -1, -1):
        insort(q, y[k]); lo[k] = q[min(1, len(q) - 1)]; l1[k] = q[0]
    end = t[-1]
    for k in range(6, n - 1):
        h = hi[k] + D
        if t[k - 1] - t[0] < 10 or y[k] <= h or t[k] - lr[k] < RSD and y[k] - hi[k] < TR:
            continue
        lng = n - k >= 7 and end - t[k] >= 14
        sus = (lng and lo[k] > h) or l1[k] > top[k] + D
        j = k
        while j < n and y[j] > hi[k] + SPK:
            j += 1
        spk = MERGE and lng and j - k > 2 and j < n and t[j - 1] - t[k] >= 1 \

        if sus or spk:
            break
    else:
        return 'no_change', None
    o = k
    if BACK:
        c = b = 0
        for i in range(k - 1, 5, -1):
            c += y[i] - hi[k]
            if c > b: b, o = c, i
            elif c < b - STOP: break
    on = (t[o - 1] + t[o]) / 2
    if end - (t[k - 1] + t[k]) / 2 < TAIL:
        return ('insufficient_data', None) if sus else ('no_change', None)
    b = hi[k]
    post = sorted(y[k:]); m = n - k
    tl = sorted(y[n - max(3, m // 5):]); F = tl[len(tl) // 2]
    P = post[-3]
    if F - b < REC * (P - b):
        return 'spike_recovery', on
    S = end - t[k]
    w = sorted(y[i] for i in range(k, n) if t[i] >= t[k] + .35 * S and t[i] <= t[k] + .65 * S) or [y[(k + n) // 2]]
    M = w[len(w) // 2]
    if F - M > RISE * (F - b):
        return 'sustained_rise', on
    return 'step_stable', on
