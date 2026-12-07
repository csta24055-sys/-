"""網羅と対応の計測（成果物⑥の数値部分）。WLC 教材の coverage.py（R0841）の考え方を移植した。

元の考え方：
  - 節ごとに支える問題の数と種類を数える。
  - 後の節から参照される数（前提としての重さ）を数える。
  - 等級による削除はしない。

本教材では、計測の単位を「原本の単位（unit）」に広げ、次の経路を 1 行 1 単位で機械可読に出す。

  原本の単位 → 論点（重要度表）→ 教材の節 → 問題 → 解答 → 検証（独立の解き手の判定）

3 つの率を、互いに別の指標として示す（読了記録では網羅を保証しない）。
  網羅率     単位が教材の節に割り当てられ（重要度表）、かつ教材本文の〔単位ID〕で実際に引かれている割合
  対応率     S・A の単位のうち、教材の節 → 問題 → 解答 の経路がある割合
  問題確認率 問題のうち、独立の解き手が教材だけで解き、その答えが公式解答と一致すると確認された割合
             （一致の確認は、照合担当の判定・機械照合・確認担当の照合・抜き取りのいずれか）

問題ごとの確認状態（11_coverage/question_verification.csv）は次の順で決める。後のものほど優先する。
  machine_only           機械検査（validate.py）のみ
  solver_ok_unverified   独立解答で「教材だけで解けた」・指摘なし。公式解答との照合は機械照合の対象外の形式
  solver_mech_match      独立解答で「教材だけで解けた」・指摘なし・機械照合で一致（review_queue.py）
  flagged_pending        独立解答で指摘・不一致があり、確認担当の判定がまだ無い
  review_pass            確認担当が、指摘・不一致・抜き取りを照合して一致（欠陥なし）と判定
  review_fixed           確認担当が問題・解答・教材を直した（直した後の再解答はしていない）
  review_solver_error    確認担当が、問題・解答は妥当で解き手の誤りと判定
  sample_pass / sample_fixed  抜き取りの独立解答（教材だけで解いた後に照合）で一致／修正
  judged_pass / judged_fixed  独立解答・照合・再解答の 2 回の照合（パイロット章）の最終判定
確認済み（問題確認率の分子）は solver_mech_match・review_pass・sample_pass・judged_pass。

  python3 -B learning/code/coverage.py
    → 11_coverage/correspondence.csv           単位ごとの経路（原本→論点→節→問題→解答→検証）
       11_coverage/diff_table.csv              教材で本文に使っていない単位と理由・誤解の恐れ（learning.py の差分表の列）
       11_coverage/coverage_summary.json       報告書別・層別・全体の 3 つの率と S/A/B/C 内訳
       11_coverage/hypotheses_reflection.csv   473 仮説の教材への反映（節・問題）
       11_coverage/question_verification.csv   問題ごとの確認状態（横断問題を含む）
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
LEARN = HERE.parent
sys.path.insert(0, str(HERE))
from validate import CITE, UID, textbook_path, units  # noqa: E402

D = LEARN / "02_learning_design"
OUT = LEARN / "11_coverage"
AUD = LEARN / "12_audit"
REPS = {r["report_id"]: r for r in json.loads((D / "reports.json").read_text(encoding="utf-8"))}
HID = re.compile(r"H-[A-Z][A-Z0-9_]*(?:-[A-Z0-9_]+)*-\d{2,4}")


def importance(rid: str) -> dict:
    p = D / "importance" / f"{rid}.tsv"
    if not p.is_file():
        return {}
    return {r["unit_id"].strip(): r for r in csv.DictReader(p.open(encoding="utf-8"), delimiter="\t")}


def textbook_cites(rid: str) -> tuple[dict, dict]:
    """教材本文で〔単位ID〕が引かれている節（### N.M）と、仮説 ID が現れる節。"""
    tp = textbook_path(rid)
    cites, hyps = defaultdict(set), defaultdict(set)
    if not tp:
        return cites, hyps
    sec = "0"
    for ln in tp.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^##\s+(\d+)\.", ln) or re.match(r"^###\s+(\d+\.\d+)\s", ln)
        if m:
            sec = m.group(1)
            continue
        for c in CITE.findall(ln):
            for x in UID.findall(c):
                cites[x].add(sec)
        for h in HID.findall(ln):
            hyps[h].add(f"{rid}:{sec}")
    return cites, hyps


CONFIRMED = {"solver_mech_match", "review_pass", "sample_pass", "judged_pass"}


def verification(rid: str, Q: list) -> dict:
    """問題ごとの確認状態。{問題ID: {"status", "confirmed", "independent", "source"}}"""
    out = {q["id"]: {"status": "machine_only", "independent": False, "source": "validate.py"} for q in Q}
    sm = AUD / "solver_match.csv"
    if sm.is_file():
        for r in csv.DictReader(sm.open(encoding="utf-8")):
            if r["report_id"] != rid or r["id"] not in out:
                continue
            st = r["verification_status"]
            if st == "flagged":
                out[r["id"]] = {"status": "flagged_pending", "independent": True, "source": "rounds/solve1"}
            elif st in ("solver_mech_match", "solver_ok_unverified"):
                out[r["id"]] = {"status": st, "independent": True, "source": "rounds/solve1 + review_queue.py"}
    rv = AUD / "review" / f"{rid}.json"
    if rv.is_file():
        d = json.loads(rv.read_text(encoding="utf-8"))
        for x in d.get("flagged", []) + d.get("compare_samples", []):
            if x.get("id") not in out:
                continue
            v = x.get("verdict", "")
            if "matches_official" in x and v != "fixed":
                v = "pass" if x.get("matches_official") is True else "fixed"
            out[x["id"]] = {"status": {"pass": "review_pass", "fixed": "review_fixed", "solver_error": "review_solver_error"}.get(v, "flagged_pending"),
                            "independent": True, "source": f"review/{rid}.json"}
        for x in d.get("solve_samples", []):
            if x.get("id") not in out:
                continue
            ok = x.get("matches_official") is True and x.get("solvable_from_textbook") == "yes" and x.get("verdict") != "fixed"
            out[x["id"]] = {"status": "sample_pass" if ok else "sample_fixed", "independent": True, "source": f"rounds/{rid}_sample.json"}
    for qid, j in final_verdicts(rid).items():
        if qid in out:
            ok = j["solvable"] == "yes" and j["match"] in ("yes", True) and j["status"] == "pass"
            out[qid] = {"status": "judged_pass" if ok else f"judged_{j['status'] or 'fixed'}", "independent": True, "source": f"rounds/{rid}_judge{j['round']}.json"}
    for v in out.values():
        v["confirmed"] = v["status"] in CONFIRMED
    return out


def final_verdicts(rid: str) -> dict:
    """最後の独立解答の判定（judge*.json の最大番号）。{問題ID: {"solvable":…, "match":…, "round":n}}"""
    out = {}
    for p in sorted((AUD / "rounds").glob(f"{rid}_judge*.json"), key=lambda x: int(re.search(r"judge(\d+)", x.name).group(1))):
        n = int(re.search(r"judge(\d+)", p.name).group(1))
        for r in json.loads(p.read_text(encoding="utf-8")):
            out[r["id"]] = {"solvable": r.get("solvable_from_textbook"), "match": r.get("matches_official"),
                            "status": r.get("status", ""), "round": n}
    return out


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    U = units()
    rows, diff, vrows = [], [], []
    summary = {}
    hyp_sec, hyp_q = defaultdict(set), defaultdict(set)
    per = defaultdict(lambda: Counter())
    for rid in sorted(REPS):
        imp = importance(rid)
        cites, hyps = textbook_cites(rid)
        for h, s in hyps.items():
            hyp_sec[h] |= s
        qp, ap = LEARN / "07_questions" / f"{rid}.json", LEARN / "08_answers" / f"{rid}.json"
        Q = json.loads(qp.read_text(encoding="utf-8")) if qp.is_file() else []
        A = {a["id"]: a for a in json.loads(ap.read_text(encoding="utf-8"))} if ap.is_file() else {}
        ver = verification(rid, Q)
        for q in Q:
            vrows.append({"report_id": rid, "id": q["id"], "type": q.get("type"), "category": q.get("category"), "level": q.get("level"),
                          **{k: ver[q["id"]][k] for k in ("status", "confirmed", "independent", "source")}})
        q_of = defaultdict(list)
        for q in Q:
            for x in q.get("unit_ids", []):
                q_of[x].append(q["id"])
            for h in set(q.get("hypothesis_ids", [])) | set(HID.findall(q.get("prompt", ""))) | set(A.get(q["id"], {}).get("hypothesis_ids", []) or []):
                hyp_q[h].add(q["id"])
        c = per[rid]
        for uid, u in ((k, v) for k, v in U.items() if v["report_id"] == rid):
            r = imp.get(uid, {})
            auto = u["block_type"].startswith("auto_")
            lvl = "C" if auto else r.get("importance", "")
            assigned = [s for s in re.split(r"[;；,、]", r.get("sections", "") or "") if s.strip() and s.strip() != "-"]
            cited_in = sorted(cites.get(uid, set()))
            qs = q_of.get(uid, [])
            ans = [q for q in qs if q in A]
            vok = [q for q in qs if ver.get(q, {}).get("confirmed")]
            covered = bool(cited_in)
            rows.append({"unit_id": uid, "report_id": rid, "layer": u["layer"], "h2": u["h2"], "h3": u["h3"],
                         "lines": f"L{u['line_start']}-{u['line_end']}", "kind": u["kind"], "evidence_strength": u["evidence_strength"],
                         "importance": lvl, "importance_reason": "自動生成ブロック（出典表・監査状況）。学習対象の知識ではない。出典の逆引きは原本と出典表で行う" if auto else r.get("reason", ""),
                         "level": r.get("level", ""), "assigned_sections": ";".join(assigned), "cited_in_sections": ";".join(cited_in),
                         "questions": ";".join(qs), "answers": ";".join(ans), "verified_questions": ";".join(vok),
                         "treatment": r.get("treatment", "")})
            c[f"units_{lvl or '未判定'}"] += 1
            if covered:
                c[f"covered_{lvl or '未判定'}"] += 1
            if lvl in ("S", "A") and covered and ans:
                c["sa_path"] += 1
            if not covered:
                risk = ("高：S・A の論点が教材本文に無い（要対応）" if lvl in ("S", "A") else
                        "中：条件・反例を含む B の単位" if lvl == "B" and (u["has_condition"] or u["has_counterexample"]) else
                        "低" if lvl in ("B", "C") else "未判定")
                diff.append({"unit_id": uid, "report_id": rid, "kind": u["kind"], "importance": lvl,
                             "treatment": r.get("treatment", "") or ("自動生成ブロック" if auto else ""),
                             "assigned_sections": ";".join(assigned), "content_head": u["content"][:120].replace("\n", " "),
                             "misunderstanding_risk": risk})
        c["questions"] = len(Q)
        c["questions_verified"] = sum(1 for q in Q if ver[q["id"]]["confirmed"])
        c["questions_independent"] = sum(1 for q in Q if ver[q["id"]]["independent"])
        for q in Q:
            c[f"qstatus_{ver[q['id']]['status']}"] += 1

    def rates(cs: list[Counter]) -> dict:
        t = Counter()
        for x in cs:
            t.update(x)
        units_all = sum(v for k, v in t.items() if k.startswith("units_"))
        cov_all = sum(v for k, v in t.items() if k.startswith("covered_"))
        sa = t["units_S"] + t["units_A"]
        return {"units": units_all, "by_importance": {k: {"units": t[f"units_{k}"], "covered": t[f"covered_{k}"],
                                                          "coverage_rate": round(t[f"covered_{k}"] / t[f"units_{k}"], 4) if t[f"units_{k}"] else None}
                                                      for k in ("S", "A", "B", "C", "未判定")},
                "coverage_rate_all": round(cov_all / units_all, 4) if units_all else None,
                "coverage_rate_SA": round((t["covered_S"] + t["covered_A"]) / sa, 4) if sa else None,
                "correspondence_rate_SA": round(t["sa_path"] / sa, 4) if sa else None,
                "questions": t["questions"], "questions_independent": t["questions_independent"], "questions_verified": t["questions_verified"],
                "question_confirmation_rate": round(t["questions_verified"] / t["questions"], 4) if t["questions"] else None,
                "independent_solve_rate": round(t["questions_independent"] / t["questions"], 4) if t["questions"] else None,
                "question_status": {k[8:]: v for k, v in sorted(t.items()) if k.startswith("qstatus_")}}
    cross = {}
    for x in ("G-X", "E-X"):
        qp = LEARN / "07_questions" / f"{x}.json"
        if qp.is_file():
            Q = json.loads(qp.read_text(encoding="utf-8"))
            ver = verification(x, Q)
            for q in Q:
                vrows.append({"report_id": x, "id": q["id"], "type": q.get("type"), "category": q.get("category"), "level": q.get("level"),
                              **{k: ver[q["id"]][k] for k in ("status", "confirmed", "independent", "source")}})
            cross[x] = {"questions": len(Q), "questions_verified": sum(v["confirmed"] for v in ver.values()),
                        "questions_independent": sum(v["independent"] for v in ver.values()),
                        "question_status": dict(Counter(v["status"] for v in ver.values()))}
    if vrows:
        with (OUT / "question_verification.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(vrows[0]))
            w.writeheader()
            w.writerows(vrows)
    summary = {"definitions": "3 つの率を" + __doc__.split("3 つの率を")[1].split("python3")[0].strip(),
               "cross_questions": cross,
               "all": rates(list(per.values())),
               "general": rates([per[r] for r in per if r.startswith("G")]),
               "equipment": rates([per[r] for r in per if r.startswith("E")]),
               "by_report": {r: rates([per[r]]) for r in sorted(per)}}
    cols = list(rows[0])
    with (OUT / "correspondence.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    with (OUT / "diff_table.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(diff[0]) if diff else ["unit_id"])
        w.writeheader()
        w.writerows(diff)
    inv = list(csv.DictReader((D / "hypotheses_inventory.csv").open(encoding="utf-8")))
    for r in inv:
        h = r["hypothesis_id"]
        r["textbook_sections"] = ";".join(sorted(hyp_sec.get(h, set())))
        r["questions"] = ";".join(sorted(hyp_q.get(h, set())))
        r["reflected_in_materials"] = "yes" if r["textbook_sections"] else ("報告書で言及なし" if not r["mentioned_in_units"] else "no")
    with (OUT / "hypotheses_reflection.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(inv[0]))
        w.writeheader()
        w.writerows(inv)
    summary["hypotheses"] = dict(Counter(r["reflected_in_materials"] for r in inv))
    (OUT / "coverage_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    a = summary["all"]
    print(f"単位 {a['units']}：網羅率 {a['coverage_rate_all']}・S/A 網羅率 {a['coverage_rate_SA']}・S/A 対応率 {a['correspondence_rate_SA']}・"
          f"問題確認率 {a['question_confirmation_rate']}・独立解答率 {a['independent_solve_rate']}（問題 {a['questions']}）。状態 {a['question_status']}。仮説の反映 {summary['hypotheses']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
