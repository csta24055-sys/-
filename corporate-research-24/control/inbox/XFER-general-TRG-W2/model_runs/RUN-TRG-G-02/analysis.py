"""RUN-TRG-G-02: 持分比率ショックと回復の遅れ（5社イベントスタディ）＋双日中計投資額と資本容量。ネットワーク不使用。"""
import csv, pathlib, statistics as st
D = pathlib.Path(__file__).parent
rows = [r for r in csv.DictReader(open(D/'input_panel.csv', encoding='utf-8')) if r['equity_ratio_pct']]
out = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)
fam = lambda g: 'IFRS' if g.startswith('IFRS') else g
by = {}
for r in rows: by.setdefault(r['company_id'], []).append(r)
P('# 事前登録: ショック=同一会計基準内で持分比率が前年差-1.0pt以下。原因分類: LOSS(当期損失), OCI(包括利益<0), INV(投資CF/前期総資産<=-4%), ASSET(総資産+10%以上). 回復=ショック前水準以上に戻るまでの年数')
P('# H-SUMITOMO_CORP-G-01の転用予測: ショックの主因はINV、回復は2〜3年')
P('company,shock_fy,er_prev,er_shock,delta_pt,causes,icf_over_ta_prev_pct,ta_growth_pct,recovery_years')
events = []
for c, rs in by.items():
    rs.sort(key=lambda r: int(r['fy']))
    for i in range(1, len(rs)):
        a, b = rs[i-1], rs[i]
        if int(b['fy'])-int(a['fy']) != 1 or fam(a['gaap']) != fam(b['gaap']): continue
        d = float(b['equity_ratio_pct'])-float(a['equity_ratio_pct'])
        if d > -1.0: continue
        ta0, ta1 = float(a['total_assets_mn']), float(b['total_assets_mn'])
        icf = float(b['icf_mn']) if b['icf_mn'] else 0.0
        causes = []
        if b['ni_attr_mn'] and float(b['ni_attr_mn']) < 0: causes.append('LOSS')
        if b['ci_attr_mn'] and float(b['ci_attr_mn']) < 0: causes.append('OCI')
        if icf/ta0 <= -0.04: causes.append('INV')
        if ta1/ta0-1 >= 0.10: causes.append('ASSET')
        rec = 'unrecovered'
        for j in range(i+1, len(rs)):
            if float(rs[j]['equity_ratio_pct']) >= float(a['equity_ratio_pct']):
                rec = int(rs[j]['fy'])-int(b['fy']); break
        if rec == 'unrecovered' and i == len(rs)-1: rec = 'pending'
        events.append((c, b['fy'], causes, rec))
        P(f"{c},FY{b['fy']},{a['equity_ratio_pct']},{b['equity_ratio_pct']},{d:+.2f},{'+'.join(causes) or 'OTHER'},{icf/ta0*100:.1f},{(ta1/ta0-1)*100:.1f},{rec}")
P('')
n = len(events); inv = [e for e in events if 'INV' in e[2]]; lossoci = [e for e in events if ('LOSS' in e[2] or 'OCI' in e[2])]
recs = [e[3] for e in events if isinstance(e[3], int)]
P(f'ショック件数={n}, INV関与={len(inv)}, LOSS/OCI関与={len(lossoci)}, 回復年数 中央値={st.median(recs) if recs else "na"} 分布={sorted(recs)}')
P('')
P('# 双日：中計投資計画額と期首の資本（H-SOJITZ-G-01）')
P('plan,ER_start,plan/TA_pct,plan/equity,plan/prior_NI')
pl = list(csv.DictReader(open(D/'input_plans.csv', encoding='utf-8')))
ratios = []
for p in pl:
    ta = float(p['start_total_assets_mn']); er = float(p['start_equity_ratio_pct'])
    eq = float(p['start_equity_mn']) if p['start_equity_mn'] else er/100*ta
    inv = float(p['plan_invest_100m_yen'])*100
    ratios.append(inv/eq)
    P(f"{p['plan']},{er},{inv/ta*100:.1f},{inv/eq:.3f},{inv/float(p['prior_ni_mn']):.2f}")
P(f'plan/equity: mean={st.mean(ratios):.3f}, CV={st.pstdev(ratios)/st.mean(ratios)*100:.1f}%  （plan/TA = plan/equity × ER の恒等式に注意）')
P('')
P('# 大型案件と財務状態（H-ITOCHU-G-02 他）')
for r in csv.DictReader(open(D/'input_large_deals.csv', encoding='utf-8')):
    x = f"{float(r['deal_100m_yen'])/float(r['ni_prior_100m_yen']):.1f}x" if r['deal_100m_yen'] else 'na'
    P(f"{r['company_id']},{r['event']},{r['fy']},deal/prior_NI={x},net_DER={r['net_der_at_time']},NI_event_year={r['ni_in_event_year_100m_yen']},{r['note']}")
(D/'output.txt').write_text('\n'.join(out)+'\n', encoding='utf-8')
