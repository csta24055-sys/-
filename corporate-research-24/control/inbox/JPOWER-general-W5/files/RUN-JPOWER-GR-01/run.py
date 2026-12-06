"""RUN-JPOWER-GR-01: J-POWER annual structure tests (JPOWER-general-W5). stdlib only, no network.
Usage: python3 run.py  (reads input/, writes output/results.md)"""
import csv, os, statistics as st
H = os.path.dirname(os.path.abspath(__file__))
rows = {int(r['fy']): r for r in csv.DictReader(open(os.path.join(H, 'input/jpower_series.csv'), encoding='utf-8'))}
def f(r, k):
    v = r.get(k, '')
    return float(v) if v not in ('', None) else None
# fiscal-year average JPY per USD (Apr t .. Mar t+1)
fx = {}
for r in csv.DictReader(open(os.path.join(H, 'input/EXJPUS.csv'))):
    y, m = int(r['observation_date'][:4]), int(r['observation_date'][5:7])
    try: v = float(r['EXJPUS'])
    except ValueError: continue
    fy = y if m >= 4 else y - 1
    fx.setdefault(fy, []).append(v)
fxa = {k: sum(v) / len(v) for k, v in fx.items() if len(v) == 12}
out = ['# RUN-JPOWER-GR-01 結果', '']
out += ['## A 海外の設備投資比率・利益構成比（セグメント合計比、消去前）', '', '| FY | 海外capex比率% | 送変電capex比率% | 海外利益構成比% | 電気/発電利益構成比% | 周辺利益構成比% | 円/ドル年度平均 |', '|---|---|---|---|---|---|---|']
share = {}
for y in sorted(rows):
    r = rows[y]
    ct, co, ctr = f(r, 'capex_total'), f(r, 'capex_overseas'), f(r, 'capex_transmission')
    st_, so, se, sp = f(r, 'seg_total'), f(r, 'seg_overseas'), f(r, 'seg_electric_or_generation'), f(r, 'seg_peripheral')
    c1 = f'{100*co/ct:.1f}' if ct and co is not None else '—'
    c2 = f'{100*ctr/ct:.1f}' if ct and ctr is not None else '—'
    if st_:
        share[y] = 100 * so / st_
        s1, s2, s3 = f'{100*so/st_:.1f}', f'{100*se/st_:.1f}', f'{100*sp/st_:.1f}'
    else:
        s1 = s2 = s3 = '—'
    out.append(f'| {y} | {c1} | {c2} | {s1} | {s2} | {s3} | {fxa.get(y, float("nan")):.1f} |')
pre = [share[y] for y in (2013, 2014, 2015) if y in share]
post = [share[y] for y in (2017, 2018, 2019, 2020) if y in share]
late = [share[y] for y in (2021, 2022, 2023, 2024, 2025) if y in share]
out += ['', '## B 制度改革前後の海外利益構成比（H-PWR-G-08 予測3）', '',
        f'- 改革前 FY2013〜FY2015（FY2012未取得）: n={len(pre)} 平均 {st.mean(pre):.1f}% 範囲 {min(pre):.1f}〜{max(pre):.1f}',
        f'- 改革後 FY2017〜FY2020（FY2019未取得）: n={len(post)} 平均 {st.mean(post):.1f}% 範囲 {min(post):.1f}〜{max(post):.1f}',
        f'- 改革後の全値が改革前の全値を上回る: {min(post) > max(pre)}（順位による正確確率：n=3,3で1/20=0.05、片側）',
        f'- FY2016〜FY2020の標準偏差 {st.pstdev([share[y] for y in (2016,2017,2018,2020)]):.1f}pt、FY2021〜FY2025の標準偏差 {st.pstdev(late):.1f}pt',
        '']
out += ['## C 海外利益の前年比符号と円/ドル年度平均の変化方向（H-PWR-G-08 予測2）', '', '| 区間 | 海外利益変化(百万円) | 円/ドル変化 | 一致 |', '|---|---|---|---|']
agree = n = 0
for y in sorted(rows):
    if y - 1 in rows and f(rows[y], 'seg_overseas') is not None and f(rows[y - 1], 'seg_overseas') is not None:
        d = f(rows[y], 'seg_overseas') - f(rows[y - 1], 'seg_overseas')
        dfx = fxa[y] - fxa[y - 1]
        ok = (d > 0) == (dfx > 0)
        agree += ok; n += 1
        out.append(f'| FY{y-1}→FY{y} | {d:+,.0f} | {dfx:+.1f} | {"○" if ok else "×"} |')
out += ['', f'- 一致 {agree}/{n}（円安＝円/ドル上昇を海外利益増と対応させる）', '']
out += ['## D 人員：連結・提出会社・出向人員等（H-PWR-G-10、H-XG-02）', '', '| FY | 連結 | 提出会社(就業) | 出向人員等 | 提出会社在籍計(就業+出向) |', '|---|---|---|---|---|']
for y in sorted(rows):
    r = rows[y]; c, p, s = f(r, 'employees_consolidated'), f(r, 'employees_parent'), f(r, 'seconded_parent')
    out.append(f'| {y} | {c:,.0f} | {p:,.0f} | {"—" if s is None else f"{s:,.0f}"} | {"—" if s is None else f"{p+s:,.0f}"} |')
def ch(a, b, k): return 100 * (f(rows[b], k) / f(rows[a], k) - 1)
out += ['', f'- 境界変更を含まない窓 FY2014→FY2019：連結 {ch(2014,2019,"employees_consolidated"):+.1f}%、提出会社 {ch(2014,2019,"employees_parent"):+.1f}%',
        f'- 分社後の窓 FY2020→FY2025：連結 {ch(2020,2025,"employees_consolidated"):+.1f}%、提出会社 {ch(2020,2025,"employees_parent"):+.1f}%',
        f'- GENEX取得年 FY2023→FY2024：連結 {ch(2023,2024,"employees_consolidated"):+.1f}%、提出会社 {ch(2023,2024,"employees_parent"):+.1f}%',
        f'- 提出会社在籍計 FY2018→FY2021：{100*((f(rows[2021],"employees_parent")+f(rows[2021],"seconded_parent"))/(f(rows[2018],"employees_parent")+f(rows[2018],"seconded_parent"))-1):+.1f}%', '']
out += ['## E 平均年間給与（同一基準＝管理職等除外：FY2014〜FY2022、FY2023以降は管理職を含む）', '']
for y in sorted(rows):
    a, b = f(rows[y], 'salary_parent_excl_mgr'), f(rows[y], 'salary_parent_incl_mgr')
    if a or b: out.append(f'- FY{y}: {"除外基準 "+format(a,",.0f") if a else ""}{"含む基準 "+format(b,",.0f") if b else ""}')
out += [f'- FY2018→FY2022（同一基準）: {100*(f(rows[2022],"salary_parent_excl_mgr")/f(rows[2018],"salary_parent_excl_mgr")-1):+.1f}%', '']
out += ['## F 自己資本比率（連結）の最大低下幅（H-XG-04）', '']
eq = [(y, f(rows[y], 'equity_ratio_consolidated')) for y in sorted(rows)]
drops = [(eq[i][0], eq[i][1] - eq[i-1][1]) for i in range(1, len(eq))]
w = min(drops, key=lambda t: t[1]); u = max(drops, key=lambda t: t[1])
out += [f'- 系列 FY2010〜FY2025: ' + ', '.join(f'{y}:{v}' for y, v in eq), f'- 最大の前年差低下 FY{w[0]}: {w[1]:+.1f}pt／最大上昇 FY{u[0]}: {u[1]:+.1f}pt', '']
dom = {y: f(rows[y], 'seg_electric_or_generation') for y in rows if f(rows[y], 'seg_electric_or_generation') is not None}
p1 = [dom[y] for y in (2013, 2014, 2015)]; p2 = [dom[y] for y in sorted(dom) if y >= 2016]
out += ['## G 国内電気（FY2024以降は発電）セグメント利益の変動', '', f'- FY2013〜FY2015: 平均 {st.mean(p1):,.0f} 変動係数 {st.pstdev(p1)/st.mean(p1):.2f}', f'- FY2016〜FY2025（取得年のみ、区分変更を跨ぐ）: 平均 {st.mean(p2):,.0f} 変動係数 {st.pstdev(p2)/st.mean(p2):.2f}', '']
open(os.path.join(H, 'output/results.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
