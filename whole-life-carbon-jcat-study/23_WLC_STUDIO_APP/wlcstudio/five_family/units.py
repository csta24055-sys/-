"""The 70 independent evaluation units computed with the five families (F1-F5) and the common internal mechanism G.

Input: a ``synth.model.Scenario`` (the engine input model that lcaapp.convert already builds from the WLC Studio
document; only the data classes are used, not the legacy engine). Output: the same result dictionary as the
frozen reference calculation / the legacy unified System (same unit ids and keys), plus ``_pending``: every row
that could not be computed, with its unit, row path, missing inputs (UNKNOWN) or domain violations (0).

Family of each unit: registry/units70.csv (family_primary / family_components). Layers: L0 G (9), L1 auxiliary
(15), L2 direct (21), L3 final aggregation (4), L4 derived R = F1 on totals (5), L5 breakdown (6), L6 reference (10).
Only the 21 direct units enter the stage vector (X-02, F5, with the B2/B6 transfer); auxiliary, breakdown,
reference and derived values are never added to the totals.
"""
from __future__ import annotations

from . import ops
from .ops import F2, Row, closed_rate, finite_nonneg, half_open_rate, positive

STAGES = ("A1-A3", "A4", "A5", "B1", "B2", "B3", "B4", "B5", "B6", "B7", "C1", "C2", "C3", "C4")
GRID, REFRIGERANT = "GRID", "REFRIGERANT"


def _model():
    from .engine_model import model
    return model


class Ctx:
    """One evaluation: scenario, period, results so far, pending rows."""

    def __init__(self, scn, baselines=None, forced=None):
        self.scn, self.m = scn, _model()
        self.forced = forced or {}
        self.T = scn.boundary.study_period
        self.res: dict = {}
        self.pending: list[dict] = []
        self.baselines = baselines

    # ---- G: factor gate (G-10 unit, G-11 licence, G-12 stage) as tri-state conditions of a row -----------------
    def factor(self, row: Row, fid, stage, act_unit, extra=(), key="factor_id"):
        scn = self.scn
        if fid is None:
            row.lack("%s.%s" % (row.path, key))
            return None
        rec = scn.factors.get(fid)
        if rec is None:
            row.lack("factors{%s}" % fid)
            return None
        bad = False
        if rec.licence_status not in self.m.ALLOWED_LICENCE_STATES:
            row.fail("factors{%s}" % fid, "G-11 使用許諾なし")
            bad = True
        if rec.stages != [stage]:
            row.fail("factors{%s}.stages" % fid, "G-12 段階が %s でない" % stage)
            bad = True
        if act_unit is None:
            row.lack("%s.unit" % row.path)
            return None
        conv = self.m.conversion_factor(scn.unit_conversions, act_unit, rec.unit, extra)
        if conv is None:
            row.fail("%s.unit" % row.path, "G-10 %s → %s に換算できない" % (act_unit, rec.unit))
            return None
        return None if bad else (rec, conv)

    def convert(self, a, b, extra=()):
        return self.m.conversion_factor(self.scn.unit_conversions, a, b, extra)

    def park(self, uid, row: Row):
        """a row that is not computed: pending (UNKNOWN) or invalid (0). It is never counted as zero emission."""
        self.pending.append({"unit": uid, "row": row.path, "status": "invalid" if row.invalid else "unknown",
                             "missing": list(dict.fromkeys(row.missing)), "invalid": list(dict.fromkeys(row.invalid))})


def _nn(row, v, key):
    return row.need(v, key, finite_nonneg, "G-07 0 以上の有限値")


# ================================================================================ L0 G (SYS-01..04)
def _state(c, owner, name, value):
    m = c.m
    declared = m.value_state(c.scn, owner, name)
    if value is None:
        return m.STATE_MISSING
    if declared == m.STATE_DERIVED:
        return m.STATE_DERIVED
    if value == 0:
        return m.STATE_EXPLICIT_ZERO
    return declared


def sys_01(c):
    scn, m = c.scn, c.m
    counts = {s: 0 for s in m.VALUE_STATES}
    missing = []

    def see(owner, name, value, path):
        st = _state(c, owner, name, value)
        counts[st] += 1
        if st == m.STATE_MISSING:
            missing.append(path)
    see(scn.project, "gross_floor_area", scn.project.gross_floor_area, "project.gross_floor_area")
    for i, row in enumerate(scn.materials):
        for name in ("quantity", "waste_rate", "reuse_rate", "material_life", "repair_rate", "refresh_cycle"):
            see(row, name, getattr(row, name), f"materials[{i}].{name}")
        tr, eol = row.transport, row.end_of_life
        see(row, "transport.mass_t", tr.mass_t, f"materials[{i}].transport.mass_t")
        see(row, "transport.distance_km", tr.distance_km, f"materials[{i}].transport.distance_km")
        see(row, "end_of_life.mass_kg", eol.mass_kg, f"materials[{i}].end_of_life.mass_kg")
    for i, eq in enumerate(scn.equipment):
        for name in ("quantity", "service_life", "repair_rate", "end_of_life_mass_kg"):
            value = getattr(eq, name)
            if name == "service_life" and value is None and eq.replacement_event_list is not None:
                continue
            see(eq, name, value, f"equipment[{i}].{name}")
    for i, dev in enumerate(scn.refrigerants):
        for name in ("charge_mass_kg", "gwp", "annual_leak_rate", "replacement_loss_rate", "end_of_life_recovery_rate"):
            see(dev, name, getattr(dev, name), f"refrigerants[{i}].{name}")
        if dev.service_life is None and dev.change_years is None:
            see(dev, "service_life", None, f"refrigerants[{i}].service_life")
    site = scn.construction
    see(site, "electricity_kwh", site.electricity_kwh, "construction.electricity_kwh")
    for i, fuel in enumerate(site.fuels):
        see(site, f"fuels[{i}].quantity", fuel.quantity, f"construction.fuels[{i}].quantity")
    for i, waste in enumerate(site.waste_streams):
        see(site, f"waste_streams[{i}].mass_kg", waste.mass_kg, f"construction.waste_streams[{i}].mass_kg")
    end = scn.end_of_life
    for i, act in enumerate(end.demolition_activities):
        see(end, f"demolition_activities[{i}].quantity", act.quantity, f"end_of_life.demolition_activities[{i}].quantity")
    for i, haul in enumerate(end.waste_hauls):
        see(end, f"waste_hauls[{i}].mass_t", haul.mass_t, f"end_of_life.waste_hauls[{i}].mass_t")
        see(end, f"waste_hauls[{i}].distance_km", haul.distance_km, f"end_of_life.waste_hauls[{i}].distance_km")
    return {"ok": not missing, "counts": counts, "violations": missing}


def _grid_unit(grid):
    if grid.unit is None:
        return None
    head, sep, tail = grid.unit.partition("/")
    return tail if sep and head == "kgCO2e" and tail else None


def _annual_unit(unit):
    if unit is None:
        return None
    head, sep, tail = unit.partition("/")
    return head if sep and tail == "year" else None


def _factor_uses(c):
    scn, m = c.scn, c.m
    for i, row in enumerate(scn.materials):
        base = f"materials[{i}]"
        qu, extra, tr, eol = row.quantity_unit, row.conversions, row.transport, row.end_of_life
        if row.composition is not None:
            yield f"{base}.quantity_unit", qu, "UNIT:kg", extra, None
            for comp in row.composition:
                yield f"{base}.composition", "kg", comp.factor_id, (), "A1-A3"
        else:
            yield f"{base}.quantity_unit", qu, row.factor_id, extra, "A1-A3"
        if tr.delivery_factor_id is not None:
            yield f"{base}.quantity_unit", qu, tr.delivery_factor_id, extra, "A4"
        else:
            yield f"{base}.transport", "tkm", tr.factor_id, (), "A4"
        if row.installation_factor_id is not None:
            yield f"{base}.quantity_unit", qu, row.installation_factor_id, extra, "A5"
        yield f"{base}.end_of_life", "tkm", eol.haul_factor_id, (), "C2"
        for route in eol.routes:
            yield f"{base}.end_of_life", "kg", route.factor_id, (), "C4" if route.route == "LANDFILL" else "C3"
    for i, eq in enumerate(scn.equipment):
        base = f"equipment[{i}]"
        yield f"{base}.quantity_unit", eq.quantity_unit, eq.factor_id, (), "A1-A3"
        if eq.delivery_factor_id is not None:
            yield f"{base}.quantity_unit", eq.quantity_unit, eq.delivery_factor_id, (), "A4"
        if eq.installation_factor_id is not None:
            yield f"{base}.quantity_unit", eq.quantity_unit, eq.installation_factor_id, (), "A5"
        if eq.eol_factor_id is not None:
            yield f"{base}.end_of_life", "kg", eq.eol_factor_id, (), "C3"
    site = scn.construction
    gu = _grid_unit(scn.operation.grid)
    yield "construction.electricity", "kWh", f"UNIT:{gu}", (), None
    for i, fuel in enumerate(site.fuels):
        yield f"construction.fuels[{i}].unit", fuel.unit, fuel.factor_id, fuel.conversions, "A5"
    for i, waste in enumerate(site.waste_streams):
        yield f"construction.waste_streams[{i}]", "kg", waste.factor_id, (), "A5"
    op, ww = scn.operation, scn.water_waste
    eu = _annual_unit(op.electricity.unit)
    yield "operation.electricity", eu, f"UNIT:{gu}", (), None
    yield "operation.onsite_generation", _annual_unit(op.onsite_generation.unit), f"UNIT:{eu}", (), None
    yield "operation.onsite_export", _annual_unit(op.onsite_export.unit), f"UNIT:{eu}", (), None
    yield "operation.gas", _annual_unit(op.gas.unit), op.gas_factor_id, (), "B6"
    yield "operation.oil", _annual_unit(op.oil.unit), op.oil_factor_id, (), "B6"
    yield "operation.district_heat", _annual_unit(op.district_heat.unit), op.district_heat_factor_id, (), "B6"
    yield "water_waste.water", _annual_unit(ww.water.unit), ww.water_factor_id, (), "B7"
    yield "water_waste.sewage", _annual_unit(ww.sewage.unit), ww.sewage_factor_id, (), "B7"
    yield "water_waste.municipal_waste", _annual_unit(ww.municipal_waste.unit), ww.waste_factor_id, (), "B7"
    for i, act in enumerate(scn.end_of_life.demolition_activities):
        yield f"end_of_life.demolition_activities[{i}].unit", act.unit, act.factor_id, (), "C1"
    for i, haul in enumerate(scn.end_of_life.waste_hauls):
        yield f"end_of_life.waste_hauls[{i}]", "tkm", haul.factor_id, (), "C2"
    cu = scn.summary_quantities.concrete_uptake_factor_id
    if cu is not None:
        yield "summary_quantities.concrete_uptake", "m3", cu, (), m.STAGE_MEMO
    for i, item in enumerate(scn.cost_items):
        yield f"cost_items[{i}]", item.currency, item.factor_id, (), "A1-A3"


def sys_02(c):
    violations, stage_mismatches = set(), set()
    n = 0
    for path, act_unit, fid, extra, stage in _factor_uses(c):
        n += 1
        if isinstance(fid, str) and fid.startswith("UNIT:"):
            target = fid[5:]
            if act_unit is None or target == "None" or c.convert(act_unit, target, extra) is None:
                violations.add(path)
            continue
        if act_unit is None:
            violations.add(path)
            continue
        rec = c.scn.factors.get(fid) if fid is not None else None
        if rec is None:
            continue
        if c.convert(act_unit, rec.unit, extra) is None:
            violations.add(path)
        if rec.stages != [stage]:
            stage_mismatches.add(f"factors{{{fid}}}.stages")
    return {"ok": not violations and not stage_mismatches, "n_checked": n, "violations": sorted(violations),
            "stage_mismatches": sorted(stage_mismatches)}


def sys_03(c):
    m, scn = c.m, c.scn
    bad: dict = {}
    n = 0
    for path, fid in m.factor_references(scn):
        n += 1
        if fid is None:
            key = f"{path} (no factor)"
        else:
            rec = scn.factors.get(fid)
            if rec is None:
                key = f"factors{{{fid}}} (no record)"
            elif rec.licence_status not in m.ALLOWED_LICENCE_STATES or not rec.source_url:
                key = f"factors{{{fid}}}.licence_status"
            else:
                continue
        bad[key] = bad.get(key, 0) + 1
    n += 1
    if scn.operation.grid.licence_status not in m.ALLOWED_LICENCE_STATES:
        bad["operation.grid"] = 1
    return {"ok": not bad, "n_checked": n, "violations": sorted(bad), "n_references_affected": sum(bad.values())}


def sys_04(c):
    p = c.scn.project
    total = 0.0
    for use in sorted(p.use_area_breakdown):
        total += p.use_area_breakdown[use]
    area = p.gross_floor_area
    if area is None or not area > 0.0:
        return {"ok": False, "status": "INVALID", "sum": total, "residual": None}
    residual = area - total
    return {"ok": abs(residual) <= 1e-9 * area, "status": "EVALUATED", "sum": total, "residual": residual}


# ================================================================================ L1 auxiliary: quantities, factors
def a13_05(c):
    """F1: ordered / installed quantity (gross-up 1/(1-w) or (1-w))."""
    q_ord, q_inst = [], []
    skipped = 0
    for i, mrow in enumerate(c.scn.materials):
        row = Row(f"materials[{i}]")
        _nn(row, mrow.quantity, row.path + ".quantity")
        row.need(mrow.waste_rate, row.path + ".waste_rate", half_open_rate, "G-05 0 <= w < 1")
        if not row.ok:
            q_ord.append(None)
            q_inst.append(None)
            skipped += 1
            c.park("A13-05", row)
        elif mrow.quantity_basis == "DESIGN":
            q_inst.append(mrow.quantity)
            q_ord.append(ops.f1_gross_up(mrow.quantity, mrow.waste_rate))
        else:
            q_ord.append(mrow.quantity)
            q_inst.append(mrow.quantity * (1.0 - mrow.waste_rate))
    return {"q_ord": q_ord, "q_inst": q_inst, "n_skipped": skipped}


def x_13(c):
    """F1 (reference value): net order with reuse of offcuts."""
    q_ord, q_inst = c.res["A13-05"]["q_ord"], c.res["A13-05"]["q_inst"]
    net, disposed = [], []
    for i, mrow in enumerate(c.scn.materials):
        rho = mrow.reuse_rate
        if q_ord[i] is None or rho is None or not 0.0 <= rho <= 1.0:
            net.append(None)
            disposed.append(None)
            continue
        d = (q_ord[i] - q_inst[i]) * (1.0 - rho)
        disposed.append(d)
        net.append(q_inst[i] + d)
    return {"by_item": net, "waste_by_item": disposed}


def a13_02(c):
    """F2 weighted: composite factor = sum_j fraction_j * conv_j * factor_j (fractions must sum to 1, G-13)."""
    out, parts = [], []
    invalid = 0
    for i, mrow in enumerate(c.scn.materials):
        if mrow.composition is None:
            out.append(None)
            parts.append(None)
            continue
        row = Row(f"materials[{i}].composition")
        total_fraction = 0.0
        value = 0.0
        weights = []
        for comp in mrow.composition:
            hit = c.factor(row, comp.factor_id, "A1-A3", "kg")
            frac_ok = comp.mass_fraction is not None and finite_nonneg(comp.mass_fraction)
            if hit is None or not frac_ok:
                if not frac_ok:
                    row.need(comp.mass_fraction, row.path + ".mass_fraction", finite_nonneg, "G-13")
                break
            total_fraction += comp.mass_fraction
            value += comp.mass_fraction * hit[1] * hit[0].value
            weights.append((comp.factor_id, comp.mass_fraction, hit[1]))
        if not row.ok or abs(total_fraction - 1.0) > 1e-6:
            if row.ok:
                row.fail(row.path, "G-13 構成比の合計が 1 でない")
            out.append(None)
            parts.append(None)
            invalid += 1
            c.park("A13-02", row)
        else:
            out.append(value)
            parts.append(weights)
    return {"by_item": out, "n_invalid": invalid, "_parts": parts}


def _epd_applies(c, mrow, row):
    epd = mrow.epd
    if epd is None:
        return None
    rec = c.scn.factors.get(epd.factor_id) if epd.factor_id is not None else None
    if rec is None or epd.declared_stages != rec.stages or epd.declared_unit != rec.unit or epd.valid_until != rec.valid_until:
        return None
    if rec.valid_until is None or rec.valid_until < c.scn.project.assessment_date:
        return None
    probe = Row(row.path)
    return c.factor(probe, epd.factor_id, "A1-A3", mrow.quantity_unit, mrow.conversions)


def x_15(c):
    """F1 select (priority EPD -> composite -> generic, made exclusive)."""
    composite = c.res["A13-02"]["by_item"]
    kind, factor, conv = [], [], []
    unresolved = declined = 0
    rows = []
    for i, mrow in enumerate(c.scn.materials):
        row = Row(f"materials[{i}]")
        k = f = cv = None
        epd = _epd_applies(c, mrow, row)
        if mrow.epd is not None and epd is None:
            declined += 1
        if epd is not None:
            k, f, cv = "EPD", epd[0].value, epd[1]
        elif mrow.composition is not None:
            cv = c.convert(mrow.quantity_unit, "kg", mrow.conversions)
            if composite[i] is not None and cv is not None:
                k, f = "COMPOSITE", composite[i]
            else:
                if cv is None:
                    row.fail(row.path + ".quantity_unit", "G-10 kg に換算できない")
                else:
                    row.fail(row.path + ".composition", "複合係数が作れない（A13-02）")
                cv = None
        else:
            hit = c.factor(row, mrow.factor_id, "A1-A3", mrow.quantity_unit, mrow.conversions)
            if hit is not None:
                k, f, cv = "GENERIC", hit[0].value, hit[1]
        if k is None:
            unresolved += 1
        kind.append(k)
        factor.append(f)
        conv.append(cv)
        rows.append(row)
    return {"kind": kind, "factor": factor, "conv": conv, "n_unresolved": unresolved, "n_epd_declined": declined,
            "_rows": rows}


# ================================================================================ L2 direct: A1-A3
def _material_stage(c, uid, kinds):
    """F2: ordered quantity x conversion x factor, per material row (A13-01 / A13-03 exclusive by X-15)."""
    q_ord = c.res["A13-05"]["q_ord"]
    rx = c.res["X-15"]
    parts = c.res["A13-02"]["_parts"]
    f2 = F2()
    row_lines = []
    skipped = set()
    for i, mrow in enumerate(c.scn.materials):
        k = rx["kind"][i]
        if k not in kinds:                                      # not this unit's choice: excluded (0), unless unresolved
            if k is None and "GENERIC" in kinds:
                skipped.add(i)
                row = rx["_rows"][i]
                if not (row.missing or row.invalid):
                    row.fail(row.path, "係数を決められない")
                c.park(uid, row)
            f2.skip()
            row_lines.append([])
            continue
        if q_ord[i] is None:                                    # quantity unknown / invalid (A13-05)
            skipped.add(i)
            row = Row(f"materials[{i}]")
            q, w = mrow.quantity, mrow.waste_rate
            _nn(row, q, row.path + ".quantity")
            row.need(w, row.path + ".waste_rate", half_open_rate, "G-05 0 <= w < 1")
            c.park(uid, row)
            f2.skip()
            row_lines.append([])
            continue
        activity = q_ord[i] * rx["conv"][i]
        f2.add(activity, rx["factor"][i])
        if k == "EPD":
            lines = [(mrow.epd.factor_id, activity)]
        elif k == "COMPOSITE":
            lines = [(fid, activity * fraction * cv) for fid, fraction, cv in parts[i]]
        else:
            lines = [(mrow.factor_id, activity)]
        row_lines.append(lines)
    return {"value": f2.total, "by_item": f2.by_item, "n_skipped": len(skipped), "_row_lines": row_lines,
            "_skipped_rows": skipped}


def a13_01(c):
    return _material_stage(c, "A13-01", ("GENERIC", "COMPOSITE"))


def a13_03(c):
    return _material_stage(c, "A13-03", ("EPD",))


def a13_04(c):
    """F1 (on-top ratio r/(1-r)) x F2 (production of the row). r = 0 or missing -> excluded (nothing added)."""
    a, b = c.res["A13-01"], c.res["A13-03"]
    f2 = F2()
    row_lines = []
    skipped = 0
    for i, mrow in enumerate(c.scn.materials):
        r = mrow.unquantified_cost_ratio
        if r is None or r == 0.0:
            f2.skip()
            row_lines.append([])
            continue
        if not 0.0 < r < 1.0:
            skipped += 1
            row = Row(f"materials[{i}]")
            row.fail(row.path + ".unquantified_cost_ratio", "G-05 0 < r < 1")
            c.park("A13-04", row)
            f2.skip()
            row_lines.append([])
            continue
        g = ops.f1_on_top(r)
        f2.add(a["by_item"][i] + b["by_item"][i], g)
        row_lines.append([(fid, act * g) for fid, act in a["_row_lines"][i] + b["_row_lines"][i]])
    return {"value": f2.total, "by_item": f2.by_item, "n_skipped": skipped, "_row_lines": row_lines}


def x_01(c):
    """F2: equipment quantity x conversion x factor."""
    f2 = F2()
    row_lines = []
    skipped = set()
    for j, eq in enumerate(c.scn.equipment):
        row = Row(f"equipment[{j}]")
        hit = c.factor(row, eq.factor_id, "A1-A3", eq.quantity_unit)
        _nn(row, eq.quantity, row.path + ".quantity")
        if not row.ok or hit is None:
            skipped.add(j)
            c.park("X-01", row)
            f2.skip()
            row_lines.append([])
            continue
        activity = eq.quantity * hit[1]
        f2.add(activity, hit[0].value)
        row_lines.append([(eq.factor_id, activity)])
    return {"value": f2.total, "by_item": f2.by_item, "n_skipped": len(skipped), "_row_lines": row_lines,
            "_skipped_rows": skipped}


def x_03(c):
    """F2 breakdown of composite rows into component materials (not added to totals)."""
    q_ord = c.res["A13-05"]["q_ord"]
    rx = c.res["X-15"]
    parts = c.res["A13-02"]["_parts"]
    mass: dict = {}
    emission: dict = {}
    total = 0.0
    for i, mrow in enumerate(c.scn.materials):
        if rx["kind"][i] != "COMPOSITE" or q_ord[i] is None:
            continue
        kg = q_ord[i] * rx["conv"][i]
        for fid, fraction, cv in parts[i]:
            mm = kg * fraction
            e = mm * cv * c.scn.factors[fid].value
            mass[fid] = mass.get(fid, 0.0) + mm
            emission[fid] = emission.get(fid, 0.0) + e
            total += e
    return {"value": total, "mass_by_component": mass, "emission_by_component": emission}


# ================================================================================ A4 / A5
def _transport(c, uid, with_load_factor):
    f2 = F2()
    row_lines = []
    skipped = set()
    for i, mrow in enumerate(c.scn.materials):
        tr = mrow.transport
        if tr.delivery_factor_id is not None:                   # applicability 0: product-specific delivery (A4-02)
            f2.skip()
            row_lines.append([])
            continue
        row = Row(f"materials[{i}].transport")
        hit = c.factor(row, tr.factor_id, "A4", "tkm")
        _nn(row, tr.mass_t, row.path + ".mass_t")
        _nn(row, tr.distance_km, row.path + ".distance_km")
        if with_load_factor:
            row.need(tr.load_factor, row.path + ".load_factor", positive, "G-06 > 0")
        if not row.ok or hit is None:
            skipped.add(i)
            if uid == "A4-01":
                c.park(uid, row)
            f2.skip()
            row_lines.append([])
            continue
        activity = tr.mass_t * tr.distance_km * hit[1]
        if with_load_factor:
            activity = activity / tr.load_factor
        f2.add(activity, hit[0].value)
        row_lines.append([(tr.factor_id, activity)])
    return {"value": f2.total, "by_item": f2.by_item, "n_skipped": len(skipped), "_row_lines": row_lines,
            "_skipped_rows": skipped}


def a4_01(c):
    return _transport(c, "A4-01", False)


def x_12(c):
    return _transport(c, "X-12", True)


def a4_02(c):
    q_ord = c.res["A13-05"]["q_ord"]
    f2 = F2()
    row_lines = []
    skipped = set()
    for i, mrow in enumerate(c.scn.materials):
        fid = mrow.transport.delivery_factor_id
        if fid is None:
            f2.skip()
            row_lines.append([])
            continue
        row = Row(f"materials[{i}]")
        hit = c.factor(row, fid, "A4", mrow.quantity_unit, mrow.conversions, key="transport.delivery_factor_id")
        if q_ord[i] is None:
            _nn(row, mrow.quantity, row.path + ".quantity")
            row.need(mrow.waste_rate, row.path + ".waste_rate", half_open_rate, "G-05 0 <= w < 1")
        if hit is None or q_ord[i] is None:
            skipped.add(i)
            c.park("A4-02", row)
            f2.skip()
            row_lines.append([])
            continue
        activity = q_ord[i] * hit[1]
        f2.add(activity, hit[0].value)
        row_lines.append([(fid, activity)])
    return {"value": f2.total, "by_item": f2.by_item, "n_skipped": len(skipped), "_row_lines": row_lines,
            "_skipped_rows": skipped}


def a5_01(c):
    scn = c.scn
    kwh = scn.construction.electricity_kwh
    grid = scn.operation.grid
    gu = _grid_unit(grid)
    conv = c.convert("kWh", gu) if gu is not None else None
    row = Row("construction")
    _nn(row, kwh, "construction.electricity_kwh")
    row.need(grid.construction_value, "operation.grid.construction_value")
    if conv is None:
        row.fail("operation.grid.unit", "G-10 kWh を換算できない")
    if grid.licence_status not in c.m.ALLOWED_LICENCE_STATES:
        row.fail("operation.grid.licence_status", "G-11 使用許諾なし")
    if not row.ok:
        c.park("A5-01", row)
        return {"value": 0.0, "computed": False, "_lines": []}
    e = kwh * conv * grid.construction_value
    return {"value": e, "computed": True, "_lines": [(GRID, e)]}


def _site_list(c, uid, items, path, qty, stage, unit_of, extra_of=lambda x: ()):
    total = 0.0
    lines = []
    skipped = 0
    for i, item in enumerate(items):
        row = Row(f"{path}[{i}]")
        hit = c.factor(row, item.factor_id, stage, unit_of(item), extra_of(item))
        _nn(row, getattr(item, qty), f"{row.path}.{qty}")
        if not row.ok or hit is None:
            skipped += 1
            c.park(uid, row)
            continue
        activity = getattr(item, qty) * hit[1]
        total += activity * hit[0].value
        lines.append((item.factor_id, activity))
    return total, lines, skipped


def a5_02(c):
    t, lines, sk = _site_list(c, "A5-02", c.scn.construction.fuels, "construction.fuels", "quantity", "A5",
                              lambda f: f.unit, lambda f: f.conversions)
    return {"value": t, "n_skipped": sk, "_lines": lines}


def a5_03(c):
    t, lines, sk = _site_list(c, "A5-03", c.scn.construction.waste_streams, "construction.waste_streams", "mass_kg", "A5",
                              lambda w: "kg")
    return {"value": t, "n_skipped": sk, "_lines": lines}


def a5_04(c):
    """F5 of the three site parts (direct unit whose operation is an aggregation)."""
    parts = {"power": c.res["A5-01"]["value"], "fuels": c.res["A5-02"]["value"], "waste": c.res["A5-03"]["value"]}
    return {"value": ops.f5([(1, parts["power"]), (1, parts["fuels"]), (1, parts["waste"])]), "parts": parts,
            "other_assessed": False}


SIMPLE_CLASSES = ("REBAR", "STRUCTURAL_STEEL", "CONCRETE", "TIMBER", "ENVELOPE", "INTERIOR")


def _simple_class(row):
    if row.material_class in ("REBAR", "STRUCTURAL_STEEL", "CONCRETE", "TIMBER"):
        return row.material_class
    if row.quantity_unit == "m2":
        if row.construction_division in ("ROOF_EXTERIOR_WALL", "OPENINGS"):
            return "ENVELOPE"
        if row.construction_division == "INTERIOR":
            return "INTERIOR"
    return None


def x_17(c):
    """reference: F1 representative factor x summary quantity (not added to totals)."""
    a, b = c.res["A13-01"]["by_item"], c.res["A13-03"]["by_item"]
    sq = c.scn.summary_quantities
    qmap = {"REBAR": sq.reinforcement_kg, "STRUCTURAL_STEEL": sq.steel_kg, "CONCRETE": sq.concrete_m3,
            "TIMBER": sq.timber_m3, "ENVELOPE": sq.envelope_m2, "INTERIOR": sq.interior_m2}
    sums = {k: 0.0 for k in SIMPLE_CLASSES}
    for i, row in enumerate(c.scn.materials):
        k = _simple_class(row)
        if k is not None:
            sums[k] += a[i] + b[i]
    total = 0.0
    by_class = {}
    for k in SIMPLE_CLASSES:
        q = qmap[k]
        if q is None:                                           # summary quantity UNKNOWN: no value (not 0)
            by_class[k] = {"quantity": None, "fbar": None, "emission": None}
            total = None
            continue
        fbar = sums[k] / q if q else 0.0
        e = q * fbar
        if total is not None:
            total += e
        by_class[k] = {"quantity": q, "fbar": fbar, "emission": e}
    return {"value": total, "by_class": by_class}


def x_16(c):
    """reference: cost x price ratio x conversion x factor (alternative to A13-04, not added to totals)."""
    scn = c.scn
    total = 0.0
    by_item = []
    skipped = 0
    for i, item in enumerate(scn.cost_items):
        p_cost = scn.price_index.get(item.price_year)
        p_base = scn.price_index.get(item.factor_base_year)
        hit = c.factor(Row(f"cost_items[{i}]"), item.factor_id, "A1-A3", item.currency)
        if not (item.amount is not None and finite_nonneg(item.amount)) or hit is None or p_cost is None or p_base is None \
                or not p_cost > 0.0 or not p_base > 0.0:
            skipped += 1
            by_item.append(0.0)
            continue
        e = item.amount * (p_base / p_cost) * hit[1] * hit[0].value
        total += e
        by_item.append(e)
    return {"value": total, "by_item": by_item, "n_skipped": skipped}


# ================================================================================ C
def c1_01(c):
    t, lines, sk = _site_list(c, "C1-01", c.scn.end_of_life.demolition_activities, "end_of_life.demolition_activities",
                              "quantity", "C1", lambda a: a.unit)
    return {"value": t, "n_skipped": sk, "_lines": lines}


def c2_01(c):
    scn = c.scn
    f2 = F2()
    row_lines, lines = [], []
    skipped = set()
    n_haul_skipped = 0
    total_hauls = 0.0
    for i, mrow in enumerate(scn.materials):
        eol = mrow.end_of_life
        row = Row(f"materials[{i}].end_of_life")
        hit = c.factor(row, eol.haul_factor_id, "C2", "tkm", key="haul_factor_id")
        _nn(row, eol.mass_kg, row.path + ".mass_kg")
        _nn(row, eol.haul_distance_km, row.path + ".haul_distance_km")
        if not row.ok or hit is None:
            skipped.add(i)
            c.park("C2-01", row)
            f2.skip()
            row_lines.append([])
            continue
        activity = eol.mass_kg / 1000.0 * eol.haul_distance_km * hit[1]
        f2.add(activity, hit[0].value)
        row_lines.append([(eol.haul_factor_id, activity)])
    total = f2.total
    for i, haul in enumerate(scn.end_of_life.waste_hauls):
        row = Row(f"end_of_life.waste_hauls[{i}]")
        hit = c.factor(row, haul.factor_id, "C2", "tkm")
        _nn(row, haul.mass_t, row.path + ".mass_t")
        _nn(row, haul.distance_km, row.path + ".distance_km")
        if not row.ok or hit is None:
            n_haul_skipped += 1
            c.park("C2-01", row)
            continue
        activity = haul.mass_t * haul.distance_km * hit[1]
        total += activity * hit[0].value
        lines.append((haul.factor_id, activity))
    del total_hauls
    return {"value": total, "by_item": f2.by_item, "n_skipped": len(skipped) + n_haul_skipped, "_row_lines": row_lines,
            "_lines": lines, "_skipped_rows": skipped}


def _routes(c, uid, landfill):
    stage = "C4" if landfill else "C3"
    total = 0.0
    by_item, row_lines = [], []
    skipped, partial = set(), set()
    routes_skipped = 0
    for i, mrow in enumerate(c.scn.materials):
        eol = mrow.end_of_life
        e_row = 0.0
        lines = []
        row = Row(f"materials[{i}].end_of_life")
        if i in c.forced.get("routes", ()):
            row.lack(f"materials[{i}].end_of_life.routes（解体後の処理シナリオ）")
        if _nn(row, eol.mass_kg, row.path + ".mass_kg") != 1 or not row.ok:
            skipped.add(i)
            c.park(uid, row)
        else:
            for j, route in enumerate(eol.routes):
                if (route.route == "LANDFILL") != landfill:     # applicability 0: the other unit's route
                    continue
                rr = Row(f"{row.path}.routes[{j}]")
                hit = c.factor(rr, route.factor_id, stage, "kg")
                _nn(rr, route.fraction, rr.path + ".fraction")
                if not rr.ok or hit is None:
                    routes_skipped += 1
                    partial.add(i)
                    c.park(uid, rr)
                    continue
                activity = eol.mass_kg * route.fraction * hit[1]
                e_row += activity * hit[0].value
                lines.append((route.factor_id, activity))
        total += e_row
        by_item.append(e_row)
        row_lines.append(lines)
    return {"value": total, "by_item": by_item, "n_skipped": len(skipped), "n_routes_skipped": routes_skipped,
            "_row_lines": row_lines, "_skipped_rows": skipped, "_partial_rows": partial}


def c3_01(c):
    return _routes(c, "C3-01", False)


def c4_01(c):
    return _routes(c, "C4-01", True)


def x_14(c):
    f2 = F2()
    row_lines = []
    skipped = set()
    for j, eq in enumerate(c.scn.equipment):
        row = Row(f"equipment[{j}]")
        hit = c.factor(row, eq.eol_factor_id, "C3", "kg", key="eol_factor_id")
        _nn(row, eq.end_of_life_mass_kg, row.path + ".end_of_life_mass_kg")
        if not row.ok or hit is None:
            skipped.add(j)
            c.park("X-14", row)
            f2.skip()
            row_lines.append([])
            continue
        activity = eq.end_of_life_mass_kg * hit[1]
        f2.add(activity, hit[0].value)
        row_lines.append([(eq.eol_factor_id, activity)])
    return {"value": f2.total, "by_item": f2.by_item, "n_skipped": len(skipped), "_row_lines": row_lines,
            "_skipped_rows": skipped}


def c_05(c):
    """G-14 mass balance (reported, not a value)."""
    q_inst = c.res["A13-05"]["q_inst"]
    violations, under = [], []
    unchecked = 0
    for i, mrow in enumerate(c.scn.materials):
        eol = mrow.end_of_life
        total = 0.0
        negative = False
        for route in eol.routes:
            total += route.fraction
            negative = negative or route.fraction < 0.0
        if negative or total > 1.0 + 1e-6:
            violations.append(f"materials[{i}].end_of_life.routes")
        elif total < 1.0 - 1e-6:
            under.append(f"materials[{i}].end_of_life.routes")
        conv = c.convert(mrow.quantity_unit, "kg", mrow.conversions)
        if conv is None or q_inst[i] is None or eol.mass_kg is None:
            unchecked += 1
        elif eol.mass_kg > q_inst[i] * conv * (1.0 + 1e-6):
            violations.append(f"materials[{i}].end_of_life.mass_kg")
    return {"ok": not violations, "violations": violations, "under_allocated": under, "n_mass_unchecked": unchecked}


def x_09(c):
    m = c.m
    mass: dict = {}
    emission: dict = {}
    total = 0.0
    for mrow in c.scn.materials:
        eol = mrow.end_of_life
        if not (eol.mass_kg is not None and finite_nonneg(eol.mass_kg)):
            continue
        m_row = mass.setdefault(mrow.material_class, {r: 0.0 for r in m.EOL_ROUTES})
        e_row = emission.setdefault(mrow.material_class, {r: 0.0 for r in m.EOL_ROUTES})
        for route in eol.routes:
            if not (route.fraction is not None and finite_nonneg(route.fraction)):
                continue
            mm = eol.mass_kg * route.fraction
            m_row[route.route] += mm
            hit = c.factor(Row("x09"), route.factor_id, "C4" if route.route == "LANDFILL" else "C3", "kg")
            if hit is not None:
                e = mm * hit[1] * hit[0].value
                e_row[route.route] += e
                total += e
    return {"value": total, "mass": mass, "emission": emission}


# ================================================================================ F3: events (B4) and repairs (B3)
def b4_01(c):
    T = c.T
    events = []
    n = 0
    for eq in c.scn.equipment:
        ev = ops.events_explicit(T, eq.replacement_event_list) if eq.replacement_event_list is not None \
            else ops.events_periodic(T, eq.service_life)
        events.append(ev)
        n += len(ev)
    return {"events": events, "n_events": n}


def b4_03(c):
    return {"by_item": [len(ops.events_periodic(c.T, row.refresh_cycle)) for row in c.scn.materials]}


def _install_line(c, mrow, q_ord):
    fid = mrow.installation_factor_id
    if fid is None or q_ord is None:
        return None
    hit = c.factor(Row("install"), fid, "A5", mrow.quantity_unit, mrow.conversions)
    if hit is None:
        return None
    return fid, q_ord * hit[1]


def _eq_extra(c, eq):
    lines = []
    unusable = False
    for fid, stage in ((eq.delivery_factor_id, "A4"), (eq.installation_factor_id, "A5")):
        if fid is None:
            continue
        hit = c.factor(Row("eqextra"), fid, stage, eq.quantity_unit)
        if hit is None or not (eq.quantity is not None and finite_nonneg(eq.quantity)):
            unusable = True
            continue
        lines.append((fid, eq.quantity * hit[1]))
    return lines, unusable


def b4_02(c):
    """F3 atoms: one-time emission u (= initial production + delivery + installation + disposal) at each event."""
    T, res, scn = c.T, c.res, c.scn
    by_year = [0.0] * (ops.n_years(T) + 1)
    q_ord = res["A13-05"]["q_ord"]
    mfg = (res["A13-01"], res["A13-03"])
    dlv = (res["A4-01"], res["A4-02"])
    disp = (res["C2-01"], res["C3-01"], res["C4-01"])
    incomplete_m = set()
    for src in mfg + dlv + disp:
        incomplete_m |= src["_skipped_rows"]
    incomplete_m |= res["C3-01"]["_partial_rows"] | res["C4-01"]["_partial_rows"]
    total = 0.0
    partial = 0
    by_mat, by_eq, mat_lines, eq_lines = [], [], [], []
    for i, mrow in enumerate(scn.materials):
        events = ops.events_periodic(T, mrow.refresh_cycle) if res["B4-03"]["by_item"][i] else []
        lines = []
        for src in mfg + dlv + disp:
            lines += src["_row_lines"][i]
        inst = _install_line(c, mrow, q_ord[i])
        if inst is not None:
            lines.append(inst)
        u = 0.0
        for src in mfg + dlv + disp:
            u += src["by_item"][i]
        if inst is not None:
            u += inst[1] * scn.factors[inst[0]].value
        e = 0.0
        for tau in events:
            e += u
            by_year[ops.event_year(tau)] += u
        if events and (i in incomplete_m or (mrow.installation_factor_id is not None and inst is None)):
            partial += 1
            row = Row(f"materials[{i}]")
            row.lack(f"materials[{i}]（更新 1 回分の構成要素：上流の未算定）")
            c.park("B4-02", row)
        total += e
        by_mat.append(e)
        mat_lines.append([(fid, act * len(events)) for fid, act in lines] if events else [])
    incomplete_e = res["X-01"]["_skipped_rows"] | res["X-14"]["_skipped_rows"]
    for j, eq in enumerate(scn.equipment):
        events = res["B4-01"]["events"][j]
        extra, unusable = _eq_extra(c, eq)
        lines = res["X-01"]["_row_lines"][j] + extra + res["X-14"]["_row_lines"][j]
        u = 0.0
        for fid, act in lines:
            u += act * scn.factors[fid].value
        e = 0.0
        for tau in events:
            e += u
            by_year[ops.event_year(tau)] += u
        if events and (j in incomplete_e or unusable):
            partial += 1
            row = Row(f"equipment[{j}]")
            row.lack(f"equipment[{j}]（更新 1 回分の構成要素：上流の未算定）")
            c.park("B4-02", row)
        total += e
        by_eq.append(e)
        eq_lines.append([(fid, act * len(events)) for fid, act in lines] if events else [])
    return {"value": total, "by_item_material": by_mat, "by_item_equipment": by_eq, "by_year": by_year,
            "n_partial": partial, "_mat_lines": mat_lines, "_eq_lines": eq_lines}


def x_08(c):
    res, scn = c.res, c.scn
    q_ord = res["A13-05"]["q_ord"]
    unit_emission: dict = {}
    count: dict = {}
    explicit = 0.0
    srcs = (res["A13-01"], res["A13-03"], res["A4-01"], res["A4-02"], res["C2-01"], res["C3-01"], res["C4-01"])
    for i, mrow in enumerate(scn.materials):
        n = res["B4-03"]["by_item"][i]
        if not n:
            continue
        u = 0.0
        for src in srcs:
            u += src["by_item"][i]
        inst = _install_line(c, mrow, q_ord[i])
        if inst is not None:
            u += inst[1] * scn.factors[inst[0]].value
        key = repr(float(mrow.refresh_cycle))
        unit_emission[key] = unit_emission.get(key, 0.0) + u
        count[key] = n
    for j, eq in enumerate(scn.equipment):
        events = res["B4-01"]["events"][j]
        if not events:
            continue
        u = res["X-01"]["by_item"][j] + res["X-14"]["by_item"][j]
        for fid, act in _eq_extra(c, eq)[0]:
            u += act * scn.factors[fid].value
        if eq.replacement_event_list is not None:
            explicit += u * len(events)
            continue
        key = repr(float(eq.service_life))
        unit_emission[key] = unit_emission.get(key, 0.0) + u
        count[key] = len(events)
    by_cycle = {}
    total = explicit
    for key in sorted(unit_emission, key=float):
        e = count[key] * unit_emission[key]
        by_cycle[key] = {"count": count[key], "unit_emission": unit_emission[key], "emission": e}
        total += e
    return {"value": total, "by_cycle": by_cycle, "explicit": explicit}


def b3_01(c):
    """F3 density gated by the event years: e0 x r x w_y over the years without a renewal."""
    T, res = c.T, c.res
    w = ops.year_weights(T)
    by_year = [0.0] * len(w)
    total = 0.0
    skipped = 0
    mat_lines, eq_lines = [], []
    a, b = res["A13-01"], res["A13-03"]

    def one(path, r, e0, events, src_lines):
        nonlocal total, skipped
        row = Row(path)
        if _nn(row, r, path + ".repair_rate") != 1:
            skipped += 1
            c.park("B3-01", row)
            return []
        if r == 0.0 or e0 == 0.0:
            return []
        skip = {ops.event_year(tau) for tau in events}
        years = 0.0
        for y in range(1, len(w)):
            if y in skip:
                continue
            e = e0 * r * w[y]
            by_year[y] += e
            total += e
            years += w[y]
        return [(fid, act * r * years) for fid, act in src_lines]
    for i, mrow in enumerate(c.scn.materials):
        ev = ops.events_periodic(T, mrow.refresh_cycle) if res["B4-03"]["by_item"][i] else []
        mat_lines.append(one(f"materials[{i}]", mrow.repair_rate, a["by_item"][i] + b["by_item"][i], ev,
                             a["_row_lines"][i] + b["_row_lines"][i]))
    x = res["X-01"]
    for j, eq in enumerate(c.scn.equipment):
        eq_lines.append(one(f"equipment[{j}]", eq.repair_rate, x["by_item"][j], res["B4-01"]["events"][j], x["_row_lines"][j]))
    return {"value": total, "by_year": by_year, "n_skipped": skipped, "_mat_lines": mat_lines, "_eq_lines": eq_lines}


def b3_02(c):
    T = c.T
    total = 0.0
    skipped = 0
    a, b = c.res["A13-01"]["by_item"], c.res["A13-03"]["by_item"]
    for i, mrow in enumerate(c.scn.materials):
        if mrow.repair_rate is not None and finite_nonneg(mrow.repair_rate):
            total += (a[i] + b[i]) * mrow.repair_rate * T
        else:
            skipped += 1
    for j, eq in enumerate(c.scn.equipment):
        if eq.repair_rate is not None and finite_nonneg(eq.repair_rate):
            total += c.res["X-01"]["by_item"][j] * eq.repair_rate * T
        else:
            skipped += 1
    return {"value": total, "n_skipped": skipped}


# ================================================================================ F4: refrigerant state (B1)
def _device_events(T, dev):
    if dev.change_years is not None:
        return sorted(ops.events_explicit(T, dev.change_years))
    return ops.events_periodic(T, dev.service_life)


def b1_01(c):
    total = 0.0
    skipped = 0
    for dev in c.scn.refrigerants:
        if dev.charge_mass_kg is not None and finite_nonneg(dev.charge_mass_kg) and dev.gwp is not None and finite_nonneg(dev.gwp):
            total += dev.charge_mass_kg * dev.gwp
        else:
            skipped += 1
    return {"value": total, "n_skipped": skipped}


def b1_02(c):
    T = c.T
    w = ops.year_weights(T)
    by_year = [0.0] * len(w)
    total = 0.0
    skipped = 0
    by_item, state = [], []
    for d, dev in enumerate(c.scn.refrigerants):
        row = Row(f"refrigerants[{d}]")
        _nn(row, dev.charge_mass_kg, row.path + ".charge_mass_kg")
        _nn(row, dev.gwp, row.path + ".gwp")
        row.need(dev.annual_leak_rate, row.path + ".annual_leak_rate", closed_rate, "G-04 0..1")
        if not row.ok:
            skipped += 1
            c.park("B1-02", row)
            by_item.append(0.0)
            state.append(None)
            continue
        resets: dict = {}
        for tau in _device_events(T, dev):
            y = ops.event_year(tau)
            resets[y] = resets.get(y, 0) + 1
        leak, before, end = ops.f4_switched(dev.charge_mass_kg, dev.annual_leak_rate, w, resets, dev.top_up)
        e_dev = 0.0
        for y in range(1, len(w)):
            e = leak[y] * dev.gwp
            by_year[y] += e
            e_dev += e
        total += e_dev
        by_item.append(e_dev)
        state.append({"before_events": before, "end": end})
    return {"value": total, "by_item": by_item, "by_year": by_year, "n_skipped": skipped, "_state": state,
            "_lines": [(REFRIGERANT, total)]}


def b1_03(c):
    by_year = [0.0] * (ops.n_years(c.T) + 1)
    total = 0.0
    skipped = 0
    for d, (dev, st) in enumerate(zip(c.scn.refrigerants, c.res["B1-02"]["_state"])):
        row = Row(f"refrigerants[{d}]")
        if st is None:
            skipped += 1
            continue
        if row.need(dev.replacement_loss_rate, row.path + ".replacement_loss_rate", closed_rate, "G-04 0..1") != 1:
            skipped += 1
            c.park("B1-03", row)
            continue
        for y, mm in st["before_events"]:
            e = mm * dev.replacement_loss_rate * dev.gwp
            by_year[y] += e
            total += e
    return {"value": total, "by_year": by_year, "n_skipped": skipped, "_lines": [(REFRIGERANT, total)]}


def b1_04(c):
    total = 0.0
    skipped = 0
    for d, (dev, st) in enumerate(zip(c.scn.refrigerants, c.res["B1-02"]["_state"])):
        row = Row(f"refrigerants[{d}]")
        if st is None:
            skipped += 1
            continue
        if row.need(dev.end_of_life_recovery_rate, row.path + ".end_of_life_recovery_rate", closed_rate, "G-04 0..1") != 1:
            skipped += 1
            c.park("B1-04", row)
            continue
        total += st["end"] * (1.0 - dev.end_of_life_recovery_rate) * dev.gwp
    return {"value": total, "n_skipped": skipped, "_lines": [(REFRIGERANT, total)]}


# ================================================================================ B5
B5_BASE = ("A13-01", "A13-03", "A13-04", "X-01", "A4-01", "A4-02", "A5-04", "C1-01", "C2-01", "C3-01", "C4-01", "X-14")


def b5_01(c):
    b = c.scn.boundary
    T = c.T
    by_year = [0.0] * (ops.n_years(T) + 1)
    if b.reconstruction_scenario == "NONE":                    # applicability 0
        return {"value": 0.0, "n_events": 0, "by_year": by_year, "computed": True, "_multiplier": 0.0}
    row = Row("boundary")
    if row.need(b.reconstruction_scope_fraction, "boundary.reconstruction_scope_fraction", closed_rate, "G-04 0..1") != 1:
        c.park("B5-01", row)
        return {"value": 0.0, "n_events": 0, "by_year": by_year, "computed": False, "_multiplier": 0.0}
    base = 0.0
    for uid in B5_BASE:
        base += c.res[uid]["value"]
    events = ops.events_periodic(T, b.replacement_cycle)
    total = 0.0
    for tau in events:
        e = b.reconstruction_scope_fraction * base
        by_year[ops.event_year(tau)] += e
        total += e
    return {"value": total, "n_events": len(events), "by_year": by_year, "computed": True,
            "_multiplier": len(events) * b.reconstruction_scope_fraction}


# ================================================================================ B6 / B2 / B7 (F1 series + F3 year cells)
def _grid_ok(g):
    if g.kind == "CONSTANT":
        return g.start is not None
    if g.kind == "LINEAR_DECLINE_TO_FLOOR":
        return None not in (g.start, g.floor, g.annual_decline) and g.annual_decline >= 0.0 and g.start >= g.floor
    if g.kind == "STEPWISE":
        st = g.steps or []
        return bool(st) and st[0].from_index == 0 and all(st[i].from_index < st[i + 1].from_index for i in range(len(st) - 1))
    return False


def _grid_values(g, Y):
    if not _grid_ok(g):
        return [g.table[k] for k in range(Y)]
    if g.kind == "CONSTANT":
        return [g.start for _ in range(Y)]
    if g.kind == "LINEAR_DECLINE_TO_FLOOR":
        return [max(g.floor, g.start - g.annual_decline * k) for k in range(Y)]
    out = []
    for k in range(Y):
        value = None
        for step in g.steps:
            if step.from_index <= k:
                value = step.value
        out.append(value)
    return out


def _profile_values(p, Y):
    if p.kind == "CONSTANT" and p.base is not None:
        return [p.base for _ in range(Y)]
    if p.kind == "LINEAR_TREND" and p.base is not None and p.slope is not None:
        return [p.base + p.slope * k for k in range(Y)]
    t = p.table or []
    return [t[k] if k < len(t) else None for k in range(Y)]      # a missing year is UNKNOWN (never 0)


def _same(values, table):
    return all(v == t or (v is not None and t is not None and abs(v - t) <= 1e-12 * max(abs(v), abs(t)))
               for v, t in zip(values, table))


def _matches(p, Y):
    return _same(_profile_values(p, Y), (p.table or [])[:Y])


def x_06(c):
    g = c.scn.operation.grid
    Y = ops.n_years(c.T)
    values = _grid_values(g, Y)
    return {"by_year": [0.0] + values, "matches_table": _same(values, g.table[:Y]), "source": "DESCRIPTOR" if _grid_ok(g) else "TABLE"}


def b6_04(c):
    op = c.scn.operation
    Y = ops.n_years(c.T)
    eu = _annual_unit(op.electricity.unit)
    gu, xu = _annual_unit(op.onsite_generation.unit), _annual_unit(op.onsite_export.unit)
    cg = c.convert(gu, eu) if gu is not None and eu is not None else None
    cx = c.convert(xu, eu) if xu is not None and eu is not None else None
    match = _matches(op.electricity, Y) and _matches(op.onsite_generation, Y) and _matches(op.onsite_export, Y)
    if eu is None or cg is None or cx is None:
        row = Row("operation")
        if op.electricity.unit is None or op.onsite_generation.unit is None or op.onsite_export.unit is None:
            row.lack("operation.electricity（年間の電力量）")
        else:
            row.fail("operation.electricity.unit", "G-10 年次量の単位が換算できない")
        c.park("B6-04", row)
        return {"by_year": [0.0] * (Y + 1), "computed": False, "descriptors_match_tables": match}
    cc, g, x = _profile_values(op.electricity, Y), _profile_values(op.onsite_generation, Y), _profile_values(op.onsite_export, Y)
    if any(v is None for v in cc + g + x):                       # annual electricity UNKNOWN: held
        row = Row("operation.electricity")
        row.lack("operation.electricity（年間の電力量）")
        c.park("B6-04", row)
        return {"by_year": [0.0] * (Y + 1), "computed": False, "descriptors_match_tables": match}
    out = [0.0] + [max(0.0, cc[k] - (g[k] * cg - x[k] * cx)) for k in range(Y)]
    return {"by_year": out, "computed": True, "descriptors_match_tables": match}


def b6_01(c):
    net, g = c.res["B6-04"]["by_year"], c.res["X-06"]["by_year"]
    grid = c.scn.operation.grid
    eu, gu = _annual_unit(c.scn.operation.electricity.unit), _grid_unit(grid)
    conv = c.convert(eu, gu) if eu is not None and gu is not None else None
    ok = grid.licence_status in c.m.ALLOWED_LICENCE_STATES and c.res["B6-04"]["computed"] and conv is not None
    if ok and any(v is None for v in g[1:]):                    # grid factor UNKNOWN: held, not 0
        row = Row("operation.grid")
        row.lack("operation.grid（電力の排出係数）")
        c.park("B6-01", row)
        return {"by_year": [0.0] * len(net), "computed": False}
    if not ok:
        row = Row("operation.grid")
        if grid.licence_status not in c.m.ALLOWED_LICENCE_STATES:
            row.fail("operation.grid.licence_status", "G-11 使用許諾なし")
        if conv is None:
            row.fail("operation.grid.unit", "G-10 換算できない")
        if not c.res["B6-04"]["computed"]:
            row.fail("operation.electricity", "B6-04 未算定")
        c.park("B6-01", row)
    out = [0.0] + [net[y] * conv * g[y] if ok else 0.0 for y in range(1, len(net))]
    return {"by_year": out, "computed": ok}


def _annual(c, uid, pairs, stage):
    Y = ops.n_years(c.T)
    out = [0.0] * (Y + 1)
    used = []
    skipped = 0
    match = True
    for name, profile, fid in pairs:
        match = match and _matches(profile, Y)
        row = Row(name)
        hit = c.factor(row, fid, stage, _annual_unit(profile.unit))
        if hit is None:
            skipped += 1
            c.park(uid, row)
            continue
        values = _profile_values(profile, Y)
        if any(v is None for v in values):                     # annual quantity UNKNOWN: held, not 0
            skipped += 1
            row.lack(name + "（年次量）")
            c.park(uid, row)
            continue
        used.append((values, fid, hit[1]))
        for k in range(Y):
            out[k + 1] += values[k] * hit[1] * hit[0].value
    return out, used, skipped, match


def _weighted_lines(c, used):
    w = ops.year_weights(c.T)
    lines = []
    for values, fid, conv in used:
        act = 0.0
        for y in range(1, len(w)):
            act += w[y] * values[y - 1] * conv
        lines.append((fid, act))
    return lines


def b6_02(c):
    op = c.scn.operation
    out, used, sk, match = _annual(c, "B6-02", (("operation.gas", op.gas, op.gas_factor_id), ("operation.oil", op.oil, op.oil_factor_id),
                                                ("operation.district_heat", op.district_heat, op.district_heat_factor_id)), "B6")
    return {"by_year": out, "n_skipped": sk, "descriptors_match_tables": match, "_lines": _weighted_lines(c, used)}


def b6_03(c):
    w = ops.year_weights(c.T)
    elec, fuel = c.res["B6-01"]["by_year"], c.res["B6-02"]["by_year"]
    total = 0.0
    e_total = 0.0
    for y in range(1, len(w)):
        total += w[y] * (elec[y] + fuel[y])
        e_total += w[y] * elec[y]
    return {"value": total, "_lines": [(GRID, e_total)] + c.res["B6-02"]["_lines"]}


def b2_01(c):
    w = ops.year_weights(c.T)
    share = c.scn.operation.facility_management_ratio
    row = Row("operation")
    if row.need(share, "operation.facility_management_ratio", closed_rate, "G-04 0..1") != 1:
        c.park("B2-01", row)
        return {"value": 0.0, "computed": False}
    return {"value": ops.f3_cells(w, c.res["B6-01"]["by_year"]) * share, "computed": True}


def x_11(c):
    w = ops.year_weights(c.T)
    g = c.res["X-06"]["by_year"]
    grid = c.scn.operation.grid
    area = c.scn.project.gross_floor_area
    gu = _grid_unit(grid)
    conv = c.convert("kWh", gu) if gu is not None else None
    intensity = c.scn.operation.electricity_per_m2_per_year
    if not (area is not None and positive(area)) or not (intensity is not None and finite_nonneg(intensity)) or conv is None \
            or grid.licence_status not in c.m.ALLOWED_LICENCE_STATES or any(v is None for v in g[1:]):
        return {"value": None}
    return {"value": area * intensity * conv * ops.f3_cells(w, g)}


def _b7(c, uid, name, profile, fid):
    out, used, sk, match = _annual(c, uid, ((name, profile, fid),), "B7")
    return {"by_year": out, "n_skipped": sk, "descriptors_match_tables": match, "_lines": _weighted_lines(c, used)}


def b7_01(c):
    ww = c.scn.water_waste
    return _b7(c, "B7-01", "water_waste.water", ww.water, ww.water_factor_id)


def b7_02(c):
    ww = c.scn.water_waste
    return _b7(c, "B7-02", "water_waste.sewage", ww.sewage, ww.sewage_factor_id)


def b7_03(c):
    ww = c.scn.water_waste
    return _b7(c, "B7-03", "water_waste.municipal_waste", ww.municipal_waste, ww.waste_factor_id)


def b7_04(c):
    w = ops.year_weights(c.T)
    a, b, d = c.res["B7-01"]["by_year"], c.res["B7-02"]["by_year"], c.res["B7-03"]["by_year"]
    total = 0.0
    for y in range(1, len(w)):
        total += w[y] * (a[y] + b[y] + d[y])
    return {"value": total, "_lines": c.res["B7-01"]["_lines"] + c.res["B7-02"]["_lines"] + c.res["B7-03"]["_lines"]}


def x_10(c):
    res = c.res
    q_ord, q_inst = res["A13-05"]["q_ord"], res["A13-05"]["q_inst"]
    resource = waste = 0.0
    excluded = 0
    for i, mrow in enumerate(c.scn.materials):
        conv = c.convert(mrow.quantity_unit, "kg", mrow.conversions)
        if conv is None or q_ord[i] is None or not (mrow.end_of_life.mass_kg is not None and finite_nonneg(mrow.end_of_life.mass_kg)):
            excluded += 1
            continue
        k = 1 + res["B4-03"]["by_item"][i]
        resource += q_ord[i] * conv * k
        waste += ((q_ord[i] - q_inst[i]) * conv + mrow.end_of_life.mass_kg) * k
    for j, eq in enumerate(c.scn.equipment):
        if not (eq.end_of_life_mass_kg is not None and finite_nonneg(eq.end_of_life_mass_kg)):
            excluded += 1
            continue
        waste += eq.end_of_life_mass_kg * (1 + len(res["B4-01"]["events"][j]))
    return {"resource_kg": resource, "waste_kg": waste, "n_excluded": excluded}


def sto_01(c):
    sq = c.scn.summary_quantities
    vals = (sq.timber_m3, sq.timber_dry_density_kg_per_m3, sq.timber_carbon_fraction)
    if not all(v is not None and finite_nonneg(v) for v in vals):
        return {"value": None}
    return {"value": sq.timber_m3 * sq.timber_dry_density_kg_per_m3 * sq.timber_carbon_fraction * (44.0 / 12.0)}


def sto_02(c):
    sq = c.scn.summary_quantities
    hit = c.factor(Row("summary_quantities"), sq.concrete_uptake_factor_id, c.m.STAGE_MEMO, "m3")
    if hit is None or not (sq.concrete_m3 is not None and finite_nonneg(sq.concrete_m3)):
        return {"value": None}
    return {"value": sq.concrete_m3 * hit[1] * hit[0].value}


# ================================================================================ L3 F5: stage vector, totals
STAGE_UNITS = {
    "A1-A3": ("A13-01", "A13-03", "A13-04", "X-01"), "A4": ("A4-01", "A4-02"), "A5": ("A5-01", "A5-02", "A5-03"),
    "B1": ("B1-02", "B1-03", "B1-04"), "B2": ("B2-01", "B6-01"), "B3": ("B3-01",), "B4": ("B4-02",), "B5": ("B5-01",),
    "B6": ("B6-01", "B6-02"), "B7": ("B7-01", "B7-02", "B7-03"), "C1": ("C1-01",), "C2": ("C2-01",),
    "C3": ("C3-01", "X-14"), "C4": ("C4-01",),
}
# composition table COMP (22 rows): stage -> (sign, unit); the B2/B6 transfer is the (-1, B2-01) row of B6
COMP = {
    "A1-A3": ((1, "A13-01"), (1, "A13-03"), (1, "A13-04"), (1, "X-01")), "A4": ((1, "A4-01"), (1, "A4-02")),
    "A5": ((1, "A5-04"),), "B1": ((1, "B1-02"), (1, "B1-03"), (1, "B1-04")), "B2": ((1, "B2-01"),), "B3": ((1, "B3-01"),),
    "B4": ((1, "B4-02"),), "B5": ((1, "B5-01"),), "B6": ((1, "B6-03"), (-1, "B2-01")), "B7": ((1, "B7-04"),),
    "C1": ((1, "C1-01"),), "C2": ((1, "C2-01"),), "C3": ((1, "C3-01"), (1, "X-14")), "C4": ((1, "C4-01"),),
}


def _included(scn):
    return set(scn.boundary.included_lifecycle_stages)


def _incomplete(r):
    return bool(r.get("n_skipped") or r.get("n_routes_skipped") or r.get("n_partial") or r.get("computed") is False)


def x_02(c):
    res = c.res
    full = {s: ops.f5([(sg, res[u]["value"]) for sg, u in COMP[s]]) for s in STAGES}
    inc = _included(c.scn)
    by_stage = {s: full[s] for s in STAGES if s in inc}
    if "B6" in inc and "B2" not in inc:                        # B2 not counted: no transfer out of B6
        by_stage["B6"] = res["B6-03"]["value"]
    incomplete = []
    for s in STAGES:
        if s in inc:
            for uid in STAGE_UNITS[s]:
                if _incomplete(res[uid]) and uid not in incomplete:
                    incomplete.append(uid)
    return {"by_stage": by_stage, "by_stage_all": full, "complete": not incomplete, "incomplete_units": sorted(incomplete)}


def _stage_lines(c):
    res = c.res
    flat = lambda rows: [line for row in rows for line in row]
    out = {
        "A1-A3": flat(res["A13-01"]["_row_lines"]) + flat(res["A13-03"]["_row_lines"]) + flat(res["A13-04"]["_row_lines"])
                 + flat(res["X-01"]["_row_lines"]),
        "A4": flat(res["A4-01"]["_row_lines"]) + flat(res["A4-02"]["_row_lines"]),
        "A5": res["A5-01"]["_lines"] + res["A5-02"]["_lines"] + res["A5-03"]["_lines"],
        "B1": res["B1-02"]["_lines"] + res["B1-03"]["_lines"] + res["B1-04"]["_lines"],
        "B2": [(GRID, res["B2-01"]["value"])],
        "B3": flat(res["B3-01"]["_mat_lines"]) + flat(res["B3-01"]["_eq_lines"]),
        "B4": flat(res["B4-02"]["_mat_lines"]) + flat(res["B4-02"]["_eq_lines"]),
        "B6": res["B6-03"]["_lines"] + [(GRID, -res["B2-01"]["value"])],
        "B7": res["B7-04"]["_lines"],
        "C1": res["C1-01"]["_lines"],
        "C2": flat(res["C2-01"]["_row_lines"]) + res["C2-01"]["_lines"],
        "C3": flat(res["C3-01"]["_row_lines"]) + flat(res["X-14"]["_row_lines"]),
        "C4": flat(res["C4-01"]["_row_lines"]),
    }
    k = res["B5-01"]["_multiplier"]
    out["B5"] = [(fid, act * k) for s in ("A1-A3", "A4", "A5", "C1", "C2", "C3", "C4") for fid, act in out[s]] if k else []
    return out


def x_04(c):
    scn = c.scn
    by_gas = {g: 0.0 for g in scn.gases}
    grid = refrigerant = 0.0
    recomputed = {}
    used = set()
    for stage, lines in _stage_lines(c).items():
        s_total = 0.0
        for fid, act in lines:
            if fid == GRID:
                grid += act
                s_total += act
            elif fid == REFRIGERANT:
                refrigerant += act
                s_total += act
            else:
                rec = scn.factors[fid]
                used.add(fid)
                s_total += act * rec.value
                for g in scn.gases:
                    by_gas[g] += act * rec.gas_amounts[g]
        recomputed[stage] = s_total
    from_gases = 0.0
    for g in scn.gases:
        from_gases += scn.gwp[g] * by_gas[g]
    return {"value": from_gases + grid + refrigerant, "by_gas": by_gas, "co2e_from_gases": from_gases, "grid_co2e": grid,
            "refrigerant_co2e": refrigerant, "by_stage_recomputed": recomputed, "_used": used}


def x_05(c):
    scn = c.scn
    by_stage = {}
    for stage, lines in _stage_lines(c).items():
        s_total = 0.0
        for fid, act in lines:
            if fid == GRID:
                s_total += act
            elif fid != REFRIGERANT:
                s_total += act * scn.factors[fid].gas_amounts["CO2"]
        by_stage[stage] = s_total
    inc = _included(scn)
    total = 0.0
    for s in STAGES:
        if s in inc:
            total += by_stage[s]
    if "B6" in inc and "B2" not in inc:
        total += by_stage["B2"]
    return {"value": total, "by_stage_co2": {s: by_stage[s] for s in STAGES}}


def x_07(c):
    res, scn = c.res, c.scn
    T = c.T
    w = ops.year_weights(T)
    Y = ops.n_years(T)
    inc = _included(scn)
    stage = res["X-02"]["by_stage_all"]
    series = [0.0] * (Y + 1)
    for s in ("A1-A3", "A4", "A5"):
        if s in inc:
            series[0] += stage[s]
    share = scn.operation.facility_management_ratio if res["B2-01"]["computed"] else 0.0
    for y in range(1, Y + 1):
        e = 0.0
        elec = w[y] * res["B6-01"]["by_year"][y]
        if "B6" in inc:
            e += (elec * (1.0 - share) if "B2" in inc else elec) + w[y] * res["B6-02"]["by_year"][y]
        if "B2" in inc:
            e += elec * share
        if "B7" in inc:
            e += w[y] * (res["B7-01"]["by_year"][y] + res["B7-02"]["by_year"][y] + res["B7-03"]["by_year"][y])
        if "B1" in inc:
            e += res["B1-02"]["by_year"][y] + res["B1-03"]["by_year"][y]
        if "B3" in inc:
            e += res["B3-01"]["by_year"][y]
        if "B4" in inc:
            e += res["B4-02"]["by_year"][y]
        if "B5" in inc:
            e += res["B5-01"]["by_year"][y]
        series[y] += e
    last = Y if Y >= 1 else 0
    for s in ("C1", "C2", "C3", "C4"):
        if s in inc:
            series[last] += stage[s]
    if "B1" in inc:
        series[last] += res["B1-04"]["value"]
    cumulative = []
    running = 0.0
    for v in series:
        running += v
        cumulative.append(running)
    return {"by_year": series, "cumulative": cumulative, "value": running}


def _sum(by_stage, stages):
    total = 0.0
    for s in stages:
        if s in by_stage:
            total += by_stage[s]
    return total


def sum_01(c):
    return {"value": _sum(c.res["X-02"]["by_stage"], ("A1-A3", "A4", "A5")), "complete": c.res["X-02"]["complete"]}


def sum_02(c):
    return {"value": _sum(c.res["X-02"]["by_stage"], ("A1-A3", "A4", "A5", "B1", "B2", "B3", "B4", "B5", "C1", "C2", "C3", "C4")),
            "complete": c.res["X-02"]["complete"]}


def sum_03(c):
    return {"value": _sum(c.res["X-02"]["by_stage"], STAGES), "complete": c.res["X-02"]["complete"]}


# ================================================================================ L4 R: F1 on the totals
def _area(scn):
    a = scn.project.gross_floor_area
    return a if a is not None and a > 0.0 else None


def sum_04(c):
    a = _area(c.scn)
    return {"value": ops.f1_ratio(c.res["SUM-03"]["value"], a) if a is not None else None}


def sum_05(c):
    a = _area(c.scn)
    T = c.T
    if a is None or not T > 0.0:
        return {"value": None}
    return {"value": c.res["SUM-03"]["value"] / (a * T)}


def sum_06(c):
    return {"value": c.res["SUM-03"]["value"] / 1000.0}


def sum_07(c):
    by_stage = c.res["X-02"]["by_stage"]
    total = c.res["SUM-03"]["value"]
    if not total > 0.0 or any(v < 0.0 for v in by_stage.values()):
        return {"defined": False, "by_stage": {}}
    return {"defined": True, "by_stage": {s: v / total for s, v in by_stage.items()}}


def sum_08(c):
    scn = c.scn
    baselines = c.baselines
    if baselines is None:
        from .engine_model import population
        baselines = population.BASELINES
    base = baselines.get(scn.boundary.baseline_scenario) if scn.boundary.baseline_scenario is not None else None
    if base is None:
        return {"status": "NO_BASELINE", "delta": None, "saving": None}
    reasons = []
    if base.project.gross_floor_area != scn.project.gross_floor_area:
        reasons.append("AREA")
    if base.boundary.study_period != scn.boundary.study_period:
        reasons.append("PERIOD")
    if set(base.boundary.included_lifecycle_stages) != _included(scn):
        reasons.append("STAGES")
    if base.boundary.results_gas_scope != scn.boundary.results_gas_scope:
        reasons.append("GAS_SCOPE")
    if {f.release_year for f in base.factors.values()} != {f.release_year for f in scn.factors.values()}:
        reasons.append("FACTOR_VERSION")
    if reasons:
        return {"status": "NOT_COMPARABLE", "reasons": reasons, "delta": None, "saving": None}
    b = evaluate(base, baselines=baselines, ids=("SUM-03",))["SUM-03"]["value"]
    p = c.res["SUM-03"]["value"]
    return {"status": "COMPARED", "baseline": b, "delta": p - b, "saving": (b - p) / b if b > 0.0 else None}


# ================================================================================ L0 G: QA
def qa_01(c):
    res = c.res
    violations = []
    stage, again = res["X-02"]["by_stage_all"], res["X-04"]["by_stage_recomputed"]
    for s in STAGES:
        if abs(stage[s] - again[s]) > 1e-9 * max(abs(stage[s]), 1.0):
            violations.append(f"stage {s}")
    a, b = res["A13-01"]["by_item"], res["A13-03"]["by_item"]
    cc, d = res["A4-01"]["by_item"], res["A4-02"]["by_item"]
    for i in range(len(c.scn.materials)):
        if a[i] != 0.0 and b[i] != 0.0:
            violations.append(f"materials[{i}] A13-01/A13-03")
        if cc[i] != 0.0 and d[i] != 0.0:
            violations.append(f"materials[{i}] A4-01/A4-02")
    return {"ok": not violations, "violations": violations}


def qa_02(c):
    T = c.T
    violations, warnings = [], []
    for name, rows, attr in (("equipment", c.scn.equipment, "replacement_event_list"), ("refrigerants", c.scn.refrigerants, "change_years")):
        for i, row in enumerate(rows):
            years = getattr(row, attr) or ()
            if any(not (t >= 0 and ops.inside(t, T)) for t in years):
                violations.append(f"{name}[{i}].{attr}")
            if any(t == 0 for t in years):
                warnings.append(f"{name}[{i}].{attr}")
    return {"ok": not violations, "violations": violations, "warnings": warnings}


def qa_03(c):
    violations = []
    for fid in sorted(c.res["X-04"]["_used"]):
        rec = c.scn.factors[fid]
        if rec.licence_status not in c.m.ALLOWED_LICENCE_STATES or not rec.source_url:
            violations.append(fid)
    return {"ok": not violations, "violations": violations, "n_used": len(c.res["X-04"]["_used"])}


def qa_04(c):
    s = c.res["SYS-04"]
    if s["status"] != "EVALUATED":
        return {"ok": False, "status": "NOT_EVALUATED"}
    return {"ok": abs(s["residual"]) <= 1e-6 * c.scn.project.gross_floor_area, "status": "EVALUATED"}


# ================================================================================ registry and runner
UNITS = {
    "SYS-01": (sys_01, ()), "SYS-02": (sys_02, ()), "SYS-03": (sys_03, ()), "SYS-04": (sys_04, ()),
    "A13-05": (a13_05, ()), "X-13": (x_13, ("A13-05",)), "A13-02": (a13_02, ()), "X-15": (x_15, ("A13-02",)),
    "A13-01": (a13_01, ("A13-02", "A13-05", "X-15")), "A13-03": (a13_03, ("A13-02", "A13-05", "X-15")),
    "A13-04": (a13_04, ("A13-01", "A13-03")), "X-01": (x_01, ()), "X-03": (x_03, ("A13-02", "A13-05", "X-15")),
    "A4-01": (a4_01, ()), "X-12": (x_12, ()), "A4-02": (a4_02, ("A13-05",)),
    "A5-01": (a5_01, ()), "A5-02": (a5_02, ()), "A5-03": (a5_03, ()), "A5-04": (a5_04, ("A5-01", "A5-02", "A5-03")),
    "X-17": (x_17, ("A13-01", "A13-03")), "X-16": (x_16, ()),
    "C1-01": (c1_01, ()), "C2-01": (c2_01, ()), "C3-01": (c3_01, ()), "C4-01": (c4_01, ()), "X-14": (x_14, ()),
    "C-05": (c_05, ("A13-05",)), "X-09": (x_09, ()),
    "B4-01": (b4_01, ()), "B4-03": (b4_03, ()),
    "B4-02": (b4_02, ("B4-01", "B4-03", "A13-05", "A13-01", "A13-03", "X-01", "A4-01", "A4-02", "C2-01", "C3-01", "C4-01", "X-14")),
    "X-08": (x_08, ("B4-02",)), "B3-01": (b3_01, ("A13-01", "A13-03", "X-01", "B4-01", "B4-03")),
    "B3-02": (b3_02, ("A13-01", "A13-03", "X-01")),
    "B1-01": (b1_01, ()), "B1-02": (b1_02, ()), "B1-03": (b1_03, ("B1-02",)), "B1-04": (b1_04, ("B1-02",)),
    "B5-01": (b5_01, B5_BASE),
    "X-06": (x_06, ()), "B6-04": (b6_04, ()), "B6-01": (b6_01, ("B6-04", "X-06")), "B6-02": (b6_02, ()),
    "B6-03": (b6_03, ("B6-01", "B6-02")), "B2-01": (b2_01, ("B6-01",)), "X-11": (x_11, ("X-06",)),
    "B7-01": (b7_01, ()), "B7-02": (b7_02, ()), "B7-03": (b7_03, ()), "B7-04": (b7_04, ("B7-01", "B7-02", "B7-03")),
    "X-10": (x_10, ("A13-05", "B4-01", "B4-03")), "STO-01": (sto_01, ()), "STO-02": (sto_02, ()),
    "X-02": (x_02, ("A13-01", "A13-03", "A13-04", "X-01", "A4-01", "A4-02", "A5-01", "A5-02", "A5-03", "A5-04", "B1-02", "B1-03",
                    "B1-04", "B2-01", "B3-01", "B4-02", "B5-01", "B6-01", "B6-02", "B6-03", "B7-01", "B7-02", "B7-03", "B7-04",
                    "C1-01", "C2-01", "C3-01", "C4-01", "X-14")),
    "X-04": (x_04, ("X-02", "B5-01")), "X-05": (x_05, ("X-02", "B5-01")), "X-07": (x_07, ("X-02",)),
    "SUM-01": (sum_01, ("X-02",)), "SUM-02": (sum_02, ("X-02",)), "SUM-03": (sum_03, ("X-02",)),
    "SUM-04": (sum_04, ("SUM-03",)), "SUM-05": (sum_05, ("SUM-03",)), "SUM-06": (sum_06, ("SUM-03",)),
    "SUM-07": (sum_07, ("X-02", "SUM-03")), "SUM-08": (sum_08, ("SUM-03",)),
    "QA-01": (qa_01, ("X-02", "X-04")), "QA-02": (qa_02, ()), "QA-03": (qa_03, ("X-04",)), "QA-04": (qa_04, ("SYS-04",)),
}


def _order(ids):
    done, state = [], {}

    def visit(u):
        if state.get(u) == 2:
            return
        if state.get(u) == 1:
            raise ValueError("cycle at " + u)
        state[u] = 1
        for d in UNITS[u][1]:
            visit(d)
        state[u] = 2
        done.append(u)
    for u in sorted(ids):
        visit(u)
    return done


def check_period(scn):
    """G-01: T finite and > 0, and the year tables cover ceil(T)."""
    import math
    T = scn.boundary.study_period
    if T is None or isinstance(T, bool) or not (T > 0.0) or math.isinf(T):
        raise ValueError("評価期間は正の有限の年数で指定する（G-01）")
    if len(scn.operation.grid.table) < math.ceil(T):
        raise ValueError("年次表の長さが評価期間より短い（G-01）")
    return T


def evaluate(scn, baselines=None, ids=None, keep_private=False, forced=None) -> dict:
    """All 70 units (or `ids` and their dependencies). Keys starting with '_' are removed unless keep_private."""
    check_period(scn)
    c = Ctx(scn, baselines, forced)
    for uid in _order(ids or UNITS):
        c.res[uid] = UNITS[uid][0](c)
    out = c.res if keep_private else {u: {k: v for k, v in r.items() if not k.startswith("_")} for u, r in c.res.items()}
    out["_pending"] = c.pending
    return out
