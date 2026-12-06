# RUN-SUMITOMO_CORP-GR-01: 住友商事の持分比率ショック・回復の分解、本体人員弾性、出向比率、減益年の一過性比率
# 事前登録（W5、2026-12-06）：ショック=同一会計基準内で比率が前年差-1.0pt以下、または持分額が前年比-5%以下。
# 回復=ショック前水準以上に戻るまでの年数。比率の対数変化 = Δln(持分額) - Δln(総資産) に分解。
import csv, math, sys, os
d = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(d, 'input_panel.csv'), encoding='utf-8')))
f = lambda x: float(x) if x not in ('', None) else None
for r in rows:
    for k in ('er_pct','ni_mn','ci_mn','ta_mn','equity_mn','icf_mn','emp_cons','emp_parent','seconded'):
        r[k] = f(r[k])
    r['fy'] = int(r['fy'])
    if r['equity_mn'] is None:
        r['equity_mn'] = r['er_pct']/100*r['ta_mn']; r['eq_est'] = True
    else:
        r['eq_est'] = False
by = {r['fy']: r for r in rows}
print('[A] 比率・持分額ショックと回復（同一会計基準内）')
print('fy,gaap,ER_prev,ER,dER_pt,dlnE,dlnTA,NI_mn,CI_mn,ICF/TAprev_pct,type,ER_recovery_years,E_recovery_years')
for r in rows:
    p = by.get(r['fy']-1)
    if not p or p['gaap'] != r['gaap']: continue
    dER = r['er_pct']-p['er_pct']; dlnE = math.log(r['equity_mn']/p['equity_mn']); dlnTA = math.log(r['ta_mn']/p['ta_mn'])
    ratio_shock = dER <= -1.0; amt_shock = dlnE <= math.log(0.95)
    if not (ratio_shock or amt_shock): continue
    def rec(key, base):
        for k in range(1, 6):
            q = by.get(r['fy']+k)
            if not q or q['gaap'] != r['gaap']: return 'pending/na'
            if q[key] >= base - 1e-9: return str(k)
        return '>5'
    icf = r['icf_mn']/p['ta_mn']*100
    typ = ('RATIO' if ratio_shock else '') + ('+AMOUNT' if amt_shock else '')
    print(f"FY{r['fy']},{r['gaap']},{p['er_pct']},{r['er_pct']},{dER:+.1f},{dlnE:+.3f},{dlnTA:+.3f},{r['ni_mn']:.0f},{r['ci_mn'] if r['ci_mn'] is not None else 'na'},{icf:+.1f},{typ},{rec('er_pct', p['er_pct']) if ratio_shock else '-'},{rec('equity_mn', p['equity_mn']) if amt_shock else '-'}")
print('\n[A2] 回復区間の比率変化の分解（lnER変化に占める -ΔlnTA の割合）')
for a, b in ((2006, 2007), (2014, 2015), (2019, 2022), (2008, 2009), (2024, 2025)):
    A, B = by[a], by[b]
    dlnER = math.log(B['er_pct']/A['er_pct']); dlnE = math.log(B['equity_mn']/A['equity_mn']); dlnTA = math.log(B['ta_mn']/A['ta_mn'])
    share = (-dlnTA/dlnER) if abs(dlnER) > 1e-6 else float('nan')
    est = ' (持分額はER×TAで推計)' if A['eq_est'] or B['eq_est'] else ''
    print(f"FY{a}->FY{b}: dlnER={dlnER:+.3f} dlnE={dlnE:+.3f} -dlnTA={-dlnTA:+.3f} TA側寄与={share:.0%}{est}")
nisum = sum(by[y]['ni_mn'] for y in (2021, 2022)); cisum = sum(by[y]['ci_mn'] for y in (2021, 2022))
print(f"FY2021-22: 当期利益計={nisum:.0f} 包括利益計={cisum:.0f} OCI寄与={(cisum-nisum)/cisum:.0%}")
print('\n[B] 本体人員の弾性（年次、Δln連結が0.02超の年、会計基準の境界とFY2007連結の遡及修正に注意）')
pairs = []
for r in rows:
    p = by.get(r['fy']-1)
    if not p: continue
    dc = math.log(r['emp_cons']/p['emp_cons']); dp = math.log(r['emp_parent']/p['emp_parent'])
    pairs.append((r['fy'], dc, dp))
    flag = ' <連結+10%超>' if dc > math.log(1.10) else (' <連結-10%超>' if dc < math.log(0.90) else '')
    print(f"FY{r['fy']-1}->FY{r['fy']}: dln連結={dc:+.3f} dln本体={dp:+.3f}{flag}")
xs = [x for _, x, _ in pairs]; ys = [y for _, _, y in pairs]
mx, my = sum(xs)/len(xs), sum(ys)/len(ys)
slope = sum((x-mx)*(y-my) for x, y in zip(xs, ys))/sum((x-mx)**2 for x in xs)
print(f"年次回帰の傾き（n={len(pairs)}、FY2003-FY2009とFY2011-FY2025）={slope:+.3f}")
for a, b in ((2003, 2007), (2003, 2025), (2007, 2025), (2011, 2025), (2015, 2025)):
    dc = math.log(by[b]['emp_cons']/by[a]['emp_cons']); dp = math.log(by[b]['emp_parent']/by[a]['emp_parent'])
    e = dp/dc if abs(dc) > 0.02 else float('nan')
    print(f"長期差分 FY{a}->FY{b}: dln連結={dc:+.3f} dln本体={dp:+.3f} eps={e:+.2f}")
print('注: FY2007連結はFY2009有報で65,494人に遡及修正（FY2007有報は68,633人）。FY2007->FY2008を修正値で計算すると:',
      f"dln連結={math.log(70755/65494):+.3f}")
print('\n[C] 出向比率（他社への出向者/提出会社従業員）')
for r in rows:
    if r['seconded']:
        print(f"FY{r['fy']}: {r['seconded']:.0f}/{r['emp_parent']:.0f} = {r['seconded']/r['emp_parent']:.1%}")
print('\n[D] 大幅減益・損失年の一過性比率（判明分の一過性悪化額 / 当期利益の減少額）')
for o in csv.DictReader(open(os.path.join(d, 'input_oneoff.csv'), encoding='utf-8')):
    dni = float(o['ni_mn'])-float(o['ni_prev_mn']); doo = float(o['identified_oneoff_mn'])-float(o['identified_oneoff_prev_mn'])
    print(f"FY{o['fy']}: 減益額={dni:,.0f} 判明一過性の悪化={doo:,.0f} 比率={doo/dni:.0%} 残差（実態＋未判明一過性）={dni-doo:,.0f}")
