#!/usr/bin/env node
// LAB: identifier search. A permutation of the single-letter identifiers of a source keeps its meaning (every name is
// renamed everywhere); Brotli's size depends on which letters are used. Random swaps are kept when the payload does
// not grow. Prints the mapping as pairs old>new, never the source.
// A single letter counts as an identifier when it is not part of a longer word, not escaped by a backslash and not
// right after '#' or right before a quote (error codes), and not an end of the class A-Z. Names listed in --keep are left alone (g: also a regular-expression flag; f: bound
// by the self-extracting stub). The result must still be run: lab/variant.mjs <out> with an empty edit list.
// usage: node lab/rename.mjs <source> [iterations] [seed] [--out file] [--keep gf]
import { readFileSync, writeFileSync } from 'node:fs';
import zlib from 'node:zlib';
import { brotliBest } from './pack.mjs';

const args = process.argv.slice(2);
const src = readFileSync(args[0], 'utf8').replace(/\n+$/, '');
const iters = Number(args[1] ?? 3000);
let seed = Number(args[2] ?? 1);
const keep = new Set((args.includes('--keep') ? args[args.indexOf('--keep') + 1] : 'gf').split(''));
const rnd = () => ((seed = (seed * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff);
const ID = /(?<![\w$\\#]|A-)[A-Za-z_](?![\w$'"]|-Z)/g;
const used = [...new Set(src.match(ID))].filter((n) => !keep.has(n));
const alphabet = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ_'.split('').filter((n) => !keep.has(n));
const C = zlib.constants;
const quick = (t) => zlib.brotliCompressSync(Buffer.from(t), { params: { [C.BROTLI_PARAM_QUALITY]: 11, [C.BROTLI_PARAM_LGWIN]: 16, [C.BROTLI_PARAM_SIZE_HINT]: 2000 } }).length;
const render = (map) => src.replace(ID, (m) => map.get(m) ?? m);
let map = new Map(used.map((n) => [n, n]));
let best = quick(src);
const start = brotliBest(Buffer.from(src)).length;
for (let n = 0; n < iters; n++) {
  const a = used[Math.floor(rnd() * used.length)];
  const to = alphabet[Math.floor(rnd() * alphabet.length)];
  if (map.get(a) === to) continue;
  const next = new Map(map);
  const holder = used.find((u) => map.get(u) === to);
  next.set(a, to);
  if (holder) next.set(holder, map.get(a));
  const size = quick(render(next));
  if (size <= best) {
    best = size;
    map = next;
  }
}
const out = render(map);
console.log(`payload ${start} -> ${brotliBest(Buffer.from(out)).length}`);
console.log('mapping: ' + used.filter((n) => map.get(n) !== n).map((n) => `${n}>${map.get(n)}`).join(' '));
if (args.includes('--out')) writeFileSync(args[args.indexOf('--out') + 1], out + '\n');
