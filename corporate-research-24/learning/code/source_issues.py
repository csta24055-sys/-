#!/usr/bin/env python3
"""原本の不明点・記載揺れの一覧を、教材本文と作成者・照合者の所見から機械抽出する。

- 教材本文：記載揺れ・食い違い・不一致・矛盾・未記載・確認できない等の語を含む文を、
  その文が引用する単位 ID とともに抜き出す（判定はしない。文をそのまま保存する）。
- 作成者・照合者の所見：12_audit/agent_reports/*_write.json / *_judge*.json の notes から、
  同じ語を含む行を抜き出す。
出力：12_audit/原本の不明点.md と 12_audit/source_issues.csv
原本（reports/ evidence/ など）は読まない・変更しない。
"""
import csv, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
LEARN = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import validate  # noqa: E402

MARK = re.compile(r"表記揺れ|記載揺れ|記載の揺れ|揺れがある|食い違|不一致|矛盾|齟齬|"
                  r"未記載|明記されていない|明記がない|記載がない|確認できない|特定できない|"
                  r"判別できない|曖昧|あいまい|両論|併記")
SENT = re.compile(r"[^。\n]*[。\n]")
CITE = validate.CITE


def section_of(lines, i):
    for j in range(i, -1, -1):
        m = re.match(r"^(#{2,3})\s+(.*)", lines[j])
        if m:
            return m.group(2).strip()
    return ""


def from_textbooks():
    rows = []
    reps = json.load(open(os.path.join(LEARN, "02_learning_design", "reports.json"), encoding="utf-8"))
    for r in reps:
        rid = r["report_id"] if isinstance(r, dict) else r
        p = validate.textbook_path(rid)
        if not p or not os.path.exists(p):
            continue
        lines = open(p, encoding="utf-8").read().split("\n")
        for i, ln in enumerate(lines):
            if ln.startswith("#") or "<!--" in ln:
                continue
            for s in SENT.findall(ln + "\n"):
                if MARK.search(s):
                    ids = []
                    for c in CITE.findall(s):
                        ids += [x.strip() for x in re.split(r"[,、]", c) if x.strip()]
                    rows.append({"report_id": rid, "source": "教材本文",
                                 "location": f"{os.path.relpath(p, LEARN)}:{i+1}",
                                 "section": section_of(lines, i),
                                 "marker": ",".join(sorted(set(MARK.findall(s)))),
                                 "text": s.strip(), "unit_ids": " ".join(ids)})
    return rows


def from_agent_notes():
    rows = []
    for p in sorted(glob.glob(os.path.join(LEARN, "12_audit", "agent_reports", "*.json"))):
        name = os.path.basename(p)[:-5]
        if not re.search(r"_(write|judge\d)$", name):
            continue
        d = json.load(open(p, encoding="utf-8"))
        res = d.get("result")
        notes = res.get("notes", "") if isinstance(res, dict) else (res or "")
        rid = name.rsplit("_", 1)[0]
        for k, ln in enumerate(str(notes).split("\n")):
            if MARK.search(ln):
                ids = re.findall(r"\b[GE]\d{2}-\d{4}\b", ln)
                rows.append({"report_id": rid, "source": f"所見（{name.rsplit('_', 1)[1]}）",
                             "location": f"12_audit/agent_reports/{name}.json#notes:{k+1}",
                             "section": "", "marker": ",".join(sorted(set(MARK.findall(ln)))),
                             "text": ln.strip()[:600], "unit_ids": " ".join(ids)})
    return rows


def main():
    rows = from_textbooks() + from_agent_notes()
    out = os.path.join(LEARN, "12_audit")
    cols = ["report_id", "source", "location", "section", "marker", "unit_ids", "text"]
    with open(os.path.join(out, "source_issues.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    by = {}
    for r in rows:
        by.setdefault(r["report_id"], []).append(r)
    md = ["# 原本の不明点・記載揺れ（機械抽出）", "",
          "教材本文と、作成者・照合者の所見から、記載揺れ・食い違い・未記載・確認不能などの語を含む文を機械的に抜き出した一覧。"
          "抜き出しは語の一致によるもので、判定ではない（語を含むだけで不明点ではない文も含む）。"
          "原本そのものは変更していない。各行の単位 ID から 02_learning_design/units.jsonl の原本位置へ戻れる。", "",
          f"- 件数：{len(rows)}（教材本文 {sum(r['source']=='教材本文' for r in rows)}、所見 {sum(r['source']!='教材本文' for r in rows)}）",
          f"- 対象章：{len(by)}", ""]
    for rid in sorted(by):
        md += [f"## {rid}", "", "| 出典 | 位置 | 節 | 語 | 単位 ID | 文 |", "|---|---|---|---|---|---|"]
        for r in by[rid]:
            t = r["text"].replace("|", "｜")
            md.append(f"| {r['source']} | {r['location']} | {r['section'].replace('|','｜')} | {r['marker']} | {r['unit_ids']} | {t} |")
        md.append("")
    open(os.path.join(out, "原本の不明点.md"), "w", encoding="utf-8").write("\n".join(md))
    print(json.dumps({"rows": len(rows), "reports": len(by)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
