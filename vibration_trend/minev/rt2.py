"""runtime on large inputs: python3 rt2.py main.py"""
import sys,os,json,random,shutil,subprocess,time,math,pickle
src=open(sys.argv[1]).read();R=random.Random(3);D='/tmp/q';O='/tmp/qo'
shutil.rmtree(D,True);shutil.rmtree(O,True);os.makedirs(D);os.makedirs(O)
cases=[]
n=30000;T=[i*3650/n for i in range(n)]
cases.append([T,[1+R.random()*.1 for _ in T]])            # flat noise: full scan
cases.append([T,[math.exp(R.gauss(0,1)) for _ in T]])     # heavy noise
cases.append([T,[1+i/n*.08 for i in range(n)]])           # slow drift
cases.append([T,[(.05 if (i//500)%2 else 1+R.random()*.1) for i in range(n)]])  # duty cycle
big=[c for c in pickle.load(open('/tmp/vtcache/val_20000.pkl','rb')) if len(c[0])>20000][:4]
cases+= [[c[0],c[1]] for c in big]
worst=0
for k,(T,V) in enumerate(cases):
    shutil.rmtree(D,True);os.makedirs(D);json.dump(dict(timestamps=T,values=V),open(D+'/c.in','w'))
    open('/tmp/rt.py','w').write(src.replace('/input',D).replace('/output',O))
    t=time.perf_counter();subprocess.run(['python3','-P','-s','/tmp/rt.py']);dt=time.perf_counter()-t
    worst=max(worst,dt);print(k,len(T),round(dt,3),open(O+'/c.out').read().strip())
print('worst',round(worst,3))
