"""Seeded synthetic generator for the vibration-trend brief.

make_case(seed) -> dict(timestamps, values, label, onset, meta)

Ground truth is by construction: the label is chosen first, the series is built for it, and the
brief's counting rules (A, B, C, confirmed-change constraints, excluded ambiguous band) are checked on
the generated readings; an attempt that violates them is discarded and redrawn (deterministically).
Log-amplitude model: y = log B + g(t) [state change] + op(t) [operating levels] + tr(t) [restart
transients] + cyc(t) [daily/weekly] + e(t) [AR(1) heavy-tailed + white noise]; inactive periods log
floor readings (or nothing), ramp readings sit between floor and active, glitches are single readings.
"""
import math
import random

LABELS = ['sustained_rise', 'step_stable', 'spike_recovery', 'no_change', 'insufficient_data']


def _lu(r, a, b):
    return math.exp(r.uniform(math.log(a), math.log(b)))


def _tz(r, df):
    """unit-variance Student-t draw (heavy tails)"""
    if df is None:
        return r.gauss(0, 1)
    z = r.gauss(0, 1)
    c = r.gammavariate(df / 2, 2.0)
    return z / math.sqrt(c / df) * math.sqrt((df - 2) / df)


def _times(r, H, n, burst, long_gaps):
    """irregular sampling on [0, H] with long gaps and an end burst of `burst` readings in the last 0.1 d"""
    L = sum(b - a for a, b in long_gaps)
    m = max(1e-3, (H - L) / max(n, 2))
    s = r.uniform(0.3, 1.0)
    T = [0.0]
    t = 0.0
    lim = H - 0.1 if burst else H
    while True:
        g = m * math.exp(s * r.gauss(0, 1) - s * s / 2)
        g = min(max(g, 0.004), max(2.5, 3 * m))
        t += g
        for a, b in long_gaps:
            if a <= t < b:
                t = b + r.uniform(0, m)
        if t >= lim:
            break
        T.append(t)
    if burst:
        T += sorted(H - 0.1 + 0.1 * r.random() for _ in range(burst - 1)) + [H]
    else:
        T.append(H)
    return T


def _clean(T, kinds, Y):
    """round times to 4 decimals keeping them strictly increasing; values to 5 significant digits"""
    out_t, out_v, out_k = [], [], []
    for t, k, y in zip(T, kinds, Y):
        t = round(t, 4)
        if out_t and t <= out_t[-1]:
            continue
        v = math.exp(y)
        v = min(max(v, 1e-5), 1e6)
        out_t.append(t)
        out_v.append(float('%.5g' % v))
        out_k.append(k)
    return out_t, out_v, out_k


def make_case(seed):
    r0 = random.Random(seed * 7919 + 17)
    label = LABELS[r0.randrange(5)]
    diff = r0.choices(['easy', 'typical', 'hard'], [0.25, 0.5, 0.25])[0]
    sub = label
    # sub-scenario
    if label == 'step_stable':
        sub = r0.choices(['abrupt', 'ramp', 'overshoot', 'across_inactive'], [0.3, 0.25, 0.2, 0.25])[0]
    elif label == 'sustained_rise':
        sub = r0.choices(['linear', 'accel', 'two_stage', 'slowing'], [0.3, 0.25, 0.2, 0.25])[0]
    elif label == 'spike_recovery':
        sub = r0.choices(['full', 'mostly'], [0.55, 0.45])[0]
    elif label == 'no_change':
        sub = r0.choices(['plain', 'drift', 'shift', 'restart_end', 'regime_return', 'glitch_end', 'oplevels', 'duty'],
                        [0.1, 0.15, 0.12, 0.15, 0.15, 0.1, 0.13, 0.1])[0]
    else:
        sub = r0.choices(['A', 'B_short', 'B_floor', 'B_off', 'C'], [0.28, 0.12, 0.15, 0.1, 0.35])[0]
    for att in range(600):
        if att == 300 and diff == 'hard':
            diff = 'typical'      # combination too rarely feasible: relax the difficulty
        c = _attempt(random.Random(seed * 1000 + att), label, sub, diff)
        if c is not None:
            c['meta']['seed'] = seed
            c['meta']['attempt'] = att
            return c
    raise RuntimeError('no valid case for seed %d' % seed)


def _attempt(r, label, sub, diff):
    eff = []
    meta = {'label': label, 'diff': diff}
    # ---------------- horizon / sampling plan ----------------
    u = r.random()
    if u < 0.80:
        H = r.uniform(70, 92)
    elif u < 0.92:
        H = r.uniform(35, 70)
    else:
        H = r.uniform(92, 300)
    u = r.random()
    if u < 0.80:
        n = r.randint(37, 103)
    elif u < 0.93:
        n = r.randint(104, 600)
    else:
        n = int(_lu(r, 600, 30000))
        eff.append('large_n')
    burst = r.randint(4, 10) if r.random() < 0.85 else 0
    meta['sub'] = sub
    if sub == 'B_short':
        H = r.uniform(3, 13.8)
        n = r.randint(20, 300) if r.random() < 0.9 else int(_lu(r, 300, 30000))
    if sub == 'A':
        if r.random() < 0.5:
            n = r.randint(4, 14)
            burst = min(burst, r.randint(0, 3))
            if burst == 1:
                burst = 0
    if sub == 'C':
        burst = 0 if r.random() < 0.4 else r.randint(2, 5)
    long_gaps = []
    ng = r.choices([0, 1, 2], [0.55, 0.3, 0.15])[0]
    if H < 30:
        ng = 0
    for _ in range(ng):
        Lg = r.uniform(4, 20) if r.random() < 0.8 else r.uniform(25, 70)
        Lg = min(Lg, 0.6 * H)
        a = r.uniform(1, H - Lg - 1)
        long_gaps.append((a, a + Lg))
    long_gaps.sort()
    if long_gaps:
        eff.append('long_gap')
    T = _times(r, H, n, burst, long_gaps)
    if burst:
        eff.append('burst')

    # ---------------- noise level ----------------
    sig = {'easy': r.uniform(0.005, 0.025), 'typical': r.uniform(0.01, 0.06), 'hard': r.uniform(0.03, 0.12)}[diff]
    wfrac = r.uniform(0.0, 0.7)            # share of white (fast) noise
    tau_n = _lu(r, 0.05, 3.0)              # correlation time of the slow part
    df = r.choice([None, 3, 4, 6, 10]) if diff != 'easy' else r.choice([None, 10])
    B = _lu(r, 0.25, 15)
    F = r.uniform(0.02, 0.12)
    F = min(F, B / r.uniform(3, 8))
    min_snr = {'easy': 6.0, 'typical': 3.5, 'hard': 2.2}[diff]

    # ---------------- change / onset ----------------
    t0 = None
    gfun = lambda t: 0.0
    excl = []      # (a, b) windows where no glitch / inactive period / op level may sit
    if label in ('step_stable', 'sustained_rise', 'spike_recovery'):
        lo_t, hi_t = 10.3, H - 14.3
        if hi_t <= lo_t:
            return None
        t0 = r.uniform(lo_t, hi_t)
        if label != 'sustained_rise':
            t0 = r.uniform(lo_t, min(hi_t, max(lo_t + 1, H - 16)))
        excl.append((t0 - 1.0, t0 + 1.0))
        if sub != 'across_inactive' and r.random() < 0.8:   # the pair of readings bracketing onset
            d1, d2 = r.uniform(0.005, 0.08), r.uniform(0.005, 0.08)
            T = [x for x in T if not (t0 - d1 <= x <= t0 + d2)] + [t0 - d1, t0 + d2]
            T.sort()
    if label == 'step_stable':
        M = {'easy': r.uniform(1.6, 5), 'typical': _lu(r, 1.2, 5), 'hard': r.uniform(1.15, 1.3)}[diff]
        m = math.log(M)
        if m < min_snr * sig:
            return None
        meta['mag'] = round(M, 3)
        ramp = 0.0
        ov, ovt = 0.0, 1.0
        if sub == 'ramp':
            ramp = _lu(r, 0.3, 4.0)
        elif sub == 'overshoot':
            ramp = r.uniform(0, 1.5)
            ov = m * r.uniform(0.2, 0.6)
            ovt = r.uniform(0.2, 1.5)
        meta['ramp'] = round(ramp, 2)

        def gfun(t, t0=t0, m=m, ramp=ramp, ov=ov, ovt=ovt):
            if t < t0:
                return 0.0
            if ramp and t < t0 + ramp:
                return m * (t - t0) / ramp + ov * (t - t0) / ramp
            return m + ov * math.exp(-(t - t0 - ramp) / ovt)
        excl.append((t0, t0 + ramp + 3 * ovt))
    elif label == 'sustained_rise':
        M = {'easy': r.uniform(2, 8), 'typical': _lu(r, 1.4, 7), 'hard': r.uniform(1.25, 1.5)}[diff]
        m = math.log(M)
        if m < min_snr * sig:
            return None
        meta['mag'] = round(M, 3)
        D = H - t0
        vlin = r.random() < 0.5
        if sub == 'linear':
            f = lambda x: x
        elif sub == 'accel':
            p = r.uniform(1.3, 2.5)
            f = lambda x, p=p: x ** p
        elif sub == 'slowing':
            p = r.uniform(0.45, 0.7)
            f = lambda x, p=p: x ** p
        else:
            a = r.uniform(0.35, 0.6)
            u1 = r.uniform(0.15, 0.35)
            u2 = r.uniform(u1 + 0.15, 0.7)

            def f(x, a=a, u1=u1, u2=u2):
                if x < u1:
                    return a * x / u1
                if x < u2:
                    return a
                return a + (1 - a) * (x - u2) / (1 - u2)

        def gfun(t, t0=t0, D=D, f=f, m=m, M=M, vlin=vlin):
            if t < t0:
                return 0.0
            x = min(1.0, (t - t0) / D)
            return math.log(1 + (M - 1) * f(x)) if vlin else m * f(x)
        meta['vlin'] = vlin
        # judgeable onset: the departure is visible within a few days (else no one can date it to +-4 d)
        if gfun(t0 + 3.0) < max(0.04, 1.5 * sig):
            return None
        # ... and it visibly keeps rising through the end (last 40 % of the rise period)
        if gfun(H) - gfun(t0 + 0.6 * D) < max(0.12 * gfun(H), 2 * sig):
            return None
    elif label == 'spike_recovery':
        P = {'easy': r.uniform(2, 5), 'typical': _lu(r, 1.4, 4), 'hard': r.uniform(1.3, 1.45)}[diff]
        p = math.log(P)
        if p < min_snr * sig:
            return None
        rise = r.uniform(0, 1.0)
        hold = r.uniform(1.5, 6)
        dec = _lu(r, 0.3, 5)
        res = 0.0 if sub == 'full' else p * r.uniform(0.1, 0.35)
        meta['mag'] = round(P, 3)
        meta['dur'] = round(rise + hold + dec, 2)

        def gfun(t, t0=t0, p=p, rise=rise, hold=hold, dec=dec, res=res):
            if t < t0:
                return 0.0
            x = t - t0
            if x < rise:
                return p * x / rise
            x -= rise
            if x < hold:
                return p
            x -= hold
            if x < dec:
                return p + (res - p) * x / dec
            return res
        excl.append((t0, t0 + rise + hold + dec + 1))

    # ---------------- per-reading kinds: act / floor / ramp / glitch ----------------
    N = len(T)
    kinds = ['act'] * N
    inact = []        # (a, b, mode)
    if sub == 'across_inactive':
        L = r.uniform(1.0, 12.0)
        a = t0 - r.uniform(0.05, 0.95) * L
        inact.append((a, a + L, 'gap' if r.random() < 0.6 else 'floor'))
        eff.append('across_inactive')
    p_inact = {'easy': 0.3, 'typical': 0.55, 'hard': 0.7}[diff]
    if sub == 'B_floor':
        Ld = r.uniform(1.5, 13.5)
        inact.append((-1, H - Ld, 'floor'))
    if sub == 'B_off':
        Ld = r.uniform(1.5, 13.5)
        a = r.uniform(0, H - Ld - 1)
        inact.append((-1, a, 'floor'))
        inact.append((a + Ld, H + 1, 'floor'))
    if sub == 'restart_end':
        te = H - r.uniform(0.2, 4.0)
        inact.append((te - r.uniform(0.5, 10), te, r.choice(['gap', 'floor'])))
    if sub not in ('B_floor', 'B_off', 'B_short') and r.random() < p_inact:
        for _ in range(r.choice([1, 1, 2, 3])):
            L = _lu(r, 0.3, 15)
            a = r.uniform(0, H - L)
            inact.append((a, a + L, 'floor' if r.random() < 0.6 else 'gap'))
    if sub == 'A' and r.random() < 0.6 and len(T) > 14:
        # mostly floor, only a few active readings
        k = r.randint(4, 14)
        a = r.randint(0, len(T) - k)
        inact.append((-1, T[a] - 1e-6, 'floor'))
        inact.append((T[a + k - 1] + 1e-6, H + 1, 'floor'))
    # inactive periods must avoid the onset windows (except the deliberate one)
    if t0 is not None:
        for a, b, mode in inact:
            if sub == 'across_inactive' and a < t0 < b and (a, b, mode) == inact[0]:
                continue
            for ea, eb in excl:
                if a < eb + 0.5 and b > ea - 0.5:
                    return None
    if inact:
        eff.append('inactive')
    gapw = [(a, b) for a, b, md in inact if md == 'gap']
    keep = [i for i in range(N) if not any(a < T[i] < b for a, b in gapw) or i == N - 1 or i == 0]
    # first/last readings fall in a gap: keep them only if they are not in the gap
    keep = [i for i in keep if not any(a < T[i] < b for a, b in gapw)]
    T = [T[i] for i in keep]
    N = len(T)
    if N < 4:
        return None
    kinds = ['act'] * N
    fr_keep = r.uniform(0.3, 1.0)
    drop = set()
    for i in range(N):
        for a, b, md in inact:
            if md == 'floor' and a < T[i] < b:
                kinds[i] = 'floor'
                if r.random() > fr_keep and 0 < i < N - 1:
                    drop.add(i)
    if drop:
        T = [T[i] for i in range(N) if i not in drop]
        kinds = [kinds[i] for i in range(N) if i not in drop]
        N = len(T)
    if sub == 'duty' or (label != 'insufficient_data' and diff != 'easy' and r.random() < 0.12):
        pd = r.uniform(0.08, 0.3)
        for i in range(1, N - 1):
            if kinds[i] == 'act' and r.random() < pd and not any(a - 0.3 < T[i] < b + 0.3 for a, b in excl):
                kinds[i] = 'floor'
        eff.append('duty_cycle')
    # transitional ramp readings next to floor runs
    if r.random() < 0.4:
        for i in range(1, N - 1):
            if kinds[i] == 'act' and (kinds[i - 1] == 'floor' or kinds[i + 1] == 'floor') and r.random() < 0.5 \
                    and not any(a - 0.3 < T[i] < b + 0.3 for a, b in excl):
                kinds[i] = 'ramp'
        eff.append('ramp_readings')

    # restart times: end of every inactive period (and of floor runs)
    restarts = []
    for i in range(1, N):
        if kinds[i] == 'act' and kinds[i - 1] in ('floor', 'ramp'):
            restarts.append(T[i] - 0.01)
        elif kinds[i] == 'act' and any(T[i - 1] <= a and b <= T[i] for a, b in gapw):
            restarts.append(T[i] - 0.01)
    tr_on = r.random() < (0.9 if sub == 'restart_end' else 0.65)
    trA = r.uniform(0.15, 0.5)
    trT = _lu(r, 0.5, 8)
    if sub == 'restart_end':
        trA = r.uniform(0.2, 0.5)
        trT = _lu(r, 0.5, 4)
    if tr_on and restarts:
        eff.append('restart_transient')

    # ---------------- operating levels ----------------
    ops = []
    if sub in ('oplevels', 'regime_return') or (diff != 'easy' and r.random() < (0.35 if diff == 'typical' else 0.6)):
        lev = r.uniform(0.75, 0.92) if r.random() < 0.7 else r.uniform(1.03, 1.10)
        for _ in range(r.randint(2, 5)):
            L = r.uniform(1, 8)
            a = r.uniform(0, H - L)
            if any(a < eb and a + L > ea for ea, eb in excl) or (sub == 'C' and a + L > H - 8):
                continue
            ops.append((a, a + L, math.log(lev)))
        if ops:
            eff.append('op_levels')
    if sub == 'regime_return':
        hlev = math.log(r.uniform(1.08, 1.3))
        t1 = r.uniform(0.15, 0.5) * H
        ops.append((-1, t1, hlev))
        ops.append((H - r.uniform(0.5, 6), H + 1, hlev))
    drift = 0.0
    if sub == 'drift':
        drift = r.choice([-1, 1]) * r.uniform(0.02, 0.08)
    elif label != 'insufficient_data' and r.random() < 0.2:
        drift = r.uniform(-0.03, 0.03)
    shift = None
    if sub == 'shift':
        shift = (r.uniform(0.1, 0.9) * H, r.choice([-1, 1]) * math.log(1 + r.uniform(0.03, 0.09)))
    if sub == 'C':
        # departure only at the very end: 2..5 elevated active readings, tail span < 7 d
        act = [i for i in range(N) if kinds[i] == 'act']
        mt = r.randint(2, 5)
        if len(act) < mt + 15:
            return None
        i1, i0 = act[-mt], act[-mt - 1]
        if any(kinds[j] != 'act' for j in range(i0, N)):
            return None
        mid = (T[i0] + T[i1]) / 2
        if T[-1] - mid >= 7:
            return None
        td = r.uniform(T[i0], T[i1])
        Mc = {'easy': r.uniform(1.6, 4), 'typical': _lu(r, 1.3, 4), 'hard': r.uniform(1.25, 1.4)}[diff]
        if math.log(Mc) < min_snr * sig:
            return None
        cm = math.log(Mc)
        gfun = lambda t, td=td, cm=cm: cm if t >= td else 0.0
        meta['mag'] = round(Mc, 3)
        excl.append((td - 7, H + 1))
        meta['tail_n'] = mt
    # cycles
    ad, aw = (r.uniform(0, 0.03), r.uniform(0, 0.03)) if r.random() < 0.7 else (0.0, 0.0)
    ph1, ph2 = r.uniform(0, 6.3), r.uniform(0, 6.3)
    if ad or aw:
        eff.append('cycles')

    # ---------------- values ----------------
    Y = []
    e = 0.0
    sc = sig * math.sqrt(1 - wfrac)
    sw = sig * math.sqrt(wfrac)
    lb = math.log(B)
    prev_t = T[0]
    for i, t in enumerate(T):
        rho = math.exp(-(t - prev_t) / tau_n)
        e = rho * e + math.sqrt(max(0.0, 1 - rho * rho)) * sc * _tz(r, df)
        prev_t = t
        y = lb + gfun(t) + drift * t / H + e + sw * _tz(r, df)
        y += ad * math.sin(2 * math.pi * t + ph1) + aw * math.sin(2 * math.pi * t / 7 + ph2)
        for a, b, lv in ops:
            if a <= t < b:
                y += lv
                break
        if shift and t >= shift[0]:
            y += shift[1]
        if tr_on:
            last = [s for s in restarts if s <= t]
            if last:
                y += math.log(1 + trA * math.exp(-(t - last[-1]) / trT))
        Y.append(y)
    lf = math.log(F)
    fsd = r.uniform(0.03, 0.25)
    for i in range(N):
        if kinds[i] == 'floor':
            Y[i] = lf + r.gauss(0, fsd)
        elif kinds[i] == 'ramp':
            Y[i] = lf + (Y[i] - lf) * r.uniform(0.25, 0.8)
    # glitches
    grate = {'easy': 0.0, 'typical': r.uniform(0, 0.02), 'hard': r.uniform(0.005, 0.04)}[diff]
    if sub == 'glitch_end':
        j = N - 1 - r.randint(0, 2)
        if kinds[j] == 'act':
            kinds[j] = 'glitch'
            Y[j] += math.log(r.uniform(1.5, 3.0))
    for i in range(N):
        if kinds[i] == 'act' and r.random() < grate and not any(a - 0.3 < T[i] < b + 0.3 for a, b in excl):
            kinds[i] = 'glitch'
            Y[i] += math.log(0.01) if r.random() < 0.5 else math.log(r.uniform(1.2, 3.0))
    if 'glitch' in kinds:
        eff.append('glitches')
    T, V, kinds = _clean(T, kinds, Y)
    N = len(T)
    if N < 4:
        return None
    # ---------------- ground-truth checks ----------------
    act = [T[i] for i in range(N) if kinds[i] in ('act', 'glitch')]
    act_ng = [T[i] for i in range(N) if kinds[i] == 'act']
    act_r = [T[i] for i in range(N) if kinds[i] in ('act', 'glitch', 'ramp')]

    def ab(a):
        return len(a) < 15 or a[-1] - a[0] < 14
    insuf_ab = ab(act) if act else True
    if act_r and ab(act_r) != insuf_ab:
        return None   # ramp readings would decide A/B: ambiguous, redraw
    if label == 'insufficient_data':
        if sub == 'C':
            if insuf_ab:
                return None
            last_pre = max(x for x in act if x < td)
            tail = [x for x in act_ng if x >= td]
            if not (2 <= len(tail) <= 5) or act[-1] - (last_pre + tail[0]) / 2 >= 7:
                return None
            if [x for x in act if x >= td] != tail:
                return None
        else:
            if not insuf_ab:
                return None
            if sub == 'A' and not len(act) < 15:
                return None
            if sub.startswith('B') and (len(act) < 15 or not act or act[-1] - act[0] >= 14):
                return None
        onset = None
    else:
        if insuf_ab:
            return None
        onset = None
        if t0 is not None:
            pre = [x for x in act_ng if x < t0]
            post = [x for x in act_ng if x >= t0]
            if len(pre) < 6 or pre[-1] - pre[0] < 10:
                return None
            if len(post) < 7 or post[-1] - post[0] < 14:
                return None
            # active readings bracketing the onset must exist on both sides with no floor/glitch adjacent
            j = next(i for i in range(N) if T[i] >= t0)
            if j == 0 or kinds[j] != 'act' or kinds[j - 1] != 'act':
                return None
            onset = round(t0, 4)
            if label == 'spike_recovery':
                # multi-reading elevation: >= 3 readings in the hold phase
                el = [x for x in act_ng if t0 + rise <= x <= t0 + rise + hold]
                if len(el) < 3:
                    return None
    meta['effects'] = sorted(set(eff))
    meta['n'] = N
    meta['n_active'] = len(act)
    return {'timestamps': T, 'values': V, 'label': label, 'onset': onset, 'meta': meta}


if __name__ == '__main__':
    import sys, json
    c = make_case(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    print(json.dumps({'timestamps': c['timestamps'], 'values': c['values']}))
    print(c['label'], c['onset'], c['meta'], file=sys.stderr)
