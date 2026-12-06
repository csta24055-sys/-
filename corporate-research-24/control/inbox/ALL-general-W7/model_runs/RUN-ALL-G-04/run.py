"""RUN-ALL-G-04: 還元された反例12件の再検定のための算術（台帳の数値の再計算）。
[A] 自己資本比率のショックと回復（全社、連続年のみ）: H-XG-04 → H-KEPCO-GR-02 の規則「回復年数≈低下幅÷底から3年の平均上昇速度（0.5〜2倍）」
[B] 中計成長投資の実行率の定義依存（H-XG-03, H-HVC-G-009, H-TRS-G-07）
[C] 空調設備の受注残局面での売上/人と利益率（H-HVC-G-002）: 量（売上/人）か価格（利益率）か
[D] 専門工事層のコスト急騰期FY2020→FY2022の利益率変化の範囲依存（H-XG-01）
入力: input/metrics_snapshot.csv（RUN-ALL-G-01と同じ抽出）, input/capital_events.csv, input/investment_plans.csv（本タスクの符号化、根拠ID付き）
手順: python3 run.py > output.txt"""
import csv, re, math, statistics, collections
from pathlib import Path
D = Path(__file__).parent / 'input'
rows = list(csv.DictReader(open(D/'metrics_snapshot.csv', encoding='utf-8')))
EV = list(csv.DictReader(open(D/'capital_events.csv', encoding='utf-8')))
PL = list(csv.DictReader(open(D/'investment_plans.csv', encoding='utf-8')))
HALF = re.compile(r'中間|上期|上半期|4-9|4〜9|半期|第2四半期|interim|予想|計画|目標')
def fy(p):
    for pat, adj in ((r'FY\s?(\d{4})', 0), (r'(\d{4})年度', 0), (r'(\d{4})年3月期', -1)):
        m = re.search(pat, p)
        if m: return int(m.group(1)) + adj
    return None
def num(v):
    try: return float(str(v).replace(',', ''))
    except ValueError: return None
def series(cid, var, scope_req=None, metric=None):
    out = {}
    for r in rows:
        if r['company_id'] != cid or r['var'] != var or HALF.search(r['period']): continue
        if metric and r['metric'] != metric: continue
        if scope_req and scope_req not in (r['scope'] or ''): continue
        if var == 'equity_ratio' and '単体' in (r['scope'] or ''): continue
        y = fy(r['period']); v = num(r['value'])
        if y is None or v is None or y >= 2026: continue
        out.setdefault(y, (v, r['id']))
    return dict(sorted(out.items()))
print('# [A] 自己資本比率のショック（前年比−1pt以上を含む低下局面）と回復（連続年のみ）')
evs = collections.defaultdict(list)
for e in EV: evs[e['company_id']].append(e)
resA = []
for cid in sorted({r['company_id'] for r in rows if r['var'] == 'equity_ratio'}):
    er = series(cid, 'equity_ratio')
    ni = series(cid, 'net_income')
    ys = sorted(er)
    i = 1
    while i < len(ys):
        y0, y1 = ys[i-1], ys[i]
        if y1 - y0 == 1 and er[y1][0] - er[y0][0] <= -1.0:
            peak_y = y0; j = i
            while j + 1 < len(ys) and ys[j+1] - ys[j] == 1 and er[ys[j+1]][0] < er[ys[j]][0]: j += 1
            tr_y = ys[j]; drop = er[tr_y][0] - er[peak_y][0]
            # 回復年：底より後の観測年で初めてピーク以上となった年（欠測年をまたぐ場合は gap=True、実回復年数は上限値）
            rec = next((t for t in ys if t > tr_y and er[t][0] >= er[peak_y][0] - 1e-9), None)
            gap = bool(rec) and any(u not in er for u in range(tr_y, rec + 1))
            after = [er[t][0] for t in ys if tr_y < t <= tr_y + 3 and all(u in er for u in range(tr_y, t+1))]
            speed = (after[-1] - er[tr_y][0]) / len(after) if after else None
            pred = (-drop / speed) if speed and speed > 0 else None
            actual = (rec - tr_y) if rec else None
            nis = [ni[t][0] for t in range(tr_y, (rec or tr_y + 3) + 1) if t in ni]
            gpos = all(x > 0 for x in nis) if nis else None
            ext = [e['type'] + ':' + e['fy'] for e in evs[cid] if peak_y <= int(e['fy']) <= (rec or tr_y + 3)]
            ratio = (actual / pred) if actual and pred else None
            resA.append((cid, peak_y, tr_y, round(drop, 2), rec if not gap else f'{rec}(欠測あり)', actual, None if speed is None else round(speed, 2), None if pred is None else round(pred, 2), None if ratio is None else round(ratio, 2), gpos, ';'.join(ext), er[peak_y][1], er[tr_y][1]))
            i = j + 1
        else:
            i += 1
for r in resA: print(r)
print('列: 会社, ピーク年, 底年, 低下pt, 回復年, 実回復年数, 底から3年平均上昇pt/年, 予測年数, 実/予測, 回復期の当期利益>0, 期間内の資本事象, ピークID, 底ID')
ok = [r for r in resA if r[8] is not None and not r[10]]
print('増資・資本性調達・政策要因のない回復事例:', len(ok), ' 0.5〜2倍に入る:', sum(1 for r in ok if 0.5 <= r[8] <= 2.0), [(r[0], r[1], r[8]) for r in ok])
print('未回復の低下局面（観測終端まで）:', [(r[0], r[1], r[2], r[3], r[10]) for r in resA if r[4] is None])
print('注：KAJIMA FY2021→FY2022の低下の要因（自己株式取得・総資産の増加等）は台帳で未確認のため事象を符号化していない。')
print('\n# [B] 中計成長投資の実行率（定義別）')
for p in PL:
    pa, ex, el = num(p['plan_amount_oku']), num(p['executed_oku']), num(p['elapsed_fraction'])
    rate = ex / pa if pa else None
    pro = rate / el if rate is not None and el else None
    print(f"{p['company_id']} {p['plan']} [{p['definition']}] 実行{ex}/{pa}億円 率={None if rate is None else round(rate,3)} 経過{el} 経過按分={None if pro is None else round(pro,2)} 根拠={p['basis_ids']}")
print('\n# [C] 空調設備：受注残局面の売上/人と利益率（連結）')
for cid, pm in (('SANKI', 'ordinary_profit'), ('TAKASAGO', 'ordinary_income')):
    rv = series(cid, 'revenue', '連結', 'net_sales'); em = series(cid, 'emp_cons', '連結'); pr = series(cid, 'profit', '連結', pm)
    print(cid)
    prev = None
    for y in sorted(set(rv) & set(em) & set(pr)):
        spe = rv[y][0] / em[y][0]; mg = 100 * pr[y][0] / rv[y][0]
        line = f'  FY{y}: 売上/人={spe:.1f}百万円 経常利益率={mg:.2f}% (IDs {rv[y][1]},{em[y][1]},{pr[y][1]})'
        if prev and y - prev[0] == 1: line += f'  Δ売上/人={spe-prev[1]:+.1f} Δ利益率={mg-prev[2]:+.2f}pt'
        print(line); prev = (y, spe, mg)
gp_c = series('SHINRYO', 'revenue', '連結', 'net_sales')
print('\n# [D] 専門工事層 FY2020→FY2022 の利益率変化（範囲別、台帳から再計算できる社）')
def m(cid, num_metric, den_metric, scope, var_num='profit'):
    out = {}
    for r in rows:
        pass
    return out
gp = {}
for r in rows:
    if r['company_id'] == 'SHINRYO' and r['metric'] in ('gross_profit',) : pass
import itertools
shin = collections.defaultdict(dict)
for r in rows:
    if r['company_id'] == 'SHINRYO' and r['var'] == 'revenue' and r['metric'] == 'net_sales':
        y = fy(r['period']); shin[('sales', 'cons' if '連結' in r['scope'] else 'solo')][y] = (num(r['value']), r['id'])
for sc, v in shin.items(): pass
EXEO_r = series('EXEO', 'revenue', '連結'); EXEO_o = series('EXEO', 'op_profit', '連結', 'consolidated_operating_income')
for y in (2020, 2021, 2022):
    if y in EXEO_r and y in EXEO_o: print(f'EXEO FY{y} 連結営業利益率 {100*EXEO_o[y][0]/EXEO_r[y][0]:.2f}% ({EXEO_r[y][1]},{EXEO_o[y][1]})')
KD_r = series('KANDENKO', 'revenue', '連結', 'consolidated_net_sales'); KD_o = series('KANDENKO', 'op_profit', '連結', 'consolidated_operating_income')
for y in (2019, 2020, 2021, 2022):
    if y in KD_r and y in KD_o: print(f'KANDENKO FY{y} 連結営業利益率 {100*KD_o[y][0]/KD_r[y][0]:.2f}% ({KD_r[y][1]},{KD_o[y][1]})')
TK_r = series('TAKASAGO', 'revenue', '連結', 'net_sales'); TK_o = series('TAKASAGO', 'profit', '連結', 'ordinary_income')
for y in (2019, 2020, 2021, 2022, 2023):
    if y in TK_r and y in TK_o: print(f'TAKASAGO FY{y} 連結経常利益率 {100*TK_o[y][0]/TK_r[y][0]:.2f}% ({TK_r[y][1]},{TK_o[y][1]})')
