"""RUN-ALL-E-04: value-chain role x company matrix (発注・資金・設計・製造・施工・所有・運転・保守・評価) for the core domain
(building HVAC / heat-source equipment incl. operation) and technology-business link classes (直接/間接/潜在/未確認/非関連).
Coding: P=reporting entity itself, S=consolidated subsidiary, A=equity-method affiliate/JV/minority investee, X=outside the group, ?=unconfirmed.
input_role_matrix.csv was coded by ALL-equipment-W7 from the cited claim IDs; input_claims_min.jsonl / input_sources.jsonl are ledger extracts
used to check that every cited ID resolves and to grade the evidence (readable primary vs other). Usage: python3 run.py"""
import csv, json, collections, pathlib
here = pathlib.Path(__file__).parent
rows = list(csv.DictReader(open(here/'input_role_matrix.csv', encoding='utf-8')))
S = {json.loads(l)['id']: json.loads(l) for l in open(here/'input_sources.jsonl', encoding='utf-8') if l.strip()}
C = {json.loads(l)['id']: json.loads(l) for l in open(here/'input_claims_min.jsonl', encoding='utf-8') if l.strip()}
ROLES = ['発注', '資金', '設計', '製造', '施工', '所有', '運転', '保守', '評価']
PRIMARY = {'securities_report', 'annual_securities_report', 'semiannual_report', 'statutory_filing', 'government', 'diet_record', 'academic_paper',
           'technical_report', 'patent', 'integrated_report', 'financial_results', 'corporate_history', 'company_esg_data'}
unresolved = []; grade = {}
for r in rows:
    ids = [x for x in r['evidence'].split(';') if x]
    ok = [i for i in ids if i in C]; unresolved += [i for i in ids if i not in C]
    prim = [i for i in ok if any((S.get(e['source_id']) or {}).get('kind') in PRIMARY and (S.get(e['source_id']) or {}).get('access_status') in ('full', 'partial') for e in C[i]['evidence'])]
    facts = [i for i in ok if C[i]['kind'] == 'fact']
    grade[r['company']] = {'n_ids': len(ids), 'n_primary_readable': len(prim), 'n_fact': len(facts)}
# role x company counts
role_counts = {ro: collections.Counter() for ro in ROLES}
for r in rows:
    for ro in ROLES:
        for code in r[ro].split(';'): role_counts[ro][code] += 1
# cluster x role: share of companies in which the reporting entity itself (P) holds the role
cl = collections.defaultdict(list)
for r in rows: cl[r['cluster']].append(r)
cluster_P = {c: {ro: round(sum('P' in r[ro].split(';') for r in rs) / len(rs), 2) for ro in ROLES} for c, rs in cl.items()}
cluster_group = {c: {ro: round(sum(any(x in r[ro].split(';') for x in ('P', 'S')) for r in rs) / len(rs), 2) for ro in ROLES} for c, rs in cl.items()}
# link classes
ORDER = {'直接': 4, '間接': 3, '潜在': 2, '未確認': 1, '非関連': 0}
links = collections.Counter((r['link_parent'], r['link_group']) for r in rows)
by_type = collections.defaultdict(lambda: collections.Counter())
for r in rows:
    t = r['parent_type'].split('(')[0]
    by_type[t]['n'] += 1
    by_type[t]['parent_direct'] += r['link_parent'] == '直接'
    by_type[t]['group_direct'] += r['link_group'] == '直接'
    by_type[t]['group_more_direct_than_parent'] += ORDER[r['link_group']] > ORDER[r['link_parent']]
# technical-judgement role held by the reporting entity (設計/施工/運転/保守 = P) vs parent direct link
tj = lambda r: any('P' in r[ro].split(';') for ro in ('設計', '施工', '運転', '保守'))
cross = collections.Counter((tj(r), r['link_parent'] == '直接') for r in rows)
# robustness: restrict to companies whose row is backed by >=2 readable primary-source claims
robust = [r for r in rows if grade[r['company']]['n_primary_readable'] >= 2]
cross_r = collections.Counter((tj(r), r['link_parent'] == '直接') for r in robust)
dc = lambda r: any('P' in r[ro].split(';') for ro in ('設計', '施工'))
own_only = lambda r: tj(r) and not dc(r)
cross_dc = collections.Counter((dc(r), r['link_parent'] == '直接') for r in rows)
exceptions = [r['company'] for r in rows if dc(r) != (r['link_parent'] == '直接')]
own_facility_only = [r['company'] for r in rows if own_only(r)]
unknown_share = round(sum(r[ro] == '?' for r in rows for ro in ROLES) / (len(rows) * len(ROLES)), 3)
out = {'unresolved_ids': unresolved, 'evidence_grade': grade, 'role_code_counts': {k: dict(v) for k, v in role_counts.items()},
       'cluster_share_entity_itself_P': cluster_P, 'cluster_share_group_P_or_S': cluster_group,
       'link_pairs_parent_group': {f'{a}->{b}': n for (a, b), n in links.items()}, 'by_parent_type': {k: dict(v) for k, v in by_type.items()},
       'tech_role_vs_parent_direct': {f'tech_role={a}|parent_direct={b}': n for (a, b), n in cross.items()},
       'tech_role_vs_parent_direct_robust_subset': {f'tech_role={a}|parent_direct={b}': n for (a, b), n in cross_r.items()}, 'n_robust_subset': len(robust),
       'share_unconfirmed_cells': unknown_share,
       'design_or_construction_P_vs_parent_direct': {f'dc_P={a}|parent_direct={b}': n for (a, b), n in cross_dc.items()},
       'exceptions_to_dc_rule': exceptions, 'operation_or_maintenance_P_without_design_construction': own_facility_only,
       'caution': 'link_parent=直接 is coded as revenue of the reporting entity from providing the technology to third parties; the dc_P cross-tab is a consistency check of the coding, not an independent test.'}
json.dump(out, open(here/'output.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(here/'output.txt', 'w', encoding='utf-8') as f:
    for k, v in out.items(): f.write(k + ' ' + json.dumps(v, ensure_ascii=False) + '\n')
print(open(here/'output.txt', encoding='utf-8').read())
