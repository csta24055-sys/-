import csv,math,sys
rows=[r for r in csv.DictReader(open(sys.argv[1])) if r['company_id']=='SOJITZ']
rows.sort(key=lambda r:int(r['fy']))
fy=[int(r['fy']) for r in rows]; C=[float(r['emp_cons']) for r in rows]; P=[float(r['emp_parent']) for r in rows]
dC=[math.log(C[i]/C[i-1]) for i in range(1,len(C))]; dP=[math.log(P[i]/P[i-1]) for i in range(1,len(P))]
n=len(dC); mx=sum(dC)/n; my=sum(dP)/n
sxx=sum((x-mx)**2 for x in dC); sxy=sum((x-mx)*(y-my) for x,y in zip(dC,dP)); syy=sum((y-my)**2 for y in dP)
print('annual slope',round(sxy/sxx,3),'corr',round(sxy/math.sqrt(sxx*syy),3),'n',n)
print('long diff FY2011->FY2025',round(math.log(P[-1]/P[1])/math.log(C[-1]/C[1]),3), 'FY2010->FY2025',round(math.log(P[-1]/P[0])/math.log(C[-1]/C[0]),3))
tot=math.log(P[-1]/P[1])
for i in range(1,len(C)):
    tag='M&A(+10%)' if C[i]/C[i-1]-1>=0.10 else ''
    print(fy[i], f'cons {100*(C[i]/C[i-1]-1):+.1f}% parent {100*(P[i]/P[i-1]-1):+.1f}% share_of_parent_growth(FY2011-25) {dP[i-1]/tot if fy[i]>=2012 else float("nan"):.2f}', tag)
big=[i for i in range(1,len(C)) if fy[i]>=2012 and abs(P[i]/P[i-1]-1)>=0.05]
print('years parent |chg|>=5%:',[fy[i] for i in big],'share',round(sum(dP[i-1] for i in big)/tot,2))
# excluding M&A years
idx=[i for i in range(1,len(C)) if C[i]/C[i-1]-1<0.10]
x=[dC[i-1] for i in idx]; y=[dP[i-1] for i in idx]; mx=sum(x)/len(x); my=sum(y)/len(y)
print('non-M&A years slope',round(sum((a-mx)*(b-my) for a,b in zip(x,y))/sum((a-mx)**2 for a in x),3),'n',len(x))
# equity
for r in rows:
    if r['equity_ratio_pct']: print(r['fy'], r['equity_ratio_pct'], 'eq_approx', round(float(r['equity_ratio_pct'])/100*float(r['total_assets_mn'])), 'NI',r['ni_attr_mn'],'CI',r['ci_attr_mn'])
