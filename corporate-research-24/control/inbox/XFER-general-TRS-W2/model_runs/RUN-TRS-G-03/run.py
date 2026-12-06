"""RUN-TRS-G-03: 粗利減少期に販管費は追随して減るか（下方硬直性）。MISIとKANEMATSUの同一資料内の当期/前期ペアで比較。
入力 input.csv（百万円）。ネットワーク呼び出しなし。python3 run.py > output.txt"""
import csv, os
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, 'input.csv'), encoding='utf-8')))
print('company   period    dGP%    dSGA%   SGA/GP   GPdown  SGAfollows(dSGA%<=dGP%)  elasticity(dSGA/dGP)')
for r in rows:
    g, gq, s, sq = (float(r[x]) for x in ('gp', 'gp_prior', 'sga', 'sga_prior'))
    dg = g / gq - 1; ds = s / sq - 1
    down = dg < 0
    follows = (ds <= dg) if down else None
    el = ds / dg if dg != 0 else float('nan')
    print(f"{r['company']:9s} {r['period']:8s} {dg*100:7.1f} {ds*100:7.1f} {s/g*100:7.1f}%  {str(down):6s}  {str(follows):>22s}  {el:8.2f}")
# MISI scale check: parent headcount vs consolidated headcount vs SGA (FY2022->FY2025) and PL FX
sga22, sga25 = 113102, 145713
print(f'MISI SGA FY2022->FY2025: {(sga25/sga22-1)*100:.1f}%  parent headcount 2022-04->2026-04: {(1086/948-1)*100:.1f}%  consolidated headcount: {(10737/9960-1)*100:.1f}%  PL JPY/USD FY2022->FY2025: {(150.77/135.47-1)*100:.1f}%')
