"""報告書ごとの「分解済み原本」（教材執筆者・照合者に渡す入力）を作る。

  python3 -B learning/code/packets.py → 02_learning_design/packets/<報告書ID>.md

内容は units.jsonl の全単位を原本の順に並べたもの（本文は原文のまま。自動生成の出典表だけは冒頭のみ示し、
全文は原本を参照させる）と、その報告書が言及する仮説の台帳上の現状（版・状態・後継・検証の判定・反例）。
独立の解き手にはこの資料を渡さない（教材と問題だけで解けるかを確かめるため）。
"""
from __future__ import annotations

import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
LEARN = HERE.parent
D = LEARN / "02_learning_design"


def main() -> int:
    units = [json.loads(x) for x in (D / "units.jsonl").read_text(encoding="utf-8").splitlines()]
    inv = {r["hypothesis_id"]: r for r in csv.DictReader((D / "hypotheses_inventory.csv").open(encoding="utf-8"))}
    reps = {r["report_id"]: r for r in json.loads((D / "reports.json").read_text(encoding="utf-8"))}
    by = defaultdict(list)
    for u in units:
        by[u["report_id"]].append(u)
    out = D / "packets"
    out.mkdir(exist_ok=True)
    for rid, us in sorted(by.items()):
        rp = reps[rid]
        L = [f"# 分解済み原本 {rid}：{rp['title']}", "",
             f"原本: corporate-research-24/{rp['path']}（固定コミット 3ec7222）。層: {rp['layer']}。単位数: {len(us)}。",
             "各単位の見出し行の書式: [単位ID] 種類 | 証拠の強さ | 注意 | 原本の行 | 章 > 節。本文は原文のまま。", ""]
        cur = None
        hyps = []
        for u in us:
            sec = (u["h2"], u["h3"])
            if sec != cur:
                L += [f"## {u['h2']}" + (f" > {u['h3']}" if u["h3"] else ""), ""]
                cur = sec
            head = (f"[{u['unit_id']}] {u['kind']} | 証拠: {u['evidence_strength']}"
                    + (f"（{u['evidence_detail']}）" if u["evidence_detail"] else "")
                    + (f" | 注意: {u['evidence_warning']}" if u["evidence_warning"] else "")
                    + f" | L{u['line_start']}-{u['line_end']}" + (f" | {u['h4']}" if u["h4"] else "")
                    + (f" | 自動ブロック {u['auto_block']}" if u["auto_block"] else ""))
            body = u["content"]
            if u["block_type"] == "auto_auto_sources":
                lines = body.splitlines()
                body = "\n".join(lines[:4]) + f"\n…（自動生成の出典表・記録訂正の注記 {len(lines)} 行。教材の本文には使わない。原本参照）"
            elif u["block_type"] == "table_row":
                body = f"（表{u['table_no']} 行{u['row_no']}：{u['table_header']}）\n{body}"
            L += [head, body, ""]
            for h in u["ids"].get("hypotheses", []):
                if h not in hyps:
                    hyps.append(h)
        L += ["## 付録：この報告書が言及する仮説の台帳上の現状（evidence/hypotheses.jsonl・validations.jsonl・shared/）", "",
              "| 仮説ID | 版 | 台帳の状態 | 現状（後継・検証の判定） | 反例 | 要旨（台帳） |", "|---|---|---|---|---|---|"]
        for h in hyps:
            r = inv[h]
            L.append(f"| {h} | v{r['version']} | {r['ledger_status']} | {r['current_state']}"
                     + (f"；最新の後継: {r['latest_successors']}" if r["latest_successors"] else "")
                     + f" | {r['counterexamples'] or '—'} | {r['statement'][:160].replace('|', '／')} |")
        (out / f"{rid}.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"{len(by)} 報告書の分解済み原本を書いた")
    return 0


if __name__ == "__main__":
    sys.exit(main())
