"""RUN-ALL-GF-03 抽出スクリプト：正本台帳から input/hypotheses.csv・validations.csv・ref_sources.csv・sources.csv を再生成する。
使い方: python3 extract.py [--root <ルート>]
規則: 仮説は layer=general。検証はその仮説に対するもの全件。data_refs の主張IDは evidence の各要素（source_id と重み reliability/independence/directness）に、
指標IDは source_id（重みなし）に解決する。モデルランID等は解決しない。"""
import json, csv, argparse
from pathlib import Path
ap = argparse.ArgumentParser(); ap.add_argument('--root'); a = ap.parse_args()
here = Path(__file__).resolve().parent
root = Path(a.root) if a.root else next(p for p in here.parents if (p / 'evidence/validations.jsonl').is_file())
def jl(n): return [json.loads(l) for l in open(root / 'evidence' / n, encoding='utf-8') if l.strip()]
H = [h for h in jl('hypotheses.jsonl') if h.get('layer') == 'general']; hid = {h['id'] for h in H}
V = [v for v in jl('validations.jsonl') if v.get('hypothesis_id') in hid]
C = {c['id']: c for c in jl('claims.jsonl')}; M = {m['id']: m for m in jl('metrics.jsonl')}; S = jl('sources.jsonl')
(here / 'input').mkdir(exist_ok=True)
def dump(name, fields, recs):
    with open(here / 'input' / name, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(fields); w.writerows(recs)
dump('hypotheses.csv', ['id', 'status', 'provenance_task'], [[h['id'], h.get('status'), h.get('provenance_task')] for h in H])
dump('validations.csv', ['id', 'hypothesis_id', 'verdict', 'is_out_of_sample', 'provenance_task', 'data_refs'],
     [[v['id'], v['hypothesis_id'], v.get('verdict') or '', v.get('is_out_of_sample'), v.get('provenance_task'), ';'.join(v.get('data_refs') or [])] for v in V])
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
print('H', len(H), 'V', len(V), 'refs', len(refs), 'ref_rows', len(out))
