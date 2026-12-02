import json,glob
for a in glob.glob('/input/*'):
 o,r=zip(*[s for s in zip(*json.load(open(a)).values())if s[1]>.2]or[[0,0]]);l='insufficient_data';j=None
 if o[-1]-o[0]>=14<len(r):
  l='no_change'
  for i in range(10,len(r),len(r)//200+1):
   b=sorted(r[:i])[3*i//4]
   if min(r[i:i+4])>b*1.12:
    while r[i-1]>b:i-=1
    l='step_stable';j=o[i]
    if o[-1]-o[i]<10:l='insufficient_data';j=None
    elif r[-1]*4<max(r[i:])+3*b:l='spike_recovery'
    elif r[-1]>max(r[i:i+9])*1.1:l='sustained_rise'
    break
 json.dump(dict(label=l,onset_time=j),open('/output'+a[6:-2]+'out','w'))
