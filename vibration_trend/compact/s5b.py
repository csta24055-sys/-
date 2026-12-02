"""S experiments 5: ultra-crude, raw-ratio space (mirrors a ~260 B program)."""
K0 = 6; QB = 4; R = 1.2; W = 3
RISE = 1    # rise test F > max(first half of post)
BK = 1      # walk back while y[o-1] > s[BKI]
BKI = 3
C = 1       # rule C
FL = 1      # F = median of last 3 (else last)
SPX = 0     # spike: 0 F<h, 1 F<(h+P)/2 (P 3rd largest overall)
LOOPEND = 2


def classify(T, V):
    P = [(a, v) for a, v in zip(T, V) if v > .2] or [(0, 0)]
    t, y = zip(*P)
    n = len(y)
    if not (n > 14 and t[-1] - t[0] >= 14):
        return 'insufficient_data', None
    s = sorted(y[:K0]); h = s[QB] * R
    for k in range(6, n - LOOPEND):
        if min(y[k:k + W]) > h:
            o = k
            if BK:
                while y[o - 1] > s[BKI]: o -= 1
            F = sorted(y[-3:])[1] if FL else y[-1]
            if C and t[-1] - t[k] < 7:
                return 'insufficient_data', None
            if F < (h if not SPX else (h + sorted(y)[-3]) / 2 if SPX == 1 else (s[BKI] + sorted(y[k:])[-3]) / 2 if SPX == 2 else (h + max(y[k:k + 3])) / 2):
                return 'spike_recovery', t[o]
            if RISE and F > max(y[k:(k + n) // 2]):
                return 'sustained_rise', t[o]
            return 'step_stable', t[o]
    return 'no_change', None
