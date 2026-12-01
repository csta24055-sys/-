"""Production calculation path of WLC Studio: the 70 units through the five families (units.py) + G.

The existing lcaapp Service (12_APP_BASE) is reused for everything that is not calculation: importing the document,
input versions, storage of runs, the conversion to the engine input model and the display model (view.build).
Only ``calculate`` is replaced: the legacy unified System is no longer called. The old engine stays importable for
the differential test (parity.py) only.

Partial results. A missing required value does not stop the calculation any more: it is passed as UNKNOWN and every
row that needs it is held (pending) with the input it lacks. The computable part is summed and returned as
「算定済み排出量（暫定）」; nothing missing is replaced by 0.
"""
from __future__ import annotations

import copy
import hashlib
import math
import time
import traceback
from pathlib import Path

from . import engine_model  # noqa: F401  (paths)
from . import units as U
from lcaapp import convert, view
from lcaapp import service as _service
from lcaapp.store import json_safe

HERE = Path(__file__).resolve().parent
ALL_STAGES = list(U.STAGES)
H_DEFAULT = 130


def fingerprint() -> dict:
    h = hashlib.sha256()
    for name in ("ops.py", "units.py", "five_families.py", "app_engine.py"):
        h.update(name.encode())
        h.update((HERE / name).read_bytes())
    return {"engine": "five-family evaluator (F1-F5 + G), wlcstudio.five_family.units",
            "engine_source_sha256": h.hexdigest(), "n_units": len(U.UNITS), "engine_is_verified_version": True}


def _years(md):
    g = (md.get("operation") or {}).get("grid") or {}
    t = g.get("table")
    return len(t) if isinstance(t, list) and t else H_DEFAULT


def make_partial(model_dict: dict, blocking: list) -> tuple[dict, list]:
    """Fill each missing REQUIRED value with an explicit UNKNOWN that the units hold (never 0). Returns the dict and
    the list of unknown items (input path, meaning)."""
    md = copy.deepcopy(model_dict)
    unknown = []
    H = _years(md)
    for b in blocking:
        p = b["path"]
        if p.startswith("project.use_area_breakdown"):
            md.setdefault("project", {})["use_area_breakdown"] = {}
            unknown.append({"path": "project.use_area_breakdown", "label": "用途と延床面積"})
        elif p.startswith("operation.grid.construction_value"):
            md["operation"]["grid"]["construction_value"] = None
            unknown.append({"path": "operation.grid.construction_value", "label": "工事中の電力の排出係数"})
        elif p.startswith("operation.grid.table") or p.startswith("operation.grid.steps"):
            g = md["operation"]["grid"]
            g.update({"kind": "TABLE", "table": [None] * H, "steps": None, "start": None})
            unknown.append({"path": "operation.grid", "label": "電力の排出係数"})
        elif p.startswith("water_waste.") and p.endswith(".table"):
            name = p.split(".")[1]
            prof = md["water_waste"].setdefault(name, {})
            prof.update({"kind": "TABLE", "table": [None] * H, "base": None, "slope": None})
            unknown.append({"path": "water_waste.%s" % name, "label": {"water": "上水の量", "sewage": "下水の量",
                                                                       "municipal_waste": "一般廃棄物の量"}.get(name, name)})
        elif ".end_of_life.routes" in p:
            unknown.append({"path": p, "label": "解体後の処理シナリオ"})
        elif p.endswith("material_class"):
            unknown.append({"path": p, "label": "材料の分類"})
        else:
            unknown.append({"path": p, "label": p})
    return md, unknown


def _patch_routes(md):
    """material rows whose end-of-life route is missing: their C3/C4 rows are UNKNOWN (routes removed, row noted)."""
    rows = set()
    for i, m in enumerate(md.get("materials") or []):
        eol = m.get("end_of_life") or {}
        routes = eol.get("routes") or []
        if any(r.get("route") in (None, "") for r in routes):
            eol["routes"] = [r for r in routes if r.get("route") not in (None, "")]
            rows.add(i)
        if m.get("material_class") in (None, ""):
            m["material_class"] = "OTHER"
    return rows


class FiveFamilyService(_service.Service):
    """lcaapp Service whose calculation is the five-family evaluator."""

    def versions(self, version: dict, refset):
        out = {"app": _service.APP_VERSION, "input_sha256": version["sha256"], "binding": version["binding"]}
        out.update(fingerprint())
        if refset is not None:
            out["reference_set"] = {k: refset[k] for k in ("id", "name", "version", "data_kind", "licence_status", "sha256")}
        return out

    def calculate(self, project_id: int, study_period, input_version_id=None, reference_set_id=None,
                  baseline_input_version_id=None, name: str = "", boundary_known: bool = True) -> dict:
        started = time.perf_counter()
        st = self.store
        st.get_project(project_id)
        if input_version_id is None:
            input_version_id = st.latest_input_id(project_id)
        version = st.get_input(input_version_id, with_data=False)
        set_id = self._refset_id(version["summary"].get("declared", {}).get("reference_set"), reference_set_id)
        refset = None if set_id is None else st.get_refset(set_id)
        period = float(study_period)
        condition_id = st.save_condition(project_id, period, set_id, baseline_input_version_id, name)
        versions = self.versions(version, refset)
        report: dict = {"input_summary": version["summary"]}

        def finish(status, message, results=None, shown=None):
            run_id = st.save_run(project_id, input_version_id, condition_id, status, message, versions, results, shown,
                                 report, (time.perf_counter() - started) * 1000.0)
            return st.get_run(run_id)

        if not (period > 0 and math.isfinite(period)):
            return finish("blocked", "評価期間は正の数値（年）で指定する（G-01）")
        if refset is None:
            return finish("blocked", "原単位などの参照データが決まらない")
        scenario_id = "P%d-V%d" % (project_id, version["version_no"])
        key = ("ff", input_version_id, set_id, boundary_known)

        def build():
            data = st.get_input(input_version_id)["common"]
            md, conv = convert.to_model(data, refset, scenario_id, period, None)
            md, unknown = make_partial(md, conv["blocking"])
            route_rows = _patch_routes(md)
            b = md.setdefault("boundary", {})
            if not boundary_known or not b.get("included_lifecycle_stages"):
                b["included_lifecycle_stages"] = list(ALL_STAGES)      # boundary unknown: every stage shown, provisional
                unknown.append({"path": "boundary.included_lifecycle_stages", "label": "評価範囲（ライフサイクル段階）"})
            scn = convert.build_scenario(md)
            return {"conv": conv, "scn": scn, "unknown": unknown, "route_rows": route_rows, "context": {
                "data_kind": data["data_kind"], "refset": {k: refset[k] for k in ("name", "version", "data_kind")},
                "included_stages": b.get("included_lifecycle_stages"), "study_start_year": b.get("study_start_year"),
                "not_passed_counts": conv["not_passed_counts"], "n_others": len(data["others"]),
                "n_unsupported": len(data["unsupported"]), "n_unbound": data["stats"].get("unbound", 0),
                "conversion_notes": conv["notes"]}}
        try:
            entry = self._prepared(key, build)
            report["conversion"] = entry["conv"]
            scn = entry["scn"]
            scn.boundary.study_period = period
            if math.ceil(period) > len(scn.operation.grid.table):
                return finish("blocked", "評価期間 %g 年は、年次表の長さ（%d 年）を超えている（G-01）" % (period, len(scn.operation.grid.table)))
            res = U.evaluate(scn, forced={"routes": entry["route_rows"]})
        except convert.ConversionError as exc:
            return finish("failed", str(exc))
        except Exception as exc:
            report["traceback"] = traceback.format_exc()[-2000:]
            return finish("failed", "計算中にエラーが起きた（%s: %s）" % (type(exc).__name__, exc))
        pending = res.pop("_pending")
        report["five_family"] = {"pending": pending, "unknown_required": entry["unknown"]}
        results, n_replaced = json_safe(res)
        shown = view.build(results, period, dict(entry["context"], n_replaced=n_replaced, engine_warnings=[]))
        return finish("ok", "", results, shown)


def pending_summary(pending: list, unknown_required: list) -> dict:
    """Missing inputs once each (same input key -> one entry) with every unit and row that needs it; invalid rows apart."""
    by_key: dict = {}
    invalid = []
    for p in pending:
        if p["status"] == "invalid":
            invalid.append(p)
            continue
        for k in p["missing"] or ["（上流の未算定）"]:
            e = by_key.setdefault(k, {"input": k, "units": [], "rows": []})
            if p["unit"] not in e["units"]:
                e["units"].append(p["unit"])
            if p["row"] not in e["rows"]:
                e["rows"].append(p["row"])
    for u in unknown_required:
        by_key.setdefault(u["path"], {"input": u["path"], "units": [], "rows": []})["label"] = u["label"]
    return {"missing": sorted(by_key.values(), key=lambda e: e["input"]), "invalid": invalid,
            "n_pending_rows": sum(1 for p in pending if p["status"] == "unknown"), "n_invalid_rows": len(invalid)}
