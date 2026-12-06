"""RUN-ALL-G-03: 総合層の主要結論（10群）の検証判定と、証拠の重み付け・独立性に対する感度。
入力: input/hypotheses.csv, validations.csv（総合層の全V）, ref_sources.csv（data_refs→資料IDの解決、主張の重み）, sources.csv
判定の点数: supports=+1, mixed=0, contradicts=-1, inconclusive=除外。支持指数 S=Σw·d/Σw（|S|≥0.33で支持/反する、未満は混合）。
フィルタ: A=全V / P=一次（自社の法定・適時開示等）に到達できるVのみ / I=自社以外の独立原典（官公庁・統計・国会・司法・学術・報道）に到達できるVのみ
          / U=未確認資料（metadata_only・not_retrieved）だけに依拠するVを除外（二重登録は到達可能として扱い、系統数では1と数える） / O=事後（is_out_of_sample=true）のみ / W=主張の重み（信頼性+独立性+直接性）で加重
手順: python3 run.py > output.txt"""
import csv, collections
from pathlib import Path
D = Path(__file__).parent / 'input'
H = {r['id']: r for r in csv.DictReader(open(D/'hypotheses.csv', encoding='utf-8'))}
V = list(csv.DictReader(open(D/'validations.csv', encoding='utf-8')))
S = {r['id']: r for r in csv.DictReader(open(D/'sources.csv', encoding='utf-8'))}
R = collections.defaultdict(list)
for r in csv.DictReader(open(D/'ref_sources.csv', encoding='utf-8')):
    R[r['ref']].append(r)
PRIMARY = {'securities_report', 'statutory_filing', 'annual_securities_report', 'semiannual_report', 'extraordinary_report', 'financial_results',
           'earnings_release', 'integrated_report', 'timely_disclosure', 'company_web', 'corporate_disclosure', 'financial_statement_summary',
           'company_press_release', 'press_release', 'mid_term_plan', 'ir_presentation', 'company_esg_data', 'company_ir_supplement', 'corporate_history',
           'recruitment', 'recruitment_platform', 'company_technical_report_index'}
INDEP = {'government', 'statistics', 'diet_record', 'court', 'public_agency_registry', 'government_database', 'academic_paper', 'academic_conference',
         'news', 'news_article', 'industry_association', 'patent', 'bibliographic_database', 'technical_report'}
UNVER = {'metadata_only', 'not_retrieved'}
MC = {
 'MC1 資本の回復': ['H-TRG-G-04', 'H-XG-04', 'H-KEPCO-GR-02', 'H-VAL-G-01', 'H-TOYOTA_TSUSHO-GR-01', 'H-MARUBENI-GR-03', 'H-SUMITOMO_CORP-GR-001', 'H-SOJITZ-GR-02'],
 'MC2 本体人員の非弾性・成長経路': ['H-XG-02', 'H-TRG-G-10', 'H-VAL-G-02', 'H-TOYOTA_TSUSHO-GR-02', 'H-MARUBENI-GR-04', 'H-SOJITZ-GR-01', 'H-PWR-G-10'],
 'MC3 コスト局面の層別負担': ['H-XG-01', 'H-GCN-G-009', 'H-VAL-G-04', 'H-OBAYASHI-GR-02', 'H-TAISEI-GR-01', 'H-KAJIMA-GR-01', 'H-HVC-G-008', 'H-SHINRYO-GR-01', 'H-GCN-G-004'],
 'MC4 損失年の主導経路': ['H-TRG-G-03', 'H-VAL-G-03', 'H-MARUBENI-GR-02', 'H-SUMITOMO_CORP-GR-002', 'H-SOJITZ-GR-03', 'H-TRG-G-05'],
 'MC5 成長投資の実行': ['H-XG-03', 'H-HVC-G-009', 'H-TRS-G-07', 'H-KANEMATSU-GR-01', 'H-TAKASAGO-GR-001'],
 'MC6 人員の粘着性': ['H-HVC-G-002', 'H-EIC-G-003'],
 'MC7 処分・制度の経路': ['H-XG-05', 'H-GCN-G-006', 'H-VAL-G-05', 'H-PWR-G-04', 'H-OBAYASHI-GR-01', 'H-TAISEI-GR-02', 'H-KAJIMA-GR-02'],
 'MC8 経営者の出自と配分': ['H-PWR-G-09', 'H-TRG-G-11', 'H-EIC-G-010'],
 'MC9 親子境界・顧客比率': ['H-EIC-G-009', 'H-RED-G-010', 'H-RED-G-007', 'H-VAL-G-07', 'H-PWR-G-10'],
 'MC10 ストックの低変動': ['H-RED-G-011', 'H-VAL-G-08', 'H-TOBU_REAL_ESTATE-GR-002', 'H-MEC-GR-002'],
}
SCORE = {'supports': 1, 'mixed': 0, 'contradicts': -1}
def profile(v):
    srcs, ws = [], []
    for ref in [x for x in v['data_refs'].split(';') if x]:
        for r in R.get(ref, []):
            s = S.get(r['source_id'])
            if not s: continue
            srcs.append(s)
            try: ws.append(sum(int(r[k]) for k in ('w_reliability', 'w_independence', 'w_directness')))
            except ValueError: pass
    acc = [s for s in srcs if s['access_status'] not in UNVER]  # 二重登録（duplicate_of）は到達可能だが独立系統には数えない
    return {'n_src': len({s['id'] for s in srcs}),
            'P': any(s['kind'] in PRIMARY for s in acc), 'I': any(s['kind'] in INDEP for s in acc),
            'U': bool(srcs) and not acc, 'none': not srcs,
            'w': (sum(ws) / len(ws)) if ws else 4.5,
            'families': {s['duplicate_of'] or s['origin_family'] or s['id'] for s in acc}}
def idx(pairs):
    tw = sum(w for w, d in pairs)
    return None if not pairs or tw == 0 else sum(w * d for w, d in pairs) / tw
def lab(s): return 'n/a' if s is None else ('支持' if s >= 0.33 else '反する' if s <= -0.33 else '混合')
print('# 1. 総合層の検証判定の内訳（全V）')
vc = collections.Counter(v['verdict'] or '(none)' for v in V); print(dict(vc), 'n=', len(V))
oos = collections.Counter((v['verdict'], v['is_out_of_sample']) for v in V)
print('事後(out_of_sample=True)の判定:', {k[0]: n for k, n in oos.items() if k[1] == 'True'})
def level(h):
    p = h.split('-')
    ns = '-'.join(p[1:-1])
    if ns in ('XG',): return 'cross'
    if ns in ('VAL-G',): return 'reconciled'
    if ns in ('PWR-G', 'TRG-G', 'TRS-G', 'RED-G', 'GCN-G', 'HVC-G', 'EIC-G'): return 'cluster'
    return 'company'
lv = collections.defaultdict(collections.Counter)
for v in V: lv[level(v['hypothesis_id'])][v['verdict']] += 1
print('仮説の水準別:', {k: dict(c) for k, c in lv.items()})
hs = collections.defaultdict(collections.Counter)
for h in H.values(): hs[level(h['id'])][h['status']] += 1
print('仮説状態（水準別）:', {k: dict(c) for k, c in hs.items()})
prof = {v['id']: profile(v) for v in V}
print('\n# 2. Vの証拠到達性（全V）')
print('一次到達', sum(p['P'] for p in prof.values()), '独立原典到達', sum(p['I'] for p in prof.values()),
      '未確認資料のみ', sum(p['U'] for p in prof.values()), '資料に解決できない', sum(p['none'] for p in prof.values()), 'n=', len(prof))
print('\n# 3. 主要結論群ごとの支持指数（フィルタ別）')
print('結論 | nV(判定あり) | A | P | I | U除外 | O | W | 独立原典到達のV数 | 原典系統数')
out = []
for mc, hids in MC.items():
    vs = [v for v in V if v['hypothesis_id'] in hids and v['verdict'] in SCORE]
    def S_(flt, wfun=lambda v: 1):
        return idx([(wfun(v), SCORE[v['verdict']]) for v in vs if flt(v)])
    a = S_(lambda v: True); p = S_(lambda v: prof[v['id']]['P']); i = S_(lambda v: prof[v['id']]['I'])
    u = S_(lambda v: not prof[v['id']]['U']); o = S_(lambda v: v['is_out_of_sample'] == 'True')
    w = S_(lambda v: True, lambda v: prof[v['id']]['w'])
    ni = sum(1 for v in vs if prof[v['id']]['I'])
    fam = set().union(*[prof[v['id']]['families'] for v in vs]) if vs else set()
    no = sum(1 for v in vs if v['is_out_of_sample'] == 'True')
    cnt = collections.Counter(v['verdict'] for v in vs)
    row = [mc, len(vs), a, p, i, u, o, w, ni, len(fam), no, dict(cnt)]
    out.append(row)
    f = lambda x: 'n/a' if x is None else f'{x:+.2f}({lab(x)})'
    print(f'{mc} | {len(vs)} {dict(cnt)} | {f(a)} | {f(p)} | {f(i)} | {f(u)} | {f(o)} [nO={no}] | {f(w)} | {ni} | {len(fam)}')
with open(Path(__file__).parent / 'sensitivity.csv', 'w', newline='', encoding='utf-8') as fh:
    wr = csv.writer(fh); wr.writerow(['conclusion', 'n_validations', 'S_all', 'S_primary', 'S_independent', 'S_excl_unverified', 'S_out_of_sample', 'S_weighted', 'n_with_independent', 'n_origin_families', 'n_out_of_sample', 'verdicts'])
    for r in out: wr.writerow([x if not isinstance(x, float) else round(x, 3) for x in r])
print('\n# 4. 独立原典に到達するVの内訳（主要結論群別、資料種別）')
for mc, hids in MC.items():
    kinds = collections.Counter()
    for v in V:
        if v['hypothesis_id'] in hids:
            for ref in [x for x in v['data_refs'].split(';') if x]:
                for r in R.get(ref, []):
                    s = S.get(r['source_id'])
                    if s and s['kind'] in INDEP and s['access_status'] not in UNVER: kinds[(s['kind'], s['id'])] += 1
    print(mc, sorted({k[0] for k in kinds}), sorted({k[1] for k in kinds})[:8])
