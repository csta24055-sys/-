#!/usr/bin/env node
// Score an output dir against an input dir with the OFFICIAL checker (kit, via KIT env): prints per-instance points and score.
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { join } from 'node:path';
const { points } = await import(join(process.env.KIT, 'program/scorer/checker/check.mjs'));
const [IN, OUT] = process.argv.slice(2); let sum = 0, n = 0, ans = 0; const per = [];
for (const id of readdirSync(IN).sort()) {
  const puzzle = readFileSync(join(IN, id, 'puzzle.txt'), 'utf8'); const [width, height] = puzzle.split('\n')[0].split(' ').map(Number);
  const f = join(OUT, id, 'solution.txt'); n++;
  if (!existsSync(f)) { per.push('-'); continue; }
  const r = points({ 'puzzle.txt': puzzle }, { width, height }, { 'solution.txt': readFileSync(f, 'utf8') });
  if (r.valid) ans++; sum += r.points; per.push(r.points);
}
console.log(JSON.stringify({ score: Math.floor(1000 * sum / n + 0.5), answered: ans, instances: n, points: per.join(' ') }));
