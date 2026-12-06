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
  問題確認率 問題のうち、最後の独立解答で「教材だけで解けた」かつ「公式解答と一致」と判定された割合

  python3 -B learning/code/coverage.py
    → 11_coverage/correspondence.csv           単位ごとの経路（原本→論点→節→問題→解答→検証）
       11_coverage/diff_table.csv              教材で本文に使っていない単位と理由・誤解の恐れ（learning.py の差分表の列）
       11_coverage/coverage_summary.json       報告書別・層別・全体の 3 つの率と S/A/B/C 内訳
       11_coverage/hypotheses_reflection.csv   473 仮説の教材への反映（節・問題）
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
    rows, diff = [], []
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
        ver = final_verdicts(rid)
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
            vok = [q for q in qs if ver.get(q, {}).get("solvable") == "yes" and ver.get(q, {}).get("match") == "yes"]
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
        c["questions_verified"] = sum(1 for q in Q if ver.get(q["id"], {}).get("solvable") == "yes" and ver.get(q["id"], {}).get("match") == "yes")
        c["questions_judged"] = sum(1 for q in Q if q["id"] in ver)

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
                "questions": t["questions"], "questions_judged": t["questions_judged"], "questions_verified": t["questions_verified"],
                "question_confirmation_rate": round(t["questions_verified"] / t["questions"], 4) if t["questions"] else None}
    summary = {"definitions": __doc__.split("3 つの率を")[1].split("python3")[0].strip(),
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
          f"問題確認率 {a['question_confirmation_rate']}（問題 {a['questions']}、判定済み {a['questions_judged']}）。仮説の反映 {summary['hypotheses']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
