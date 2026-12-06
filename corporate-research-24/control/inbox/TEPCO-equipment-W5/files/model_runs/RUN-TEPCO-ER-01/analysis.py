"""RUN-TEPCO-ER-01: (A) TEPCO segment capex shares FY2016-FY2025 (H-PWR-E-09),
(B) title classification of J-STAGE records with affil=東京電力ホールディングス & text=空調, 2016-2025 (H-PWR-E-01 pred.2, H-XE-01),
(C) Kandenko anchor ratio vs non-anchor growth (H-XE-04 pred.3) from RUN-PWR-E-03 input.
Run: python3 -I analysis.py <this_dir>"""
import csv, sys, re, json, os
d = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
out = {}
# (A)
rows = list(csv.DictReader(open(os.path.join(d, 'input_capex_segments.csv'))))
A = []
for r in rows:
    tot = float(r['segment_sum_pre_elimination']); pg = float(r['pg_total'])
    fp = float(r['fp_total']) if r['fp_total'] else None
    rec = {'fy': r['fy'], 'pg_share': round(100*pg/tot, 2)}
    if fp is not None:
        rec['fp_share'] = round(100*fp/tot, 2)
        rec['pg_share_excl_fp'] = round(100*pg/(tot-fp), 2)
    if r['hd_total']:
        rec['hd_share'] = round(100*float(r['hd_total'])/tot, 2)
    A.append(rec)
out['A_capex_shares_pct'] = A
# (B)
L = list(csv.DictReader(open(os.path.join(d, 'input_jstage_hd_hvac_titles_2016_2025.csv'))))
own = re.compile(r'東京電力技術開発センター|自社建物|社有建物|既存原子力発電所|東京電力多摩支店|重要機器室')
cust = re.compile(r'国際展示場|スーパーマーケット|商業施設|病院|博物館|大学|学校|ジャカルタ|東京都のオフィスビル|テナントビル')
unk_dc = re.compile(r'某データセンタ|データセンターモデル')
bldg = re.compile(r'空調|熱源|ZEB|建築設備|換気|蓄熱|フィルタ|エアコン|ビル|建物|データセンタ|室温|外皮|ヒートポンプ|温熱環境|サーマルグリッド|給排気|保全計画|空気調和')
B = {'total': len(L), 'building_equipment_related': 0, 'own_facility_explicit': 0, 'customer_or_external_explicit': 0, 'dc_unspecified': 0, 'unspecified': 0}
cls = []
for r in L:
    t = r['title']
    if not bldg.search(t):
        c = 'not_building_equipment'
    else:
        B['building_equipment_related'] += 1
        if own.search(t): c = 'own_facility_explicit'
        elif cust.search(t): c = 'customer_or_external_explicit'
        elif unk_dc.search(t): c = 'dc_unspecified'
        else: c = 'unspecified'
        B[c] += 1
    cls.append([r['year'], c, t])
series = {'既存蓄熱式空調システムの省エネルギー改修': r'既存蓄熱(式)?空調システムの省エネルギー改修', '建築設備に係わる適正な更新判断基準': '適正な更新判断基準',
          'アフターコロナ要素技術': 'アフターコロナ要素技術', '既存原子力発電所 建屋換気空調': '既存原子力発電所における建屋換気空調',
          '某データセンター 熱源改修後性能検証': '熱源改修工事後', 'ZEB化技術の適用性評価': 'ZEB化技術の適用性評価', '保全計画の最適化': '保全計画の最適化'}
B['series_counts'] = {k: sum(1 for r in L if re.search(v, r['title'])) for k, v in series.items()}
out['B_title_classes'] = B
csv.writer(open(os.path.join(d, 'output_title_classes.csv'), 'w', newline='')).writerows([['year', 'class', 'title']] + cls)
# (C)
p = os.path.join(d, 'input_kandenko_works.csv')
K = list(csv.DictReader(open(p)))
by = {}
for r in K:
    by.setdefault(r['fy'], {})[r['work_type']] = (float(r['utility_group_mjpy']), float(r['total_mjpy']))
C = []
for fy in sorted(by):
    i = by[fy]['interior_and_env_equipment']; dl = by[fy]['distribution_line']
    C.append({'fy': fy, 'anchor_share_two_types': round(100*(i[0]+dl[0])/(i[1]+dl[1]), 2), 'interior_total': i[1], 'interior_anchor_pct': round(100*i[0]/i[1], 2)})
pairs = [('FY2014', 'FY2015'), ('FY2018', 'FY2019'), ('FY2023', 'FY2024')]
cm = {c['fy']: c for c in C}
out['C_kandenko'] = C
out['C_pairs'] = [{'pair': f'{a}->{b}', 'nonanchor_interior_growth_pct': round(100*(cm[b]['interior_total']/cm[a]['interior_total']-1), 2),
                   'anchor_share_change_pt': round(cm[b]['anchor_share_two_types']-cm[a]['anchor_share_two_types'], 2)} for a, b in pairs]
json.dump(out, open(os.path.join(d, 'output.json'), 'w'), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
