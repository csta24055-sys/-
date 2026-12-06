"""RUN-PWR-G-02: 電力4社 W1候補仮説の構造的検定（過程追跡＋小標本の記述統計）。
入力は input/ のみ（ネットワーク不使用）。python3 run.py で output/results.md を再生成。"""
import csv, pathlib
H = pathlib.Path(__file__).resolve().parent
I, O = H / 'input', H / 'output'
O.mkdir(exist_ok=True)
rd = lambda n: list(csv.DictReader(open(I / n, encoding='utf-8')))
L = ['# RUN-PWR-G-02 結果', '']

# A. TEPCO: equity ratio <25% と 売却/JV移管の年次対応（H-TEPCO-G-01 予測1）
rows = rd('tepco_equity_divest.csv')
L += ['## A. TEPCO 自己資本比率<25%の年度と売却・JV移管（沿革ベース）', '',
      '| FY | 自己資本比率 | 売却 | JV移管 | 成長取得 | 予測1(売却≥1)充足 |', '|---|---|---|---|---|---|']
low = hit = hit_any = 0
for r in rows:
    eq = float(r['equity_ratio_pct']) if r['equity_ratio_pct'] else None
    d, j, g = int(r['divestiture_events']), int(r['jv_transfer_events']), int(r['growth_acquisition_events'])
    ok = ''
    if eq is not None and eq < 25:
        low += 1; hit += d >= 1; hit_any += (d + j) >= 1; ok = 'yes' if d >= 1 else 'NO'
    L.append(f"| {r['fy']} | {eq if eq is not None else '—'} | {d} | {j} | {g} | {ok} |")
L += ['', f'自己資本比率<25%の年度 {low} 年のうち、関係会社株式の売却が記録された年 {hit} 年（{hit/low:.0%}）、売却またはJV移管 {hit_any} 年（{hit_any/low:.0%}）。',
      '比率≥25%のFY2024にも売却あり。事故前FY2007にも全数譲渡2件（機構なし）。FY2022は比率22.8%で海外企業取得（成長M&A）と売却が同年に併存。', '']

# B. TEPCO capex increase decomposition (予測2)
c = {int(r['fy']): r for r in rd('tepco_capex_segment.csv')}
dt = int(c[2025]['capex_consolidated']) - int(c[2016]['capex_consolidated'])
dpg = int(c[2025]['pg_total']) - int(c[2016]['pg_total'])
dhd = int(c[2025]['hd_total']) - int(c[2016]['hd_total'])
dnu = int(c[2025]['hd_nuclear']) - int(c[2016]['hd_nuclear'])
L += ['## B. TEPCO 設備投資増加の分解 FY2016→FY2025（セグメント間消去前）', '',
      f'連結増加 {dt:,} 百万円。PG増加 {dpg:,}（{dpg/dt:.0%}）、HD計増加 {dhd:,}（{dhd/dt:.0%}、うち原子力 {dnu:,}＝{dnu/dt:.0%}）。',
      'PG＋HD原子力の合計寄与：' + f'{(dpg+dnu)/dt:.0%}', '']

# C. JERA持分（TEPCO: F&P）と小売の同符号性（H-CHUBU-G-02 予測1）
fuel = {int(r['fy']): float(r['lng_jpy_per_mmbtu']) for r in rd('fuel_fy_from_RUN-PWR-G-01.csv')}
L += ['## C. JERA持分系セグメントと小売セグメントの符号（燃料価格急変年を含む）', '',
      '| 社 | FY | ΔLNG円建(%) | JERA/F&P(億円) | 小売(億円) | 送配電(億円) | 同符号 | 逆算値 |', '|---|---|---|---|---|---|---|---|']
same = tot = 0
for r in rd('segment_jera_retail.csv'):
    fy = int(r['fy']); j = float(r['jera_or_fp_oku']); m = float(r['retail_oku'])
    dl = (fuel[fy] / fuel[fy - 1] - 1) * 100
    s = (j > 0) == (m > 0)
    if abs(dl) >= 20: tot += 1; same += s
    L.append(f"| {r['company']} | {fy} | {dl:+.0f} | {j:.0f} | {m:.0f} | {r['grid_oku'] or '—'} | {'同' if s else '逆'} | {'逆算' if r['derived']=='1' else ''} |")
L += ['', f'|ΔLNG|≥20%の年（燃料急変年）{tot} 件中、JERA系と小売が同符号 {same} 件。', '']

# D. 分社時の人員
L += ['## D. 事業境界変更時の連結・単体人員と単体平均給与', '', '| 社 | 事象 | 連結変化 | 単体変化 | 単体給与変化 | 注 |', '|---|---|---|---|---|---|']
for r in rd('separation_employees.csv'):
    cb, ca = int(r['consolidated_before']), int(r['consolidated_after'])
    pc = f"{(int(r['parent_after'])/int(r['parent_before'])-1):+.0%}" if r['parent_before'] else '—'
    sc = f"{(int(r['parent_salary_after'])/int(r['parent_salary_before'])-1):+.1%}" if r['parent_salary_before'] and r['parent_salary_after'] else '—'
    L.append(f"| {r['company']} | {r['event']} | {(ca/cb-1):+.1%} | {pc} | {sc} | {r['salary_basis_note']} |")
L.append('')

# E. J-POWER 海外比率
L += ['## E. J-POWER 海外（＋送変電）設備投資比率とセグメント利益構成', '', '| FY | 海外capex比率 | 海外+送変電capex比率 | 海外利益/セグメント合計 | 発電(電気)利益/合計 |', '|---|---|---|---|---|']
for r in rd('jpower_overseas.csv'):
    ct, co = float(r['capex_total']), float(r['capex_overseas'])
    tr = float(r['capex_transmission']) if r['capex_transmission'] else None
    segs = [float(r[k]) for k in ('seg_electric_or_generation_oku', 'seg_overseas_oku', 'seg_transmission_oku', 'seg_peripheral_oku') if r[k]]
    tot_s = sum(segs)
    L.append(f"| {r['fy']} | {co/ct:.1%} | {((co+tr)/ct) if tr is not None else float('nan'):.1%} | {float(r['seg_overseas_oku'])/tot_s:.0%} | {float(r['seg_electric_or_generation_oku'])/tot_s:.0%} |")
L += ['', '注：FY2021以前は送変電が電気事業セグメントに含まれ、海外+送変電比率は算出不能（nan）。セグメント合計は報告セグメントのみ（調整額除く）。']
(O / 'results.md').write_text('\n'.join(L) + '\n', encoding='utf-8')
print('\n'.join(L))
