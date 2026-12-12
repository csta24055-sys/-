#!/usr/bin/env python3
"""既存の docs と実データから docs/REPORT.md を機械的に組み立てる。"""
import json, re, collections, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
D = R / "docs"
spec = json.load(open(D / "exam_spec.json", encoding="utf-8"))
qs = json.load(open(R / "data/verbal.json", encoding="utf-8")) + json.load(open(R / "data/nonverbal.json", encoding="utf-8"))
names = {c["id"]: c["name"] for c in spec["categories"]}

def embed(fn):
    """見出しを2段下げ、先頭のH1を除いて取り込む。"""
    out = []
    for ln in (D / fn).read_text(encoding="utf-8").splitlines():
        if ln.startswith("# "):
            continue
        out.append(re.sub(r"^(#+) ", lambda m: "#" * (len(m.group(1)) + 1) + " ", ln))
    return "\n".join(out).strip()

cnt = collections.defaultdict(collections.Counter)
for q in qs:
    cnt[(q["section"], q["category"])][q["difficulty"]] += 1
rows = ["| 科目 | 分野 | 易 | 標準 | 難 | 計 |", "|---|---|--:|--:|--:|--:|"]
tot = collections.Counter()
for (sec, cat), c in sorted(cnt.items(), key=lambda x: (x[0][0] != "verbal", x[0][1])):
    rows.append(f"| {'言語' if sec == 'verbal' else '非言語'} | {names.get(cat, cat)} | {c['easy']} | {c['normal']} | {c['hard']} | {sum(c.values())} |")
    tot.update(c)
rows.append(f"| **合計** | | {tot['easy']} | {tot['normal']} | {tot['hard']} | {sum(tot.values())} |")

modes = ["| モード | 根拠の確度 | 科目 | 問数 | 制限時間 | 1問ごとの制限 |", "|---|---|---|--:|--:|---|"]
for m in spec["modes"]:
    for s in m["sections"]:
        modes.append(f"| {m['name']} | {m['confidence']} | {s['name']} | {s['question_count']} | {s['time_limit_sec'] // 60}分 | {'あり' if s.get('per_question_timer') else 'なし'} |")

usage = (D / "usage.md").read_text(encoding="utf-8").strip() if (D / "usage.md").exists() else "（集計中）"
parts = [
"# 関西電力 Webテスト対策 最終報告書（28卒・技術系総合職・建築系）",
"作成日 2026-12-12。本書は `docs/` の各資料と実データから `scripts/make_report.py` で組み立てたもの。",
"## 1. 結論",
"""- **公式に確認できた項目は0件**。以下はすべて就活サイトの体験談に基づく。
- 最も有力な形式は**企業独自形式の自宅受検Webテスト**（言語・非言語・性格、合計約1時間）＝複数証言あり（25〜27卒）。
- 言語と非言語の合計を約40分とみるのは、合計約1時間から性格約20分を引いた**推定**。問数・科目別時間・電卓可否・ボーダーは**不明**。
- 28卒および建築系に固有の証言はほぼ無い（25卒建築インターン1件のみ）。受検案内が届いたら、その記載を最優先すること。
- 対策の優先順位：(1) 主モードで時間配分に慣れる (2) 成績画面で弱い分野を分野別練習 (3) 形式違いに備えて代替モード（SPI型）も数回解く。""",
"## 2. 形式調査", embed("research_raw.md"),
"## 3. 模擬試験の仕様と仮定", "\n".join(modes),
f"- 電卓：{spec.get('calculator_assumption', '不明')}\n- 通過目安：{spec.get('passing_guideline', '不明')}",
embed("format_decision.md"),
"## 4. 問題データベース（実データ集計）", "\n".join(rows),
"非言語は `src/generators.js` によるプログラム生成（アプリ内で毎回新しい数値でも出題可能）。言語はAIによる書き下ろし。すべてオリジナルで、実際の試験問題の転載はない。",
"## 5. 問題品質検証結果", "### 5.1 機械検証", embed("verification_report.md"),
"### 5.2 抽出監査", embed("audit_report.md"),
"""### 5.3 非言語の文言点検（仕上げ）
全60出題パターン×3難易度＝180問を目視し、6件を修正（解説の途中式不足、重複表記、不自然な表現、マイナス記号の不統一など）。
`scripts/verify.py` に文言の機械検査（語句の連続反復、`undefined`/`NaN` の混入、空の選択肢・解説）を追加し、DB 200問・言語100問・ストレス11,000問で不合格0。""",
"## 6. アプリの使い方と既知の制限",
"""- `dist/index.html` をブラウザで開くだけで動く（スマホ・PC、外部通信なし）。詳細は `README.md`。
- 学習履歴は端末のブラウザ内（localStorage）に保存され、端末間では共有されない。移行は「JSONをコピー」→貼り付けインポートで行う。
- 既知の制限：長文は426〜471字で仕様（600〜900字）より短い／言語の未監査69問に軽微な不備が残る可能性／性格検査は模擬対象外／形式そのものが未確定。""",
"## 7. AI利用量および処理コスト", usage,
]
(D / "REPORT.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
print("docs/REPORT.md", len((D / "REPORT.md").read_text(encoding="utf-8").splitlines()), "行")
