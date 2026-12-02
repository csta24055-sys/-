import sys,json
sys.path.insert(0,'../compact/golf');sys.path.insert(0,'../compact')
import auto
src=open(sys.argv[1]).read()
V={'base':[],
 'noD':[("t[i-1]-t[0]>=10 and ","")],
 'noBack':[("\n    while y[k-1]>h:k-=1","")],
 'onT':[("o=(t[k-1]+t[k])/2","o=t[k]")],
 'Flast':[("F=sorted(y[-3:])[1]","F=y[-1]")],
 'spikeAbs':[("F-h<(max(y[i:])-h)*.3","F<h*1.2")],
 'noRise':[("    elif F>max(y[i:i+(n-i)//3]):l='sustained_rise'\n","")],
 'noC':[("    if t[-1]-t[i]<7:l,o='insufficient_data',None\n    elif","    if")],
 'w2':[("min(y[i:i+3])","min(y[i:i+2])")],
}
for k,rs in V.items():
    s=src
    for a,b in rs:
        assert a in s,(k,a); s=s.replace(a,b)
    r=auto.evaluate(s,None,'small');print(k,r['size'],r['pub'],r['acc'],r['per'],r['err'][-80:],flush=True)
