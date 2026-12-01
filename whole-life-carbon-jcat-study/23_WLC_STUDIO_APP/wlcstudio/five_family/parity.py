"""Differential test: the five-family units vs the frozen reference calculation (09 refcalc) and, optionally, the
legacy unified System, on the verification sets of chapter 11 (same comparison rule: numbers relative 1e-9,
a reference of exactly 0 must be 0, everything else equal).

    python3 -B -m wlcstudio.five_family.parity [--legacy] [set names...]
"""
import json
import math
import sys
import time

sys.dont_write_bytecode = True
from . import engine_model  # noqa: F401  (paths)
from . import units as U
from lcaapp import enginepath as ep

ep.setup()
sys.path.append(ep.ENGINE_CODE)


def same(a, b, rel=1e-9):
    if isinstance(a, bool) or isinstance(b, bool) or a is None or b is None or isinstance(a, str) or isinstance(b, str):
        return a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        if b == 0:
            return a == 0 or abs(a) <= 1e-300
        if math.isnan(a) or math.isnan(b):
            return math.isnan(a) and math.isnan(b)
        return abs(a - b) <= rel * max(abs(a), abs(b))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k], rel) for k in a)
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(same(x, y, rel) for x, y in zip(a, b))
    return a == b


def main(argv):
    legacy = "--legacy" in argv
    names = [a for a in argv if not a.startswith("--")]
    from checks import sets_unified
    from refcalc import registry
    from tstudy import baseline, scenarios
    from synth import population
    baseline.assert_frozen()
    baseline.load()
    registry.load_all()
    sets = sets_unified.build(names or sets_unified.ALL_SETS)
    tot = {"pairs": 0, "values": 0, "bad": 0, "excluded": 0, "legacy_bad": 0}
    bad_ex = []
    t0 = time.time()
    for name, cases in sets.items():
        check_domain = name not in sets_unified.OUTSIDE_DOMAIN
        for label, scn, periods in cases:
            sysm = None
            if legacy:
                from tstudy import unified
                sysm = unified.System(scn, baselines=population.BASELINES)
            for T in periods:
                cur = scenarios.with_period(scn, T)
                if check_domain and scenarios.valid_domain(cur):
                    tot["excluded"] += 1
                    continue
                try:
                    ref = registry.run_all(cur)
                except ValueError:
                    tot["excluded"] += 1
                    continue
                got = U.evaluate(cur, baselines=population.BASELINES)
                tot["pairs"] += 1
                for uid in U.UNITS:
                    r = {k: v for k, v in ref[uid].items() if not k.startswith("_")}
                    tot["values"] += 1
                    if not same(got[uid], r):
                        tot["bad"] += 1
                        if len(bad_ex) < 15:
                            bad_ex.append((name, label, T, uid, str(got[uid])[:200], str(r)[:200]))
                if sysm is not None:
                    leg = sysm.at(T)
                    for uid in ("SUM-03", "X-02"):
                        if not same(got[uid], leg[uid]):
                            tot["legacy_bad"] += 1
        print(name, tot, "%.0fs" % (time.time() - t0), flush=True)
    print("TOTAL", json.dumps(tot))
    for e in bad_ex:
        print("MISMATCH", e)
    return 1 if tot["bad"] or tot["legacy_bad"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
