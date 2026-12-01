"""Build the public reference set of WLC Studio from the coefficient database of the LCA study.

    python3 -B -m wlcstudio.coefficients.build_refset            (from 23_WLC_STUDIO_APP)

Input (reused as is, nothing re-estimated):
  source/factor_db_public.csv  the public coefficient database of the study (branch claude/amazing-lovelace-ydhlab,
                               wlc_essential_structure/09_coefficients/factor_db_public.csv, commit 0c989ab)
  mapping.csv                  the correspondence table: which database row serves which factor slot of the app

Rules (the adoption rules of the study, applied mechanically and checked here):
  * only rows with rights class 1 and db_incorporation = yes (licences that allow use in a public app);
    class 2 / 3 / 4 / 5 rows are refused even when the mapping names them;
  * a mapping row must find exactly one database row with a numeric value (factor_key + item prefix + unit);
  * the only arithmetic is unit definitions (kg/t, t/kL = kg/L, t/GJ = kg/MJ) and the database's own DEF density
    (concrete 2350 kg/m3); no density, distance or share is assumed — a slot that would need one is not created;
  * the reliability of the database row is kept on every factor: 実データ (Japan), 実データ（海外の代用）, 推定, 暫定;
  * slots of the app that no permitted row serves are left out of the set: the app reports them as UNKNOWN
    (missing reference data), never as 0.

Output:
  refset_public.json      lca-refset/1 with data_kind "licensed" and a wlcstudio_profile
  connection_table.csv    one line per connected factor (database row, conversion, reliability)
  unconnected.csv         every factor slot of the app that stays UNKNOWN, with the reason
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP_BASE = HERE.parents[2] / "12_APP_BASE"
DB = HERE / "source" / "factor_db_public.csv"
MAPPING = HERE / "mapping.csv"
OUT = HERE / "refset_public.json"
SOURCE_COMMIT = "0c989ab"
NAME, VERSION = "wlc-coefficient-db-public", "2026-12-01.1"

GASES = ["CO2", "CH4", "N2O", "SF6"]            # the gases whose GWP the database has as a class-1 value
GWP_ROWS = {"CO2": "gwp_co2", "CH4": "gwp_ch4_ar5_jp", "N2O": "gwp_n2o_ar5_jp", "SF6": "gwp_sf6_ar5_jp"}
# stage and category of each slot kind (the structure of the app, not a value)
SLOT_META = {"material": ("A1-A3", "MATERIAL_GENERIC_PER_MASS"), "delivery": ("A4", "DELIVERY_PER_QUANTITY"),
             "transport": ("A4", "TRANSPORT"), "haul": ("C2", "WASTE_HAUL"), "fuel": ("A5", "SITE_FUEL"),
             "op": ("B6", "OPERATION_FUEL"), "eol": (None, "END_OF_LIFE_ROUTE")}
WATER_META = {"water": "WATER", "sewage": "SEWAGE", "municipal_waste": "MUNICIPAL_WASTE"}


class BuildError(ValueError):
    pass


def _rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def _num(s):
    try:
        x = float(str(s).strip())
    except (TypeError, ValueError):
        return None
    return x if x == x and abs(x) != float("inf") else None


def _year(r):
    m = re.search(r"(19|20)\d\d", r.get("reference_year") or "") or re.search(r"(19|20)\d\d", r.get("retrieved") or "")
    return int(m.group(0)) if m else None


def permitted(r) -> bool:
    return (r.get("rights_class") or "").strip() == "1" and (r.get("db_incorporation") or "").strip() == "yes"


def reliability_label(r) -> str:
    rel = r["reliability"]
    if rel == "CONFIRMED":
        return "実データ" if "japan" in (r.get("region") or "").lower() else "実データ（海外の代用）"
    if rel == "ESTIMATE":
        return "推定"
    if rel == "DEF":
        return "定義値"
    return "暫定"


def pick(db, key, item_prefix=None, unit=None):
    c = [r for r in db if r["factor_key"] == key and (item_prefix is None or r["item"].startswith(item_prefix))
         and (unit is None or r["unit"] == unit) and _num(r["value"]) is not None]
    if len(c) != 1:
        raise BuildError("対応表の行が DB の 1 行に決まらない：%s / %s / %s → %d 行" % (key, item_prefix, unit, len(c)))
    r = c[0]
    if not permitted(r):
        raise BuildError("公開アプリに組み込めない区分の行（区分 %s, db_incorporation=%s）：%s"
                         % (r["rights_class"], r["db_incorporation"], key))
    return r


def build(db_path=DB, mapping_path=MAPPING):
    db = _rows(db_path)
    mapping = _rows(mapping_path)
    gwp = {g: _num(pick(db, k)["value"]) for g, k in GWP_ROWS.items()}
    factors, table = {}, []
    profile = {"material": {}, "delivery": {}, "install": {}, "eol": {}, "transport": {}, "haul": None,
               "fuel": {}, "op": {}, "water": {}, "equipment": {}}
    for m in mapping:
        fid, slot, unit = m["factor_id"], m["slot"], m["unit"]
        r = pick(db, m["db_factor_key"], m["db_item_prefix"], m["db_unit"])
        v = _num(r["value"])
        if m["multiplier_key"]:
            mr = pick(db, m["multiplier_key"])
            mult, mult_rel = _num(mr["value"]), mr["reliability"]
        else:
            mult, mult_rel = _num(m["multiplier"]), ""
        if mult is None:
            raise BuildError("換算の倍率がない：%s" % fid)
        amount = v * mult
        gas = m["gas"]
        if gas in ("CO2e", "CO2"):
            gas_amounts = {g: (amount if g == "CO2" else 0.0) for g in GASES}
            value = amount
        else:
            gas_amounts = {g: (amount if g == gas else 0.0) for g in GASES}
            value = amount * gwp[gas]
        parts = slot.split(".")
        kind = parts[0]
        if kind == "eol":
            stage = "C4" if parts[2] == "LANDFILL" else "C3"
            category = SLOT_META["eol"][1]
        elif kind == "water":
            stage, category = "B7", WATER_META[parts[1]]
        else:
            stage, category = SLOT_META[kind]
            if kind == "material" and unit != "kg":
                category = "MATERIAL_GENERIC"
        rel = reliability_label(r)
        factors[fid] = {
            "factor_id": fid, "value": value, "unit": unit, "stages": [stage], "gas_amounts": gas_amounts,
            "licence_status": "PERMITTED_PUBLIC",
            "licence_basis": "rights class 1 (%s; db_incorporation=yes)" % (r["licence_name"] or "open licence"),
            "source_tag": "WLC-COEF-DB:%s" % r["factor_key"], "source_url": r["url"], "release_year": _year(r),
            "region": r["region"], "valid_until": None,
            "boundary": "declared unit 1 %s; stage %s; source modules: %s; GHG basis: %s"
                        % (unit, stage, r["modules"], "CO2e（ガス別内訳なし。CO2 の欄に CO2e で入れた）" if gas == "CO2e" else gas),
            "quality_score": r["reliability"], "category": category,
            "reliability": r["reliability"], "data_class": rel,
            "source_org": r["source_org"], "source_item": r["item"], "source_value": r["value"], "source_unit": r["unit"],
            "conversion": m["multiplier_basis"] or ("×1" if mult == 1 else "×%g" % mult),
            "conversion_reliability": mult_rel}
        if kind == "material":
            profile["material"].setdefault(parts[1], {})[unit] = fid
        elif kind == "delivery":
            profile["delivery"][parts[1]] = fid
        elif kind == "eol":
            profile["eol"].setdefault(parts[1], {})[parts[2]] = fid
        elif kind == "transport":
            profile["transport"][parts[1]] = fid
        elif kind == "haul":
            profile["haul"] = fid
        elif kind == "fuel":
            profile["fuel"][parts[1]] = fid
        elif kind == "op":
            profile["op"][parts[1]] = fid
        elif kind == "water":
            profile["water"][parts[1]] = fid
        table.append({"factor_id": fid, "slot": slot, "value": value, "unit": unit, "stage": stage,
                      "data_class": rel, "reliability": r["reliability"], "db_factor_key": r["factor_key"],
                      "db_item": r["item"], "db_value": r["value"], "db_unit": r["unit"], "conversion": factors[fid]["conversion"],
                      "conversion_reliability": mult_rel, "gas": gas, "region": r["region"], "source_org": r["source_org"],
                      "licence": r["licence_name"], "rights_class": r["rights_class"], "url": r["url"], "note": m["note"]})
    conversions = json.loads((APP_BASE / "samples" / "refset_fictional.json").read_text(encoding="utf-8"))["data"]["unit_conversions"]
    if not all(c["basis"].startswith("DEFINITION") for c in conversions):
        raise BuildError("単位換算は定義のものだけを使う")
    counts = {}
    for t in table:
        counts[t["data_class"]] = counts.get(t["data_class"], 0) + 1
    src_sha = hashlib.sha256(Path(db_path).read_bytes()).hexdigest()
    refset = {
        "format": "lca-refset/1", "name": NAME, "version": VERSION, "data_kind": "licensed",
        "licence_status": "PERMITTED_PUBLIC",
        "source_note": ("LCA 研究の係数データベース（wlc_essential_structure/09_coefficients/factor_db_public.csv、コミット %s、"
                        "SHA-256 %s）から、権利区分 1（公開アプリへの組み込み可）の行だけを対応表 mapping.csv で接続した。"
                        "値の再推定はしていない（換算は単位の定義と DB の定義値の密度だけ）。区分 2〜5 と架空の係数は入れていない。"
                        "内訳：%s。GWP は AR5（算定・報告・公表制度）。" % (SOURCE_COMMIT, src_sha[:16],
                                                                 "、".join("%s %d" % kv for kv in sorted(counts.items())))),
        "wlcstudio_profile": profile,
        "data": {"gases": GASES, "gwp": gwp, "unit_conversions": conversions, "factors": factors,
                 "price_index": {}, "standard_values": {}},
    }
    return refset, table, profile


def unconnected(profile):
    """Every slot the fictional set (the app's full slot list) serves and the public set does not."""
    fict = json.loads((APP_BASE / "samples" / "refset_fictional.json").read_text(encoding="utf-8"))
    sys_path = str(APP_BASE)
    import sys
    if sys_path not in sys.path:
        sys.path.insert(0, sys_path)
    from wlcstudio.bridge import factor_profile
    fp = factor_profile(fict)["profile"]
    out = []
    for cls, units in sorted(fp["material"].items()):
        for u in sorted(units):
            if u not in profile["material"].get(cls, {}):
                why = ("区分 1 の行が無い" if cls not in profile["material"] else
                       "質量あたりの値はあるが、%s への換算に要る密度・面密度の DB 行が無い（仮定しない）。t か kg で入れると計算できる" % u)
                out.append({"slot": "material.%s.%s" % (cls, u), "reason": why})
    for cls in sorted(fp["delivery"]):
        if cls not in profile["delivery"]:
            out.append({"slot": "delivery.%s" % cls, "reason": "数量あたりの配送の区分 1 の行が無い（距離と手段を入れればトンキロで計算できる）"})
    for cls in sorted(fp["install"]):
        out.append({"slot": "install.%s" % cls, "reason": "施工（A5）の材料別の区分 1 の行が無い"})
    for cls, routes in sorted(fp["eol"].items()):
        for route in sorted(routes):
            if route not in profile["eol"].get(cls, {}):
                out.append({"slot": "eol.%s.%s" % (cls, route), "reason": "この材料・処理経路の区分 1 の行が無い"})
    for trade in sorted(fp["equipment"]):
        out.append({"slot": "equipment.%s" % trade, "reason": "設備の台あたりの区分 1 の値が無い（KBOB・EPiC・EPD は区分 2・3）"})
    out.append({"slot": "price_index", "reason": "物価指数の系列が無い（DB は 2020→2025 の比 1.2 の暫定値だけ）"})
    out.append({"slot": "gwp.HFCs/PFCs/NF3", "reason": "ガス群としての GWP は DB に無い。係数のガス内訳に無いので計算に影響しない（冷媒の GWP は画面の入力）"})
    return out


def main():
    refset, table, profile = build()
    OUT.write_text(json.dumps(refset, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    with (HERE / "connection_table.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(table[0]))
        w.writeheader()
        w.writerows(table)
    un = unconnected(profile)
    with (HERE / "unconnected.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["slot", "reason"])
        w.writeheader()
        w.writerows(un)
    print("factors %d, unconnected slots %d -> %s" % (len(table), len(un), OUT.name))


if __name__ == "__main__":
    main()
