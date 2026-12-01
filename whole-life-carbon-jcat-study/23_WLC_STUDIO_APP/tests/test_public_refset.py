"""The production reference set: the study's 100 %-filled coefficient set connected through its correspondence table.

    WLCSTUDIO_OFFLINE=1 python3 -B -m unittest tests.test_public_refset

Checks: the composition of the study (REAL 92 / ESTIMATE 1 / PROVISIONAL 31 of 124) is kept — every connected demand row
carries a value of the kind its status says; only values a public app may hold are in the files (no class 2 / 4 / 5
value, class 3 only as the cited single values); every factor equals its database value times its documented
conversion; the file is reproducible from the public files; no double counting; the app uses the set by default
(new projects and the demo start from its coefficient values, the fictional fixture is not used); a real calculation
reflects the values; a slot without a value stays UNKNOWN (never 0).
"""
from __future__ import annotations

import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
APP = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(APP))

from wlcstudio import bridge, fields as FL  # noqa: E402
from wlcstudio.coefficients import build_refset as B  # noqa: E402
from wlcstudio.engine import PUBLIC_REFSET  # noqa: E402
from wlcstudio.five_family import units as U  # noqa: E402
from wlcstudio.provenance import Value  # noqa: E402
from wlcstudio.server import App  # noqa: E402

COEF = APP / "wlcstudio" / "coefficients"
SRC = COEF / "source"


def _csv(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def V(fid, value=None, state="confirmed", unit=None):
    return Value(fid, state, value, unit if unit is not None else FL.FIELDS[fid].get("unit", ""), method="test")


class Composition(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ledger = _csv(COEF / "connection_ledger.csv")
        cls.status = {r["demand_key"]: r["status"] for r in _csv(SRC / "coverage_by_demand.csv")}

    def test_research_composition_is_the_studys(self):
        from collections import Counter
        c = Counter(self.status.values())
        self.assertEqual((len(self.status), c["REAL"], c["ESTIMATE"], c["PROVISIONAL"]), (124, 92, 1, 31))
        self.assertEqual([round(100.0 * c[k] / 124, 1) for k in ("REAL", "ESTIMATE", "PROVISIONAL")], [74.2, 0.8, 25.0])
        summ = json.loads((COEF / "connection_summary.json").read_text(encoding="utf-8"))
        self.assertEqual(summ["research_share"], {"REAL": 74.2, "ESTIMATE": 0.8, "PROVISIONAL": 25.0})

    def test_every_connected_row_has_the_kind_its_status_says(self):
        self.assertEqual(len(self.ledger), 124)
        for r in self.ledger:
            self.assertEqual(r["research_status"], self.status[r["demand_key"]])
            if r["connected"] == "yes":
                self.assertEqual(r["connected_kind"], r["research_status"], r["demand_key"])
                self.assertTrue(r["value"] != "" and r["source"], r["demand_key"])

    def test_only_the_class_4_only_row_is_withheld(self):
        out = [r["demand_key"] for r in self.ledger if r["connected"] == "no"]
        self.assertEqual(out, ["life_pv"])                        # its only value is rights class 4: not published
        from collections import Counter
        c = Counter(r["research_status"] for r in self.ledger if r["connected"] == "yes")
        self.assertEqual((c["REAL"], c["ESTIMATE"], c["PROVISIONAL"]), (91, 1, 31))

    def test_region_sensitive_real_rows_are_japanese(self):
        for r in self.ledger:
            if r["connected"] == "yes" and r["research_status"] == "REAL" and r["demand_key"].startswith(B.REGION_SENSITIVE):
                self.assertTrue(r["region"].lower().startswith(("jp", "japan", "日本")), r["demand_key"])


class Rights(unittest.TestCase):
    def test_no_restricted_value_is_published(self):
        ref = json.loads(PUBLIC_REFSET.read_text(encoding="utf-8"))
        pub = _csv(SRC / "factor_db_public.csv")
        restricted = {(r["factor_key"], r["item"]) for r in pub if r["rights_class"].strip() in ("2", "4", "5")}
        for fid, rec in ref["data"]["factors"].items():
            self.assertIn(rec["rights_class"], ("1", "3"), fid)
            self.assertNotIn((rec["source_tag"].split(":", 1)[1], rec["source_item"].split(" ＋ ")[0]), restricted, fid)
        for dk, sv in ref["data"]["standard_values"].items():
            self.assertIn(sv["rights_class"], ("1", "3"), dk)
        for fid, d in ref["wlcstudio_defaults"].items():
            self.assertIn(d["rights_class"], ("1", "3"), fid)
        cited = _csv(SRC / "cited_values.csv")
        self.assertTrue(cited and all(r["rights_class"].strip() == "3" for r in cited))
        # the public DB copy is the study's public file, unchanged (class 2 / 4 values hidden there)
        self.assertTrue(all(not B._num(r["value"]) for r in pub if r["rights_class"].strip() in ("2", "4", "5")))

    def test_class_2_rows_are_refused_by_the_builder(self):
        src = B.Sources()
        bad = next(r for r in src.rows if r["rights_class"] == "2")
        self.assertFalse(src.permitted(bad))

    def test_no_fictional_factor(self):
        ref = json.loads(PUBLIC_REFSET.read_text(encoding="utf-8"))
        for rec in ref["data"]["factors"].values():
            self.assertNotIn("SYNTHETIC", rec["source_tag"] + rec["licence_basis"] + rec["source_url"])


class Values(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ref = json.loads(PUBLIC_REFSET.read_text(encoding="utf-8"))
        cls.F = cls.ref["data"]["factors"]

    def test_file_is_reproducible_from_the_public_files(self):
        res = B.build()
        self.assertEqual(json.loads(json.dumps(res["refset"], ensure_ascii=False)), self.ref)

    def test_factor_value_is_source_value_times_conversion_by_gwp(self):
        gwp = self.ref["data"]["gwp"]
        table = _csv(COEF / "connection_table.csv")
        for fid, rec in self.F.items():
            rows = [t for t in table if t["target"] == fid]
            expect = 0.0
            for t in rows:
                g = "CO2" if t["gas"] in ("CO2", "CO2e") else t["gas"]
                expect += float(t["value"]) * gwp[g]
            self.assertAlmostEqual(rec["value"], expect, delta=1e-12 * max(1.0, abs(expect)), msg=fid)
        self.assertAlmostEqual(self.F["F-MAT-CONCRETE-01"]["value"], 0.116 * 2350)
        self.assertAlmostEqual(self.F["F-MATKG-REBAR-01"]["value"], 0.5)                   # 日本鉄鋼連盟 0.5 t/t
        self.assertAlmostEqual(self.F["F-MATKG-MORTAR-01"]["value"], 0.19)                 # provisional P1
        self.assertAlmostEqual(self.F["F-WATER"]["value"], 0.203)                          # 東京都水道局 203 g/m3
        self.assertAlmostEqual(self.F["F-SEWAGE"]["value"], 0.88e-3 * 28 + 0.14e-3 * 265)
        self.assertAlmostEqual(self.F["F-EQEOL-HVAC"]["value"], 0.14 * 12.4)
        self.assertEqual(self.ref["data"]["gwp"], {"CO2": 1.0, "CH4": 28.0, "N2O": 265.0, "SF6": 23500.0})

    def test_each_value_matches_its_database_row(self):
        src = B.Sources()
        for t in _csv(COEF / "connection_table.csv"):
            rows = [r for r in src.rows if r["factor_key"] == t["db_factor_key"] and r["item"] == t["source_item"]
                    and r["unit"] == t["source_unit"] and r["v"] is not None]
            self.assertTrue(rows, t["target"])
            self.assertAlmostEqual(float(t["source_value"]), rows[0]["v"], msg=t["target"])


class DoubleCounting(unittest.TestCase):
    def test_builder_refuses_overlapping_rows(self):
        table = _csv(COEF / "connection_table.csv")
        used = {t["demand_key"] for t in table}
        self.assertFalse(used & set(B.DOUBLE_COUNT), used & set(B.DOUBLE_COUNT))
        for t in table:
            if t["slot"].startswith("material.") or t["slot"].endswith(".factor"):
                self.assertNotRegex(t["source_item"], B.C_STAGE)               # no cradle-to-grave value in A1-A3
            if t["slot"].startswith("eol.") or t["slot"].endswith(".eol"):
                self.assertNotIn("transport", t["source_item"].lower())

    def test_calculation_has_no_double_counting(self):
        app = App(tempfile.mkdtemp())
        try:
            st, d = app.handle("POST", "/api/demo", {})
            vals = app.projects.values(d["id"])
            doc, rep = bridge.build(vals, app.refset, period=60.0)
            R = app.engine.run(doc, None, 60.0)["results"]
            n = len(doc["categories"]["construction"]["tables"]["materials"])
            self.assertFalse([i for i in range(n) if R["A4-01"]["by_item"][i] and R["A4-02"]["by_item"][i]])
            st_ = R["X-02"]["by_stage"]
            comp = sum(sg * R[u]["value"] for s, rows in U.COMP.items() if s in st_ for sg, u in rows)
            self.assertAlmostEqual(R["SUM-03"]["value"], comp, delta=1e-9 * comp)
            self.assertAlmostEqual(R["SUM-03"]["value"], sum(st_.values()), delta=1e-9 * comp)
            self.assertTrue(R["QA-03"]["ok"], R["QA-03"])                     # every used factor licensed, with a source
            self.assertEqual(rep["double_count"], [])
        finally:
            app.close()


class ProductionApp(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.td = tempfile.TemporaryDirectory()
        cls.app = App(cls.td.name)                                   # the production default: no refset argument
        cls.ref = json.loads(PUBLIC_REFSET.read_text(encoding="utf-8"))

    @classmethod
    def tearDownClass(cls):
        cls.app.close()
        cls.td.cleanup()

    def test_app_uses_the_connected_set(self):
        st, meta = self.app.handle("GET", "/api/meta", None)
        self.assertEqual(meta["refset"]["name"], B.NAME)
        self.assertEqual(meta["refset"]["data_kind"], "licensed")
        self.assertEqual(self.app.engine.refset_path, PUBLIC_REFSET)

    def test_new_project_starts_from_the_coefficient_values_not_quantities(self):
        st, d = self.app.handle("POST", "/api/projects", {"name": "x", "structure": "RC"})
        vals = self.app.projects.values(d["id"])
        for fid, dv in self.ref["wlcstudio_defaults"].items():
            self.assertEqual(vals[fid].state, "assumption", fid)
            self.assertEqual(vals[fid].method, "coefficient_db", fid)
            self.assertAlmostEqual(float(vals[fid].value), dv["value"], msg=fid)
        self.assertAlmostEqual(vals["o_grid_value"].value, 0.423)
        self.assertNotIn("m_concrete", vals)                          # building quantities are never filled
        self.assertNotIn("b_gfa", vals)

    def test_demo_reflects_the_coefficient_set(self):
        st, d = self.app.handle("POST", "/api/demo", {})
        vals = self.app.projects.values(d["id"])
        self.assertEqual(vals["r_gwp"].method, "coefficient_db")      # no fictional coefficient left in the demo
        doc, rep = bridge.build(vals, self.app.refset, period=60.0)
        R = self.app.engine.run(doc, None, 60.0)["results"]
        F = self.ref["data"]["factors"]
        for i, m in enumerate(doc["categories"]["construction"]["tables"]["materials"]):
            q = m["quantity"] * (1000.0 if m["quantity_unit"] == "t" else 1.0)
            w = m["waste_rate"]
            self.assertAlmostEqual(w, 0.05)                           # the coefficient set's waste rate (P1)
            if m["factor_id"]:
                exp = q / (1.0 - w) * F[m["factor_id"]]["value"]
                self.assertAlmostEqual(R["A13-01"]["by_item"][i], exp, delta=1e-9 * exp)
        fuel = doc["categories"]["construction"]["tables"]["construction.fuels"][0]
        self.assertAlmostEqual(R["A5-02"]["value"], fuel["quantity"] * 2.62, delta=1e-6)
        op = doc["categories"]["operation"]["items"]
        self.assertAlmostEqual(R["B6-02"]["by_year"][1], op["operation.gas.base"] * 2.05 + op["operation.oil.base"] * 2.75
                               + op["operation.district_heat.base"] * 0.0532, delta=1e-6)
        self.assertAlmostEqual(R["B7-01"]["by_year"][1], op["water_waste.water.base"] * 0.203, delta=1e-9)
        self.assertAlmostEqual(R["B6-01"]["by_year"][1], R["B6-04"]["by_year"][1] * 0.423, delta=1e-9 * R["B6-04"]["by_year"][1])

    def test_downstream_units_reuse_the_f1_mass_and_existing_factors(self):
        """m3 / m2 rows get their mass from the set's own F1 conversion; A4, C2-C4 and B4 reuse it (2026-12-01)."""
        st, d = self.app.handle("POST", "/api/demo", {})
        vals = self.app.projects.values(d["id"])
        doc, rep = bridge.build(vals, self.app.refset, period=60.0)
        res = self.app.engine.run(doc, None, 60.0)
        R, F = res["results"], self.ref["data"]["factors"]
        mass = self.ref["wlcstudio_profile"]["mass"]
        mats = doc["categories"]["construction"]["tables"]["materials"]
        haul = doc["categories"]["construction"]["tables"]["materials"][0]["end_of_life.haul_distance_km"]
        by_cls = {m["material_class"]: (i, m) for i, m in enumerate(mats)}
        i, m = by_cls["CONCRETE"]                                   # 42.26 m3 x 2350 kg/m3 (DEF)
        self.assertAlmostEqual(m["end_of_life.mass_kg"], m["quantity"] * 2350.0)
        self.assertAlmostEqual(R["C3-01"]["by_item"][i], m["end_of_life.mass_kg"] * F["F-EOL-CONCRETE-RECYCLE"]["value"], delta=1e-9)
        self.assertAlmostEqual(R["C2-01"]["by_item"][i], m["end_of_life.mass_kg"] / 1000.0 * haul * F["F-HAUL-1"]["value"], delta=1e-6)
        i, m = by_cls["INSULATION"]                                 # m2: EPD per m2, 1.49 kg/m2 of the same EPD
        ordered = m["quantity"] / (1.0 - m["waste_rate"])
        self.assertAlmostEqual(R["A13-01"]["by_item"][i], ordered * F["F-MAT-INSULATION-01"]["value"], delta=1e-9)
        self.assertAlmostEqual(R["A4-02"]["by_item"][i], ordered * mass["INSULATION"]["m2"] * F["F-DEL-INSULATION"]["value"], delta=1e-9)
        self.assertIn({"from_unit": "m2", "to_unit": "kg", "factor": 1.49}, [{k: c[k] for k in ("from_unit", "to_unit", "factor")}
                                                                           for c in m["@tables"]["conversions"]])
        i, m = by_cls["FINISH"]                                     # paint 0.1 kg/m2; common delivery scenario; sorting
        self.assertAlmostEqual(m["end_of_life.mass_kg"], m["quantity"] * 0.1)
        self.assertAlmostEqual(R["C3-01"]["by_item"][i], m["end_of_life.mass_kg"] * F["F-EOL-FINISH-RECYCLE"]["value"], delta=1e-12)
        i, m = by_cls["MORTAR"]                                     # t: common delivery scenario (no product row)
        self.assertEqual(m["transport.delivery_factor_id"], "F-DEL-MORTAR")
        self.assertAlmostEqual(R["A4-02"]["by_item"][i], m["quantity"] * 1000.0 / (1.0 - m["waste_rate"]) * 0.045, delta=1e-9)
        eq = {e["trade"]: (j, e) for j, e in enumerate(doc["categories"]["equipment"]["tables"]["equipment"])}
        j, e = eq["ELECTRICAL"]                                     # 0.14 x 1200 kgCO2e / 180 kg (EPD, F1)
        self.assertAlmostEqual(R["X-14"]["by_item"][j], e["end_of_life_mass_kg"] * 0.14 * 1200.0 / 180.0, delta=1e-9)
        # what is left is what the data does not hold: the bitumen membrane has no areal mass, municipal waste no total value
        left = {p["input"].split(".")[0] for p in res["pending"]["missing"]}
        mem = by_cls["MEMBRANE"][0]
        self.assertEqual(left, {"materials[%d]" % mem, "materials[%d]（更新 1 回分の構成要素：上流の未算定）" % mem, "water_waste"})

    def test_api_calculation_is_labelled(self):
        st, d = self.app.handle("POST", "/api/demo", {})
        st, out = self.app.handle("POST", "/api/projects/%d/calculate" % d["id"], {"period": 60})
        self.assertEqual(out["status"], "ok")
        self.assertTrue(out["summary"]["provisional"])
        st, res = self.app.handle("GET", "/api/projects/%d/result" % d["id"], None)
        note = res.get("factor_note") or out.get("factor_note") or ""
        self.assertIn("係数", note)
        self.assertNotIn("架空", note)

    def test_slot_without_a_value_is_unknown_not_zero(self):
        base = {"b_use": V("b_use", "office"), "b_gfa": V("b_gfa", 1000.0), "a_stages": V("a_stages", "ALL"),
                "a_eol_route": V("a_eol_route", "LANDFILL"), "m_rebar": V("m_rebar", 10.0, unit="t"),
                "m_waste_rate": V("m_waste_rate", None, "not_applicable"), "m_reuse_rate": V("m_reuse_rate", None, "not_applicable"),
                "o_grid_value": V("o_grid_value", 0.4), "o_grid_construction": V("o_grid_construction", 0.4)}
        # masonry in m2: no m2 value and no areal mass in the data (brick densities are per m3) -> not counted, reported
        doc0, rep0 = bridge.build(base, self.app.refset, period=60.0)
        doc1, rep1 = bridge.build(dict(base, m_masonry=V("m_masonry", 100.0, unit="m2")), self.app.refset, period=60.0)
        self.assertTrue([m for m in rep1["missing_inputs"] if m["field"] == "m_masonry"], rep1["missing_inputs"])
        r0, r1 = self.app.engine.run(doc0, None, 60.0), self.app.engine.run(doc1, None, 60.0)
        self.assertEqual(r1["results"]["A13-01"]["value"], r0["results"]["A13-01"]["value"])
        # equipment: delivery / installation factors are not in the demand ledger -> named as left out of the total
        doc2, rep2 = bridge.build(dict(base, e_hvac_count=V("e_hvac_count", 10)), self.app.refset, period=60.0)
        self.assertTrue([m for m in rep2["missing_inputs"] if m["field"] == "e_hvac@A4A5"])
        # municipal waste: the Japanese value covers plastics only -> UNKNOWN, not applied to the whole mass
        doc3, rep3 = bridge.build(dict(base, o_waste_kg=V("o_waste_kg", 5000.0)), self.app.refset, period=60.0)
        r3 = self.app.engine.run(doc3, None, 60.0)
        self.assertTrue(any(p["input"].startswith("water_waste.municipal_waste") for p in r3["pending"]["missing"]))


if __name__ == "__main__":
    unittest.main()
