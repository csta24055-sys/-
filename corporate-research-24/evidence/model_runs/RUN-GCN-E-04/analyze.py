"""RUN-GCN-E-04: Thematic weight of disclosed R&D (有報【研究開発活動】) across GCN members and years.
Input: input_term_hits.csv = per-document hit counts of each keyword (derived snapshot; the extracted section
texts themselves are not stored because the sources are index_only). Extraction step (not re-run here):
pdftotext -layout on the EDINET PDF, slice from the last '【研究開発活動】' heading to '【設備の状況】',
count re.findall(term) for every term of the three categories below. No network."""
import csv, json, collections
CAT = ['hvac_energy_env', 'materials_lowcarbon', 'structure_construction']
# terms: hvac_energy_env=空調|換気|ZEB|ＺＥＢ|省エネ|熱源|BEMS|蓄熱|クリーンルーム|室内環境|温熱|気流|放射|照明|エネルギーマネジメント|太陽光|水素|蓄電
#        materials_lowcarbon=コンクリート|セメント|鋼材|木材|木造|CO2-SUICOM|CUCO|低炭素材料|ＣＯ２固定|CO2固定|CO2吸収
#        structure_construction=制震|免震|耐震|地震|ロボット|自動化|施工|BIM|ＢＩＭ|トンネル|シールド|ダム|基礎|杭
agg = collections.defaultdict(lambda: collections.Counter()); meta = {}
for r in csv.DictReader(open('input_term_hits.csv', encoding='utf-8')):
    key = (r['company'], r['doc']); agg[key][r['category']] += int(r['count']); meta[key] = (int(r['fy']), int(r['chars']))
rows = []
for (c, d), cnt in agg.items():
    tot = sum(cnt[k] for k in CAT) or 1
    rows.append(dict(company=c, doc=d, fy=meta[(c, d)][0], chars=meta[(c, d)][1], **{k: cnt[k] for k in CAT}, hvac_share=round(cnt['hvac_energy_env']/tot, 3)))
rows.sort(key=lambda r: (r['company'], r['fy']))
with open('output_theme_counts.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
summ = {}
for c in sorted({r['company'] for r in rows}):
    rr = [r for r in rows if r['company'] == c]
    summ[c] = dict(series={r['fy']: r['hvac_share'] for r in rr}, latest_counts={k: rr[-1][k] for k in CAT},
                   mean_share_hvac=round(sum(r['hvac_share'] for r in rr)/len(rr), 3))
json.dump(summ, open('output_summary.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for c, v in summ.items(): print(c, v)
