"""RUN-TRG-G-03: 利益変動の分解（伊藤忠の資源/非資源・一過性）とクラスタの損失同期性。ネットワーク不使用。"""
import csv, pathlib, statistics as st
D = pathlib.Path(__file__).parent
out = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)
m = {}
for r in csv.DictReader(open(D/'input_itochu_metrics.csv', encoding='utf-8')):
    if r['fy'].isdigit(): m.setdefault(r['metric'], {})[int(r['fy'])] = float(r['value'])
yrs = [y for y in range(2015, 2026) if all(y in m[k] for k in ('net_income_nonresource', 'net_income_resource', 'one_off_gain_loss', 'net_income_attributable'))]
P('# A. 伊藤忠 FY2015-2025: 資源・非資源純利益の前年差（億円）と変化率')
dn, dr, rn, rr, dni, doo = [], [], [], [], [], []
for y in yrs[1:]:
    n0, n1 = m['net_income_nonresource'][y-1], m['net_income_nonresource'][y]
    r0, r1 = m['net_income_resource'][y-1], m['net_income_resource'][y]
    dn.append(n1-n0); dr.append(r1-r0); rn.append(n1/n0-1); rr.append(r1/r0-1)
    dni.append(m['net_income_attributable'][y]-m['net_income_attributable'][y-1]); doo.append(m['one_off_gain_loss'][y]-m['one_off_gain_loss'][y-1])
    P(f'FY{y}: 非資源Δ={n1-n0:+.0f}({(n1/n0-1)*100:+.1f}%) 資源Δ={r1-r0:+.0f}({(r1/r0-1)*100:+.1f}%) 純利益Δ={dni[-1]:+.0f} 一過性Δ={doo[-1]:+.0f}')
P(f'SD(変化率) 非資源={st.pstdev(rn)*100:.1f}% 資源(全年)={st.pstdev(rr)*100:.1f}% 資源(FY2017以降:基数効果除外)={st.pstdev(rr[1:])*100:.1f}%')
P(f'SD(絶対差,億円) 非資源={st.pstdev(dn):.0f} 資源={st.pstdev(dr):.0f}')
def corr(a, b):
    ma, mb = st.mean(a), st.mean(b)
    return sum((x-ma)*(y-mb) for x, y in zip(a, b))/((sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))**0.5)
P(f'corr(非資源Δ, 資源Δ)={corr(dn, dr):.2f}')
# H-MARUBENI-G-01 転用: 純利益の前年差のうち一過性差で説明される割合
ss_tot = sum(x*x for x in dni); ss_res = sum((x-y)**2 for x, y in zip(dni, doo))
share_major = sum(1 for x, y in zip(dni, doo) if abs(y) > abs(x-y))
P(f'# B. H-MARUBENI-G-01転用（伊藤忠）: 1-SS(純利益Δ-一過性Δ)/SS(純利益Δ)={1-ss_res/ss_tot:.2f}; 一過性Δの絶対値が実態Δを上回った年={share_major}/{len(dni)}')
for y, x, z in zip(yrs[1:], dni, doo):
    P(f'  FY{y}: 純利益Δ={x:+.0f} 一過性Δ={z:+.0f} 実態Δ={x-z:+.0f} -> {"一過性主導" if abs(z) > abs(x-z) else "実態主導"}')
P('')
P('# C. クラスタの損失・大幅減益年の同期性（親会社帰属当期利益、前年比-30%以下または損失）')
rows = list(csv.DictReader(open(D/'input_panel.csv', encoding='utf-8')))
by = {}
for r in rows:
    if r['ni_attr_mn']: by.setdefault(r['company_id'], {})[int(r['fy'])] = float(r['ni_attr_mn'])
hits = {}
for c, d in by.items():
    for y in sorted(d):
        if y-1 in d and (d[y] < 0 or (d[y-1] > 0 and d[y]/d[y-1]-1 <= -0.30)):
            hits.setdefault(y, []).append(c)
for y in sorted(hits):
    cover = [c for c in by if y in by[c] and y-1 in by[c]]
    P(f'FY{y}: {len(hits[y])}/{len(cover)}社 {hits[y]}')
P('注: 資源価格下落年（FY2014-2015）とコロナ・油価急落年（FY2019-2020）に集中するかを見る。')
(D/'output.txt').write_text('\n'.join(out)+'\n', encoding='utf-8')
