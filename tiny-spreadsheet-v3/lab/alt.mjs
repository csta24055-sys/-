#!/usr/bin/env node
// LAB: packed size of a source under single textual alternatives.
// usage: node lab/alt.mjs <source> <alts.json>   alts.json: [[name, search, replacement], ...]
// Prints, for each alternative alone, the payload size and its difference from the base; never the source.
import { readFileSync } from 'node:fs';
import { brotliBest } from './pack.mjs';
const src = readFileSync(process.argv[2], 'utf8').replace(/\n+$/, '');
const alts = JSON.parse(readFileSync(process.argv[3], 'utf8'));
const size = (t) => brotliBest(Buffer.from(t)).length;
const base = size(src);
console.log(`base raw ${Buffer.byteLength(src)} payload ${base}`);
for (const [name, a, b] of alts) {
  if (src.split(a).length !== 2) {
    console.log(`${name}: search text found ${src.split(a).length - 1} times`);
    continue;
  }
  const t = src.replace(a, () => b);
  console.log(`${name}: raw ${Buffer.byteLength(t) - Buffer.byteLength(src)} payload ${size(t) - base}`);
}
// --greedy [out]: apply the best improving alternative again and again; names only are printed
const at = process.argv.indexOf('--greedy');
if (at >= 0) {
  let cur = src;
  let best = base;
  const applied = [];
  for (;;) {
    let pick = null;
    for (const [name, a, b] of alts) {
      if (applied.includes(name) || cur.split(a).length !== 2) continue;
      const n = size(cur.replace(a, () => b));
      if (n < best) {
        best = n;
        pick = [name, a, b];
      }
    }
    if (pick === null) break;
    cur = cur.replace(pick[1], () => pick[2]);
    applied.push(pick[0]);
  }
  console.log(`greedy: ${applied.join(' | ')} -> raw ${Buffer.byteLength(cur)} payload ${best}`);
  if (process.argv[at + 1]) (await import('node:fs')).writeFileSync(process.argv[at + 1], cur + '\n');
}
