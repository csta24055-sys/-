"""Connection to the existing app (12_APP_BASE `lcaapp`) and the calculation of the 70 units.

Production path (2026-12-01): lcaapp's storage, import and conversion are reused unchanged; the calculation is the
five-family evaluator (wlcstudio.five_family: F1-F5 + G over the 70 independent units, app_engine.FiveFamilyService).
The legacy unified System (10_TRANSFORM_STUDY) is no longer called here; it is kept for the differential test
(wlcstudio.five_family.parity). The prepared scenario is cached per input version, so changing only T is fast.

Thread safety: lcaapp's Store is bound to the thread that opened it and System.at() mutates shared state,
so an Engine must be used from one thread only (the WLC Studio server is single-threaded; Engine also holds
a lock so that an accidental second thread waits instead of corrupting a run).
"""
from __future__ import annotations

import hashlib
import json
import sys
import threading
import time
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]          # whole-life-carbon-jcat-study/
APP_BASE = ROOT / "12_APP_BASE"
if str(APP_BASE) not in sys.path:
    sys.path.insert(0, str(APP_BASE))

from lcaapp import binding as _binding  # noqa: E402
from lcaapp import service as _service  # noqa: E402
from lcaapp import store as _store  # noqa: E402

from .five_family import app_engine as _ff  # noqa: E402

FICTIONAL_REFSET = APP_BASE / "samples" / "refset_fictional.json"     # tests and research tools only, never production
# production reference set: the study's coefficient database (rights class 1 rows only), built by
# wlcstudio/coefficients/build_refset.py from the correspondence table mapping.csv
PUBLIC_REFSET = Path(__file__).resolve().parent / "coefficients" / "refset_public.json"


class Engine:
    def __init__(self, path: str | Path, refset_path: str | Path | None = None):
        if str(path) != ":memory:":
            Path(path).parent.mkdir(parents=True, exist_ok=True)
        self.store = _store.Store(str(path))
        self.store.db.execute("PRAGMA secure_delete = ON")       # deleted rows are overwritten, not left in free pages
        self.svc = _ff.FiveFamilyService(self.store, _binding.default())
        self.lock = threading.Lock()
        self.refset_path = Path(refset_path) if refset_path else PUBLIC_REFSET
        self.set_id, self.refset = self._ensure_refset()

    def _ensure_refset(self) -> tuple[int, dict]:
        ref = json.loads(self.refset_path.read_text(encoding="utf-8"))
        sid = self.store.find_refset(ref["name"], ref["version"])
        if sid is None:
            sid = self.svc.register_refset(ref)["reference_set_id"]
        full = self.store.get_refset(sid)
        if "wlcstudio_profile" in ref:        # the store keeps the data only; the correspondence table comes with the file
            full["wlcstudio_profile"] = ref["wlcstudio_profile"]
        return sid, full

    def refset_dict(self) -> dict:
        """The registered set in the format bridge.factor_profile reads."""
        r = self.refset
        return {"name": r.get("name"), "version": r.get("version"), "data_kind": r.get("data_kind"),
                "licence_status": r.get("licence_status"), "data": r["data"],
                **({"wlcstudio_profile": r["wlcstudio_profile"]} if "wlcstudio_profile" in r else {})}

    def run(self, doc: dict, lca_project_id: int | None, period: float, name: str = "WLC Studio",
            boundary_known: bool = True) -> dict:
        """Import the document as a new input version (or the same version when unchanged) and calculate at T."""
        with self.lock:
            t0 = time.perf_counter()
            if lca_project_id is not None:
                # the same document (same SHA-256 as the store computes it) re-uses its input version, so that the
                # prepared System(scenario) is found in the Service cache and only System.at(T) runs again
                sha = hashlib.sha256(json.dumps(doc, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()
                vid = next((v["id"] for v in reversed(self.store.list_inputs(lca_project_id)) if v["sha256"] == sha), None)
                if vid is not None:
                    imp = {"project_id": lca_project_id, "input_version_id": vid, "issues": [], "unsupported": [], "reused": True}
                else:
                    imp = self.svc.import_document(doc, project_id=lca_project_id)
            else:
                imp = self.svc.import_document(doc, name=name)
            pid, vid = imp["project_id"], imp["input_version_id"]
            t1 = time.perf_counter()
            run = self.svc.calculate(pid, period, input_version_id=vid, reference_set_id=self.set_id,
                                     boundary_known=boundary_known)
            t2 = time.perf_counter()
            full = self.store.get_run(run["id"], with_results=True)
            ff = (full.get("report") or {}).get("five_family") or {}
            return {"lca_project_id": pid, "input_version_id": vid, "run": run, "results": full.get("results"),
                    "pending": _ff.pending_summary(ff.get("pending") or [], ff.get("unknown_required") or []),
                    "reused_input_version": bool(imp.get("reused")),
                    "import_issues": imp.get("issues", [])[:20], "unsupported": imp.get("unsupported", [])[:20],
                    "timing_ms": {"import": round((t1 - t0) * 1000, 1), "calculate": round((t2 - t1) * 1000, 1)},
                    "prepared_systems": self.svc.prepared}

    def delete_project(self, lca_project_id: int | None) -> dict:
        """Remove the engine-side copy of a WLC Studio project: its input versions (the converted inputs, including
        quantities read from documents), conditions and runs, and the prepared systems kept in memory. This is a data
        operation on the existing store (its schema cascades); no code of 12_APP_BASE is changed."""
        if lca_project_id is None:
            return {"engine_rows": 0}
        with self.lock:
            db = self.store.db
            vids = [r[0] for r in db.execute("SELECT id FROM input_versions WHERE project_id=?", (lca_project_id,))]
            n = {t: db.execute("SELECT COUNT(*) FROM %s WHERE project_id=?" % t, (lca_project_id,)).fetchone()[0]
                 for t in ("input_versions", "conditions", "runs")}
            with db:
                db.execute("DELETE FROM runs WHERE project_id=?", (lca_project_id,))
                db.execute("DELETE FROM conditions WHERE project_id=?", (lca_project_id,))
                if vids:
                    db.execute("DELETE FROM other_items WHERE input_version_id IN (%s)" % ",".join("?" * len(vids)), vids)
                db.execute("DELETE FROM input_versions WHERE project_id=?", (lca_project_id,))
                db.execute("DELETE FROM projects WHERE id=?", (lca_project_id,))
            cache = getattr(self.svc, "_systems", None)
            if isinstance(cache, dict):
                for key in [k for k in cache if isinstance(k, tuple) and k and k[0] in vids]:
                    cache.pop(key, None)
            return {"engine_rows": sum(n.values()), **n}

    def close(self):
        self.store.close()
