"""RUN-ALL-GF2-02: 三機の受注残の厚い年の量（売上/人）と価格（経常利益率）。RUN-ALL-GF-02 [C] の訂正版（AUD-ALL-GEN-R-01）。
変更点: (1) 期首受注残/売上を正本 RUN-SANKI-GR-01 [1] の系列から取る（RUN-ALL-GF-02 は FY2024 を「台帳になし」としていた。正しくは0.79）。
        (2) FY2020（売上 M-HVC-G-023、経常 M-HVC-E-087、連結人員 M-HVC-G-082）を加え、FY2021の前年比を計算する。
定義: 受注残の厚い年＝期首受注残/売上が FY2011〜FY2024 の平均（0.69）を上回る年。予測2（H-HVC-G-002）の成立＝その年の売上/人の前年比が正。
手順: python3 extract.py && python3 run.py > output.txt"""
import csv
from pathlib import Path
R = list(csv.DictReader(open(Path(__file__).parent / 'input/sanki_obs.csv', encoding='utf-8')))
mean = float(next(r for r in R if r['fy'].startswith('mean'))['backlog_cover_open'])
rows = [r for r in R if r['fy'].isdigit()]
print(f'# 三機（連結）。期首受注残/売上の過去平均（FY2011〜FY2024）={mean:.2f}')
prev = None; thick = []
for r in rows:
    y = int(r['fy']); s = float(r['sales']); o = float(r['ordinary']); e = float(r['emp_cons'])
    rpe = s / e; m = 100 * o / s; cov = float(r['backlog_cover_open']) if r['backlog_cover_open'] else None
    t = cov is not None and cov > mean
    out = f"FY{y}: 売上/人={rpe:.1f}百万円 経常利益率={m:.2f}% 期首受注残/売上={cov} {'厚い' if t else ''} (売上{r['sales_id']}, 経常{r['ordinary_id']}, 人員{r['emp_basis']})"
    if prev:
        d_rpe = 100 * (rpe / prev[0] - 1); d_m = m - prev[1]; out += f"  Δ売上/人={d_rpe:+.1f}% Δ利益率={d_m:+.2f}pt"
        if t: thick.append((y, d_rpe, d_m))
    print(out); prev = (rpe, m)
print(f'\n# 受注残の厚い年（FY2021〜FY2025、前年比が計算できる年）: {len(thick)}年')
for y, a, b in thick: print(f"FY{y}: 量{'↑' if a > 0 else '↓'}({a:+.1f}%) 価格{'↑' if b > 0 else '↓'}({b:+.2f}pt)")
print('量と価格がともに上昇:', [y for y, a, b in thick if a > 0 and b > 0])
print('量のみ低下・価格上昇:', [y for y, a, b in thick if a <= 0 and b > 0])
print('ともに低下:', [y for y, a, b in thick if a <= 0 and b <= 0])
print('予測2（売上/人の上昇）が成立した年:', [y for y, a, b in thick if a > 0], f'/ {len(thick)}')
