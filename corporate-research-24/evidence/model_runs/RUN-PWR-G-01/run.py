"""RUN-PWR-G-01: 燃料価格・原子力発電量と連結経常損益の年次変化（電力4社）。
入力は input/ のスナップショットのみ（ネットワーク不使用）。python3 run.py で output/ を再生成。"""
import csv, math, pathlib, statistics as st
H = pathlib.Path(__file__).resolve().parent
I, O = H / 'input', H / 'output'
O.mkdir(exist_ok=True)

def monthly(name):
    d = {}
    with open(I / f'{name}.csv') as f:
        for r in csv.DictReader(f):
            v = r[name]
            if v not in ('', '.'):
                d[r['observation_date'][:7]] = float(v)
    return d

def fy_avg(series, fy):
    ks = [f'{fy}-{m:02d}' for m in range(4, 13)] + [f'{fy+1}-{m:02d}' for m in range(1, 4)]
    vals = [series[k] for k in ks if k in series]
    return sum(vals) / len(vals) if len(vals) == 12 else None

lng, brent, coal, fx = (monthly(n) for n in ('PNGASJPUSDM', 'POILBREUSDM', 'PCOALAUUSDM', 'EXJPUS'))
lng_jpy = {k: v * fx[k] for k, v in lng.items() if k in fx}
brent_jpy = {k: v * fx[k] for k, v in brent.items() if k in fx}
coal_jpy = {k: v * fx[k] for k, v in coal.items() if k in fx}
fuel = {}
with open(O / 'fuel_fy.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['fy', 'lng_jpy_per_mmbtu', 'brent_jpy_per_bbl', 'coal_jpy_per_t', 'jpy_per_usd'])
    for fy in range(2009, 2026):
        row = [fy_avg(s, fy) for s in (lng_jpy, brent_jpy, coal_jpy, fx)]
        fuel[fy] = row
        w.writerow([fy] + [round(x, 1) if x else '' for x in row])

op = {}
with open(I / 'ordinary_profit.csv') as f:
    for r in csv.DictReader(f):
        op[(r['company'], int(r['fy']))] = float(r['ordinary_profit_mn_jpy']) / 100  # 億円

def pearson(x, y):
    mx, my = st.mean(x), st.mean(y)
    sx = math.sqrt(sum((a - mx) ** 2 for a in x)); sy = math.sqrt(sum((b - my) ** 2 for b in y))
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sx * sy)

def rank(v):
    s = sorted(range(len(v)), key=lambda i: v[i]); r = [0] * len(v)
    for k, i in enumerate(s): r[i] = k + 1
    return r

lines = ['# RUN-PWR-G-01 結果', '', '## A. 年次Δ経常損益(億円) と 同年度Δ燃料価格(円建てLNG/原油, %)', '',
         '| 社 | N(隣接年対) | Pearson(ΔOP, ΔLNG%) | Spearman | 符号逆行率(ΔOP<0 when ΔLNG>0 等) | Pearson(ΔOP, Δ原油%) |', '|---|---|---|---|---|---|']
detail = [['company', 'fy', 'd_op_oku', 'd_lng_pct', 'd_brent_pct', 'd_coal_pct']]
for c in ('TEPCO', 'KEPCO', 'CHUBU', 'JPOWER'):
    xs, ys, zs = [], [], []
    for fy in range(2010, 2026):
        if (c, fy) in op and (c, fy - 1) in op and fuel.get(fy) and fuel.get(fy - 1) and fuel[fy][0] and fuel[fy-1][0]:
            dop = op[(c, fy)] - op[(c, fy - 1)]
            dl = (fuel[fy][0] / fuel[fy - 1][0] - 1) * 100
            db = (fuel[fy][1] / fuel[fy - 1][1] - 1) * 100
            dc = (fuel[fy][2] / fuel[fy - 1][2] - 1) * 100
            xs.append(dl); ys.append(dop); zs.append(db)
            detail.append([c, fy, round(dop), round(dl, 1), round(db, 1), round(dc, 1)])
    opp = sum(1 for a, b in zip(xs, ys) if a * b < 0) / len(xs)
    lines.append(f'| {c} | {len(xs)} | {pearson(xs, ys):.2f} | {pearson(rank(xs), rank(ys)):.2f} | {opp:.2f} | {pearson(zs, ys):.2f} |')
with open(O / 'deltas.csv', 'w', newline='') as f:
    csv.writer(f).writerows(detail)

lines += ['', '## B. FY2014→FY2015 自然実験（原子力発電量の変化がほぼゼロの年の経常損益変化）', '',
          '| 社 | ΔOP(億円) | 原子力の状態 |', '|---|---|---|']
state = {'TEPCO': '全基停止（発電量−）', 'KEPCO': '805百万kWh（FY2014は0）', 'CHUBU': '浜岡全号機停止', 'JPOWER': '原子力なし（大間建設中）'}
for c in ('TEPCO', 'KEPCO', 'CHUBU', 'JPOWER'):
    lines.append(f'| {c} | {op[(c,2015)]-op[(c,2014)]:+.0f} | {state[c]} |')
lines.append(f'\nFY2015の円建てLNG価格の前年度比: {(fuel[2015][0]/fuel[2014][0]-1)*100:+.1f}%、原油: {(fuel[2015][1]/fuel[2014][1]-1)*100:+.1f}%')

# C. KEPCO nuclear decomposition with disclosed sensitivity
nuc = {}
with open(I / 'kepco_nuclear.csv') as f:
    for r in csv.DictReader(f):
        nuc[int(r['fy'])] = (float(r['nuclear_gwh']), float(r['sensitivity_oku_per_pct']) if r['sensitivity_oku_per_pct'] else None)
cap_mw = 6578.0  # 2019年3月末以降の原子力認可最大出力（M-PWR-G-021）
gwh_per_pct = cap_mw * 8.76 / 100 * 1  # 1%利用率=約576GWh
sens_by = {2015: 37, 2019: 37, 2022: 79, 2023: 52, 2024: 46, 2025: 46}  # 最も近い開示年度の感応度
lines += ['', '## C. 関西電力：開示感応度(億円/利用率1%)による原子力寄与の推計 vs 実際のΔ経常損益', '',
          '| 年度対 | Δ原子力(GWh) | Δ利用率(pt, 6,578MW換算) | 感応度(億円/%) | 推計原子力寄与(億円) | 実際ΔOP(億円) | 寄与/実際 |', '|---|---|---|---|---|---|---|']
for a, b in ((2014, 2015), (2018, 2019), (2021, 2022), (2022, 2023), (2023, 2024), (2024, 2025)):
    dg = nuc[b][0] - nuc[a][0]; dpt = dg / gwh_per_pct; s = sens_by[b]
    contrib = dpt * s; dop = op[('KEPCO', b)] - op[('KEPCO', a)]
    lines.append(f'| FY{a}→FY{b} | {dg:+.0f} | {dpt:+.1f} | {s} | {contrib:+.0f} | {dop:+.0f} | {contrib/dop:+.2f} |')
lines += ['', '注：FY2014→15はFY2015時点の出力が6,578MWより大きい（廃炉前）ため、6,578MW換算の寄与は上限側。感応度は「費用」側の開示値で、販売・卸価格・期ずれは含まない。']
(O / 'results.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
print('\n'.join(lines))
