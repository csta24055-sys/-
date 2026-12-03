#!/usr/bin/env node
// LAB: draw workbook sets with the official generator (kit: program/generator/subject/generate.mjs + rng.ts).
// A "set" is 10 instances (index 0..9; 0..2 are plain) drawn from seed = sha256("lab/<family>/<n>"),
// exactly as generator/draw.ts draws them from a drand seed. Output: JSONL, one instance per line:
//   {set, i, plain, fam, w: workbook.txt text, k: [[ref, keyText], ...]}
// usage: node lab/gen.mjs <family> <firstSet> <count> <out.jsonl>
import { createHash } from 'node:crypto';
import { writeFileSync, mkdirSync } from 'node:fs';
import { dirname } from 'node:path';

const KIT = new URL('./.kit/program/generator/', import.meta.url);
const { generate } = await import(new URL('subject/generate.mjs', KIT).href);
const { streamFor } = await import(new URL('rng.ts', KIT).href);

export function drawSet(family, n) {
  const seed = createHash('sha256').update(`lab/${family}/${n}`).digest('hex');
  const out = [];
  for (let i = 0; i < 10; i++) {
    const g = generate(streamFor(seed, 'instance', i), i);
    out.push({ set: `${family}/${n}`, i, plain: g.key.plain, fam: g.key.families, w: g.files['workbook.txt'], k: g.key.cells });
  }
  return out;
}

if (process.argv[1] && process.argv[1].endsWith('gen.mjs')) {
  const [family, first, count, outFile] = process.argv.slice(2);
  if (!outFile) {
    console.error('usage: node lab/gen.mjs <family> <firstSet> <count> <out.jsonl>');
    process.exit(2);
  }
  const lines = [];
  for (let n = Number(first); n < Number(first) + Number(count); n++) for (const inst of drawSet(family, n)) lines.push(JSON.stringify(inst));
  mkdirSync(dirname(outFile), { recursive: true });
  writeFileSync(outFile, lines.join('\n') + '\n');
  console.log(`${family} sets ${first}..${Number(first) + Number(count) - 1}: ${lines.length} instances -> ${outFile}`);
}
