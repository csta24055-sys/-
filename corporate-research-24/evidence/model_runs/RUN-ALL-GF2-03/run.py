"""RUN-ALL-GF2-03（RUN-ALL-GF-03の訂正版、AUD-ALL-GEN-R-03：訂正記録を原記録と二重に数えない）: 結論群別の支持指数の、重み付けスキームと独立性の分類に対する感度（RUN-ALL-G-03の補強。AUD-ALL-GEN-09・12）。
支持指数 S=Σw·d/Σw（supports=+1, mixed=0, contradicts=−1, inconclusive除外）。|S|≥0.33で支持/反する、未満は混合（RUN-ALL-G-03と同じ閾値）。
重み: W0=信頼性+独立性+直接性の平均（欠損4.5、RUN-ALL-G-03と同じ） / W1=独立性を強調 (1+独立性)^2（欠損は1） / W2=同一原典系統の減衰（結論群内で同じ原典系統の組を持つVの数で割る）
      / W3=重みのある（主張に解決できる）Vのみ。独立原典の分類: I0=RUN-ALL-G-03と同じ / I1=S-SOJITZ-G-006（個人運営の二次サイト）を独立から除外。
判定: 正本の判定のまま（as-is）と、W7FIXの訂正（input/verdict_corrections.csv）を当てた後（corr）の2通り。
手順: python3 extract.py && python3 run.py > output.txt"""
import csv, collections
from pathlib import Path
D = Path(__file__).parent / 'input'
V = [v for v in csv.DictReader(open(D/'validations.csv', encoding='utf-8')) if v.get('is_correction', '0') != '1']  # 訂正記録は原記録の判定の差し替えとしてだけ使う
S = {r['id']: r for r in csv.DictReader(open(D/'sources.csv', encoding='utf-8'))}
R = collections.defaultdict(list)
for r in csv.DictReader(open(D/'ref_sources.csv', encoding='utf-8')): R[r['ref']].append(r)
CORR = {r['original_v']: r['verdict_corrected'] for r in csv.DictReader(open(D/'verdict_corrections.csv', encoding='utf-8'))}
INDEP = {'government', 'statistics', 'diet_record', 'court', 'public_agency_registry', 'government_database', 'academic_paper', 'academic_conference',
         'news', 'news_article', 'industry_association', 'patent', 'bibliographic_database', 'technical_report'}
UNVER = {'metadata_only', 'not_retrieved'}; SECONDARY = {'S-SOJITZ-G-006'}
MC = {
 'MC1 資本の回復': ['H-TRG-G-04', 'H-XG-04', 'H-KEPCO-GR-02', 'H-VAL-G-01', 'H-TOYOTA_TSUSHO-GR-01', 'H-MARUBENI-GR-03', 'H-SUMITOMO_CORP-GR-001', 'H-SOJITZ-GR-02'],
 'MC2 本体人員と成長経路': ['H-XG-02', 'H-TRG-G-10', 'H-VAL-G-02', 'H-TOYOTA_TSUSHO-GR-02', 'H-MARUBENI-GR-04', 'H-SOJITZ-GR-01', 'H-PWR-G-10'],
 'MC3 コスト局面の層別負担': ['H-XG-01', 'H-GCN-G-009', 'H-VAL-G-04', 'H-OBAYASHI-GR-02', 'H-TAISEI-GR-01', 'H-KAJIMA-GR-01', 'H-HVC-G-008', 'H-SHINRYO-GR-01', 'H-GCN-G-004'],
 'MC4 損失年の主導経路': ['H-TRG-G-03', 'H-VAL-G-03', 'H-MARUBENI-GR-02', 'H-SUMITOMO_CORP-GR-002', 'H-SOJITZ-GR-03', 'H-TRG-G-05'],
 'MC5 成長投資の実行': ['H-XG-03', 'H-HVC-G-009', 'H-TRS-G-07', 'H-KANEMATSU-GR-01', 'H-TAKASAGO-GR-001'],
 'MC6 人員の粘着性': ['H-HVC-G-002', 'H-EIC-G-003'],
 'MC7 処分・制度の経路': ['H-XG-05', 'H-GCN-G-006', 'H-VAL-G-05', 'H-PWR-G-04', 'H-OBAYASHI-GR-01', 'H-TAISEI-GR-02', 'H-KAJIMA-GR-02'],
 'MC8 経営者の出自と配分': ['H-PWR-G-09', 'H-TRG-G-11', 'H-EIC-G-010'],
 'MC9 親子境界・顧客比率': ['H-EIC-G-009', 'H-RED-G-010', 'H-RED-G-007', 'H-VAL-G-07', 'H-PWR-G-10'],
 'MC10 ストックの低変動': ['H-RED-G-011', 'H-VAL-G-08', 'H-TOBU_REAL_ESTATE-GR-002', 'H-MEC-GR-002'],
}
SC = {'supports': 1, 'mixed': 0, 'contradicts': -1}
def prof(v):
    srcs, w0, wi = [], [], []
    for ref in [x for x in v['data_refs'].split(';') if x]:
        for r in R.get(ref, []):
            s = S.get(r['source_id'])
            if not s: continue
            srcs.append(s)
            try:
                w0.append(int(r['w_reliability']) + int(r['w_independence']) + int(r['w_directness'])); wi.append((1 + int(r['w_independence'])) ** 2)
            except ValueError: pass
    acc = [s for s in srcs if s['access_status'] not in UNVER]
    return {'I0': any(s['kind'] in INDEP for s in acc), 'I1': any(s['kind'] in INDEP and s['id'] not in SECONDARY for s in acc),
            'W0': sum(w0) / len(w0) if w0 else 4.5, 'W1': sum(wi) / len(wi) if wi else 1.0, 'has_w': bool(w0),
            'fam': frozenset(s['duplicate_of'] or s['origin_family'] or s['id'] for s in acc)}
P = {v['id']: prof(v) for v in V}
def lab(x): return 'n/a' if x is None else ('支持' if x >= 0.33 else '反する' if x <= -0.33 else '混合')
def idx(pairs):
    tw = sum(w for w, _ in pairs); return None if not pairs or tw == 0 else sum(w * d for w, d in pairs) / tw
f = lambda x: '   n/a     ' if x is None else f'{x:+.2f}({lab(x)})'
rows = []
for mode in ('as-is', 'corr'):
    print(f'\n# 支持指数（判定={mode}）  列: nV | W0 | W1(独立性強調) | W2(系統減衰) | W3(重みありのみ) | I0独立のみ(n) | I1独立のみ・二次サイト除外(n) | 標本外のみ')
    for mc, hids in MC.items():
        vs = []
        for v in V:
            if v['hypothesis_id'] not in hids: continue
            vd = CORR.get(v['id'], v['verdict']) if mode == 'corr' else v['verdict']
            if vd == '': continue  # 同じ訂正記録が複数の原記録を訂正する場合、2件目以降は数えない
            if vd in SC: vs.append((v, SC[vd]))
        famc = collections.Counter(P[v['id']]['fam'] for v, _ in vs)
        w0 = idx([(P[v['id']]['W0'], d) for v, d in vs]); w1 = idx([(P[v['id']]['W1'], d) for v, d in vs])
        w2 = idx([(1 / famc[P[v['id']]['fam']], d) for v, d in vs]); w3 = idx([(P[v['id']]['W0'], d) for v, d in vs if P[v['id']]['has_w']])
        i0 = [(1, d) for v, d in vs if P[v['id']]['I0']]; i1 = [(1, d) for v, d in vs if P[v['id']]['I1']]
        oo = idx([(1, d) for v, d in vs if v['is_out_of_sample'] == 'True'])
        labs = {lab(x) for x in (w0, w1, w2, w3) if x is not None}
        print(f'{mc} | {len(vs)} | {f(w0)} | {f(w1)} | {f(w2)} | {f(w3)} | {f(idx(i0))}({len(i0)}) | {f(idx(i1))}({len(i1)}) | {f(oo)}' + ('  ←重み付けで区分が変わる' if len(labs) > 1 else ''))
        rows.append([mode, mc, len(vs)] + [None if x is None else round(x, 3) for x in (w0, w1, w2, w3, idx(i0), idx(i1), oo)] + [len(i0), len(i1)])
with open(Path(__file__).parent / 'sensitivity.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['verdicts', 'conclusion', 'nV', 'S_W0', 'S_W1_indep2', 'S_W2_family', 'S_W3_weighted_only', 'S_I0', 'S_I1', 'S_oos', 'n_I0', 'n_I1']); w.writerows(rows)
ws = [P[v['id']]['W0'] for v in V]
print('\n# 重みの分布（W0）: n=', len(ws), ' 欠損(4.5)=', sum(1 for v in V if not P[v['id']]['has_w']), ' 5〜8の範囲=', sum(1 for x in ws if 5 <= x <= 8))
print('判定の内訳（正本）:', dict(collections.Counter(v['verdict'] for v in V)))
