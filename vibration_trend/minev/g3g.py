import json,glob
for a in glob.glob('/input/*'):
 o,r=zip(*[s for s in zip(*json.load(open(a)).values())if s[1]>.2]or[[0,0]]);l='insufficient_data';j=None;n=len(r)
 if o[-1]-o[0]>=14<n:
  l='no_change'
  for i in range(8,n,n//200+1):
   b=sorted(r[:i])[i*4//5]
   if min(r[i:i+3])>b*1.1:
    while r[i-1]>b:i-=1
    l='step_stable';j=o[i]
    if o[-1]-o[i]<7:l='insufficient_data';j=None
    elif r[-1]-b<(max(r[i:])-b)/4:l='spike_recovery'
    elif r[-1]>max(r[i:i+(n-i)//3]):l='sustained_rise'
    break
 json.dump(dict(label=l,onset_time=j),open('/output'+a[6:-2]+'out','w'))
