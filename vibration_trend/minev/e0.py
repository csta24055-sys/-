import json,glob
for f in glob.glob('/input/*'):
 t,v=json.load(open(f)).values();t,y=zip(*[p for p in zip(t,v)if p[1]>.2]or[(0,0)]);l='insufficient_data';o=None
 if len(y)>14<=t[-1]-t[0]:
  b=sorted(y[:6])[3];l='no_change'
  for i in range(6,len(y)-2):
   if min(y[i:i+3])>b*1.2:
    o=t[i];F=y[-1];l='spike_recovery'if F<b*1.2 else'sustained_rise'if F>max(y[i:i+9])else'step_stable'
    if t[-1]-o<7:l,o='insufficient_data',None
    break
 json.dump({'label':l,'onset_time':o},open('/output'+f[6:-2]+'out','w'))
