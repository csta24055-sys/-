#!/usr/bin/env node
// LAB: the switchable entry builder. One entry-style program (formula -> JavaScript, evaluated cell by cell) is put
// together from fragments; every switch below changes a real piece of the program, so a "world" is a configuration
// and its bytes, its speed and its mismatches are measured, never assumed.
//
// build(config) -> source text (reads /input/<id>/workbook.txt, writes /output/<id>/values.txt).
// usage: node lab/build.mjs '{"iff":"thunk"}' [--out file]   (prints sizes, never the source)
//
// Switches (first value is the default):
//   cyc    marker | preset | none | static     circular references: in-progress marker that throws on any read;
//                                               v1's preset #CIRC! memo; no handling (DAG world); static graph (exact)
//   iff    scan | thunk | eager                IF: commas rewritten to ?: by a depth scan; every argument a thunk;
//                                               a plain eager function (both branches always evaluated)
//   err    full | single                       error codes kept apart, or one error state
//   cmp    lwrap | plain                       text equality case-folded by wrapping the atoms beside = and <>, or not
//   rng    split | parts | list                how g() finds a range's cells
//   dates  json | getters | civil              YEAR/MONTH/DAY: toJSON split; UTC getters; integer civil arithmetic
//   agg    each | kernel                       SUM/AVERAGE/MIN/MAX/COUNT written one by one, or made by one loop
//   memo   on | off | text                     cell values cached by cell, recomputed on every read, or cached by
//                                               formula text (equal formulas share one evaluation)
//   tag    array | hash                        an error is a one-element array, or a string scalar tagged by its '#'
//   ev     rec | flow                          cells evaluated by recursion on demand, or by repeated passes in file
//                                               order (a cell waits until what it reads is known; what never settles is circular)
//   text   on | off                            text functions and text coercion present (off: numbers-only world)
//   look   on | off                            VLOOKUP/INDEX/MATCH present
//   date   on | off                            DATE/YEAR/MONTH/DAY present
//   numq, pct, pow0, boolcat, cnt3, ltq, div0, prec15, blank0, neg2   single coercion/error rules, on | off
//   fsvar  own | stub                          require('fs') in the program, or handed in by the packer's stub (f)

export const DEFAULTS = {
  cyc: 'marker', iff: 'scan', err: 'full', cmp: 'lwrap', rng: 'split', dates: 'json', agg: 'each', memo: 'on',
  text: 'on', look: 'on', date: 'on', numq: 'on', pct: 'on', pow0: 'on', boolcat: 'on', cnt3: 'on', ltq: 'on',
  div0: 'on', prec15: 'on', blank0: 'on', neg2: 'on', fsvar: 'own', tag: 'array', ev: 'rec',
};

export function build(over = {}) {
  const c = { ...DEFAULTS, ...over };
  for (const k of Object.keys(over)) if (!(k in DEFAULTS)) throw new Error('unknown switch ' + k);
  const th = c.iff === 'thunk';
  const one = c.err === 'single';
  const E = (code) => (one ? "T('#N/A')" : `T('${code}')`);
  const hash = c.tag === 'hash';
  const B = (code) => (hash ? `(${code})` : `[${code}]`);
  const L = [];
  if (c.fsvar === 'own') L.push("f=require('fs')");
  L.push('T=e=>{throw e}');
  L.push(hash ? "X=v=>v>'#'&v<'$'?T(v):v" : 'X=v=>v.pop?T(v[0]):v');
  // every argument's cells, flattened: thunks are forced here
  const flat = th ? 'a.map(h=>h()).flat(2)' : 'a.flat(2)';
  L.push(`N=a=>${flat}.map(X).filter(v=>v.toFixed)`);
  L.push(c.prec15 === 'on' ? "U=v=>v.toFixed?+v.toPrecision(15)+'':(v+'').toUpperCase()" : "U=v=>(v+'').toUpperCase()");
  if (c.text === 'on') L.push('S=v=>(v=X(v)).big?v:U(v)');
  if (c.cmp === 'lwrap') L.push('l=x=>x.toLowerCase?.()??x');
  L.push('TRUE=!0', 'FALSE=!1');

  // ---- aggregates
  if (c.agg === 'each') {
    L.push('SUM=(...a)=>N(a).reduce((s,v)=>s+v,0)');
    L.push('AVERAGE=(...a)=>SUM(...a)/N(a).length');
    L.push('MIN=(...a)=>Math.min(...N(a))');
    L.push('MAX=(...a)=>Math.max(...N(a))');
    L.push(`COUNT=(...a)=>${flat}.filter(v=>v.toFixed).length`);
  } else {
    // one kernel: each aggregate is a function of the number list
    L.push(`;[SUM,AVERAGE,MIN,MAX]=[n=>n.reduce((s,v)=>s+v,0),n=>SUM(...n)/n.length,n=>Math.min(...n),n=>Math.max(...n)].map(h=>(...a)=>h(N(a)))`);
    L.push(`COUNT=(...a)=>${flat}.filter(v=>v.toFixed).length`);
  }

  // ---- lookups
  if (c.look === 'on') {
    if (!th) {
      L.push(`K=(v,t,a=1)=>t.findLastIndex(r=>a?r[0]<=v:r[0]==v)+1||${E('#N/A')}`);
      L.push(`VLOOKUP=(v,t,c,a)=>t[K(v,t,a)-1][c-1]??${E('#REF!')}`);
      L.push(one ? `INDEX=(t,r,c=1)=>(t[r-1]||T('#N/A'))[c-1]` : `INDEX=(t,r,c=1)=>(t[r-1]||T(r?'#REF!':'#VALUE!'))[c-1]`);
    } else {
      L.push(`K=(v,t,a)=>(v=v(),a=a?a():1,t().findLastIndex(r=>a?r[0]<=v:r[0]==v)+1||${E('#N/A')})`);
      L.push(`VLOOKUP=(v,t,c,a)=>t()[K(v,t,a)-1][c()-1]??${E('#REF!')}`);
      L.push(one ? `INDEX=(t,r,c)=>(t()[r()-1]||T('#N/A'))[c?c()-1:0]` : `INDEX=(t,r,c)=>(t()[(r=r())-1]||T(r?'#REF!':'#VALUE!'))[c?c()-1:0]`);
    }
    L.push('MATCH=K');
  }

  // ---- text
  if (c.text === 'on') {
    L.push(`CONCAT=(...a)=>${flat}.map(S).join\`\``);
    if (!th) L.push('LEFT=(t,n=1)=>t.slice(0,n)', 'RIGHT=(t,n=1)=>t.slice(-n)', 'LEN=t=>S(t).length');
    else L.push('LEFT=(t,n)=>t().slice(0,n?n():1)', 'RIGHT=(t,n)=>t().slice(n?-n():-1)', 'LEN=t=>S(t()).length');
  }

  // ---- dates
  if (c.date === 'on') {
    L.push(!th ? 'DATE=(y,m,d)=>y>1899?Date.UTC(y,m-1,d)/864e5+25569:0/0' : 'DATE=(y,m,d)=>(y=y())>1899?Date.UTC(y,m()-1,d())/864e5+25569:0/0');
    const s = th ? 's()' : 's';
    // a line that starts with [ must follow a line that ends a statement by itself: right after T's block body
    if (c.dates === 'json') L.splice(L.indexOf('T=e=>{throw e}') + 1, 0, `[YEAR,MONTH,DAY]=[0,1,2].map(i=>s=>+new Date(864e5*(${s}-25569)).toJSON().split(/\\D/)[i])`);
    else if (c.dates === 'getters') {
      L.push(`D=s=>new Date(864e5*(${s}-25569))`);
      L.push('YEAR=s=>D(s).getUTCFullYear()', 'MONTH=s=>D(s).getUTCMonth()+1', 'DAY=s=>D(s).getUTCDate()');
    } else {
      // integer civil-from-days (the reference's own algorithm, days since 1970 = serial - 25569)
      L.push(`D=(s,z=${s}-25569+719468,e=Math.floor(z/146097),o=z-e*146097,y=Math.floor((o-(o/1460|0)+(o/36524|0)-(o/146096|0))/365),n=o-(365*y+(y/4|0)-(y/100|0)),p=(5*n+2)/153|0,m=p+(p<10?3:-9))=>[y+e*400+(m<3),m,n-((153*p+2)/5|0)+1]`);
      L.push('YEAR=s=>D(s)[0]', 'MONTH=s=>D(s)[1]', 'DAY=s=>D(s)[2]');
    }
  }
  if (th) L.push('IF=(c,a,b)=>c()?a():b()');
  if (c.iff === 'eager') L.push('IF=(c,a,b)=>c?a:b');
  if (c.iff === 'scan') L.push('d=0', 's=[]');

  // ---- cells and ranges
  const single = c.blank0 === 'on' ? 'X(R(k)??0)' : 'X(R(k))';
  let refRule;
  if (c.rng === 'split') {
    L.push(`g=(k,[a,b]=k.split\`:\`,t=[])=>b?(Object.keys(C).map(q=>q[0]<a[0]|q[0]>b[0]|q.slice(1)-a.slice(1)<0|b.slice(1)-q.slice(1)<0||(t[q.slice(1)-1]??=[]).push(R(q))),t):${single}`);
    refRule = `.replace(/[A-Z]\\d+(:\\w+)?/g,'g("$&")')`;
  } else if (c.rng === 'parts') {
    L.push(`g=(p,x,q,y,t=[],k=p+x)=>q?(Object.keys(C).map(z=>z<p|z[0]>q|z.slice(1)<x|z.slice(1)>y||(t[z.slice(1)-1]??=[]).push(R(z))),t):${single}`);
    refRule = `.replace(/([A-Z])(\\d+)(:(.)(\\d+))?/g,'g("$1",$2,"$4",$5)')`;
  } else {
    L.push(`g=(p,x,q,y,t=[],k=p+x)=>q?(A.map(([z,u,w])=>u<p|u>q|w<x|w>y||(t[w-1]??=[]).push(R(z))),t):${single}`);
    refRule = `.replace(/([A-Z])(\\d+)(:(.)(\\d+))?/g,'g("$1",$2,"$4",$5)')`;
  }

  // ---- the formula -> JavaScript pipeline
  let tr = `c.replace(/\\$/g,'')`;
  if (c.pct === 'on') tr += `.replace(/%(")?/g,'$1/100')`;
  if (c.numq === 'on') tr += `.replace(/"( ?\\d+ ?|FALSE)"/g,'$1')`;
  if (c.boolcat === 'on' && c.text === 'on') tr += `.replace('TRUE&"','"TRUE')`;
  if (c.neg2 === 'on') tr += `.replace(/--/g,'+')`;
  tr += `.replace(/\\^/g,'**').replace(/&/g,'+').replace(/<>/g,'!=').replace(/(?<![<>!])=/g,'==')`;
  if (c.cmp === 'lwrap') tr += `.replace(/[\\w."]+(?=[=!]=)|(?<=[=!]=)[\\w."]+(?![\\w(])/g,'l($&)')`;
  tr += refRule;
  if (c.iff === 'scan') tr += `.replace(/IF\\(|[(),]/g,m=>m[1]?(s[++d]=1,'('):m=='('?(s[++d]=0,m):m==')'?(d--,m):s[d]?'?:'[s[d]++-1]:m)`;
  if (th) tr += `.replace(/(?<=[A-Z])\\(|,/g,'$&_=>')`;

  // ---- one cell
  let cls = '';
  if (c.ltq === 'on') cls += `/<"/.test(c)?!0:`;
  if (c.cnt3 === 'on') cls += `/NT\\("/.test(c)?3:`;
  const bad = (c.pow0 === 'on' ? `/\\^0/.test(c)|` : '') + 'v!=v|1/v==0';
  const code = one ? `'#N/A'` : c.div0 === 'on' ? `/\\/[0(]/.test(c)?'#DIV/0!':/"/.test(c)?'#VALUE!':'#NUM!'` : `/"/.test(c)?'#VALUE!':'#NUM!'`;
  cls += `${bad}?${B(code)}:v`;
  const name = B(one ? `'#N/A'` : `'#NAME?'`);
  const circ = one ? "T('#N/A')" : "T('#CIRC!')";
  const flow = c.ev === 'flow';
  const rescue = `catch(e){${flow ? 'if(e==M)T(M)\n' : ''}v=e.big?${hash ? 'e' : '[e]'}:F[k]?${name}:c.replace("'",'')}`;
  if (c.cyc === 'static') {
    // the static reference graph: P[k] = every formula cell k's formula names; a cell is circular when it reaches itself
    L.push(`Z=(k,j,n=[])=>(P[k]??=Object.keys(F).filter(q=>F[q]&&C[k].replace(/\\$/g,'').match(/[A-Z]\\d+(:\\w+)?/g)?.some(r=>([a,b=a]=r.split\`:\`,!(q[0]<a[0]|q[0]>b[0]|q.slice(1)-a.slice(1)<0|b.slice(1)-q.slice(1)<0))))).some(q=>q==j||!n[q]&&(n[q]=1,Z(q,j,n)))`);
  }
  const CIRC = B(one ? "'#N/A'" : "'#CIRC!'");
  if (flow) {
    // passes in file order: a formula cell that is not known yet stops whoever reads it (T(M)); J is the cell being tried
    L.push(`R=(k,c=C[k],v)=>{if(k in M)return M[k]\nif(c){if(F[k]&&k!=J)T(M)\nJ=0\ntry{v=eval(${tr})\nv=${cls}}${rescue}\nreturn M[k]=v}}`);
  } else if (c.memo === 'on' || c.memo === 'text') {
    const key = c.memo === 'text' ? 'c' : 'k';
    const pre = c.cyc === 'preset' ? `M[${key}]=${CIRC}` : c.cyc === 'none' ? '' : c.cyc === 'static' ? `M[${key}]=v;if(F[k]&&Z(k,k))return M[${key}]=${CIRC}` : `M[${key}]=v`;
    const hit = c.cyc === 'marker' || c.cyc === 'static' ? `if(${key} in M)return M[${key}]??${circ}` : `if(${key} in M)return M[${key}]`;
    L.push(`R=(k,c=C[k],v)=>{${hit}\nif(c){${pre}\ntry{v=eval(${tr})\nv=${cls}}${rescue}\nreturn M[${key}]=v}}`);
  } else {
    // no cache: G[k] marks a cell being evaluated (the cycle guard still has to exist)
    L.push(`R=(k,c=C[k],v)=>{if(G[k])${circ}\nif(c){G[k]=1\ntry{v=eval(${tr})\nv=${cls}}${rescue}\nG[k]=0\nreturn v}}`);
  }

  // ---- the run over every instance
  const fs = 'f';
  L.push(`for(i of ${fs}.readdirSync('/input')){C={}\nF={}\nM={}\nG={}\nP={}\nA=[]\no=''`);
  if (c.rng === 'list') L.push(`${fs}.readFileSync(\`/input/\${i}/workbook.txt\`,'utf8').replace(/((.)(\\d+))\\t(=?)(.*)/g,(_,k,u,w,e,c)=>{C[k]=c;F[k]=e;A.push([k,u,w])})`);
  else L.push(`${fs}.readFileSync(\`/input/\${i}/workbook.txt\`,'utf8').replace(/(.+)\\t(=?)(.*)/g,(_,k,e,c)=>{C[k]=c;F[k]=e})`);
  const show = hash ? `(v.big?v>'#'&v<'$'?v:JSON.stringify(v):U(v))` : `(v.big?JSON.stringify(v):U(v))`;
  if (flow) L.push(`for(n=1;n;)for(k in n=0,C)if(F[k]&&!(k in M))try{J=k;R(k);n=1}catch(e){}`, `for(k in C)F[k]&&(v=k in M?M[k]:${CIRC},o+=k+'\\t'+${show}+'\\n')`);
  else L.push(`for(k in C)F[k]&&(v=R(k),o+=k+'\\t'+${show}+'\\n')`);
  L.push(`${fs}.mkdirSync('/output/'+i)`);
  L.push(`${fs}.writeFileSync(\`/output/\${i}/values.txt\`,o)}`);
  let src = L.join('\n');
  // unused per-instance tables are dropped so that a switch's bytes are its own
  for (const [decl, used] of [['G={}\n', 'G['], ['P={}\n', 'P['], ['A=[]\n', 'A.'], ['M={}\n', 'M[']]) if (!src.includes(used)) src = src.replace(decl, '');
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
