import json,glob
for f in glob.glob('/input/*'):
 t,v=json.load(open(f)).values();t,y=zip(*[p for p in zip(t,v)if p[1]>.2]or[(0,0)]);l='insufficient_data';o=None;n=len(y)
 if n>14<=t[-1]-t[0]:
  l='no_change'
  for i in range(8,n-2,n//200+1):
   h=sorted(y[:i])[i*4//5]
   if min(y[i:i+3])>h*1.1:
    k=i;F=y[-1]
    while y[k-1]>h:k-=1
    o=t[k];l='step_stable'
    if t[-1]-t[i]<7:l,o='insufficient_data',None
    elif F-h<(max(y[i:])-h)*.3:l='spike_recovery'
    elif F>max(y[i:i+(n-i)//3]):l='sustained_rise'
    break
 json.dump({'label':l,'onset_time':o},open('/output'+f[6:-2]+'out','w'))
