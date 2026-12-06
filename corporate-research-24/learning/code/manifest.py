"""原本の固定（01_original_manifest）。

教材化の対象となる原本（50 本の報告書・証拠台帳・共有台帳・監査台帳・設定）の版を、教材化開始時点のコミット
（BASE_COMMIT）で固定し、各ファイルの SHA-256・git の blob id・バイト数・行数を記録する。
教材は原本を一切変更しない。再実行すると現在の作業ツリーと固定時点の blob を比べ、原本が変わっていないか確かめる。

  python3 -B learning/code/manifest.py          → 01_original_manifest/manifest.json, manifest.csv
  python3 -B learning/code/manifest.py --check  → 現在の原本が固定時点と同一か検査（違えば終了コード 1）

再利用: research_learning/export.py（R0212）の README に親論文・台帳の SHA-256 を記録する設計を、50 本分に拡張した。
"""
from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
LEARN = HERE.parent
ROOT = LEARN.parent                     # corporate-research-24
REPO = ROOT.parent
BASE_COMMIT = "3ec7222aea143f783b59a41c76ee3eecabca1f4e"
BRANCH = "claude/jolly-archimedes-iqt4ns"
OUT = LEARN / "01_original_manifest"
TARGETS = ["reports/general", "reports/equipment", "evidence", "shared", "audit", "config/report_sections.json",
           "config/run_policy.json", "registry", "docs"]


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True, check=True).stdout


def files_at_base() -> list[tuple[str, str]]:
    out = []
    for t in TARGETS:
        for ln in git("ls-tree", "-r", BASE_COMMIT, "--", f"corporate-research-24/{t}").splitlines():
            meta, path = ln.split("\t", 1)
            _, kind, blob = meta.split()
            if kind == "blob":
                out.append((path.removeprefix("corporate-research-24/"), blob))
    return sorted(set(out))


def kind_of(rel: str) -> str:
    if rel.startswith("reports/"):
        return "report"
    if rel.startswith("evidence/"):
        return "evidence_ledger"
    if rel.startswith("shared/"):
        return "shared_ledger"
    if rel.startswith("audit/"):
        return "audit"
    if rel.startswith("registry/"):
        return "registry"
    if rel.startswith("docs/"):
        return "design_doc"
    return "config"


def build() -> list[dict]:
    rows = []
    for rel, blob in files_at_base():
        data = subprocess.run(["git", "-C", str(REPO), "cat-file", "blob", blob], capture_output=True, check=True).stdout
        rid = ""
        if rel.startswith("reports/") and rel.endswith(".md"):
            layer = "G" if "/general/" in rel else "E"
            rid = layer + Path(rel).name[:2]
        rows.append({"path": rel, "kind": kind_of(rel), "report_id": rid, "git_blob": blob,
                     "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data),
                     "lines": data.count(b"\n")})
    return rows


def check(rows: list[dict]) -> list[str]:
    bad = []
    for r in rows:
        p = ROOT / r["path"]
        if not p.is_file():
            bad.append(f"原本が無い: {r['path']}")
        elif hashlib.sha256(p.read_bytes()).hexdigest() != r["sha256"]:
            bad.append(f"原本が固定時点から変わっている: {r['path']}")
    return bad


def main() -> int:
    if "--check" in sys.argv:
        man = json.loads((OUT / "manifest.json").read_text(encoding="utf-8"))
        bad = check(man["files"])
        print("\n".join(bad) if bad else f"原本 {len(man['files'])} ファイルは固定時点と同一")
        return 1 if bad else 0
    rows = build()
    reports = [r for r in rows if r["kind"] == "report"]
    assert len(reports) == 50, len(reports)
    OUT.mkdir(parents=True, exist_ok=True)
    man = {"repository": "csta24055-sys/-", "branch": BRANCH, "base_commit": BASE_COMMIT,
           "root": "corporate-research-24/", "policy": "原本（報告書・台帳）は教材化で変更しない。教材は learning/ にのみ書く。",
           "counts": {k: sum(1 for r in rows if r["kind"] == k) for k in sorted({r["kind"] for r in rows})},
           "files": rows}
    (OUT / "manifest.json").write_text(json.dumps(man, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    with (OUT / "manifest.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    bad = check(rows)
    print(f"{len(rows)} ファイルを固定（報告書 {len(reports)}）。作業ツリーとの差異: {len(bad)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
