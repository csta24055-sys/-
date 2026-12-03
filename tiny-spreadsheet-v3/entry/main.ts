f=require('fs')
D=e=>{throw e}
[YEAR,MONTH,DAY]=[0,1,2].map(v=>b=>+new Date(864e5*(b-25569)).toJSON().split(/\D/)[v])
COUNT=(...U)=>U.flat(2).filter(C=>C.toFixed).length
h=C=>C.pop?D(C[0]):C
DATE=(l,I,x)=>l>1899?Date.UTC(l,I-1,x)/864e5+25569:0/0
w=C=>(C=h(C)).big?C:C.toFixed?+C.toPrecision(15)+'':G(C)
CONCAT=(...U)=>U.flat(2).map(w).join``
SUM=(...U)=>eval(X(U).join`+`)||0
AVERAGE=(...U)=>SUM(...U)/X(U).length
MIN=(...U)=>Math.min(...X(U))
LEFT=(M,n=1)=>M.slice(0,n)
P=(C,M,U=1)=>M.findLastIndex(t=>U?t[0]<=C:t[0]==C)+1||D('#N/A')
VLOOKUP=(C,M,N,U)=>M[P(C,M,U)-1][N-1]??D('#REF!')
INDEX=(M,t,N=1)=>(M[t-1]||D(t?'#REF!':'#VALUE!'))[N-1]
FALSE=!1
MATCH=P
X=U=>U.flat(2).map(h).filter(C=>C.toFixed)
b=[x=0]
TRUE=!0
MAX=(...U)=>Math.max(...X(U))
LEN=M=>w(M).length
RIGHT=(M,n=1)=>M.slice(-n)
H=R=>R.toLowerCase?.()??R
G=C=>(C+'').toUpperCase()
g=(A,[U,W]=A.split`:`,M=[])=>W?(Object.keys(y).map(u=>u[0]<U[0]|u[0]>W[0]|u.slice(1)-U.slice(1)<0|W.slice(1)-u.slice(1)<0||(M[u.slice(1)-1]??=[]).push(j(u))),M):h(j(A)??0)
j=(A,N=y[A],C)=>{if(N in m)return m[N]??D('#CIRC!')
if(N){m[N]=C
try{C=eval(N.replace(/\$/g,'').replace(/%(")?/g,'$1/100').replace(/"(\d+|FALSE)"/g,'$1').replace('TRUE&"','"TRUE').replace(/--/g,'+').replace(/\^/g,'**').replace(/&/g,'+').replace(/<>/g,'!=').replace(/(?<![<>!])=/g,'==').replace(/[\w."]+(?=[=!]=)|(?<=[=!]=)[\w."]+(?![\w(])/g,'H($&)').replace(/[A-Z]\d+(:\w+)?/g,'g("$&")').replace(/IF\(|[(),]/g,I=>I==','?b[x]?'?:'[b[x]++-1]:I:I==')'?(x--,I):(b[++x]=I>'(','(')))
C=N.match`<"`?!0:N.match`NT."`?3:N.match`\\^0`||C!=C||1/C==0?[N.match`/[0(]`?'#DIV/0!':N.match`"`?'#VALUE!':'#NUM!']:C}catch(e){C=e.big?[e]:r[A]?['#NAME?']:N.replace("'",'')}
return m[N]=C}}
for(v of f.readdirSync('/input')){y={}
r={}
m={}
i='';(f.readFileSync(`/input/${v}/workbook.txt`)+'').replace(/(.+)	(=?)(.*)/g,(Y,A,e,N)=>{y[A]=N;r[A]=e})
for(A in y)r[A]&&(C=j(A),i+=A+`	${C.big?`"${C}"`:G(C)}
`)
f.mkdirSync(`/output/${v}`)
f.writeFileSync(`/output/${v}/values.txt`,i)}
