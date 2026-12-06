"""RUN-ALL-EF-02 (ALL-equipment-W7FIX): re-coded value-chain role matrix with a codebook (README), comparison of the role rule with
industry rules for the body's direct link, and an in-sample consistency check of M1' (H-ALL-E-01) against literature counts.
Codes: P body, S subsidiary, A affiliate/JV, X outside group, ? unconfirmed, O role exists but outside the building HVAC/heat-source
domain (power plants, steel processing bases, IT equipment, industrial refrigeration), Q body candidate (stated in plans only).
Usage: python3 run.py"""
import csv, json, collections, pathlib
here = pathlib.Path(__file__).parent
ROLES = ['発注', '資金', '設計', '製造', '施工', '所有', '運転', '保守', '評価']
def load(n): return list(csv.DictReader(open(here/n, encoding='utf-8')))
W7, EF = load('input_role_matrix_w7.csv'), load('input_role_matrix_ef.csv')
C = {json.loads(l)['id'] for l in open(here/'input_claims_min.jsonl', encoding='utf-8')}
LIT = {r['company']: int(r['hvac_2015_2025']) for r in load('input_lit_counts.csv') if r['hvac_2015_2025'].isdigit()}
codes = lambda r, ro: r[ro].split(';')
P = lambda r, ro, q=False: 'P' in codes(r, ro) or (q and 'Q' in codes(r, ro))
def variant(rows, exeo='直接', itochu_q=False):
    out = []
    for r in rows:
        r = dict(r)
        if r['company'] == 'EXEO': r['link_parent'] = exeo
        if r['company'] == 'ITOCHU' and itochu_q: r['link_parent'] = '直接'
        r['_q'] = itochu_q
        out.append(r)
    return out
RULES = {
 'role_rule(body P in design or construction)': lambda r: P(r, '設計', r.get('_q')) or P(r, '施工', r.get('_q')),
 'cluster_rule(GCN/HVC/EIC)': lambda r: r['cluster'] in ('GCN', 'HVC', 'EIC'),
 'industry_rule(construction + design office: GCN/HVC/EIC + MJD)': lambda r: r['cluster'] in ('GCN', 'HVC', 'EIC') or r['company'] == 'MJD',
}
def rule_table(rows):
    t = {}
    for name, f in RULES.items():
        exc = [r['company'] for r in rows if f(r) != (r['link_parent'] == '直接')]
        t[name] = {'exceptions': exc, 'n_exceptions': len(exc), 'unconfirmed_link_rows': [r['company'] for r in rows if r['link_parent'] == '未確認']}
    return t
out = {'unresolved_ids': sorted({i for r in EF for i in r['evidence'].split(';') if i and i not in C})}
out['W7_coding'] = rule_table(variant(W7, exeo='間接'))
out['EF_base(EXEO=直接 FY2015-17, ITOCHU=未確認)'] = rule_table(variant(EF))
out['EF_EXEO_latest_unconfirmed'] = rule_table(variant(EF, exeo='未確認'))
out['EF_ITOCHU_Q_as_P_and_direct'] = rule_table(variant(EF, itochu_q=True))
out['link_pairs_EF'] = dict(collections.Counter(f"{r['link_parent']}->{r['link_group']}" for r in EF))
tj = lambda r: any(P(r, ro) for ro in ('設計', '施工', '運転', '保守'))
dc = lambda r: P(r, '設計') or P(r, '施工')
out['own_facility_operation_or_maintenance_only_W7'] = [r['company'] for r in W7 if tj(r) and not dc(r)]
out['own_facility_operation_or_maintenance_only_EF'] = [r['company'] for r in EF if tj(r) and not dc(r)]
out['share_unconfirmed_cells_EF'] = round(sum(c == '?' for r in EF for ro in ROLES for c in codes(r, ro)) / sum(len(codes(r, ro)) for r in EF for ro in ROLES), 3)
out['out_of_domain_cells_EF'] = {r['company']: [ro for ro in ROLES if 'O' in codes(r, ro)] for r in EF if any('O' in codes(r, ro) for ro in ROLES)}
# M1' (H-ALL-E-01) in-sample consistency: predicted 'knowledge appears in body' vs J-STAGE hvac >= 5 (threshold of C-XE-015)
def m1(r, include_eval):
    a = P(r, '設計') or P(r, '施工') or P(r, '運転') or (P(r, '所有') and P(r, '評価'))
    return a or (include_eval and P(r, '評価'))
for label, ev in (('A_design_construct_operate_or_owner_measurement', False), ('B_A_plus_evaluation', True)):
    for mlabel, rows in (('W7', W7), ('EF', EF)):
        cells = collections.Counter(); exc = []
        for r in rows:
            n = LIT.get(r['company'])
            if n is None or r['company'] == 'MEC':  # MEC: substring count includes MJD; body <=5 (C-XE-006) -> not decidable
                continue
            pred, obs = m1(r, ev), n >= 5
            cells[(pred, obs)] += 1
            if pred != obs: exc.append(f"{r['company']}({n})")
        out[f'M1prime_{label}_{mlabel}'] = {'cells(pred|obs)': {f'{a}|{b}': k for (a, b), k in cells.items()}, 'mismatches': exc}
out['caution'] = 'In-sample: roles were coded after seeing the ledgers; link_parent=直接 overlaps with design/construction by definition. Consistency checks, not tests.'
json.dump(out, open(here/'output.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(here/'output.txt', 'w', encoding='utf-8') as f:
    for k, v in out.items(): f.write(k + ' ' + json.dumps(v, ensure_ascii=False) + '\n')
print(open(here/'output.txt', encoding='utf-8').read())
