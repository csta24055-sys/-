"""RUN-HVC-G-03: H-TAKASAGO-G-03（人員容量制約）の反証条件を未使用期間と他社へ適用。
反証条件: 人員増加率 > 売上増加率 が2期連続 かつ 売上/人 が低下。ネットワーク呼び出しなし。"""
import csv, os, statistics
here=os.path.dirname(os.path.abspath(__file__))
R=list(csv.DictReader(open(os.path.join(here,'input_headcount.csv'),encoding='utf-8')))
out=[]
for comp in ('TAKASAGO','SANKI','SHINRYO'):
    rows=[r for r in R if r['company']==comp]
    Y={int(r['period'][2:]):r for r in rows}
    out.append(f'== {comp}（{rows[0]["scope"]}）')
    flags=[]; eg=[]
    for fy in sorted(Y):
        if fy-1 not in Y: continue
        a,b=Y[fy-1],Y[fy]
        if not (a['revenue'] and b['revenue']): 
            eg.append(float(b['employees'])/float(a['employees'])-1); continue
        rg=float(b['revenue'])/float(a['revenue'])-1; e=float(b['employees'])/float(a['employees'])-1; eg.append(e)
        spe0=float(a['revenue'])/float(a['employees']); spe1=float(b['revenue'])/float(b['employees'])
        cond = e>rg and spe1<spe0
        flags.append((fy,cond))
        out.append(f'  FY{fy}: 売上{rg*100:+.1f}% 人員{e*100:+.1f}% 売上/人 {spe0:.1f}->{spe1:.1f}百万円 条件{"成立" if cond else "-"}')
    runs=[flags[i][0] for i in range(1,len(flags)) if flags[i][1] and flags[i-1][1] and flags[i][0]-flags[i-1][0]==1]
    out.append(f'  反証条件（2期連続）成立年: {runs if runs else "なし"}')
    if len(eg)>2: out.append(f'  人員増加率: 平均{statistics.mean(eg)*100:.1f}% 標準偏差{statistics.pstdev(eg)*100:.1f}pt（売上の変動に比べ平滑）')
open(os.path.join(here,'output.txt'),'w',encoding='utf-8').write('\n'.join(out)+'\n'); print('\n'.join(out))
