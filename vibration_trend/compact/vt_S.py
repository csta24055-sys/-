"""S: crude fixed-baseline detector in raw ratio space (mirror of S/main.py)."""
B0, R, W = 4, 1.2, 3


def classify(T, V):
    P = [(a, v) for a, v in zip(T, V) if v > .2] or [(0, 0)]
    t, y = zip(*P)
    n = len(y)
    if not (n > 14 and t[-1] - t[0] >= 14):
        return 'insufficient_data', None
    b = sorted(y[:6])[B0]               # baseline high: 5th of the first 6 active readings
    for k in range(6, n - 1):
        if min(y[k:k + W]) > b * R:     # first 3-reading run 20 % above it
            o = k
            while y[o - 1] > b:         # onset: walk back to the last reading at baseline
                o -= 1
            F = y[-1]
            if t[-1] - t[k] < 7:
                return 'insufficient_data', None        # rule C: departure only at the end
            if F < (b + sorted(y[k:])[-3]) / 2:
                return 'spike_recovery', t[o]           # end fell below half the peak
            if F > max(y[k:(k + n) // 2]):
                return 'sustained_rise', t[o]           # end above all of the first half of the change
            return 'step_stable', t[o]
    return 'no_change', None
