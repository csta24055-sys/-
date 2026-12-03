#!/usr/bin/env node
// Run an entry file over LAB sets exactly as the judge would (one `node main.ts` process per set) and score every
// output with the OFFICIAL checker (KIT env). Optional k=v pairs override fields of the entry's `const P = {...}` line.
//   KIT=<kit> node entry/dev/evalsets.mjs <main.ts> <setsDir> <from> <to> [alpha=.. gamma=.. budget=.. restart=.. seed=..] [csv=file]
// Prints one line per set and a summary; csv= also writes per-puzzle rows (set,id,W,H,ok,it,work_after,points).
import { spawnSync } from 'node:child_process';
import { mkdtempSync, readFileSync, readdirSync, writeFileSync, existsSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
const { points } = await import(join(process.env.KIT, 'program/scorer/checker/check.mjs'));
const [entry, setsDir, from, to, ...kv] = process.argv.slice(2);
const opt = Object.fromEntries(kv.map((s) => s.split('=')));
const csv = opt.csv; delete opt.csv;
const tmp = mkdtempSync(join(tmpdir(), 'nonoeval-'));
let src = readFileSync(entry, 'utf8');
if (Object.keys(opt).length) {
  const m = src.match(/const P = (\{.*?\});/); if (!m) throw new Error('entry has no `const P = {...};` line');
  const P = Object.assign(eval('(' + m[1] + ')'), Object.fromEntries(Object.entries(opt).map(([k, v]) => [k, +v])));
  src = src.replace(m[0], 'const P = ' + JSON.stringify(P) + ';');
}
const main = join(tmp, 'main.ts'); writeFileSync(main, src);
const rows = ['set,id,W,H,ok,it,work_after,points']; let perfect = 0, sets = 0, solved = 0, total = 0, worst = 0, sumMs = 0; const works = [], times = [];
for (let n = +from; n <= +to; n++) {
  const sid = String(n).padStart(4, '0'), IN = join(setsDir, sid); if (!existsSync(IN)) continue;
  const OUT = join(tmp, sid), t0 = process.hrtime.bigint();
  const r = spawnSync('node', [main], { env: { ...process.env, MAKEFUN_INPUT_DIR: IN, MAKEFUN_OUTPUT_DIR: OUT, MAKEFUN_TRACE: '1' }, encoding: 'utf8' });
  const ms = Number(process.hrtime.bigint() - t0) / 1e6; sumMs += ms; times.push(ms);
  const tr = Object.fromEntries(r.stderr.trim().split('\n').map((l) => { const p = l.split(' '); return [p[0], p]; }));
  let pts = 0, cnt = 0, lastWork = 0;
  for (const id of readdirSync(IN).sort()) {
    const puzzle = readFileSync(join(IN, id, 'puzzle.txt'), 'utf8'); const [width, height] = puzzle.split('\n')[0].split(' ').map(Number);
    const f = join(OUT, id, 'solution.txt'); cnt++; total++;
    const p = existsSync(f) ? points({ 'puzzle.txt': puzzle }, { width, height }, { 'solution.txt': readFileSync(f, 'utf8') }).points : 0;
    pts += p; if (p) solved++;
    const t = tr[id] || []; lastWork = +(t[4] || '=0').split('=')[1];
    rows.push([sid, id, width, height, t[2] || '?', (t[3] || '=').split('=')[1], lastWork, p].join(','));
  }
  sets++; if (pts === 1000 * cnt) perfect++; works.push(lastWork); worst = Math.max(worst, ms);
  console.log(`${sid} points=${pts} work=${lastWork} ms=${ms.toFixed(0)}${r.status ? ' EXIT=' + r.status : ''}`);
}
works.sort((a, b) => a - b); times.sort((a, b) => a - b); const q = (a, p) => a[Math.min(a.length - 1, Math.floor(p * a.length))];
console.log(`SUMMARY sets=${sets} perfect=${perfect} puzzles=${solved}/${total} work q50=${q(works, .5)} q90=${q(works, .9)} q99=${q(works, .99)} max=${works[works.length - 1]} ms q50=${q(times, .5).toFixed(0)} max=${worst.toFixed(0)} opts=${JSON.stringify(opt)}`);
if (csv) writeFileSync(csv, rows.join('\n') + '\n');
rmSync(tmp, { recursive: true, force: true });
