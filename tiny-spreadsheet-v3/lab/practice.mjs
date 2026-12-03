#!/usr/bin/env node
// LAB: the kit's practice set (lab/.kit/practice) in the corpus format of lab/gen.mjs, so every tool can read it.
// usage: node lab/practice.mjs <out.jsonl>
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { dirname } from 'node:path';

const KIT = new URL('./.kit/practice/', import.meta.url);
const manifest = JSON.parse(readFileSync(new URL('reference/manifest.json', KIT), 'utf8'));
const lines = manifest.instances.map((inst, i) =>
  JSON.stringify({ set: 'practice', i, plain: inst.key.plain, fam: inst.key.families, w: readFileSync(new URL(`input/${inst.id}/workbook.txt`, KIT), 'utf8'), k: inst.key.cells }),
);
const out = process.argv[2];
mkdirSync(dirname(out), { recursive: true });
writeFileSync(out, lines.join('\n') + '\n');
console.log(`practice: ${lines.length} instances -> ${out}`);
