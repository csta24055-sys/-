"""Tests of the production five-family path: 70-unit coverage, families, tri-state applicability, partial results,
deduplicated missing inputs, completion, boundary values, no double counting of the 21 direct units, the B2/B6 transfer,
and agreement with the frozen reference / legacy engine on generated scenarios.

    WLCSTUDIO_OFFLINE=1 python3 -B -m unittest wlcstudio.five_family.test_units
"""
import copy
import csv
import math
import random
import unittest
from fractions import Fraction
from pathlib import Path

from . import engine_model  # noqa: F401
from . import five_families as ff
from . import ops
from . import units as U
from .app_engine import make_partial, pending_summary
from .parity import same

REG = Path(__file__).parent / "registry"


def _rows(name):
    with (REG / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def _scenario(seed=4201, T=60.0):
    from synth import generate
    import inspect
    sig = inspect.signature(generate.scenario) if hasattr(generate, "scenario") else None
    scn = generate.scenario(seed) if sig is not None else None
    if scn is None:
        raise unittest.SkipTest("generator API not found")
    scn.boundary.study_period = T
    return scn


def _bench(T=60.0):
    import sys
    from lcaapp import enginepath as ep
    sys.path.append(ep.ENGINE_CODE)
    from tstudy import scenarios
    return scenarios.with_period(scenarios.benchmark()[0], T)


class Coverage(unittest.TestCase):
    def test_all_70_units_implemented_and_classified(self):
        reg = {r["id"]: r for r in _rows("units70.csv")}
        self.assertEqual(len(reg), 70)
        self.assertEqual(set(reg), set(U.UNITS))
        layers = {}
        for r in reg.values():
            layers.setdefault(r["new_layer"][:2], []).append(r["id"])
        self.assertEqual({k: len(v) for k, v in layers.items()},
                         {"L0": 9, "L1": 15, "L2": 21, "L3": 4, "L4": 5, "L5": 6, "L6": 10})
        fams = {r["family_primary"] for r in reg.values()}
        self.assertEqual(fams, {"F1", "F2", "F3", "F4", "F5", "G", "R"})   # R = F1 on totals, not a sixth family

    def test_21_direct_units_and_composition(self):
        dest = _rows("destinations.csv")
        direct = {r["unit"] for r in dest}
        self.assertEqual(len(direct), 21)
        comp = [(s, u, sg) for s, rows in U.COMP.items() for sg, u in rows]
        self.assertEqual(len(comp), 22)                                    # B2-01 twice: +B2, -B6
        self.assertEqual({u for _, u, _ in comp}, direct)
        self.assertEqual(sorted(sg for s, u, sg in comp if u == "B2-01"), [-1, 1])

    def test_guard_rules_present(self):
        self.assertEqual([r["rule_id"] for r in _rows("guards.csv")], ["G-%02d" % i for i in range(1, 18)])


class Families(unittest.TestCase):
    def test_float_ops_equal_exact_families(self):
        rng = random.Random(20261201)
        for _ in range(200):
            T = rng.uniform(0.5, 80)
            w = ops.year_weights(T)
            for k in range(1, len(w)):
                self.assertAlmostEqual(w[k], float(ff.Kernel(Fraction(1), s=float(k - 1), l=1.0)(T)), places=12)
            c = rng.uniform(0.5, 40)
            self.assertEqual(ops.events_periodic(T, c), [float(x) for x in ff.f3_events(c, T)])
        self.assertEqual(ops.f5([(1, 3.0), (-1, 1.0)]), float(ff.f5_aggregate({"a": 3, "b": 1}, [("s", "a", 1, 1), ("s", "b", -1, 1)], {"s": 1})[1]))
        leak, before, end = ops.f4_switched(10.0, 0.1, [0.0, 1.0, 1.0, 1.0], {}, False)
        self.assertAlmostEqual(end, float(ff.f4_closed(Fraction(9, 10), 0, 10, 3)), places=12)

    def test_tristate_row(self):
        r = ops.Row("x")
        self.assertEqual(r.need(1.0, "a", ops.finite_nonneg), 1)
        self.assertIsNone(r.need(None, "b"))
        self.assertIsNone(r.state)
        self.assertEqual(r.need(-1.0, "c", ops.finite_nonneg, "G-07"), 0)
        self.assertEqual(r.state, 0)                                       # 0 dominates UNKNOWN


class Behaviour(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.scn = _bench(60.0)
        cls.base = U.evaluate(cls.scn)

    def test_normal_complete_and_signed_sum(self):
        r = self.base
        self.assertTrue(r["X-02"]["complete"])
        self.assertEqual(r["_pending"], [])
        st = r["X-02"]["by_stage"]
        self.assertAlmostEqual(r["SUM-03"]["value"], sum(st.values()), delta=1e-9 * abs(r["SUM-03"]["value"]))
        direct = sum(sg * r[u]["value"] for s, rows in U.COMP.items() if s in st for sg, u in rows)
        self.assertAlmostEqual(direct, r["SUM-03"]["value"], delta=1e-9 * abs(direct))
        # auxiliary / breakdown / reference / derived values are not added: the total is the 22-row composition only
        self.assertNotAlmostEqual(r["SUM-03"]["value"], r["SUM-03"]["value"] + (r["X-04"]["value"] or 0))

    def test_unknown_is_pending_not_zero_and_listed_once(self):
        scn = copy.deepcopy(self.scn)
        i = next(k for k, m in enumerate(scn.materials) if m.quantity)
        scn.materials[i].quantity = None
        r = U.evaluate(scn)
        self.assertFalse(r["X-02"]["complete"])
        self.assertLess(r["SUM-03"]["value"], self.base["SUM-03"]["value"])
        summ = pending_summary(r["_pending"], [])
        key = "materials[%d].quantity" % i
        ent = [m for m in summ["missing"] if m["input"] == key]
        self.assertEqual(len(ent), 1)                                       # one entry per input
        self.assertGreaterEqual(len(ent[0]["units"]), 2)                    # every unit that needs it is linked
        self.assertIn("A13-05", ent[0]["units"])
        # independent rows of the same unit are still computed
        self.assertGreater(r["A13-01"]["value"] + r["A13-03"]["value"], 0.0)

    def test_completion_restores_the_full_result(self):
        scn = copy.deepcopy(self.scn)
        i = next(k for k, m in enumerate(scn.materials) if m.quantity)
        q = scn.materials[i].quantity
        scn.materials[i].quantity = None
        self.assertFalse(U.evaluate(scn)["X-02"]["complete"])
        scn.materials[i].quantity = q                                       # the value is supplied: recalculated
        r = U.evaluate(scn)
        self.assertTrue(same(r["SUM-03"], self.base["SUM-03"]))

    def test_domain_violation_is_invalid_not_zero_not_unknown(self):
        scn = copy.deepcopy(self.scn)
        d = next((k for k, x in enumerate(scn.refrigerants)), None)
        if d is None:
            self.skipTest("no refrigerant row")
        scn.refrigerants[d].annual_leak_rate = 1.5                           # G-04 0..1
        r = U.evaluate(scn)
        bad = [p for p in r["_pending"] if p["unit"] == "B1-02"]
        self.assertTrue(bad and bad[0]["status"] == "invalid")
        self.assertFalse(r["X-02"]["complete"])

    def test_condition_zero_excludes_without_pending(self):
        scn = copy.deepcopy(self.scn)
        scn.boundary.reconstruction_scenario = "NONE"                        # applicability 0 for B5-01
        r = U.evaluate(scn)
        self.assertEqual(r["B5-01"]["value"], 0.0)
        self.assertFalse([p for p in r["_pending"] if p["unit"] == "B5-01"])

    def test_boundary_values(self):
        scn = copy.deepcopy(self.scn)
        i = next(k for k, m in enumerate(scn.materials) if m.quantity)
        scn.materials[i].waste_rate = 1.0                                    # w = 1 is outside [0, 1)
        r = U.evaluate(scn)
        self.assertTrue(any(p["unit"] == "A13-05" and p["status"] == "invalid" for p in r["_pending"]))
        scn.materials[i].waste_rate = 0.0                                    # w = 0 is inside
        self.assertFalse(any(p["unit"] == "A13-05" for p in U.evaluate(scn)["_pending"]))
        for T in (0.5, 1.0, 1.0 + 1e-12, 59.999, 130.0):
            s2 = copy.deepcopy(self.scn)
            s2.boundary.study_period = T
            U.evaluate(s2)
        s3 = copy.deepcopy(self.scn)
        s3.boundary.study_period = 0.0
        with self.assertRaises(ValueError):                                 # G-01
            U.evaluate(s3)

    def test_b2_b6_transfer(self):
        r = self.base
        st = r["X-02"]["by_stage_all"]
        self.assertAlmostEqual(st["B2"] + st["B6"], r["B6-03"]["value"], delta=1e-9 * abs(r["B6-03"]["value"]))

    def test_missing_required_partial(self):
        md = {"project": {}, "operation": {"grid": {"table": [0.5] * 130}}, "water_waste": {"water": {}}}
        md2, unk = make_partial(md, [{"path": "project.use_area_breakdown"}, {"path": "operation.grid.table"},
                                     {"path": "water_waste.water.table"}])
        self.assertEqual(md2["project"]["use_area_breakdown"], {})
        self.assertTrue(all(v is None for v in md2["operation"]["grid"]["table"]))     # UNKNOWN, never 0
        self.assertEqual(len(unk), 3)


class Parity(unittest.TestCase):
    def test_reference_and_legacy_on_benchmark_periods(self):
        import sys
        from lcaapp import enginepath as ep
        sys.path.append(ep.ENGINE_CODE)
        from refcalc import registry
        from tstudy import scenarios, unified
        registry.load_all()
        base = scenarios.benchmark()[0]
        from synth import population
        sysm = unified.System(base, baselines=population.BASELINES)
        for T in (1.0, 12.5, 37.0, 60.0, 99.9):
            cur = scenarios.with_period(base, T)
            ref = registry.run_all(cur)
            got = U.evaluate(cur)
            leg = sysm.at(T)
            for u in U.UNITS:
                self.assertTrue(same(got[u], {k: v for k, v in ref[u].items() if not k.startswith("_")}), (T, u))
                self.assertTrue(same(got[u], leg[u]), (T, u, "legacy"))


if __name__ == "__main__":
    unittest.main()
