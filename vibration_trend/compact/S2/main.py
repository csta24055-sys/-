import json,glob
from bisect import*
for f in glob.glob('/input/*'):
 t,v=json.load(open(f)).values();t,y=zip(*[(a,b)for a,b in zip(t,v)if b>.2]or[(0,0)]);o=None;l='insufficient_data';n=len(y)
 if n>14<=t[-1]-t[0]:
  l='no_change';p=sorted(y[:6])
  for k in range(6,n-1):
   h=p[k*4//5]
   if t[k-1]-t[0]>=10 and y[k]>h*1.06 and(min(y[k:])>h*1.06 or min(y[k:k+3])>h*1.2):
    o=k;F=y[-1];l='step_stable'
    while y[o-1]>h:o-=1
    o=t[o]
    if t[-1]-t[k]<7:l,o='insufficient_data',None
    elif F<(p[k//2]+sorted(y[k:]+(0,0))[-3])/2:l='spike_recovery'
    elif F>max(y[k:(k+n)//2]):l='sustained_rise'
    break
   insort(p,y[k])
 json.dump({'label':l,'onset_time':o},open('/output'+f[6:-2]+'out','w'))
