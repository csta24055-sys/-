"""RUN-GCN-E-04: Thematic weight of disclosed R&D (有報【研究開発活動】) across GCN members and years.
Input: input_sections/<COMPANY>_<docID>.txt (sections extracted with pdftotext -layout from EDINET PDFs).
Method: keyword-hit counts per category (overlapping hits allowed), share of HVAC/energy vs materials vs structure/construction.
No network."""
import re, glob, os, json, csv
FY = {  # docID -> fiscal year (FY = April start; Takenaka calendar year)
 'S10029VC':2013,'S1005AZR':2014,'S100AMTW':2016,'S100IUVK':2019,'S100LMW1':2020,'S100OB6L':2021,'S100R0RE':2022,'S100TL7V':2023,'S100VY00':2024,'S100YBGF':2025,
 'S100769J':2015,'S100CLF1':2017,'S100FH4E':2018,'S100IA96':2019,'S100L14N':2020,'S100NQ9V':2021,'S100QEZU':2022,'S100T4OE':2023,'S100VGEJ':2024,
 'S1007ZDM':2015,'S100ALJP':2016,'S100G8TS':2018,'S100IYP5':2019,'S100LORK':2020,'S100OE64':2021,'S100TXH2':2023,'S100W0FJ':2024,'S100YITC':2025,
 'S100D6JZ':2017,'S100G4O0':2018,'S100J072':2019,'S100LN57':2020,'S100OBLA':2021,'S100R2GR':2022,'S100TP3I':2023,'S100W14C':2024,'S100YGGI':2025,
 'S100R7BX':2022,'S100TSMP':2023,'S100W7C5':2024}
CAT = {
 'hvac_energy_env': r'空調|換気|ZEB|ＺＥＢ|省エネ|熱源|BEMS|蓄熱|クリーンルーム|室内環境|温熱|気流|放射|照明|エネルギーマネジメント|太陽光|水素|蓄電',
 'materials_lowcarbon': r'コンクリート|セメント|鋼材|木材|木造|CO2-SUICOM|CUCO|低炭素材料|ＣＯ２固定|CO2固定|CO2吸収',
 'structure_construction': r'制震|免震|耐震|地震|ロボット|自動化|施工|BIM|ＢＩＭ|トンネル|シールド|ダム|基礎|杭',
}
rows = []
for f in sorted(glob.glob('input_sections/*.txt')):
    c, d = os.path.basename(f)[:-4].split('_')
    t = open(f, encoding='utf-8').read()
    hits = {k: len(re.findall(p, t)) for k, p in CAT.items()}
    tot = sum(hits.values()) or 1
    rows.append(dict(company=c, doc=d, fy=FY[d], chars=len(t), **hits, hvac_share=round(hits['hvac_energy_env']/tot, 3)))
rows.sort(key=lambda r: (r['company'], r['fy']))
with open('output_theme_counts.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
summ = {}
for c in sorted({r['company'] for r in rows}):
    rr = [r for r in rows if r['company'] == c]
    summ[c] = dict(series={r['fy']: r['hvac_share'] for r in rr},
                   latest_counts={k: rr[-1][k] for k in CAT}, mean_share_hvac=round(sum(r['hvac_share'] for r in rr)/len(rr), 3))
json.dump(summ, open('output_summary.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for c, v in summ.items(): print(c, v)
