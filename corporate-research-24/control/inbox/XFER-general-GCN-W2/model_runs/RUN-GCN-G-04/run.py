"""RUN-GCN-G-04: 非建設利益の緩衝（H-SHIMIZU-G-01の未使用期間検証と大成への転用）と鹿島海外セグメントの変動（H-KAJIMA-G-02）。
入力: input_segments.csv（有報本文のセグメント記述。前年比からの逆算値を含む）。ネットワーク不使用。出力: output.txt
"""
import csv, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
d = {}
for r in csv.DictReader(open(os.path.join(HERE, 'input_segments.csv'), encoding='utf-8')):
    d[(r['company'], r['series'], int(r['fy']))] = float(r['value_oku_yen'])
out = []; p = out.append
def corr(a, b):
    ma, mb = st.mean(a), st.mean(b)
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    den = (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5
    return num / den if den else float('nan')
for co in ('SHIMIZU', 'TAISEI'):
    p(f'== {co}: 建設利益 vs 投資開発(開発)利益 [億円]')
    ys = sorted(y for (c, s, y) in d if c == co and s == 'construction_segment_profit')
    dc, di = [], []
    for y in ys:
        c = d[(co, 'construction_segment_profit', y)]; i = d.get((co, 'invdev_segment_profit', y))
        line = f'  {y} 建設 {c:8.1f} 開発 {i if i is not None else float("nan"):8.1f}'
        if (co, 'construction_segment_profit', y - 1) in d:
            gc = c / d[(co, 'construction_segment_profit', y - 1)] - 1
            line += f' | 建設前年比 {gc * 100:+7.1f}%'
            if i is not None and (co, 'invdev_segment_profit', y - 1) in d:
                gi = i / d[(co, 'invdev_segment_profit', y - 1)] - 1
                line += f' 開発前年比 {gi * 100:+7.1f}%'
                dc.append(c - d[(co, 'construction_segment_profit', y - 1)]); di.append(i - d[(co, 'invdev_segment_profit', y - 1)])
                if abs(gc) >= 0.30:
                    line += ' [建設±30%年: 予測は開発±10%以内 → ' + ('適合' if abs(gi) <= 0.10 else '不適合') + ']'
        p(line)
    if len(dc) >= 3:
        p(f'  前年差の相関 r(Δ建設, Δ開発) = {corr(dc, di):+.3f} (n={len(dc)}); 相殺率 Σ(Δ開発 | Δ建設<0)/Σ|Δ建設<0| = {sum(b for a, b in zip(dc, di) if a < 0) / sum(-a for a in dc if a < 0):.2f}')
p('== KAJIMA 海外関係会社セグメント')
ys = sorted(y for (c, s, y) in d if c == 'KAJIMA' and s == 'overseas_sales')
mg = []; gr = []
for y in ys:
    s_ = d[('KAJIMA', 'overseas_sales', y)]; pr = d[('KAJIMA', 'overseas_op_profit', y)]
    mg.append(pr / s_ * 100)
    g = pr / d[('KAJIMA', 'overseas_op_profit', y - 1)] - 1 if ('KAJIMA', 'overseas_op_profit', y - 1) in d else None
    if g is not None: gr.append(g)
    p(f'  {y} 売上 {s_:7.0f} 営業利益 {pr:5.0f} 利益率 {pr / s_ * 100:4.2f}%' + (f' 利益前年比 {g * 100:+6.1f}%' if g is not None else ''))
p(f'  利益率 平均 {st.mean(mg):.2f}% 標準偏差 {st.pstdev(mg):.2f}pt; 利益前年比の絶対値中央値 {st.median([abs(x) for x in gr]) * 100:.0f}%')
p(f'  売上 FY2015→FY2025 倍率 {d[("KAJIMA","overseas_sales",2025)] / d[("KAJIMA","overseas_sales",2015)]:.2f} / 利益倍率 {d[("KAJIMA","overseas_op_profit",2025)] / d[("KAJIMA","overseas_op_profit",2015)]:.2f}')
open(os.path.join(HERE, 'output.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
