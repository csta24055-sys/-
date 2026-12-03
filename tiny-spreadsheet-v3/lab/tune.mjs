#!/usr/bin/env node
// LAB: order search. The one-line definitions between the first "X=" line and the "g=" line are independent of each
// other (a function is looked up when it is called), so their order is free; Brotli's size depends on it.
// Random swaps are kept when the payload does not grow. Prints the order as the names defined, never the lines.
// With --alts <alts.json> (the format of lab/alt.mjs) each step may instead switch one textual alternative on or off.
// usage: node lab/tune.mjs <source> [iterations] [seed] [--out file] [--alts alts.json]
import { readFileSync, writeFileSync } from 'node:fs';
import zlib from 'node:zlib';
import { brotliBest } from './pack.mjs';
const args = process.argv.slice(2);
const lines = readFileSync(args[0], 'utf8').replace(/\n+$/, '').split('\n');
const iters = Number(args[1] ?? 2000);
let seed = Number(args[2] ?? 1);
const rnd = () => ((seed = (seed * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff);
const from = lines.findIndex((l) => l.startsWith("N=") || l.startsWith("X="));
const to = lines.findIndex((l) => l.startsWith('g='));
if (from < 0 || to < from) throw new Error('block not found');
const C = zlib.constants;
const quick = (ls) => zlib.brotliCompressSync(Buffer.from(ls.join('\n')), { params: { [C.BROTLI_PARAM_QUALITY]: 11, [C.BROTLI_PARAM_LGWIN]: 16, [C.BROTLI_PARAM_SIZE_HINT]: 2000 } }).length;
const nameOf = (l) => l.split('=')[0];
const valid = (ls) => ls.findIndex((l) => l.startsWith('MATCH=K')) < 0 || ls.findIndex((l) => l.startsWith('MATCH=K')) > ls.findIndex((l) => l.startsWith('K='));
const altAt = args.indexOf('--alts');
const alts = altAt >= 0 ? JSON.parse(readFileSync(args[altAt + 1], 'utf8')).filter(([, a]) => lines.join('\n').split(a).length === 2) : [];
let on = new Set();
const render = (ls, set) => {
  let t = ls.join('\n');
  for (const [name, a, b] of alts) if (set.has(name) && t.split(a).length === 2) t = t.replace(a, () => b);
  return t.split('\n');
};
const quickOf = (ls, set) => quick(render(ls, set));
let cur = lines.slice();
let best = quickOf(cur, on);
for (let n = 0; n < iters; n++) {
  const a = from + Math.floor(rnd() * (to - from));
  const b = from + Math.floor(rnd() * (to - from));
  if (a === b) continue;
  const next = cur.slice();
  const set = new Set(on);
  if (alts.length > 0 && rnd() < 0.3) {
    const name = alts[Math.floor(rnd() * alts.length)][0];
    if (set.has(name)) set.delete(name);
    else set.add(name);
  } else if (rnd() < 0.5) [next[a], next[b]] = [next[b], next[a]];
  else next.splice(b, 0, next.splice(a, 1)[0]);
  if (!valid(next)) continue;
  const s = quickOf(next, set);
  if (s <= best) {
    best = s;
    cur = next;
    on = set;
  }
}
cur = render(cur, on);
console.log(`payload ${brotliBest(Buffer.from(lines.join('\n'))).length} -> ${brotliBest(Buffer.from(cur.join('\n'))).length}`);
console.log('alternatives on: ' + [...on].join(' | '));
console.log('order: ' + cur.slice(from, to).map(nameOf).join(' '));
const at = args.indexOf('--out');
if (at >= 0) writeFileSync(args[at + 1], cur.join('\n') + '\n');
