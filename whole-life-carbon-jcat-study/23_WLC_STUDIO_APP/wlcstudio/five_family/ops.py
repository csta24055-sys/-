"""Float operations of the five families (F1-F5) and the tri-state applicability of rows (1 / 0 / UNKNOWN).

The exact (Fraction) definitions are in five_families.py (research copy, unchanged). These are the same operations
in binary floating point, written so that the summation order equals the frozen reference calculation; the test
test_ops.py checks them against five_families.py. Nothing here calls the legacy engine.

Applicability of a row = product of its conditions (strong Kleene AND):
  any 0      -> the row is not computed: EXCLUDED (structural choice, not counted) or INVALID (domain violation, counted)
  else any ? -> UNKNOWN: the row is pending; its missing inputs are recorded (never replaced by 0)
  all 1      -> COMPUTED
"""
from __future__ import annotations

import math

EPS = 1e-9
ONE, ZERO, UNKNOWN = 1, 0, None


# ------------------------------------------------------------------------------------------- G: tri-state checks
class Row:
    """Applicability of one input row of one unit. ``need`` adds a condition; ``state`` is the product."""
    __slots__ = ("path", "missing", "invalid")

    def __init__(self, path: str):
        self.path = path
        self.missing: list[str] = []
        self.invalid: list[str] = []

    def need(self, value, key: str, test=None, rule: str = "") -> int | None:
        """value is None -> UNKNOWN (missing input `key`); test(value) false -> 0 (domain violation `rule`)."""
        if value is None:
            self.missing.append(key)
            return UNKNOWN
        if test is not None and not test(value):
            self.invalid.append("%s %s" % (key, rule))
            return ZERO
        return ONE

    def fail(self, key: str, rule: str):
        self.invalid.append("%s %s" % (key, rule))

    def lack(self, key: str):
        self.missing.append(key)

    @property
    def state(self) -> int | None:
        return ZERO if self.invalid else UNKNOWN if self.missing else ONE

    @property
    def ok(self) -> bool:
        return not self.invalid and not self.missing


def finite_nonneg(x) -> bool:
    return x >= 0.0 and not math.isinf(x)


def closed_rate(x) -> bool:              # G-04
    return 0.0 <= x <= 1.0


def half_open_rate(x) -> bool:           # G-05 (waste rate: 0 <= w < 1)
    return 0.0 <= x < 1.0


def positive(x) -> bool:                 # G-06 / G-02
    return x > 0.0 and not math.isinf(x)


# ------------------------------------------------------------------------------------------- F1
def f1_ratio(num, den):
    return num / den


def f1_gross_up(q, w):                    # Q / (1 - w)
    return q / (1.0 - w)


def f1_on_top(r):                         # r / (1 - r)
    return r / (1.0 - r)


def f1_clip_low(x, lo):                   # max(lo, x)
    return x if x > lo else lo if lo > x else x


def f1_select(cases, default=None):
    """first match made exclusive: [c1] y1 + [not c1][c2] y2 + ..."""
    for cond, value in cases:
        if cond:
            return value
    return default


# ------------------------------------------------------------------------------------------- F2
class F2:
    """Masked sum-product: total = sum_i m_i * prod(factors_i), accumulated in row order."""
    __slots__ = ("total", "by_item")

    def __init__(self):
        self.total = 0.0
        self.by_item: list[float] = []

    def add(self, *factors) -> float:
        e = factors[0]
        for f in factors[1:]:
            e = e * f
        self.total += e
        self.by_item.append(e)
        return e

    def skip(self):
        self.by_item.append(0.0)


def f2_dot(pairs) -> float:
    total = 0.0
    for a, b in pairs:
        total += a * b
    return total


# ------------------------------------------------------------------------------------------- F3
def n_years(T: float) -> int:
    return math.ceil(T)


def year_weights(T: float) -> list[float]:
    """w_k(T) = clip(T - k, 0, 1) for the year cell k = y-1; index 0 is tau = 0 (weight 0)."""
    return [0.0] + [min(1.0, T - (y - 1)) for y in range(1, n_years(T) + 1)]


def inside(tau: float, T: float) -> bool:
    """event gate theta_eps(T; tau) = [tau < T(1 - eps)]"""
    return tau < T * (1.0 - EPS)


def events_periodic(T: float, c) -> list[float]:
    """event generator tau_n = n c (n >= 1) while inside; none when c is missing / not positive (G-02)."""
    out: list[float] = []
    if c is None or not positive(c):
        return out
    n = 1
    while inside(n * c, T):
        out.append(n * c)
        n += 1
    return out


def events_explicit(T: float, years) -> list[float]:
    return [float(t) for t in years if t > 0 and inside(t, T)]


def event_year(tau: float) -> int:
    return max(1, math.ceil(tau * (1.0 - EPS)))


def f3_cells(weights, values, start=1) -> float:
    """sum_y w_y v_y over the year cells (the integral of a piecewise-constant rate)."""
    total = 0.0
    for y in range(start, len(weights)):
        total += weights[y] * values[y]
    return total


# ------------------------------------------------------------------------------------------- F4
def f4_switched(m0, rate, weights, resets_in_year, top_up):
    """u_{y+1} = u_y (1 - rate w_y) (or u_y when topped up); reset to m0 at the end of an event's year.
    Returns (leak per year, stock before each event, end stock)."""
    m = m0
    leak = [0.0] * len(weights)
    before = []
    for y in range(1, len(weights)):
        lk = m * rate * weights[y]
        leak[y] = lk
        if not top_up:
            m -= lk
        for _ in range(resets_in_year.get(y, 0)):
            before.append((y, m))
            m = m0
    return leak, before, m


# ------------------------------------------------------------------------------------------- F5
def f5(terms) -> float:
    """signed linear aggregation sum sigma_i v_i (terms: (sign, value)), in the given order."""
    total = 0.0
    for sign, v in terms:
        total += v if sign > 0 else -v
    return total
