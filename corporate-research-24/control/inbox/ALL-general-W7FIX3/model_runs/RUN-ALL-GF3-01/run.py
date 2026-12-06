"""RUN-ALL-GF3-01（RUN-ALL-GF-02の再実行：住友商事FY2005・FY2006の総資産を入力に追加。AUD-FIN-GEN-02。方法は不変）。元の説明：RUN-ALL-GF-02: 資本回復則の再検定（RUN-ALL-G-04 [A]・[C]の訂正版。AUD-ALL-GEN-01・03・08・13・15）。
[A] 自己資本比率の低下局面（前年比−1pt以上を含む）の全列挙（正本台帳の統合系列。KEPCOのFY2020・FY2022・FY2024はW7FIXの訂正記録で補完済み）。
    予測年数＝低下幅÷底から3年の平均上昇速度、比＝実回復年数/予測年数（RUN-ALL-G-04と同じ定義）。各局面に、資本事象（窓＝ピーク年〜底+3年）、
    分母の膨張（総資産の年増加率≥10%の年が局面内にあるか）、作成・検定での使用歴（input/authorship.csv）を付す。
[N] 判別力：構造のない系列での比の分布（帰無シミュレーション）。低下幅U(1,6)pt、底の後の年変化N(μ,σ²)、μ=0.5〜2、σ=1〜2、各20,000系列、seed=11。
[P3] 外部資本の注入年の上昇幅と前後の平均上昇の比（関電FY2024）を、窓の定義（隣接1年ずつ／前3年・後1年）別に計算。
[C] 三機の売上/人と経常利益率（FY2021〜FY2025の連続年。人員はC-SANKI-GR-015）。
[T] 東電FY2025の経常損益と当期純損益の符号。
入力: input/metrics_snapshot.csv（extract.pyで正本台帳から再生成）, asset_obs.csv（原本からの転記、資料ID・頁付き）, capital_events.csv, authorship.csv, sanki_obs.csv
手順: python3 extract.py [--extra ...] && python3 run.py > output.txt"""
import csv, re, random, statistics, collections
from pathlib import Path
D = Path(__file__).parent / 'input'
rows = list(csv.DictReader(open(D/'metrics_snapshot.csv', encoding='utf-8')))
AO = list(csv.DictReader(open(D/'asset_obs.csv', encoding='utf-8')))
EV = list(csv.DictReader(open(D/'capital_events.csv', encoding='utf-8')))
AU = {(r['company_id'], int(r['peak_fy'])): r['used_by'] for r in csv.DictReader(open(D/'authorship.csv', encoding='utf-8'))}
SK = list(csv.DictReader(open(D/'sanki_obs.csv', encoding='utf-8')))
HALF = re.compile(r'中間|上期|上半期|4-9|4〜9|半期|第2四半期|interim|予想|計画|目標|H1')
def fy(p):
    for pat, adj in ((r'FY\s?(\d{4})', 0), (r'(\d{4})年度', 0), (r'(\d{4})年3月期', -1)):
        m = re.search(pat, p)
        if m: return int(m.group(1)) + adj
    m = re.search(r'(\d{4})[-/年](\d{1,2})', p)
    if m: return int(m.group(1)) - (1 if int(m.group(2)) < 4 else 0)
    return None
def num(v):
    try: return float(str(v).replace(',', ''))
    except ValueError: return None
def series(cid, var, need_cons=False):
    gs = collections.defaultdict(dict)
    for r in rows:
        if r['company_id'] != cid or r['var'] != var or HALF.search(r['period'] + r['metric']): continue
        sc = r['scope'] or ''
        if var == 'equity_ratio' and ('単体' in sc or '提出会社' in sc): continue
        if need_cons and sc and '連結' not in sc: continue
        y = fy(r['period']); v = num(r['value'])
        if y is None or v is None or y >= 2026: continue
        gs[(r['metric'], r['unit'])].setdefault(y, (v, r['id']))
    out = {}
    for g in sorted(gs.values(), key=lambda g: (-len(g), -max(g))):
        for y, val in g.items(): out.setdefault(y, val)
    return dict(sorted(out.items()))
ta_obs = collections.defaultdict(dict)
for r in AO: ta_obs[r['company_id']][int(r['fy'])] = float(r['total_assets_mn'])
evs = collections.defaultdict(list)
for e in EV: evs[e['company_id']].append(e)
print('# [A] 低下局面の全列挙')
res = []
for cid in sorted({r['company_id'] for r in rows if r['var'] == 'equity_ratio'}):
    er = series(cid, 'equity_ratio'); ni = series(cid, 'net_income', True)
    ta = {y: v for y, (v, _) in series(cid, 'total_assets', True).items()}; ta.update(ta_obs.get(cid, {}))
    ys = sorted(er); i = 1
    while i < len(ys):
        y0, y1 = ys[i-1], ys[i]
        if y1 - y0 == 1 and er[y1][0] - er[y0][0] <= -1.0:
            pk = y0; j = i
            while j + 1 < len(ys) and ys[j+1] - ys[j] == 1 and er[ys[j+1]][0] < er[ys[j]][0]: j += 1
            tr = ys[j]; drop = er[tr][0] - er[pk][0]
            rec = next((t for t in ys if t > tr and er[t][0] >= er[pk][0] - 1e-9), None)
            gap = bool(rec) and any(u not in er for u in range(tr, rec + 1))
            after = [er[t][0] for t in ys if tr < t <= tr + 3 and all(u in er for u in range(tr, t + 1))]
            speed = (after[-1] - er[tr][0]) / len(after) if after else None
            pred = (-drop / speed) if speed and speed > 0 else None
            act = (rec - tr) if rec else None
            ratio = act / pred if act and pred else None
            nis = [ni[t][0] for t in range(tr, (rec or tr + 3) + 1) if t in ni]
            win_hi = max(rec or 0, tr + 3)
            ext = [e['type'] + ':' + e['fy'] for e in evs[cid] if pk <= int(e['fy']) <= win_hi]
            gro = [(t, round(100 * (ta[t] / ta[t-1] - 1), 1)) for t in range(pk + 1, tr + 1) if t in ta and t - 1 in ta]
            expn = [t for t, gpc in gro if gpc >= 10]
            res.append(dict(cid=cid, pk=pk, tr=tr, drop=round(drop, 2), rec=rec, gap=gap, act=act, speed=None if speed is None else round(speed, 2),
                            pred=None if pred is None else round(pred, 2), ratio=None if ratio is None else round(ratio, 2), profit_pos=(all(x > 0 for x in nis) if nis else None),
                            events=';'.join(ext), ta_growth=gro, expansion=expn, used=AU.get((cid, pk), ''), ids=er[pk][1] + '→' + er[tr][1]))
            i = j + 1
        else: i += 1
for r in res: print(r)
cap = lambda r: any(t.split(':')[0] in ('external_capital', 'equity_instrument', 'policy_buyback') for t in r['events'].split(';') if t)
rec_ok = [r for r in res if r['ratio'] is not None and not cap(r)]
print('\n資本事象のない回復事例:', len(rec_ok), ' 比0.5〜2:', sum(1 for r in rec_ok if 0.5 <= r['ratio'] <= 2), [(r['cid'], r['pk'], r['ratio'], 'gap' if r['gap'] else '', r['used'] or 'W7FIXで初出', '分母膨張' + str(r['expansion']) if r['expansion'] else '') for r in rec_ok])
print('うち H-KEPCO-GR-02 の作成に使われていない事例:', len([r for r in rec_ok if not r['used'].startswith('H-KEPCO')]),
      ' うち W6V(V-VAL-G-001)でもW7でも使われていない事例:', [(r['cid'], r['pk']) for r in rec_ok if not r['used']])
print('分母膨張（局面内に総資産+10%以上の年）を含む局面:', [(r['cid'], r['pk'], r['tr'], r['rec'], r['ratio'], r['expansion']) for r in res if r['expansion']])
print('未回復の局面（観測終端まで）:', [(r['cid'], r['pk'], r['tr'], r['drop'], r['events'] or '-', 'exp' + str(r['expansion']) if r['expansion'] else '') for r in res if r['rec'] is None])
print('\n# [N] 判別力：構造のない系列で比が0.5〜2に入る割合（回復し、予測年数が定義できた系列に限る）')
rng = random.Random(11); n_ok = len(rec_ok)
for mu in (0.5, 1.0, 1.5, 2.0):
    line = []
    for sd in (1.0, 1.5, 2.0):
        hit = tot = 0
        for _ in range(20000):
            d = rng.uniform(1, 6); path = [0.0]
            for _ in range(30): path.append(path[-1] + rng.gauss(mu, sd))
            rec = next((t for t in range(1, 31) if path[t] >= d), None)
            if rec is None: continue
            sp = path[3] / 3
            if sp <= 0: continue
            tot += 1; hit += 0.5 <= rec / (d / sp) <= 2
        f = hit / tot; line.append(f'σ={sd}: f={f:.2f} f^{n_ok}={f**n_ok:.2f}')
    print(f'μ={mu}:', ' | '.join(line))
print('\n# [P3] 関電FY2024（外部資本注入年、黒字年）の上昇幅と前後の平均上昇の比')
er = series('KEPCO', 'equity_ratio'); d = {y: er[y][0] - er[y-1][0] for y in er if y - 1 in er}
inj = 2024
w1 = [d[y] for y in (inj - 1, inj + 1) if y in d]; w2 = [d[y] for y in (inj - 3, inj - 2, inj - 1, inj + 1) if y in d]
print('年変化', {y: round(v, 2) for y, v in d.items() if y >= 2019}, ' 注入年', round(d[inj], 2))
print('隣接1年ずつの平均', round(statistics.mean(w1), 2), '比', round(d[inj] / statistics.mean(w1), 2), '| 前3年・後1年の平均', round(statistics.mean(w2), 2), '比', round(d[inj] / statistics.mean(w2), 2))
print('\n# [C] 三機（連結）の売上/人と経常利益率。期首受注残/売上の過去平均はFY2011〜FY2024で0.69（C-SANKI-GR-008）')
rv = series('SANKI', 'revenue', True); pr = series('SANKI', 'profit', True); prev = None
for r in SK:
    y = int(r['fy']); e = float(r['emp_cons']); rpe = rv[y][0] / e; m = 100 * pr[y][0] / rv[y][0]
    s = f"FY{y}: 売上/人={rpe:.1f}百万円 経常利益率={m:.2f}% 期首受注残/売上={r['backlog_cover_open'] or '台帳になし'} (売上{rv[y][1]}, 経常{pr[y][1]}, 人員{r['emp_basis']})"
    if prev: s += f"  Δ売上/人={100*(rpe/prev[0]-1):+.1f}% Δ利益率={m-prev[1]:+.2f}pt"
    print(s); prev = (rpe, m)
print('\n# [T] 東電FY2025')
for v in ('profit', 'net_income'):
    s = series('TEPCO', v, True); print(v, {y: s[y] for y in s if y >= 2023})
