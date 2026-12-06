import csv, math, json
rows=list(csv.DictReader(open('input.csv')))
f=lambda k:[float(r[k]) for r in rows]
def dlog(x): return [math.log(x[i+1]/x[i]) for i in range(len(x)-1)]
def d(x): return [x[i+1]-x[i] for i in range(len(x)-1)]
def sd(x):
    m=sum(x)/len(x); return math.sqrt(sum((v-m)**2 for v in x)/(len(x)-1))
def r(a,b):
    ma,mb=sum(a)/len(a),sum(b)/len(b)
    num=sum((x-ma)*(y-mb) for x,y in zip(a,b)); den=math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
    return num/den if den else float('nan')
out={}
for lvl,s,c in [('parent','parent_sales_mjpy','parent_cat11_10kt'),('group','group_sales_mjpy','group_cat11_10kt')]:
    S,C=f(s),f(c)
    out[lvl]={'sd_dlog_cat11':round(sd(dlog(C)),3),'sd_dlog_sales':round(sd(dlog(S)),3),'ratio':round(sd(dlog(C))/sd(dlog(S)),1),
              'r_level':round(r(C,S),3),'r_dlog':round(r(dlog(C),dlog(S)),3),'dlog_cat11':[round(v,3) for v in dlog(C)],'dlog_sales':[round(v,3) for v in dlog(S)],
              'sign_agree':sum(1 for a,b in zip(dlog(C),dlog(S)) if a*b>0)}
sav=f('design_saving_20y_10kt'); pc=f('parent_cat11_10kt'); gc=f('group_cat11_10kt')
out['saving_vs_cat11']={'r_diff_parent':round(r(d(sav),d(pc)),3),'r_diff_group':round(r(d(sav),d(gc)),3),
  'sign_agree_parent':sum(1 for a,b in zip(d(sav),d(pc)) if a*b>0),'n':4,
  'annualized_saving_share_of_parent_cat11':[round((s/20)/(c/60),3) for s,c in zip(sav,pc)]}
s1,s2=f('group_scope1_10kt'),f('group_scope2_10kt'); s12=[a+b for a,b in zip(s1,s2)]
out['scope12_group']={'level':[round(v,1) for v in s12],'pct_change':[round(100*(s12[i+1]/s12[i]-1),1) for i in range(4)],
  'scope1_pct':[round(100*(s1[i+1]/s1[i]-1),1) for i in range(4)],'scope2_pct':[round(100*(s2[i+1]/s2[i]-1),1) for i in range(4)],
  'parent_site_fossil_pct':[round(100*(v/u-1),1) for u,v in zip(f('parent_site_fossil_10kMWh')[:-1],f('parent_site_fossil_10kMWh')[1:])],
  'r_dlog_scope1_vs_site_fossil':round(r(dlog(s1),dlog(f('parent_site_fossil_10kMWh'))),3)}
pc1=f('parent_cat1_10kt'); out['parent_cat1_vs_sales_r_dlog']=round(r(dlog(pc1),dlog(f('parent_sales_mjpy'))),3)
print(json.dumps(out,ensure_ascii=False,indent=1))
