f=require('fs')
D=e=>{throw e}
[YEAR,MONTH,DAY]=[0,1,2].map(v=>b=>+new Date(864e5*(b-25569)).toJSON().split(/\D/)[v])
Z=U=>U.flat(2).filter(C=>C.toFixed)
COUNT=(...U)=>Z(U).length
h=C=>C.pop?D(C[0]):C
DATE=(l,I,x)=>l>1899?Date.UTC(l,I-1,x)/864e5+25569:0/0
w=C=>(C=h(C)).big?C:C.toFixed?+C.toPrecision(15)+'':G(C)
CONCAT=(...U)=>U.flat(2).map(w).join``
LEFT=(M,n=1)=>M.slice(0,n)
P=(C,M,U=1)=>M.findLastIndex(t=>U?t[0]<=C:t[0]==C)+1||D('#N/A')
VLOOKUP=(C,M,N,U)=>M[P(C,M,U)-1][N-1]??D('#REF!')
INDEX=(M,t,N=1)=>(M[t-1]||D(t?'#REF!':'#VALUE!'))[N-1]
FALSE=!1
MATCH=P
X=U=>Z(U.flat(2).map(h))
b=[x=0]
TRUE=!0
LEN=M=>w(M).length
RIGHT=(M,n=1)=>M.slice(-n)
H=R=>R.toLowerCase?.()??R
G=C=>(C+'').toUpperCase()
g=(A,[U,W]=A.split`:`,M=[])=>W?(Object.keys(y).map(u=>u[0]<U[0]|u[0]>W[0]|(R=u.slice(1))<+U.slice(1)|R>+W.slice(1)||(M[R-1]??=[]).push(j(u))),M):h(j(A)??0)
j=(A,N=y[A],C)=>{if(N in m)return m[N]??D('#CIRC!')
if(N){m[N]=C
try{C=eval([[/%(")?/g,'$1/100'],[/\$|"(\d+|FALSE)"/g,'$1'],['TRUE&"','"TRUE'],[/--|&/g,'+'],[/\^/g,'**'],[/<>/g,'!='],[/(?<![<>!])=/g,'=='],[/[\w."]+(?=[=!]=)|(?<=[=!]=)[\w."]+(?![\w(])/g,'H($&)'],[/[A-Z]\d+(:\w+)?/g,'g("$&")'],[/IF\(|[(),]/g,I=>I==','?b[x]?'?:'[b[x]++-1]:I:I==')'?(x--,I):(b[++x]=I>'(','(')]].reduce((N,[a,c])=>N.replace(a,c),N))
C=(Q=t=>N.match(t))`<"`?!0:Q`NT."`?3:Q`\\^0`||C!=C||1/C==0?[Q`/[0(]`?'#DIV/0!':Q`"`?'#VALUE!':'#NUM!']:C}catch(e){C=e.big?[e]:r[A]?['#NAME?']:N.replace("'",'')}
return m[N]=C}}
[MIN,MAX,SUM,AVERAGE]=[Math.min,Math.max,(...a)=>eval(a.join`+`)||0,(...a)=>SUM(...a)/a.length].map(F=>(...U)=>F(...X(U)))
for(v of f.readdirSync('/input')){y={}
r={}
m={}
i='';(f.readFileSync(`/input/${v}/workbook.txt`)+'').replace(/(.+)	(=?)(.*)/g,(Y,A,e,N)=>r[y[A]=N,A]=e)
for(A in y)r[A]&&(C=j(A),i+=A+`	${C.big?`"${C}"`:G(C)}
`)
f.mkdirSync(O=`/output/${v}`)
f.writeFileSync(O+'/values.txt',i)}