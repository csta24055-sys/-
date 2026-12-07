#!/usr/bin/env python3
"""最終論理監査の候補を機械抽出する（判定はしない。候補の文と、引用単位の原本と、仮説の状態を並べる）。

規則
- R1 仮説を法則扱いの疑い：仮説 ID（または「仮説」）と、法則・確定を示す語が同じ文にある。
- R2 原本より強い説明の疑い：確定・証明を示す語があり、引用単位が考察・仮説、または証拠が弱い（C）。
- R3 棄却・旧版の仮説の扱い：状態が棄却・旧版の仮説について、教材のどの言及の前後 2 行にも、棄却・後継・旧版などの語や後継仮説の ID が無い（仮説ごとに 1 件）。
- R4 仮説の状態語の食い違いの疑い：仮説 1 件に触れる文が、台帳で棄却・旧版でない仮説を（否定なしで）「棄却」と述べる、または棄却の仮説を「現行・有効」と述べる。
- R1・R2 では、否定（〜ていない・〜ではない・未〜）と法律用語（刑事確定など）を除く。
- R5 根拠未引用の数値：2 桁以上の数値を含む本文行に引用〔…〕が無い（見出し・表・引用ブロック・コード以外）。
- R6 層の混同の疑い：一般層の教材が設備層の ID（-E- / -ER-）に触れる、またはその逆。
- R7 仮定値：仮定値を使う問題で、問題文に仮定の明示が無い、または解答に assumed_values_note が無い（機械判定）。
出力：12_audit/final_audit/candidates/<ID>.json、12_audit/final_audit/candidates_summary.json
"""
import csv, json, os, re, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
LEARN = os.path.dirname(HERE)
ROOT = os.path.dirname(LEARN)
sys.path.insert(0, HERE)
sys.path.insert(0, ROOT)
import validate  # noqa: E402
from tools.common import TEXT_ID_RE  # noqa: E402

OUT = os.path.join(LEARN, "12_audit", "final_audit", "candidates")
D = os.path.join(LEARN, "02_learning_design")
LAW = re.compile(r"法則|必ず|常に|例外なく|普遍|一般に成り立|証明|確立|確定|断定|決定的|実証され|明らかになった|明らかにした|示された|裏付けられた")
STRONG = re.compile(r"証明|確定|断定|決定的|例外なく|必ず|常に|明らかにした|明らかになった|実証")
EXCL = re.compile(r"刑事確定|確定後|確定判決|確定値|確定申告|未確定|確定的でない|必ず確か|証明支援|証明可能|証明書|算定・証明")
NEG_AFTER = re.compile(r"^[^。、]{0,10}?(ない|ず[、。]|ずに|限らない|できない|未)")


def strong_hits(rx, s):
    """否定・除外語を除いた、法則・確定を示す語の出現数。"""
    t = EXCL.sub("", s)
    n = 0
    for m in rx.finditer(t):
        before = t[max(0, m.start() - 2): m.start()]
        if "未" in before or "非" in before:
            continue
        if NEG_AFTER.match(t[m.end():]):
            continue
        n += 1
    return n


REJ_OK = re.compile(r"棄却|後継|旧版|改訂|置き換|取り下げ|退け|反証|否定|contradicts|superseded|版\s*\d|v\d|→")
STATE_WORDS = {"棄却": "棄却", "旧版": "旧版", "現行": "現行", "検証不能": "検証不能", "候補": "候補"}
NUM = re.compile(r"(?<![A-Za-z\-\d.,〔])\d{2,}(?:[.,]\d+)?")
HYP = re.compile(r"(?<![A-Za-z0-9_\-])H-[A-Z][A-Z0-9_]*(?:-[A-Z0-9_]+)*-\d{2,4}(?![A-Za-z0-9_])")
EQ_TOKEN = re.compile(r"-(E|ER)-\d")
GE_TOKEN = re.compile(r"-(G|GR)-\d")


def load_units():
    U = {}
    with open(os.path.join(D, "units.jsonl"), encoding="utf-8") as f:
        for ln in f:
            u = json.loads(ln)
            U[u["unit_id"]] = u
    return U


def load_hyp():
    H = {}
    for r in csv.DictReader(open(os.path.join(D, "hypotheses_inventory.csv"), encoding="utf-8")):
        H[r["hypothesis_id"]] = r
    return H


def cited(s):
    ids = []
    for c in validate.CITE.findall(s):
        ids += validate.UID.findall(c)
    return ids


def unit_view(U, uid):
    u = U.get(uid)
    if not u:
        return {"unit_id": uid, "missing": True}
    return {"unit_id": uid, "kind": u.get("kind4"), "evidence_strength": u.get("evidence_strength"),
            "location": f"{u['report_path']}:{u['line_start']}-{u['line_end']}",
            "hypothesis_states": u.get("hypothesis_states") or {}, "content": u["content"][:500]}


def hyp_view(H, hid):
    h = H.get(hid)
    if not h:
        return {"hypothesis_id": hid, "missing": True}
    return {"hypothesis_id": hid, "current_state": h["current_state"], "ledger_status": h["ledger_status"],
            "version": h["version"], "latest_successors": h["latest_successors"], "superseded_by": h["superseded_by"]}


def scan(rid, U, H):
    p = validate.textbook_path(rid)
    if not p or not os.path.exists(p):
        return None
    lines = open(p, encoding="utf-8").read().split("\n")
    pre = rid[0]
    out, sec, in_pre, in_led = [], "", False, False
    for i, ln in enumerate(lines):
        if "LEDGER-STATUS:BEGIN" in ln or "LEDGER-STATUS:END" in ln:  # 機械生成の台帳注記は対象外
            in_led = "BEGIN" in ln
            continue
        if in_led:
            continue
        if ln.startswith("```"):
            in_pre = not in_pre
            continue
        if in_pre:
            continue
        m = re.match(r"^#{2,3}\s+(.*)", ln)
        if m:
            sec = m.group(1).strip()
            continue
        if not ln.strip() or "<!--" in ln or re.match(r"^\|?\s*-{3}", ln):
            continue
        near = " ".join(lines[max(0, i - 1): i + 2])
        for s in re.findall(r"[^。]*(?:。|$)", ln):
            s = s.strip()
            if not s:
                continue
            ids = cited(s) or cited(ln)
            hyps = sorted(set(HYP.findall(s)))
            rules = []
            if strong_hits(LAW, s) and (hyps or "仮説" in s):
                rules.append("R1")
            if strong_hits(STRONG, s) and ids and any(
                    (U.get(x, {}).get("kind4") in ("仮説", "考察")) or "弱" in str(U.get(x, {}).get("evidence_strength", ""))
                    for x in ids):
                rules.append("R2")
            if len(hyps) == 1:
                st = H.get(hyps[0], {}).get("current_state", "")
                if st and (("棄却" in s and not st.startswith(("棄却", "旧版")) and strong_hits(re.compile("棄却"), s))
                           or (re.search(r"現行|有効", s) and st.startswith("棄却"))):
                    rules.append("R4")
            other = EQ_TOKEN if pre == "G" else GE_TOKEN
            if any(other.search(x) for x in TEXT_ID_RE.findall(s)):
                rules.append("R6")
            if rules:
                out.append({"line": i + 1, "section": sec, "rules": sorted(set(rules)), "sentence": s[:800],
                            "cited_units": [unit_view(U, x) for x in ids[:5]],
                            "hypotheses": [hyp_view(H, h) for h in hyps[:5]]})
        # R5：行単位
        body = re.sub(r"〔[^〕]*〕", "", ln)
        if NUM.search(body) and not cited(ln) and "〔" not in ln and not ln.lstrip().startswith(("|", ">")) and len(body.strip()) > 20:
            if not re.search(r"\d+\s*節|第\s*\d+\s*節|\d+\.\d+\s*(節|で|を|の)", body):
                out.append({"line": i + 1, "section": sec, "rules": ["R5"], "sentence": ln.strip()[:600],
                            "cited_units": [], "hypotheses": []})
    # R3：棄却・旧版の仮説ごとに、教材のどこかで状態（棄却・旧版・後継）が示されているか
    text = "\n".join(lines)
    seen = {}
    for i, ln in enumerate(lines):
        for h in HYP.findall(ln):
            seen.setdefault(h, []).append(i)
    for h, idx in sorted(seen.items()):
        hv = H.get(h)
        if not hv or not hv["current_state"].startswith(("棄却", "旧版")):
            continue
        succ = [x for x in re.split(r"[;；・、\s]+", (hv.get("latest_successors") or "") + ";" + (hv.get("superseded_by") or "")) if x.startswith("H-")]
        ok = False
        for i in idx:
            near = " ".join(lines[max(0, i - 2): i + 3])
            if REJ_OK.search(near) or any(x in near for x in succ):
                ok = True
                break
        if not ok:
            i = idx[0]
            out.append({"line": i + 1, "section": "", "rules": ["R3"], "sentence": lines[i].strip()[:800],
                        "cited_units": [unit_view(U, x) for x in cited(lines[i])[:5]],
                        "hypotheses": [hyp_view(H, h)], "mentions": [j + 1 for j in idx][:20]})
    return {"report_id": rid, "file": os.path.relpath(p, LEARN), "candidates": out}


def r7(rid):
    qp = os.path.join(LEARN, "07_questions", f"{rid}.json")
    ap = os.path.join(LEARN, "08_answers", f"{rid}.json")
    if not (os.path.exists(qp) and os.path.exists(ap)):
        return []
    q = json.load(open(qp, encoding="utf-8"))
    a = {x["id"]: x for x in json.load(open(ap, encoding="utf-8"))}
    q = q if isinstance(q, list) else q.get("questions", [])
    bad = []
    for x in q:
        if x.get("uses_assumed_values"):
            an = a.get(x["id"], {})
            pr = x.get("prompt", "")
            if not re.search(r"仮定|架空|教材用", pr) or not str(an.get("assumed_values_note") or "").strip():
                bad.append({"question_id": x["id"], "rules": ["R7"],
                            "prompt_marks_assumption": bool(re.search(r"仮定|架空|教材用", pr)),
                            "answer_note": an.get("assumed_values_note")})
    return bad


def main():
    U, H = load_units(), load_hyp()
    reps = [r["report_id"] for r in json.load(open(os.path.join(D, "reports.json"), encoding="utf-8"))]
    os.makedirs(OUT, exist_ok=True)
    summ = {}
    for rid in reps:
        res = scan(rid, U, H)
        if res is None:
            continue
        res["assumed_value_issues"] = r7(rid)
        json.dump(res, open(os.path.join(OUT, f"{rid}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        c = Counter(r for x in res["candidates"] for r in x["rules"])
        c["R7"] = len(res["assumed_value_issues"])
        summ[rid] = dict(sorted(c.items()))
    for x in ("G-X", "E-X"):
        b = r7(x)
        if b:
            summ.setdefault(x, {})["R7"] = len(b)
            json.dump({"report_id": x, "candidates": [], "assumed_value_issues": b},
                      open(os.path.join(OUT, f"{x}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    tot = Counter()
    for v in summ.values():
        tot.update(v)
    json.dump({"by_report": summ, "total": dict(sorted(tot.items()))},
              open(os.path.join(os.path.dirname(OUT), "candidates_summary.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(dict(sorted(tot.items())), ensure_ascii=False), len(summ))


if __name__ == "__main__":
    main()
