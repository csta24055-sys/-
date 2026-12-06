"""RUN-HVC-E-02: 施工容量制約（H-SANKI-E-01）と業界共通要因の検証。TK/SKは有報単体、SHは決算公告連結（9月決算）。ネットワーク不使用。"""
import csv, os, json, statistics as st
D=os.path.dirname(os.path.abspath(__file__))
P=[r for r in csv.DictReader(open(os.path.join(D,'input_panel.csv')))]
S=[r for r in csv.DictReader(open(os.path.join(D,'input_shinryo.csv')))]
def f(x): return float(x) if x not in ('',None) else None
def corr(a,b):
    ma,mb=st.mean(a),st.mean(b); return sum((x-ma)*(y-mb) for x,y in zip(a,b))/(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))**0.5
out={}
for co in ('TK','SK'):
    d={int(r['fy']):r for r in P if r['company']==co}
    yrs=[y for y in sorted(d) if f(d[y]['par_emp'])]
    tab=[]
    for y in yrs:
        r=d[y]; cw=f(r['par_cw_pl']); tab.append({'fy':y,'orders':f(r['par_orders']),'sales':cw,'backlog':f(r['par_backlog']),'emp':f(r['par_emp']),
            'backlog_years':round(f(r['par_backlog'])/cw,3),'sales_per_emp_mjpy':round(cw/f(r['par_emp']),1),'orders_per_emp_mjpy':round(f(r['par_orders'])/f(r['par_emp']),1),'gpm':f(r['par_gpm'])})
    # falsifier windows: >=2 consecutive backlog increases with employee growth within +-2%/yr
    win=[]
    for i in range(2,len(tab)):
        a,m,b=tab[i-2],tab[i-1],tab[i]
        if m['backlog']>a['backlog'] and b['backlog']>m['backlog'] and abs(b['emp']/a['emp']-1)<0.04:
            win.append({'window':f"FY{a['fy']}->FY{b['fy']}",'orders_growth':round(b['orders']/a['orders']-1,3),'sales_growth':round(b['sales']/a['sales']-1,3),
                        'gp_growth':round(b['sales']*b['gpm']/(a['sales']*a['gpm'])-1,3),'emp_growth':round(b['emp']/a['emp']-1,3),'sales_per_emp_growth':round(b['sales_per_emp_mjpy']/a['sales_per_emp_mjpy']-1,3)})
    jumps=[{'fy':tab[i]['fy'],'sales_per_emp_growth':round(tab[i]['sales_per_emp_mjpy']/tab[i-1]['sales_per_emp_mjpy']-1,3),'emp_growth':round(tab[i]['emp']/tab[i-1]['emp']-1,3)} for i in range(1,len(tab))]
    out[co]={'table':tab,'falsifier_windows':win,'max_1yr_sales_per_emp_jump':max(jumps,key=lambda x:x['sales_per_emp_growth']),'yoy':jumps}
# common factor: gross margin changes
tk={int(r['fy']):f(r['par_gpm']) for r in P if r['company']=='TK' and r['par_gpm']}
sk={int(r['fy']):f(r['par_gpm']) for r in P if r['company']=='SK' and r['par_gpm']}
yrs=[y for y in sorted(tk) if y-1 in tk and y in sk and y-1 in sk]
out['common']={'tk_sk_gpm_diff_corr':round(corr([tk[y]-tk[y-1] for y in yrs],[sk[y]-sk[y-1] for y in yrs]),3),'n':len(yrs),'years':[yrs[0],yrs[-1]]}
sh=[{'fy_end':r['fy_end'],'gpm':round(float(r['cons_gross_profit'])/float(r['cons_sales']),4),'opm':round(float(r['cons_operating_income'])/float(r['cons_sales']),4)} for r in S]
out['common']['shinryo_cons']=sh
out['common']['gpm_change_2022_2025']={'TK_parent_FY2022->FY2025(Mar)':round(tk[2025]-tk[2022],4),'SK_parent_FY2022->FY2025(Mar)':round(sk[2025]-sk[2022],4),'SH_cons_FY2022->FY2025(Sep)':round(sh[5]['gpm']-sh[2]['gpm'],4)}
json.dump(out,open(os.path.join(D,'output.json'),'w'),ensure_ascii=False,indent=1)
print(json.dumps({k:(v if k=='common' else {kk:vv for kk,vv in v.items() if kk!='yoy'}) for k,v in out.items()},ensure_ascii=False,indent=0)[:6000])
