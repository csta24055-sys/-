#!/usr/bin/env node
// LAB: what each line of a source costs after packing (packed size with the line removed vs with it).
// usage: node lab/cost.mjs <source.js>     (prints line number, raw bytes, packed delta, and the first 60 characters)
import { readFileSync } from 'node:fs';
import { brotliBest } from './pack.mjs';
const lines = readFileSync(process.argv[2], 'utf8').replace(/\n+$/, '').split('\n');
const size = (ls) => brotliBest(Buffer.from(ls.join('\n'))).length;
const all = size(lines);
console.log(`payload ${all} B, ${lines.length} lines`);
lines.forEach((line, n) => {
  const d = all - size(lines.filter((_, m) => m !== n));
  console.log(String(n + 1).padStart(3), String(line.length).padStart(4), String(d).padStart(4), line.slice(0, 60));
});
