#!/usr/bin/env python3
"""解答に現れる台帳 ID（仮説 H-・検証 V-・反例 K-・主張 C- など）が、問題の textbook_sections の節に書かれているかを機械で確かめる。

背景：横断問題の抜き取りで、解答の根拠が指定節に無く別の節にある問題が見つかった。これを全問に機械で当てる。

規則
- 解答（answer）の本文に現れる ID ごとに、問題の textbook_sections が指す節の本文を探す。
  章の問題の節は「7.3」（同じ章）、横断問題の節は「G25:15.2」の形。
- 指定節に無く、同じ章（横断問題は同じ層の章）の別の節にある → 節の指定を補う（--fix のとき、問題と解答の textbook_sections に
  その節を足す。問題文・解答文は変えない）。
- どの教材にも無い → 「教材に無い ID」として記録し、人の確認に回す（教材だけで解けない恐れ）。
出力：12_audit/answer_sections.csv（全件）、12_audit/answer_sections_summary.json
  python3 -B learning/code/answer_sections.py [--fix]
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

AUD = os.path.join(LEARN, "12_audit")
_SEC = {}


def sections(rid):
    """{"7.3": 本文, "7": 本文（## 単位）}"""
    if rid in _SEC:
        return _SEC[rid]
    p = validate.textbook_path(rid)
    out = {}
    if p and os.path.exists(p):
        cur2 = cur3 = None
        for ln in open(p, encoding="utf-8").read().split("\n"):
            m2 = re.match(r"^##\s+(\d+)\.\s", ln)
            m3 = re.match(r"^###\s+(\d+\.\d+)\s", ln)
            if m2:
                cur2, cur3 = m2.group(1), None
                out.setdefault(cur2, "")
                continue
            if m3:
                cur3 = m3.group(1)
                out.setdefault(cur3, "")
                continue
            if cur2:
                out[cur2] += ln + "\n"
            if cur3:
                out[cur3] += ln + "\n"
    _SEC[rid] = out
    return out


def resolve(rid, sec):
    """節の指定 → (章ID, 節番号)"""
    if ":" in sec:
        c, n = sec.split(":", 1)
        return c.strip(), n.strip()
    return rid, sec.strip()


def find(chapters, x):
    """ID x が現れる（章, ### 節）の一覧"""
    hits = []
    for c in chapters:
        for n, t in sections(c).items():
            if "." in n and x in t:
                hits.append((c, n))
    return hits


def main():
    fix = "--fix" in sys.argv
    reps = [r["report_id"] for r in json.load(open(os.path.join(LEARN, "02_learning_design", "reports.json"), encoding="utf-8"))]
    rows, changed = [], Counter()
    for rid in reps + ["G-X", "E-X"]:
        qp, ap = os.path.join(LEARN, "07_questions", f"{rid}.json"), os.path.join(LEARN, "08_answers", f"{rid}.json")
        if not (os.path.exists(qp) and os.path.exists(ap)):
            continue
        Q = json.load(open(qp, encoding="utf-8"))
        A = json.load(open(ap, encoding="utf-8"))
        Am = {a["id"]: a for a in A}
        cross = rid.endswith("-X")
        layer_ch = [r for r in reps if r[0] == rid[0]]
        dirty = False
        for q in Q:
            a = Am.get(q["id"])
            if not a:
                continue
            ids = sorted(set(TEXT_ID_RE.findall(str(a.get("answer", "")))))
            if not ids:
                continue
            secs = [resolve(rid, s) for s in q.get("textbook_sections", [])]
            for x in ids:
                inside = any(x in sections(c).get(n, "") for c, n in secs)
                if inside:
                    rows.append({"report_id": rid, "id": q["id"], "ledger_id": x, "status": "ok", "added": ""})
                    continue
                pool = sorted({c for c, _ in secs}) if cross else [rid]
                hits = find(pool, x) or (find(layer_ch, x) if cross else [])
                if hits:
                    c, n = hits[0]
                    add = f"{c}:{n}" if cross else n
                    rows.append({"report_id": rid, "id": q["id"], "ledger_id": x, "status": "added_section" if fix else "other_section", "added": add})
                    if fix and add not in q["textbook_sections"]:
                        q["textbook_sections"].append(add)
                        if isinstance(a.get("textbook_sections"), list) and add not in a["textbook_sections"]:
                            a["textbook_sections"].append(add)
                        secs.append(resolve(rid, add))
                        dirty = True
                        changed[rid] += 1
                else:
                    rows.append({"report_id": rid, "id": q["id"], "ledger_id": x, "status": "not_in_textbook", "added": ""})
        if fix and dirty:
            json.dump(Q, open(qp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            json.dump(A, open(ap, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with open(os.path.join(AUD, "answer_sections.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["report_id", "id", "ledger_id", "status", "added"])
        w.writeheader()
        w.writerows(rows)
    st = Counter(r["status"] for r in rows)
    nq = len({(r["report_id"], r["id"]) for r in rows if r["status"] == "not_in_textbook"})
    summ = {"status": dict(st), "questions_with_id_not_in_textbook": nq, "sections_added_by_report": dict(changed), "fix": fix}
    json.dump(summ, open(os.path.join(AUD, "answer_sections_summary.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(summ, ensure_ascii=False))


if __name__ == "__main__":
    main()
