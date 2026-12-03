fs=require('fs')
T=e=>{throw e}
X=v=>v?.pop?T(v[0]):v
N=a=>a.flat(2).map(X).filter(v=>v?.toFixed)
S=v=>(v=X(v))?.toFixed?+v.toPrecision(15)+'':v===!!v?(v+'').toUpperCase():v
L=x=>x.big?x.toLowerCase():x
K=(v,t,a=1)=>t.findLastIndex(r=>a?r[0]<=v:r[0]==v)+1||T('#N/A')
TRUE=!0
FALSE=!1
SUM=(...a)=>N(a).reduce((s,v)=>s+v,0)
AVERAGE=(...a)=>SUM(...a)/N(a).length
MIN=(...a)=>Math.min(...N(a))
MAX=(...a)=>Math.max(...N(a))
COUNT=(...a)=>a.flat(2).filter(v=>v?.toFixed).length
VLOOKUP=(v,t,c,a)=>t[K(v,t,a)-1][c-1]??T('#REF!')
INDEX=(t,r,c=1)=>(t[r-1]||T(r?'#REF!':'#VALUE!'))[c-1]
MATCH=K
CONCAT=(...a)=>a.flat(2).map(S).join('')
LEFT=(t,n=1)=>t.slice(0,n)
RIGHT=(t,n=1)=>t.slice(-n)
LEN=t=>S(t).length
DATE=(y,m,d)=>y>1899?Date.UTC(y,m-1,d)/864e5+25569:0/0
;[YEAR,MONTH,DAY]=[0,1,2].map(i=>s=>+new Date(864e5*(s-25569)).toJSON().split(/\D/)[i])
d=0
s=[]
g=(k,[a,b]=k.split(':'),t=[])=>b?(Object.keys(C).map(q=>q[0]<a[0]|q[0]>b[0]|q.slice(1)-a.slice(1)<0|b.slice(1)-q.slice(1)<0||(t[q.slice(1)-1]??=[]).push(R(q))),t):X(R(k)??0)
R=(k,c=C[k],v)=>{
if(k in M)return M[k]??T('#CIRC!')
if(c){
M[k]=M[0]
try{v=eval(c.replace(/\$/g,'').replace(/%(")?/g,'$1/100').replace(/"( ?\d+ ?|FALSE)"/g,'$1').replace('TRUE&"','"TRUE').replace(/--/g,'+').replace(/\^/g,'**').replace(/&/g,'+').replace(/<>/g,'!=').replace(/(?<![<>!])=/g,'==').replace(/"?[\w.]+"?(?=[=!]=)|(?<=[=!]=)"?[\w.]+\b"?(?!\()/g,'L($&)').replace(/[A-Z]\d+(:\w+)?/g,'g("$&")').replace(/IF\(|[(),]/g,m=>m[1]?(s[++d]=1,'('):m=='('?(s[++d]=0,m):m==')'?(d--,m):s[d]?'?:'[s[d]++-1]:m))
v=/<"/.test(c)?!0:/NT\("/.test(c)?3:/\^0/.test(c)|v!=v|1/v==0?[/\/[0(]/.test(c)?'#DIV/0!':/"/.test(c)?'#VALUE!':'#NUM!']:v}catch(e){v=e.big?[e]:F[k]?['#NAME?']:c.replace("'",'')}
return M[k]=v}}
for(id of fs.readdirSync('/input')){
C={}
F={}
M={}
o=''
fs.readFileSync(`/input/${id}/workbook.txt`,'utf8').replace(/(.+)\t(=?)(.*)/g,(_,k,e,c)=>{C[k]=c;F[k]=e})
for(k in C)F[k]&&(v=R(k),o+=k+'\t'+(v.big?JSON.stringify(v):(v+'').toUpperCase())+'\n')
fs.mkdirSync('/output/'+id)
fs.writeFileSync(`/output/${id}/values.txt`,o)}
