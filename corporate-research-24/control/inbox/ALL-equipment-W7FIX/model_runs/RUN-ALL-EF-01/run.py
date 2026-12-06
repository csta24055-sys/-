"""RUN-ALL-E-01: company x variable / cluster x structure matrices from the equipment ledgers and
evidence-weighting sensitivity of validation verdicts for the main cross-company hypotheses.
Usage: python3 run.py   (reads input_*.jsonl in this directory; writes output_*.csv/json/txt)"""
import json, collections, csv, pathlib
here = pathlib.Path(__file__).parent
def rj(n): return [json.loads(l) for l in open(here/f'input_{n}.jsonl', encoding='utf-8') if l.strip()]
S = {s['id']: s for s in rj('sources')}; C = {c['id']: c for c in rj('claims')}; M = {m['id']: m for m in rj('metrics')}
H = {h['id']: h for h in rj('hypotheses')}; V = rj('validations'); K = rj('counterexamples')
CL = {'TEPCO':'PWR','KEPCO':'PWR','CHUBU':'PWR','JPOWER':'PWR','SOJITZ':'TRG','MARUBENI':'TRG','TOYOTA_TSUSHO':'TRG','SUMITOMO_CORP':'TRG','ITOCHU':'TRG',
      'KANEMATSU':'TRS','MISI':'TRS','TOBU_REAL_ESTATE':'RED','MEC':'RED','MJD':'RED','SHIMIZU':'GCN','KAJIMA':'GCN','TAISEI':'GCN','OBAYASHI':'GCN','TAKENAKA':'GCN',
      'TAKASAGO':'HVC','SHINRYO':'HVC','SANKI':'HVC','KANDENKO':'EIC','EXEO':'EIC'}
PRIMARY = {'securities_report','annual_securities_report','semiannual_report','extraordinary_report','statutory_filing','government','diet_record','court',
           'academic_paper','academic_conference','technical_report','patent','statistics','public_agency_registry','government_database','integrated_report',
           'financial_results','earnings_release','timely_disclosure','corporate_history','company_esg_data','financial_statement_summary','mid_term_plan'}
INDEX = {'academic_index','bibliographic_database','document_index','market_data_aggregator','recruitment_platform','company_technical_report_index'}
def readable(sid):
    s = S.get(sid) or {}
    return s.get('access_status') in ('full', 'partial')
def is_primary(sid):
    s = S.get(sid) or {}
    return readable(sid) and s.get('kind') in PRIMARY
def indep_original(sid, w):
    s = S.get(sid) or {}
    return readable(sid) and not s.get('duplicate_of') and (w or {}).get('independence') is not None and (w or {}).get('independence', 0) >= 2
# ---------- 1. company x variable matrix ----------
tagset = ['hvac_air', 'thermal', 'energy', 'wlc', 'people_roles', 'connections']
rows = []
for co, cl in CL.items():
    src = [s for s in S.values() if co in (s.get('company_ids') or [])]
    eqsrc = set()
    cls = [c for c in C.values() if c['company_id'] == co]
    for c in cls:
        for e in c['evidence']: eqsrc.add(e['source_id'])
    srcs = [S[x] for x in eqsrc if x in S]
    fams = {s.get('origin_family') for s in srcs if not s.get('duplicate_of')}
    hyps = [h for h in H.values() if co in (h.get('company_ids') or [])]
    vs = [v for v in V if v['hypothesis_id'] in {h['id'] for h in hyps if len(h.get('company_ids') or []) <= 3}]
    vc = collections.Counter(v.get('verdict') for v in vs)
    tagc = collections.Counter(t for c in cls for t in c['tags'])
    r = {'company': co, 'cluster': cl, 'sources_cited': len(srcs), 'origin_families': len(fams),
         'share_readable': round(sum(readable(s['id']) for s in srcs) / max(1, len(srcs)), 2),
         'share_primary': round(sum(is_primary(s['id']) for s in srcs) / max(1, len(srcs)), 2),
         'share_index_or_meta': round(sum((s.get('kind') in INDEX) or s.get('access_status') in ('metadata_only','not_retrieved') for s in srcs) / max(1, len(srcs)), 2),
         'claims': len(cls), 'fact_share': round(sum(c['kind'] == 'fact' for c in cls) / max(1, len(cls)), 2)}
    for t in tagset: r['tag_' + t] = tagc.get(t, 0)
    for k in ('supports', 'mixed', 'contradicts', 'inconclusive'): r['v_' + k] = vc.get(k, 0)
    r['k_against_company_hyps'] = sum(1 for k in K if k.get('hypothesis_id') in {h['id'] for h in hyps if len(h.get('company_ids') or []) <= 3})
    rows.append(r)
with open(here/'output_company_matrix.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
# cluster aggregation
cagg = collections.defaultdict(lambda: collections.Counter())
for r in rows:
    for k, v in r.items():
        if isinstance(v, (int, float)) and not isinstance(v, bool): cagg[r['cluster']][k] += v
    cagg[r['cluster']]['n_companies'] += 1
clus = {}
for cl, c in cagg.items():
    n = c['n_companies']
    clus[cl] = {'n_companies': n, 'claims': c['claims'], 'tag_hvac_air_per_company': round(c['tag_hvac_air'] / n, 1), 'tag_thermal_per_company': round(c['tag_thermal'] / n, 1),
                'tag_energy_per_company': round(c['tag_energy'] / n, 1), 'tag_wlc_per_company': round(c['tag_wlc'] / n, 1), 'tag_people_roles_per_company': round(c['tag_people_roles'] / n, 1),
                'mean_share_primary': round(c['share_primary'] / n, 2), 'mean_share_index_or_meta': round(c['share_index_or_meta'] / n, 2),
                'verdicts_company_hyps': {k: c['v_' + k] for k in ('supports', 'mixed', 'contradicts', 'inconclusive')}}
# ---------- 2. weighting sensitivity for main hypotheses ----------
TARGET = ['H-XE-01', 'H-XE-02', 'H-XE-03', 'H-XE-04', 'H-XE-05', 'H-PWR-E-12', 'H-PWR-E-05', 'H-PWR-E-08', 'H-EIC-E-09', 'H-EIC-E-11', 'H-HVC-E-01',
          'H-TRG-E-10', 'H-TRS-E-009', 'H-RED-E-09', 'H-GCN-E-09', 'H-TRG-E-09', 'H-TRG-E-11', 'H-HVC-E-05', 'H-GCN-E-01']
SCORE = {'supports': 1.0, 'mixed': 0.5, 'contradicts': 0.0}
def ref_evidence(ref):
    if ref in C: return [(e['source_id'], e.get('weights') or {}, e.get('relation', 'support')) for e in C[ref]['evidence']]
    if ref in M: return [(M[ref]['source_id'], {}, 'support')]
    if ref in S: return [(ref, {}, 'support')]
    return []
def vmeta(v):
    ev = [x for r in (v.get('data_refs') or []) for x in ref_evidence(r)]
    return {'n_ev': len(ev), 'any_indep': any(indep_original(s, w) for s, w, _ in ev),
            'any_primary': any(is_primary(s) for s, _, _ in ev),
            'all_unreadable': bool(ev) and all(not readable(s) for s, _, _ in ev),
            'w': (sum(((w.get('reliability') or 0) * (w.get('independence') or 0)) / 9 for s, w, _ in ev if w) / max(1, sum(1 for _, w, _ in ev if w))) if any(w for _, w, _ in ev) else None}
schemes = {
 'S0_all': lambda v, m: True,
 'S1_out_of_sample': lambda v, m: v.get('is_out_of_sample') is True,
 'S2_indep_original_refs': lambda v, m: m['any_indep'],
 'S3_primary_readable_refs': lambda v, m: m['any_primary'],
 'S5_excl_unreadable_only': lambda v, m: not m['all_unreadable'],
}
sens = {}
for hid in TARGET:
    vs = [v for v in V if v['hypothesis_id'] == hid]
    res = {}
    for name, f in schemes.items():
        sel = [v for v in vs if f(v, vmeta(v)) and v.get('verdict') in SCORE]
        res[name] = {'n': len(sel), 'support_ratio': round(sum(SCORE[v['verdict']] for v in sel) / len(sel), 2) if sel else None}
    # S4: weighted by mean reliability x independence of referenced evidence
    num = den = 0.0
    for v in vs:
        if v.get('verdict') not in SCORE: continue
        m = vmeta(v); wt = m['w'] if m['w'] is not None else 0.5
        num += wt * SCORE[v['verdict']]; den += wt
    res['S4_weighted_rel_x_indep'] = {'n': sum(1 for v in vs if v.get('verdict') in SCORE), 'support_ratio': round(num / den, 2) if den else None}
    res['inconclusive_n'] = sum(1 for v in vs if v.get('verdict') == 'inconclusive')
    res['k_total'] = sum(1 for k in K if k.get('hypothesis_id') == hid)
    ratios = [x['support_ratio'] for k, x in res.items() if isinstance(x, dict) and x.get('support_ratio') is not None]
    res['direction_stable'] = (all(r >= 0.5 for r in ratios) or all(r < 0.5 for r in ratios)) if ratios else None
    res['range'] = [min(ratios), max(ratios)] if ratios else None
    sens[hid] = res
# ---------- 3. hypothesis status overview ----------
st = collections.Counter(h['status'] for h in H.values())
superseded_by = collections.defaultdict(list)
for h in H.values():
    if h.get('supersedes'): superseded_by[h['supersedes']].append(h['id'])
vv = collections.Counter(v.get('verdict') for v in V)
oos = collections.Counter((v.get('verdict'), bool(v.get('is_out_of_sample'))) for v in V)
kst = collections.Counter(k['status'] for k in K)
out = {'cluster_matrix': clus, 'sensitivity': sens, 'hypothesis_status': dict(st), 'validation_verdicts': dict(vv),
       'validation_verdicts_oos': {f'{a}|oos={b}': n for (a, b), n in oos.items()}, 'counterexample_status': dict(kst),
       'n_hypotheses_with_revisions': len(superseded_by), 'n_validations': len(V)}
json.dump(out, open(here/'output.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(here/'output.txt', 'w', encoding='utf-8') as f:
    f.write('hypothesis_status ' + json.dumps(dict(st), ensure_ascii=False) + '\n')
    f.write('validation_verdicts ' + json.dumps(dict(vv)) + '\n')
    f.write('counterexample_status ' + json.dumps(dict(kst)) + '\n')
    for cl, d in clus.items(): f.write(f'{cl} ' + json.dumps(d, ensure_ascii=False) + '\n')
    for h, d in sens.items(): f.write(f'{h} ' + json.dumps(d, ensure_ascii=False) + '\n')
print(open(here/'output.txt', encoding='utf-8').read())
