"""エージェント工程の報告（執筆者・問題作成者・解き手・照合者が返した要約）を、ワークフローの記録から集めて保存する。

  python3 -B learning/code/collect_agent_reports.py <journal.jsonl> [...]
    → 12_audit/agent_reports/<報告書ID>_<工程>.json（返り値そのまま）と 12_audit/agent_reports/index.csv

返り値には、工程ごとに次が入っている。
  - 執筆者が気づいた原本の不明点（表記ゆれ、報告書と台帳の状態表記の違いなど）
  - 教材での扱い
  - 検査結果

これらを、監査の証跡として残す。
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
LEARN = Path(__file__).resolve().parent.parent
OUT = LEARN / "12_audit" / "agent_reports"


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    idx_p = OUT / "index.csv"
    rows = {(r["label"], r["run"]): r for r in csv.DictReader(idx_p.open(encoding="utf-8"))} if idx_p.is_file() else {}
    for jp in sys.argv[1:]:
        run = Path(jp).parent.name
        labels = {}
        for ln in Path(jp).read_text(encoding="utf-8").splitlines():
            j = json.loads(ln)
            if j.get("type") == "started":
                labels[j["agentId"]] = j.get("label", "")
            elif j.get("type") == "result" and j.get("agentId") in labels:
                lab = labels[j["agentId"]]
                stage, _, rid = lab.partition(":")
                f = OUT / f"{rid}_{stage}.json"
                f.write_text(json.dumps({"label": lab, "run": run, "agent_id": j["agentId"], "result": j.get("result")},
                                        ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
                rows[(lab, run)] = {"label": lab, "run": run, "agent_id": j["agentId"], "file": f.name}
    with idx_p.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["label", "run", "agent_id", "file"])
        w.writeheader()
        w.writerows(sorted(rows.values(), key=lambda r: (r["file"], r["run"])))
    print(f"{len(rows)} 件の工程報告")
    return 0


if __name__ == "__main__":
    sys.exit(main())
