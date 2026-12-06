"""RUN-TRS-G-02: 兼松の利益集中（電子・IT/ICT系の構成比）と食料の利益率の持続性を、形成に使っていない期間(FY2009-2022, FY2025)で検証。
入力 input.csv（有報・決算短信のセグメント情報、百万円）。ネットワーク呼び出しなし。"""
import csv, os
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, 'input.csv'), encoding='utf-8')))
print('period  basis                     lead_share  food_margin  pred1(>=50%)  falsifier_zone(<40%)')
for r in rows:
    share = float(r['lead_profit']) / float(r['reportable_total_profit'])
    fm = (float(r['food_profit']) / float(r['food_revenue_total'])) if r['food_revenue_total'] else None
    print(f"{r['period']:7s} {r['basis']:25s} {share*100:9.1f}%  {('%.2f%%' % (fm*100)) if fm is not None else '   NA':>10s}  {str(share>=0.5):>12s}  {str(share<0.4):>20s}")
net = [r for r in rows if r['basis'].startswith('net')]
s = [float(r['lead_profit'])/float(r['reportable_total_profit']) for r in net]
print(f'net-basis FY2020-2025: min {min(s)*100:.1f}% max {max(s)*100:.1f}% periods<50%: {[r["period"] for r,x in zip(net,s) if x<0.5]}')
op = [r for r in rows if r['basis'].startswith('operating')]
s2 = [float(r['lead_profit'])/float(r['reportable_total_profit']) for r in op]
print(f'operating-basis FY2009-2025: min {min(s2)*100:.1f}% max {max(s2)*100:.1f}% periods<50%: {[r["period"] for r,x in zip(op,s2) if x<0.5]}')
