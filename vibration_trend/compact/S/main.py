import json,glob
from math import*
from bisect import*
for f in glob.glob('/input/*'):
 t,v=json.load(open(f)).values();t,y=zip(*[(a,log(b))for a,b in zip(t,v)if b>.2]or[(0,0)]);o=None;l='insufficient_data';n=len(y)
 if n>14<t[-1]-t[0]:
  l='no_change';p=sorted(y[:6])
  for k in range(6,n-1):
   h=p[k*4//5]+.1
   if t[k-1]-t[0]>=10and min(y[k:k+3])>h:
    m=p[k//2];q=sorted(y[k:]);F=sorted(y[-3:])[1];l='step_stable';o=k
    while y[o-1]>m:o-=1
    o=t[o]
    if t[-1]-t[k]<7:l,o='insufficient_data',None
    elif F-m<(q[-3]-m)/2:l='spike_recovery'
    elif F-q[len(q)//2]>(F-m)/14:l='sustained_rise'
    break
   insort(p,y[k])
 json.dump({'label':l,'onset_time':o},open('/output'+f[6:-2]+'out','w'))
