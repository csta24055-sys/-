import sys,collections,json
import fam
P=dict(fam.BASE);P.update(json.loads(sys.argv[1]))
C=fam.cases('dev',4000);cf=collections.Counter();ow=collections.Counter()
for T,V,lab,on,sub in C:
    g=fam.classify(T,V,P);ok=fam.score(T,lab,on,g)[0]
    if not ok:
        if g[0]==lab: ow[lab[:4]+'/'+sub]+=1
        else: cf[(lab[:4]+'/'+sub,g[0][:4])]+=1
print('onset-wrong',sorted(ow.items(),key=lambda x:-x[1])[:10]);print('label-wrong',cf.most_common(16))
for i,(T,V,l,o) in enumerate(fam.PUB):
    g=fam.classify(T,V,P);print(i+1,l[:5],o,g,fam.score(T,l,o,g)[0])
