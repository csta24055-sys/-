"""Independent five-family dispatcher with partial results and explicit unknowns.

Plans are explicit, trusted application data, not arbitrary executable Python.
Each node has an id, a family, an expression, and optional applicability
conditions. Domain validation is separate from applicability. Unknowns are
never silently converted to zero. Only declared terminal contributions enter
the final signed sum. No legacy engine calls.
"""
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
import csv
import math
import operator

from . import five_families as ff

REGISTRY = Path(__file__).parent / "registry"
CMP = {"gt": operator.gt, "ge": operator.ge, "lt": operator.lt,
       "le": operator.le, "eq": operator.eq, "ne": operator.ne}

def load_registry():
    result = {}
    for name in ("units70", "guards", "dependencies", "destinations"):
        with (REGISTRY / (name + ".csv")).open(encoding="utf-8-sig", newline="") as f:
            result[name] = list(csv.DictReader(f))
    return result

def mask(values):
    """Strong Kleene AND: 0 dominates unknown. None denotes unknown."""
    values = list(values)
    if any(v not in (0, 1, None) for v in values):
        raise ValueError("invalid applicability value")
    return 0 if 0 in values else None if None in values else 1

@dataclass
class Result:
    status: str
    value: object = None
    missing: frozenset = frozenset()
    errors: tuple = ()

class Unavailable(Exception):
    def __init__(self, missing=(), errors=()):
        self.missing = frozenset(missing)
        self.errors = tuple(errors)

def number(x):
    if isinstance(x, bool):
        raise ValueError("boolean is not a quantity")
    if not isinstance(x, (int, float, Fraction)):
        raise ValueError("quantity must be numeric")
    if not math.isfinite(float(x)):
        raise ValueError("quantity must be finite")
    return Fraction(str(x)) if isinstance(x, float) else Fraction(x)

def evaluate(plan, inputs):
    """Evaluate DAG; return a serializable result and deduplicated missing keys.

    Expression leaves: numeric constants, {"input": key}, {"ref": node_id}.
    Operations: F1 monomial or exclusive selection, F2 masked product rows,
    F3 time kernels, F4 scalar recurrence, F5 signed sum.
    Contributions: list of {node, stage, sign}, one entry per stage/node pair.
    """
    nodes = {n["id"]: n for n in plan["nodes"]}
    if len(nodes) != len(plan["nodes"]):
        raise ValueError("duplicate node id")
    cache, active = {}, set()

    def read(x):
        if isinstance(x, list):
            vals, missing, errors = [], set(), []
            for item in x:
                try:
                    vals.append(read(item))
                except Unavailable as e:
                    missing.update(e.missing)
                    errors.extend(e.errors)
            if missing or errors:
                raise Unavailable(missing, errors)
            return vals
        if not isinstance(x, dict):
            return x
        if set(x) == {"input"}:
            k = x["input"]
            if k not in inputs or inputs[k] is None:
                raise Unavailable([k])
            return inputs[k]
        if set(x) == {"ref"}:
            r = node(x["ref"])
            if r.status in ("computed", "excluded"):
                return r.value
            raise Unavailable(r.missing, r.errors)
        raise ValueError("invalid expression leaf")

    def conditions(cs):
        vals, missing, errors = [], set(), []
        for c in cs:
            try:
                a, b = read([c["left"], c["right"]])
                vals.append(int(CMP[c["op"]](number(a), number(b))))
            except Unavailable as e:
                vals.append(None)
                missing.update(e.missing)
                errors.extend(e.errors)
            except (ValueError, TypeError, KeyError, ArithmeticError) as e:
                vals.append(None)
                errors.append(str(e))
        return mask(vals), frozenset(missing), tuple(errors)

    def run(f, e):
        if f == "F1":
            if "cases" in e:
                # First match: an earlier unknown must not be skipped.
                for c in e["cases"]:
                    m, missing, errors = conditions(c["when"])
                    if errors or m is None:
                        raise Unavailable(missing, errors)
                    if m:
                        return number(read(c["value"]))
                if "default" in e:
                    return number(read(e["default"]))
                raise ValueError("no matching F1 case")
            xs, es = read(e["values"]), e["exponents"]
            if len(xs) != len(es) or any(type(i) is not int for i in es):
                raise ValueError("invalid F1 powers")
            return ff.f1_monomial([number(x) for x in xs], es)
        if f == "F2":
            rows, missing, errors = [], set(), []
            for r in e["rows"]:
                m, ms, er = conditions(r.get("when", []))
                if m == 0 and not er:
                    continue
                if m is None or er:
                    missing.update(ms); errors.extend(er)
                    continue
                try:
                    rows.append([1, *map(number, read(r["factors"]))])
                except Unavailable as ex:
                    missing.update(ex.missing); errors.extend(ex.errors)
            if missing or errors:
                raise Unavailable(missing, errors)
            return ff.f2_sum_product(rows)
        if f == "F3":
            T = float(number(read(e["period"])))
            if T <= 0:
                raise ValueError("period must be positive")
            kernels = []
            for k in e["kernels"]:
                a = number(read(k["amplitude"]))
                args = {key: float(number(read(k[key]))) for key in ("s","l","g","lo","hi") if key in k}
                if args.get("l", 0) < 0:
                    raise ValueError("negative kernel length")
                kernels.append(ff.Kernel(a, **args))
            return ff.f3_value(kernels, T)
        if f == "F4":
            A,b,u0,n = read([e["A"], e["b"], e["u0"], e["n"]])
            if type(n) is not int or not 0 <= n <= 10000:
                raise ValueError("invalid recurrence length")
            return ff.f4_closed(number(A), number(b), number(u0), n)
        if f == "F5":
            rows = e["terms"]
            vals = read([r["value"] for r in rows])
            if any(r["sign"] not in (-1, 1) for r in rows):
                raise ValueError("invalid sign")
            v = {str(i): number(x) for i,x in enumerate(vals)}
            return ff.f5_aggregate(v, [("sum", str(i), r["sign"], 1) for i,r in enumerate(rows)], {"sum":1})[1]
        raise ValueError("unknown family " + str(f))

    def node(k):
        if k in cache:
            return cache[k]
        if k in active or k not in nodes:
            raise ValueError("cyclic or undefined node: " + k)
        active.add(k)
        n = nodes[k]
        try:
            m, missing, errors = conditions(n.get("when", []))
            if errors:
                r = Result("invalid", errors=errors, missing=missing)
            elif m == 0:
                r = Result("excluded", Fraction(0))
            elif m is None:
                r = Result("unknown", missing=missing)
            else:
                g, ms, er = conditions(n.get("guards", []))
                if er or g == 0:
                    r = Result("invalid", missing=ms, errors=er or ("domain guard failed",))
                elif g is None:
                    r = Result("unknown", missing=ms)
                else:
                    r = Result("computed", run(n["family"], n["expr"]))
        except Unavailable as e:
            r = Result("invalid" if e.errors else "unknown", missing=e.missing, errors=e.errors)
        except (ArithmeticError, ValueError, KeyError, TypeError) as e:
            r = Result("invalid", errors=(str(e),))
        finally:
            active.remove(k)
        cache[k] = r
        return r

    for k in nodes:
        node(k)
    stages, used, vals, comp, pending = {}, set(), {}, [], []
    for c in plan["contributions"]:
        k, s, sg = c["node"], c["stage"], c["sign"]
        if (s,k) in used or sg not in (-1,1):
            raise ValueError("duplicate contribution or invalid sign")
        used.add((s,k))
        r = node(k)
        m, missing, errors = conditions(c.get("when", []))
        if m == 0 and not errors:
            continue
        if m is None or errors or r.status not in ("computed","excluded"):
            pending.append({"node":k,"stage":s,"missing":sorted(missing | r.missing),
                            "errors":list(errors + r.errors)})
            continue
        vals[k] = r.value
        comp.append((s,k,sg,1))
        stages[s] = 1
    stage_values,total = ff.f5_aggregate(vals,comp,stages)
    missing_index = {}
    for p in pending:
        for key in p["missing"]:
            missing_index.setdefault(key,set()).add(p["node"])
    complete = not pending
    return {"calculated_total":float(total), "complete":complete,
            "total":float(total) if complete else None,
            "stage_values":{k:float(v) for k,v in stage_values.items()},
            "units":{k:{"status":r.status,"value":float(r.value) if r.value is not None else None,
                         "missing":sorted(r.missing),"errors":list(r.errors)} for k,r in cache.items()},
            "uncomputed":pending,"missing_inputs":{k:sorted(v) for k,v in sorted(missing_index.items())}}
