f=require('fs')
P=(v,A,o,s,L,c)=>{c=c.split` `
for(S=[t=0];t<L;S[++t]=S[t-1]+v[i])A[i=o+s*t]=0
G=L+2-(k=c.length)
for(j of c)G-=j
for(M=[],q=b=j=0;j<k;b+=-~c[j++])for(g=0;g<G;M[q++]=g++&&M[q-2]>u?M[q-2]:u)u=(j?M[q-G]:0)+S[b+g+ +c[j]]-S[b+g]
for(g=G;j--;q-=G){for(b-=-~c[j];--g&&M[q-1]==M[q-2];)q--
for(t=c[j];t--;)A[o+s*(b+g+t)]=1
g++}}
for(n=B=0;n++<10;f.writeFileSync(p+'/solution.txt',z)){[w,...l]=(f.readFileSync('/input'+(p='/i'+(''+(n+1e3)).slice(1))+'/puzzle.txt')+'').split`
`
;[W,H]=w.split` `
N=W*H
x=Array(N).fill(0)
y=[...x]
a=[...x]
c=[...x]
for(d=e=1;d&&e++<3e4&&(B+=N)<3e8;){for(r=0;r<H;r++)P(y,a,r*W,1,+W,l[r])
for(r=0;r<W;r++)P(x,c,r,+W,+H,l[+H+r])
for(d=t=0;t<N;y[t]+=(5*c[t]-a[t++])/8-m)d|=a[t]^c[t],x[t]+=(5*a[t]-c[t])/8-(m=(x[t]+y[t])/4)}
for(z='',t=0;t<N;)z+=(a[t++]?'#':'.')+(t%W?'':`
`)
f.mkdirSync(p='/output'+p)}
