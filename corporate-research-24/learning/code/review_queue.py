#!/usr/bin/env python3
"""機械検査を先に行い、AI の確認を「指摘箇所・機械で判断できない重要箇所・抜き取り」に絞る。

1. 解き手の答え（12_audit/rounds/<ID>_solve1.json）と公式解答の機械照合
   - 選択：選択肢の記号（ア〜オ・A〜E・(1)〜(9)）の集合を比べる（解き手の答えは先頭から公式解答と同数の記号）
   - 正誤：正・誤（○・×）の並びを比べる
   - 数理モデル計算：解答の check.expected と、解き手の数値（−・▲ を負号に正規化）を許容差内（相対 1% か tolerance の大きい方）で比べる
   - 穴埋め・一問一答：①②… の欄があれば欄ごとに、括弧内の補足を除いた中核語が短ければ包含、長ければ 2 文字組の 6 割以上の一致、
     数値があれば公式の数値の 8 割以上が解き手の答えにあり、かつ長い解答では 2 文字組の 5 割以上が一致するか、
     それ以外は公式解答が短い（30 字以内）ときに正規化した文字列の包含で比べる
   - その他の形式は機械照合しない（照合不能）
2. 問題ごとの確認状態（verification_status）
   - judged_pass：独立解答＋照合（judge）で最終 pass（パイロット章）
   - solver_mech_match：解き手が教材だけで解け（yes）、指摘なし、機械照合で一致
   - solver_ok_unverified：解き手が教材だけで解け（yes）、指摘なし、機械照合の対象外の形式
   - flagged：解き手が partial/no、問題の欠陥を指摘、または機械照合で不一致 → AI 確認の対象
   - machine_only：独立解答なし（機械検査のみ）→ 抜き取りの母集団
3. 最終監査候補（12_audit/final_audit/candidates/<ID>.json）の絞り込み
   - R1・R2・R4・R6（機械では判断できない）：AI 確認の対象
   - R5（引用の無い数値行）：数値が同じ章の単位の原文に現れるかを機械で確かめ、現れない数値を含む行だけ AI 確認の対象
   - R3・R7：機械判定の結果をそのまま記録
4. 抜き取り（決定的。問題 ID のハッシュ順）
   - machine_only の章：各章 4 問（構造理解・上級／構造理解・中級／暗記・初級／計算または応用）
   - 解き手が解いた章：solver_ok_unverified から各章 2 問（解き手の答えと公式解答の照合）
   - 横断問題：各層 6 問（暗記は水準を問わない。初級の問題が少ないため）
出力：12_audit/solver_match.csv、12_audit/review_queue/<ID>.json、12_audit/review_queue/summary.json
"""
import csv, hashlib, json, os, re, sys
from collections import Counter
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
LEARN = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import validate  # noqa: E402

AUD = os.path.join(LEARN, "12_audit")
QDIR = os.path.join(AUD, "review_queue")
CHOICE = re.compile(r"(?<![ァ-ヶー])([ア-オ])(?![ァ-ヶー])|(?<![A-Za-z])([A-E])(?![A-Za-z])|[（(]([1-9])[）)]")
TF = re.compile(r"正しい|誤り|正|誤|○|×|〇")
NUMRX = re.compile(r"-?\d+(?:,\d{3})*(?:\.\d+)?")


def H(s):
    return hashlib.sha256(s.encode()).hexdigest()


def loadq(rid):
    p = os.path.join(LEARN, "07_questions", f"{rid}.json")
    if not os.path.exists(p):
        return []
    q = json.load(open(p, encoding="utf-8"))
    return q if isinstance(q, list) else q.get("questions", [])


def loada(rid):
    p = os.path.join(LEARN, "08_answers", f"{rid}.json")
    if not os.path.exists(p):
        return {}
    a = json.load(open(p, encoding="utf-8"))
    a = a if isinstance(a, list) else a.get("answers", [])
    return {x["id"]: x for x in a}


def choices(s, k=None):
    """選択肢の記号。k を与えると、先頭から k 個の異なる記号（解き手の説明に出る他の記号を除く）。"""
    out = []
    for m in CHOICE.finditer(s[:80]):
        g = next(g for g in m.groups() if g)
        if g not in out:
            out.append(g)
        if k and len(out) >= k:
            break
    return set(out)


def tfseq(s):
    norm = {"正しい": "正", "誤り": "誤", "○": "正", "〇": "正", "×": "誤", "正": "正", "誤": "誤"}
    return [norm[x] for x in TF.findall(s)]


def nums(s):
    out = []
    s = s.replace("−", "-").replace("－", "-").replace("▲", "-").replace("△", "-")
    for x in NUMRX.findall(s):
        try:
            out.append(Fraction(x.replace(",", "")))
        except Exception:
            pass
    return out


def bigram(o, m):
    """公式の語の 2 文字組のうち、解き手の答えに現れる割合（内容の一致の目安）。"""
    ob = {o[i:i + 2] for i in range(len(o) - 1)}
    mb = {m[i:i + 2] for i in range(len(m) - 1)}
    return len(ob & mb) / len(ob) if ob else 1.0


def core(s):
    """括弧内の補足を除いた正規化文字列（欄の中核語）。"""
    return norm(re.sub(r"（[^（）]*）|\([^()]*\)", "", s or ""))


def norm(s):
    return re.sub(r"[\s、。・「」『』（）()［］\[\]：:，,．.]", "", s or "")


def mech(q, a, mine):
    """(comparable, match)"""
    t, off = q.get("type"), str(a.get("answer", ""))
    mine = str(mine or "")
    if t == "選択":
        o = choices(off)
        if o:
            return True, o == choices(mine, len(o))
    if t == "正誤":
        o = tfseq(off)
        if o:
            m = tfseq(mine)
            return True, m[:len(o)] == o
    if t == "数理モデル計算":
        ck = a.get("check") or {}
        exp = ck.get("expected") if isinstance(ck, dict) else None
        try:
            exp = Fraction(str(exp)) if exp is not None else None
        except Exception:
            exp = None
        if exp is not None:
            tol = Fraction(str((ck or {}).get("tolerance") or "0.01"))
            m = nums(mine)
            # 符号は「減少」などの語で表すことがあるため、絶対値でも比べる
            ok = any(abs(x - exp) <= max(abs(exp) * Fraction(1, 100), tol) or
                     abs(abs(x) - abs(exp)) <= max(abs(exp) * Fraction(1, 100), tol) for x in m)
            return True, ok
    if t in ("穴埋め", "一問一答"):
        if "①" in off and "①" in mine:
            # 空欄ごとに、公式の語が解き手の同じ番号の欄に含まれるか
            ob = [core(x) for x in re.split(r"[①-⑳]", off)[1:]]
            mb = [core(x) for x in re.split(r"[①-⑳]", mine)[1:]]
            return True, len(mb) >= len(ob) and all(o and (o in m if len(o) <= 8 else bigram(o, m) >= 0.6) for o, m in zip(ob, mb))
        on = [n for n in nums(off)]
        if on:
            mn = nums(mine)
            hit = sum(any(abs(abs(x) - abs(n)) <= abs(n) * Fraction(1, 1000) for x in mn) for n in on)
            return True, hit >= 0.8 * len(on) and (len(core(off)) <= 30 or bigram(core(off), core(mine)) >= 0.5)
        o = norm(off)
        if 0 < len(o) <= 30:
            m = norm(mine)
            return True, (o in m) or (len(m) >= 2 and m in o)
    return False, None


def judged(rid):
    out = {}
    pats = sorted([p for p in os.listdir(os.path.join(AUD, "rounds")) if p.startswith(f"{rid}_judge")],
                  key=lambda x: int(re.search(r"judge(\d+)", x).group(1)))
    for p in pats:
        for r in json.load(open(os.path.join(AUD, "rounds", p), encoding="utf-8")):
            out[r["id"]] = r
    return out


def unit_text(rid):
    txt = []
    with open(os.path.join(LEARN, "02_learning_design", "units.jsonl"), encoding="utf-8") as f:
        for ln in f:
            u = json.loads(ln)
            if u["report_id"] == rid:
                txt.append(u["content"])
    return "\n".join(txt)


def num_in(n, text):
    n2 = n.replace(",", "")
    return n in text or n2 in text or (n2.isdigit() and len(n2) >= 4 and f"{int(n2):,}" in text)


def pick(lst, k, key):
    return sorted(lst, key=lambda q: H(key + q["id"]))[:k]


def main():
    reps = [r["report_id"] for r in json.load(open(os.path.join(LEARN, "02_learning_design", "reports.json"), encoding="utf-8"))]
    os.makedirs(QDIR, exist_ok=True)
    rows, summ = [], {}
    for rid in reps + ["G-X", "E-X"]:
        Q, A = loadq(rid), loada(rid)
        if not Q:
            continue
        sp = os.path.join(AUD, "rounds", f"{rid}_solve1.json")
        S = {x["id"]: x for x in json.load(open(sp, encoding="utf-8"))["answers"]} if os.path.exists(sp) else {}
        J = judged(rid)
        queue = {"report_id": rid, "flagged": [], "compare_samples": [], "solve_samples": [], "audit_candidates": []}
        unver = []
        for q in Q:
            a, s = A.get(q["id"], {}), S.get(q["id"])
            row = {"report_id": rid, "id": q["id"], "type": q.get("type"), "category": q.get("category"), "level": q.get("level"),
                   "solver": "", "issues": "", "mech_comparable": "", "mech_match": "", "verification_status": "", "flag_reasons": ""}
            if q["id"] in J and J[q["id"]].get("status") in ("pass", "fixed", "solver_error"):
                row["verification_status"] = "judged_pass" if J[q["id"]].get("status") == "pass" else f"judged_{J[q['id']].get('status')}"
            elif s:
                comp, ok = mech(q, a, s.get("my_answer"))
                row.update(solver=s.get("solvable_from_textbook"), issues=";".join(i.get("type", "") for i in s.get("issues") or []),
                           mech_comparable=comp, mech_match=ok)
                reasons = []
                if s.get("solvable_from_textbook") != "yes":
                    reasons.append(f"solver_{s.get('solvable_from_textbook')}")
                if s.get("issues"):
                    reasons.append("solver_issue")
                if comp and not ok:
                    reasons.append("mech_mismatch")
                if reasons:
                    row["verification_status"] = "flagged"
                    row["flag_reasons"] = ";".join(reasons)
                    queue["flagged"].append({"id": q["id"], "reasons": reasons, "solver_answer": s.get("my_answer"),
                                             "solvable": s.get("solvable_from_textbook"), "missing_knowledge": s.get("missing_knowledge"),
                                             "issues": s.get("issues") or []})
                else:
                    row["verification_status"] = "solver_mech_match" if comp else "solver_ok_unverified"
                    if not comp:
                        unver.append(q)
            else:
                row["verification_status"] = "machine_only"
            rows.append(row)
        if S:
            for q in pick(unver, 2, "cmp"):
                queue["compare_samples"].append({"id": q["id"], "solver_answer": S[q["id"]].get("my_answer")})
        elif not J:
            k = 6 if rid.endswith("-X") else 4
            mo = [q for q in Q]
            picks = []
            for cond in (lambda q: q.get("category") == "構造理解" and q.get("level") == "上級",
                         lambda q: q.get("category") == "構造理解" and q.get("level") == "中級",
                         (lambda q: q.get("category") == "暗記") if rid.endswith("-X") else (lambda q: q.get("category") == "暗記" and q.get("level") == "初級"),
                         lambda q: q.get("type") in ("数理モデル計算", "新条件への応用", "反例解釈")):
                c = [q for q in pick([x for x in mo if cond(x)], 3, "smp") if q not in picks]
                if c:
                    picks.append(c[0])
            for q in pick([x for x in mo if x not in picks], k, "smp2"):
                if len(picks) >= k:
                    break
                picks.append(q)
            queue["solve_samples"] = [q["id"] for q in picks[:k]]
        # 最終監査候補の絞り込み
        cp = os.path.join(AUD, "final_audit", "candidates", f"{rid}.json")
        if os.path.exists(cp):
            C = json.load(open(cp, encoding="utf-8"))
            ut = None
            for c in C.get("candidates", []):
                rs = set(c["rules"])
                keep = rs & {"R1", "R2", "R4", "R6", "R3"}
                if "R5" in rs:
                    ut = ut if ut is not None else unit_text(rid)
                    body = re.sub(r"〔[^〕]*〕", "", c["sentence"])
                    miss = [n for n in re.findall(r"(?<![A-Za-z\-\d.,])\d{2,}(?:[.,]\d+)?", body) if not num_in(n, ut)]
                    if miss:
                        c = dict(c, numbers_not_in_units=miss)
                        keep.add("R5")
                if keep:
                    queue["audit_candidates"].append(dict(c, rules=sorted(keep)))
            queue["assumed_value_issues"] = C.get("assumed_value_issues", [])
        json.dump(queue, open(os.path.join(QDIR, f"{rid}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        summ[rid] = {"questions": len(Q), "flagged": len(queue["flagged"]), "compare_samples": len(queue["compare_samples"]),
                     "solve_samples": len(queue["solve_samples"]), "audit_candidates": len(queue["audit_candidates"])}
    cols = ["report_id", "id", "type", "category", "level", "solver", "issues", "mech_comparable", "mech_match", "verification_status", "flag_reasons"]
    with open(os.path.join(AUD, "solver_match.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    st = Counter(r["verification_status"] for r in rows)
    mc = Counter((r["mech_comparable"], r["mech_match"]) for r in rows if r["solver"])
    tot = Counter()
    for v in summ.values():
        tot.update(v)
    json.dump({"by_report": summ, "total": dict(tot), "verification_status": dict(st),
               "mech": {str(k): v for k, v in mc.items()}}, open(os.path.join(QDIR, "summary.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(json.dumps({"total": dict(tot), "status": dict(st), "mech": {str(k): v for k, v in mc.items()}}, ensure_ascii=False))


if __name__ == "__main__":
    main()
