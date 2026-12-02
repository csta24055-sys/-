import sys,random,collections,json
from multiprocessing import Pool
import fam
C=fam.cases('dev',4000)
def cl(T,V,P):
    A=[(a,b) for a,b in zip(T,V) if b>.2] or [(0,0)]
    o,r=zip(*A);n=len(r)
    if not(o[-1]-o[0]>=14<n): return 'insufficient_data',None
    for i in range(P['s'],n,n//200+1):
        b=sorted(r[:i])[int(i*P['q'])]
        if min(r[i:i+P['w']])>b*P['c']:
            while i>1 and r[i-1]>b*P['bt']:i-=1
            if o[-1]-o[i]<P['TC']: return 'insufficient_data',None
            if r[-1]-b<(max(r[i:])-b)*P['a']: return 'spike_recovery',o[i]
            if r[-1]>max(r[i:i+max(1,(n-i)//P['K'])])*P['g']: return 'sustained_rise',o[i]
            return 'step_stable',o[i]
    return 'no_change',None
def job(P):
    per=collections.defaultdict(list)
    for T,V,lab,on,sub in C: per[lab].append(fam.score(T,lab,on,cl(T,V,P))[0])
    pub=sum(fam.score(T,l,o,cl(T,V,P))[0] for T,V,l,o in fam.PUB)
    return round(100*sum(sum(v) for v in per.values())/len(C),2),pub,P,{k[:4]:round(100*sum(v)/len(v),1) for k,v in per.items()}
SP=dict(s=[6,8,10],q=[.7,.75,.8,.85,.9],w=[2,3,4],c=[1.05,1.08,1.1,1.12,1.15,1.2],bt=[.95,1,1.05],TC=[7,10],a=[.2,.25,.3],K=[2,3,4],g=[1,1.1])
if __name__=='__main__':
    rnd=random.Random(5);Ps=[{k:rnd.choice(v) for k,v in SP.items()} for _ in range(int(sys.argv[1]))]
    Ps.insert(0,dict(s=8,q=.8,w=3,c=1.1,bt=1,TC=7,a=.25,K=3,g=1))
    with Pool(4) as p: R=p.map(job,Ps,chunksize=4)
    print('g3g',R[0][:2],R[0][3])
    for r in sorted([r for r in R if r[1]==8],key=lambda r:-r[0])[:10]: print(r)
    json.dump(R,open('/tmp/g/g3grid.json','w'))
