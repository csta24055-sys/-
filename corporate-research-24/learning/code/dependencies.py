#!/usr/bin/env python3
"""知識の依存関係を定義する（機械生成）。

入力：02_learning_design/reports.json、02_learning_design/terms/<ID>.json（prerequisite_chapters・
prerequisite_knowledge・terms）、教材の ### 見出しの水準タグ。
出力：02_learning_design/知識依存関係.md、11_coverage/learning_data/dependencies.csv

規則
- 学習順序の骨格：研究理解資料（⑤）→ 各層の企業章 → 各層の統合章（G25 / E25）→ 24 社横断問題。
- 章内：初級（1〜6 節）→ 中級（7〜13 節）→ 上級（14〜16 節）→ 17 節（整理）→ 18 節（問題）。
- 章間の前提：terms の prerequisite_chapters。同じ層の章だけを「前提」として扱う。
  層をまたぐ参照は「参考」に分け、必須の前提にしない（両層を混同しないため）。
- 同じ層の前提に循環があれば、循環を報告し「相互参照」として扱う（順序は章番号順）。
"""
import csv, json, os, re, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
LEARN = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import validate  # noqa: E402

D = os.path.join(LEARN, "02_learning_design")
OUT = os.path.join(LEARN, "11_coverage", "learning_data")
LEVEL = re.compile(r"^###\s+(\d+)\.(\d+)\s.*【(初級|中級|上級)】")
CH = re.compile(r"\b([GE]\d{2})\b")


def load():
    reps = {r["report_id"]: r for r in json.load(open(os.path.join(D, "reports.json"), encoding="utf-8"))}
    terms = {}
    for rid in reps:
        p = os.path.join(D, "terms", f"{rid}.json")
        if os.path.exists(p):
            terms[rid] = json.load(open(p, encoding="utf-8"))
    return reps, terms


def levels(rid):
    p = validate.textbook_path(rid)
    c = defaultdict(int)
    if p and os.path.exists(p):
        for ln in open(p, encoding="utf-8"):
            m = LEVEL.match(ln)
            if m:
                c[m.group(3)] += 1
    return dict(c)


def topo(nodes, edges):
    """edges: pre -> post。循環は報告して章番号順に解く。"""
    indeg = {n: 0 for n in nodes}
    succ = defaultdict(set)
    for a, b in edges:
        if b not in succ[a]:
            succ[a].add(b)
            indeg[b] += 1
    order, ready = [], sorted(n for n in nodes if indeg[n] == 0)
    while ready:
        n = ready.pop(0)
        order.append(n)
        for m in sorted(succ[n]):
            indeg[m] -= 1
            if indeg[m] == 0:
                ready.append(m)
                ready.sort()
    cyc = sorted(n for n in nodes if n not in order)
    return order + cyc, cyc


def main():
    reps, terms = load()
    rows = []
    md = ["# 知識の依存関係（機械生成）", "",
          "この文書は `code/dependencies.py` が各章の用語ファイル（前提章・前提知識）と教材の水準タグから生成した。"
          "前提章は各章の作成者が原本の参照関係から記録したもので、ここでは並べ替えと層の区別だけを行う。", "",
          "## 1. 学習順序の骨格", "",
          "1. 研究理解資料（02_learning_design/研究理解資料.md）：研究の目的・二層の区別・証拠と仮説の読み方。",
          "2. 各層の企業章（一般層 G01〜G24／設備層 E01〜E24）：下の 3 節の順序で読む。",
          "3. 各層の統合章（G25／E25）：企業章の 13〜15 節を前提にする。",
          "4. 24 社横断問題（07_questions/G-X.json・E-X.json）：統合章と各社の 13〜17 節を前提にする。", "",
          "## 2. 章内の水準", "",
          "| 水準 | 節 | 前提 |", "|---|---|---|",
          "| 初級 | 1〜6 節（全体像・用語・事実・観測） | 前提知識（各章 2 節と下表） |",
          "| 中級 | 7〜13 節（知見・方法・検証・仮説の変遷・構造モデル） | 同じ章の初級 |",
          "| 上級 | 14〜16 節（成立条件・他社比較・未解決） | 同じ章の中級、比較先の章の 13 節 |",
          "| 整理 | 17 節 | 1〜16 節 |", "| 問題 | 18 節・問題集 | 問題の level と textbook_sections が示す節 |", ""]
    for layer, pre, integ in (("general", "G", "G25"), ("equipment", "E", "E25")):
        ids = sorted(r for r in reps if r.startswith(pre))
        comp = [r for r in ids if r != integ]
        same, ref = [], []
        for rid in ids:
            for x in terms.get(rid, {}).get("prerequisite_chapters", []) or []:
                for c in CH.findall(str(x)):
                    if c == rid or c not in reps:
                        continue
                    kind = "前提" if c[0] == pre else "参考（層をまたぐ）"
                    (same if kind == "前提" else ref).append((c, rid, str(x)))
                    rows.append({"from": c, "to": rid, "kind": kind, "layer": layer, "note": str(x)})
        for c in comp:
            rows.append({"from": c, "to": integ, "kind": "前提（統合章）", "layer": layer, "note": "統合章は企業章の 13〜15 節を前提にする"})
        rows.append({"from": integ, "to": f"{pre}-X", "kind": "前提（横断問題）", "layer": layer, "note": "横断問題は統合章と各社の 13〜17 節を前提にする"})
        order, cyc = topo(comp, [(a, b) for a, b, _ in same if a in comp and b in comp])
        lay = "一般層" if pre == "G" else "設備層"
        md += [f"## {3 if pre=='G' else 4}. {lay}", "",
               f"推奨順序（前提章を先に置いた位相順。前提の無い章は章番号順）：{' → '.join(order)} → {integ} → {pre}-X", ""]
        if cyc:
            md += [f"前提章の記録に循環がある章（相互参照として扱い、章番号順に並べた）：{', '.join(cyc)}", ""]
        md += ["| 章 | 題名 | 水準別の小見出し数 | 前提章（同じ層） | 参考（層をまたぐ） | 前提知識 |", "|---|---|---|---|---|---|"]
        for rid in ids:
            t = terms.get(rid, {})
            lv = levels(rid)
            ps = "、".join(sorted({a for a, b, _ in same if b == rid})) or "—"
            rs = "、".join(sorted({a for a, b, _ in ref if b == rid})) or "—"
            if rid == integ:
                ps = "企業章すべて（13〜15 節）" + ("" if ps == "—" else f"、{ps}")
            pk = "；".join(t.get("prerequisite_knowledge", []) or []) or ("—" if t else "（用語ファイル未作成）")
            lvs = " / ".join(f"{k}{lv.get(k,0)}" for k in ("初級", "中級", "上級"))
            md.append(f"| {rid} | {reps[rid]['title'].replace('|','｜')} | {lvs} | {ps} | {rs} | {pk.replace('|','｜')} |")
        md.append("")
    md += ["## 5. 問題の水準と依存", "",
           "各問題は level（初級・中級・上級）と textbook_sections を持つ。問題の前提は、示された節と、その節の水準より下の同じ章の節である。"
           "模擬試験（07_questions/mock）は基礎確認型（初級）→ 構造理解型（中級）→ 応用型（上級）の順に並ぶ。", ""]
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "dependencies.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["from", "to", "kind", "layer", "note"])
        w.writeheader()
        w.writerows(rows)
    open(os.path.join(D, "知識依存関係.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    print(json.dumps({"edges": len(rows), "same_layer": sum(r["kind"] == "前提" for r in rows),
                      "cross_layer_ref": sum(r["kind"].startswith("参考") for r in rows)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
