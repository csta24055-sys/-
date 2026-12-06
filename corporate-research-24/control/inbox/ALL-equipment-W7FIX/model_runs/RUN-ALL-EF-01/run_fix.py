"""RUN-ALL-EF-01 supplementary analysis (ALL-equipment-W7FIX) on the re-taken snapshot.
(1) weighting sensitivity incl. S6 = validators other than the company's own task (cross-company tasks only), with and without the
integration's own V-ALL-E-* records; flags schemes identical to S0. (2) self-application count for H-XE-01. (3) rejected / untestable
hypotheses. (4) contradicting verdicts on company-specific hypotheses by cluster x theme (keyword coding; crude). (5) equipment-layer
correction claims (*-EF-*) absent from the W7 snapshot.  Usage: python3 run_fix.py"""
import json, collections, pathlib
here = pathlib.Path(__file__).parent
exec(open(here/'run.py', encoding='utf-8').read().split('# ---------- 1. company x variable matrix ----------')[0])  # helpers S,C,M,H,V,K,CL,readable,... from run.py
HT = {json.loads(l)['id']: json.loads(l) for l in open(here/'input_hyp_text.jsonl', encoding='utf-8')}
SCORE = {'supports': 1.0, 'mixed': 0.5, 'contradicts': 0.0}
def ref_evidence(ref):
    if ref in C: return [(e['source_id'], e.get('weights') or {}) for e in C[ref]['evidence']]
    if ref in M: return [(M[ref]['source_id'], {})]
    if ref in S: return [(ref, {})]
    return []
def own_task(v, hid):
    pt = v.get('provenance_task') or ''
    co = pt.split('-')[0]
    return co in CL and co in (HT.get(hid, {}).get('company_ids') or [])
def schemes(v):
    ev = [x for r in (v.get('data_refs') or []) for x in ref_evidence(r)]
    return {'S0_all': True, 'S1_out_of_sample': v.get('is_out_of_sample') is True,
            'S2_indep_original_refs': any(indep_original(s, w) for s, w in ev), 'S3_primary_readable_refs': any(is_primary(s) for s, _ in ev),
            'S5_excl_unreadable_only': not (bool(ev) and all(not readable(s) for s, _ in ev)), 'S6_not_own_company_task': None}
TARGET = ['H-XE-01', 'H-XE-02', 'H-XE-03', 'H-XE-04', 'H-XE-05', 'H-EIC-E-11', 'H-TRS-E-009']
out = {}
for label, excl_all in (('excluding_V-ALL-E', True), ('all_records', False)):
    res = {}
    for hid in TARGET:
        vs = [v for v in V if v['hypothesis_id'] == hid and v.get('verdict') in SCORE and not (excl_all and v['id'].startswith('V-ALL-E-'))]
        r = {}
        for name in ('S0_all', 'S1_out_of_sample', 'S2_indep_original_refs', 'S3_primary_readable_refs', 'S5_excl_unreadable_only', 'S6_not_own_company_task'):
            sel = [v for v in vs if (not own_task(v, hid)) if name == 'S6_not_own_company_task'] if name == 'S6_not_own_company_task' else [v for v in vs if schemes(v)[name]]
            r[name] = {'n': len(sel), 'ratio': round(sum(SCORE[v['verdict']] for v in sel) / len(sel), 2) if sel else None}
        r['identical_to_S0'] = [k for k in r if k != 'S0_all' and r[k] == r['S0_all']]
        r['n_own_company_task'] = sum(own_task(v, hid) for v in vs)
        res[hid] = r
    out[label] = res
# (2) H-XE-01 validators
xe01 = [v for v in V if v['hypothesis_id'] == 'H-XE-01']
out['H-XE-01_validators'] = [{'id': v['id'], 'task': v.get('provenance_task'), 'verdict': v.get('verdict'), 'own_company_task': own_task(v, 'H-XE-01')} for v in xe01]
# (3) rejected / untestable
out['rejected_untestable'] = [{'id': h['id'], 'status': h['status'], 'statement': (h['statement'] or '')[:110], 'superseded_by': [x['id'] for x in HT.values() if x.get('supersedes') == h['id']]} for h in HT.values() if h['status'] in ('rejected', 'untestable')]
# (4) contradicting verdicts on company-specific hypotheses (<=3 companies) by cluster x theme
THEMES = [('margin', ('利益率', '採算', '受注', '繰越', '価格', '損失')), ('carbon', ('Scope', 'スコープ', '排出', 'CO2', 'GHG', 'カテゴリ')),
          ('knowledge', ('文献', '論文', 'J-STAGE', '研究開発', '特許', '学会')), ('anchor_customer', ('アンカー', 'グループ向け', '親会社向け', '顧客')),
          ('org_role', ('子会社', '本体', '役割', '組織', '持分', '資本', '人材', '部門')), ('operation', ('保守', '運用', 'エネルギーサービス', '熱供給', 'ES'))]
def theme(t):
    for name, kws in THEMES:
        if any(k in t for k in kws): return name
    return 'other'
tab = collections.Counter(); lst = collections.defaultdict(list)
for v in V:
    h = HT.get(v['hypothesis_id'])
    if not h or v.get('verdict') != 'contradicts' or len(h.get('company_ids') or []) > 3: continue
    cl = CL.get((h['company_ids'] or ['?'])[0], '?'); th = theme(h['statement'] or '')
    tab[(cl, th)] += 1; lst[(cl, th)].append(v['hypothesis_id'])
out['contradicts_company_specific_by_cluster_theme'] = {f'{a}|{b}': n for (a, b), n in sorted(tab.items())}
out['contradicts_examples'] = {f'{a}|{b}': sorted(set(x))[:6] for (a, b), x in sorted(lst.items())}
# (5) corrections missing from the W7 snapshot
cc = [json.loads(l) for l in open(here/'input_correction_claims.jsonl', encoding='utf-8')]
out['correction_claims_total'] = len(cc); out['correction_claims_not_in_w7_snapshot'] = sorted(c['id'] for c in cc if not c['in_w7_snapshot'])
json.dump(out, open(here/'output_fix.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(here/'output_fix.txt', 'w', encoding='utf-8') as f:
    for k, v in out.items(): f.write(k + ' ' + json.dumps(v, ensure_ascii=False) + '\n')
print(open(here/'output_fix.txt', encoding='utf-8').read()[:6000])
