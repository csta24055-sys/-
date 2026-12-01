"""The production reference set: the study's coefficient database connected through the correspondence table.

    WLCSTUDIO_OFFLINE=1 python3 -B -m unittest tests.test_public_refset

Checks: only rights class 1 rows; every value equals the database value times its documented conversion (recomputed
here independently of the builder); the file is reproducible; the app uses it by default (no fictional factor in the
production path); a real calculation reflects the values; a slot without a permitted value stays UNKNOWN (never 0).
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

from wlcstudio import bridge, demo, fields as FL  # noqa: E402
from wlcstudio.coefficients import build_refset as B  # noqa: E402
from wlcstudio.engine import Engine, PUBLIC_REFSET  # noqa: E402
from wlcstudio.provenance import Value  # noqa: E402
from wlcstudio.server import App  # noqa: E402

COEF = APP / "wlcstudio" / "coefficients"


def _db():
    with (COEF / "source" / "factor_db_public.csv").open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def _mapping():
    with (COEF / "mapping.csv").open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def expected_values():
    """factor id -> kgCO2e per declared unit, recomputed from the database rows (not from the builder)."""
    db = _db()

    def one(key, item=None, unit=None):
        rows = [r for r in db if r["factor_key"] == key and (item is None or r["item"].startswith(item))
                and (unit is None or r["unit"] == unit) and r["rights_class"] == "1" and r["value"].strip()]
        try:
            float(rows[0]["value"])
        except (IndexError, ValueError):
            raise AssertionError("no numeric class-1 row for %s" % key)
        assert len(rows) == 1, (key, len(rows))
        return float(rows[0]["value"])

    rho, gwp_ch4 = one("density_concrete"), one("gwp_ch4_ar5_jp")
    out = {}
    for m in _mapping():
        v = one(m["db_factor_key"], m["db_item_prefix"], m["db_unit"])
        v *= rho if m["multiplier_key"] == "density_concrete" else float(m["multiplier"])
        out[m["factor_id"]] = v * (gwp_ch4 if m["gas"] == "CH4" else 1.0)
    return out


def V(fid, value=None, state="confirmed", unit=None):
    return Value(fid, state, value, unit if unit is not None else FL.FIELDS[fid].get("unit", ""), method="test")


class RefsetContent(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ref = json.loads(PUBLIC_REFSET.read_text(encoding="utf-8"))
        cls.F = cls.ref["data"]["factors"]

    def test_file_is_reproducible_from_the_database_and_the_mapping(self):
        built, table, _ = B.build()
        self.assertEqual(json.loads(json.dumps(built, ensure_ascii=False)), self.ref)
        self.assertEqual(len(table), len(_mapping()))

    def test_only_rights_class_1_rows_and_no_fictional_factor(self):
        db = _db()
        self.assertEqual(self.ref["data_kind"], "licensed")
        for fid, rec in self.F.items():
            key = rec["source_tag"].split(":", 1)[1]
            rows = [r for r in db if r["factor_key"] == key and r["item"] == rec["source_item"]]
            self.assertTrue(rows, fid)
            self.assertTrue(all(r["rights_class"] == "1" and r["db_incorporation"] == "yes" for r in rows), fid)
            self.assertNotIn("SYNTHETIC", rec["source_tag"] + rec["licence_basis"] + rec["source_url"])
            self.assertEqual(rec["licence_status"], "PERMITTED_PUBLIC")
        fict = json.loads((B.APP_BASE / "samples" / "refset_fictional.json").read_text(encoding="utf-8"))["data"]["factors"]
        self.assertFalse({fid for fid in self.F if fid in fict and fict[fid]["value"] == self.F[fid]["value"]})

    def test_class_2_to_5_rows_are_refused(self):
        db = _db()
        bad = next(r for r in db if r["rights_class"] == "3" and r["db_incorporation"] == "no")
        with self.assertRaises(B.BuildError):
            B.pick(db, bad["factor_key"], bad["item"], bad["unit"])

    def test_every_value_is_the_database_value_times_its_documented_conversion(self):
        exp = expected_values()
        self.assertEqual(set(exp), set(self.F))
        for fid, v in exp.items():
            self.assertAlmostEqual(self.F[fid]["value"], v, delta=1e-12 * max(1.0, abs(v)), msg=fid)
        self.assertAlmostEqual(self.F["F-MAT-CONCRETE-01"]["value"], 0.116 * 2350)      # Boverket C30/37 x DEF density
        self.assertAlmostEqual(self.F["F-SITE-DIESEL"]["value"], 2.62)                 # 軽油 2.62 tCO2/kL = kg/L
        self.assertAlmostEqual(self.F["F-EOL-TIMBER-LANDFILL"]["gas_amounts"]["CH4"], 0.075)
        self.assertAlmostEqual(self.F["F-EOL-TIMBER-LANDFILL"]["value"], 0.075 * 28)

    def test_reliability_is_kept_on_every_factor(self):
        allowed = {"実データ", "実データ（海外の代用）", "推定", "暫定"}
        self.assertTrue(all(rec["data_class"] in allowed and rec["reliability"] for rec in self.F.values()))
        self.assertEqual(self.F["F-OP-GAS"]["data_class"], "実データ")
        self.assertEqual(self.F["F-MATKG-REBAR-01"]["data_class"], "実データ（海外の代用）")
        self.assertEqual(self.F["F-MAT-CONCRETE-01"]["conversion_reliability"], "DEF")

    def test_gwp_from_the_database(self):
        self.assertEqual(self.ref["data"]["gwp"], {"CO2": 1.0, "CH4": 28.0, "N2O": 265.0, "SF6": 23500.0})


class ProductionCalculation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.td = tempfile.TemporaryDirectory()
        cls.app = App(cls.td.name)                                   # the production default: no refset argument
        cls.E = cls.app.engine
        cls.exp = expected_values()

    @classmethod
    def tearDownClass(cls):
        cls.app.close()
        cls.td.cleanup()

    def test_app_uses_the_public_set(self):
        st, meta = self.app.handle("GET", "/api/meta", None)
        self.assertEqual(meta["refset"]["name"], B.NAME)
        self.assertEqual(meta["refset"]["data_kind"], "licensed")
        self.assertEqual(Engine.__init__.__defaults__[-1], None)
        self.assertEqual(self.E.refset_path, PUBLIC_REFSET)

    def test_demo_calculation_reflects_the_database_values(self):
        doc, rep = bridge.build(demo.demo_values(), self.app.refset, period=60.0)
        r = self.E.run(doc, None, 60.0)
        self.assertEqual(r["run"]["status"], "ok")
        R = r["results"]
        mats = doc["categories"]["construction"]["tables"]["materials"]
        f = self.exp
        for i, m in enumerate(mats):
            q = m["quantity"] * (1000.0 if m["quantity_unit"] == "t" else 1.0)
            ordered = q / (1.0 - m["waste_rate"])                   # DESIGN basis: ordered = Q / (1 - w)
            self.assertAlmostEqual(R["A13-01"]["by_item"][i], ordered * f[m["factor_id"]], delta=1e-9 * ordered * f[m["factor_id"]])
            if m["transport.delivery_factor_id"]:
                self.assertAlmostEqual(R["A4-02"]["by_item"][i], ordered * f[m["transport.delivery_factor_id"]],
                                       delta=1e-9 * ordered)
            if m.get("end_of_life.mass_kg"):
                route = m["@tables"]["end_of_life.routes"][0]
                self.assertAlmostEqual(R["C3-01"]["by_item"][i], m["end_of_life.mass_kg"] * f[route["factor_id"]], delta=1e-9 * q)
        fuel = doc["categories"]["construction"]["tables"]["construction.fuels"][0]
        self.assertAlmostEqual(R["A5-02"]["value"], fuel["quantity"] * f["F-SITE-DIESEL"], delta=1e-6)
        op = doc["categories"]["operation"]["items"]
        self.assertAlmostEqual(R["B6-02"]["by_year"][1], op["operation.gas.base"] * f["F-OP-GAS"] + op["operation.oil.base"] * f["F-OP-OIL"]
                               + op["operation.district_heat.base"] * f["F-OP-DHEAT"], delta=1e-6)
        for unit, name, fid in (("B7-01", "water", "F-WATER"), ("B7-02", "sewage", "F-SEWAGE"), ("B7-03", "municipal_waste", "F-MSW")):
            self.assertAlmostEqual(R[unit]["by_year"][1], op["water_waste.%s.base" % name] * f[fid], delta=1e-6, msg=unit)

    def test_api_calculation_is_provisional_and_labelled(self):
        st, d = self.app.handle("POST", "/api/demo", {})
        st, out = self.app.handle("POST", "/api/projects/%d/calculate" % d["id"], {"period": 60})
        self.assertEqual(out["status"], "ok")
        self.assertGreater(out["summary"]["total_t"], 0.0)
        st, res = self.app.handle("GET", "/api/projects/%d/result" % d["id"], None)
        note = res.get("factor_note") or out.get("factor_note") or ""
        self.assertIn("権利区分 1", note)
        self.assertNotIn("架空", note)

    def test_slot_without_a_permitted_value_is_unknown_not_zero(self):
        base = {"b_use": V("b_use", "office"), "b_gfa": V("b_gfa", 1000.0), "a_stages": V("a_stages", "ALL"),
                "a_eol_route": V("a_eol_route", "LANDFILL"), "m_rebar": V("m_rebar", 10.0, unit="t"),
                "m_waste_rate": V("m_waste_rate", None, "not_applicable"), "m_reuse_rate": V("m_reuse_rate", None, "not_applicable"),
                "o_grid_value": V("o_grid_value", 0.4), "o_grid_construction": V("o_grid_construction", 0.4)}
        with_finish = dict(base, m_finish=V("m_finish", 2.0, unit="t"))      # 仕上げ材: no class-1 value in the database
        doc0, rep0 = bridge.build(base, self.app.refset, period=60.0)
        doc1, rep1 = bridge.build(with_finish, self.app.refset, period=60.0)
        gaps = [m for m in rep1["missing_inputs"] if m["field"] == "m_finish"]
        self.assertTrue(gaps, rep1["missing_inputs"])
        self.assertIn("参照セットに無い", json.dumps(gaps, ensure_ascii=False) + json.dumps(rep1["unconnected"], ensure_ascii=False))
        r0, r1 = self.E.run(doc0, None, 60.0), self.E.run(doc1, None, 60.0)
        self.assertEqual(r1["results"]["A13-01"]["value"], r0["results"]["A13-01"]["value"])   # not counted as anything
        # equipment: no class-1 per-unit value -> reported as missing, never as 0
        doc2, rep2 = bridge.build(dict(base, e_hvac_count=V("e_hvac_count", 10)), self.app.refset, period=60.0)
        self.assertTrue([m for m in rep2["missing_inputs"] if m["field"] == "e_hvac_count"])

    def test_unconnected_list_names_every_unknown_slot(self):
        with (COEF / "unconnected.csv").open(encoding="utf-8") as f:
            un = {r["slot"] for r in csv.DictReader(f)}
        self.assertIn("material.FINISH.kg", un)
        self.assertIn("material.MORTAR.kg", un)
        self.assertIn("equipment.HVAC", un)
        self.assertFalse(un & {"material.CONCRETE.m3", "material.REBAR.kg", "eol.TIMBER.LANDFILL"})


if __name__ == "__main__":
    unittest.main()
