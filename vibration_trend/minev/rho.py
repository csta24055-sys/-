import sys,itertools,collections
from multiprocessing import Pool
import fam
C=fam.cases('dev',4000)
def cl(T,V,A,B,M):
    A_=[(a,b) for a,b in zip(T,V) if b>.2]
    if len(A_)<15 or A_[-1][0]-A_[0][0]<14: return 'insufficient_data',None
    t,r=zip(*A_);n=len(r)
    for i in range(8,n,n//200+1):
        b=sorted(r[:i])[i*4//5]
        w=min(r[i:i+3])
        if w>b*1.1:
            while r[i-1]>b:i-=1
            if t[-1]-t[i]<7: return 'insufficient_data',None
            e=r[-1] if M==0 else sorted(r[-3:])[1]
            q=(e-b)/(w-b)
            return ('spike_recovery' if q<A else 'sustained_rise' if q>B else 'step_stable'),t[i]
    return 'no_change',None
def job(p):
    A,B,M=p;per=collections.defaultdict(list)
    for T,V,lab,on,sub in C: per[lab].append(fam.score(T,lab,on,cl(T,V,A,B,M))[0])
    pub=sum(fam.score(T,l,o,cl(T,V,A,B,M))[0] for T,V,l,o in fam.PUB)
    return round(100*sum(sum(v) for v in per.values())/len(C),2),pub,p,{k[:4]:round(100*sum(v)/len(v),1) for k,v in per.items()}
P=list(itertools.product([.2,.3,.4,.5,.6,.7],[1.5,2,2.5,3,4,5],[0,1]))
with Pool(4) as pool: R=pool.map(job,P)
for r in sorted(R,key=lambda r:(r[1],r[0]))[-8:]: print(r)
