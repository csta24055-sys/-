import json,glob
from math import*
from bisect import*
for f in glob.glob('/input/*'):
 T,V=json.load(open(f)).values();t=[];y=[];r=[];g=0;L=-99;o=None;l='insufficient_data'
 for a,v in zip(T,V):
  if v<.2:g=1;continue
  if t and(g or a-t[-1]>5):L=a
  r+=[L];t+=[a];y+=[log(v)];g=0
 n=len(t);E=t and t[-1]
 if n>14<=E-t[0]:
  l='no_change';M=[0]*n;H=M[:];U=M[:];Q=M[:];Z=M[:];p=[];q=[]
  for k in range(n):
   if p:M[k]=p[k//2];H[k]=p[k*4//5];U[k]=p[max(0,k-2-k//50)]
   insort(p,y[k]);j=n-1-k;insort(q,y[j]);Q[j]=q[min(1,k)];Z[j]=q[0]
  for k in range(6,n-1):
   h=H[k]+.06
   if t[k-1]-t[0]<10 or y[k]<=h or t[k]-r[k]<1 and y[k]-H[k]<.47:continue
   G=n-k>6 and E-t[k]>=14;s=G and Q[k]>h or Z[k]>U[k]+.06
   if s or G and min(y[k:k+3])>H[k]+.18:
    i=o=k;c=B=0
    while i>6:
     i-=1;c+=y[i]-H[k]
     if c>B:B=c;o=i
     elif c<B-.01:break
    o=(t[o-1]+t[o])/2;b=M[k];S=E-t[k]
    def m(a,z):w=sorted(y[i]for i in range(k,n)if a*S<=t[i]-t[k]<=z*S)or[y[(k+n)//2]];return w[len(w)//2]
    if E-(t[k-1]+t[k])/2<7:l='insufficient_data'if s else l;o=None;break
    x=m(.35,.65);z=H[k]-b;F=sorted(y[-3:])[1]
    if F-b<(sorted(y[k:])[-3]-b)/2:l='spike_recovery'
    elif F-x>(F-b)*.15 or F-x>3*z<x-m(0,.3):l='sustained_rise'
    else:l='step_stable'
    break
 json.dump({'label':l,'onset_time':o},open('/output'+f[6:-2]+'out','w'))
