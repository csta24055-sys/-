import json,glob
for f in glob.glob('/input/*'):
 t,r=zip(*[p for p in zip(*json.load(open(f)).values())if p[1]>.2]or[(0,0)]);l='insufficient_data';o=None;n=len(r)
 if t[-1]-t[0]>=14<n:
  l='no_change'
  for i in range(8,n,n//200+1):
   h=sorted(r[:i])[i*4//5]
   if min(r[i:i+3])>h*1.1:
    F=r[-1]
    while r[i-1]>h:i-=1
    o=t[i];l='step_stable'
    if t[-1]-t[i]<7:l='insufficient_data';o=None
    elif F-h<(max(r[i:])-h)*.3:l='spike_recovery'
    elif F>max(r[i:i+(n-i)//3]):l='sustained_rise'
    break
 json.dump(dict(label=l,onset_time=o),open('/output'+f[6:-2]+'out','w'))
