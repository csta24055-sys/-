"""教材・重要度表・用語・問題・解答・暗記カードの機械検査（報告書ごと）。

  python3 -B learning/code/validate.py G15 [E20 ...]   → 標準出力に JSON（問題があれば終了コード 1）
  python3 -B learning/code/validate.py --all           → 11_coverage/validate_report.json

検査項目:
  T1 教材の 18 節が規定の見出し・順序で揃っている  T2 ### 小見出しに水準【初級/中級/上級】がある
  T3 〔単位ID〕が実在し、その報告書の単位である  T4 数値の照合：〔〕を付けた文の数値が、引いた単位の本文に現れる
  T5 18 節に <!-- QUESTIONS --> の差し込み位置がある
  I1 重要度表が自動ブロック以外の全単位をちょうど 1 回ずつ含む（research_learning/learning.py validate の移植）
  I2 等級は S/A/B/C、理由が空でない、水準が正しい、節の番号が教材に実在する  I3 S/A なのに教材で扱わない単位
  Q1 問題と解答の ID が一対一  Q2 形式・区分・水準の語彙  Q3 問題の節が教材に実在  Q4 問題本文に答えの混入が無い（解答の文字列そのまま）
  Q5 計算問題の検算（verify.py の考え方：式を有理数で計算し期待値と比べる）  F1 暗記カードの列と単位 ID
"""
from __future__ import annotations

import ast
import csv
import json
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
LEARN = HERE.parent
D = LEARN / "02_learning_design"
SECTIONS = ["この章で理解すること", "前提知識", "基本用語", "企業の基礎構造", "重要な観測事実", "各事実の相互関係",
            "研究で得られた知見", "仮説が生まれた理由", "仮説の内容", "検証方法", "検証結果", "反例と仮説の改訂",
            "構造モデル", "成立条件と限界", "他企業との比較", "応用的な理解", "重要事項の整理", "確認問題"]
TYPES = ["一問一答", "用語説明", "穴埋め", "選択", "正誤", "理由説明", "比較", "記述", "因果", "成立条件", "反例解釈",
         "資料・グラフ読み取り", "数理モデル計算", "新条件への応用"]
LEVELS = ["初級", "中級", "上級"]
CITE = re.compile(r"〔([^〔〕]*?[GE]\d{2}-\d{4}[^〔〕]*?)〕")
UID = re.compile(r"[GE]\d{2}-\d{4}")
NUM = re.compile(r"(?<![A-Za-z\-\d.,])\d[\d,，]*(?:\.\d+)?")
SECREF = re.compile(r"(?<![\d.])\d{1,2}\.\d{1,2}(?=\s*(?:節|で扱|を参照|参照|の表|の図))")

_UNITS: dict | None = None


def units() -> dict:
    global _UNITS
    if _UNITS is None:
        _UNITS = {}
        for ln in (D / "units.jsonl").read_text(encoding="utf-8").splitlines():
            u = json.loads(ln)
            _UNITS[u["unit_id"]] = u
    return _UNITS


def textbook_path(rid: str) -> Path | None:
    sub = {"G": "03_general", "E": "04_equipment"}[rid[0]]
    if rid.endswith("25"):
        sub = {"G": "05_integrated_general", "E": "06_integrated_equipment"}[rid[0]]
    hits = sorted((LEARN / sub).glob(f"{rid}_*.md"))
    return hits[0] if hits else None


def norm_num(s: str) -> str:
    s = s.replace(",", "").replace("，", "")
    return s.rstrip("0").rstrip(".") if "." in s else s


def nums_of(text: str) -> set[str]:
    t = re.sub(r"[SRCMHVXK]-[A-Z][A-Z0-9_\-]*-\d{2,4}|[GE]\d{2}-\d{4}|[GE]-X-Q\d+|Q\d+|\b[GE]\d{2}\b", " ", text)
    t = t.translate(str.maketrans("０１２３４５６７８９．，", "0123456789.,"))
    t = SECREF.sub(" ", t)  # 教材内の節番号の参照（「14.4 で扱う」）は数値の照合から除く
    return {norm_num(m.group(0)) for m in NUM.finditer(t)}


def sections_of(md: str) -> tuple[list[tuple[int, str]], dict[str, str], list[str]]:
    h2, h3, levels_missing = [], {}, []
    cur = None
    for ln in md.splitlines():
        m = re.match(r"^##\s+(\d+)\.\s*(.+?)\s*$", ln)
        if m:
            h2.append((int(m.group(1)), m.group(2)))
            cur = m.group(1)
            h3[cur] = m.group(2)
            continue
        m3 = re.match(r"^###\s+(\d+\.\d+)\s+(.+)$", ln)
        if m3:
            h3[m3.group(1)] = m3.group(2)
            if not re.search(r"【(初級|中級|上級)】", m3.group(2)):
                levels_missing.append(m3.group(1))
    return h2, h3, levels_missing


def sentences(md: str) -> list[str]:
    out = []
    for para in re.split(r"\n\s*\n", md):
        for s in re.split(r"(?<=[。！？])|\n(?=[-|>])", para):
            if CITE.search(s):
                out.append(s.strip())
    return out


def check_textbook(rid: str) -> tuple[list[str], dict]:
    p = textbook_path(rid)
    if not p:
        return [f"T0 教材ファイルが無い（{rid}_*.md）"], {}
    md = p.read_text(encoding="utf-8")
    probs = []
    h2, h3, lvmiss = sections_of(md)
    names = [n for _, n in h2]
    if [n for n, _ in h2] != list(range(1, 19)) or names != SECTIONS:
        probs.append(f"T1 18 節が規定どおりでない: {[f'{a}.{b}' for a, b in h2][:20]}")
    if lvmiss:
        probs.append(f"T2 水準の無い小見出し {len(lvmiss)}: {lvmiss[:8]}")
    U = units()
    cited = set()
    bad_ids, num_miss = [], []
    for s in sentences(md):
        ids = [x for c in CITE.findall(s) for x in UID.findall(c)]
        for x in ids:
            if x not in U:
                bad_ids.append(x)
            elif not (x.startswith(rid) or rid.endswith("25")):
                bad_ids.append(x + "(他報告書)")
        ok_ids = [x for x in ids if x in U]
        cited.update(ok_ids)
        src = " ".join(U[x]["content"] for x in ok_ids)
        have = nums_of(src)
        body = CITE.sub(" ", s)
        miss = [n for n in nums_of(body) if n not in have and len(n.replace(".", "")) >= 2 and n not in
                {str(k) for k in range(1, 19)} and not re.fullmatch(r"\d\.\d{1,2}", n)]
        if miss and ok_ids:
            num_miss.append({"sentence": s[:160], "numbers": miss, "units": ok_ids})
    if bad_ids:
        probs.append(f"T3 実在しない・他報告書の単位 ID {len(bad_ids)}: {bad_ids[:8]}")
    if num_miss:
        probs.append(f"T4 引いた単位に無い数値を含む文 {len(num_miss)}")
    if "<!-- QUESTIONS -->" not in md:
        probs.append("T5 18 節の差し込み位置 <!-- QUESTIONS --> が無い")
    return probs, {"file": str(p.relative_to(LEARN)), "chars": len(md), "cited_units": sorted(cited),
                   "h3": h3, "num_mismatch": num_miss}


def check_importance(rid: str, h3: dict, cited: set) -> tuple[list[str], list[dict]]:
    p = D / "importance" / f"{rid}.tsv"
    if not p.is_file():
        return ["I0 重要度表が無い"], []
    rows = list(csv.DictReader(p.open(encoding="utf-8"), delimiter="\t"))
    U = units()
    need = {k for k, u in U.items() if u["report_id"] == rid and not u["block_type"].startswith("auto_")}
    got = [r.get("unit_id", "").strip() for r in rows]
    probs = []
    dup = sorted({x for x in got if got.count(x) > 1})
    miss, extra = sorted(need - set(got)), sorted(set(got) - need)
    if dup or miss or extra:
        probs.append(f"I1 全単位を 1 回ずつ含まない（重複 {len(dup)}・欠落 {len(miss)}・余分 {len(extra)}）: {(dup + miss + extra)[:8]}")
    secs = set(h3)
    badv, badsec, sa_unused = [], [], []
    for r in rows:
        if r.get("importance") not in ("S", "A", "B", "C") or not (r.get("reason") or "").strip() or r.get("level") not in LEVELS:
            badv.append(r.get("unit_id"))
        ss = [x.strip() for x in re.split(r"[;；,、]", r.get("sections") or "") if x.strip() and x.strip() != "-"]
        for x in ss:
            if x not in secs:
                badsec.append(f"{r.get('unit_id')}:{x}")
        if r.get("importance") in ("S", "A") and not ss:
            sa_unused.append(r.get("unit_id"))
    if badv:
        probs.append(f"I2 等級・理由・水準が不正 {len(badv)}: {badv[:8]}")
    if badsec:
        probs.append(f"I2 教材に無い節番号 {len(badsec)}: {badsec[:8]}")
    if sa_unused:
        probs.append(f"I3 S/A なのに教材で扱わない {len(sa_unused)}: {sa_unused[:8]}")
    return probs, rows


def safe_eval(expr: str) -> Fr:
    def ev(n):
        if isinstance(n, ast.Expression):
            return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return Fr(str(n.value))
        if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
            a, b = ev(n.left), ev(n.right)
            return {ast.Add: a + b, ast.Sub: a - b, ast.Mult: a * b, ast.Div: a / b}[type(n.op)]
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)):
            return -ev(n.operand) if isinstance(n.op, ast.USub) else ev(n.operand)
        raise ValueError("四則演算以外を含む")
    return ev(ast.parse(expr.replace("×", "*").replace("÷", "/"), mode="eval"))


def check_questions(rid: str, h3: dict) -> tuple[list[str], dict]:
    qp, ap = LEARN / "07_questions" / f"{rid}.json", LEARN / "08_answers" / f"{rid}.json"
    if not qp.is_file() or not ap.is_file():
        return ["Q0 問題か解答のファイルが無い"], {}
    Q, A = json.loads(qp.read_text(encoding="utf-8")), json.loads(ap.read_text(encoding="utf-8"))
    probs = []
    qi, ai = {q["id"]: q for q in Q}, {a["id"]: a for a in A}
    if set(qi) != set(ai) or len(qi) != len(Q) or len(ai) != len(A):
        probs.append(f"Q1 問題と解答の ID が一対一でない（問題のみ {sorted(set(qi) - set(ai))[:5]}、解答のみ {sorted(set(ai) - set(qi))[:5]}）")
    U = units()
    bad_vocab, bad_sec, leak, bad_unit, calc = [], [], [], [], []
    for q in Q:
        if q.get("type") not in TYPES or q.get("category") not in ("暗記", "構造理解") or q.get("level") not in LEVELS:
            bad_vocab.append(q["id"])
        for s in q.get("textbook_sections", []) + ai.get(q["id"], {}).get("textbook_sections", []):
            s2 = re.sub(r"^[GE]\d{2}[:§]", "", str(s))
            if rid.endswith("25") or ":" not in str(s):
                if s2 not in h3 and not re.match(r"^[GE]\d{2}[:§]", str(s)):
                    bad_sec.append(f"{q['id']}:{s}")
        for x in q.get("unit_ids", []):
            if x not in U:
                bad_unit.append(f"{q['id']}:{x}")
        a = ai.get(q["id"])
        if a and len(a.get("answer", "")) >= 12 and a["answer"] in q.get("prompt", ""):
            leak.append(q["id"])
        if a and a.get("check"):
            c = a["check"]
            try:
                v = safe_eval(c["expr"])
                exp = Fr(str(c["expected"]).replace(",", ""))
                tol = Fr(str(c.get("tolerance", 0) or 0))
                ok = abs(v - exp) <= tol
                calc.append({"id": q["id"], "expr": c["expr"], "value": float(v), "expected": float(exp), "ok": ok})
            except Exception as e:  # noqa: BLE001
                calc.append({"id": q["id"], "expr": c.get("expr"), "ok": False, "error": str(e)})
    if bad_vocab:
        probs.append(f"Q2 形式・区分・水準の語彙が不正 {len(bad_vocab)}: {bad_vocab[:6]}")
    if bad_sec:
        probs.append(f"Q3 教材に無い節 {len(bad_sec)}: {bad_sec[:6]}")
    if bad_unit:
        probs.append(f"Q3 実在しない単位 ID {len(bad_unit)}: {bad_unit[:6]}")
    if leak:
        probs.append(f"Q4 問題文に解答が含まれる {leak[:6]}")
    badc = [c for c in calc if not c["ok"]]
    if badc:
        probs.append(f"Q5 検算の不一致 {len(badc)}: {badc[:3]}")
    fp = LEARN / "09_flashcards" / f"{rid}.tsv"
    if fp.is_file():
        rows = list(csv.DictReader(fp.open(encoding="utf-8"), delimiter="\t"))
        badf = [r.get("card_id") for r in rows if not r.get("front") or not r.get("back")
                or any(x not in U for x in UID.findall(r.get("unit_ids") or ""))]
        if badf:
            probs.append(f"F1 暗記カードの不備 {len(badf)}: {badf[:6]}")
    else:
        probs.append("F0 暗記カードが無い")
    types = sorted({q.get("type") for q in Q})
    return probs, {"questions": len(Q), "types": types, "calc_checks": calc,
                   "categories": {c: sum(1 for q in Q if q.get("category") == c) for c in ("暗記", "構造理解")}}


def h3_of(rid: str) -> dict:
    p = textbook_path(rid)
    return sections_of(p.read_text(encoding="utf-8"))[1] if p else {}


def check_cross(xid: str) -> dict:
    """24 社横断問題（G-X・E-X）：節は「G03:13.1」の形で、その章の教材に実在すること。単位は同じ層の報告書のもの。"""
    qp, ap = LEARN / "07_questions" / f"{xid}.json", LEARN / "08_answers" / f"{xid}.json"
    if not qp.is_file() or not ap.is_file():
        return {"report_id": xid, "ok": False, "problems": ["Q0 問題か解答のファイルが無い"]}
    Q, A = json.loads(qp.read_text(encoding="utf-8")), json.loads(ap.read_text(encoding="utf-8"))
    probs, cache, bad_sec, bad_unit, bad_vocab = [], {}, [], [], []
    if {q["id"] for q in Q} != {a["id"] for a in A}:
        probs.append("Q1 問題と解答の ID が一対一でない")
    U = units()
    ai = {a["id"]: a for a in A}
    for q in Q:
        if q.get("type") not in TYPES or q.get("category") not in ("暗記", "構造理解") or q.get("level") not in LEVELS:
            bad_vocab.append(q["id"])
        for s in q.get("textbook_sections", []) + ai.get(q["id"], {}).get("textbook_sections", []):
            m = re.match(r"^([GE]\d{2})[:§](\d+(?:\.\d+)?)$", str(s))
            if not m or m.group(1)[0] != xid[0]:
                bad_sec.append(f"{q['id']}:{s}")
                continue
            h3 = cache.setdefault(m.group(1), h3_of(m.group(1)))
            if m.group(2) not in h3:
                bad_sec.append(f"{q['id']}:{s}")
        for x in q.get("unit_ids", []):
            if x not in U or x[0] != xid[0]:
                bad_unit.append(f"{q['id']}:{x}")
    if bad_vocab:
        probs.append(f"Q2 形式・区分・水準の語彙が不正 {bad_vocab[:6]}")
    if bad_sec:
        probs.append(f"Q3 教材に無い節（G03:13.1 の形で同じ層の章）{len(bad_sec)}: {bad_sec[:6]}")
    if bad_unit:
        probs.append(f"Q3 実在しない・他層の単位 ID {bad_unit[:6]}")
    return {"report_id": xid, "ok": not probs, "problems": probs, "questions": len(Q)}


def check(rid: str, stage: str = "all") -> dict:
    if rid.endswith("-X"):
        return check_cross(rid)
    probs, info = check_textbook(rid)
    h3 = info.get("h3", {})
    if stage in ("all", "writer"):
        p2, rows = check_importance(rid, h3, set(info.get("cited_units", [])))
        probs += p2
        info["importance_counts"] = {k: sum(1 for r in rows if r.get("importance") == k) for k in "SABC"}
        tp = D / "terms" / f"{rid}.json"
        if not tp.is_file():
            probs.append("D0 用語・依存ファイルが無い")
    if stage in ("all", "qa"):
        p3, qinfo = check_questions(rid, h3)
        probs += p3
        info["q"] = qinfo
    info.pop("h3", None)
    return {"report_id": rid, "ok": not probs, "problems": probs, **info}


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    stage = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--stage=")), "all")
    if "--all" in sys.argv:
        args = [r["report_id"] for r in json.loads((D / "reports.json").read_text(encoding="utf-8"))]
    res = [check(r, stage) for r in args]
    out = json.dumps(res if len(res) > 1 else res[0], ensure_ascii=False, indent=1)
    if "--all" in sys.argv:
        (LEARN / "11_coverage").mkdir(exist_ok=True)
        (LEARN / "11_coverage" / "validate_report.json").write_text(out + "\n", encoding="utf-8")
        print(json.dumps([{k: r[k] for k in ("report_id", "ok", "problems")} for r in res], ensure_ascii=False, indent=0)[:6000])
    else:
        for r in res:
            r["num_mismatch"] = r.get("num_mismatch", [])[:15]
            r["cited_units"] = len(r.get("cited_units", []))
        print(json.dumps(res, ensure_ascii=False, indent=1)[:12000])
    return 0 if all(r["ok"] for r in res) else 1


if __name__ == "__main__":
    sys.exit(main())
