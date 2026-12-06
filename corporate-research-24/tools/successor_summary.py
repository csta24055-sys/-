"""Coordinator-only: aggregate the independent successor-version checks (W7S) of one layer into
shared/models/<layer>_successor_check.md (the per-report records are audit/findings/<layer>_<CID>_successor.md and the
blocks inserted by tools/insert_successor_check.py). Content is taken verbatim from the merged W7S outputs (succ.json);
this tool adds counts and the issue status from audit/issues.csv only.
Usage: python3 tools/successor_summary.py general|equipment
"""
from pathlib import Path
import collections, json, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, csvrows

layer = sys.argv[1]
merged = {json.loads(l)['task_id'] for l in (ROOT / 'control/merge_log.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()}
rows, tasks = [], []
for p in sorted((ROOT / 'control/inbox').glob(f'XFER-{layer}-W7S*/succ.json')):
    t = p.parent.name
    if t not in merged:
        continue
    tasks.append(t)
    for r in json.loads(p.read_text(encoding='utf-8')):
        rows.append(dict(r, task=t))
order = {r['company_id']: int(Path(r['path']).stem.split('_')[0]) for r in csvrows('registry/reports.csv') if r['layer'] == layer}
rows.sort(key=lambda r: (order.get(r['company_id'], 99), r['old_id']))
cnt = collections.Counter(r['impact'] for r in rows)
iss = [i for i in csvrows('audit/issues.csv') if f'-{layer[:3].upper()}-' in i['id'] and '-S-' in i['id']]
lab = {'none': '影響なし', 'qualify': '限定（読み替え）', 'conclusion': '結論に影響'}
L = [f'# 後継版確認の集約｜{layer}',
     '',
     f'統括が独立確認タスク（{", ".join(tasks)}）の出力 succ.json を集約した（`tools/successor_summary.py`）。判定と注記は確認担当の記載をそのまま転記した。',
     '各報告への注記は、報告の「仮説・検証・反例」節末尾の後継版確認ブロックと `audit/findings/' + layer + '_<CID>_successor.md` にある。',
     '',
     '## 背景',
     '',
     '一部の個別報告は、執筆後に改訂（supersede）された仮説の旧版を、後継版と併記せずに引用していた。改訂したのは、他社の報告執筆、独立検証（W6V）、統合タスクである。docs/02 は、依存する報告を差分について再確認するよう求めている。',
     'このため本文の執筆に関わらない独立担当（W7S）が、旧版と後継版の差分と本文の依存箇所を報告ごとに確認した（control/plan.md §5h）。',
     '',
     '## 集計',
     '',
     f'- 確認した対：{len(rows)}（報告 {len({r["company_id"] for r in rows})} 本）',
     f'- 影響なし {cnt["none"]}・限定 {cnt["qualify"]}・結論に影響 {cnt["conclusion"]}',
     '- 結論に影響する対は監査指摘（major）として修正担当に戻した。修正後、その修正を独立に再検証する（W7FIX2、`audit/findings/' + layer + '_<CID>_fixlog2.md`、`audit/reviews/' + layer + '_<CID>_recheck2.md`）。',
     '',
     '## 結論に影響する対の指摘と状態',
     '']
if iss:
    L += ['| 指摘 | 対象 | 状態 | 再検証 |', '|---|---|---|---|']
    L += [f'| {i["id"]} | {i["target"].split(" ")[0]} | {i["status"]} | {(i["recheck"] or "未了")[:80]} |' for i in iss]
else:
    L.append('なし')
L += ['', '## 全対の一覧', '', '| 報告 | 引用された旧版 | 後継版 | 影響 | 本文の箇所 | 注記（確認担当） | 確認タスク |', '|---|---|---|---|---|---|---|']
for r in rows:
    note = str(r.get('note', '')).replace('|', '／').replace('\n', ' ')
    sec = str(r.get('section', '')).replace('|', '／').replace('\n', ' ')
    L.append(f'| {r["company_id"]} | {r["old_id"]} | {" → ".join(r.get("successors") or [])} | {lab.get(r["impact"], r["impact"])} | {sec} | {note} | {r["task"]} |')
out = ROOT / f'shared/models/{layer}_successor_check.md'
out.write_text('\n'.join(L) + '\n', encoding='utf-8')
print(json.dumps({'pairs': len(rows), **cnt, 'issues': len(iss), 'out': str(out.relative_to(ROOT))}, ensure_ascii=False))
