SUBS=[
("import json,glob\n","from json import*\nfrom glob import*\n"),
("import json,glob\n","from json import*;from glob import*\n"),
("glob.glob(","glob("),("json.load(","load("),("json.dump(","dump("),
("'/output'+f[6:-2]+'out'","'/output/'+f[7:-2]+'out'"),
("'/output'+f[6:-2]+'out'","'/output'+f[6:-3]+'.out'"),
("[p for p in zip(","[(a,b)for a,b in zip("),("if p[1]>.2]","if b>.2]"),
("or[(0,0)]","or[[0,0]]"),
("l='insufficient_data';o=None;n=len(r)","o=None;n=len(r);l='insufficient_data'"),
("i*4//5","4*i//5"),
("n//200+1","1+n//200"),("n//200+1","n//256+1"),("n//200+1","n//150+1"),
("min(r[i:i+3])>h*1.1","min(r[i:i+3])/h>1.1"),
("(max(r[i:])-h)/4","(max(r[i:])-h)/4"),
("r[-1]-h<(max(r[i:])-h)/4","4*(r[-1]-h)<max(r[i:])-h"),
("r[-1]-h<(max(r[i:])-h)/4","r[-1]*4<max(r[i:])+3*h"),
("max(r[i:i+(n-i)//3])","max(r[i:(2*i+n)//3])"),
("o=t[i];l='step_stable'","l='step_stable';o=t[i]"),
(" if t[-1]-t[0]>=14<n:"," if n>14<=t[-1]-t[0]:"),
]
SUBS+=[
("import json,glob\nfor f in glob.glob(","from json import*\nfrom glob import*\nfor f in glob("),
("import json,glob\nfor f in glob.glob(","import json\nfrom glob import*\nfor f in glob("),
("[p for p in zip(*json.load(open(f)).values())if p[1]>.2]","[(a,b)for a,b in zip(*json.load(open(f)).values())if b>.2]"),
]
