f=require('fs')
P=(v,A,o,s,L,c,S,M,t,i,G,k,j,q,b,g,u)=>{for(S=[t=0];t<L;S[++t]=S[t-1]+v[i])A[i=o+s*t]=0
G=L+2-(k=c.length)
for(j of c)G-=j
for(M=[],q=b=j=0;j<k;b+=c[j++]+1)for(g=0;g<G;M[q++]=g++&&M[q-2]>u?M[q-2]:u)u=(j?M[q-G]:0)+S[b+g+c[j]]-S[b+g]
for(g=G;j--;q-=G){for(b-=c[j]+1;--g&&M[q-1]==M[q-2];)q--
for(t=c[j];t--;)A[o+s*(b+g+t)]=1
g++}}
B=0
for(p of f.readdirSync('/input')){[[W,H],...l]=(f.readFileSync(`/input/${p}/puzzle.txt`)+'').split`
`.map(s=>s.split` `.map(Number))
N=W*H
x=[]
y=[]
a=[]
c=[]
for(d=1,e=0;d&&(B+=N)<1e8;){if(!(e++%3e3))for(t=N;t--;)x[t]=y[t]=(t*t+e)%7/7
for(r=0;r<H;r++)P(y,a,r*W,1,W,l[r])
for(r=d=0;r<W;d|=u!=l[H+r++]+',')for(P(x,c,r,W,H,l[H+r]),u='',t=g=0;t<=H;)a[r+W*t++]?g++:g&&(u+=g+',',g=0)
for(t=0;t<N;y[t]+=(5*c[t]-a[t++])/8-m)x[t]+=(5*a[t]-c[t])/8-(m=(x[t]+y[t])/4)}
for(z='',t=0;t<N;)z+=(a[t++]?'#':'.')+(t%W?'':`
`)
f.mkdirSync(p='/output/'+p)
f.writeFileSync(p+'/solution.txt',z)}
