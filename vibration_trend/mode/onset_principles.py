"""Pre-verification (ordinary program): onset localisation by different mathematical principles.
For change cases only (true label given), fraction whose onset estimate passes the official tolerance."""
import sys,os,collections,numpy as np
from multiprocessing import Pool
sys.path.insert(0,'../minev');import fam
def act(T,V):
    A=[(a,b) for a,b in zip(T,V) if b>.2];return np.array([a for a,_ in A]),np.array([b for _,b in A])
def h0(t,r):   # sequential novelty: first 4-window above 1.12 x prefix Q75, walk back
    n=len(r)
    for i in range(10,n):
        b=np.sort(r[:i])[3*i//4]
        if r[i:i+4].min()>b*1.12:
            while i>1 and r[i-1]>b:i-=1
            return i
def aic(t,r,lo=6):   # AIC picker: argmin k log var(pre) + (n-k) log var(post), on log values
    y=np.log(r);n=len(y);c1=np.cumsum(y);c2=np.cumsum(y*y);k=np.arange(lo,n-lo)
    v1=c2[k-1]/k-(c1[k-1]/k)**2;v2=(c2[-1]-c2[k-1])/(n-k)-((c1[-1]-c1[k-1])/(n-k))**2
    return int(k[np.argmin(k*np.log(v1+1e-12)+(n-k)*np.log(v2+1e-12))])
def aicr(t,r,lo=6):  # robust AIC: spread = interquartile range of each segment
    y=np.log(r);n=len(y);best=None
    for k in range(lo,n-lo,max(1,n//150)):
        a=np.sort(y[:k]);b=np.sort(y[k:]);j=k*np.log(a[3*k//4]-a[k//4]+1e-6)+(n-k)*np.log(b[3*(n-k)//4]-b[(n-k)//4]+1e-6)
        if best is None or j<best[0]:best=(j,k)
    return best[1]
def pettitt(t,r):  # rank CUSUM: argmin of cumulative centred ranks (upward shift)
    n=len(r);rk=np.argsort(np.argsort(r))+1;s=np.cumsum(2*rk-n-1);return int(np.argmin(s[5:n-5])+6)
def lsq(t,r):  # two-mean least squares split on log values
    y=np.log(r);n=len(y);c=np.cumsum(y);k=np.arange(6,n-6);m1=c[k-1]/k;m2=(c[-1]-c[k-1])/(n-k)
    return int(k[np.argmax(k*(n-k)*(m2-m1)**2/n)])
def stalta(t,r):  # first index where mean of next 4 exceeds 1.3 x mean of all before
    c=np.cumsum(r);n=len(r)
    for i in range(10,n-3):
        if (c[i+3]-c[i-1])/4>1.3*c[i-1]/i:return i
def flatpre(t,r):  # longest homogeneous prefix: max k s.t. sup of post-min exceeds prefix Q75 (suffix-min separation)
    n=len(r);sm=np.minimum.accumulate(r[::-1])[::-1]
    for i in range(10,n):
        if sm[i]>np.sort(r[:i])[3*i//4]*1.06:return i
M=dict(h0=h0,aic=aic,aicr=aicr,pettitt=pettitt,lsq=lsq,stalta=stalta,flatpre=flatpre)
def job(c):
    T,V,lab,on=c[:4];t,r=act(T,V);out={}
    for k,f in M.items():
        try:
            i=f(t,r);out[k]=bool(i is not None and fam.score(T,lab,on,(lab,float(t[i])))[0])
        except Exception:out[k]=False
    return lab,out
if __name__=='__main__':
    CH=('sustained_rise','step_stable','spike_recovery')
    C=[c for c in fam.cases('dev',6000) if c[2] in CH and len(c[0])<=800]
    with Pool(4) as p:R=p.map(job,C,chunksize=20)
    print('cases',len(C));print('%-9s'%'principle',*['%8s'%l[:6] for l in CH],'   all  public(4)')
    P=[job(c) for c in fam.PUB if c[2] in CH]
    for k in M:
        row=[np.mean([o[k] for l,o in R if l==L])*100 for L in CH]
        print('%-9s'%k,*['%8.1f'%x for x in row],'%6.1f'%(np.mean([o[k] for l,o in R])*100),'  ',sum(o[k] for l,o in P),[int(o[k]) for l,o in P])
