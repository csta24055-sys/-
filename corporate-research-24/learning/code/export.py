"""学習設計台帳と学習データの書き出し。

移植元は 2 つある。
  - research_learning/learning.py（R0213）
  - research_learning/export.py（R0212）

入力を本研究の形に置き換えた。
  - trace.audit → units.jsonl
  - 論文段落 → 原本の単位
  - 論文の教材 → 報告書ごとの教材

列の定義、重要度の変更ログ、優先度の 4 象限、README の SHA-256 は元の設計のまま使う。

  python3 -B learning/code/export.py --at=<UTC時刻> --reviewer=<確認者>
    → 02_learning_design/learning_design.csv（COLS）と learning_design_log.csv（LOG_COLS：重要度の変更履歴）
       11_coverage/learning_data/{lessons.csv, questions.csv, learning_evidence_map.csv, prioritization.csv, curriculum.yaml, README.md}
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
LEARN = HERE.parent
sys.path.insert(0, str(HERE))
from coverage import final_verdicts, importance  # noqa: E402
from validate import CITE, UID, textbook_path, units  # noqa: E402

D = LEARN / "02_learning_design"
OUT = LEARN / "11_coverage" / "learning_data"
REPS = {r["report_id"]: r for r in json.loads((D / "reports.json").read_text(encoding="utf-8"))}
BASE = "3ec7222aea143f783b59a41c76ee3eecabca1f4e"
# learning.py（R0213）の列
COLS = ["unit_id", "chapter", "topic", "importance", "importance_reason", "evidence_strength", "evidence_warning",
        "used_in_materials", "reviewer", "reviewed_at"]
LOG_COLS = ["at", "unit_id", "old", "new", "reason", "reviewer"]
# export.py（R0212）の列
LESSON_COLS = ["lesson_id", "paper_id", "paper_version", "section_id", "source_ids", "claim_ids", "model_ids", "level",
               "importance", "evidence_strength", "explanation", "example", "counterexample", "limits",
               "last_verified_at", "review_status", "file", "heading", "material_version"]
QUESTION_COLS = ["question_id", "lesson_id", "type", "prompt", "correct_answers", "rationale", "source_location",
                 "answer_validation", "assumptions", "synthetic_data_flag", "level", "status", "learning_objective",
                 "section_id", "claim_ids", "paper_version"]
MAP_COLS = ["source_id", "claim_id", "paper_unit", "lesson_id", "question_id"]
PRIO_COLS = ["unit_id", "topic", "importance", "importance_reason", "evidence_strength", "evidence_warning",
             "used_in_materials", "quadrant"]
RANK = {"S": 0, "A": 1, "B": 2, "C": 3}


def _short(text: str, n: int = 400) -> str:
    t = re.sub(r"\s+", " ", text).strip()
    return t if len(t) <= n else t[: n - 1] + "…"


def lessons_of(rid: str) -> list[dict]:
    tp = textbook_path(rid)
    if not tp:
        return []
    out, cur = [], None
    for ln in tp.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^###\s+(\d+\.\d+)\s+(.*)$", ln)
        if m:
            cur = {"sec": m.group(1), "heading": m.group(2), "text": ""}
            out.append(cur)
        elif re.match(r"^##\s", ln):
            cur = None
        elif cur is not None:
            cur["text"] += ln + "\n"
    return out


def write(path: Path, cols: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def independent(u: dict, led_claims: dict, verdicts: dict) -> bool:
    """独立検証の有無（prioritization の象限）：第三者資料（独立性 2 以上）の支持、または supports の検証。"""
    for c in u["ids"].get("claims", []):
        for e in led_claims.get(c, {}).get("evidence", []):
            if e.get("relation") == "support" and (e.get("weights") or {}).get("independence", 0) >= 2:
                return True
    return any(verdicts.get(v) == "supports" for v in u["ids"].get("validations", []))


def main() -> int:
    at = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--at=")), "")
    reviewer = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--reviewer=")), "")
    U = units()
    claims = {json.loads(x)["id"]: json.loads(x) for x in (LEARN.parent / "evidence/claims.jsonl").read_text(encoding="utf-8").splitlines() if x}
    vrd = {json.loads(x)["id"]: json.loads(x)["verdict"] for x in (LEARN.parent / "evidence/validations.jsonl").read_text(encoding="utf-8").splitlines() if x}
    old = {}
    lp = D / "learning_design.csv"
    if lp.is_file():
        old = {r["unit_id"]: r for r in csv.DictReader(lp.open(encoding="utf-8"))}
    design, log, prio, lessons, questions, emap = [], [], [], [], [], []
    for rid in sorted(REPS):
        imp = importance(rid)
        cited = defaultdict(set)
        les = lessons_of(rid)
        for L in les:
            for c in CITE.findall(L["text"]):
                for x in UID.findall(c):
                    cited[x].add(f"{rid}:{L['sec']}")
        for uid, u in ((k, v) for k, v in U.items() if v["report_id"] == rid):
            auto = u["block_type"].startswith("auto_")
            r = imp.get(uid, {})
            lvl = "C" if auto else r.get("importance", "")
            reason = ("自動生成ブロック（出典表・監査状況）。学習対象の知識ではないため C。消去せず原本対応表に残す" if auto
                      else r.get("reason", ""))
            used = ";".join(sorted(cited.get(uid, set())))
            row = {"unit_id": uid, "chapter": rid, "topic": f"{u['h2']}｜{u['h3']}".strip("｜"), "importance": lvl,
                   "importance_reason": reason, "evidence_strength": u["evidence_strength"],
                   "evidence_warning": u["evidence_warning"], "used_in_materials": used, "reviewer": reviewer, "reviewed_at": at}
            design.append(row)
            if uid in old and old[uid]["importance"] != lvl:
                log.append({"at": at, "unit_id": uid, "old": old[uid]["importance"], "new": lvl,
                            "reason": f"教材の照合・修正の反映（新しい理由：{reason}）", "reviewer": reviewer})
            ind = independent(u, claims, vrd)
            quad = ("重要・独立検証あり" if lvl in ("S", "A") and ind else "重要・独立検証なし（経験則・企業開示として教える）"
                    if lvl in ("S", "A") else "補足・独立検証あり" if ind else "補足・独立検証なし")
            prio.append({**row, "quadrant": quad})
        ver = final_verdicts(rid)
        for L in les:
            ids = sorted({x for c in CITE.findall(L["text"]) for x in UID.findall(c) if x in U})
            cl = sorted({c for x in ids for c in U[x]["ids"].get("claims", [])})
            src = sorted({e["source_id"] for c in cl for e in claims.get(c, {}).get("evidence", [])})
            hy = sorted({h for x in ids for h in U[x]["ids"].get("hypotheses", [])})
            lv = re.search(r"【(初級|中級|上級)】", L["heading"])
            imps = [imp.get(x, {}).get("importance", "C") for x in ids]
            weakest = sorted({U[x]["evidence_strength"] for x in ids})
            lessons.append({"lesson_id": f"{rid}:{L['sec']}", "paper_id": rid, "paper_version": BASE[:7], "section_id": L["sec"],
                            "source_ids": ";".join(src), "claim_ids": ";".join(cl), "model_ids": ";".join(hy),
                            "level": lv.group(1) if lv else "", "importance": min(imps, key=lambda k: RANK.get(k, 9)) if imps else "",
                            "evidence_strength": " / ".join(weakest), "explanation": _short(CITE.sub("", L["text"])),
                            "example": "", "counterexample": "あり" if re.search(r"K-[A-Z]", L["text"]) or "反例" in L["text"] else "",
                            "limits": "あり" if re.search(r"限界|条件|ただし", L["text"]) else "", "last_verified_at": at,
                            "review_status": "独立解答による確認済み" if ver else "未確認",
                            "file": str(textbook_path(rid).relative_to(LEARN)), "heading": L["heading"], "material_version": BASE[:7]})
            for x in ids:
                for c in U[x]["ids"].get("claims", []) or [""]:
                    for s in sorted({e["source_id"] for e in claims.get(c, {}).get("evidence", [])}) or [""]:
                        emap.append({"source_id": s, "claim_id": c, "paper_unit": x, "lesson_id": f"{rid}:{L['sec']}", "question_id": ""})
        for key in (rid,):
            qp, ap = LEARN / "07_questions" / f"{key}.json", LEARN / "08_answers" / f"{key}.json"
            if not qp.is_file():
                continue
            A = {a["id"]: a for a in json.loads(ap.read_text(encoding="utf-8"))}
            for q in json.loads(qp.read_text(encoding="utf-8")):
                a = A.get(q["id"], {})
                secs = [str(s) for s in q.get("textbook_sections", [])]
                v = ver.get(q["id"], {})
                questions.append({"question_id": q["id"], "lesson_id": ";".join(f"{rid}:{s}" for s in secs), "type": q["type"],
                                  "prompt": q["prompt"], "correct_answers": a.get("answer", ""), "rationale": _short(a.get("reasoning", ""), 600),
                                  "source_location": a.get("original_location", ""),
                                  "answer_validation": (f"検算 {a['check']['expr']}" if a.get("check") else "") +
                                                       (f" 独立解答 第{v['round']}回：解けた={v['solvable']}・一致={v['match']}" if v else " 独立解答 未実施"),
                                  "assumptions": a.get("assumed_values_note", ""), "synthetic_data_flag": "yes" if q.get("uses_assumed_values") else "no",
                                  "level": q["level"], "status": v.get("status") or ("verified" if v.get("solvable") == "yes" and v.get("match") == "yes" else "unverified"),
                                  "learning_objective": q["category"], "section_id": ";".join(secs),
                                  "claim_ids": ";".join(c for x in q.get("unit_ids", []) if x in U for c in U[x]["ids"].get("claims", [])),
                                  "paper_version": BASE[:7]})
                for x in q.get("unit_ids", []):
                    if x in U:
                        for c in U[x]["ids"].get("claims", []) or [""]:
                            emap.append({"source_id": "", "claim_id": c, "paper_unit": x, "lesson_id": ";".join(f"{rid}:{s}" for s in secs),
                                         "question_id": q["id"]})
    write(lp, COLS, design)
    logp = D / "learning_design_log.csv"
    prev = list(csv.DictReader(logp.open(encoding="utf-8"))) if logp.is_file() else []
    write(logp, LOG_COLS, prev + log)
    write(OUT / "lessons.csv", LESSON_COLS, lessons)
    write(OUT / "questions.csv", QUESTION_COLS, questions)
    write(OUT / "learning_evidence_map.csv", MAP_COLS, emap)
    write(OUT / "prioritization.csv", PRIO_COLS, prio)
    # curriculum.yaml（章・対象・水準・依存）
    Y = ["# 章ごとの対象・水準・前提（terms/<ID>.json の prerequisite_* と、18 節の水準の目安から）", "chapters:"]
    for rid, rp in sorted(REPS.items()):
        tp = D / "terms" / f"{rid}.json"
        t = json.loads(tp.read_text(encoding="utf-8")) if tp.is_file() else {}
        Y += [f"  - id: {rid}", f"    title: \"{rp['title']}\"", f"    layer: {rp['layer']}",
              "    levels: {初級: '1-6 節', 中級: '7-13 節', 上級: '14-16 節'}",
              "    prerequisite_chapters: [" + ", ".join(f'"{x}"' for x in t.get("prerequisite_chapters", [])) + "]",
              "    prerequisite_knowledge: [" + ", ".join(json.dumps(x, ensure_ascii=False) for x in t.get("prerequisite_knowledge", [])) + "]",
              f"    terms: {len(t.get('terms', []))}"]
    (OUT / "curriculum.yaml").write_text("\n".join(Y) + "\n", encoding="utf-8")
    man = json.loads((LEARN / "01_original_manifest/manifest.json").read_text(encoding="utf-8"))
    rep_rows = [f"| {r['report_id']} | {r['path']} | {r['sha256'][:16]}… |" for r in man["files"] if r["kind"] == "report"]
    led = [f"| {r['path']} | {r['sha256'][:16]}… |" for r in man["files"] if r["path"] in (
        "evidence/claims.jsonl", "evidence/hypotheses.jsonl", "evidence/validations.jsonl", "evidence/sources.jsonl",
        "evidence/metrics.jsonl", "shared/counterexamples.jsonl", "shared/transfers.jsonl")]
    (OUT / "README.md").write_text("\n".join([
        "# 学習データ（表示形式から分離した教材の内容）", "",
        f"原本：csta24055-sys/- claude/jolly-archimedes-iqt4ns @{BASE}。生成：{at}（確認者 {reviewer}）。",
        f"lessons {len(lessons)}・questions {len(questions)}・evidence map {len(emap)} 経路・prioritization {len(prio)} 単位。", "",
        "## 親原本（報告書）の SHA-256", "", "| ID | パス | SHA-256 |", "|---|---|---|", *rep_rows, "",
        "## 台帳の SHA-256", "", "| パス | SHA-256 |", "|---|---|", *led, ""]), encoding="utf-8")
    print(f"学習設計台帳 {len(design)} 行（変更ログ +{len(log)}）・lessons {len(lessons)}・questions {len(questions)}・map {len(emap)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
