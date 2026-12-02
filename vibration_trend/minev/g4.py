import json,glob
for f in glob.glob('/input/*'):
 t,r=zip(*[p for p in zip(*json.load(open(f)).values())if p[1]>.2]or[(0,0)]);l='no_change';o=None;n=len(r)
 for i in range(8,n,n//200+1):
  h=sorted(r[:i])[i*4//5]
  if min(r[i:i+3])>h*1.1:
   while r[i-1]>h:i-=1
   o=t[i];l='step_stable'
   if r[-1]-h<(max(r[i:])-h)/4:l='spike_recovery'
   elif r[-1]>max(r[i:i+(n-i)//3]):l='sustained_rise'
   break
 if n<15or t[-1]-t[0]<14or o and t[-1]-o<7:l='insufficient_data';o=None
 json.dump(dict(label=l,onset_time=o),open('/output'+f[6:-2]+'out','w'))
