import json,glob
from bisect import*
for f in glob.glob('/input/*'):
 T,V=json.load(open(f)).values();t=[];y=[];r=[];g=0;L=-9;o=None;l='insufficient_data'
 for a,v in zip(T,V):
  if v<.2:g=1;continue
  if t and(g or a-t[-1]>5):L=a
  r+=[L];t+=[a];y+=[v];g=0
 n=len(y)
 if n>14<=t[-1]-t[0]:
  l='no_change';p=sorted(y[:6])
  for k in range(6,n-1):
   h=p[k*4//5]
   if t[k-1]-t[0]>=10 and y[k]>h*1.06 and(t[k]-r[k]>=1 or y[k]>h*1.6)and((s:=min(y[k:])>h*1.06)or min(y[k:k+3])>h*1.2):
    o=k;F=sorted(y[-3:])[1];l='step_stable'
    while y[o-1]>h:o-=1
    o=t[o]
    if t[-1]-t[k]<7:l,o=['no_change','insufficient_data'][s],None
    elif F<(p[k//2]+sorted(y[k:]+[0,0])[-3])/2:l='spike_recovery'
    elif F>max(y[k:(k+n)//2]):l='sustained_rise'
    break
   insort(p,y[k])
 json.dump({'label':l,'onset_time':o},open('/output'+f[6:-2]+'out','w'))
