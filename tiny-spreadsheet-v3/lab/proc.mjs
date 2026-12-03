#!/usr/bin/env node
// LAB: real-process runs, the way the judge runs an entry: `node <dir>/main.ts`, working directory /, ten workbooks
// i001..i010 under /input, an empty /output, one CPU's worth of time and 60 s. Every run of ten is made twice and
// the two outputs are compared byte for byte; scoring is the kit's own checker.
// /input and /output are created and removed by this script (it needs to be able to write to /).
// usage: node lab/proc.mjs <dir with main.ts> <corpus.jsonl> [--max N] [--skip N] [--json]
// PROC_TZ=<zone> runs the entry under another time zone (the judge uses UTC; this is a robustness check only).
import { execFileSync } from 'node:child_process';
import { mkdirSync, rmSync, writeFileSync, readFileSync, existsSync, readdirSync, copyFileSync, mkdtempSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { loadCorpus } from './difftest.mjs';

const { points } = await import(new URL('./.kit/program/scorer/checker/check.mjs', import.meta.url).href);

export function runTen(entryDir, group) {
  // the entry is copied to a directory of its own, like /bot
  const bot = mkdtempSync(join(tmpdir(), 'bot-'));
  for (const d of readdirSync(entryDir, { withFileTypes: true })) if (d.isFile()) copyFileSync(join(entryDir, d.name), join(bot, d.name));
  const ids = group.map((_, n) => 'i' + String(n + 1).padStart(3, '0'));
  const once = () => {
    rmSync('/input', { recursive: true, force: true });
    rmSync('/output', { recursive: true, force: true });
    mkdirSync('/output');
    group.forEach((inst, n) => {
      mkdirSync(join('/input', ids[n]), { recursive: true });
      writeFileSync(join('/input', ids[n], 'workbook.txt'), inst.w);
    });
    const t0 = process.hrtime.bigint();
    let error = null;
    try {
      execFileSync('node', [join(bot, 'main.ts')], { cwd: '/', timeout: 60000, stdio: 'pipe', env: { PATH: process.env.PATH, TZ: process.env.PROC_TZ ?? 'UTC', NODE_OPTIONS: '--max-old-space-size=512' } });
    } catch (e) {
      error = String(e.stderr || e.message).slice(0, 300);
    }
    const ms = Number(process.hrtime.bigint() - t0) / 1e6;
    const outs = ids.map((id) => (existsSync(join('/output', id, 'values.txt')) ? readFileSync(join('/output', id, 'values.txt'), 'utf8') : null));
    return { outs, ms, error };
  };
  const a = once();
  const b = once();
  rmSync('/input', { recursive: true, force: true });
  rmSync('/output', { recursive: true, force: true });
  rmSync(bot, { recursive: true, force: true });
  let pts = 0;
  group.forEach((inst, n) => {
    if (a.outs[n] === null) return;
    pts += points({ 'workbook.txt': inst.w }, { cells: inst.k }, { 'values.txt': a.outs[n] }).points;
  });
  return { points: pts, max: 1000 * group.length, same: a.outs.every((o, n) => o === b.outs[n]), ms: Math.max(a.ms, b.ms), error: a.error ?? b.error };
}

if (process.argv[1] && process.argv[1].endsWith('proc.mjs')) {
  const args = process.argv.slice(2);
  const flag = (name, dflt) => (args.indexOf(name) < 0 ? dflt : Number(args[args.indexOf(name) + 1]));
  const all = loadCorpus(args[1], flag('--skip', 0) + flag('--max', 100)).slice(flag('--skip', 0));
  const dir = resolve(args[0]);
  const tot = { runs: 0, points: 0, max: 0, perfect_runs: 0, identical_twice: 0, slowest_ms: 0, errors: 0 };
  for (let i = 0; i + 10 <= all.length; i += 10) {
    const r = runTen(dir, all.slice(i, i + 10));
    tot.runs++;
    tot.points += r.points;
    tot.max += r.max;
    if (r.points === r.max) tot.perfect_runs++;
    if (r.same) tot.identical_twice++;
    if (r.error) tot.errors++;
    tot.slowest_ms = Math.max(tot.slowest_ms, Math.round(r.ms));
  }
  console.log(JSON.stringify({ entry: args[0], corpus: args[1], ...tot }));
}
