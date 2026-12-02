import pickle,numpy as np,itertools
D=pickle.load(open('/tmp/g/feat.pkl','rb'))
def arr(L):
    K=['b','w','tail','tail0','e1','e3','l3','h3','mx','mx0','k9','k3','k2','md','p2','m']
    A={k:np.array([d.get(k,np.nan) for d in L],float) for k in K}
    A['suf']=np.array([d['suf'] for d in L]);A['found']=np.array([d['found'] for d in L],bool)
    A['onok']=np.array([d.get('onok',False) for d in L]);A['lab']=np.array([d['lab'] for d in L]);return A
S={k:arr(v) for k,v in D.items()}
def acc(A,sp,ri,TC,tk):
    with np.errstate(all='ignore'):
        lab=np.where(~A['suf'],'insufficient_data',np.where(~A['found'],'no_change',
            np.where(A[tk]<TC,'insufficient_data',np.where(sp(A),'spike_recovery',np.where(ri(A),'sustained_rise','step_stable')))))
    ok=(lab==A['lab'])&(np.isin(lab,['no_change','insufficient_data'])|A['onok'])
    return ok.mean(),ok.sum()
SP=[]
for E in ['e1','e3','h3','l3']:
    for a in [.15,.2,.25,.3,.35,.4,.5]: SP.append(('%s-b<(mx-b)*%g'%(E,a),lambda A,E=E,a=a:A[E]-A['b']<(A['mx']-A['b'])*a))
    for s in [.9,.95,1,1.05,1.1,1.15,1.2,1.3]: SP.append(('%s<b*%g'%(E,s),lambda A,E=E,s=s:A[E]<A['b']*s))
    for s in [.8,.9,1,1.1]: SP.append(('%s<w*%g'%(E,s),lambda A,E=E,s=s:A[E]<A['w']*s))
    for s in [.6,.7,.8,.9]: SP.append(('%s<md*%g'%(E,s),lambda A,E=E,s=s:A[E]<A['md']*s))
    for s in [.4,.5,.6,.7]: SP.append(('%s<mx*%g'%(E,s),lambda A,E=E,s=s:A[E]<A['mx']*s))
RI=[]
for E in ['e1','e3','h3','l3']:
    for X in ['k9','k3','k2','w','md','p2','mx']:
        for g in [.9,1,1.1,1.2,1.3,1.5,2]: RI.append(('%s>%s*%g'%(E,X,g),lambda A,E=E,X=X,g=g:A[E]>A[X]*g))
R=[]
for (sn,sf),(rn,rf),TC,tk in itertools.product(SP,RI,[5,7,10,-1],['tail','tail0']):
    if TC==-1 and tk=='tail0': continue
    p=acc(S['pub'],sf,rf,TC,tk)[1]
    if p<8: continue
    R.append((acc(S['dev'],sf,rf,TC,tk)[0],acc(S['val'],sf,rf,TC,tk)[0],sn,rn,TC,tk))
R.sort(reverse=True)
for r in R[:15]: print('%.4f %.4f'%r[:2],r[2:])
print('n rules with pub8:',len(R))
cur=[r for r in R if r[2]=='e1-b<(mx-b)*0.25' and r[3]=='e1>k3*1' and r[4]==7 and r[5]=='tail']; print('current',cur)
import collections
best=collections.defaultdict(lambda:(0,))
for r in R: 
    k=(r[2].split('<')[0][:2],)
    best[r[2]]=max(best[r[2]],r)
EOF=1
import re
fam_=collections.defaultdict(list)
for r in R:
    if 'e1' not in r[2] or not r[3].startswith('e1'): continue
    sf=re.sub(r'[\d.]+$','',r[2]);rf=re.sub(r'[\d.]+$','',r[3])
    fam_[(sf,rf,r[4]==-1)].append(r)
for k,v in sorted(fam_.items(),key=lambda kv:-max(kv[1])[0])[:30]:
    r=max(v);print('%.4f %.4f'%r[:2],r[2:])
