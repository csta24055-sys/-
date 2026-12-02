"""Detection fixed (g3g); dump per-case features to search shape/C rules mechanically (numpy)."""
import sys,pickle,numpy as np
from multiprocessing import Pool
import fam
def F(c):
    T,V,lab,on=c[:4]
    A=[(a,b) for a,b in zip(T,V) if b>.2] or [(0,0)]
    o,r=zip(*A);n=len(r)
    d=dict(lab=lab,suf=(n>14 and o[-1]-o[0]>=14),found=0)
    if not d['suf']: return d
    for i in range(8,n,n//200+1):
        b=sorted(r[:i])[i*4//5]
        if min(r[i:i+3])>b*1.1:
            i0=i;w=min(r[i:i+3])
            while r[i-1]>b:i-=1
            ok=fam.score(T,lab,on,(lab,o[i]))[0] if lab in fam.score.__globals__['CHANGES'] else False
            d.update(found=1,b=b,w=w,tail=o[-1]-o[i],tail0=o[-1]-o[i0],e1=r[-1],e3=sorted(r[-3:])[1],l3=min(r[-3:]),h3=max(r[-3:]),
                mx=max(r[i:]),mx0=max(r[i0:]),k9=max(r[i:i+9]),k3=max(r[i:i+(n-i)//3] or [r[i]]),k2=max(r[i:(n+i)//2] or [r[i]]),
                md=sorted(r[i:])[(n-i)//2],p2=sorted(r[i:])[-2] if n-i>1 else r[i],onok=ok,m=n-i)
            break
    return d
if __name__=='__main__':
    out={}
    for st,N in [('dev',8000),('val',4000)]:
        with Pool(4) as p: out[st]=p.map(F,fam.cases(st,N),chunksize=50)
    out['pub']=[F(c) for c in fam.PUB]
    pickle.dump(out,open('/tmp/g/feat.pkl','wb'))
    print({k:len(v) for k,v in out.items()})
