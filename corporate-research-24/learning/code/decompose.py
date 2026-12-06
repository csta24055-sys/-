"""50 本の報告書の完全分解（02_learning_design）。

各報告書の全章・全節・全段落・全表（行ごと）・全箇条・全コード/式ブロック・自動生成ブロックを、ID 付きの論点単位
（unit）に機械的に分ける。各単位には位置・本文・種類・引用 ID（主張・指標・資料・仮説・検証・反例・転用）を付け、
証拠の強さと仮説の現在の状態を正本台帳（evidence/・shared/）から決める。重要度（S/A/B/C）は機械では決めず、
後段（教材執筆者）が理由つきで付ける（learning.py の方針：重要度と証拠の強さは別の列）。

  python3 -B learning/code/decompose.py
    → 02_learning_design/units.jsonl        単位ごとの全情報（本文を含む）
       02_learning_design/units_index.csv    本文を除いた一覧
       02_learning_design/report_structure.csv  報告書ごとの章・節と単位数
       02_learning_design/hypotheses_inventory.csv / .json  全 473 仮説の扱い・現状・教材への反映（反映は後で埋める）

再利用:
  - research_learning/learning.py（R0213）の evidence_strength：段落が引く主張の証拠水準を集め、独立性は別に判定する。
    本研究の台帳には evidence_level が無く、主張ごとに証拠の重み（信頼性・直接性・独立性）があるため、水準の定義を
    その重みで置き換えた（下の claim_grade）。
  - tools/common.py の TEXT_ID_RE（研究の検査と同じ ID の正規表現）を使い、教材の ID 解決を研究の検査と一致させる。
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
sys.path.insert(0, str(ROOT / "tools"))
from common import TEXT_ID_RE  # noqa: E402  研究の検査と同じ正規表現

OUT = LEARN / "02_learning_design"
PREFIX = {"S": "sources", "R": "reviews", "C": "claims", "M": "metrics", "H": "hypotheses", "V": "validations",
          "X": "transfers", "K": "counterexamples"}
CONT = re.compile(r"^([・、]|〜|～|–)(\d{2,4})(?![0-9])")  # 「-」「,」は日付・金額と紛れるので展開しない


def jl(p: str) -> dict:
    out = {}
    for ln in (ROOT / p).read_text(encoding="utf-8").splitlines():
        if ln.strip():
            r = json.loads(ln)
            out[r["id"]] = r
    return out


LED = {"claims": jl("evidence/claims.jsonl"), "hypotheses": jl("evidence/hypotheses.jsonl"),
       "validations": jl("evidence/validations.jsonl"), "sources": jl("evidence/sources.jsonl"),
       "metrics": jl("evidence/metrics.jsonl"), "reviews": jl("evidence/reviews.jsonl"),
       "counterexamples": jl("shared/counterexamples.jsonl"), "transfers": jl("shared/transfers.jsonl")}
ALLIDS = {i for d in LED.values() for i in d}

# 仮説の後継（supersedes の逆向き）
SUCC: dict[str, list[str]] = defaultdict(list)
for h in LED["hypotheses"].values():
    if h.get("supersedes"):
        SUCC[h["supersedes"]].append(h["id"])
VAL_OF: dict[str, list[str]] = defaultdict(list)
for v in LED["validations"].values():
    VAL_OF[v["hypothesis_id"]].append(v["id"])
K_OF: dict[str, list[str]] = defaultdict(list)
for k in LED["counterexamples"].values():
    K_OF[k["hypothesis_id"]].append(k["id"])
X_OF: dict[str, list[str]] = defaultdict(list)
for x in LED["transfers"].values():
    X_OF[x["hypothesis_id"]].append(x["id"])


def latest(hid: str, seen=None) -> list[str]:
    """後継の連鎖を末端までたどる（分岐があれば全末端）。"""
    seen = seen or set()
    if hid in seen:
        return [hid]
    seen.add(hid)
    nxt = SUCC.get(hid, [])
    if not nxt:
        return [hid]
    out = []
    for n in nxt:
        out += latest(n, seen)
    return sorted(set(out))


def expand_ids(text: str) -> tuple[list[str], list[str]]:
    """本文中の ID を集める。「M-X-G-001・006」「M-X-G-036〜038」の省略形も展開する。"""
    found = []
    for m in TEXT_ID_RE.finditer(text):
        base = m.group(1)
        found.append(base)
        head, num = base.rsplit("-", 1)
        rest = text[m.end():]
        prev = int(num)
        while True:
            c = CONT.match(rest)
            if not c or len(c.group(2)) != len(num):
                break
            n = int(c.group(2))
            if c.group(1) in "〜～–":
                if 0 < n - prev <= 200:
                    found += [f"{head}-{k:0{len(num)}d}" for k in range(prev + 1, n + 1)]
            else:
                found.append(f"{head}-{c.group(2)}")
            prev = n
            rest = rest[c.end():]
    # 省略形から展開した ID は台帳に無ければ捨てる（「S-X-019、404」の 404 は HTTP の状態番号、のような誤展開を防ぐ）
    full = {m.group(1) for m in TEXT_ID_RE.finditer(text)}
    found = [i for i in found if i in full or i in ALLIDS]
    seen, ok, bad = set(), [], []
    for i in found:
        if i in seen:
            continue
        seen.add(i)
        (ok if i in ALLIDS else bad).append(i)
    return ok, bad


def claim_grade(c: dict) -> tuple[str, bool]:
    """主張の証拠の等級（A 強・B 中・C 弱）と、第三者（独立性 2 以上）の支持の有無。"""
    sup = [e for e in c["evidence"] if e.get("relation") == "support" and e.get("weights")]
    indep = any(e["weights"].get("independence", 0) >= 2 for e in sup)
    if c["kind"] != "fact":
        return "C", indep
    if any(e["weights"].get("reliability", 0) >= 3 and e["weights"].get("directness", 0) >= 3 for e in sup):
        return "A", indep
    return "B", indep


GRADE_LABEL = {"A": "強（一次資料で直接確認された事実）", "B": "中（事実だが資料の信頼性か直接性が中位・算出を含む）",
               "C": "弱（推論・推定・解釈）"}


def h_state(hid: str) -> str:
    h = LED["hypotheses"][hid]
    succ = SUCC.get(hid)
    vs = Counter(LED["validations"][v]["verdict"] for v in VAL_OF.get(hid, []))
    vtxt = "・".join(f"{k} {n}" for k, n in sorted(vs.items())) or "検証記録なし"
    if h["status"] == "rejected":
        return f"棄却（{vtxt}）"
    if succ:
        return f"旧版（後継: {'・'.join(succ)}；{vtxt}）"
    if h["status"] == "untestable":
        return f"検証不能（{vtxt}）"
    if h["status"] == "registered":
        return f"登録済み・現行（{vtxt}）"
    return f"候補・現行（{vtxt}）"


def evidence_of(ids: list[str]) -> dict:
    cl = [LED["claims"][i] for i in ids if i.startswith("C-") and i in LED["claims"]]
    grades = [claim_grade(c) for c in cl]
    cnt = Counter(g for g, _ in grades)
    hy = [i for i in ids if i.startswith("H-") and i in LED["hypotheses"]]
    va = [i for i in ids if i.startswith("V-") and i in LED["validations"]]
    ks = [i for i in ids if i.startswith("K-") and i in LED["counterexamples"]]
    ms = [i for i in ids if i.startswith("M-") and i in LED["metrics"]]
    if cl:
        worst = max(cnt)  # A < B < C の順で最も弱いもの
        strength = GRADE_LABEL[worst]
        detail = "主張 " + "・".join(f"{g}{cnt[g]}" for g in sorted(cnt))
    elif ms:
        strength, detail = GRADE_LABEL["A"].replace("事実", "数値（指標台帳）"), f"指標 {len(ms)}"
    elif va or hy:
        strength, detail = "仮説・検証（主張の引用なし）", ""
    else:
        strength, detail = "引用IDなし（報告書の整理・方法・考察）", ""
    warn = []
    if cl and not any(i for _, i in grades):
        warn.append("第三者資料による支持なし（企業自身の開示のみ）")
    verdicts = Counter(LED["validations"][v]["verdict"] for v in va)
    if verdicts.get("contradicts"):
        warn.append("反証の検証結果を含む")
    for h in hy:
        st = h_state(h)
        if st.startswith(("棄却", "旧版", "検証不能")):
            warn.append(f"{h} は{st.split('（')[0]}")
    if (hy or va) and not cl:
        warn.append("仮説・検証の記述（法則として扱わない）")
    return {"evidence_strength": strength, "evidence_detail": detail, "evidence_warning": "；".join(warn),
            "claim_grades": dict(cnt), "verdicts": dict(verdicts),
            "hypothesis_states": {h: h_state(h) for h in hy}}


KIND_H3 = [("観測事実", "事実"), ("反例", "反例"), ("検証", "検証"), ("仮説", "仮説"), ("転用", "転用"),
           ("類推が破綻", "限界・条件"), ("適用限界", "限界・条件"), ("限界", "限界・条件"), ("等価構造", "構造モデル"),
           ("共通モデル", "構造モデル"), ("モデル", "構造モデル"), ("考察", "考察"), ("知見", "考察"), ("方法", "方法"),
           ("独立監査", "出典・監査"), ("出典", "出典・監査"), ("証拠", "出典・監査"), ("記録訂正", "出典・監査")]
KIND_H2 = [("仮説", "仮説"), ("構造モデル", "構造モデル"), ("統合モデル", "構造モデル"), ("将来像", "条件付き将来像"),
           ("結論", "結論"), ("出典", "出典・監査"), ("知見と考察", "考察"), ("研究方法", "方法"), ("研究範囲と方法", "方法")]
KIND4 = {"事実": "事実", "考察": "考察", "結論": "考察", "構造モデル": "考察", "条件付き将来像": "考察", "限界・条件": "考察",
         "転用": "検証", "仮説": "仮説", "検証": "検証", "反例": "検証", "方法": "方法", "出典・監査": "出典", "本文": "事実"}
COND_RX = re.compile(r"ただし|限る|限り|場合に|条件|前提|範囲|除く|区別|適用|留保|注意|未確認|不明|欠測|推定|仮定")
CEX_RX = re.compile(r"反例|反証|contradicts|当てはまらない|例外|棄却|不成立")


def kind_of(h2: str, h3: str, ids: list[str], text: str) -> str:
    for kw, k in KIND_H3:
        if kw in h3:
            base = k
            break
    else:
        for kw, k in KIND_H2:
            if kw in h2:
                base = k
                break
        else:
            base = "本文"
    if base in ("仮説", "本文") and any(i.startswith("V-") for i in ids) and re.search(
            r"supports|mixed|contradicts|inconclusive|支持|反証|判定", text):
        base = "検証" if base == "仮説" else base
    if base == "本文":
        base = "事実" if any(i.startswith(("C-", "M-")) for i in ids) else "考察"
    return base


def split_report(text: str) -> list[dict]:
    lines = text.split("\n")
    units, h = [], {"h1": "", "h2": "", "h3": "", "h4": ""}
    i, block_flag = 0, ""
    tables = 0

    def add(kind, s, e, content, **kw):
        units.append({"block_type": kind, "line_start": s + 1, "line_end": e + 1, "content": content.strip(),
                      "h1": h["h1"], "h2": h["h2"], "h3": h["h3"], "h4": h["h4"], "auto_block": block_flag, **kw})

    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if s.startswith("<!-- AUTO-SOURCES-START") or s.startswith("<!-- AUDIT-STATUS-START"):
            name = "AUTO-SOURCES" if "AUTO-SOURCES" in s else "AUDIT-STATUS"
            j = i + 1
            while j < len(lines) and f"<!-- {name}-END" not in lines[j]:
                j += 1
            body = "\n".join(lines[i + 1:j])
            add("auto_" + name.lower().replace("-", "_"), i, min(j, len(lines) - 1), body)
            i = j + 1
            continue
        if s.startswith("<!-- SUCCESSOR-CHECK-START"):
            block_flag = "SUCCESSOR-CHECK"
            i += 1
            continue
        if s.startswith("<!-- SUCCESSOR-CHECK-END"):
            block_flag = ""
            i += 1
            continue
        if s.startswith("<!--") or not s:
            i += 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", s)
        if m:
            lv = len(m.group(1))
            h[f"h{lv}"] = m.group(2).strip()
            for k in range(lv + 1, 5):
                h[f"h{k}"] = ""
            i += 1
            continue
        if s.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith("```"):
                j += 1
            add("pre", i, min(j, len(lines) - 1), "\n".join(lines[i + 1:j]))
            i = j + 1
            continue
        if s.startswith("$$"):
            j = i
            if not (s.endswith("$$") and len(s) > 4):
                j = i + 1
                while j < len(lines) and not lines[j].strip().endswith("$$"):
                    j += 1
            add("math", i, j, "\n".join(lines[i:j + 1]))
            i = j + 1
            continue
        if s.startswith("|"):
            tables += 1
            j = i
            rows = []
            while j < len(lines) and lines[j].strip().startswith("|"):
                cells = [c.strip() for c in lines[j].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                    rows.append((j, cells))
                j += 1
            header = rows[0][1] if rows else []
            for k, (ln_no, cells) in enumerate(rows[1:], 1):
                pairs = " / ".join(f"{hh}: {cc}" for hh, cc in zip(header, cells))
                add("table_row", ln_no, ln_no, pairs, table_no=tables, row_no=k, table_header=" | ".join(header))
            if len(rows) == 1:
                add("table_row", rows[0][0], rows[0][0], " | ".join(header), table_no=tables, row_no=0,
                    table_header=" | ".join(header))
            i = j
            continue
        if re.match(r"^([-*]|\d+[.)])\s+", ln):
            j = i + 1
            while j < len(lines) and lines[j].strip() and (lines[j].startswith((" ", "\t"))) and not lines[j].strip().startswith("|"):
                j += 1
            add("list_item", i, j - 1, "\n".join(lines[i:j]))
            i = j
            continue
        j = i + 1
        while j < len(lines) and lines[j].strip() and not re.match(r"^(#{1,4}\s|[-*]\s|\d+[.)]\s|\||```|\$\$|<!--)", lines[j].strip()):
            j += 1
        add("paragraph", i, j - 1, "\n".join(lines[i:j]))
        i = j
    return units


def reports() -> list[dict]:
    comp = {c["id"]: c["name"] for c in json.loads((ROOT / "config/companies.json").read_text(encoding="utf-8"))}
    out = []
    with (ROOT / "registry/reports.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            nn = Path(r["path"]).name[:2]
            rid = ("G" if r["layer"] == "general" else "E") + nn
            out.append({"report_id": rid, "path": r["path"], "layer": r["layer"], "company_id": r["company_id"],
                        "company_name": comp.get(r["company_id"], "24社統合" if r["company_id"] == "ALL" else r["company_id"]),
                        "title": (ROOT / r["path"]).read_text(encoding="utf-8").split("\n", 1)[0].lstrip("# ").strip()})
    return sorted(out, key=lambda x: x["report_id"])


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    reps = reports()
    assert len(reps) == 50
    all_units, struct, mentions = [], [], defaultdict(list)
    unresolved = Counter()
    for rp in reps:
        text = (ROOT / rp["path"]).read_text(encoding="utf-8")
        us = split_report(text)
        sec_count = Counter((u["h2"], u["h3"]) for u in us)
        for (h2, h3), n in sec_count.items():
            struct.append({"report_id": rp["report_id"], "h2": h2, "h3": h3, "units": n})
        for k, u in enumerate(us, 1):
            uid = f"{rp['report_id']}-{k:04d}"
            ids, bad = expand_ids(u["content"])
            for b in bad:
                unresolved[b] += 1
            kind = kind_of(u["h2"], u["h3"], ids, u["content"])
            if u["block_type"].startswith("auto_"):
                kind = "出典・監査"
            by = defaultdict(list)
            for x in ids:
                by[PREFIX[x[0]]].append(x)
                if x.startswith("H-"):
                    mentions[x].append(uid)
            hyp_ids = by.get("hypotheses", [])
            ev = evidence_of(ids)
            row = {"unit_id": uid, "report_id": rp["report_id"], "report_path": rp["path"], "layer": rp["layer"],
                   "company_id": rp["company_id"], "company_name": rp["company_name"], **u,
                   "kind": kind, "kind4": KIND4[kind], "ids": dict(by), "unresolved_ids": bad,
                   "successor_ids": {hh: latest(hh) for hh in hyp_ids if latest(hh) != [hh]},
                   "has_condition": bool(COND_RX.search(u["content"])),
                   "has_counterexample": bool(CEX_RX.search(u["content"])) or bool(by.get("counterexamples")),
                   "has_number": bool(re.search(r"\d", re.sub(TEXT_ID_RE, "", u["content"]))),
                   "chars": len(u["content"]), **ev}
            all_units.append(row)
    with (OUT / "units.jsonl").open("w", encoding="utf-8") as f:
        for u in all_units:
            f.write(json.dumps(u, ensure_ascii=False) + "\n")
    idx_cols = ["unit_id", "report_id", "layer", "company_id", "h2", "h3", "h4", "line_start", "line_end", "block_type",
                "auto_block", "kind", "kind4", "evidence_strength", "evidence_detail", "evidence_warning",
                "has_condition", "has_counterexample", "has_number", "chars", "ids_flat"]
    with (OUT / "units_index.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=idx_cols, extrasaction="ignore")
        w.writeheader()
        for u in all_units:
            w.writerow({**u, "ids_flat": ";".join(x for v in u["ids"].values() for x in v)})
    with (OUT / "report_structure.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["report_id", "h2", "h3", "units"])
        w.writeheader()
        w.writerows(struct)
    (OUT / "reports.json").write_text(json.dumps(reps, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    # 全 473 仮説の目録（教材への反映列は後段で埋める）
    inv = []
    for hid, h in sorted(LED["hypotheses"].items()):
        vs = VAL_OF.get(hid, [])
        inv.append({"hypothesis_id": hid, "layer": h["layer"], "company_ids": ";".join(h.get("company_ids") or []),
                    "version": h.get("version"), "ledger_status": h["status"], "supersedes": h.get("supersedes") or "",
                    "superseded_by": ";".join(SUCC.get(hid, [])), "latest_successors": ";".join(x for x in latest(hid) if x != hid),
                    "current_state": h_state(hid),
                    "validations": ";".join(f"{v}:{LED['validations'][v]['verdict']}" for v in vs),
                    "counterexamples": ";".join(K_OF.get(hid, [])), "transfers": ";".join(f"{x}:{LED['transfers'][x]['status']}" for x in X_OF.get(hid, [])),
                    "change_reason": (h.get("change_reason") or "")[:300],
                    "statement": h["statement"][:300],
                    "mentioned_in_units": ";".join(mentions.get(hid, [])),
                    "mentioned_in_reports": ";".join(sorted({u.split("-")[0] for u in mentions.get(hid, [])}))})
    with (OUT / "hypotheses_inventory.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(inv[0]))
        w.writeheader()
        w.writerows(inv)
    kinds = Counter(u["kind"] for u in all_units)
    print(f"単位 {len(all_units)}（報告書 50）。種類: {dict(kinds)}")
    print(f"仮説 {len(inv)}：報告書で言及 {sum(1 for r in inv if r['mentioned_in_units'])}、未言及 {sum(1 for r in inv if not r['mentioned_in_units'])}")
    print(f"台帳で解決できない ID: {len(unresolved)} 種 {sum(unresolved.values())} 回 例 {unresolved.most_common(5)}")
    per = Counter(u["report_id"] for u in all_units)
    print("報告書ごとの単位数（最小・最大）:", min(per.values()), max(per.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
