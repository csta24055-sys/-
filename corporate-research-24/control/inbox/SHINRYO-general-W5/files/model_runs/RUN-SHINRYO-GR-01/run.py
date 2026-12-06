"""RUN-SHINRYO-GR-01: 新菱の利益率・分配・資産の年次分解と建築工事費デフレーターとの位相（H-XG-01, H-HVC-G-008, H-HVC-G-003 の検証用）。
実行: python3 -I run.py > output.txt   （入力は同じディレクトリの input/）"""
import csv, math, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'input')
rows = list(csv.DictReader(open(os.path.join(D, 'shinryo_pl_bs.csv'), encoding='utf-8')))
defl = {int(r['fy']): float(r['kenchiku_sogo']) for r in csv.DictReader(open(os.path.join(D, 'mlit_deflator_fy_2020base.csv'), encoding='utf-8'))}
S = {}
for r in rows:
    S.setdefault(r['scope'], {})[int(r['fy'])] = {k: (float(v) if v not in ('', None) and k not in ('scope', 'source_id') else v) for k, v in r.items()}
yrs = range(2020, 2026)
print('[A] 利益率（%）: 粗利率 / 販管費率 / 営業利益率')
for sc in ('consolidated', 'standalone'):
    for y in yrs:
        d = S[sc][y]
        print(f'  {sc:12s} FY{y}: GP {100*d["gross_profit"]/d["net_sales"]:.1f}  SGA {100*d["sga"]/d["net_sales"]:.1f}  OP {100*d["operating_income"]/d["net_sales"]:.1f}')
print('\n[B] 連結−単体の差（子会社・海外・内部取引消去後の合算差、粗い近似）')
for y in yrs:
    c, s = S['consolidated'][y], S['standalone'][y]
    ds, dg = c['net_sales'] - s['net_sales'], c['gross_profit'] - s['gross_profit']
    print(f'  FY{y}: 売上差 {ds:,.0f}（連結比 {100*ds/c["net_sales"]:.1f}%） 粗利差 {dg:,.0f}  差分粗利率 {100*dg/ds:.1f}%')
print('\n[C] 利益剰余金からの年次分配逆算（前期末剰余金+純利益−当期末剰余金）')
for sc in ('consolidated', 'standalone'):
    tot_o = tot_n = 0
    for y in range(2021, 2026):
        o = S[sc][y-1]['retained_earnings'] + S[sc][y]['net_income'] - S[sc][y]['retained_earnings']
        n = S[sc][y]['net_income']
        if y <= 2024: tot_o += o; tot_n += n
        band = '帯内' if 30 <= 100*o/n <= 70 else '帯外'
        print(f'  {sc:12s} FY{y}: 減少要因 {o:,.0f} / 純利益 {n:,.0f} = {100*o/n:.0f}%（30〜70%帯: {band}）')
    print(f'  {sc:12s} FY2021-2024 累計: {tot_o:,.0f} / {tot_n:,.0f} = {100*tot_o/tot_n:.0f}%')
print('\n[D] 有形固定資産の変化（百万円）と特別利益')
for y in range(2021, 2026):
    c, s = S['consolidated'][y], S['standalone'][y]
    dc = c['tangible_fixed_assets'] - S['consolidated'][y-1]['tangible_fixed_assets']
    dsn = s['tangible_fixed_assets'] - S['standalone'][y-1]['tangible_fixed_assets']
    print(f'  FY{y}: 連結 {dc:+,.0f}  単体 {dsn:+,.0f}  単体特別利益 {s["extraordinary_gain"]:,.0f}')
print('\n[E] 9月決算の整列: 新菱FY t（t-1年10月〜t年9月）に対応するデフレーター = (D[t-1]+D[t])/2（年度=4月〜3月）')
P = {y: (defl[y-1] + defl[y]) / 2 for y in range(2017, 2026)}
for y in range(2019, 2026):
    print(f'  FY{y}: 整列デフレーター {P[y]:.2f}  上昇率 {100*math.log(P[y]/P[y-1]):+.1f}%')
def corr(a, b):
    n = len(a); ma, mb = sum(a)/n, sum(b)/n
    sa = math.sqrt(sum((x-ma)**2 for x in a)); sb = math.sqrt(sum((x-mb)**2 for x in b))
    return sum((x-ma)*(y-mb) for x, y in zip(a, b))/(sa*sb) if sa and sb else float('nan')
print('\n[F] Δ粗利率(pt) と Δln整列デフレーター(t-k) の相関（FY2021〜FY2025、n=5：記述統計のみ）')
for sc in ('consolidated', 'standalone'):
    for k in (0, 1, 2):
        dm, dp = [], []
        for y in range(2021, 2026):
            g = lambda yy: 100*S[sc][yy]['gross_profit']/S[sc][yy]['net_sales']
            dm.append(g(y) - g(y-1)); dp.append(100*math.log(P[y-k]/P[y-k-1]))
        print(f'  {sc:12s} k={k}: r={corr(dm, dp):+.2f} (n={len(dm)})')
print('\n[G] コスト急騰局面の採算変化（pt、RUN-XG-02 [2] と同じ区間）')
for sc in ('consolidated', 'standalone'):
    g = lambda yy: 100*S[sc][yy]['gross_profit']/S[sc][yy]['net_sales']
    o = lambda yy: 100*S[sc][yy]['operating_income']/S[sc][yy]['net_sales']
    print(f'  {sc:12s} 粗利率 20→22 {g(2022)-g(2020):+.1f} 20→23 {g(2023)-g(2020):+.1f} 23→25 {g(2025)-g(2023):+.1f} | 営業利益率 20→22 {o(2022)-o(2020):+.1f} 20→23 {o(2023)-o(2020):+.1f} 23→25 {o(2025)-o(2023):+.1f}')
