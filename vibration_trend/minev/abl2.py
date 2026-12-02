import sys
sys.path.insert(0,'../compact/golf');sys.path.insert(0,'../compact')
import auto
W=sys.argv[3] if len(sys.argv)>3 else 'small'
src=open(sys.argv[1]).read();exec(open(sys.argv[2]).read())
r=auto.evaluate(src,None,'small');print('base',r['size'],r['pub'],r['acc'],r['per'])
for name,rs in V.items():
    s=src
    for a,b in rs:
        assert a in s,(name,a); s=s.replace(a,b)
    try: compile(s,'x','exec')
    except SyntaxError as e: print(name,'SYNTAX');continue
    r=auto.evaluate(s,None,W);print(name,r['size'],r['pub'],r['acc'],r['per'],r['err'][-60:],flush=True)
