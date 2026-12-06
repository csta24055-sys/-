"""RUN-KEPCO-ER-01: where HVAC/thermal-storage knowledge sits inside the Kansai Electric group (J-STAGE affiliation counts).
Usage: python3 run.py  (reads input_jstage_counts.csv, input_jstage_titles.csv in this directory; writes output.json)
Inputs were produced by query_jstage.py on 2026-12-06 (J-STAGE search API service=3; affiliation is substring-matched;
titles only, author names are not stored)."""
import csv, json, os, collections
D = os.path.dirname(os.path.abspath(__file__))
def n(x):
    try: return int(x)
    except: return 0
c = collections.defaultdict(dict)
for r in csv.DictReader(open(os.path.join(D, 'input_jstage_counts.csv'))):
    c[r['affil']][(r['query'], r['pubyearfrom'])] = n(r['totalResults'])
tab = {}
for a, v in c.items():
    al, h, st = v.get(('all', '2015'), 0), v.get(('hvac', '2015'), 0), v.get(('storage', '2015'), 0)
    tab[a] = dict(all_2015_25=al, hvac=h, hvac_share=round(h / al, 3) if al else None, hvac_control=v.get(('hvac_control', '2015'), 0),
                  hvac_measure=v.get(('hvac_measure', '2015'), 0), storage=st, storage_supply_demand=v.get(('storage_sc', '2015'), 0),
                  storage_sd_share=round(v.get(('storage_sc', '2015'), 0) / st, 3) if st else None, dc=v.get(('dc', '2015'), 0),
                  all_2026=v.get(('all', '2026'), 0), hvac_2026=v.get(('hvac', '2026'), 0))
t = list(csv.DictReader(open(os.path.join(D, 'input_jstage_titles.csv'))))
seen = set(); per_year = collections.defaultdict(collections.Counter)
for x in t:
    k = (x['affil'], x['text'], x['link'])
    if k in seen: continue
    seen.add(k); per_year[x['affil'] + '|' + x['text']][x['pubyear']] += 1
out = dict(counts_2015_2025=tab, titles_per_year={k: dict(sorted(v.items())) for k, v in per_year.items()},
           note='2026 counts are provisional: SHASE annual-meeting papers are indexed with a lag; 0 in 2026 is not evidence of cessation.')
json.dump(out, open(os.path.join(D, 'output.json'), 'w'), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
