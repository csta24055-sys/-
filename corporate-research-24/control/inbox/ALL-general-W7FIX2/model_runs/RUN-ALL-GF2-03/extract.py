"""RUN-ALL-GF2-03 抽出スクリプト（RUN-ALL-GF-03の訂正版、AUD-ALL-GEN-R-03）：正本台帳から input/hypotheses.csv・validations.csv・ref_sources.csv・sources.csv を再生成する。
使い方: python3 extract.py [--root <ルート>]
規則: 仮説は layer=general。検証はその仮説に対するもの全件。data_refs の主張IDは evidence の各要素（source_id と重み reliability/independence/directness）に、
指標IDは source_id（重みなし）に解決する。モデルランID等は解決しない。"""
import json, csv, argparse
from pathlib import Path
ap = argparse.ArgumentParser(); ap.add_argument('--root'); ap.add_argument('--extra', nargs='*', default=[]); a = ap.parse_args()
import re
here = Path(__file__).resolve().parent
root = Path(a.root) if a.root else next(p for p in here.parents if (p / 'evidence/validations.jsonl').is_file())
def jl(n): return [json.loads(l) for l in open(root / 'evidence' / n, encoding='utf-8') if l.strip()]
H = [h for h in jl('hypotheses.jsonl') if h.get('layer') == 'general']; hid = {h['id'] for h in H}
VALL = jl('validations.jsonl') + [json.loads(l) for x in a.extra for l in open(x, encoding='utf-8') if l.strip()]
V = [v for v in VALL if v.get('hypothesis_id') in hid]
# 訂正の対（AUD-ALL-GEN-R-03：訂正記録と原記録の二重計上を防ぐ）。出所は (1) shared/record_corrections.md の表で、
# 1列目（誤りのある記録）と3列目（訂正記録）に現れるV-ID、(2) 検証記録の method 冒頭の「corrects V-…」。仮説IDが同じ対だけを採る。
VID = re.compile(r'V-[A-Z0-9_]+-[A-Z0-9]+-\d{3}')
byid = {v['id']: v for v in V}; pairs = []
for line in open(root / 'shared' / 'record_corrections.md', encoding='utf-8'):
    cols = [c.strip() for c in line.strip().strip('|').split('|')]
    if len(cols) >= 3 and line.startswith('|'):
        for o in VID.findall(cols[0]):
            for c in VID.findall(cols[2]): pairs.append((o, c, 'record_corrections.md'))
for v in V:
    m = re.match(r'\s*corrects\s+((?:V-[A-Z0-9_]+-[A-Z0-9]+-\d{3}[、,\s]*)+)', v.get('method') or '')
    if m:
        for o in VID.findall(m.group(1)): pairs.append((o, v['id'], 'method'))
nxt = {}
for o, c, src in pairs:
    if o in byid and c in byid and byid[o]['hypothesis_id'] == byid[c]['hypothesis_id'] and o != c: nxt.setdefault(o, (c, src))
def final(o):
    seen = {o}
    while o in nxt and nxt[o][0] not in seen: o = nxt[o][0]; seen.add(o)
    return o
correctors = {c for c, _ in nxt.values()}
orig = sorted(o for o in nxt if o not in correctors)   # 連鎖の起点（訂正記録でない原記録）
used = {}; corr_rows = []
for o in orig:
    f = final(o)
    dup = f in used; used.setdefault(f, o)
    corr_rows.append([o, f, byid[o]['hypothesis_id'], byid[o].get('verdict') or '', '' if dup else (byid[f].get('verdict') or ''), 'drop_duplicate' if dup else nxt[o][1]])
C = {c['id']: c for c in jl('claims.jsonl')}; M = {m['id']: m for m in jl('metrics.jsonl')}; S = jl('sources.jsonl')
(here / 'input').mkdir(exist_ok=True)
def dump(name, fields, recs):
    with open(here / 'input' / name, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(fields); w.writerows(recs)
dump('hypotheses.csv', ['id', 'status', 'provenance_task'], [[h['id'], h.get('status'), h.get('provenance_task')] for h in H])
dump('validations.csv', ['id', 'hypothesis_id', 'verdict', 'is_out_of_sample', 'provenance_task', 'data_refs', 'is_correction'],
     [[v['id'], v['hypothesis_id'], v.get('verdict') or '', v.get('is_out_of_sample'), v.get('provenance_task'), ';'.join(v.get('data_refs') or []), int(v['id'] in correctors)] for v in V])
dump('verdict_corrections.csv', ['original_v', 'corrected_by', 'hypothesis_id', 'verdict_original', 'verdict_corrected', 'reason'], corr_rows)
refs = sorted({r for v in V for r in (v.get('data_refs') or [])}); out = []
for r in refs:
    if r in C:
        for e in C[r].get('evidence') or []:
            w = e.get('weights') or {}
            out.append([r, e.get('source_id'), w.get('reliability', ''), w.get('independence', ''), w.get('directness', '')])
    elif r in M: out.append([r, M[r].get('source_id'), '', '', ''])
dump('ref_sources.csv', ['ref', 'source_id', 'w_reliability', 'w_independence', 'w_directness'], out)
dump('sources.csv', ['id', 'kind', 'access_status', 'origin_family', 'duplicate_of', 'publisher'],
     [[s['id'], s.get('kind'), s.get('access_status'), s.get('origin_family') or '', s.get('duplicate_of') or '', s.get('publisher') or ''] for s in S])
print('H', len(H), 'V', len(V), 'correction_records', len(correctors), 'originals_corrected', len(corr_rows), 'refs', len(refs), 'ref_rows', len(out))
