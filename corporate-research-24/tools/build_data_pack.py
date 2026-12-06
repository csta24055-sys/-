"""Build per-layer cross-company data packs for integration (re-analysis of canonical ledgers).

Writes shared/models/data_pack_<layer>.md and .json: per company coverage (sources by kind/access,
reviews by coverage, claims by kind/area tag, contradicting evidence), hypotheses by status, validation
verdicts, transfers in/out, counterexamples, identity status, market summary, and the full metric list.
The integration writers re-analyse these alongside the ledgers instead of summarising 24 reports.
Usage: python3 tools/build_data_pack.py
"""
from pathlib import Path
import collections, csv, json, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, KINDS, read_jsonl, load_json, layer_of_id

C = collections.Counter
led = {k: read_jsonl(ROOT / p)[0] for k, (p, _) in KINDS.items()}
comps = load_json('config/companies.json')
clusters = load_json('config/clusters.json')['clusters']
cl_of = {m: k for k, v in clusters.items() for m in v['members']}
market = {r['company_id']: r for r in csv.DictReader(open(ROOT / 'evidence/model_runs/RUN-CORE-MARKET-001/summary.csv', encoding='utf-8'))}
src = {s['id']: s for s in led['sources']}
for layer in ('general', 'equipment'):
    pack = {'layer': layer, 'companies': {}}
    lines = [f'# データパック｜{layer}｜正本台帳からの横断集計（自動生成）', '',
             '統合報告書作成者は本表と正本台帳を再解析に用いる。件数は品質の代理ではない。', '',
             '| 社 | クラスタ | 法人同定 | 資料(独立原典) | 全文/部分査読 | 主張(事実/推論) | 反証付主張 | 数値 | 仮説(状態) | 検証(判定) | 転用 in/out | 反例 |', '|---|---|---|---|---|---|---|---|---|---|---|---|']
    for c in comps:
        cid = c['id']
        cl = [x for x in led['claims'] if x['company_id'] == cid and x['layer'] == layer]
        sids = {e['source_id'] for x in cl for e in x['evidence'] if isinstance(e, dict)}
        ss = [src[s] for s in sids if s in src]
        rv = [r for r in led['reviews'] if r['source_id'] in sids]
        hy = [h for h in led['hypotheses'] if cid in (h.get('company_ids') or []) and h['layer'] == layer]
        hid = {h['id'] for h in hy}
        va = [v for v in led['validations'] if v['hypothesis_id'] in hid]
        xi = [x for x in led['transfers'] if x.get('destination') == cid and x['hypothesis_id'] in {h['id'] for h in led['hypotheses'] if h['layer'] == layer}]
        xo = [x for x in led['transfers'] if x.get('origin') == cid and x['hypothesis_id'] in {h['id'] for h in led['hypotheses'] if h['layer'] == layer}]
        ke = [k for k in led['counterexamples'] if cid in (k.get('affected_companies') or []) and (k.get('hypothesis_id') in hid or not k.get('hypothesis_id'))]
        me = [m for m in led['metrics'] if m['company_id'] == cid and layer_of_id(m['id']) in (layer, 'shared')]
        ident = json.loads((ROOT / f'companies/{cid}/identity.json').read_text(encoding='utf-8'))
        d = {'cluster': cl_of.get(cid), 'identity_status': ident.get('status'), 'legal_name': ident.get('legal_name'),
             'listed': ident.get('listed'), 'sources': len(ss), 'distinct_originals': sum(1 for s in ss if not s.get('duplicate_of')),
             'sources_by_kind': dict(C(s.get('kind') for s in ss)), 'access': dict(C(s['access_status'] for s in ss)),
             'reviews_by_coverage': dict(C(r['coverage'] for r in rv)), 'claims': len(cl), 'claims_by_kind': dict(C(x['kind'] for x in cl)),
             'claims_contradicted': sum(1 for x in cl if any(e.get('relation') == 'contradict' for e in x['evidence'] if isinstance(e, dict))),
             'hypotheses_by_status': dict(C(h['status'] for h in hy)), 'validations_by_verdict': dict(C(v.get('verdict') for v in va)),
             'transfers_in': len(xi), 'transfers_out': len(xo), 'counterexamples': [k['id'] for k in ke],
             'market': {k: market[cid][k] for k in ('ticker', 'role', 'first_month', 'first_close', 'last_close', 'max_drawdown', 'mdd_trough')} if cid in market else None,
             'hypotheses': [{'id': h['id'], 'status': h['status'], 'statement': h['statement'][:200]} for h in hy],
             'metrics': [{'id': m['id'], 'metric': m['metric'], 'period': m['period'], 'value': m['value'], 'unit': m['unit'], 'scope': m.get('scope')} for m in me]}
        pack['companies'][cid] = d
        lines.append(f'| {cid} | {d["cluster"]} | {d["identity_status"]} | {d["sources"]}({d["distinct_originals"]}) | '
                     f'{d["reviews_by_coverage"].get("full", 0)}/{d["reviews_by_coverage"].get("partial", 0)} | {d["claims"]}({d["claims_by_kind"].get("fact", 0)}/{d["claims_by_kind"].get("inference", 0) + d["claims_by_kind"].get("interpretation", 0)}) | '
                     f'{d["claims_contradicted"]} | {len(me)} | {d["hypotheses_by_status"]} | {d["validations_by_verdict"]} | {d["transfers_in"]}/{d["transfers_out"]} | {len(ke)} |')
    lines += ['', '## 全仮説一覧（層内）', '', '| ID | 企業 | 状態 | 版 | 置換元 | 主張 |', '|---|---|---|---|---|---|']
    for h in led['hypotheses']:
        if h['layer'] == layer:
            lines.append(f'| {h["id"]} | {",".join(h.get("company_ids") or [])} | {h["status"]} | {h.get("version")} | {h.get("supersedes") or ""} | {h["statement"][:160].replace("|", "／")} |')
    (ROOT / f'shared/models/data_pack_{layer}.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    (ROOT / f'shared/models/data_pack_{layer}.json').write_text(json.dumps(pack, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(layer, 'companies', len(pack['companies']))
