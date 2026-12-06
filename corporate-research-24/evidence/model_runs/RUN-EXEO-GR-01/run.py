"""RUN-EXEO-GR-01: EXEO NTT向け売上の絶対額・比率と営業利益率、子会社層成長の点検（EXEO-general-W5）。ネットワーク呼出しなし。"""
import csv, math, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'input')
P = {int(r['fy']): r for r in csv.DictReader(open(os.path.join(D, 'exeo_panel_RUN-EIC-G-04.csv'), encoding='utf-8'))}
S = {}
for r in csv.DictReader(open(os.path.join(D, 'exeo_segment_factbook_h1.csv'), encoding='utf-8')):
    S[(r['series'], int(r['fy']))] = float(r['value'])
f = lambda y, k: float(P[y][k]) if P[y][k] else None
def rank(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0]*len(v); i = 0
    while i < len(o):
        j = i
        while j+1 < len(o) and v[o[j+1]] == v[o[i]]: j += 1
        for k in range(i, j+1): r[o[k]] = (i+j)/2+1
        i = j+1
    return r
def spearman(a, b):
    ra, rb = rank(a), rank(b); n = len(a); ma, mb = sum(ra)/n, sum(rb)/n
    c = sum((x-ma)*(y-mb) for x, y in zip(ra, rb)); return c/math.sqrt(sum((x-ma)**2 for x in ra)*sum((y-mb)**2 for y in rb))
opm = {y: f(y,'op_cons')/f(y,'sales_cons')*100 for y in P if f(y,'op_cons')}
print('[A] 年次 ΔOPM と Δln(NTT東+ドコモ)・Δln(連結売上)（FY2013–FY2025）')
yrs = [y for y in range(2013, 2026)]
dopm = [opm[y]-opm[y-1] for y in yrs]
ded = [math.log((f(y,'ntt_east')+f(y,'ntt_docomo'))/(f(y-1,'ntt_east')+f(y-1,'ntt_docomo'))) for y in yrs]
dsal = [math.log(f(y,'sales_cons')/f(y-1,'sales_cons')) for y in yrs]
print(f'  spearman(ΔOPM, Δln NTT東+ドコモ) = {spearman(dopm, ded):+.2f} (n={len(yrs)})')
print(f'  spearman(ΔOPM, Δln 連結売上)     = {spearman(dopm, dsal):+.2f} (n={len(yrs)})')
yrs3 = [y for y in range(2018, 2026)]
d3 = [math.log(sum(f(y,k) for k in ('ntt_east','ntt_west','ntt_docomo'))/sum(f(y-1,k) for k in ('ntt_east','ntt_west','ntt_docomo'))) for y in yrs3]
print(f'  spearman(ΔOPM, Δln NTT3社) FY2018–25 = {spearman([opm[y]-opm[y-1] for y in yrs3], d3):+.2f} (n={len(yrs3)})')
for y, a, b in zip(yrs, dopm, ded): print(f'   FY{y}: ΔOPM {a:+.2f}pt  Δln(東+ドコモ) {b:+.3f}')
print('[B] 連結セグメント内訳（ファクトブック、FY2021–FY2025）')
for y in range(2021, 2026):
    n, c = S[('cons_sales_carrier_ntt', y)], S[('cons_sales_carrier_ncc', y)]
    print(f'   FY{y}: NTTグループ {n:,.0f}  NCC {c:,.0f}  NTTグループ/連結売上 {n/f(y,"sales_cons")*100:.1f}%')
print(f'   NCC FY2021→25 {S[("cons_sales_carrier_ncc",2025)]/S[("cons_sales_carrier_ncc",2021)]-1:+.1%}, NTTグループ {S[("cons_sales_carrier_ntt",2025)]/S[("cons_sales_carrier_ntt",2021)]-1:+.1%}')
print('[C] FY2026上期（新セグメント）と通期計画')
for y in (2025, 2026):
    print(f'   H1 FY{y}: NTTグループ/売上 {S[("h1_sales_ntt_group",y)]/S[("h1_sales_total",y)]*100:.1f}%')
    for s in ('telecom_infra','social_infra','system'):
        print(f'     {s}: 利益率 {S[(f"h1_seg_profit_{s}",y)]/S[(f"h1_seg_sales_{s}",y)]*100:.1f}%')
a, b = S[('fy_sales_ntt_group_newseg',2025)]/S[('fy_sales_total',2025)], S[('plan_sales_ntt_group_newseg',2026)]/S[('plan_sales_total',2026)]
print(f'   通期 NTTグループ比率 FY2025実績 {a*100:.1f}% → FY2026計画 {b*100:.1f}% （{(b-a)*100:+.1f}pt）')
dn, dd = math.log(229000/218400), math.log(750000/787700)
print(f'   計画の分解 Δln分子 {dn:+.3f} Δln分母 {dd:+.3f} → 分子寄与 {dn/(dn-dd)*100:.0f}%')
print(f'   H1研究開発費 730 / H1売上 {S[("h1_sales_total",2026)]:,.0f} = {730/346471*100:.2f}%（年率換算の単純2倍 1,460百万円）')
print('[D] 本体/連結の年次弾性（人員）と子会社側売上')
for y in range(2010, 2026):
    ec = math.log(f(y,'emp_cons')/f(y-1,'emp_cons')); ep = math.log(f(y,'emp_parent')/f(y-1,'emp_parent'))
    print(f'   FY{y}: 連結人員 {ec:+.3f}  本体人員 {ep:+.3f}  本体売上/連結 {f(y,"sales_parent")/f(y,"sales_cons")*100:.1f}%')
sub = lambda y: f(y,'sales_cons')-f(y,'sales_parent')
print(f'   子会社側売上（内部取引控除前の概算）FY2019 {sub(2019):,.0f} → FY2025 {sub(2025):,.0f}；連結増分に占める比率 {(sub(2025)-sub(2019))/(f(2025,"sales_cons")-f(2019,"sales_cons"))*100:.0f}%')
