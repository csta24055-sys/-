#!/usr/bin/env python3
"""教材の「11. 検証結果」の冒頭に、台帳上の最新の検証状態の注記（機械生成）を置く。

背景：原本（報告書）は執筆時点で「未検証」と書いた仮説について、その後に別担当の独立検証（V-VAL-… など）の判定が
台帳に記録されていることがある（記録の時期は仮説ごとに異なる）。教材は原本どおり「未検証」と書くため、台帳の現状と食い違って見える。
本文は原本の記述として残し、この注記で台帳の現状を並べて示す（どちらかに書き換えない）。

対象：本文で、その仮説 ID 1 件だけを含む行に「未検証」があり、判定語（supports 等）が無く、
台帳（hypotheses_inventory.csv の current_state）には判定の記録がある仮説。
注記は <!-- LEDGER-STATUS:BEGIN --> 〜 <!-- LEDGER-STATUS:END --> で囲み、再実行で置き換える。
  python3 -B learning/code/ledger_status_note.py → 各教材を更新、12_audit/ledger_status_note.csv
"""
import csv, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
LEARN = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import validate  # noqa: E402

HYP = re.compile(r"(?<![A-Za-z0-9_\-])H-[A-Z][A-Z0-9_]*(?:-[A-Z0-9_]+)*-\d{2,4}(?![A-Za-z0-9_])")
VERD = re.compile(r"supports|mixed|contradicts|inconclusive")
BEGIN, END = "<!-- LEDGER-STATUS:BEGIN -->", "<!-- LEDGER-STATUS:END -->"


def main():
    H = {r["hypothesis_id"]: r for r in csv.DictReader(open(os.path.join(LEARN, "02_learning_design", "hypotheses_inventory.csv"), encoding="utf-8"))}
    reps = [r["report_id"] for r in json.load(open(os.path.join(LEARN, "02_learning_design", "reports.json"), encoding="utf-8"))]
    rows = []
    for rid in reps:
        p = validate.textbook_path(rid)
        if not p:
            continue
        txt = open(p, encoding="utf-8").read()
        txt = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END) + r"\n\n?", "", txt, flags=re.S)
        found = {}
        for i, ln in enumerate(txt.split("\n")):
            hs = set(HYP.findall(ln))
            if len(hs) != 1 or "未検証" not in ln or VERD.search(ln):
                continue
            h = hs.pop()
            st = H.get(h, {}).get("current_state", "")
            if re.search(r"(supports|mixed|contradicts|inconclusive) \d", st):
                found.setdefault(h, []).append(i + 1)
        if found:
            L = [BEGIN, "> **台帳上の最新の検証状態（機械生成の注記）**",
                 "> 本文で「未検証」と書かれている次の仮説には、台帳（研究台帳の仮説目録）に独立検証の判定が記録されている。"
                 "本文の「未検証」は原本の記述どおり（その記述の時点の状態）であり、書き換えていない。判定はどれも仮説を法則として確定させるものではない。"]
            for h in sorted(found):
                r = H[h]
                vs = "；".join(x.strip() for x in (r.get("validations") or "").split(";") if x.strip())
                L.append(f"> - {h}（v{r['version']}）：{r['current_state']}" + (f"　検証記録：{vs}" if vs else ""))
                rows.append({"report_id": rid, "hypothesis_id": h, "lines": " ".join(map(str, found[h][:20])),
                             "ledger_state": r["current_state"], "validations": vs})
            L.append(END)
            txt = re.sub(r"(^## 11\. 検証結果[^\n]*\n\n?)", lambda m: m.group(1) + "\n".join(L) + "\n\n", txt, count=1, flags=re.M)
        open(p, "w", encoding="utf-8").write(txt)
    with open(os.path.join(LEARN, "12_audit", "ledger_status_note.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["report_id", "hypothesis_id", "lines", "ledger_state", "validations"])
        w.writeheader()
        w.writerows(rows)
    print(json.dumps({"chapters": len({r["report_id"] for r in rows}), "hypotheses": len(rows)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
