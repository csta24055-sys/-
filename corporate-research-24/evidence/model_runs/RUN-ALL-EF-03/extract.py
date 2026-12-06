"""RUN-ALL-EF-03 extraction (ALL-equipment-W7FIX). Copies the canonical RUN-ALL-E-03 inputs and adds
(a) Kajima parent completed construction revenue FY2021-25 from claim C-KAJIMA-EF-001 (values asserted against the statement),
(b) the re-coded disclosed-event table (input_events_ef.csv; Takenaka 2023/2025 re-coded per C-GCN-E-021 and C-TAKENAKA-ER-002).
Usage: python3 extract.py <repo_root>"""
import json, sys, pathlib, shutil, csv
root = pathlib.Path(sys.argv[1]); here = pathlib.Path(__file__).parent
for n in ('input_kajima.csv', 'input_takenaka.csv', 'input_obayashi.csv', 'input_disclosed_events.csv'):
    shutil.copy(root/'evidence/model_runs/RUN-ALL-E-03'/n, here/n)
C = {json.loads(l)['id']: json.loads(l)['statement'] for l in open(root/'evidence/claims.jsonl', encoding='utf-8')}
vals = {2021: ('1兆1,925', 11925), 2022: ('1兆3,878', 13878), 2023: ('1兆4,676', 14676), 2024: ('1兆4,576', 14576), 2025: ('1兆6,137', 16137)}
for y, (txt, v) in vals.items(): assert txt in C['C-KAJIMA-EF-001'], txt
with open(here/'input_kajima_completed.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f); w.writerow(['fy', 'parent_construction_completed_100m_jpy', 'claim_id'])
    for y, (_, v) in vals.items(): w.writerow([y, v, 'C-KAJIMA-EF-001'])
assert '2025年度はGHG' in C['C-GCN-E-021'] and 'マーケット基準' in C['C-TAKENAKA-ER-002']
ev = list(csv.DictReader(open(here/'input_disclosed_events.csv', encoding='utf-8')))
for r in ev:
    r['event_ef'] = r['disclosed_event_same_year']; r['effective_on_computed_value'] = 'yes' if r['disclosed_event_same_year'].startswith('yes') else 'no'
    if r['company'] == 'TAKENAKA' and r['fy'] == '2025':
        r['event_ef'] = 'yes(gas scope CO2->GHG; basis switch excluded from the computed location-based series)'
        r['effective_on_computed_value'] = 'opposite_direction(GHG adds gases -> upward; observed change downward)'
        r['claim_id'] = 'C-GCN-E-021;C-TAKENAKA-ER-002'
    if r['company'] == 'TAKENAKA' and r['fy'] == '2023':
        r['effective_on_computed_value'] = 'unknown(third-party verification note only)'
with open(here/'input_events_ef.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(ev[0].keys())); w.writeheader(); w.writerows(ev)
print('ok')
