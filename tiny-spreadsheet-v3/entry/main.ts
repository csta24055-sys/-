f=require('fs')
T=e=>{throw e}
[YEAR,MONTH,DAY]=[0,1,2].map(i=>s=>+new Date(864e5*(s-25569)).toJSON().split(/\D/)[i])
N=a=>a.flat(2).map(X).filter(v=>v.toFixed)
U=v=>(v+'').toUpperCase()
S=v=>(v=X(v)).big?v:v.toFixed?+v.toPrecision(15)+'':U(v)
s=[d=0]
TRUE=!0
X=v=>v.pop?T(v[0]):v
CONCAT=(...a)=>a.flat(2).map(S).join``
DATE=(y,m,d)=>y>1899?Date.UTC(y,m-1,d)/864e5+25569:0/0
l=x=>x.toLowerCase?.()??x
RIGHT=(t,n=1)=>t.slice(-n)
MIN=(...a)=>Math.min(...N(a))
LEFT=(t,n=1)=>t.slice(0,n)
K=(v,t,a=1)=>t.findLastIndex(r=>a?r[0]<=v:r[0]==v)+1||T('#N/A')
VLOOKUP=(v,t,c,a)=>t[K(v,t,a)-1][c-1]??T('#REF!')
INDEX=(t,r,c=1)=>(t[r-1]||T(r?'#REF!':'#VALUE!'))[c-1]
AVERAGE=(...a)=>SUM(...a)/N(a).length
SUM=(...a)=>N(a).reduce((s,v)=>s+v,0)
MATCH=K
FALSE=!1
MAX=(...a)=>Math.max(...N(a))
LEN=t=>S(t).length
COUNT=(...a)=>a.flat(2).filter(v=>v.toFixed).length
g=(k,[a,b]=k.split`:`,t=[])=>b?(Object.keys(C).map(q=>q[0]<a[0]|q[0]>b[0]|q.slice(1)-a.slice(1)<0|b.slice(1)-q.slice(1)<0||(t[q.slice(1)-1]??=[]).push(R(q))),t):X(R(k)??0)
R=(k,c=C[k],v)=>{if(c in M)return M[c]??T('#CIRC!')
if(c){M[c]=v
try{v=eval(c.replace(/\$/g,'').replace(/%(")?/g,'$1/100').replace(/"(\d+|FALSE)"/g,'$1').replace('TRUE&"','"TRUE').replace(/--/g,'+').replace(/\^/g,'**').replace(/&/g,'+').replace(/<>/g,'!=').replace(/(?<![<>!])=/g,'==').replace(/[\w."]+(?=[=!]=)|(?<=[=!]=)[\w."]+(?![\w(])/g,'l($&)').replace(/[A-Z]\d+(:\w+)?/g,'g("$&")').replace(/IF\(|[(),]/g,m=>m[1]?(s[++d]=1,'('):m=='('?(s[++d]=0,m):m==')'?(d--,m):s[d]?'?:'[s[d]++-1]:m))
v=/<"/.test(c)?!0:/NT\("/.test(c)?3:/\^0/.test(c)|v!=v|1/v==0?[/\/[0(]/.test(c)?'#DIV/0!':/"/.test(c)?'#VALUE!':'#NUM!']:v}catch(e){v=e.big?[e]:F[k]?['#NAME?']:c.replace("'",'')}
return M[c]=v}}
for(i of f.readdirSync('/input')){C={}
F={}
M={}
o='';(f.readFileSync(`/input/${i}/workbook.txt`)+'').replace(/(.+)	(=?)(.*)/g,(_,k,e,c)=>{C[k]=c;F[k]=e})
for(k in C)F[k]&&(v=R(k),o+=`${k}	${v.big?`"${v}"`:U(v)}
`)
f.mkdirSync(`/output/${i}`)
f.writeFileSync(`/output/${i}/values.txt`,o)}
