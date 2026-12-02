import json,glob
for a in glob.glob('/input/*'):
 v,r=zip(*[n for n in zip(*json.load(open(a)).values())if n[1]>.2]or[[0,0]]);p='insufficient_data';w=None
 if v[-1]-v[0]>=14<len(r):
  p='no_change'
  for i in range(8,len(r),len(r)//200+1):
   l=sorted(r[:i])[i*3//4]
   if min(r[i:i+4])>l*1.1:
    p='step_stable';w=v[i]
    if v[-1]-v[i]<10:p='insufficient_data';w=None
    elif r[-1]<l*1.1:p='spike_recovery'
    elif r[-1]>max(r[i:i+5])*1.1:p='sustained_rise'
    break
 json.dump(dict(label=p,onset_time=w),open('/output'+a[6:-2]+'out','w'))
