"""RUN-HVC-G-01: 粗利率と受注残カバレッジ（期首繰越/当期売上）の関係、形成期間外での検証、同業横断。
ネットワーク呼び出しなし。入力: input_margin_backlog.csv, input_peer_h1.csv。出力: output.txt"""
import csv, math, os
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, 'input_margin_backlog.csv'), encoding='utf-8')))
def f(x): return float(x) if x not in ('', None) else None
def pearson(a, b):
    n = len(a); ma = sum(a)/n; mb = sum(b)/n
    sa = math.sqrt(sum((x-ma)**2 for x in a)); sb = math.sqrt(sum((y-mb)**2 for y in b))
    return sum((x-ma)*(y-mb) for x, y in zip(a, b))/(sa*sb) if sa and sb else float('nan')
out = []
for comp in ('TAKASAGO', 'SANKI'):
    r = [x for x in rows if x['company'] == comp and x['period'].startswith('FY')]
    byfy = {int(x['period'][2:]): x for x in r}
    out.append(f'== {comp} 年次（{r[0]["scope"]}）: FY, 売上, 粗利率%, 期首繰越/売上(年), 受注/売上')
    series = []
    for fy in sorted(byfy):
        x = byfy[fy]; rev, gp = f(x['revenue']), f(x['gross_profit'])
        prev = byfy.get(fy-1); bl0 = f(prev['backlog_end']) if prev else None
        gm = 100*gp/rev if rev and gp else None
        cov = bl0/rev if (bl0 and rev) else None
        bb = f(x['orders'])/rev if (x['orders'] and rev) else None
        series.append((fy, gm, cov, bb))
        out.append(f'  FY{fy}: rev={rev} gm={gm and round(gm,1)} cov={cov and round(cov,2)} book_to_bill={bb and round(bb,2)}')
    for label, lo, hi in (('形成期間外 FY2013-2020', 2013, 2020), ('形成期間 FY2021-2025', 2021, 2025), ('全期間', 2013, 2025)):
        pts = [(gm, cov) for fy, gm, cov, bb in series if lo <= fy <= hi and gm is not None and cov is not None]
        if len(pts) >= 3:
            out.append(f'  相関(粗利率, 期首カバレッジ) {label}: r={pearson([p[0] for p in pts],[p[1] for p in pts]):.2f} n={len(pts)}')
        pts2 = [(gm, bb) for fy, gm, cov, bb in series if lo <= fy <= hi and gm is not None and bb is not None]
        if len(pts2) >= 3:
            out.append(f'  相関(粗利率, 受注/売上) {label}: r={pearson([p[0] for p in pts2],[p[1] for p in pts2]):.2f} n={len(pts2)}')
    h = {x['period']: x for x in rows if x['company'] == comp and x['period'].startswith('H1')}
    if h:
        g0 = 100*f(h['H1FY2025']['gross_profit'])/f(h['H1FY2025']['revenue']); g1 = 100*f(h['H1FY2026']['gross_profit'])/f(h['H1FY2026']['revenue'])
        out.append(f'  未使用期間 H1FY2026: 粗利率 {g0:.1f}% -> {g1:.1f}% (差 {g1-g0:+.1f}pt), 期末繰越 {h["H1FY2025"]["backlog_end"]} -> {h["H1FY2026"]["backlog_end"]}')
peers = list(csv.DictReader(open(os.path.join(here, 'input_peer_h1.csv'), encoding='utf-8')))
out.append('== 同業横断（中間期、2025年4-9月 vs 2026年4-9月）')
for p in peers:
    g0 = 100*f(p['gp_h1_fy2025'])/f(p['rev_h1_fy2025']); g1 = 100*f(p['gp_h1_fy2026'])/f(p['rev_h1_fy2026'])
    bl = ''
    if p['backlog_h1_fy2026']:
        bl = f" 繰越/年換算売上={f(p['backlog_h1_fy2026'])/(2*f(p['rev_h1_fy2026'])):.2f}年 繰越増減={100*(f(p['backlog_h1_fy2026'])/f(p['backlog_h1_fy2025'])-1):+.1f}%"
    out.append(f"  {p['label']}({p['scope']}): {g0:.1f}% -> {g1:.1f}% ({g1-g0:+.1f}pt){bl}")
# falsifier check H-TAKASAGO-G-01: 単体粗利率が前年から3pt以上低下（2期以内）? H1ベースの暫定判定
t = {x['period']: x for x in rows if x['company']=='TAKASAGO'}
d = 100*f(t['H1FY2026']['gross_profit'])/f(t['H1FY2026']['revenue']) - 100*f(t['H1FY2025']['gross_profit'])/f(t['H1FY2025']['revenue'])
out.append(f'== H-TAKASAGO-G-01 反証条件（3pt以上低下）暫定判定: H1差 {d:+.1f}pt -> {"発動" if d <= -3 else "未発動"}; 20%超維持: {"維持" if 100*f(t["H1FY2026"]["gross_profit"])/f(t["H1FY2026"]["revenue"])>20 else "割れ"}')
open(os.path.join(here, 'output.txt'), 'w', encoding='utf-8').write('\n'.join(out)+'\n')
print('\n'.join(out))
