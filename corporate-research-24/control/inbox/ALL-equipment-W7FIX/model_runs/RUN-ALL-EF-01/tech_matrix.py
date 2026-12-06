"""RUN-ALL-E-01 (part 2): technology x company matrix.
Counts equipment-layer claims (layer == 'equipment') of each company whose statement contains any keyword of a technology group.
Also lists up to 3 example claim IDs per cell.
Usage: python3 tech_matrix.py [--snapshot <repo_root>]
  --snapshot re-creates input_claim_statements.jsonl (id, company_id, layer, statement of the claims listed in
  input_equipment_claim_ids.jsonl, taken from <repo_root>/evidence/claims.jsonl); without it the existing snapshot is used.
Writes output_tech_matrix.csv/.json."""
import json, re, csv, pathlib, sys
here = pathlib.Path(__file__).parent
if len(sys.argv) > 2 and sys.argv[1] == '--snapshot':
    ids = {json.loads(l) for l in open(here/'input_equipment_claim_ids.jsonl', encoding='utf-8') if l.strip()}
    with open(here/'input_claim_statements.jsonl', 'w', encoding='utf-8') as f:
        for l in open(pathlib.Path(sys.argv[2])/'evidence'/'claims.jsonl', encoding='utf-8'):
            if not l.strip(): continue
            c = json.loads(l)
            if c['id'] in ids:
                f.write(json.dumps({k: c.get(k) for k in ('id', 'company_id', 'layer', 'statement')}, ensure_ascii=False) + '\n')
C = [json.loads(l) for l in open(here/'input_claim_statements.jsonl', encoding='utf-8') if l.strip()]
COS = ['TEPCO','KEPCO','CHUBU','JPOWER','SOJITZ','MARUBENI','TOYOTA_TSUSHO','SUMITOMO_CORP','ITOCHU','KANEMATSU','MISI','TOBU_REAL_ESTATE','MEC','MJD',
       'SHIMIZU','KAJIMA','TAISEI','OBAYASHI','TAKENAKA','TAKASAGO','SHINRYO','SANKI','KANDENKO','EXEO']
TECH = {
 'heat_storage': r'蓄熱',
 'dhc': r'地域冷暖房|熱供給|DHC',
 'energy_service': r'エネルギーサービス|ESCO|ユーティリティ|EaaS',
 'heat_pump': r'ヒートポンプ|冷凍機|チラー|熱源',
 'bems_ems': r'BEMS|EMS|遠隔監視|エネルギー管理',
 'zeb': r'ZEB|BEI',
 'datacenter_cooling': r'データセンター|PUE|液冷|DLC',
 'cleanroom_process': r'クリーンルーム|産業空調|生産施設',
 'wlc_lca': r'LCA|ホールライフ|WLC|エンボディド|カテゴリ11',
 'refrigerant': r'冷媒|HFC|フロン',
 'procurement_attr': r'再エネ|再生可能エネルギー|PPA|証書|非化石',
 'maintenance': r'保守|メンテナンス|維持管理|保全',
}
mat = {co: {t: [] for t in TECH} for co in COS}
for c in C:
    if c.get('layer') != 'equipment' or c.get('company_id') not in mat: continue
    for t, pat in TECH.items():
        if re.search(pat, c.get('statement', '')): mat[c['company_id']][t].append(c['id'])
with open(here/'output_tech_matrix.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['company'] + list(TECH))
    for co in COS: w.writerow([co] + [len(mat[co][t]) for t in TECH])
json.dump({co: {t: {'n': len(v), 'examples': sorted(v)[:3]} for t, v in d.items()} for co, d in mat.items()},
          open(here/'output_tech_matrix.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(open(here/'output_tech_matrix.csv', encoding='utf-8').read())
