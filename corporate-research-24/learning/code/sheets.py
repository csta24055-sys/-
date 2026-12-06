"""成果物②「重要事項・原理シート」と、層ごとの模擬試験の原稿を作る。

要点シートは structlab.exam.materials（R1923）の構成を引き継ぐ。
  - S・A 論点から最重要事項シートを作る。
  - S・A が少ない章には、注意のブロックを出す。

本教材での中身は、すべて検査済みの既存の内容から取る。新しい文は書かない。
  - 各章の教材の「17. 重要事項の整理」。
  - その章が言及する仮説の台帳上の現状。
  - S の暗記カード。

模擬試験は structlab.exam.questions（R1926）の「3 回分の模擬テスト」の構成を引き継ぐ。
  - 3 つの型は、基礎確認型（S・初級・暗記中心）、構造理解型（中級・構造理解）、応用型（上級・成立条件・反例・新条件）とする。
  - 問題の選び方は決定的（問題 ID の SHA-1 順）にする。
  - 配点と時間は仮設定と明記する。

  python3 -B learning/code/sheets.py
    → 09_flashcards/sheets/<層>_要点シート.md
       07_questions/mock/<層>_模擬試験.md
       08_answers/mock/<層>_模擬試験_解答.md
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
LEARN = HERE.parent
sys.path.insert(0, str(HERE))
from connections import section_text  # noqa: E402
from coverage import importance  # noqa: E402
from questions_io import a_block, load, q_block  # noqa: E402
from validate import textbook_path  # noqa: E402

D = LEARN / "02_learning_design"
REPS = {r["report_id"]: r for r in json.loads((D / "reports.json").read_text(encoding="utf-8"))}
INV = {r["hypothesis_id"]: r for r in csv.DictReader((D / "hypotheses_inventory.csv").open(encoding="utf-8"))}
HID = re.compile(r"H-[A-Z][A-Z0-9_]*(?:-[A-Z0-9_]+)*-\d{2,4}")


def sheet(layer: str, lay: str) -> str:
    L = [f"# {lay}　重要事項・原理シート", "",
         "small: 各章の教材の「17. 重要事項の整理」と、その章の仮説の台帳上の現状、S の暗記カードを集めた見直し用の資料。仮説は法則ではない（現状と判定を必ず確かめる）。", ""]
    for rid in sorted(r for r in REPS if REPS[r]["layer"] == layer):
        tp = textbook_path(rid)
        if not tp:
            continue
        md = tp.read_text(encoding="utf-8")
        imp = importance(rid)
        n_s = sum(1 for r in imp.values() if r.get("importance") == "S")
        n_a = sum(1 for r in imp.values() if r.get("importance") == "A")
        L += [f"## {rid} {REPS[rid]['company_name']}", "", f"small: S {n_s}・A {n_a} 単位。教材：{tp.relative_to(LEARN)}", ""]
        if n_s + n_a <= 2:
            L += ["> **注意**", "> この章は S・A の論点が少ない。原本の記述量そのものが少ないためであり、重要でないという意味ではない。", ""]
        L += [section_text(md, 17), ""]
        hy = sorted(set(HID.findall(md)) & set(INV))
        if hy:
            L += ["**この章で扱った仮説の現状（台帳）**", "", "| 仮説 | 現状 |", "|---|---|"]
            L += [f"| {h} | {INV[h]['current_state']}" + (f"（最新の後継 {INV[h]['latest_successors']}）" if INV[h]["latest_successors"] else "") + " |"
                  for h in hy]
            L.append("")
        fp = LEARN / "09_flashcards" / f"{rid}.tsv"
        if fp.is_file():
            cards = [r for r in csv.DictReader(fp.open(encoding="utf-8"), delimiter="\t") if r.get("importance") == "S"]
            if cards:
                L += ["**S の暗記カード**", "", "| 問い | 答え |", "|---|---|"]
                L += [f"| {c['front'].replace('|', '／')} | {c['back'].replace('|', '／')} |" for c in cards]
                L.append("")
    return "\n".join(L) + "\n"


def h(qid: str) -> str:
    return hashlib.sha1(qid.encode()).hexdigest()


def mocks(layer: str, lay: str, pre: str) -> tuple[str, str]:
    pool = []
    for rid in sorted(r for r in REPS if REPS[r]["layer"] == layer):
        Q, A = load(rid)
        imp = importance(rid)
        for q in Q:
            s = any(imp.get(x, {}).get("importance") == "S" for x in q.get("unit_ids", []))
            pool.append((rid, q, A.get(q["id"], {}), s))
    XQ, XA = load(f"{pre}-X")
    cross = [(f"{pre}-X", q, XA.get(q["id"], {}), True) for q in XQ]
    types = {
        "基礎確認型": lambda t: t[3] and t[1]["level"] == "初級" and t[1]["category"] == "暗記",
        "構造理解型": lambda t: t[1]["level"] == "中級" and t[1]["category"] == "構造理解",
        "応用型": lambda t: t[1]["level"] == "上級" or t[1]["type"] in ("成立条件", "反例解釈", "新条件への応用"),
    }
    QL = [f"# {lay}　模擬試験（3 回分）", "",
          "small: 配点と試験時間は仮の設定（1 問 4 点、1 回 60 分の目安）。各回は企業ごとに 1〜2 問を、問題 ID の決まった順で選んだ。横断問題を含む。解答は別冊。", ""]
    AL = [f"# {lay}　模擬試験の解答", ""]
    for name, f in types.items():
        chosen = []
        by_r = {}
        for t in sorted(pool, key=lambda t: h(t[1]["id"] + name)):
            if f(t) and by_r.get(t[0], 0) < (2 if name == "基礎確認型" else 1):
                by_r[t[0]] = by_r.get(t[0], 0) + 1
                chosen.append(t)
        chosen += [t for t in sorted(cross, key=lambda t: h(t[1]["id"] + name)) if f(t)][:5]
        QL += [f"## {name}（{len(chosen)} 問）", ""]
        AL += [f"## {name}", ""]
        for i, (rid, q, a, _) in enumerate(chosen, 1):
            QL += q_block(q, "###")
            AL += a_block(q, a)
    return "\n".join(QL) + "\n", "\n".join(AL) + "\n"


def main() -> int:
    for d in ("09_flashcards/sheets", "07_questions/mock", "08_answers/mock"):
        (LEARN / d).mkdir(parents=True, exist_ok=True)
    for layer, lay, pre in (("general", "一般層", "G"), ("equipment", "設備層", "E")):
        (LEARN / "09_flashcards/sheets" / f"{lay}_要点シート.md").write_text(sheet(layer, lay), encoding="utf-8")
        q, a = mocks(layer, lay, pre)
        (LEARN / "07_questions/mock" / f"{lay}_模擬試験.md").write_text(q, encoding="utf-8")
        (LEARN / "08_answers/mock" / f"{lay}_模擬試験_解答.md").write_text(a, encoding="utf-8")
    print("要点シート・模擬試験を書いた")
    return 0


if __name__ == "__main__":
    sys.exit(main())
