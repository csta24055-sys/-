"""成果物の組み立てと出力（Markdown・PDF・Word・HTML）と品質検査。

WLC 教材の build.py（R0842）を移植した。次の流れは元のまま引き継いでいる。
  - Markdown 原稿を mdparse でブロック列にする。
  - 内容の指紋が前回と同じなら作り直さない。
  - render.to_pdf と to_docx で出力する。
  - check_pdf と check_docx で検査し、13_exports/品質検査.json に保存する。

変更点：
  - 成果物の一覧（DOCS）を固定表から生成に変えた。生成するのは次のもの。
    - 企業別：報告書ごとの教材・問題集・解答集
    - 層別：教材の合本・問題集・解答集・横断問題・模擬試験・要点シート
    - 全体：構造・接続資料、研究理解資料、監査表
  - 教材の 18 節「確認問題」へ、問題集から問題を差し込むようにした（questions_io.section18）。
  - pandoc による HTML（スマートフォン向けの CSS・目次・内部リンク）と、全成果物の索引ページ（index.html）を足した。
  - 検査を足した。
    - PDF の目次（しおり）と内部リンクの数
    - HTML の文字化けと見出し
    - Markdown の〔単位ID〕の実在

  python3 -B learning/code/build.py [--only=G15,E20] [--layers] [--global] [--force] [--no-pdf]
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
LEARN = HERE.parent
sys.path.insert(0, str(HERE / "vendor_wlc"))
sys.path.insert(0, str(HERE))
import mdparse  # noqa: E402
import render  # noqa: E402
from mathrender import render_all  # noqa: E402
from questions_io import section18  # noqa: E402
from validate import UID, textbook_path, units  # noqa: E402


def _spacer_no_spill() -> None:
    """段落間の空き（Spacer）がページ末に収まらないとき、次のページへ送らず残りの高さに縮める。
    送られた空きの直後に改ページが来ると、本文の無いページができるため（描画内容は変わらない）。"""
    from reportlab.platypus import flowables
    flowables.Spacer.wrap = lambda self, aw, ah: (self.width, max(0.0, min(self.height, ah)))


_spacer_no_spill()

EXP = LEARN / "13_exports"
CACHE = HERE / "_cache"
REPS = {r["report_id"]: r for r in json.loads((LEARN / "02_learning_design/reports.json").read_text(encoding="utf-8"))}
LAYER = {"general": ("一般層", "総合企業構造"), "equipment": ("設備層", "設備・環境工学")}
BASE = "原本：csta24055-sys/- claude/jolly-archimedes-iqt4ns @3ec7222（corporate-research-24/reports）"
CSS = HERE / "assets" / "style.css"


def assembled_textbook(rid: str) -> str:
    md = textbook_path(rid).read_text(encoding="utf-8")
    return md.replace("<!-- QUESTIONS -->", section18(rid))


def write_md(rel: str, text: str) -> Path:
    p = EXP / "md" / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def docs(only: set[str] | None, layers: bool, glob_: bool) -> list[dict]:
    """出力する文書の一覧を作り、Markdown 版を 13_exports/md に書く。"""
    out = []
    for rid, rp in sorted(REPS.items()):
        if only and rid not in only:
            continue
        tp = textbook_path(rid)
        if not tp:
            continue
        lay, kind = LAYER[rp["layer"]]
        folder = f"{lay}/{rid}_{rp['company_id']}"
        h1 = next((ln[2:].strip() for ln in tp.read_text(encoding="utf-8").splitlines() if ln.startswith("# ")), rid)
        p = write_md(f"{folder}/{rid}_教材.md", assembled_textbook(rid))
        out.append({"key": f"{rid}_教材", "folder": folder, "md": p, "title": h1,
                    "subtitle": f"完全理解教材（{lay}：{kind}）　{BASE}", "toc": True, "header": f"{rid} {rp['company_name']}（{lay}）",
                    "expect": ["この章で理解すること", "重要事項の整理"]})
        for suf, sub in (("問題", "07_questions"), ("解答", "08_answers")):
            src = LEARN / sub / "md" / f"{rid}_{suf}.md"
            if src.is_file():
                p = write_md(f"{folder}/{rid}_{suf}.md", src.read_text(encoding="utf-8"))
                out.append({"key": f"{rid}_{suf}", "folder": folder, "md": p, "title": src.read_text(encoding="utf-8").split("\n", 1)[0][2:],
                            "subtitle": BASE, "toc": False, "header": f"{rid} {suf}", "expect": []})
    if layers:
        for layer, (lay, kind) in LAYER.items():
            rids = [r for r in sorted(REPS) if REPS[r]["layer"] == layer and textbook_path(r)]
            if not rids:
                continue
            body = "\n\n".join(assembled_textbook(r) for r in rids)
            p = write_md(f"{lay}/{lay}_完全理解教材（合本）.md", body)
            out.append({"key": f"{lay}_完全理解教材", "folder": lay, "md": p, "title": f"{lay}　完全理解教材（{kind}・24 社＋統合）",
                        "subtitle": BASE, "toc": True, "header": f"{lay} 完全理解教材", "expect": []})
            for suf, sub, cross in (("問題", "07_questions", "横断問題"), ("解答", "08_answers", "横断解答")):
                parts = [(LEARN / sub / "md" / f"{r}_{suf}.md") for r in rids]
                parts.append(LEARN / sub / "md" / f"{'G' if layer == 'general' else 'E'}-X_{cross}.md")
                parts = [x for x in parts if x.is_file()]
                if parts:
                    p = write_md(f"{lay}/{lay}_{suf}集（合本）.md", "\n\n".join(x.read_text(encoding="utf-8") for x in parts))
                    out.append({"key": f"{lay}_{suf}集", "folder": lay, "md": p, "title": f"{lay}　{suf}集（24 社＋統合＋横断）",
                                "subtitle": BASE, "toc": True, "header": f"{lay} {suf}集", "expect": []})
            for extra, title in (("模擬試験", "模擬試験"), ("模擬試験_解答", "模擬試験の解答"), ("要点シート", "重要事項・原理シート")):
                src = next((x for x in (LEARN / "07_questions/mock" / f"{lay}_{extra}.md", LEARN / "08_answers/mock" / f"{lay}_{extra}.md",
                                        LEARN / "09_flashcards/sheets" / f"{lay}_{extra}.md") if x.is_file()), None)
                if src:
                    p = write_md(f"{lay}/{lay}_{extra}.md", src.read_text(encoding="utf-8"))
                    out.append({"key": f"{lay}_{extra}", "folder": lay, "md": p, "title": f"{lay}　{title}",
                                "subtitle": BASE, "toc": True, "header": f"{lay} {title}", "expect": []})
    if glob_:
        for src, title in ((LEARN / "10_figures/構造・導出・企業間接続資料.md", "構造・導出・企業間接続資料"),
                           (LEARN / "02_learning_design/研究理解資料.md", "研究理解資料"),
                           (LEARN / "12_audit/網羅・問題対応監査表.md", "網羅・問題対応監査表")):
            if src.is_file():
                p = write_md(f"全体/{src.stem}.md", src.read_text(encoding="utf-8"))
                out.append({"key": f"全体_{src.stem}", "folder": "全体", "md": p, "title": title, "subtitle": BASE,
                            "toc": True, "header": title, "expect": []})
    return out


def blocks_of(d: dict) -> list[dict]:
    blocks = [{"t": "title", "text": d["title"]}, {"t": "subtitle", "text": d["subtitle"]}]
    bs = mdparse.parse(d["md"].read_text(encoding="utf-8"), base=d["md"].parent)
    if d["toc"]:
        blocks.append({"t": "toc"})
    blocks += bs
    if not d["toc"] and bs and bs[0]["t"] == "h1" and bs[0]["text"] == d["title"]:
        blocks.remove(bs[0])   # 目次の無い文書だけ、表題と同じ見出しを二度出さない（しおりは h1 から始める必要がある）
    if not d["toc"]:
        for b in blocks:
            if b["t"] == "h1":
                b["nobreak"] = True
    return [fallback_math(b) for b in blocks]


def _tex_ok(tex: str) -> bool:
    from tex2mml import TexError, parse as tparse
    try:
        tparse(tex)
        return True
    except (TexError, Exception):  # noqa: BLE001
        return False


INLINE_RX = re.compile(r"\$([^$]+)\$")


def literal_dollars(text: str, esc: str = "＄") -> str:
    """文中の $…$ のうち式として組めないもの（通貨の US$ など）は、$ を文字として表示する（内容は変えない）。"""
    def keep(t: str) -> bool:  # 前後に空白のある $ … $ は通貨記号の並びとみなす
        return t == t.strip() and _tex_ok(t)
    return INLINE_RX.sub(lambda m: m.group(0) if keep(m.group(1)) else f"{esc}{m.group(1)}{esc}", text)


# 組版用の字形置換（PDF・Word のフォントに無い合字単位を同じ意味の文字列で表示する。Markdown 原稿は変えない）
GLYPHS = {"㎥": "m³", "㎡": "m²"}


def glyphs(text: str) -> str:
    for a, b in GLYPHS.items():
        text = text.replace(a, b)
    return text


def _deep(x):
    if isinstance(x, str):
        return glyphs(literal_dollars(x))
    if isinstance(x, list):
        return [_deep(y) for y in x]
    if isinstance(x, dict):
        return {k: (v if k == "tex" else _deep(v)) for k, v in x.items()}
    return x


def fallback_math(b: dict) -> dict:
    """数式組版（tex2mml の TeX 部分集合）で組めない式は、原文のまま等幅の囲みにする（式の内容は変えない）。
    文中の $…$ で組めないもの（通貨記号の $ など）は、$ を全角の＄で表示する。"""
    ok = _tex_ok
    if b["t"] != "math":
        b = _deep(b)
    if b["t"] == "math" and not ok(b["tex"]):
        return {"t": "pre", "text": b["tex"]}
    if b["t"] == "note":
        b["parts"] = [p if p["k"] != "math" or ok(p["tex"]) else {"k": "p", "text": p["tex"]} for p in b.get("parts", [])]
    return b


def to_html(d: dict, html: Path) -> dict:
    """pandoc で HTML（目次・内部リンク・数式は MathML・CSS 埋め込み）を作り、検査する。"""
    src = d["md"].read_text(encoding="utf-8")
    src = re.sub(r"^small:\s*(.*)$", r'<p class="small">\1</p>', src, flags=re.M)
    src = "\n".join(ln if ln.lstrip().startswith("$$") else literal_dollars(ln, "\\$") for ln in src.split("\n"))
    tmp = CACHE / "html_src" / (d["key"] + ".md")
    tmp.parent.mkdir(parents=True, exist_ok=True)
    tmp.write_text(src, encoding="utf-8")
    html.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["pandoc", str(tmp), "-f", "markdown-implicit_figures+pipe_tables", "-t", "html5", "-s", "--mathml",
           "--toc", "--toc-depth=2", "--embed-resources", "--css", str(CSS), "--metadata", f"title={d['title']}",
           "--metadata", "lang=ja", "-o", str(html)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    probs = []
    if r.returncode != 0:
        return {"file": html.name, "ok": False, "problems": [f"pandoc 失敗: {r.stderr[:300]}"]}
    t = html.read_text(encoding="utf-8")
    if "�" in t:
        probs.append("置換文字（文字化け）がある")
    if 'name="viewport"' not in t:
        probs.append("viewport が無い（スマートフォン表示）")
    links = len(re.findall(r'href="#', t))
    if d["toc"] and links == 0:
        probs.append("目次の内部リンクが無い")
    return {"file": html.name, "ok": not probs, "problems": probs, "internal_links": links}


def pdf_nav(pdf: Path) -> dict:
    from pypdf import PdfReader
    rd = PdfReader(str(pdf))
    outl = rd.outline
    def cnt(o):
        return sum(cnt(x) if isinstance(x, list) else 1 for x in o)
    links = 0
    for pg in rd.pages:
        for a in pg.get("/Annots") or []:
            if a.get_object().get("/Subtype") == "/Link":
                links += 1
    return {"outline_entries": cnt(outl), "link_annots": links}


def md_ids_ok(d: dict) -> list[str]:
    U = units()
    bad = sorted({x for x in UID.findall(d["md"].read_text(encoding="utf-8")) if x not in U})
    return [f"実在しない単位 ID {bad[:5]}"] if bad else []


def drop_trailing_blank(pdf: Path, header: str) -> int:
    """末尾の本文の無いページ（段落後の余白だけが次のページへ送られたもの）を取り除く。取り除いたページ数を返す。"""
    from pypdf import PdfReader, PdfWriter
    n = len(PdfReader(str(pdf)).pages)
    removed = 0
    while n - removed > 1:
        t = subprocess.run(["pdftotext", "-f", str(n - removed), "-l", str(n - removed), str(pdf), "-"],
                           capture_output=True, text=True).stdout
        body = re.sub(r"-\s*\d+\s*-", "", t.replace(header, "") if header else t).strip()
        if len(body) >= 3:
            break
        removed += 1
    if removed:
        w = PdfWriter(clone_from=str(pdf))
        for _ in range(removed):
            w.remove_page(len(w.pages) - 1)
        with open(pdf, "wb") as f:
            w.write(f)
    return removed


def build(d: dict, force: bool, pdf_on: bool) -> dict:
    blocks = blocks_of(d)
    fp = hashlib.sha256((json.dumps(blocks, ensure_ascii=False, sort_keys=True) + (HERE / "vendor_wlc/render.py").read_text()
                         + CSS.read_text() + Path(__file__).read_text() + str(pdf_on)).encode()).hexdigest()
    pdf = EXP / "pdf" / d["folder"] / f"{d['key']}.pdf"
    docx = EXP / "docx" / d["folder"] / f"{d['key']}.docx"
    html = EXP / "html" / d["folder"] / f"{d['key']}.html"
    fpp = CACHE / "fp" / f"{d['key']}.fp"
    if not force and fpp.exists() and fpp.read_text() == fp and html.exists() and (docx.exists() or not pdf_on):
        return {"name": d["key"], "skipped": True}
    res = {"name": d["key"], "skipped": False, "md": str(d["md"].relative_to(LEARN)), "md_problems": md_ids_ok(d)}
    if pdf_on:
        mp = render_all(mdparse.math_of(blocks), CACHE / "math")
        render.MISSING.clear()
        render.to_pdf(blocks, pdf, title=d["title"], header=d["header"], math_png=mp, toc=d["toc"])
        render.to_docx(blocks, docx, title=d["title"], math_png=mp)
        dropped = drop_trailing_blank(pdf, d["header"])
        res["pdf"] = render.check_pdf(pdf, d["expect"], render_dir=EXP / "_renders", render_pages=[1, 2] if d["toc"] else [1],
                                      header=d["header"])
        res["pdf"].update(pdf_nav(pdf))
        if dropped:
            res["pdf"]["note_trailing_blank_removed"] = dropped
        if d["toc"] and res["pdf"]["outline_entries"] == 0:
            res["pdf"]["ok"] = False
            res["pdf"]["problems"].append("しおり（目次）が無い")
        res["docx"] = render.check_docx(docx, d["expect"], n_images=len(mdparse.math_of(blocks)))
        if render.MISSING:
            res["pdf"]["ok"] = False
            res["pdf"]["problems"].append("どのフォントにも無い文字: " + " ".join(f"U+{ord(c):04X}" for c in sorted(render.MISSING)))
    res["html"] = to_html(d, html)
    fpp.parent.mkdir(parents=True, exist_ok=True)
    fpp.write_text(fp)
    return res


def index_html(all_docs: list[dict]) -> None:
    rows = {}
    for d in all_docs:
        rows.setdefault(d["folder"].split("/")[0], {}).setdefault(d["folder"], []).append(d)
    L = ['<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">',
         "<title>24社・50研究報告書 完全理解教材 索引</title><style>" + CSS.read_text(encoding="utf-8") + "</style></head><body>",
         "<h1>24社・50研究報告書　完全理解教材　索引</h1>", f"<p class=\"small\">{BASE}。教材・問題集・解答集は別文書。解答集は問題を解いてから開くこと。</p>"]
    for top in ("一般層", "設備層", "全体"):
        if top not in rows:
            continue
        L.append(f"<h2>{top}</h2><ul>")
        for folder, ds in sorted(rows[top].items()):
            label = folder.split("/", 1)[1] if "/" in folder else "層全体"
            links = " ／ ".join(
                f'<a href="{d["folder"]}/{d["key"]}.html">{d["key"].split("_", 1)[-1]}</a>'
                f' <small>(<a href="../pdf/{d["folder"]}/{d["key"]}.pdf">PDF</a>・<a href="../docx/{d["folder"]}/{d["key"]}.docx">Word</a>・'
                f'<a href="../md/{d["md"].relative_to(EXP / "md")}">MD</a>)</small>' for d in ds)
            L.append(f"<li><b>{label}</b>：{links}</li>")
        L.append("</ul>")
    L.append("</body></html>")
    (EXP / "html" / "index.html").write_text("\n".join(L), encoding="utf-8")


def main() -> int:
    only = next((set(a.split("=", 1)[1].split(",")) for a in sys.argv[1:] if a.startswith("--only=")), None)
    ds = docs(only, "--layers" in sys.argv, "--global" in sys.argv)
    rp = EXP / "品質検査.json"
    report = json.loads(rp.read_text(encoding="utf-8")) if rp.exists() else {}
    bad = 0
    for d in ds:
        r = build(d, "--force" in sys.argv, "--no-pdf" not in sys.argv)
        if r.get("skipped"):
            continue
        report[r["name"]] = r
        oks = [r[k]["ok"] for k in ("pdf", "docx", "html") if k in r] + [not r["md_problems"]]
        bad += not all(oks)
        probs = [p for k in ("pdf", "docx", "html") if k in r for p in r[k]["problems"]] + r["md_problems"]
        print(f"{r['name']}: " + (f"PDF {r['pdf']['pages']} 頁・しおり {r['pdf']['outline_entries']}・リンク {r['pdf']['link_annots']} " if "pdf" in r else "")
              + ("OK" if all(oks) else "問題: " + "; ".join(probs)[:400]))
    rp.parent.mkdir(parents=True, exist_ok=True)
    rp.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    alld = docs(None, True, True)
    index_html(alld)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
