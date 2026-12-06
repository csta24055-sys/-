"""成果物③「構造・導出・企業間接続資料」の原稿を作る（台帳と教材から機械的に組み立てる。新しい内容は足さない）。

  python3 -B learning/code/connections.py → 10_figures/構造・導出・企業間接続資料.md、10_figures/*.csv

構成：
  1. 読み方。
  2. 層ごとの企業間接続。
     - 転用（shared/transfers.jsonl）：発見元 → 転用先 × 判定。
     - 反例（shared/counterexamples.jsonl）：発見元 → 影響を受けた企業。
  3. 仮説の系譜。evidence/hypotheses.jsonl の supersedes の連鎖ごとに、次を並べる。
     - 版
     - 状態
     - 改訂理由（台帳の change_reason）
     - 検証の判定
     - 反例
  4. 構造モデル集。各章の教材の「13. 構造モデル」と「14. 成立条件と限界」を、章ごとにそのまま収録する。
     導出と成立条件を企業横断で見比べるためのもの。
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
ROOT = LEARN.parent
sys.path.insert(0, str(HERE))
from validate import textbook_path  # noqa: E402

OUT = LEARN / "10_figures"
REPS = {r["report_id"]: r for r in json.loads((LEARN / "02_learning_design/reports.json").read_text(encoding="utf-8"))}
COMP = {c["id"]: c["name"] for c in json.loads((ROOT / "config/companies.json").read_text(encoding="utf-8"))}


def jl(p: str) -> list[dict]:
    return [json.loads(x) for x in (ROOT / p).read_text(encoding="utf-8").splitlines() if x.strip()]


def name(c: str) -> str:
    return COMP.get(c, c)


def section_text(md: str, n: int) -> str:
    m = re.search(rf"^##\s+{n}\.\s.*?$(.*?)(?=^##\s+\d+\.\s|\Z)", md, re.S | re.M)
    if not m:
        return ""
    body = m.group(1)
    body = re.sub(r"^###\s+", "#### ", body, flags=re.M)
    return body.strip()


def main() -> int:
    OUT.mkdir(exist_ok=True)
    H = {h["id"]: h for h in jl("evidence/hypotheses.jsonl")}
    V = jl("evidence/validations.jsonl")
    X = jl("shared/transfers.jsonl")
    K = jl("shared/counterexamples.jsonl")
    vof = defaultdict(list)
    for v in V:
        vof[v["hypothesis_id"]].append(v)
    kof = defaultdict(list)
    for k in K:
        kof[k["hypothesis_id"]].append(k)
    L = ["# 構造・導出・企業間接続資料", "",
         "この資料は、教材本体（①）を企業横断で読むための補助資料である。新しい分析は含まない。",
         "1〜3 節は正本台帳（evidence/・shared/、固定コミット 3ec7222）から機械的に集計した。",
         "4 節は、各章の教材の 13 節・14 節をそのまま収録した。",
         "", "## 1. 読み方", "",
         "- **転用（X-…）**：ある企業で立てた仮説を、別の企業に当てはめて検証した記録。",
         "  - 判定は次の 6 種である：supported（支持）、partially_supported（一部支持）、refuted（反証）、not_applicable（適用外）、proposed（提案のみ）、testing（検証中）。",
         "  - 転用が支持されても、その仮説が法則になるわけではない。適用範囲が 1 社広がったことを示すだけである。",
         "- **反例（K-…）**：仮説に反する事実。",
         "  - 反例を発見した企業（発見元）と、影響を受けた企業を示す。",
         "  - 反例は発見元に戻して再検証した（status＝revalidated）。",
         "- **仮説の系譜**：旧版 → 新版の改訂の連鎖。",
         "  - 改訂理由は台帳の change_reason のとおりに記す。",
         "  - 旧版は現行の主張ではない（教材では重要度 C、または改訂理由として扱う）。", ""]
    n_sec = 2
    for layer, lay in (("general", "一般層"), ("equipment", "設備層")):
        lh = {hid for hid, h in H.items() if h["layer"] == layer}
        xs = [x for x in X if x["hypothesis_id"] in lh]
        ks = [k for k in K if k["hypothesis_id"] in lh]
        L += [f"## {n_sec}. {lay}の企業間接続", "", f"### {n_sec}.1 転用の行列（発見元 → 転用先、件数と判定）", "",
              f"転用 {len(xs)} 件。判定の内訳：" + "、".join(f"{k} {v}" for k, v in Counter(x["status"] for x in xs).most_common()) + "。", "",
              "| 発見元 | 転用先 | 件数 | 判定の内訳 | 転用 ID |", "|---|---|---|---|---|"]
        pair = defaultdict(list)
        for x in xs:
            pair[(x["origin"], x["destination"])].append(x)
        rows = []
        for (o, d), lst in sorted(pair.items()):
            st = Counter(x["status"] for x in lst)
            L.append(f"| {name(o)} | {name(d)} | {len(lst)} | " + "、".join(f"{k} {v}" for k, v in st.most_common()) + " | "
                     + "、".join(x["id"] for x in lst[:6]) + ("…" if len(lst) > 6 else "") + " |")
            rows.append({"layer": layer, "origin": o, "destination": d, "count": len(lst), **{k: st.get(k, 0) for k in
                         ("supported", "partially_supported", "refuted", "not_applicable", "proposed", "testing")}})
        with (OUT / f"transfers_{layer}.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
        L += ["", f"### {n_sec}.2 反例の流れ（発見元 → 影響を受けた企業）", "", f"反例 {len(ks)} 件。", "",
              "| 反例 ID | 対象仮説 | 発見元 | 影響を受けた企業 | 内容（台帳の記述の冒頭） |", "|---|---|---|---|---|"]
        for k in sorted(ks, key=lambda k: k["id"]):
            L.append(f"| {k['id']} | {k['hypothesis_id']} | {k['found_in'][:40].replace('|', '／')} | "
                     + "、".join(name(c) for c in k.get("affected_companies", [])) + f" | {k['description'][:90].replace('|', '／')}… |")
        L.append("")
        n_sec += 1
    # 系譜
    succ = defaultdict(list)
    for h in H.values():
        if h.get("supersedes"):
            succ[h["supersedes"]].append(h["id"])
    roots = [h for h in H if not H[h].get("supersedes") and h in succ]
    L += [f"## {n_sec}. 仮説の系譜（改訂の連鎖 {len(roots)} 本）", "",
          "連鎖ごとに、旧版から現行版までを並べる。各版について、次を記す。", "",
          "- 台帳の状態",
          "- 検証の判定（supports・mixed・contradicts・inconclusive の件数）",
          "- 反例",
          "- 改訂理由", "",
          "検証の判定が supports であっても、仮説は適用範囲つきの作業仮説である。", ""]

    def walk(hid, depth, seen):
        if hid in seen:
            return []
        seen.add(hid)
        h = H[hid]
        vs = Counter(v["verdict"] for v in vof.get(hid, []))
        line = (f"{'　' * depth}- **{hid}**（v{h.get('version')}・{h['status']}"
                + (f"・後継あり" if succ.get(hid) else "・現行") + "）判定：" + ("、".join(f"{k} {n}" for k, n in sorted(vs.items())) or "なし")
                + (f"。反例：{'、'.join(k['id'] for k in kof.get(hid, []))}" if kof.get(hid) else "")
                + (f"。改訂理由：{h['change_reason'][:160]}" if h.get("change_reason") else ""))
        out = [line]
        for s in succ.get(hid, []):
            out += walk(s, depth + 1, seen)
        return out
    for lay_key, lay in (("general", "一般層"), ("equipment", "設備層")):
        rs = sorted(r for r in roots if H[r]["layer"] == lay_key)
        L += [f"### {n_sec}.{1 if lay_key == 'general' else 2} {lay}（{len(rs)} 本）", ""]
        for r in rs:
            L += walk(r, 0, set()) + [""]
    n_sec += 1
    L += [f"## {n_sec}. 構造モデル集（各章の教材 13 節・14 節の収録）", "",
          "各章の教材から、構造モデルとその成立条件・限界を章ごとに収録した。本文の〔単位 ID〕は原本への逆追跡用である。", ""]
    for rid in sorted(REPS):
        tp = textbook_path(rid)
        if not tp:
            continue
        md = tp.read_text(encoding="utf-8")
        L += [f"### {rid} {REPS[rid]['company_name']}（{'一般層' if rid[0] == 'G' else '設備層'}）", "",
              "**13. 構造モデル**", "", section_text(md, 13), "", "**14. 成立条件と限界**", "", section_text(md, 14), ""]
    (OUT / "構造・導出・企業間接続資料.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"③ を書いた：転用 {len(X)}・反例 {len(K)}・系譜 {len(roots)} 本")
    return 0


if __name__ == "__main__":
    sys.exit(main())
