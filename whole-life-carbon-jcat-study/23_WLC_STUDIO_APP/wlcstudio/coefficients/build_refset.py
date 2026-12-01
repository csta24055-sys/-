"""Connect the study's 100 %-filled coefficient set (124 demand rows) to WLC Studio.

    python3 -B -m wlcstudio.coefficients.build_refset                       (from 23_WLC_STUDIO_APP; public files only)
    python3 -B -m wlcstudio.coefficients.build_refset --private PATH        (once, on the research machine: also writes
                                                                             source/cited_values.csv)

Inputs (source/, copies of branch claude/amazing-lovelace-ydhlab, wlc_essential_structure/09_coefficients, commit 0c989ab):
  coefficient_demand.csv   the 124 demand rows                    coverage_by_demand.csv   status REAL / ESTIMATE / PROVISIONAL
  factor_db_public.csv     the database (public: class 2/4 values hidden, class 3 only cited values)
  provisional_fill.csv     the provisional values of the study (public)
  cited_values.csv         the class-3 values this connection cites (one row each, with its source): the study's rule for
                           class 3 is "only the values used in a calculation are published, with their source"
  mapping.csv              which database row serves which factor slot / screen field of the app (the correspondence)

Nothing is re-estimated and nothing is re-classified. The rules are the study's own and are checked, not assumed:
  * the status of a demand row (coverage_by_demand.csv) decides the kind of value connected for it: REAL -> a real row,
    ESTIMATE -> the estimate, PROVISIONAL -> the provisional value. For region-sensitive demands (build_factor_db.py:
    REGION_SENSITIVE) a REAL value must be a Japanese row;
  * a row is used only when its rights allow a public app: class 1 with db_incorporation = yes, class 3 as a cited single
    value (cited_values.csv), or the study's own estimate / provisional value. Class 2, 4 and 5 values are never read in
    the public build and never written out;
  * a mapping row must find exactly one database row, of the demand the correspondence table gives it (an exception only
    where chapter 10 of the study adopted a row filed under another demand: basis = chapter10);
  * double counting is refused: an A1-A3 slot may not take a row whose boundary reaches the C stages, an end-of-life slot
    may not take a row that includes transport (C2 is counted separately), and the demands that would add a second time
    what another input already counts are never put into a calculation (DOUBLE_COUNT).

Outputs: refset_public.json (factors, GWP, standard_values = every demand row, field defaults), connection_ledger.csv
(124 rows), connection_table.csv (what the calculation uses), unconnected.csv, connection_summary.json.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "source"
APP_BASE = HERE.parents[2] / "12_APP_BASE"
OUT = HERE / "refset_public.json"
SOURCE_COMMIT = "0c989ab"
NAME, VERSION = "wlc-coefficient-set-100", "2026-12-01.3"
GASES = ["CO2", "CH4", "N2O", "SF6"]
REGION_SENSITIVE = ("en_electricity_grid_jp", "en_district_heat", "en_grid_future_path", "wt_", "wa_", "eeio_", "eui_per_m2",
                    "price_index")                              # tools/build_factor_db.py of the study
KIND_OF_STATUS = {"REAL": "REAL", "ESTIMATE": "ESTIMATE", "PROVISIONAL": "PROVISIONAL"}
# demands that are connected as data but never put into the calculation, because the app already counts the same thing
DOUBLE_COUNT = {
    "onTop_ratio": "未数量工事の上乗せ率：数量を入れた材料の A1-A3 に重ねて掛けると二重になる（数量表が完全なら 0）",
    "tr_load_factor": "積載率：使っている輸送の係数が「平均積載」の値なので、掛けると二重になる",
    "eq_mep_per_m2": "設備一式の床面積あたり値：設備の台数×1 台の値と同時に使うと二重になる",
    "mat_cement": "セメント：生コン・モルタルの値に含まれているので、別に数えると二重になる",
    "mat_aggregate": "骨材：生コン・モルタルの値に含まれているので、別に数えると二重になる",
    "mat_aluminium_window": "アルミサッシ：アルミニウムとガラスを別に入れる画面なので、製品の値と併用すると二重になる",
    "wa_incineration_wood": "木くずの焼却（暫定）：値が運搬を含むので、解体材の運搬（C2）と重なる",
    "eui_per_m2": "運用の床面積あたり原単位：実際の使用量の入力と同時に使うと二重になる（X-11 の参考値）",
    "repair_hvac": "建物一式の年間修繕（kgCO2e/m2・年）：修繕率の欄（割合）とは単位が違い、部位の修繕と重なる",
}
C_STAGE = re.compile(r"A1-C4|(?<![A-Za-z0-9])C[1-4]\b|grave|Entsorg|end.of.life|stages 1-7", re.I)
TRANSPORT = re.compile(r"transport", re.I)
SLOT_META = {"material": ("A1-A3", "MATERIAL_GENERIC"), "delivery": ("A4", "DELIVERY_PER_QUANTITY"),
             "transport": ("A4", "TRANSPORT"), "haul": ("C2", "WASTE_HAUL"), "fuel": ("A5", "SITE_FUEL"),
             "op": ("B6", "OPERATION_FUEL")}
WATER_META = {"water": "WATER", "sewage": "SEWAGE", "municipal_waste": "MUNICIPAL_WASTE"}


class BuildError(ValueError):
    pass


def _rows(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def _num(s):
    try:
        x = float(str(s).strip())
    except (TypeError, ValueError):
        return None
    return x if x == x and abs(x) != float("inf") else None


def _jp(r) -> bool:
    return (r.get("region") or "").lower().startswith(("jp", "japan", "日本"))


def _year(r):
    m = re.search(r"(19|20)\d\d", r.get("reference_year") or "") or re.search(r"(19|20)\d\d", r.get("retrieved") or "")
    return int(m.group(0)) if m else None


def _key(r):
    return (r.get("batch", ""), r["factor_key"], r["item"], r["unit"], r.get("reference_year", ""))


def _url(r) -> str:
    """the source's URL; the study's own values (estimates, provisional fill) point at the study's file and commit"""
    if r.get("url"):
        return r["url"]
    return "study://wlc_essential_structure/09_coefficients/%s@%s#%s" % (r.get("batch") or "factor_db", SOURCE_COMMIT, r["factor_key"])


def _from_text(r, spec: str):
    """F1 on the stated data of one row: "regex:<rx>" = a number stated in its notes / declared unit;
    "value/regex:<rx>" = its value divided by that number (e.g. per unit / declared mass per unit = per kg)."""
    op, rx = spec.split(":", 1)
    m = re.search(rx, (r.get("notes") or "") + " | " + (r.get("declared_unit") or ""))
    if not m:
        raise BuildError("%s: 行の記載から数値が読めない（%s）" % (r["factor_key"], rx))
    x = float(m.group(1).replace(",", ""))
    if op == "regex":
        return x
    if op == "value/regex":
        return r["v"] / x
    raise BuildError("換算の指定が不明：%s" % spec)


def _range(note: str):
    m = re.search(r"range \[([-0-9.eE]+),\s*([-0-9.eE]+)\]", note or "")
    return (float(m.group(1)), float(m.group(2))) if m else None


class Sources:
    """The database rows with the values a public build may use (class 1, cited class 3, the study's own values)."""

    def __init__(self, private_path=None):
        self.rows = _rows(SRC / "factor_db_public.csv")
        self.private = {}
        if private_path:
            for r in _rows(private_path):
                if r["rights_class"].strip() == "3":            # only class 3 is read: 2 / 4 / 5 never leave the study
                    self.private[_key(r)] = r["value"]
        self.cited = {} if private_path else {_key(r): r["value"] for r in _rows(SRC / "cited_values.csv")}
        prov = {(r["factor_key"], r["item"]): r for r in _rows(SRC / "provisional_fill.csv")}
        for r in self.rows:
            r["rights_class"] = r["rights_class"].strip()
            v = _num(r["value"])
            if v is not None and r["rights_class"] == "3":
                r["origin"] = "cited"                          # already published by the study as a cited value
            if v is None and r["kind"] == "PROVISIONAL" and (r["factor_key"], r["item"]) in prov:
                v = _num(prov[(r["factor_key"], r["item"])]["value"])       # the study's own value, public in its file
                r["origin"] = "provisional_fill.csv"
            if v is None and r["rights_class"] == "3":
                v = _num(self.private.get(_key(r)) or self.cited.get(_key(r)))
                if v is not None:
                    r["origin"] = "cited"
            r["v"] = v
        self.used_cited = {}

    @staticmethod
    def permitted(r) -> bool:
        own = (r.get("source_org") or "").startswith("this study")
        if r["rights_class"] == "1":
            return r.get("db_incorporation") == "yes"
        if r["rights_class"] == "3":
            return own or r.get("origin") == "cited"
        return False

    def find(self, key, item=None, unit=None, year=None):
        c = [r for r in self.rows if r["factor_key"] == key and r["v"] is not None and (unit is None or r["unit"] == unit)
             and (year is None or (r.get("reference_year") or "").startswith(year))]
        if item is not None:
            exact = [r for r in c if r["item"] == item]
            c = exact or [r for r in c if r["item"].startswith(item)]
        return c

    def note_cited(self, r):
        if r["rights_class"] == "3" and r["kind"] != "PROVISIONAL":     # provisional values are public in their own file
            self.used_cited[_key(r)] = r


def kind_ok(r, status, demand) -> bool:
    want = KIND_OF_STATUS[status]
    if r["kind"] != want:
        return False
    return not (want == "REAL" and demand.startswith(REGION_SENSITIVE) and not _jp(r))


def data_class(r) -> str:
    if r["kind"] == "PROVISIONAL":
        return "暫定"
    if r["kind"] == "ESTIMATE":
        return "推定"
    return "実データ" if _jp(r) else "実データ（海外の代用）"


def representative(src, demand, status):
    """One value per demand row: the kind its status says, rights permitting; Japan first, then class 1, then DB order."""
    c = [r for r in src.rows if r["demand_key"] == demand and r["v"] is not None and kind_ok(r, status, demand)
         and src.permitted(r)]
    c.sort(key=lambda r: (not _jp(r), r["rights_class"] != "1"))
    return c[0] if c else None


def build(private_path=None):
    src = Sources(private_path)
    demand = _rows(SRC / "coefficient_demand.csv")
    status = {r["demand_key"]: r["status"] for r in _rows(SRC / "coverage_by_demand.csv")}
    mapping = _rows(HERE / "mapping.csv")
    factors, gwp, fields, table = {}, {}, {}, []
    profile = {"material": {}, "delivery": {}, "install": {}, "eol": {}, "transport": {}, "haul": None,
               "fuel": {}, "op": {}, "water": {}, "equipment": {}, "mass": {}}
    used_by, first_row = {}, {}
    for m in mapping:
        tgt, slot, dk = m["target"], m["slot"], m["demand_key"]
        hits = src.find(m["db_factor_key"], m["db_item"], m["db_unit"], m["db_year"] or None)
        if len(hits) != 1:
            raise BuildError("%s: DB の行が 1 つに決まらない（%d 行）：%s / %s / %s" % (tgt, len(hits), m["db_factor_key"], m["db_item"], m["db_unit"]))
        r = hits[0]
        if not src.permitted(r):
            raise BuildError("%s: 公開アプリに使えない権利の行（区分 %s）" % (tgt, r["rights_class"]))
        if m["basis"] not in ("chapter10", "extra"):
            if r["demand_key"] != dk:
                raise BuildError("%s: 対応表の需要が違う（行は %s、指定は %s）" % (tgt, r["demand_key"], dk))
            if not kind_ok(r, status[dk], dk):
                raise BuildError("%s: 需要 %s の状態は %s なのに、行の種類が %s" % (tgt, dk, status[dk], r["kind"]))
        elif m["basis"] == "chapter10" and (r["kind"] != KIND_OF_STATUS[status[dk]] or dk in DOUBLE_COUNT):
            raise BuildError("%s: 研究 10 章の行でも、需要の状態と種類は合わせる" % tgt)
        if dk in DOUBLE_COUNT:
            raise BuildError("%s: 需要 %s は計算に入れない（%s）" % (tgt, dk, DOUBLE_COUNT[dk]))
        kind = slot.split(".")[0]
        if kind in ("material",) or slot.endswith(".factor"):
            if C_STAGE.search(r["modules"] + " " + r["item"]):
                raise BuildError("%s: A1-A3 の枠に C 段階を含む行（二重計上）：%s" % (tgt, r["item"]))
        if kind == "eol" or slot.endswith(".eol"):
            if TRANSPORT.search(" ".join(r.get(c, "") for c in ("item", "modules", "notes", "source_title"))):
                raise BuildError("%s: 解体時の処理の枠に運搬を含む行（C2 と二重）：%s" % (tgt, r["item"]))
        src.note_cited(r)
        first_row.setdefault(dk, r)
        v = _from_text(r, m["value_from"]) if m["value_from"] else r["v"]
        if m["multiplier_key"]:
            mh = src.find(m["multiplier_key"], m["multiplier_item"] or None)
            if len(mh) != 1 or not src.permitted(mh[0]):
                raise BuildError("%s: 換算の行が決まらない：%s" % (tgt, m["multiplier_key"]))
            src.note_cited(mh[0])
            mult, mrow = (_from_text(mh[0], m["multiplier_from"]) if m["multiplier_from"] else mh[0]["v"]), mh[0]
        else:
            mult, mrow = _num(m["multiplier"]), None
        amount = v * mult
        used_by.setdefault(r["demand_key"] if m["basis"] != "chapter10" else dk, []).append(tgt)
        if mrow is not None and mrow["demand_key"]:
            used_by.setdefault(mrow["demand_key"], []).append(tgt + "（換算）")
        rec_src = {"reliability": r["reliability"], "data_class": data_class(r), "demand_key": dk, "demand_status": status.get(dk, ""),
                   "rights_class": r["rights_class"], "source_org": r["source_org"], "source_item": r["item"],
                   "source_value": r["v"], "source_unit": r["unit"], "source_year": r.get("reference_year", ""),
                   "stated_in_row": ("%g（%s）" % (v, m["value_from"].split(":", 1)[0])) if m["value_from"] else "",
                   "conversion": m["multiplier_basis"] or ("×1" if mult == 1 else "×%g" % mult),
                   "conversion_row": (mrow["factor_key"] + " / " + mrow["item"] + " = %g（%s）" % (mrow["v"], mrow["reliability"])) if mrow else ""}
        table.append(dict({"target": tgt, "slot": slot, "value": amount, "unit": m["unit"], "gas": m["gas"],
                           "db_factor_key": r["factor_key"], "url": _url(r), "basis": m["basis"], "note": m["note"]}, **rec_src))
        if kind == "gwp":
            gwp[tgt.split(":")[1]] = amount
            continue
        if kind == "mass":
            # F1: mass per unit of a class (kg per m3 / m2), stated by the row that also gives its factor (or the DB's
            # DEF density). The bridge derives ordered / installed masses with it and passes it as the row's conversion
            cls_, u_ = tgt.split(":", 1)[1].split(".")
            profile["mass"].setdefault(cls_, {})[u_] = amount
            continue
        if kind == "field":
            fid = tgt.split(":", 1)[1]
            rng = _range(next((p["notes"] for p in _rows(SRC / "provisional_fill.csv")
                               if p["factor_key"] == r["factor_key"] and p["item"] == r["item"]), "")) if r["kind"] == "PROVISIONAL" else None
            fields[fid] = dict({"value": amount, "unit": m["unit"], "note": m["note"], "url": _url(r),
                                "low": rng[0] * mult if rng else None, "high": rng[1] * mult if rng else None}, **rec_src)
            continue
        parts = slot.split(".")
        if kind == "eol":
            stage, cat = ("C4" if parts[2] == "LANDFILL" else "C3"), "END_OF_LIFE_ROUTE"
        elif kind == "water":
            stage, cat = "B7", WATER_META[parts[1]]
        elif kind == "equipment":
            stage, cat = ("A1-A3", "EQUIPMENT") if parts[2] == "factor" else ("C3", "EQUIPMENT_END_OF_LIFE")
        else:
            stage, cat = SLOT_META[kind]
            if kind == "material" and m["unit"] == "kg":
                cat = "MATERIAL_GENERIC_PER_MASS"
        ga = {g: 0.0 for g in GASES}
        ga["CO2" if m["gas"] in ("CO2", "CO2e") else m["gas"]] += amount
        if tgt in factors:                                    # a second gas of the same factor (sewage: CH4 + N2O)
            rec = factors[tgt]
            for g in GASES:
                rec["gas_amounts"][g] += ga[g]
            rec["source_item"] += " ＋ " + r["item"]
            rec["boundary"] += "; + " + m["gas"]
            continue
        factors[tgt] = dict({
            "factor_id": tgt, "value": None, "unit": m["unit"], "stages": [stage], "gas_amounts": ga,
            "licence_status": "PERMITTED_PUBLIC",
            "licence_basis": ("rights class 1 (%s; db_incorporation=yes)" % (r["licence_name"] or "open licence")) if r["rights_class"] == "1"
            else ("value set by this study (%s), published with its derivation" % r["reliability"]) if r["source_org"].startswith("this study")
            else "rights class 3: single value cited with its source (the study's rule: only values used in a calculation)",
            "source_tag": "WLC-COEF-DB:%s" % r["factor_key"], "source_url": _url(r), "release_year": _year(r),
            "region": r["region"], "valid_until": None,
            "boundary": "declared unit 1 %s; stage %s; source modules: %s; GHG: %s" % (m["unit"], stage, r["modules"], m["gas"]),
            "quality_score": r["reliability"], "category": cat}, **rec_src)
        if kind == "material":
            profile["material"].setdefault(parts[1], {})[parts[2]] = tgt
        elif kind == "delivery":
            profile["delivery"][parts[1]] = tgt
        elif kind == "eol":
            profile["eol"].setdefault(parts[1], {})[parts[2]] = tgt
        elif kind == "transport":
            profile["transport"][parts[1]] = tgt
        elif kind == "haul":
            profile["haul"] = tgt
        elif kind in ("fuel", "op", "water"):
            profile[kind][parts[1]] = tgt
        elif kind == "equipment":
            e = profile["equipment"].setdefault(parts[1], {"factor": None, "eol": None, "delivery": None, "install": None})
            e[parts[2]] = tgt
    gwp_basis = {g: 1.0 for g in GASES}
    for rec in factors.values():
        rec["value"] = sum(rec["gas_amounts"][g] * gwp.get(g, gwp_basis[g]) for g in GASES)
    if set(gwp) != set(GASES):
        raise BuildError("GWP が足りない：%s" % sorted(set(GASES) - set(gwp)))
    # ---- every demand row: its representative value (the kind its status says) ---------------------------------------
    standard, ledger = {}, []
    for d in demand:
        dk, st = d["demand_key"], status[d["demand_key"]]
        r = first_row.get(dk) or representative(src, dk, st)        # the row the calculation uses, else the study's pick
        uses = sorted(set(used_by.get(dk, [])))
        row = {"demand_key": dk, "item": d["item"], "category": d["category"], "research_status": st,
               "connected": "yes" if r else "no", "connected_kind": r["kind"] if r else "", "reliability": r["reliability"] if r else "",
               "data_class": data_class(r) if r else "", "value": r["v"] if r else "", "unit": r["unit"] if r else "",
               "region": r["region"] if r else "", "rights_class": r["rights_class"] if r else "",
               "source": (r["source_org"] + " / " + r["item"]) if r else "", "url": r["url"] if r else "",
               "used_in_calculation": "; ".join(uses), "not_in_calculation_reason": ""}
        if r is None:
            classes = sorted({x["rights_class"] for x in src.rows if x["demand_key"] == dk and x["kind"] == KIND_OF_STATUS[st]})
            row["not_in_calculation_reason"] = ("この種類（%s）の値は権利区分 %s だけで、公開アプリには出せない（利用制限のある原データは公開しない）"
                                                % (st, "・".join(classes) or "?"))
        else:
            src.note_cited(r)
            standard[dk] = {k: row[k] for k in ("item", "research_status", "connected_kind", "reliability", "data_class", "value",
                                                  "unit", "region", "rights_class", "source", "url")}
            standard[dk]["used_in_calculation"] = uses
            if not uses:
                row["not_in_calculation_reason"] = DOUBLE_COUNT.get(dk) or "アプリの画面にこの係数を使う欄・枠が無い（UI・評価単位は変えない指示）。参照データとして登録"
                standard[dk]["not_in_calculation_reason"] = row["not_in_calculation_reason"]
        ledger.append(row)
    conn = [x for x in ledger if x["connected"] == "yes"]
    bad = [x["demand_key"] for x in conn if x["connected_kind"] != KIND_OF_STATUS[x["research_status"]]]
    if bad:
        raise BuildError("状態と違う種類で接続した需要：%s" % bad)
    n = len(ledger)
    research = Counter(x["research_status"] for x in ledger)
    connected = Counter(x["research_status"] for x in conn)
    summary = {"demand_rows": n, "research_composition": {k: research[k] for k in ("REAL", "ESTIMATE", "PROVISIONAL")},
               "research_share": {k: round(100.0 * research[k] / n, 1) for k in ("REAL", "ESTIMATE", "PROVISIONAL")},
               "connected_rows": len(conn), "connected_composition": {k: connected[k] for k in ("REAL", "ESTIMATE", "PROVISIONAL")},
               "not_connected": [x["demand_key"] for x in ledger if x["connected"] == "no"],
               "used_in_calculation": sum(1 for x in conn if x["used_in_calculation"]),
               "factors": len(factors), "field_defaults": len(fields),
               "factor_data_class": dict(Counter(f["data_class"] for f in factors.values())),
               "cited_class3_values": len(src.used_cited)}
    sha = hashlib.sha256((SRC / "factor_db_public.csv").read_bytes()).hexdigest()
    conversions = json.loads((APP_BASE / "samples" / "refset_fictional.json").read_text(encoding="utf-8"))["data"]["unit_conversions"]
    if not all(c["basis"].startswith("DEFINITION") for c in conversions):
        raise BuildError("単位換算は定義のものだけを使う")
    refset = {
        "format": "lca-refset/1", "name": NAME, "version": VERSION, "data_kind": "licensed", "licence_status": "PERMITTED_PUBLIC",
        "source_note": ("LCA 研究の係数セット（需要 124 行、充足率 100%%：実データ %d・推定 %d・暫定 %d）を、研究の対応表・採用基準のまま接続した"
                        "（wlc_essential_structure/09_coefficients、コミット %s、DB の SHA-256 %s…）。需要ごとに研究の状態どおりの種類の値"
                        "（実データ／推定／暫定）を 1 つ使う。公開の条件も研究のまま：区分 1、区分 3 は出典つきの引用値、研究の推定・暫定値だけ。"
                        "区分 2・4・5 の値は入れていない。値の再推定・再分類はしていない（換算は単位の定義と DB の定義値の密度だけ）。"
                        % (research["REAL"], research["ESTIMATE"], research["PROVISIONAL"], SOURCE_COMMIT, sha[:16])),
        "wlcstudio_profile": profile, "wlcstudio_defaults": fields,
        "data": {"gases": GASES, "gwp": gwp, "unit_conversions": conversions, "factors": factors, "price_index": {},
                 "standard_values": standard},
    }
    return {"refset": refset, "table": table, "ledger": ledger, "summary": summary, "profile": profile, "src": src}


def unconnected(profile):
    """Every slot of the app (the fictional fixture's full slot list) that the connected set does not fill: UNKNOWN."""
    import sys
    if str(HERE.parents[1]) not in sys.path:
        sys.path.insert(0, str(HERE.parents[1]))
    from wlcstudio.bridge import factor_profile
    fp = factor_profile(json.loads((APP_BASE / "samples" / "refset_fictional.json").read_text(encoding="utf-8")))["profile"]
    out = []
    mass = profile.get("mass") or {}
    to_kg = {"kg": 1.0, "t": 1000.0}

    def kgp(cls, u):
        return to_kg.get(u) or (mass.get(cls) or {}).get(u)

    def usable(cls, u):              # a factor in u, or one reached by the F1 mass conversion (as the bridge does)
        for fu in profile["material"].get(cls, {}):
            if fu == u or (fu in to_kg and u in to_kg) or (kgp(cls, u) and kgp(cls, fu)):
                return True
        return False
    for cls, units in sorted(fp["material"].items()):
        for u in sorted(units):
            if not usable(cls, u):
                out.append({"slot": "material.%s.%s" % (cls, u),
                            "reason": "この単位の値も、換算に使える DB の密度・面密度も無い（仮定しない）。%s" % (
                                "ほかの単位（%s）なら計算できる" % "・".join(sorted(profile["material"][cls])) if cls in profile["material"] else "")})
    for cls in sorted(fp["delivery"]):
        if cls not in profile["delivery"]:
            out.append({"slot": "delivery.%s" % cls, "reason": "製品別の搬入係数が無い（距離と手段を入れればトンキロで計算できる）"})
    for cls in sorted(fp["install"]):
        out.append({"slot": "install.%s" % cls, "reason": "材料別の施工（A5）の係数は需要台帳に無い"})
    for cls, routes in sorted(fp["eol"].items()):
        for route in sorted(routes):
            if route not in profile["eol"].get(cls, {}):
                out.append({"slot": "eol.%s.%s" % (cls, route), "reason": "この材料・経路の処理の需要が無い、または値が C2 と重なる"})
    for trade in sorted(fp["equipment"]):
        e = profile["equipment"].get(trade, {})
        for part in ("delivery", "install", "eol"):
            if not e.get(part):
                out.append({"slot": "equipment.%s.%s" % (trade, part),
                            "reason": {"delivery": "設備の搬入係数は需要台帳に無い", "install": "設備の施工係数は需要台帳に無い",
                                       "eol": "廃棄時の比を掛ける質量あたりの製造値が無い（1 台あたりの値だけ）"}[part]})
    for name in sorted(set(fp["water"]) - set(profile["water"])):
        out.append({"slot": "water.%s" % name, "reason": "日本の実データは廃プラの焼却だけで、一般廃棄物の全量には当てられない（参照データとして登録）"})
    return out


def _write_csv(path, rows):
    with Path(path).open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--private", help="the study's private database (class 3 values are read; class 2/4/5 never)")
    a = ap.parse_args(argv)
    res = build(a.private)
    if a.private:
        cols = list(_rows(SRC / "factor_db_public.csv")[0].keys())
        rows = []
        for r in sorted(res["src"].used_cited.values(), key=_key):
            rr = {c: r.get(c, "") for c in cols}
            rr["value"] = res["src"].private.get(_key(r)) or r["value"]          # the value as the source states it
            rows.append(rr)
        _write_csv(SRC / "cited_values.csv", rows)
        res = build(None)                                     # the public build must give the same result from the files
    OUT.write_text(json.dumps(res["refset"], ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    _write_csv(HERE / "connection_table.csv", res["table"])
    _write_csv(HERE / "connection_ledger.csv", res["ledger"])
    _write_csv(HERE / "unconnected.csv", unconnected(res["profile"]))
    (HERE / "connection_summary.json").write_text(json.dumps(res["summary"], ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(res["summary"], ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
