"""問題集・解答集の書き出しと、形式×水準の空き調査（成果物④の原稿）。

WLC 教材の problems.py の後半（R0847：解答が使う教材の節の実在確認、種類×水準の空き、problems.md・solutions.md・
problems.json の書き出し）を、問題を JSON（07_questions・08_answers）で持つ形に移植した。問題と解答は別の文書にする。

  python3 -B learning/code/questions_io.py
    → 07_questions/md/<報告書ID>_問題.md、08_answers/md/<報告書ID>_解答.md、
       07_questions/md/<層>_横断問題.md、08_answers/md/<層>_横断解答.md（横断問題があれば）
       11_coverage/question_matrix.csv（報告書×形式×水準×区分の数）
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
LEARN = HERE.parent
sys.path.insert(0, str(HERE))
from validate import LEVELS, TYPES, textbook_path  # noqa: E402

REPS = {r["report_id"]: r for r in json.loads((LEARN / "02_learning_design/reports.json").read_text(encoding="utf-8"))}
LAYER_JA = {"general": "一般層（総合企業構造）", "equipment": "設備層（設備・環境工学）"}


def load(rid: str) -> tuple[list, dict]:
    qp, ap = LEARN / "07_questions" / f"{rid}.json", LEARN / "08_answers" / f"{rid}.json"
    if not qp.is_file():
        return [], {}
    Q = json.loads(qp.read_text(encoding="utf-8"))
    A = {a["id"]: a for a in json.loads(ap.read_text(encoding="utf-8"))} if ap.is_file() else {}
    return Q, A


def esc(s: str) -> str:
    return (s or "").replace("\r", "").strip()


def q_block(q: dict, head: str = "###") -> list[str]:
    tag = f"{q['type']}・{q['category']}・{q['level']}" + ("・教材用の仮定値を使う" if q.get("uses_assumed_values") else "")
    L = [f"{head} {q['id']}（{tag}）", "", esc(q["prompt"]), ""]
    if q.get("choices"):
        L += [f"- {esc(c)}" for c in q["choices"]] + [""]
    secs = "、".join(str(s) for s in q.get("textbook_sections", []))
    if secs:
        L += [f"small: 教材の節：{secs}", ""]
    return L


def a_block(q: dict, a: dict) -> list[str]:
    L = [f"### {q['id']}", "", f"**正解**：{esc(a.get('answer'))}", "", f"**考え方**：{esc(a.get('reasoning'))}", ""]
    if a.get("prerequisites"):
        L += [f"**前提知識**：{'、'.join(esc(x) for x in a['prerequisites'])}", ""]
    L += [f"**教材の節**：{'、'.join(str(s) for s in a.get('textbook_sections', []))}", "",
          f"**原本の位置**：{esc(a.get('original_location'))}", ""]
    ids = list(a.get("evidence_ids") or []) + list(a.get("hypothesis_ids") or [])
    if ids:
        L += [f"**証拠・仮説の ID**：{'、'.join(ids)}", ""]
    if a.get("common_errors"):
        L += [f"**誤答しやすい点**：{esc(a['common_errors'])}", ""]
    if a.get("conditions"):
        L += [f"**成立条件・注意**：{esc(a['conditions'])}", ""]
    c = a.get("check")
    if c:
        L += [f"**検算**：{c.get('expr')} → 期待値 {c.get('expected')}（許容差 {c.get('tolerance', 0)}）。validate.py で有理数計算により確認。", ""]
    if a.get("assumed_values_note") or q.get("uses_assumed_values"):
        L += [f"**仮定値の注意**：{esc(a.get('assumed_values_note')) or '問題の数値は教材用の仮定値で、研究の実データではない。'}", ""]
    return L


def questions_md(rid: str, Q: list, title: str) -> str:
    L = [f"# {title}", "",
         f"small: 解答と解説は別冊（{rid}_解答）にある。まず教材だけを使って解くこと。問題の数値で「教材用の仮定値」とあるものは研究の実データではない。", ""]
    for cat in ("暗記", "構造理解"):
        qs = [q for q in Q if q.get("category") == cat]
        if not qs:
            continue
        L += [f"## {cat}の問題（{len(qs)} 問）", ""]
        for lv in LEVELS:
            for q in [x for x in qs if x.get("level") == lv]:
                L += q_block(q)
    return "\n".join(L) + "\n"


def answers_md(rid: str, Q: list, A: dict, title: str) -> str:
    L = [f"# {title}", "", "small: 問題文は別冊にある。解答の根拠は、教材の節と原本の単位 ID（〔G15-0042〕の形）で示す。", ""]
    for cat in ("暗記", "構造理解"):
        qs = [q for q in Q if q.get("category") == cat]
        if qs:
            L += [f"## {cat}の問題", ""]
            for q in qs:
                L += a_block(q, A.get(q["id"], {}))
    return "\n".join(L) + "\n"


def section18(rid: str) -> str:
    """教材の 18 節に差し込む確認問題（解答なし）。"""
    Q, _ = load(rid)
    qs = [q for q in Q if q.get("in_textbook")]
    if not qs:
        return "原本の論点に対応する問題は問題集（別冊）にある。"
    L = [f"次の問題は教材だけで解ける。解答は別冊「{rid} 解答と解説」にある（解答は最初に見ないこと）。全 {len(Q)} 問の問題集は別冊「{rid} 問題集」。", ""]
    for q in qs:
        L += q_block(q, "###")
    return "\n".join(L)


def main() -> int:
    (LEARN / "07_questions/md").mkdir(parents=True, exist_ok=True)
    (LEARN / "08_answers/md").mkdir(parents=True, exist_ok=True)
    matrix = Counter()
    n = 0
    for rid, rp in sorted(REPS.items()):
        Q, A = load(rid)
        if not Q:
            continue
        n += 1
        name = rp["company_name"]
        (LEARN / "07_questions/md" / f"{rid}_問題.md").write_text(
            questions_md(rid, Q, f"{rid} {name}　問題集（{LAYER_JA[rp['layer']]}）"), encoding="utf-8")
        (LEARN / "08_answers/md" / f"{rid}_解答.md").write_text(
            answers_md(rid, Q, A, f"{rid} {name}　解答と解説（{LAYER_JA[rp['layer']]}）"), encoding="utf-8")
        for q in Q:
            matrix[(rid, q.get("type"), q.get("level"), q.get("category"))] += 1
    for lay, pre in (("general", "G"), ("equipment", "E")):
        Q, A = load(f"{pre}-X")
        if Q:
            (LEARN / "07_questions/md" / f"{pre}-X_横断問題.md").write_text(
                questions_md(f"{pre}-X", Q, f"24 社横断問題（{LAYER_JA[lay]}）"), encoding="utf-8")
            (LEARN / "08_answers/md" / f"{pre}-X_横断解答.md").write_text(
                answers_md(f"{pre}-X", Q, A, f"24 社横断問題の解答と解説（{LAYER_JA[lay]}）"), encoding="utf-8")
            for q in Q:
                matrix[(f"{pre}-X", q.get("type"), q.get("level"), q.get("category"))] += 1
    (LEARN / "11_coverage").mkdir(exist_ok=True)
    with (LEARN / "11_coverage/question_matrix.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["report_id", "type", "level", "category", "count"])
        for k, v in sorted(matrix.items(), key=lambda x: tuple(str(y) for y in x[0])):
            w.writerow([*k, v])
    used = Counter(t for (_, t, _, _) in matrix.elements())
    unused = [t for t in TYPES if t not in used]
    print(f"問題集・解答集 {n} 本。形式の使用数 {dict(used)}。未使用の形式 {unused}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
