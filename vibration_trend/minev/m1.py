import json,glob
from bisect import*
for f in glob.glob('/input/*'):
 t,v=json.load(open(f)).values();t,y=zip(*[p for p in zip(t,v)if p[1]>.2]or[(0,0)]);l='insufficient_data';o=None;n=len(y)
 if n>14<=t[-1]-t[0]:
  l='no_change';p=sorted(y[:8])
  for i in range(8,n-2):
   h=p[i*4//5]
   if t[i-1]-t[0]>=10 and min(y[i:i+3])>h*1.1:
    k=i;F=sorted(y[-3:])[1]
    while y[k-1]>h:k-=1
    o=(t[k-1]+t[k])/2;l='step_stable'
    if t[-1]-t[i]<7:l,o='insufficient_data',None
    elif F-h<(max(y[i:])-h)*.3:l='spike_recovery'
    elif F>max(y[i:i+(n-i)//3]):l='sustained_rise'
    break
   insort(p,y[i])
 json.dump({'label':l,'onset_time':o},open('/output'+f[6:-2]+'out','w'))
