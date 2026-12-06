"""RUN-ALL-EF-02 extraction (ALL-equipment-W7FIX): rebuild inputs from canonical files.
- input_role_matrix_w7.csv: copy of evidence/model_runs/RUN-ALL-E-04/input_role_matrix.csv (W7 coding)
- input_role_matrix_ef.csv: W7 coding with the documented recodes in input_recodes.csv applied (old value asserted)
- input_lit_counts.csv: J-STAGE 2015-2025 'hvac' counts per study company from evidence/model_runs/RUN-XE-02 (source of C-XE-006)
- input_claims_min.jsonl: id/company/kind of every claim ID cited in the matrix and recodes (ID resolution)
Usage: python3 extract.py <repo_root>"""
import csv, json, sys, pathlib, shutil
root = pathlib.Path(sys.argv[1]); here = pathlib.Path(__file__).parent
shutil.copy(root/'evidence/model_runs/RUN-ALL-E-04/input_role_matrix.csv', here/'input_role_matrix_w7.csv')
rows = list(csv.DictReader(open(here/'input_role_matrix_w7.csv', encoding='utf-8')))
rec = list(csv.DictReader(open(here/'input_recodes.csv', encoding='utf-8')))
by = {r['company']: r for r in rows}
for x in rec:
    r = by[x['company']]
    assert r[x['field']] == x['old'], (x, r[x['field']])
    r[x['field']] = x['new']
    r['evidence'] = ';'.join(dict.fromkeys(r['evidence'].split(';') + x['claim_ids'].split(';')))
fields = list(rows[0].keys())
with open(here/'input_role_matrix_ef.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
XE006 = next(json.loads(l)['statement'] for l in open(root/'evidence/claims.jsonl', encoding='utf-8') if json.loads(l)['id'] == 'C-XE-006')
ZERO = ('双日', '丸紅', '豊田通商', '伊藤忠商事', '伊藤忠丸紅鉄鋼', '東武不動産', 'エクシオ')  # listed with 0 in C-XE-006
roles = {r['affil']: r['in_study'] for r in csv.DictReader(open(root/'evidence/model_runs/RUN-XE-02/input_org_roles.csv', encoding='utf-8'))}
with open(here/'input_lit_counts.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f); w.writerow(['company', 'affil', 'hvac_2015_2025'])
    for r in csv.DictReader(open(root/'evidence/model_runs/RUN-XE-02/input_jstage_affil_counts.csv', encoding='utf-8')):
        if r['query'] == 'hvac' and roles.get(r['affil']):
            n = r['totalResults']
            if n == 'NA':  # RUN-XE-02 stored NA where the affiliation query returned no record; C-XE-006 reports these as 0 -> take 0 only if stated there
                assert r['affil'] in XE006 and r['affil'] in ZERO, r['affil']
                n = '0'
            w.writerow([roles[r['affil']], r['affil'], n])
ids = {i for r in rows for i in r['evidence'].split(';') if i}
with open(here/'input_claims_min.jsonl', 'w', encoding='utf-8') as f:
    for l in open(root/'evidence/claims.jsonl', encoding='utf-8'):
        c = json.loads(l)
        if c['id'] in ids: f.write(json.dumps({'id': c['id'], 'company_id': c['company_id'], 'kind': c['kind']}, ensure_ascii=False) + '\n')
print('ok', len(rows), len(rec), len(ids))
