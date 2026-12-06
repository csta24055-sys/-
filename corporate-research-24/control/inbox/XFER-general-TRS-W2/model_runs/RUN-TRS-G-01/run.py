"""RUN-TRS-G-01: 運転資本(営業債権+棚卸資産)の変化は収益(価格×数量)と利益のどちらに符号が一致するか。
入力: input.csv（会社開示値、百万円）。ネットワーク呼び出しなし。python3 run.py > output.txt"""
import csv, os
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, 'input.csv'), encoding='utf-8')))
def f(x): return float(x) if x not in ('', None) else None
for co in ('MISI', 'KANEMATSU'):
    rs = [r for r in rows if r['company'] == co]
    print(f'== {co}')
    print('period  WC(AR+Inv)  WC/rev  netWC(AR+Inv-AP)  dRev%   dWC%   dProfit%  sign(dWC)=sign(dRev)  sign(dWC)=sign(dProfit)  netDER  BSfx')
    prev = None; m_rev = m_pro = n = 0
    for r in rs:
        rev, ar, inv, ap, pr = (f(r[k]) for k in ('revenue', 'trade_receivables', 'inventories', 'trade_payables', 'profit_owners'))
        wc = ar + inv; nwc = wc - ap
        half = r['period'].endswith('H1')
        ratio = wc / (rev * (2 if half else 1))
        line = f"{r['period']:8s} {wc:10.0f}  {ratio:6.3f}  {nwc:10.0f}"
        if prev and not half:
            drev = rev / prev['rev'] - 1; dwc = wc / prev['wc'] - 1; dpr = pr / prev['pr'] - 1
            a = (dwc > 0) == (drev > 0); b = (dwc > 0) == (dpr > 0)
            n += 1; m_rev += a; m_pro += b
            line += f"  {drev*100:6.1f} {dwc*100:6.1f} {dpr*100:8.1f}  {str(a):>20s}  {str(b):>22s}"
        elif prev and half:
            dwc = wc / prev['wc'] - 1
            line += f"  {'(H1)':>6s} {dwc*100:6.1f} {'(H1)':>8s}  {'n/a':>20s}  {'n/a':>22s}"
        else:
            line += ' ' * 70
        line += f"  {r['net_der'] or 'NA':>6s}  {r['bs_fx_jpy_usd'] or '-'}"
        print(line)
        if not half:
            prev = {'rev': rev, 'wc': wc, 'pr': pr}
        else:
            prev = {'rev': rev, 'wc': wc, 'pr': pr}
    print(f'sign match WC~revenue: {m_rev}/{n}; WC~profit: {m_pro}/{n}')
# FX check for MISI: change in WC vs change in period-end JPY/USD
print('== MISI FX check (period-end rate change vs WC change)')
ms = [r for r in rows if r['company'] == 'MISI']
for a, b in zip(ms, ms[1:]):
    wa = f(a['trade_receivables']) + f(a['inventories']); wb = f(b['trade_receivables']) + f(b['inventories'])
    print(f"{b['period']:8s} dFX%={(f(b['bs_fx_jpy_usd'])/f(a['bs_fx_jpy_usd'])-1)*100:6.1f}  dWC%={(wb/wa-1)*100:6.1f}")
# Kanematsu FY2024 held-for-sale adjustment (receivables 9,217 moved to disposal group, C-TRS-G-010)
k24 = 254127 + 155597 + 9217; k23 = 287119 + 158784
print(f'== KANEMATSU FY2024 WC change adjusted for disposal group receivables: {(k24/k23-1)*100:.1f}% (unadjusted {((254127+155597)/k23-1)*100:.1f}%)')
