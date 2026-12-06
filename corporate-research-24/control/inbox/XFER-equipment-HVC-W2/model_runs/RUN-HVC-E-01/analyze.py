"""RUN-HVC-E-01: 産業設備（産業空調）比率と単体完成工事総利益率の関係（H-TAKASAGO-E-01の未使用期間検証とSANKIへの転用）。
入力: input_panel.csv（EDINET有報から抽出、各値のmetric IDは ../RUN-HVC-E-01/metric_map.csv）。ネットワーク不使用。"""
import csv, os, statistics as st, json
D=os.path.dirname(os.path.abspath(__file__))
rows=[r for r in csv.DictReader(open(os.path.join(D,'input_panel.csv')))]
def ser(co,k): return {int(r['fy']):float(r[k]) for r in rows if r['company']==co and r[k] not in ('',None)}
def corr(a,b):
    ma,mb=st.mean(a),st.mean(b); va=sum((x-ma)**2 for x in a); vb=sum((y-mb)**2 for y in b)
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/(va*vb)**0.5
def ols(y,X):  # y ~ X (list of lists incl. const), normal equations, 2-3 regressors
    import itertools
    k=len(X[0]); XtX=[[sum(X[i][a]*X[i][b] for i in range(len(y))) for b in range(k)] for a in range(k)]; Xty=[sum(X[i][a]*y[i] for i in range(len(y))) for a in range(k)]
    # gaussian elimination
    M=[XtX[a]+[Xty[a]] for a in range(k)]
    for c in range(k):
        p=max(range(c,k),key=lambda r:abs(M[r][c])); M[c],M[p]=M[p],M[c]
        for r in range(k):
            if r!=c:
                f=M[r][c]/M[c][c]; M[r]=[x-f*y for x,y in zip(M[r],M[c])]
    return [M[a][k]/M[a][a] for a in range(k)]
out={}
for co in ('TK','SK'):
    s=ser(co,'ind_share_cw'); g=ser(co,'par_gpm'); yrs=sorted(set(s)&set(g))
    res={'years':[yrs[0],yrs[-1]],'n':len(yrs)}
    res['level_corr']=round(corr([s[y] for y in yrs],[g[y] for y in yrs]),3)
    # detrended: residuals on time
    t=[y-yrs[0] for y in yrs]
    def detr(v):
        b=ols(v,[[1,x] for x in t]); return [vv-(b[0]+b[1]*x) for vv,x in zip(v,t)]
    res['detrended_corr']=round(corr(detr([s[y] for y in yrs]),detr([g[y] for y in yrs])),3)
    for lag in (0,1,2):
        ys=[y for y in yrs if (y-lag-1) in s and (y-lag) in s and y-1 in g]
        res[f'diff_corr_lag{lag}']=round(corr([s[y-lag]-s[y-lag-1] for y in ys],[g[y]-g[y-1] for y in ys]),3); res[f'diff_n_lag{lag}']=len(ys)
    # falsifier windows: share fell or flat (<+1pt) while margin rose (>+1pt) over 2+ consecutive years
    win=[]
    for i in range(len(yrs)-2):
        a,b=yrs[i],yrs[i+2]
        if s[b]-s[a]<0.01 and g[b]-g[a]>0.01: win.append(f'FY{a}->FY{b}: share {s[a]:.3f}->{s[b]:.3f}, gpm {g[a]:.3f}->{g[b]:.3f}')
    res['falsifier_windows_2yr']=win
    # shift-share upper bound: mix effect if industrial margin premium d
    for a,b in ((yrs[0],yrs[-1]),(2022,2025)):
        ds=s[b]-s[a]; dg=g[b]-g[a]
        res[f'mix_bound_FY{a}_FY{b}']={'d_share':round(ds,4),'d_gpm':round(dg,4),**{f'mix_effect_if_premium_{int(d*100)}pt':round(ds*d,4) for d in (0.05,0.10,0.20)},'share_of_dgpm_explained_if_20pt':round(ds*0.2/dg,3) if dg else None}
    out[co]=res
json.dump(out,open(os.path.join(D,'output.json'),'w'),ensure_ascii=False,indent=1)
print(json.dumps(out,ensure_ascii=False,indent=1))
