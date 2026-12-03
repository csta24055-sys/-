#!/usr/bin/env node
// LAB: the world runner. A world is one level per axis (plan/WORLD_AXES.json). Each axis level is realised as
//   R  a real switch of the builder (lab/build.mjs), i.e. different program text;
//   C  a condition on the problem: a filter on which cells/workbooks count, or another workbook family;
//   S  a condition that already holds on the corpus (it is checked, the program is unchanged);
//   D  a diagnostic number that is not an achievable entry (flagged);
//   NI no implementation: the world is recorded PARTIAL_NOT_IMPLEMENTED and is never counted as measured.
//
//   node lab/worlds.mjs plan                 W0: classify every world, list the unique measurement jobs
//   node lab/worlds.mjs work <shard> <of>    run this shard's jobs (results cached in lab/.cache/worldruns)
//   node lab/worlds.mjs assemble             write WORLD_RESULTS.csv / WORLD_TREE.jsonl from the caches
// Worlds come from plan/WORLDS_1024.jsonl plus any lab/children/*.jsonl (child worlds of later stages).
import { readFileSync, writeFileSync, existsSync, mkdirSync, appendFileSync, readdirSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { build, Unsupported } from './build.mjs';
import { pack, brotliBest } from './pack.mjs';
import { crush } from './crush.mjs';
import { loadCorpus, runEntry, diffCells } from './difftest.mjs';

const at = (rel) => new URL(rel, import.meta.url);
const CACHE = at('./.cache/worldruns/');
const AXES_FILE = JSON.parse(readFileSync(at('../plan/WORLD_AXES.json'), 'utf8'));
export const AXIS_IDS = AXES_FILE.axes.map((a) => a.id);
const NI = (why) => ({ ni: why });

// axis id -> the four levels
export const LEVELS = {
  value_space: [
    { kind: 'R', sw: {}, how: 'numbers, text, booleans, errors as JavaScript values (baseline)' },
    { kind: 'RC', sw: { text: 'off' }, cond: 'numeric', how: 'text functions and text coercion removed; only cells with no text anywhere in their dependency closure count' },
    { kind: 'R', sw: { tag: 'hash' }, how: "an error is a string scalar recognised by its '#', not a boxed value" },
    { kind: 'R', sw: { konst: 'typed' }, how: 'the type of a constant is decided by a classifier beside the value instead of by evaluating it' },
  ],
  dependency: [
    { kind: 'R', sw: { cyc: 'owner' }, how: 'arbitrary graph: a read that closes a cycle unwinds to the cell that was read; every cell on the way is circular' },
    { kind: 'RC', sw: { cyc: 'none' }, cond: 'acyclic', how: 'no cycle handling at all; only workbooks whose key holds no #CIRC! count' },
    { kind: 'R', sw: { cyc: 'static' }, how: 'membership of a cycle of the static reference graph, computed before evaluation (the SPEC rule)' },
    { kind: 'R', sw: { cyc: 'marker' }, how: 'only what evaluation actually reads: reading a cell in progress is #CIRC! at the reader' },
  ],
  syntax: [
    { kind: 'R', sw: { syn: 'regex', pre: 'off' }, how: 'the cell keeps its formula; regular expressions rewrite it each time the cell is evaluated' },
    { kind: 'R', sw: { syn: 'ast' }, how: 'tokenizer and precedence parser build a tree; the tree is emitted as JavaScript' },
    { kind: 'R', sw: { syn: 'rpn' }, how: 'the parser writes a postfix instruction list; a string stack folds it into JavaScript' },
    { kind: 'R', sw: { syn: 'regex', pre: 'on' }, how: 'every formula is rewritten to its JavaScript expression when the workbook is read; the cell keeps that' },
  ],
  evaluation: [
    { kind: 'R', sw: { ev: 'rec' }, how: 'recursion on demand' },
    { kind: 'R', sw: { lazy: 'on' }, how: 'every function argument is a thunk' },
    { kind: 'R', sw: { ev: 'tramp' }, how: 'explicit stack: a cell that needs an unknown cell throws its name and is retried after it' },
    { kind: 'R', sw: { ev: 'flow' }, how: 'passes in file order until nothing changes' },
  ],
  reference: [
    { kind: 'R', sw: { rng: 'split' }, how: 'a single cell and a range take different paths' },
    { kind: 'R', sw: { rng: 'unit' }, how: 'every reference is a table; a single cell is its 1x1 case, unwrapped by valueOf' },
    { kind: 'R', sw: { rng: 'lin' }, how: 'cells are integers row*32+col; a range is a double loop over integers' },
    { kind: 'R', sw: { rng: 'grid' }, how: 'a sparse matrix of rows; a range is two slices' },
  ],
  errors: [
    { kind: 'R', sw: { err: 'full' }, how: 'seven codes kept apart' },
    { kind: 'RC', sw: { err: 'single' }, cond: 'onecode', how: 'one error state; any error code matches any error code when scoring' },
    { kind: 'R', sw: { ech: 'on' }, how: 'errors live in a table of their own; the value slot of an error cell holds NaN' },
    { kind: 'R', sw: { err: 'ord' }, how: 'codes are small ordered integers with a name table at output' },
  ],
  functions: [
    { kind: 'R', sw: { agg: 'each' }, how: 'every function written out' },
    { kind: 'R', sw: { agg: 'kernel' }, how: 'SUM/AVERAGE/MIN/MAX made by one fold kernel over the number list' },
    { kind: 'R', sw: { agg: 'msel' }, how: 'MIN/MAX and LEFT/RIGHT made by map/select kernels' },
    { kind: 'R', sw: { agg: 'alg' }, how: 'a spec string "NAME=expression over n" expanded at start-up' },
  ],
  branch: [
    { kind: 'R', sw: { iff: 'scan' }, how: 'IF becomes a JavaScript conditional expression' },
    { kind: 'RC', sw: { iff: 'none' }, cond: 'noif', how: 'IF does not exist; only cells with no IF in their dependency closure count' },
    { kind: 'R', sw: { iff: 'sel' }, how: 'IF(c,_=>a,_=>b): the chosen thunk is called' },
    { kind: 'R', sw: { iff: 'both' }, how: 'all arms are evaluated (their references are unconditional dependencies); the value is chosen afterwards' },
  ],
  arithmetic: [
    { kind: 'R', sw: { prec15: 'on' }, how: 'doubles, 15 significant digits wherever a number is shown' },
    { kind: 'RC', sw: { prec15: 'off' }, cond: 'integer', how: 'no digit rule; only cells whose dependency closure holds no fractional number count' },
    NI('exact rationals: the operators are JavaScript operators inside an evaluated expression; a rational type needs every operator emitted as a call, which no syntax of the builder does'),
    { kind: 'R', sw: { prec15: 'edge' }, how: 'raw doubles everywhere; the 15-digit correction only at the boundary where a number becomes text' },
  ],
  comparison: [
    { kind: 'R', sw: { cmp: 'lwrap', ltq: 'on' }, how: 'case-fold beside = and <>, native comparison, plus the number<text template' },
    { kind: 'R', sw: { cmp: 'key' }, how: 'every compared atom becomes one totally ordered string key' },
    { kind: 'R', sw: { cmp: 'rank' }, how: 'two steps: type rank, then value order' },
    { kind: 'R', sw: { cmp: 'lwrap', ltq: 'off' }, how: 'normalise (case-fold), then compare natively; no cross-type rule' },
  ],
  dates: [
    { kind: 'R', sw: { dates: 'json' }, how: 'serial -> Date -> ISO text split' },
    { kind: 'RC', sw: { dchk: 'off' }, cond: 'idealdate', how: 'the day line has no 1900 rule; cells that depend on a DATE before 1900 do not count' },
    { kind: 'R', sw: { dates: 'getters' }, how: 'year, month, day read by three getters' },
    { kind: 'R', sw: { dates: 'civil' }, how: 'integer civil-from-days arithmetic, no Date object for YEAR/MONTH/DAY' },
  ],
  text: [
    { kind: 'R', sw: {}, how: 'JavaScript strings (baseline)' },
    { kind: 'S', sw: {}, cond: 'ascii', how: 'ASCII-only text: checked on the corpus (cells with non-ASCII text in their closure do not count); the program is unchanged' },
    NI('dictionary codes: LEFT/RIGHT/LEN/CONCAT/& work on characters, so interned codes would be decoded at every use; not written'),
    NI('lazy string/length pairs (ropes): not written'),
  ],
  storage: [
    { kind: 'R', sw: { memo: 'on' }, how: 'one cache entry per cell' },
    { kind: 'R', sw: { memo: 'all' }, how: 'range tables are cached as well as cells' },
    { kind: 'R', sw: { memo: 'off' }, how: 'no cache: every read recomputes' },
    { kind: 'R', sw: { memo: 'text' }, how: 'cache keyed by formula text: equal formulas share one evaluation' },
  ],
  compression: [
    { kind: 'R', pack: 'raw', how: 'the program text as it is' },
    { kind: 'R', pack: 'crush', how: 'dictionary packer (lab/crush.mjs), plain JavaScript output' },
    { kind: 'R', pack: 'brotli', how: 'self-extracting Brotli stream in a comment (lab/pack.mjs)' },
    { kind: 'D', pack: 'payload', how: 'DIAGNOSTIC: the bare Brotli stream without any decoder; a lower-bound candidate, not an entry' },
  ],
  workbook: [
    { kind: 'C', corpus: 'dev', how: 'official generator, seed family dev, sets 0-29 (300 workbooks)' },
    { kind: 'C', corpus: 'dev', cond: 'single', how: 'official generator; only cells whose closure uses at most one feature family count' },
    { kind: 'C', corpus: 'dense', how: 'synthetic dense dependencies (lab/stress.mjs dense, seeds 0-99); key from the kit evaluator' },
    { kind: 'C', corpus: 'cross', how: 'synthetic cross-feature stress (lab/stress.mjs cross, seeds 0-99); key from the kit evaluator' },
  ],
};

export const CORPORA = {
  dev: { file: './.cache/dev-0-100.jsonl', max: 300, seed_set: 'dev/0-29' },
  dense: { file: './.cache/dense-0-300.jsonl', max: 100, seed_set: 'dense/0-99' },
  cross: { file: './.cache/cross-0-300.jsonl', max: 100, seed_set: 'cross/0-99' },
  dev2: { file: './.cache/dev-100-1000.jsonl', max: 1000, seed_set: 'dev/100-199' },
  val: { file: './.cache/val-0-1000.jsonl', max: 1000, seed_set: 'val/0-99' },
  dense2: { file: './.cache/dense-0-300.jsonl', skip: 100, max: 100, seed_set: 'dense/100-199' },
  cross2: { file: './.cache/cross-0-300.jsonl', skip: 100, max: 100, seed_set: 'cross/100-199' },
};

/** A world spec: levels (15 indices), extra switch overrides, optional corpus/pack overrides. */
export function realise(spec) {
  const sw = {};
  const conds = [];
  const ni = [];
  let corpus = 'dev';
  let packer = 'raw';
  const diag = [];
  AXIS_IDS.forEach((id, n) => {
    const lv = LEVELS[id][spec.levels[n]];
    if (lv.ni) {
      ni.push(`${id}=${spec.levels[n]}: ${lv.ni}`);
      return;
    }
    Object.assign(sw, lv.sw ?? {});
    if (lv.cond) conds.push(lv.cond);
    if (lv.corpus) corpus = lv.corpus;
    if (lv.pack) packer = lv.pack;
    if (lv.kind === 'D') diag.push(id);
  });
  Object.assign(sw, spec.extra ?? {});
  if (spec.corpus) corpus = spec.corpus;
  if (spec.pack) packer = spec.pack;
  for (const cnd of spec.conds ?? []) if (!conds.includes(cnd)) conds.push(cnd);
  let src = null;
  let incompatible = null;
  try {
    // a world may be realised by a hand-written file instead of the builder (spec.file, relative to the directory)
    if (spec.file) {
      for (const k of Object.keys(sw)) delete sw[k];
      sw.file = spec.file;
      src = readFileSync(at('../' + spec.file), 'utf8').replace(/\n+$/, '');
    } else src = build(sw);
  } catch (e) {
    if (!(e instanceof Unsupported)) throw e;
    incompatible = e.message;
  }
  return { sw, conds, ni, corpus, packer, diag, src, incompatible };
}

export const sha = (t) => createHash('sha1').update(t).digest('hex').slice(0, 16);

// ---------------------------------------------------------------- features of a corpus (for the conditions)
const BIT = { T: 1, I: 2, L: 4, D: 8, A: 16, C: 32, X: 64, Fr: 128, N: 256 };
const featureCache = new Map();
function features(name) {
  if (featureCache.has(name)) return featureCache.get(name);
  const insts = loadCorpus(at(CORPORA[name].file), (CORPORA[name].skip ?? 0) + CORPORA[name].max).slice(CORPORA[name].skip ?? 0);
  const out = insts.map((inst) => {
    const content = new Map(inst.w.split('\n').filter(Boolean).map((l) => [l.slice(0, l.indexOf('\t')), l.slice(l.indexOf('\t') + 1)]));
    const want = new Map(inst.k);
    const own = new Map();
    const deps = new Map();
    for (const [ref, text] of content) {
      let f = 0;
      if (/[^\x00-\x7f]/.test(text)) f |= BIT.N;
      if (text.startsWith('=')) {
        const bare = text.replace(/"[^"]*"/g, '""').replace(/\$/g, '');
        const w = want.get(ref) ?? '';
        if (/"|&|CONCAT|LEFT|RIGHT|LEN/.test(text) || w.startsWith('"')) f |= BIT.T;
        if (/IF\(/.test(bare)) f |= BIT.I;
        if (/VLOOKUP|INDEX|MATCH/.test(bare)) f |= BIT.L;
        if (/DATE|YEAR|MONTH|DAY/.test(bare)) f |= BIT.D;
        if (/SUM|AVERAGE|MIN|MAX|COUNT/.test(bare)) f |= BIT.A;
        if (/[<>=]/.test(bare.slice(1))) f |= BIT.C;
        if (/DATE\(1[0-8]\d\d\b/.test(bare)) f |= BIT.X;
        if (/^-?[\d.]/.test(w) && Number(w) % 1 !== 0) f |= BIT.Fr;
        const list = [];
        for (const m of bare.matchAll(/([A-Z])(\d+)(?::([A-Z])(\d+))?/g)) {
          if (!m[3]) list.push(m[1] + m[2]);
          else for (const q of content.keys()) if (q[0] >= m[1] && q[0] <= m[3] && Number(q.slice(1)) >= Number(m[2]) && Number(q.slice(1)) <= Number(m[4])) list.push(q);
        }
        deps.set(ref, list);
      } else if (!/^\s*-?(\d+\.?\d*|\.\d+)(e[+-]?\d+)?\s*$/i.test(text) && text !== 'TRUE' && text !== 'FALSE') f |= BIT.T;
      else if (/^[\s\d.e+-]+$/i.test(text) && Number(text) % 1 !== 0) f |= BIT.Fr;
      own.set(ref, f);
    }
    const closed = new Map();
    const close = (ref, seen) => {
      if (closed.has(ref)) return closed.get(ref);
      if (seen.has(ref)) return own.get(ref) ?? 0;
      seen.add(ref);
      let f = own.get(ref) ?? 0;
      for (const d of deps.get(ref) ?? []) f |= close(d, seen);
      return f;
    };
    for (const ref of want.keys()) closed.set(ref, close(ref, new Set()));
    return { closed, cyclic: inst.k.some(([, v]) => v === '#CIRC!') };
  });
  const res = { insts, feats: out };
  featureCache.set(name, res);
  return res;
}
const pop = (x) => {
  let n = 0;
  for (; x; x &= x - 1) n++;
  return n;
};
const COND = {
  numeric: (f) => !(f & BIT.T),
  noif: (f) => !(f & BIT.I),
  integer: (f) => !(f & BIT.Fr),
  idealdate: (f) => !(f & BIT.X),
  ascii: (f) => !(f & BIT.N),
  single: (f) => pop(f & (BIT.T | BIT.I | BIT.L | BIT.D | BIT.A | BIT.C)) <= 1,
};

// ---------------------------------------------------------------- measurement of one (source, corpus)
export function loadRuns() {
  const runs = new Map();
  if (!existsSync(CACHE)) return runs;
  for (const name of readdirSync(CACHE)) {
    if (!name.endsWith('.jsonl')) continue;
    for (const line of readFileSync(new URL(name, CACHE), 'utf8').split('\n')) {
      if (!line) continue;
      const r = JSON.parse(line);
      runs.set(r.job, r);
    }
  }
  return runs;
}

/** Run a program over a corpus in groups of ten workbooks (one judge run is ten); a failed group is rerun one by one. */
export function runJob(src, corpusName) {
  const { insts } = features(corpusName);
  const per = [];
  let ms = 0;
  let timeouts = 0;
  let crashes = 0;
  const one = (group, limit) => {
    const run = runEntry(src, group, limit);
    ms += run.ms;
    return run;
  };
  for (let i = 0; i < insts.length; i += 10) {
    const group = insts.slice(i, i + 10);
    let run = one(group, 4000);
    if (!run.error) {
      group.forEach((inst, n) => per.push(diffCells(inst, run.outputs.get(run.ids[n])).map((d) => [d.ref, d.want, d.got ?? null])));
      continue;
    }
    for (const inst of group) {
      run = one([inst], 400);
      if (run.error) {
        if (/timed out/.test(String(run.error))) timeouts++;
        else crashes++;
      }
      const out = run.outputs.get(run.ids[0]);
      per.push(out === undefined ? null : diffCells(inst, out).map((d) => [d.ref, d.want, d.got ?? null]));
    }
  }
  return { per, ms: Math.round(ms), timeouts, crashes };
}

export function sizes(src, packer) {
  const raw = Buffer.byteLength(src);
  if (packer === 'raw') return { bytes: raw + 7, packedOk: true };
  const { insts } = features('dev');
  const sample = insts.slice(0, 20);
  if (packer === 'payload') return { bytes: brotliBest(Buffer.from(src)).length + 7, packedOk: null };
  const out = packer === 'crush' ? crush(src) : pack(src, { fs: packer.startsWith('brotli-fs'), tail: packer.endsWith('-tail') });
  const run = runEntry(out, sample, 20000);
  const plain = runEntry(src, sample, 20000);
  const same = sample.every((_, n) => run.outputs.get(run.ids[n]) === plain.outputs.get(plain.ids[n]));
  return { bytes: Buffer.byteLength(out) + 7, packedOk: same && !run.error === !plain.error };
}

export function allWorlds() {
  const worlds = readFileSync(at('../plan/WORLDS_1024.jsonl'), 'utf8').split('\n').filter(Boolean).map((l) => JSON.parse(l)).map((w) => ({ world_id: w.world_id, parent_id: null, depth: 0, stage: 'W1', levels: w.level_indices }));
  const dir = at('./children/');
  if (existsSync(dir)) {
    for (const name of readdirSync(dir).sort()) {
      if (!name.endsWith('.jsonl')) continue;
      for (const line of readFileSync(new URL(name, dir), 'utf8').split('\n')) if (line) worlds.push(JSON.parse(line));
    }
  }
  return worlds;
}

function jobsOf(worlds) {
  const jobs = new Map();
  const info = [];
  for (const w of worlds) {
    const r = realise(w);
    let runKey = null;
    let sizeKey = null;
    if (r.src !== null) {
      const h = sha(r.src);
      runKey = `run:${h}:${r.corpus}`;
      sizeKey = `size:${h}:${r.packer}`;
      if (!jobs.has(runKey)) jobs.set(runKey, { job: runKey, kind: 'run', src: r.src, corpus: r.corpus });
      if (!jobs.has(sizeKey)) jobs.set(sizeKey, { job: sizeKey, kind: 'size', src: r.src, packer: r.packer });
    }
    info.push({ w, r, runKey, sizeKey });
  }
  return { jobs, info };
}

const short = (v) => (v === null || v === undefined ? '-' : v.startsWith('#') ? v : v.startsWith('"') ? 's' : v === 'TRUE' || v === 'FALSE' ? 'b' : 'n');

export function scoreWorld(r, run) {
  const { feats } = features(r.corpus);
  const filters = r.conds.filter((c) => COND[c]).map((c) => COND[c]);
  const onecode = r.conds.includes('onecode');
  const acyclic = r.conds.includes('acyclic');
  let wb = 0;
  let wbOk = 0;
  let cells = 0;
  let cellsOk = 0;
  const kinds = new Map();
  feats.forEach((ft, n) => {
    if (acyclic && ft.cyclic) return;
    const q = [...ft.closed].filter(([, f]) => filters.every((fn) => fn(f))).map(([ref]) => ref);
    if (q.length === 0) return;
    wb++;
    cells += q.length;
    const diffs = run.per[n];
    if (diffs === null) {
      kinds.set('no-output', (kinds.get('no-output') ?? 0) + 1);
      return;
    }
    const qs = new Set(q);
    let bad = 0;
    for (const [ref, want, got] of diffs) {
      if (!qs.has(ref)) continue;
      if (onecode && want.startsWith('#') && got !== null && got.startsWith('#')) continue;
      bad++;
      const kind = short(want) + '>' + short(got);
      kinds.set(kind, (kinds.get(kind) ?? 0) + 1);
    }
    cellsOk += q.length - bad;
    if (bad === 0) wbOk++;
  });
  const top = [...kinds].sort((a, b) => b[1] - a[1]).slice(0, 4).map(([k, c]) => `${k}:${c}`).join(' ');
  return { wb, wbOk, cells, cellsOk, top };
}

/** Measure one spec now (cache first; new results are appended to the cache). Returns null fields when not buildable. */
let directRuns = null;
export function measureSpec(spec) {
  if (directRuns === null) directRuns = loadRuns();
  const r = realise(spec);
  if (r.src === null) return { r, validity: 'INCOMPATIBLE' };
  mkdirSync(CACHE, { recursive: true });
  const get = (job, make) => {
    if (!directRuns.has(job)) {
      const rec = { job, ...make() };
      appendFileSync(new URL(`direct-${process.pid}.jsonl`, CACHE), JSON.stringify(rec) + '\n');
      directRuns.set(job, rec);
    }
    return directRuns.get(job);
  };
  const h = sha(r.src);
  const run = get(`run:${h}:${r.corpus}`, () => runJob(r.src, r.corpus));
  const size = get(`size:${h}:${r.packer}`, () => sizes(r.src, r.packer));
  const s = scoreWorld(r, run);
  return { r, validity: r.ni.length ? 'PARTIAL_NOT_IMPLEMENTED' : 'FULL', ...s, exact: s.wb > 0 && s.wbOk === s.wb, bytes: size.bytes, raw: Buffer.byteLength(r.src) + 7, ms: run.ms, packedOk: size.packedOk };
}

const csv = (v) => {
  const t = String(v ?? '');
  return /[",\n]/.test(t) ? '"' + t.replace(/"/g, '""') + '"' : t;
};

if (process.argv[1] && process.argv[1].endsWith('worlds.mjs')) {
  const [cmd, a1, a2] = process.argv.slice(2);
  const worlds = allWorlds();
  const { jobs, info } = jobsOf(worlds);
  if (cmd === 'plan') {
    const count = {};
    for (const { r } of info) {
      const st = r.incompatible ? 'INCOMPATIBLE' : r.ni.length ? 'PARTIAL_NOT_IMPLEMENTED' : 'FULL';
      count[st] = (count[st] ?? 0) + 1;
    }
    console.log(JSON.stringify({ worlds: worlds.length, status: count, unique_jobs: jobs.size, run_jobs: [...jobs.values()].filter((j) => j.kind === 'run').length }));
  } else if (cmd === 'work') {
    mkdirSync(CACHE, { recursive: true });
    const done = loadRuns();
    const mine = [...jobs.values()].filter((j, n) => n % Number(a2) === Number(a1) && !done.has(j.job));
    const file = new URL(`shard-${a1}.jsonl`, CACHE);
    let n = 0;
    // a4 (optional): stop after that many jobs and print "more", so a shell loop can restart the process
    // (the in-process runner keeps memory of every program it ran; a fresh process is the simple cure)
    const cap = Number(process.argv[5] ?? Infinity);
    for (const j of mine) {
      if (n >= cap) break;
      const res = j.kind === 'run' ? runJob(j.src, j.corpus) : sizes(j.src, j.packer);
      appendFileSync(file, JSON.stringify({ job: j.job, ...res }) + '\n');
      if (++n % 50 === 0) console.log(`shard ${a1}: ${n}/${mine.length}`);
    }
    console.log(n < mine.length ? `shard ${a1}: more (${mine.length - n} left)` : `shard ${a1}: done ${n}`);
  } else if (cmd === 'assemble') {
    const runs = loadRuns();
    const head = ['world_id', 'parent_id', 'depth', 'stage', 'levels', 'changed_axes', 'switches', 'conditions', 'seed_set', 'packer', 'validity', 'implementation_hash', 'workbooks', 'workbooks_exact', 'cells', 'cells_exact', 'score', 'bytes_raw', 'bytes', 'wall_ms_per_10', 'timeouts', 'crashes', 'packed_runs_same', 'failures', 'transfer_status', 'reason'];
    const rows = [head.join(',')];
    const tree = [];
    const tally = { generated: worlds.length, incompatible: 0, partial_not_implemented: 0, compatible_full: 0, executed: 0, projections_executed: 0, measured_success: 0, missing: 0 };
    for (const { w, r, runKey, sizeKey } of info) {
      const changed = AXIS_IDS.filter((_, n) => w.levels[n] !== 0).join(' ');
      const row = { world_id: w.world_id, parent_id: w.parent_id ?? '', depth: w.depth, stage: w.stage, levels: w.levels.join(''), changed_axes: changed, switches: JSON.stringify(r.sw), conditions: r.conds.join(' '), seed_set: CORPORA[r.corpus].seed_set, packer: r.packer, transfer_status: w.transfer_status ?? '' };
      let validity = r.incompatible ? 'INCOMPATIBLE' : r.ni.length ? 'PARTIAL_NOT_IMPLEMENTED' : r.diag.length ? 'FULL_DIAGNOSTIC_BYTES' : 'FULL';
      row.reason = r.incompatible ?? (r.ni.length ? 'NOT_IMPLEMENTED ' + r.ni.join(' | ') + ' -- numbers in this row are the projection onto the implemented axes and are not counted as a measurement of the world' : w.reason ?? '');
      if (r.incompatible) tally.incompatible++;
      else if (r.ni.length) tally.partial_not_implemented++;
      else tally.compatible_full++;
      if (r.src !== null) {
        const run = runs.get(runKey);
        const size = runs.get(sizeKey);
        row.implementation_hash = sha(r.src + '|' + r.packer + '|' + r.corpus + '|' + r.conds.join(','));
        row.bytes_raw = Buffer.byteLength(r.src) + 7;
        if (run && size) {
          const s = scoreWorld(r, run);
          Object.assign(row, { workbooks: s.wb, workbooks_exact: s.wbOk, cells: s.cells, cells_exact: s.cellsOk, score: s.wb ? Math.round((1e6 * s.wbOk) / s.wb) : '', bytes: size.bytes, wall_ms_per_10: Math.round((run.ms * 10) / run.per.length), timeouts: run.timeouts, crashes: run.crashes, packed_runs_same: size.packedOk ?? '', failures: s.top });
          if (r.ni.length) tally.projections_executed++;
          else {
            tally.executed++;
            if (s.wb > 0 && s.wbOk === s.wb && size.packedOk !== false) tally.measured_success++;
          }
          if (s.wb === 0) validity += '_NO_QUALIFYING_CELLS';
        } else tally.missing++;
      }
      row.validity = validity;
      rows.push(head.map((h) => csv(row[h])).join(','));
      tree.push(JSON.stringify({ world_id: w.world_id, parent_id: w.parent_id ?? null, depth: w.depth, stage: w.stage, levels: w.levels, extra: w.extra ?? {}, validity, score: row.score ?? null, bytes: row.bytes ?? null }));
    }
    writeFileSync(at('../WORLD_RESULTS.csv'), rows.join('\n') + '\n');
    writeFileSync(at('../WORLD_TREE.jsonl'), tree.join('\n') + '\n');
    console.log(JSON.stringify(tally));
  } else {
    console.log('usage: node lab/worlds.mjs plan | work <shard> <of> | assemble');
  }
}
