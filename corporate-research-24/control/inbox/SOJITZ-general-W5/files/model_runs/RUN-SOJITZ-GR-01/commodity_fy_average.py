import sys, openpyxl
wb=openpyxl.load_workbook(sys.argv[1],read_only=True,data_only=True)
ws=wb['Monthly Prices']
rows=list(ws.iter_rows(values_only=True))
hdr=None
for i,r in enumerate(rows[:10]):
    if r and any(isinstance(c,str) and 'Coal' in c for c in r if c): hdr=i;break
h=rows[hdr]
want=[j for j,c in enumerate(h) if c and any(k in str(c) for k in ['Coal, Australian','Iron ore','Crude oil, average','Copper'])]
print([h[j] for j in want]); print(rows[hdr+1][:1],[rows[hdr+1][j] for j in want])
import collections
acc=collections.defaultdict(lambda: collections.defaultdict(list))
for r in rows[hdr+2:]:
    if not r or not r[0] or 'M' not in str(r[0]): continue
    y,m=str(r[0]).split('M'); y=int(y); m=int(m)
    fy = y if m>=4 else y-1
    for j in want:
        v=r[j]
        if isinstance(v,(int,float)): acc[fy][h[j]].append(v)
for fy in range(2012,2026):
    print(fy, {k[:18]:round(sum(v)/len(v),1) for k,v in acc[fy].items()}, len(next(iter(acc[fy].values()),[])))
