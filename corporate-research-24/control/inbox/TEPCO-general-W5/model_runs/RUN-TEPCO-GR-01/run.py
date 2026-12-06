"""RUN-TEPCO-GR-01 (TEPCO-general-W5): reproducible checks used by V-TEPCO-GR-007..014.
Usage: python3 -I run.py <repo_root>
Inputs: FRED CSV snapshots in evidence/model_runs/RUN-PWR-G-01/input (S-PWR-G-006/008/007/009);
TEPCO figures typed from ledger metric IDs listed beside each constant (S-TEPCO-G-001/002/004/006)."""
import csv, sys
root = sys.argv[1] if len(sys.argv) > 1 else '.'
inp = f'{root}/evidence/model_runs/RUN-PWR-G-01/input'
def load(n):
    d = {}
    for r in csv.DictReader(open(f'{inp}/{n}.csv')):
        k = list(r.keys())
        try: d[r[k[0]][:7]] = float(r[k[1]])
        except ValueError: pass
    return d
fx = load('EXJPUS')
def months(y, m, n):
    out = []
    for _ in range(n):
        out.append(f'{y:04d}-{m:02d}'); m += 1
        if m > 12: m, y = 1, y + 1
    return out
def yen_avg(s, ms):
    v = [s[m] * fx[m] for m in ms if m in s and m in fx]
    return sum(v) / len(v), len(v)
print('## [A] 円建て燃料指標：FY2026上期(2026-04〜09) vs FY2025上期')
for name, code in [('LNG(IMFアジア)', 'PNGASJPUSDM'), ('豪州炭', 'PCOALAUUSDM'), ('Brent', 'POILBREUSDM')]:
    s = load(code); a, na = yen_avg(s, months(2025, 4, 6)); b, nb = yen_avg(s, months(2026, 4, 6))
    print(f'{name}: FY2025H1 {a:.1f} (n={na}) → FY2026H1 {b:.1f} (n={nb})  変化 {100*(b/a-1):+.1f}%')

print('\n## [B] セグメント経常損益 上期（百万円、消去前）S-TEPCO-G-006 p.41-42')
prev = {'HD': 142310, 'F&P': 72724, 'PG': 93921, 'EP': 107897, 'RP': 43340, '連結': 282183}
cur = {'HD': 298064, 'F&P': 132885, 'PG': -24591, 'EP': -70831, 'RP': 58325, '連結': 90629}
for k in prev:
    print(f'{k}: {prev[k]:>9,} → {cur[k]:>9,}  Δ {cur[k]-prev[k]:+,}')
dfp, dep = cur['F&P'] - prev['F&P'], cur['EP'] - prev['EP']
print(f'F&PとEPの変化の符号：{"同符号" if dfp*dep > 0 else "逆符号"}；F&P増益がEP減益を相殺した比率 {100*dfp/abs(dep):.0f}%')

print('\n## [C] H-PWR-G-01 予測1：売却・承継年度と総特（認定）年度+翌年度の窓')
plans = {2012: 'FY2012(2012-05総特)', 2013: 'FY2013(2014-01新総特)', 2017: 'FY2017(2017-05新々総特)',
         2021: 'FY2021(四次総特、年月は台帳未確認：仮説の記載年)', 2025: 'FY2025(2026-01五次総特)'}
window = set()
for fy in plans: window |= {fy, fy + 1}
span = list(range(2012, 2026))
events = [2012, 2015, 2016, 2019, 2022, 2023, 2024, 2025]  # C-PWR-G-001（沿革、事故後）
sales_only = [2012, 2015, 2022, 2023, 2024, 2025]
base = sum(1 for y in span if y in window) / len(span)
inw = [y for y in events if y in window]; inw2 = [y for y in sales_only if y in window]
print(f'窓年度の基準率 {base:.2f}（{sum(1 for y in span if y in window)}/{len(span)}、FY2012〜FY2025）')
print(f'売却・承継のある年度 {len(events)}、うち窓内 {len(inw)} = {inw} → {len(inw)/len(events):.2f}')
print(f'売却（JV承継除く）のある年度 {len(sales_only)}、うち窓内 {len(inw2)} = {inw2} → {len(inw2)/len(sales_only):.2f}')
p = 1.0
from math import comb
k, n = len(inw), len(events)
p_le = sum(comb(n, i) * base**i * (1-base)**(n-i) for i in range(0, k+1))
print(f'二項（窓内が基準率どおり）でP(窓内≤{k}) = {p_le:.2f}：集中の証拠なし')

print('\n## [D] 設備投資のPG比率（百万円）M-TEPCO-G-055..059、M-PWR-G-039..046')
cons = {2016: 568626, 2020: 608857, 2023: 765142, 2025: 904810}
pg = {2016: 216562, 2020: 283942, 2023: 370801, 2025: 479496}
hd = {2016: 272655, 2020: 286120, 2023: 339973, 2025: 355868}
for y in cons:
    print(f'FY{y}: PG/連結 {100*pg[y]/cons[y]:.1f}%  PG/(PG+HD) {100*pg[y]/(pg[y]+hd[y]):.1f}%')

print('\n## [E] 人員：境界変更年度の変化（人）S-TEPCO-G-004 p.2-3、M-PWR-G-082')
consol = {2016: 42060, 2017: 41525, 2018: 41086, 2019: 37892, 2020: 37891}
filing = {2015: 32440, 2016: 7743, 2017: 8443, 2018: 8309, 2019: 8291, 2020: 7180}
for a, b, lab in [(2018, 2019, 'JERA既存火力承継(2019-04、グループ外)'), (2019, 2020, 'リニューアブルパワー承継(2020-04、グループ内)')]:
    print(f'{lab}: 連結 {100*(consol[b]/consol[a]-1):+.1f}%  提出会社 {100*(filing[b]/filing[a]-1):+.1f}%')
print(f'HD化(2016-04)：提出会社 {100*(filing[2016]/filing[2015]-1):+.1f}%')
