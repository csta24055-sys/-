"""edge-case fuzz: python3 fuzz.py main.py -> runs on 3000 adversarial inputs, reports missing/invalid outputs"""
import sys,os,json,random,shutil,subprocess,math
src=open(sys.argv[1]).read();R=random.Random(7);D='/tmp/z';O='/tmp/zo'
shutil.rmtree(D,True);shutil.rmtree(O,True);os.makedirs(D);os.makedirs(O)
def mk(k):
    n=R.choice([4,5,6,7,8,9,10,14,15,16,17,20,25,40,100,R.randint(4,3000)])
    T=sorted(set(round(R.uniform(0,R.choice([1,10,13.9,14,14.1,30,90,3650])),6) for _ in range(n)))
    if len(T)<4: T=[0,1,2,3]
    n=len(T);m=R.random()
    kind=R.randrange(8)
    if kind==0: V=[R.choice([.01,.05])]*n
    elif kind==1: V=[1.0]*n
    elif kind==2: V=[R.choice([.05,1,2]) for _ in T]
    elif kind==3: V=[math.exp(R.gauss(0,2)) for _ in T]
    elif kind==4: V=[1e6 if R.random()<.5 else 1e-6 for _ in T]
    elif kind==5: V=[1+i for i in range(n)]
    elif kind==6: V=[.3]*(n-2)+[5,5]
    else: V=[R.choice([.1,.3,3]) for _ in T]
    return dict(timestamps=T,values=V)
N=3000

for k in range(N): json.dump(mk(k),open('%s/z%d.in'%(D,k),'w'))
s=src.replace('/input',D).replace('/output',O)
open('/tmp/fz.py','w').write(s)
p=subprocess.run(['python3','-P','-s','/tmp/fz.py'],capture_output=True,text=True,timeout=900)
bad=0
for k in range(N):
    try:
        g=json.load(open('%s/z%d.out'%(O,k)));assert list(g)==['label','onset_time']
        d=json.load(open('%s/z%d.in'%(D,k)))
        if g['label'] in ('sustained_rise','step_stable','spike_recovery'): assert d['timestamps'][0]<=g['onset_time']<=d['timestamps'][-1]
        else: assert g['onset_time'] is None and g['label'] in ('no_change','insufficient_data')
    except Exception as e: bad+=1
print('bad',bad,'of',N,'stderr:',p.stderr[-300:])
