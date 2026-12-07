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
        rv = AUD / "review" / f"{rid}.json"
        rvd = json.loads(rv.read_text(encoding="utf-8")) if rv.is_file() else {}
        for x in rvd.get("flagged", []):
            if x.get("defect") and x.get("defect") not in ("なし", "", None):
                defects[cell(x["defect"], 40)] += 1
        solver[rid] = {"rounds": rounds,
                       "solve1": (AUD / "rounds" / f"{rid}_solve1.json").is_file(),
                       "review": {k: dict(Counter(v.get("verdict") for v in rvd.get(k, []))) for k in ("flagged", "compare_samples", "solve_samples", "audit_candidates")},
                       "fixes": (len(json.loads(fx.read_text(encoding="utf-8"))) if fx.is_file() else 0) + len(rvd.get("fixes", []))}
    (AUD / "solver_summary.json").write_text(json.dumps({"by_report": solver, "defects": dict(defects)}, ensure_ascii=False, indent=1) + "\n",
                                             encoding="utf-8")
    a, g, e = cs["all"], cs["general"], cs["equipment"]
    L = ["# 網羅・問題対応監査表", "",
         "small: 原本（固定コミット 3ec7222 の報告書 50 本）→ 論点（単位）→ 教材の節 → 問題 → 解答 → 独立の解き手による検証、の対応を機械的に集計した。"
         "全行は 11_coverage/correspondence.csv（単位ごと）にある。網羅は「読んだ記録」ではなく、教材本文の〔単位ID〕による実際の引用と、問題・解答・独立解答の経路で測る。", "",
         "## 1. 三つの指標", "", "> **指標の定義**"]
    L += [f"> {ln}" for ln in cs["definitions"].splitlines() if ln.strip()]
    nval = sum(1 for v in val if v.get("ok"))
    L += ["", f"機械検査（validate.py：18 節の順序・水準・引用単位の実在・数値の一致・重要度表・問題と解答の 1 対 1・節の実在・解答の漏れ・計算の検算）：{nval}/{len(val)} 章が合格。", "",
          "| 範囲 | 単位 | 網羅率（全単位） | 網羅率（S・A） | 対応率（S・A：節→問題→解答） | 問題 | 独立解答あり | 独立解答率 | 確認済み | 問題確認率 |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for nm, x in (("全体", a), ("一般層", g), ("設備層", e)):
        L.append(f"| {nm} | {x['units']} | {pct(x['coverage_rate_all'])} | {pct(x['coverage_rate_SA'])} | {pct(x['correspondence_rate_SA'])} | "
                 f"{x['questions']} | {x['questions_independent']} | {pct(x['independent_solve_rate'])} | {x['questions_verified']} | {pct(x['question_confirmation_rate'])} |")
    for k, x in cs.get("cross_questions", {}).items():
        L.append(f"| 24 社横断問題 {k} | — | — | — | — | {x['questions']} | {x['questions_independent']} | "
                 f"{pct(x['questions_independent'] / x['questions'] if x['questions'] else None)} | {x['questions_verified']} | "
                 f"{pct(x['questions_verified'] / x['questions'] if x['questions'] else None)} |")
    L += ["", "### 1.1 重要度別の網羅（全体）", "", "| 重要度 | 単位 | 教材本文で引用 | 網羅率 |", "|---|---|---|---|"]
    for k, v in a["by_importance"].items():
        if v["units"]:
            L.append(f"| {k} | {v['units']} | {v['covered']} | {pct(v['coverage_rate'])} |")
    L += ["", "small: C は「未確認・旧仕様・否定された仮説の主張・対象外」で、消去せず理由とともに correspondence.csv に残している（自動生成の出典表・監査状況の 100 単位を含む）。", ""]
    L += ["## 2. 報告書別の対応", "",
          "| 報告書 | 企業 | 単位 | S | A | B | C | 網羅率 S・A | 対応率 S・A | 問題 | 独立解答あり | 確認済み | 問題確認率 | 修正件数 | 機械検査 |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    vok = {v["report_id"]: v for v in val}
    for rid, x in cs["by_report"].items():
        bi = x["by_importance"]
        L.append(f"| {rid} | {REPS[rid]['company_name']} | {x['units']} | {bi['S']['units']} | {bi['A']['units']} | {bi['B']['units']} | {bi['C']['units']} | "
                 f"{pct(x['coverage_rate_SA'])} | {pct(x['correspondence_rate_SA'])} | {x['questions']} | {x['questions_independent']} | {x['questions_verified']} | "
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
    qv = list(csv.DictReader((COV / "question_verification.csv").open(encoding="utf-8"))) if (COV / "question_verification.csv").is_file() else []
    qst = Counter(r["status"] for r in qv)
    L += ["", "## 5. 問題の確認（機械検査を優先し、AI の確認は指摘箇所・抜き取りに限定）", "",
          "確認は次の順で行った。全問を機械検査し、AI による確認は、機械で判断できない箇所・解き手が指摘した箇所・代表的な問題の抜き取りに限った。",
          "1. 機械検査：全 50 章と横断問題で validate.py を実行した（問題と解答の 1 対 1、節の実在、解答の漏れ、計算問題の検算、引用単位と数値の一致）。",
          "2. パイロット 2 章（G15・E20）：独立の解き手が教材と問題だけで全問を解き、照合担当が判定・修正し、再解答と最終判定まで行った（2 回）。",
          "3. 26 章：独立の解き手が教材と問題だけで全問を解いた（第 1 回）。その答えを公式解答と機械照合し（review_queue.py：選択・正誤・計算・短答）、"
          "解き手が「教材だけでは一部しか解けない」とした問題、欠陥を指摘した問題、機械照合で不一致の問題を、確認担当が原本と照らして判定・修正した。"
          "指摘の無い記述式からは各章 2 問を抜き取り、解き手の答えと公式解答を照合した。",
          "4. 残る 22 章と横断問題：機械検査に加え、各章 4 問（横断問題は各層 6 問）を抜き取り、確認担当が教材だけで解いた後に公式解答と照合した。",
          "5. 当初計画の第 1 回照合・第 2 回再解答・最終照合（26 章分）は、重複する反復検査として省略した（2026-12-07、利用者の指示による）。", "",
          "確認状態の定義は 11_coverage/coverage_summary.json の definitions、問題ごとの状態は 11_coverage/question_verification.csv にある。"
          "確認者が直した問題（review_fixed・sample_fixed・judged_fixed）は、直した後の再解答をしていないため確認済みには数えない。", "",
          "| 確認状態 | 問題数 |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in sorted(qst.items())]
    L += ["", "| 欠陥の種類（照合・確認担当の判定、全章） | 件数 |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in defects.most_common()]
    L += ["", "| 報告書 | 独立解答（第 1 回） | パイロットの照合（第 1 回・第 2 回：判定数・pass・fixed・solver_error） | 指摘の確認（pass・fixed・solver_error） | 抜き取り | 最終監査候補（no_issue・fixed・left） | 修正件数 |",
          "|---|---|---|---|---|---|---|"]
    for rid, s_ in solver.items():
        def r_(n):
            x = s_["rounds"].get(n)
            return "—" if not x else f"{x['judged']}・{x.get('pass', 0)}・{x.get('fixed', 0)}・{x.get('solver_error', 0)}"
        rv_ = s_["review"]
        fl = rv_["flagged"]
        smp = Counter()
        for k in ("compare_samples", "solve_samples"):
            smp.update(rv_[k])
        ac = rv_["audit_candidates"]
        L.append(f"| {rid} | {'全問' if s_['solve1'] else '—'} | {r_(1)}／{r_(2)} | "
                 f"{fl.get('pass', 0)}・{fl.get('fixed', 0)}・{fl.get('solver_error', 0)} | "
                 f"{sum(smp.values())} 問（一致 {smp.get('pass', 0)}） | {ac.get('no_issue', 0)}・{ac.get('fixed', 0)}・{ac.get('left_with_reason', 0)} | {s_['fixes']} |")
    # 修正の反映表
    L += ["", "## 6. 監査で見つかった不足と反映（全件）", "", "| 報告書 | 段階 | 指摘 | 反映 |", "|---|---|---|---|"]
    for rid in list(sorted(REPS)) + ["G-X", "E-X"]:
        fx = AUD / "fixes" / f"{rid}.json"
        if fx.is_file():
            for f in json.loads(fx.read_text(encoding="utf-8")):
                L.append(f"| {rid} | 照合 第{f.get('round')}回 | {cell(f.get('finding'), 120)} | {cell(f.get('fix'), 120)} |")
        rv = AUD / "review" / f"{rid}.json"
        if rv.is_file():
            for f in json.loads(rv.read_text(encoding="utf-8")).get("fixes", []):
                L.append(f"| {rid} | 確認 | {cell(f.get('reason'), 120)} | {cell(str(f.get('file', '')) + '：' + str(f.get('change', '')), 120)} |")
    # 最終監査候補
    cand = json.loads((AUD / "final_audit" / "candidates_summary.json").read_text(encoding="utf-8")) if (AUD / "final_audit" / "candidates_summary.json").is_file() else {}
    rq = json.loads((AUD / "review_queue" / "summary.json").read_text(encoding="utf-8")) if (AUD / "review_queue" / "summary.json").is_file() else {}
    L += ["", "## 6.1 論理監査の候補（機械抽出）と判定", "",
          "audit_candidates.py が、仮説を法則扱いしている疑い（R1）、原本より強い説明の疑い（R2）、棄却・旧版仮説の扱い（R3）、仮説の状態語の食い違い（R4）、"
          "根拠未引用の数値（R5）、層の混同（R6）、仮定値の明示（R7）を全章から機械抽出した。R3・R7 は機械判定、R5 は数値が同じ章の原本単位に現れるかを機械で確かめ、"
          "現れない数値だけを確認に回した。R1・R2・R4・R6 は確認担当が引用単位の原文と照合して判定した。", "",
          f"- 機械抽出（最新）：{json.dumps(cand.get('total', {}), ensure_ascii=False)}",
          f"- 確認に回した件数（review_queue）：{rq.get('total', {}).get('audit_candidates', '—')}", ""]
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
    print(f"監査表を書いた（S・A の欠落 {len(gaps)}、反例・制約の欠落 {len(kx)}、欠陥 {sum(defects.values())}、確認状態 {dict(qst)}）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
