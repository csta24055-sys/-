#!/usr/bin/env node
// LAB: joint search over the three size-only degrees of freedom of a source:
//   order of the independent one-line definitions (between the first "N="/"X=" line and the "g=" line),
//   textual alternatives (alts.json in the format of lab/alt.mjs: [[name, search, replacement], ...]),
//   a permutation of the single-letter identifiers (as lab/rename.mjs).
// A move is kept when the Brotli payload does not grow, or with a small probability when it grows by one byte.
// Prints sizes, the alternatives switched on, the order as names and the identifier mapping; never the source.
// The result must still be run (lab/variant.mjs <out> with an empty edit list).
// usage: node lab/anneal.mjs <source> <alts.json> [iterations] [seed] [--out file] [--keep gf] [--fs]
import { readFileSync, writeFileSync } from 'node:fs';
import zlib from 'node:zlib';
import { brotliBest } from './pack.mjs';

const args = process.argv.slice(2);
const opt = (name, d) => (args.includes(name) ? args[args.indexOf(name) + 1] : d);
const lines = readFileSync(args[0], 'utf8').replace(/\n+$/, '').split('\n');
const alts = JSON.parse(readFileSync(args[1], 'utf8')).filter(([, a]) => lines.join('\n').split(a).length === 2);
const iters = Number(args[2] ?? 5000);
let seed = Number(args[3] ?? 1);
const dropFs = args.includes('--fs');
const keep = new Set(opt('--keep', 'gf').split(''));
const rnd = () => ((seed = (seed * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff);
const from = lines.findIndex((l) => l.startsWith('N=') || l.startsWith('X='));
const to = lines.findIndex((l) => l.startsWith('g='));
if (from < 0 || to < from) throw new Error('block not found');
const ID = /(?<![\w$\\#]|A-)[A-Za-z_](?![\w$'"]|-Z)/g;
const alphabet = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ_'.split('').filter((n) => !keep.has(n));
const C = zlib.constants;
const quick = (t) => zlib.brotliCompressSync(Buffer.from(t), { params: { [C.BROTLI_PARAM_QUALITY]: 11, [C.BROTLI_PARAM_LGWIN]: 16, [C.BROTLI_PARAM_SIZE_HINT]: 2000 } }).length;
const nameOf = (l) => l.split('=')[0];
const valid = (ls) => ls.findIndex((l) => l.startsWith('MATCH=K')) < 0 || ls.findIndex((l) => l.startsWith('MATCH=K')) > ls.findIndex((l) => l.startsWith('K='));
const render = (st) => {
  let t = st.order.join('\n');
  for (const [name, a, b] of alts) if (st.on.has(name) && t.split(a).length === 2) t = t.replace(a, () => b);
  t = t.replace(ID, (m) => st.map.get(m) ?? m);
  return dropFs ? t.slice(t.indexOf('\n') + 1) : t;
};
let cur = { order: lines.slice(), on: new Set(), map: new Map() };
let curSize = quick(render(cur));
let best = cur;
let bestSize = curSize;
for (let n = 0; n < iters; n++) {
  const next = { order: cur.order.slice(), on: new Set(cur.on), map: new Map(cur.map) };
  const roll = rnd();
  if (roll < 0.15 && alts.length > 0) {
    const name = alts[Math.floor(rnd() * alts.length)][0];
    if (next.on.has(name)) next.on.delete(name);
    else next.on.add(name);
  } else if (roll < 0.55) {
    const a = from + Math.floor(rnd() * (to - from));
    const b = from + Math.floor(rnd() * (to - from));
    if (a === b) continue;
    if (rnd() < 0.5) [next.order[a], next.order[b]] = [next.order[b], next.order[a]];
    else next.order.splice(b, 0, next.order.splice(a, 1)[0]);
    if (!valid(next.order)) continue;
  } else {
    // identifiers present in the text as it is now (alternatives may add or remove some)
    const used = [...new Set(render({ ...next, map: new Map() }).match(ID))].filter((x) => !keep.has(x));
    const a = used[Math.floor(rnd() * used.length)];
    const target = alphabet[Math.floor(rnd() * alphabet.length)];
    const now = next.map.get(a) ?? a;
    if (now === target) continue;
    const holder = used.find((u) => (next.map.get(u) ?? u) === target);
    next.map.set(a, target);
    if (holder) next.map.set(holder, now);
  }
  const text = render(next);
  // a mapping must stay a permutation of the identifiers in use
  const names = [...new Set(render({ ...next, map: new Map() }).match(ID))].filter((x) => !keep.has(x));
  if (new Set(names.map((x) => next.map.get(x) ?? x)).size !== names.length) continue;
  const size = quick(text);
  if (size <= curSize || (size === curSize + 1 && rnd() < 0.02)) {
    cur = next;
    curSize = size;
    if (size < bestSize || (size === bestSize && true)) {
      best = next;
      bestSize = size;
    }
  }
}
const out = render({ ...best });
const full = (dropFs ? lines[0] + '\n' : '') + out;
console.log(`payload ${brotliBest(Buffer.from(dropFs ? lines.slice(1).join('\n') : lines.join('\n'))).length} -> ${brotliBest(Buffer.from(out)).length}`);
console.log('alternatives on: ' + [...best.on].join(' | '));
console.log('order: ' + best.order.slice(from, to).map(nameOf).join(' '));
console.log('mapping: ' + [...best.map].filter(([a, b]) => a !== b).map(([a, b]) => `${a}>${b}`).join(' '));
if (opt('--out', null)) writeFileSync(opt('--out'), full + '\n');
