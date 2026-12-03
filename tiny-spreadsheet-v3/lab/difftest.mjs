#!/usr/bin/env node
// LAB: differential test of an entry source against the official key, in-process.
// The entry (a main.ts-style script that reads /input/<id>/workbook.txt and writes /output/<id>/values.txt through
// require('fs')) runs inside a fresh vm context with an in-memory fs, so thousands of workbooks cost one evaluation.
// Scoring uses the kit's own checker (program/scorer/checker/check.mjs): a workbook passes when points === 1000.
// usage: node lab/difftest.mjs <entry.js|main.ts> <corpus.jsonl> [--max N] [--show N] [--json]
import { readFileSync } from 'node:fs';
import vm from 'node:vm';
import zlib from 'node:zlib';

const { points } = await import(new URL('./.kit/program/scorer/checker/check.mjs', import.meta.url).href);

export function loadCorpus(file, max = Infinity) {
  const out = [];
  for (const line of readFileSync(file, 'utf8').split('\n')) {
    if (line === '') continue;
    out.push(JSON.parse(line));
    if (out.length >= max) break;
  }
  return out;
}

/** Run entry source over instances; returns {outputs: Map(id -> text), error, ms}. */
export function runEntry(src, insts, timeoutMs = 600000) {
  const files = new Map();
  const ids = insts.map((_, n) => 'w' + String(n).padStart(6, '0'));
  insts.forEach((inst, n) => files.set(`/input/${ids[n]}/workbook.txt`, inst.w));
  const outputs = new Map();
  const fs = {
    readdirSync: (p) => {
      if (p.replace(/\/$/, '') !== '/input') throw new Error('readdir ' + p);
      return [...ids];
    },
    readFileSync: (p, enc) => {
      const t = files.get(String(p));
      if (t === undefined) throw new Error('ENOENT ' + p);
      return enc || Buffer.isBuffer(t) ? t : Buffer.from(t);
    },
    mkdirSync: () => undefined,
    writeFileSync: (p, data) => {
      const m = /^\/output\/([^/]+)\/values\.txt$/.exec(String(p));
      if (!m) throw new Error('write ' + p);
      outputs.set(m[1], String(data));
    },
  };
  // a packed entry reads its own file: a Buffer source is served as /bot/main.ts and run as latin1 text
  if (Buffer.isBuffer(src)) {
    files.set('/bot/main.ts', src);
    src = src.toString('latin1');
  }
  const sandbox = { __filename: '/bot/main.ts', require: (name) => (name === 'fs' || name === 'node:fs' ? fs : name === 'zlib' || name === 'node:zlib' ? zlib : (() => { throw new Error('require ' + name); })()), console, process: { env: {} }, Buffer };
  const t0 = process.hrtime.bigint();
  let error = null;
  try {
    vm.runInNewContext(src, sandbox, { timeout: timeoutMs });
  } catch (e) {
    error = e;
  }
  const ms = Number(process.hrtime.bigint() - t0) / 1e6;
  return { outputs, ids, error, ms };
}

/** Score: per-instance pass/fail with the official checker. */
export function score(insts, run) {
  let pass = 0;
  const fails = [];
  insts.forEach((inst, n) => {
    const out = run.outputs.get(run.ids[n]);
    let r;
    if (out === undefined) r = { points: 0, valid: false, detail: 'no output' };
    else r = points({ 'workbook.txt': inst.w }, { cells: inst.k }, { 'values.txt': out });
    if (r.points === 1000) pass++;
    else fails.push({ n, set: inst.set, i: inst.i, fam: inst.fam, detail: r.detail, out });
  });
  return { pass, total: insts.length, fails };
}

/** The cells of a failed instance that differ, with their formulas. */
export function diffCells(inst, out) {
  const got = new Map((out ?? '').split('\n').filter(Boolean).map((l) => l.split('\t')));
  const formulas = new Map(inst.w.split('\n').filter(Boolean).map((l) => l.split('\t')));
  const diffs = [];
  for (const [ref, want] of inst.k) {
    const g = got.get(ref);
    if (g === want) continue;
    const nw = Number(want);
    const ng = Number(g);
    if (want !== '' && g !== undefined && !Number.isNaN(nw) && !Number.isNaN(ng) && /^-?[\d.]/.test(want) && /^-?[\d.]/.test(g) && Math.abs(ng - nw) <= 1e-9 * Math.max(1, Math.abs(nw))) continue;
    diffs.push({ ref, formula: formulas.get(ref), want, got: g });
  }
  return diffs;
}

if (process.argv[1] && process.argv[1].endsWith('difftest.mjs')) {
  const args = process.argv.slice(2);
  const flag = (name, dflt) => {
    const at = args.indexOf(name);
    return at < 0 ? dflt : Number(args[at + 1]);
  };
  const [entryFile, corpusFile] = args;
  const insts = loadCorpus(corpusFile, flag('--max', Infinity));
  const src = readFileSync(entryFile, 'utf8');
  const run = runEntry(src, insts);
  const s = score(insts, run);
  const show = flag('--show', 5);
  if (args.includes('--json')) {
    console.log(JSON.stringify({ entry: entryFile, corpus: corpusFile, pass: s.pass, total: s.total, ms: Math.round(run.ms), error: run.error ? String(run.error) : null }));
  } else {
    console.log(`${entryFile} on ${corpusFile}: ${s.pass}/${s.total} workbooks exact, ${Math.round(run.ms)} ms` + (run.error ? `, ERROR ${run.error}` : ''));
    for (const f of s.fails.slice(0, show)) {
      console.log(`  FAIL ${f.set}#${f.i} [${f.fam}] ${f.detail}`);
      for (const d of diffCells(insts[f.n], f.out).slice(0, 4)) console.log(`     ${d.ref} =${String(d.formula).slice(1)}  want ${d.want}  got ${d.got}`);
    }
  }
  process.exit(s.pass === s.total && !run.error ? 0 : 1);
}
