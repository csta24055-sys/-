"""RUN-ALL-EF-04 extraction (ALL-equipment-W7FIX): copies canonical RUN-ALL-E-02 output.json and margin panel, and builds
Shimizu's consolidated ordinary margin FY2019-2025 from equipment-layer claims C-SHIMIZU-ER-006 and C-SHIMIZU-EF-001 (asserted).
Usage: python3 extract.py <repo_root>"""
import json, sys, pathlib, shutil, csv
root = pathlib.Path(sys.argv[1]); here = pathlib.Path(__file__).parent
shutil.copy(root/'evidence/model_runs/RUN-ALL-E-02/output.json', here/'input_e02_output.json')
shutil.copy(root/'evidence/model_runs/RUN-ALL-E-02/input_margin_panel.csv', here/'input_margin_panel.csv')
C = {json.loads(l)['id']: json.loads(l)['statement'] for l in open(root/'evidence/claims.jsonl', encoding='utf-8')}
sh = {2019: ('8.12%', 'C-SHIMIZU-ER-006'), 2022: ('2.92%', 'C-SHIMIZU-ER-006'), 2023: ('−0.99%', 'C-SHIMIZU-ER-006'), 2024: ('3.69%', 'C-SHIMIZU-ER-006'), 2025: ('5.94%', 'C-SHIMIZU-EF-001')}
with open(here/'input_shimizu.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f); w.writerow(['fy', 'consolidated_ordinary_margin_pct', 'claim_id'])
    for y, (txt, cid) in sh.items():
        assert txt in C[cid], (y, txt)
        w.writerow([y, float(txt.replace('%', '').replace('−', '-')), cid])
print('ok')
