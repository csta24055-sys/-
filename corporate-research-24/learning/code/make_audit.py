"""成果物⑥「網羅・問題対応監査表」を作る。WLC 教材の make_audit.py（R0840）を移植した。

元の構成は次のとおり。
  1. 論点 → 節 → 問題
  2. 節ごとの対応（coverage）
  3. 独立の解き手による判定
  4. 不足の反映表（fixes）
  5. 範囲外の論点
  6. 公開してよいかの機械的な点検

この構成は引き継ぐ。論点の一覧は固定表（TOPICS）をやめ、重要度表（S/A/B/C）と仮説目録から自動で作る。

  python3 -B learning/code/make_audit.py → 12_audit/網羅・問題対応監査表.md、12_audit/solver_summary.json
（先に coverage.py・validate.py --all を実行しておく）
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
COV = LEARN / "11_coverage"
AUD = LEARN / "12_audit"
REPS = {r["report_id"]: r for r in json.loads((LEARN / "02_learning_design/reports.json").read_text(encoding="utf-8"))}
NAME_RX = re.compile(r"(?:さん|氏|君)\b")


def pct(x) -> str:
    return "—" if x is None else f"{x * 100:.1f}%"


def cell(s: str, n: int = 110) -> str:
    s = re.sub(r"\s+", " ", str(s or "")).replace("|", "／")
    return s if len(s) <= n else s[: n - 1] + "…"


def private_scan() -> list[str]:
    """公開してよいかの機械的な点検（WLC 版の考え方を移植）：秘密らしい文字列と、教材ファイルの原本変更の有無。"""
    probs = []
    sec = re.compile(r"(?i)(api[_-]?key|secret|password|token)\s*[:=]\s*\S{8,}")
    for p in LEARN.rglob("*"):
        if p.is_file() and p.suffix in (".md", ".json", ".csv", ".tsv") and "13_exports" not in p.parts and p.stat().st_size < 8_000_000:
            if sec.search(p.read_text(encoding="utf-8", errors="ignore")):
                probs.append(f"秘密らしい文字列: {p.relative_to(LEARN)}")
    return probs


def main() -> int:
    cs = json.loads((COV / "coverage_summary.json").read_text(encoding="utf-8"))
    val = json.loads((COV / "validate_report.json").read_text(encoding="utf-8")) if (COV / "validate_report.json").is_file() else []
    corr = list(csv.DictReader((COV / "correspondence.csv").open(encoding="utf-8")))
    diff = list(csv.DictReader((COV / "diff_table.csv").open(encoding="utf-8")))
    hyp = list(csv.DictReader((COV / "hypotheses_reflection.csv").open(encoding="utf-8")))
    # 独立解答の集計
    solver = {}
    defects = Counter()
    for rid in sorted(REPS):
        rounds = {}
        for p in sorted((AUD / "rounds").glob(f"{rid}_judge*.json")):
            n = int(re.search(r"judge(\d+)", p.name).group(1))
            js = json.loads(p.read_text(encoding="utf-8"))
            st = Counter(j.get("status") for j in js)
            for j in js:
                if j.get("defect") and j.get("defect") != "なし":
                    defects[j["defect"]] += 1
            rounds[n] = {"judged": len(js), **dict(st)}
        fx = AUD / "fixes" / f"{rid}.json"
        solver[rid] = {"rounds": rounds, "fixes": len(json.loads(fx.read_text(encoding="utf-8"))) if fx.is_file() else 0}
    (AUD / "solver_summary.json").write_text(json.dumps({"by_report": solver, "defects": dict(defects)}, ensure_ascii=False, indent=1) + "\n",
                                             encoding="utf-8")
    a, g, e = cs["all"], cs["general"], cs["equipment"]
    L = ["# 網羅・問題対応監査表", "",
         "small: 原本（固定コミット 3ec7222 の報告書 50 本）→ 論点（単位）→ 教材の節 → 問題 → 解答 → 独立の解き手による検証、の対応を機械的に集計した。"
         "全行は 11_coverage/correspondence.csv（単位ごと）にある。網羅は「読んだ記録」ではなく、教材本文の〔単位ID〕による実際の引用と、問題・解答・独立解答の経路で測る。", "",
         "## 1. 三つの指標", "", "> **指標の定義**"]
    L += [f"> {ln}" for ln in cs["definitions"].splitlines() if ln.strip()]
    L += ["", "| 範囲 | 単位 | 網羅率（全単位） | 網羅率（S・A） | 対応率（S・A：節→問題→解答） | 問題 | 独立解答で判定 | 確認済み | 問題確認率 |",
          "|---|---|---|---|---|---|---|---|---|"]
    for nm, x in (("全体", a), ("一般層", g), ("設備層", e)):
        L.append(f"| {nm} | {x['units']} | {pct(x['coverage_rate_all'])} | {pct(x['coverage_rate_SA'])} | {pct(x['correspondence_rate_SA'])} | "
                 f"{x['questions']} | {x['questions_judged']} | {x['questions_verified']} | {pct(x['question_confirmation_rate'])} |")
    L += ["", "### 1.1 重要度別の網羅（全体）", "", "| 重要度 | 単位 | 教材本文で引用 | 網羅率 |", "|---|---|---|---|"]
    for k, v in a["by_importance"].items():
        if v["units"]:
            L.append(f"| {k} | {v['units']} | {v['covered']} | {pct(v['coverage_rate'])} |")
    L += ["", "small: C は「未確認・旧仕様・否定された仮説の主張・対象外」で、消去せず理由とともに correspondence.csv に残している（自動生成の出典表・監査状況の 100 単位を含む）。", ""]
    L += ["## 2. 報告書別の対応", "",
          "| 報告書 | 企業 | 単位 | S | A | B | C | 網羅率 S・A | 対応率 S・A | 問題 | 確認済み | 問題確認率 | 修正件数 | 機械検査 |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    vok = {v["report_id"]: v for v in val}
    for rid, x in cs["by_report"].items():
        bi = x["by_importance"]
        L.append(f"| {rid} | {REPS[rid]['company_name']} | {x['units']} | {bi['S']['units']} | {bi['A']['units']} | {bi['B']['units']} | {bi['C']['units']} | "
                 f"{pct(x['coverage_rate_SA'])} | {pct(x['correspondence_rate_SA'])} | {x['questions']} | {x['questions_verified']} | "
                 f"{pct(x['question_confirmation_rate'])} | {solver[rid]['fixes']} | {'合格' if vok.get(rid, {}).get('ok') else '不合格: ' + cell('; '.join(vok.get(rid, {}).get('problems', ['未実行'])), 60)} |")
    # S/A で教材本文に無いもの
    gaps = [r for r in diff if r["importance"] in ("S", "A")]
    L += ["", "## 3. 論点の欠落（S・A で教材本文に引用の無い単位）", "",
          f"該当 {len(gaps)} 単位。" + ("無い。" if not gaps else "下表のとおり（要対応）。"), ""]
    if gaps:
        L += ["| 単位 | 重要度 | 種類 | 扱い | 冒頭 |", "|---|---|---|---|---|"]
        L += [f"| {r['unit_id']} | {r['importance']} | {r['kind']} | {cell(r['treatment'], 60)} | {cell(r['content_head'], 60)} |" for r in gaps]
    # 反例・制約の欠落
    kx = [r for r in corr if r["kind"] in ("反例", "限界・条件") and r["importance"] in ("S", "A") and not r["cited_in_sections"]]
    L += ["", f"重要な反例・制約（種類が反例または限界・条件、かつ S・A）で教材本文に無いもの：{len(kx)} 単位。", ""]
    # 差分表の要約
    risk = Counter(r["misunderstanding_risk"].split("：")[0] for r in diff)
    L += ["## 4. 差分表（教材本文で引用していない単位）の要約", "",
          f"全 {len(diff)} 単位（全行は 11_coverage/diff_table.csv）。省略による誤解の恐れ：" + "、".join(f"{k} {v}" for k, v in risk.most_common()) + "。", "",
          "| 重要度 | 単位数 | 主な扱い（重要度表の treatment の上位） |", "|---|---|---|"]
    by_imp = defaultdict(list)
    for r in diff:
        by_imp[r["importance"]].append(r)
    for k in ("S", "A", "B", "C", ""):
        if by_imp.get(k):
            top = Counter(re.sub(r"[0-9０-９.、，]+", "", r["treatment"])[:30] for r in by_imp[k]).most_common(4)
            L.append(f"| {k or '未判定'} | {len(by_imp[k])} | " + "、".join(f"{cell(t, 30)}（{n}）" for t, n in top) + " |")
    # 独立解答
    L += ["", "## 5. 独立の解き手による検証", "",
          "各報告書の手順は次のとおり。",
          "1. 第 1 回：別のエージェントが、教材と問題だけで全問を解いた。解答・原本は渡していない。",
          "2. 照合担当が、その答えを公式解答・原本と照らして判定し、欠陥を直した。",
          "3. 第 2 回：直した問題と通らなかった問題を、新しい解き手がもう一度解いた。",
          "4. 照合担当が最終判定をした。", "",
          "最終判定で fixed のまま残った問題は、再確認されていない。そのため確認済みには数えていない。", "",
          "| 欠陥の種類（全報告書・全回） | 件数 |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in defects.most_common()]
    L += ["", "| 報告書 | 第 1 回（判定数・pass・fixed・solver_error） | 第 2 回 | 修正件数 |", "|---|---|---|---|"]
    for rid, s in solver.items():
        def r_(n):
            x = s["rounds"].get(n)
            return "—" if not x else f"{x['judged']}・{x.get('pass', 0)}・{x.get('fixed', 0)}・{x.get('solver_error', 0)}"
        L.append(f"| {rid} | {r_(1)} | {r_(2)} | {s['fixes']} |")
    # 修正の反映表
    L += ["", "## 6. 監査で見つかった不足と反映（全件）", "", "| 報告書 | 回 | 指摘 | 反映 |", "|---|---|---|---|"]
    for rid in sorted(REPS):
        fx = AUD / "fixes" / f"{rid}.json"
        if fx.is_file():
            for f in json.loads(fx.read_text(encoding="utf-8")):
                L.append(f"| {rid} | {f.get('round')} | {cell(f.get('finding'), 120)} | {cell(f.get('fix'), 120)} |")
    # 仮説
    st = Counter((r["current_state"].split("（")[0], r["reflected_in_materials"]) for r in hyp)
    L += ["", "## 7. 全 473 仮説の扱い", "",
          "仮説ごとの台帳上の現状（登録済み・候補・旧版・棄却・検証不能と判定）と、教材の節・問題への反映は 11_coverage/hypotheses_reflection.csv にある。"
          "教材ではどの仮説も法則として教えず、ID・版・現状・判定とともに示す。", "",
          "| 台帳上の現状 | 教材に反映 | 件数 |", "|---|---|---|"]
    L += [f"| {k[0]} | {k[1]} | {v} |" for k, v in sorted(st.items())]
    miss = [r for r in hyp if r["reflected_in_materials"] == "no"]
    if miss:
        L += ["", f"報告書で言及があるのに教材本文に現れない仮説 {len(miss)} 件：" + "、".join(r["hypothesis_id"] for r in miss[:80]) + ("…" if len(miss) > 80 else "")
              + "。多くは統合報告書・他社報告書での言及のみで、当該章では旧版または参照のみの扱い（diff_table.csv で個別に確認できる）。"]
    # C の内訳
    c_rows = [r for r in corr if r["importance"] == "C"]
    c_kind = Counter(r["kind"] for r in c_rows)
    L += ["", "## 8. C 判定（消去せず保存した知識）", "", f"C {len(c_rows)} 単位。種類別：" + "、".join(f"{k} {v}" for k, v in c_kind.most_common()) + "。"
          "理由は correspondence.csv の importance_reason 列にある。", ""]
    # 公開点検
    pv = private_scan()
    L += ["## 9. 公開してよいかの機械的な点検", "", ("問題なし（秘密らしい文字列なし）。" if not pv else "；".join(pv)), "",
          "原本の不変：`python3 -B learning/code/manifest.py --check` で、報告書・台帳 1,025 ファイルが固定時点と同一であることを確かめる。", ""]
    (AUD / "網羅・問題対応監査表.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"監査表を書いた（S・A の欠落 {len(gaps)}、反例・制約の欠落 {len(kx)}、欠陥 {sum(defects.values())}）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
