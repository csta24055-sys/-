#!/usr/bin/env node
// LAB: the switchable entry builder ("family A": a formula is rewritten into a JavaScript expression and evaluated).
// One entry-style program is put together from fragments; every switch below changes a real piece of the program,
// so a "world" is a configuration and its bytes, its speed and its mismatches are measured, never assumed.
//
// build(config) -> source text (reads /input/<id>/workbook.txt, writes /output/<id>/values.txt).
// A combination that has no implementation throws Unsupported (the world runner records it, it is never faked).
// usage: node lab/build.mjs '{"lazy":"on"}' [--out file]   (prints sizes, never the source)
//
// Switches (first value is the default):
//   cyc    marker | owner | static | preset | none
//            circular references. marker: reading a cell that is being evaluated throws #CIRC! at the reader;
//            owner: that read throws a signal that unwinds to the cell that was read, and every cell on the way is
//            circular; static: reachability in the reference graph, computed before a cell is evaluated (SPEC's rule);
//            preset: the cell's memo holds #CIRC! while it is evaluated; none: no handling (DAG world)
//   iff    scan | sel | both | eager | none
//            IF. scan: its commas become ?: by a depth scan; sel: IF(c,_=>a,_=>b), the chosen thunk is called;
//            both: all three arguments are evaluated, an error in the arm not chosen is dropped unless it is the
//            cycle signal; eager: a plain function; none: IF does not exist
//   lazy   off | on        every function argument is a thunk
//   err    full | single | ord      error codes kept apart; one error state; small ordered integers with a name table
//   tag    array | hash    an error value is a one-element array, or a string scalar recognised by its '#'
//   ech    off | on        errors live in a table of their own (W); the value slot of such a cell holds NaN
//   konst  eval | typed    a constant is evaluated like a formula and rescued, or classified by its text
//   cmp    lwrap | plain | key | rank
//            lwrap: atoms beside = and <> are case-folded; plain: nothing; key: atoms beside any comparison become
//            one totally ordered string key; rank: a two-step comparison, type rank first, value second
//   rng    split | parts | list | unit | lin | grid
//            how a reference is found. split/parts/list: a scan of all cells; unit: every reference is a table,
//            a single cell is its 1x1 case; lin: cells are integers row*32+col and a range is a double loop;
//            grid: a sparse matrix of rows, a range is two slices
//   dates  json | getters | civil      YEAR/MONTH/DAY: toJSON split; UTC getters; integer civil arithmetic
//   dchk   on | off        DATE's year>=1900 rule (off: the ideal day line)
//   agg    each | kernel | msel | alg
//            aggregates one by one; one fold kernel; MIN/MAX and LEFT/RIGHT made by map/select kernels;
//            a spec string of "NAME=expression over n" expanded at start-up
//   memo   on | all | off | text      cell cache; cells and range tables; none; keyed by formula text
//   ev     rec | flow | tramp
//            recursion on demand; passes in file order until nothing changes; an explicit stack, a cell that needs
//            an unknown cell throws its name and is retried after it
//   pre    off | on        formulas rewritten when a cell is evaluated, or all of them when the workbook is read
//   prec15 on | off | edge 15 significant digits everywhere; nowhere; only where a number becomes text
//   text, look, date: on | off        the function families
//   numq, pct, pow0, boolcat, cnt3, ltq, div0, blank0, neg2: on | off     single coercion/error rules
//   syn    regex | ast | rpn
//            the structural rewrite (operators, comparisons, references, IF, thunks) done by regular expressions on
//            the text; by a tokenizer and a precedence parser that builds a tree, emitted as JavaScript; or by the
//            same parser writing a postfix instruction list that a string stack folds into JavaScript
//   fsvar  own | stub      require('fs') in the program, or handed in by the packer's stub (f)

export const DEFAULTS = {
  cyc: 'marker', iff: 'scan', lazy: 'off', err: 'full', tag: 'array', ech: 'off', konst: 'eval', cmp: 'lwrap',
  rng: 'split', dates: 'json', dchk: 'on', agg: 'each', memo: 'on', ev: 'rec', pre: 'off', prec15: 'on',
  text: 'on', look: 'on', date: 'on', numq: 'on', pct: 'on', pow0: 'on', boolcat: 'on', cnt3: 'on', ltq: 'on',
  div0: 'on', blank0: 'on', neg2: 'on', fsvar: 'own', syn: 'regex',
};

export class Unsupported extends Error {}
const CODES = ['', '#DIV/0!', '#VALUE!', '#REF!', '#NAME?', '#N/A', '#NUM!', '#CIRC!'];

export function build(over = {}) {
  const c = { ...DEFAULTS, ...over };
  for (const k of Object.keys(over)) if (!(k in DEFAULTS)) throw new Error('unknown switch ' + k);
  const th = c.lazy === 'on';
  const one = c.err === 'single';
  const ord = c.err === 'ord';
  const hash = c.tag === 'hash';
  const ech = c.ech === 'on';
  const unit = c.rng === 'unit';
  const lin = c.rng === 'lin';
  const flow = c.ev === 'flow';
  const tramp = c.ev === 'tramp';
  const rec = c.ev === 'rec';
  const stat = c.cyc === 'static';
  const owner = c.cyc === 'owner' && rec;
  const all = c.memo === 'all';
  const pre = c.pre === 'on';
  if (ech && hash) throw new Unsupported('with errors in their own channel no error is ever a value, so a tagged scalar has nothing to tag');
  if (ech && c.cyc === 'preset') throw new Unsupported('preset #CIRC! memo is not written for the error channel');
  if (c.memo === 'off' && !rec) throw new Unsupported('pass-based and stack-based evaluation store every value; "no cache" contradicts them');
  if (c.memo === 'off' && c.cyc === 'preset') throw new Unsupported('preset #CIRC! is a memo entry; there is no memo');

  const code = (s) => (one ? "'#N/A'" : ord ? String(CODES.indexOf(s)) : `'${s}'`);
  const E = (s) => `T(${code(s)})`;
  const textKey = c.memo === 'text';
  const key = textKey ? 'c' : 'k'; // the memo key inside R
  const keyD = textKey ? 'C[k]' : 'k'; // and in the driver
  const wkey = (kx) => (textKey ? `C[${kx}]` : kx);
  // the stored form of an error whose code is the JavaScript expression x
  const B = (x, kx = key) => (ech ? `(W[${kx}]=${x},0/0)` : hash ? (ord ? `E[${x}]` : `(${x})`) : `[${x}]`);
  const blank = c.blank0 === 'on' ? '??0' : '';
  const tru = unit ? '!=0' : '';

  const L = [];
  if (c.fsvar === 'own') L.push("f=require('fs')");
  L.push('T=e=>{throw e}');
  if (ord) L.push("E=' #DIV/0! #VALUE! #REF! #NAME? #N/A #NUM! #CIRC!'.split` `");
  if (stat) L.push('Y=0');
  if (!ech) L.push(hash ? "X=v=>v>'#'&v<'$'?T(v):v" : 'X=v=>v.pop?T(v[0]):v');

  // ---- argument lists
  const base = th ? 'a.map(h=>h())' : 'a';
  const flatRaw = `${base}.flat(2)`;
  const flatChk = ech ? `(a=${base},a.map(x=>x?.e&&T(x.e)),a.flat(2))` : flatRaw;
  L.push(ech ? `N=a=>${flatChk}.filter(v=>v==v&&v.toFixed)` : `N=a=>${flatRaw}.map(X).filter(v=>v.toFixed)`);
  const p15 = "+v.toPrecision(15)+''";
  L.push(c.prec15 === 'on' ? `U=v=>v.toFixed?${p15}:(v+'').toUpperCase()` : "U=v=>(v+'').toUpperCase()");
  if (c.text === 'on') {
    const xv = ech ? (unit ? '(v=v.valueOf())' : 'v') : unit ? '(v=X(v.valueOf()))' : '(v=X(v))';
    L.push(`S=v=>${xv}.big?v:${c.prec15 === 'edge' ? `v.toFixed?${p15}:` : ''}U(v)`);
  }
  if (c.cmp === 'lwrap' || c.cmp === 'rank') L.push(unit ? 'l=x=>(x=x.valueOf()).toLowerCase?.()??x' : 'l=x=>x.toLowerCase?.()??x');
  if (c.cmp === 'key') L.push(`q=x=>${unit ? '(x=x.valueOf())' : 'x'}.toFixed?(x+1e9).toFixed(6).padStart(17,0):x.big?'T'+x.toLowerCase():'U'+x`);
  if (c.cmp === 'rank') L.push('w=a=>b=>(a=l(a),b=l(b),(a.big?1:a===!!a?2:0)-(b.big?1:b===!!b?2:0)||(a<b?-1:+(a>b)))');
  L.push('TRUE=!0', 'FALSE=!1');

  // ---- aggregates
  const sumN = th ? 'SUM(_=>n)' : 'SUM(n)';
  const count = `COUNT=(...a)=>${flatRaw}.filter(v=>${ech ? 'v==v&&' : ''}v.toFixed).length`;
  if (c.agg === 'each' || c.agg === 'msel') {
    L.push('SUM=(...a)=>N(a).reduce((s,v)=>s+v,0)', 'AVERAGE=(...a)=>SUM(...a)/N(a).length');
    if (c.agg === 'each') L.push('MIN=(...a)=>Math.min(...N(a))', 'MAX=(...a)=>Math.max(...N(a))');
    else L.push(";['MIN','MAX'].map(h=>eval(h+'=(...a)=>Math.'+h.toLowerCase()+'(...N(a))'))");
  } else if (c.agg === 'kernel') {
    L.push(`;[SUM,AVERAGE,MIN,MAX]=[n=>n.reduce((s,v)=>s+v,0),n=>${sumN}/n.length,n=>Math.min(...n),n=>Math.max(...n)].map(h=>(...a)=>h(N(a)))`);
  } else {
    L.push(`eval('SUM=n.reduce((s,v)=>s+v,0)|AVERAGE=${sumN}/n.length|MIN=Math.min(...n)|MAX=Math.max(...n)'.replace(/(\\w+)=([^|]+)\\|?/g,'$1=(...a)=>(n=N(a),$2);'))`);
  }
  L.push(count);

  // ---- lookups
  if (c.look === 'on') {
    if (!th) {
      L.push(`K=(v,t,a=1)=>t.findLastIndex(r=>a?r[0]<=v:r[0]==v)+1||${E('#N/A')}`);
      L.push(`VLOOKUP=(v,t,c,a)=>t[K(v,t,a)-1][c-1]??${E('#REF!')}`);
      L.push(one ? `INDEX=(t,r,c=1)=>(t[r-1]||T('#N/A'))[c-1]` : `INDEX=(t,r,c=1)=>(t[r-1]||T(r${tru}?${code('#REF!')}:${code('#VALUE!')}))[c-1]`);
    } else {
      L.push(`K=(v,t,a)=>(v=v(),a=a?a():1,t().findLastIndex(r=>a?r[0]<=v:r[0]==v)+1||${E('#N/A')})`);
      L.push(`VLOOKUP=(v,t,c,a)=>t()[K(v,t,a)-1][c()-1]??${E('#REF!')}`);
      L.push(one ? `INDEX=(t,r,c)=>(t()[r()-1]||T('#N/A'))[c?c()-1:0]` : `INDEX=(t,r,c)=>(t()[(r=r())-1]||T(r${tru}?${code('#REF!')}:${code('#VALUE!')}))[c?c()-1:0]`);
    }
    L.push('MATCH=K');
  }

  // ---- text
  if (c.text === 'on') {
    L.push(`CONCAT=(...a)=>${flatChk}.map(S).join\`\``);
    const tv = th ? 't()' : 't';
    const tt = unit ? `S(${tv})` : tv;
    if (c.agg === 'msel') {
      L.push(th ? `;[LEFT,RIGHT]=[0,1].map(i=>(t,n)=>(t=${tt},n=n?n():1,i?t.slice(-n):t.slice(0,n)))` : `;[LEFT,RIGHT]=[0,1].map(i=>(t,n=1)=>i?${tt}.slice(-n):${tt}.slice(0,n))`);
    } else if (!th) L.push(`LEFT=(t,n=1)=>${tt}.slice(0,n)`, `RIGHT=(t,n=1)=>${tt}.slice(-n)`);
    else L.push(`LEFT=(t,n)=>${tt}.slice(0,n?n():1)`, `RIGHT=(t,n)=>${tt}.slice(n?-n():-1)`);
    L.push(`LEN=t=>S(${tv}).length`);
  }

  // ---- dates
  if (c.date === 'on') {
    const chk = c.dchk === 'on';
    if (!th) L.push(`DATE=(y,m,d)=>${chk ? 'y>1899?' : ''}Date.UTC(y,m-1,d)/864e5+25569${chk ? ':0/0' : ''}`);
    else L.push(`DATE=(y,m,d)=>${chk ? '(y=y())>1899?' : ''}Date.UTC(${chk ? 'y' : 'y()'},m()-1,d())/864e5+25569${chk ? ':0/0' : ''}`);
    const s = th ? 's()' : 's';
    // a line that starts with [ must follow a line that ends a statement by itself: right after T's block body
    if (c.dates === 'json') L.splice(L.indexOf('T=e=>{throw e}') + 1, 0, `[YEAR,MONTH,DAY]=[0,1,2].map(i=>s=>+new Date(864e5*(${s}-25569)).toJSON().split(/\\D/)[i])`);
    else if (c.dates === 'getters') {
      L.push(`D=s=>new Date(864e5*(${s}-25569))`);
      L.push('YEAR=s=>D(s).getUTCFullYear()', 'MONTH=s=>D(s).getUTCMonth()+1', 'DAY=s=>D(s).getUTCDate()');
    } else {
      // integer civil-from-days (days since 1970 = serial - 25569)
      L.push(`D=(s,z=${s}-25569+719468,e=Math.floor(z/146097),o=z-e*146097,y=Math.floor((o-(o/1460|0)+(o/36524|0)-(o/146096|0))/365),n=o-(365*y+(y/4|0)-(y/100|0)),p=(5*n+2)/153|0,m=p+(p<10?3:-9))=>[y+e*400+(m<3),m,n-((153*p+2)/5|0)+1]`);
      L.push('YEAR=s=>D(s)[0]', 'MONTH=s=>D(s)[1]', 'DAY=s=>D(s)[2]');
    }
  }

  // ---- IF
  const sig = flow ? 'e==M' : owner ? 'e.k' : `e.k||e==${code('#CIRC!')}`;
  const ifBoth = `IF=(c,a,b,z)=>(z=[c,a,b].map(h=>{try{return[h()]}catch(e){if(${sig})T(e)\nreturn{e}}}),z=z[0].e?z[0]:z[z[0][0]${tru}?1:2],z.e?T(z.e):z[0])`;
  const scanned = c.iff === 'scan' || (!th && (c.iff === 'sel' || c.iff === 'both'));
  if (c.iff === 'sel') L.push(th ? `IF=(c,a,b)=>c()${tru}?a():b()` : `IF=(c,a,b)=>c${tru}?a():b()`);
  if (c.iff === 'both') L.push(ifBoth);
  if (c.iff === 'eager') L.push(th ? `IF=(c,a,b)=>(c=c(),a=a(),b=b(),c${tru}?a:b)` : `IF=(c,a,b)=>c${tru}?a:b`);
  if (scanned && c.syn === 'regex') L.push('d=0', 's=[]');

  // ---- cells and ranges
  const single = (kx) => (ech ? `(u=R(${kx}),${wkey(kx)} in W?T(W[${wkey(kx)}]):u${blank})` : `X(R(${kx})${blank})`);
  const push = (qx) => (ech ? `(u=R(${qx}),${wkey(qx)} in W&&(t.e??=W[${wkey(qx)}]),u)` : `R(${qx})`);
  const cache = (ke, buildExpr) => (!all ? `(${buildExpr},t)` : stat ? `(!Y&&M[${ke}]||(${buildExpr},Y?t:M[${ke}]=t))` : `(M[${ke}]??=(${buildExpr},t))`);
  let refRule;
  let loader;
  const store = `C[k]=c;F[k]=e${pre ? ';O[k]=TR' : ''}`;
  const inBox = `q[0]<a[0]|q[0]>b[0]|q.slice(1)-a.slice(1)<0|b.slice(1)-q.slice(1)<0||(t[q.slice(1)-1]??=[]).push(${push('q')})`;
  if (c.rng === 'split') {
    L.push(`g=(k,[a,b]=k.split\`:\`,t=[]${ech ? ",u" : ""})=>b?${cache("k+'_'", `Object.keys(C).map(q=>${inBox})`)}:${single('k')}`);
    refRule = `.replace(/[A-Z]\\d+(:\\w+)?/g,'g("$&")')`;
    loader = `.replace(/(.+)\\t(=?)(.*)/g,(_,k,e,c)=>{${store}})`;
  } else if (unit) {
    const valof = ech ? `t.e?T(t.e):t.at(-1)?.[0]${blank}` : `X(t.at(-1)?.[0]${blank})`;
    L.push(`g=(k,[a,b=a]=k.split\`:\`,t=[]${ech ? ",u" : ""})=>${cache("k+'_'", `Object.keys(C).map(q=>${inBox}),t.valueOf=_=>${valof}`)}`);
    refRule = `.replace(/[A-Z]\\d+(:\\w+)?/g,'g("$&")')`;
    loader = `.replace(/(.+)\\t(=?)(.*)/g,(_,k,e,c)=>{${store}})`;
  } else if (c.rng === 'parts') {
    L.push(`g=(p,x,q,y,t=[],k=p+x${ech ? ",u" : ""})=>q?${cache("k+q+y+'_'", `Object.keys(C).map(z=>z<p|z[0]>q|z.slice(1)<x|z.slice(1)>y||(t[z.slice(1)-1]??=[]).push(${push('z')}))`)}:${single('k')}`);
    refRule = `.replace(/([A-Z])(\\d+)(:(.)(\\d+))?/g,'g("$1",$2,"$4",$5)')`;
    loader = `.replace(/(.+)\\t(=?)(.*)/g,(_,k,e,c)=>{${store}})`;
  } else if (c.rng === 'list') {
    L.push(`g=(p,x,q,y,t=[],k=p+x${ech ? ",u" : ""})=>q?${cache("k+q+y+'_'", `A.map(([z,u,w])=>u<p|u>q|w<x|w>y||(t[w-1]??=[]).push(${push('z')}))`)}:${single('k')}`);
    refRule = `.replace(/([A-Z])(\\d+)(:(.)(\\d+))?/g,'g("$1",$2,"$4",$5)')`;
    loader = `.replace(/((.)(\\d+))\\t(=?)(.*)/g,(_,k,u,w,e,c)=>{${store};A.push([k,u,w])})`;
  } else if (c.rng === 'grid') {
    L.push(`g=(p,x,q,y,t=[],k=p+x${ech ? ",u" : ""})=>q?${cache("k+q+y+'_'", `G.slice(x,y+1).map((r,i)=>r.slice(p.charCodeAt()&31,(q.charCodeAt()&31)+1).map(z=>(t[x+i-1]??=[]).push(${push('z')})))`)}:${single('k')}`);
    refRule = `.replace(/([A-Z])(\\d+)(:(.)(\\d+))?/g,'g("$1",$2,"$4",$5)')`;
    loader = `.replace(/((.)(\\d+))\\t(=?)(.*)/g,(_,k,u,w,e,c)=>{${store};(G[w]??=[])[u.charCodeAt()&31]=k})`;
  } else {
    const ke = "a+'_'+b";
    const hit = !all ? '' : stat ? `if(!Y&&M[${ke}])return M[${ke}]\n` : `if(M[${ke}])return M[${ke}]\n`;
    const ret = !all ? 't' : stat ? `Y?t:M[${ke}]=t` : `M[${ke}]=t`;
    L.push(`g=(a,b,t=[],y=a>>5,x,n${ech ? ",u" : ""})=>{if(!b)return ${single('a')}\n${hit}for(;y<=b>>5;y++)for(x=a&31;x<=(b&31);x++)(n=y*32+x)in C&&(t[y-1]??=[]).push(${push('n')})\nreturn ${ret}}`);
    refRule = `.replace(/([A-Z])(\\d+)(:(.)(\\d+))?/g,(_,p,x,r,q,y)=>'g('+(x*32+(p.charCodeAt()&31))+(r?','+(y*32+(q.charCodeAt()&31)):'')+')')`;
    loader = `.replace(/(.)(\\d+)\\t(=?)(.*)/g,(_,u,w,e,c)=>{k=w*32+(u.charCodeAt()&31);${store};A[k]=u+w})`;
  }

  // ---- the formula -> JavaScript pipeline
  let tr = `c.replace(/\\$/g,'')`;
  if (c.pct === 'on') tr += `.replace(/%(")?/g,'$1/100')`;
  if (c.numq === 'on') tr += `.replace(/"( ?\\d+ ?|FALSE)"/g,'$1')`;
  if (c.boolcat === 'on' && c.text === 'on') tr += `.replace('TRUE&"','"TRUE')`;
  if (c.neg2 === 'on') tr += `.replace(/--/g,'+')`;
  const lit = tr; // the literal-level rules above stay text rules in every syntax
  if (c.syn !== 'regex') {
    const TOK = '/\\d+\\.?\\d*([eE][+-]?\\d+)?|\\.\\d+|"[^"]*"|[A-Z]\\d+(:[A-Z]\\d+)?|\\w+|<=|>=|<>|\\S/g';
    const leaf = `n.big?/^[A-Z]\\d/.test(n)?n${refRule}:n`;
    L.push("bp={'=':1,'<>':1,'<':1,'>':1,'<=':1,'>=':1,'&':2,'+':3,'-':3,'*':4,'/':4,'^':5}", "e2={'=':'==','<>':'!='}");
    L.push({
      plain: "cm=(o,x,y)=>'('+x+(e2[o]||o)+y+')'",
      lwrap: "cm=(o,x,y)=>e2[o]?'(l('+x+')'+e2[o]+'l('+y+'))':'('+x+o+y+')'",
      key: "cm=(o,x,y)=>'(q('+x+')'+(e2[o]||o)+'q('+y+'))'",
      rank: "cm=(o,x,y)=>'(w('+x+')('+y+')'+(e2[o]||o)+'0)'",
    }[c.cmp]);
    const ifp = c.iff === 'scan' ? `o=='IF'?'('+x+'${tru}?'+y+':'+z+')':` : th ? '' : c.iff === 'sel' ? "o=='IF'?'IF('+x+',_=>'+y+',_=>'+z+')':" : c.iff === 'both' ? "o=='IF'?'IF(_=>'+x+',_=>'+y+',_=>'+z+')':" : '';
    L.push(`mk=(o,a,[x,y,z]=a)=>o=='-u'|o=='+u'?'('+o[0]+x+')':o=='^'?'('+x+'**'+y+')':o=='&'?'('+x+'+'+y+')':bp[o]<2?cm(o,x,y):${ifp}/\\W/.test(o)?'('+x+o+y+')':o+'('+a.map(v=>${th ? "'_=>'+v" : 'v'})+')'`);
    if (c.syn === 'ast') {
      L.push("pb=(m,x=tk[ti++],a,o,z)=>{if(x=='(')a=pb(0),ti++\nelse if(x=='-'|x=='+')a=[x+'u',pb(6)]\nelse if(tk[ti]=='('&&/^\\w/.test(x)){a=[x]\nif(tk[++ti]==')')ti++\nelse do a.push(pb(0))\nwhile(tk[ti++]==',')}else a=x\nfor(;z=bp[o=tk[ti]],z>m;)ti++,a=[o,a,pb(z)]\nreturn a}");
      L.push(`em=n=>${leaf}:mk(n[0],n.slice(1).map(em))`);
      L.push(`V=c=>(tk=${lit}.match(${TOK})||[],ti=0,em(pb(0)))`);
    } else {
      L.push("pr=(m,x=tk[ti++],o,z,n=0)=>{if(x=='(')pr(0),ti++\nelse if(x=='-'|x=='+')pr(6),po.push([x+'u',1])\nelse if(tk[ti]=='('&&/^\\w/.test(x)){if(tk[++ti]==')')ti++\nelse do pr(0),n++\nwhile(tk[ti++]==',')\npo.push([x,n])}else po.push(x)\nfor(;z=bp[o=tk[ti]],z>m;)ti++,pr(z),po.push([o,2])}");
      L.push(`V=c=>(tk=${lit}.match(${TOK})||[],ti=0,po=[],pr(0),st=[],po.map(n=>st.push(${leaf}:mk(n[0],n[1]?st.splice(-n[1]):[]))),st[0])`);
    }
    tr = 'V(c)';
  } else {
  tr += `.replace(/\\^/g,'**').replace(/&/g,'+').replace(/<>/g,'!=').replace(/(?<![<>!])=/g,'==')`;
  if (c.cmp === 'lwrap') tr += `.replace(/[\\w."]+(?=[=!]=)|(?<=[=!]=)[\\w."]+(?![\\w(])/g,'l($&)')`;
  if (c.cmp === 'key') tr += `.replace(/[\\w."]+(?=[<>=!])|(?<=[<>=])[\\w."]+(?![\\w(])/g,'q($&)')`;
  if (c.cmp === 'rank') tr += `.replace(/(?<![-+*\\/\\w.")])([\\w."]+)([<>]=?|[=!]=)([\\w."]+)(?![-+*\\/\\w(])/g,'(w($1)($3)$20)')`;
  tr += refRule;
  if (scanned) {
    const open = c.iff === 'scan' ? "'('" : c.iff === 'sel' ? 'm' : "'IF(_=>'";
    const comma = c.iff !== 'scan' ? "',_=>'" : unit ? "['!=0?',':'][s[d]++-1]" : "'?:'[s[d]++-1]";
    tr += `.replace(/IF\\(|[(),]/g,m=>m[1]?(s[++d]=1,${open}):m=='('?(s[++d]=0,m):m==')'?(d--,m):s[d]?${comma}:m)`;
  }
  // thunks: after every function's "(" and every comma, except inside the g(...) calls the reference rule wrote
  if (th) tr += `.replace(/g\\([^)]*\\)|(?<=[A-Z])\\(|,/g,m=>m[1]?m:m+'_=>')`;
  }
  loader = loader.replace('O[k]=TR', () => `O[k]=${tr}`);
  const trx = pre ? 'O[k]' : tr;

  // ---- one cell
  let cls = '';
  if (c.ltq === 'on' && (c.cmp === 'lwrap' || c.cmp === 'plain')) cls += `/<"/.test(c)?!0:`;
  if (c.cnt3 === 'on') cls += `/NT\\("/.test(c)?3:`;
  const bad = (c.pow0 === 'on' ? `/\\^0/.test(c)|` : '') + 'v!=v|1/v==0';
  const reason = one || ord
    ? (c.div0 === 'on' ? `/\\/[0(]/.test(c)?${code('#DIV/0!')}:` : '') + `/"/.test(c)?${code('#VALUE!')}:${code('#NUM!')}`
    : c.div0 === 'on' ? `/\\/[0(]/.test(c)?'#DIV/0!':/"/.test(c)?'#VALUE!':'#NUM!'` : `/"/.test(c)?'#VALUE!':'#NUM!'`;
  cls += `${bad}?${B(one ? "'#N/A'" : reason)}:v`;
  const name = B(code('#NAME?'));
  const circ = B(code('#CIRC!'));
  const caught = ech ? (ord ? `e.toFixed?(W[${key}]=e,0/0)` : `e.big?(W[${key}]=e,0/0)`) : hash ? (ord ? 'e.toFixed?E[e]:e.big?e' : 'e.big?e') : ord ? 'e.toFixed?[e]' : 'e.big?[e]';
  const typed = c.konst === 'typed';
  const rescueExpr = `${caught}:${typed ? name : `F[k]?${name}:c.replace("'",'')`}`;
  const typedExpr = `c==+c?+c:c=='TRUE'||c!='FALSE'&&c.replace("'",'')`;
  const evalLine = `v=eval(${trx})${unit ? '.valueOf()' : ''}\nv=${cls}`;
  const collect = stat ? 'if(Y)return Y.push(k),0\n' : '';
  if (stat) {
    // the static reference graph: P[k] = the cells k's formula names, found by running its g(...) calls in collect mode
    const depSrc = pre ? 'O[k]' : `(c=>${tr})(C[k])`;
    L.push(`Z=(k,j,n={})=>(P[k]??=(Y=[],${depSrc}.match(/g\\([^)]*\\)/g)?.map(eval),[Y,Y=0][0])).some(q=>F[q]&&(q==j||!n[q]&&(n[q]=1,Z(q,j,n))))`);
  }
  if (flow) {
    // a formula cell that is not known yet stops whoever reads it (T(M)); J is the cell being tried
    L.push(`R=(k,c=C[k],v)=>{${collect}if(${key} in M)return M[${key}]\nif(c){${typed ? `if(!F[k])return M[${key}]=${typedExpr}\n` : ''}if(F[k]&&k!=J)T(M)\nJ=0\n${stat ? `if(F[k]&&Z(k,k))return M[${key}]=${circ}\n` : ''}try{${evalLine}}catch(e){if(e==M)T(M)\nv=${rescueExpr}}\nreturn M[${key}]=v}}`);
  } else if (tramp) {
    // a formula cell that is not known yet throws its name; H marks a read that closed a cycle
    L.push(`R=(k,c=C[k],v)=>{${collect}if(${key} in M)return M[${key}]\nif(c){${typed ? `if(!F[k])return M[${key}]=${typedExpr}\n` : ''}if(F[k]&&k!=J)H[j+' '+k]?${E('#CIRC!')}:T({k})\nJ=0\n${stat ? `if(F[k]&&Z(k,k))return M[${key}]=${circ}\n` : ''}try{${evalLine}}catch(e){if(e.k)T(e)\nv=${rescueExpr}}\nreturn M[${key}]=v}}`);
  } else if (c.memo !== 'off') {
    const hit = c.cyc === 'marker' || stat ? `if(${key} in M)return M[${key}]??${E('#CIRC!')}` : owner ? `if(${key} in M)return M[${key}]??T({k:${key}})` : `if(${key} in M)return M[${key}]`;
    const before = c.cyc === 'preset' ? `M[${key}]=${circ}\n` : c.cyc === 'none' ? '' : stat ? `M[${key}]=v\nif(F[k]&&Z(k,k))return M[${key}]=${circ}\n` : `M[${key}]=v\n`;
    const rescue = owner ? `if(e.k){M[${key}]=v=${circ}\nif(e.k!=${key})T(e)}else v=${rescueExpr}` : `v=${rescueExpr}`;
    L.push(`R=(k,c=C[k],v)=>{${collect}${hit}\nif(c){${typed ? `if(!F[k])return M[${key}]=${typedExpr}\n` : ''}${before}try{${evalLine}}catch(e){${rescue}}\nreturn M[${key}]=v}}`);
  } else {
    // no cache: I[k] marks a cell being evaluated (the cycle guard still has to exist)
    const guard = c.cyc === 'none' ? '' : `if(I[k])${owner ? 'T({k})' : E('#CIRC!')}\n`;
    const rescue = owner ? `if(e.k){I[k]=0\nif(e.k!=k)T(e)\nv=${circ}}else v=${rescueExpr}` : `v=${rescueExpr}`;
    L.push(`R=(k,c=C[k],v)=>{${collect}${guard}if(c){${typed ? `if(!F[k])return ${typedExpr}\n` : ''}${stat ? `if(F[k]&&Z(k,k))return ${circ}\n` : ''}I[k]=1\ntry{${evalLine}}catch(e){${rescue}}\nI[k]=0\nreturn v}}`);
  }

  // ---- the run over every instance
  L.push(`for(i of f.readdirSync('/input')){C={}\nF={}\nM={}\nI={}\nP={}\n${c.rng === 'list' ? 'A=[]' : 'A={}'}\nW={}\nH={}\nO={}\nG=[]\no=''`);
  L.push(`f.readFileSync(\`/input/\${i}/workbook.txt\`,'utf8')${loader}`);
  const str = 'v.big?JSON.stringify(v):U(v)';
  const show = ech ? `(${keyD} in W?${ord ? `E[W[${keyD}]]` : `W[${keyD}]`}:${str})` : hash ? `(v.big?v>'#'&v<'$'?v:JSON.stringify(v):U(v))` : ord ? `(v.pop?E[v]:${str})` : `(${str})`;
  const nm = lin ? 'A[k]' : 'k';
  if (flow) L.push(`for(m=1;m;)for(k in m=0,C)if(F[k]&&!(${keyD} in M))try{J=k;R(k);m=1}catch(e){}`, `for(k in C)F[k]&&(v=${c.cyc === 'none' ? `M[${keyD}]` : `${keyD} in M?M[${keyD}]:${B(code('#CIRC!'), keyD)}`},o+=${nm}+'\\t'+${show}+'\\n')`);
  else if (tramp) L.push(`for(k in C)if(F[k])for(h=[k];j=J=h.at(-1);)try{R(j);h.pop()}catch(e){h.includes(e.k+'')?H[j+' '+e.k]=1:h.push(e.k+'')}`, `for(k in C)F[k]&&(v=M[${keyD}],o+=${nm}+'\\t'+${show}+'\\n')`);
  else L.push(`for(k in C)F[k]&&(v=R(k),o+=${nm}+'\\t'+${show}+'\\n')`);
  L.push(`f.mkdirSync('/output/'+i)`);
  L.push(`f.writeFileSync(\`/output/\${i}/values.txt\`,o)}`);
  let src = L.join('\n');
  // per-instance tables nobody uses are dropped so that a switch's bytes are its own
  for (const [decl, ...used] of [['I={}\n', 'I['], ['P={}\n', 'P['], ['A=[]\n', 'A.'], ['A={}\n', 'A['], ['W={}\n', 'W['], ['H={}\n', 'H['], ['O={}\n', 'O['], ['G=[]\n', 'G[', 'G.'], ['M={}\n', 'M[', ' in M']]) {
    if (!used.some((u) => src.includes(u))) src = src.replace(decl, '');
  }
  return src;
}

if (process.argv[1] && process.argv[1].endsWith('build.mjs')) {
  const { writeFileSync } = await import('node:fs');
  const { pack } = await import('./pack.mjs');
  const args = process.argv.slice(2);
  const cfg = args[0] && !args[0].startsWith('--') ? JSON.parse(args[0]) : {};
  const src = build(cfg);
  const at = args.indexOf('--out');
  if (at >= 0) writeFileSync(args[at + 1], src);
  console.log(JSON.stringify({ config: cfg, raw: Buffer.byteLength(src), packed: pack(src).length }));
}
