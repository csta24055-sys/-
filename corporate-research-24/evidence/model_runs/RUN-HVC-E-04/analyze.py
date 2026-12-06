"""RUN-HVC-E-04: Scope3/カテゴリ11の売上原単位分解（H-SANKI-E-03, H-SHINRYO-E-03の検証）。
ln(Cat11_t/Cat11_0) = ln(売上_t/売上_0) + ln(原単位_t/原単位_0)。排出係数の寄与は外部係数を取得していないため、
感度として「係数が最大X%低下した場合に説明できる割合」を示す（X=10,20,30%は仮定値で実測ではない）。ネットワーク不使用。"""
import csv, os, json, math, statistics as st
D=os.path.dirname(os.path.abspath(__file__))
R=[r for r in csv.DictReader(open(os.path.join(D,'input_ghg.csv')))]
out={}
for co in ('SK','SH','TK'):
    rs=[r for r in R if r['company']==co]
    tab=[{'fy':int(r['fiscal_year']),'scope3_kt_per_bn':round(float(r['scope3_t'])/float(r['cons_sales_mjpy']),1),
          'cat11_share':round(float(r['cat11_t'])/float(r['scope3_t']),3) if r['cat11_t'] else None,
          'cat1_kt_per_bn':round(float(r['cat1_t'])/float(r['cons_sales_mjpy']),2) if r['cat1_t'] else None} for r in rs]
    res={'table':tab}
    if len(rs)>1:
        a,b=rs[0],rs[-1]
        key='cat11_t' if a['cat11_t'] and b['cat11_t'] else 'scope3_t'
        dtot=math.log(float(b[key])/float(a[key])); dvol=math.log(float(b['cons_sales_mjpy'])/float(a['cons_sales_mjpy']))
        res['decomposition']={'metric':key,'from':a['fiscal_year'],'to':b['fiscal_year'],'dln_total':round(dtot,3),'dln_sales':round(dvol,3),'dln_intensity':round(dtot-dvol,3),
            'pct_change_total':round(math.exp(dtot)-1,3),'pct_change_intensity':round(math.exp(dtot-dvol)-1,3),
            'share_of_intensity_drop_explainable_by_factor_drop':{f'{x}%':round(math.log(1-x/100)/(dtot-dvol),3) for x in (10,20,30)}}
        s3=[float(r['scope3_t'])/float(r['cons_sales_mjpy']) for r in rs]
        res['cv_scope3_intensity']=round(st.pstdev(s3)/st.mean(s3),3)
        yoy=[round(float(rs[i]['scope3_t'])/float(rs[i-1]['scope3_t'])-1,3) for i in range(1,len(rs))]
        res['scope3_yoy']=yoy
        if co=='SK':
            c1=[float(r['cat1_t']) for r in rs]; sv=[float(r['cons_sales_mjpy']) for r in rs]
            res['cat1_vs_sales_growth']={'cat1':round(c1[-1]/c1[0]-1,3),'sales':round(sv[-1]/sv[0]-1,3)}
    out[co]=res
json.dump(out,open(os.path.join(D,'output.json'),'w'),ensure_ascii=False,indent=1)
print(json.dumps(out,ensure_ascii=False))
