"""RUN-TRG-G-01: 本体（提出会社）人員と連結人員・純利益の連動性（総合商社5社）。ネットワーク不使用。"""
import csv, math, statistics as st, pathlib
D = pathlib.Path(__file__).parent
rows = list(csv.DictReader(open(D/'input_panel.csv', encoding='utf-8')))
sec = list(csv.DictReader(open(D/'input_secondment.csv', encoding='utf-8')))
out = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)
by = {}
for r in rows:
    if r['emp_parent'] and r['emp_cons']:
        by.setdefault(r['company_id'], []).append(r)
P('company,fy_span,parent_first,parent_last,parent_chg_pct,cons_first,cons_last,cons_chg_pct,parent_cv_pct,parent_max_min_ratio,elasticity_ols_dln,n_yoy,acq_years(cons>=+10%):parent_chg_pct,parent_share_first_pct,parent_share_last_pct,ni_ratio_last_over_first')
summary = {}
for c, rs in by.items():
    rs.sort(key=lambda r: int(r['fy']))
    p = [int(r['emp_parent']) for r in rs]; q = [int(r['emp_cons']) for r in rs]
    dlp = [math.log(p[i]/p[i-1]) for i in range(1, len(p)) if int(rs[i]['fy'])-int(rs[i-1]['fy']) == 1]
    dlq = [math.log(q[i]/q[i-1]) for i in range(1, len(q)) if int(rs[i]['fy'])-int(rs[i-1]['fy']) == 1]
    mx, my = st.mean(dlq), st.mean(dlp)
    beta = sum((x-mx)*(y-my) for x, y in zip(dlq, dlp)) / sum((x-mx)**2 for x in dlq)
    acq = [f"FY{rs[i]['fy']}:cons{(q[i]/q[i-1]-1)*100:+.1f}%/parent{(p[i]/p[i-1]-1)*100:+.1f}%" for i in range(1, len(q))
           if int(rs[i]['fy'])-int(rs[i-1]['fy']) == 1 and q[i]/q[i-1]-1 >= 0.10]
    ni = [float(r['ni_attr_mn']) for r in rs if r['ni_attr_mn']]
    nir = ni[-1]/ni[0] if ni and ni[0] > 0 else float('nan')
    cv = st.pstdev(p)/st.mean(p)*100
    summary[c] = dict(parent_chg=(p[-1]/p[0]-1)*100, cons_chg=(q[-1]/q[0]-1)*100, beta=beta, cv=cv)
    P(f"{c},FY{rs[0]['fy']}-FY{rs[-1]['fy']},{p[0]},{p[-1]},{(p[-1]/p[0]-1)*100:.1f},{q[0]},{q[-1]},{(q[-1]/q[0]-1)*100:.1f},{cv:.1f},{max(p)/min(p):.3f},{beta:.3f},{len(dlp)},{'|'.join(acq) or '-'},{p[0]/q[0]*100:.1f},{p[-1]/q[-1]*100:.1f},{nir:.2f}")
P('')
P('# 事前登録した判定（クラスタ共通仮説 H-TRG-G-01 / 各社H）')
P('# 予測A: 全社で 連結人員の年次対数変化に対する本体人員の弾性値 < 0.2')
P('# 予測B: 連結が前年比+10%以上増えた年の本体変化は±5%以内')
P('# 予測C: 全期間の本体人員変化の絶対値 < 10%（「固定」）')
for c, s in summary.items():
    P(f"{c}: A={'OK' if s['beta']<0.2 else 'NG'}(beta={s['beta']:.3f}) C={'OK' if abs(s['parent_chg'])<10 else 'NG'}(parent {s['parent_chg']:+.1f}% vs cons {s['cons_chg']:+.1f}%)")
P('')
P('# 出向比率（他社への出向者/提出会社従業員、定義は各社の有報注記）')
for r in sec:
    P(f"{r['company_id']},FY{r['fy']},seconded={r['seconded']},parent_employees={r['parent_employees']},ratio={int(r['seconded'])/int(r['parent_employees'])*100:.1f}%,{r['source_id']} {r['location']}")
(D/'output.txt').write_text('\n'.join(out)+'\n', encoding='utf-8')
