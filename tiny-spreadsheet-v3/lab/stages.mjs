#!/usr/bin/env node
// LAB: the later stages, written as child worlds (lab/children/*.jsonl) that lab/worlds.mjs measures like any other.
//   node lab/stages.mjs w2            from WORLD_RESULTS.csv: 32 worlds re-tested on other seeds + one-axis controls
//   node lab/stages.mjs w3            12 parent lines x every single-switch variation (measured on dev, Brotli bytes)
//   node lab/stages.mjs w4 <line>     one deep line: greedy descent, a child per level, until nothing improves
// Children carry: world_id, parent_id, depth, stage, levels, extra (switch overrides), corpus, pack, conds, reason.
import { readFileSync, writeFileSync, mkdirSync, appendFileSync, existsSync } from 'node:fs';
import { AXIS_IDS, LEVELS, measureSpec } from './worlds.mjs';

const at = (rel) => new URL(rel, import.meta.url);
mkdirSync(at('./children/'), { recursive: true });

function readCsv(file) {
  const text = readFileSync(file, 'utf8');
  const rows = [];
  let row = [];
  let cell = '';
  let q = false;
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    if (q) {
      if (ch === '"' && text[i + 1] === '"') cell += '"', i++;
      else if (ch === '"') q = false;
      else cell += ch;
    } else if (ch === '"') q = true;
    else if (ch === ',') row.push(cell), (cell = '');
    else if (ch === '\n') row.push(cell), rows.push(row), (row = []), (cell = '');
    else cell += ch;
  }
  const head = rows.shift();
  return rows.map((r) => Object.fromEntries(head.map((h, n) => [h, r[n]])));
}

// every single-switch variation used for children
export const VARIATIONS = [
  ...['numq', 'pct', 'pow0', 'boolcat', 'cnt3', 'ltq', 'div0', 'blank0', 'neg2'].map((k) => ({ [k]: 'off' })),
  { prec15: 'off' }, { prec15: 'edge' }, { prec15: 'on' },
  { cyc: 'preset' }, { cyc: 'marker' }, { cyc: 'owner' }, { cyc: 'static' }, { cyc: 'none' },
  { cmp: 'plain' }, { cmp: 'key' }, { cmp: 'rank' }, { cmp: 'lwrap' },
  { memo: 'all' }, { memo: 'text' }, { memo: 'off' }, { memo: 'on' },
  { agg: 'each' }, { agg: 'kernel' }, { agg: 'msel' }, { agg: 'alg' },
  { dates: 'json' }, { dates: 'getters' }, { dates: 'civil' }, { dchk: 'off' },
  { rng: 'split' }, { rng: 'parts' }, { rng: 'list' }, { rng: 'unit' }, { rng: 'lin' }, { rng: 'grid' },
  { lazy: 'on' }, { lazy: 'off' }, { iff: 'scan' }, { iff: 'sel' }, { iff: 'both' }, { iff: 'eager' },
  { ev: 'rec' }, { ev: 'flow' }, { ev: 'tramp' }, { pre: 'on' }, { pre: 'off' }, { syn: 'regex' }, { syn: 'ast' }, { syn: 'rpn' },
  { konst: 'typed' }, { konst: 'eval' }, { tag: 'hash' }, { tag: 'array' }, { ech: 'on' }, { ech: 'off' }, { err: 'ord' }, { err: 'full' }, { fsvar: 'stub' },
];

const [cmd, arg] = process.argv.slice(2);

if (cmd === 'w2') {
  const rows = readCsv(at('../WORLD_RESULTS.csv')).filter((r) => r.stage === 'W1' && r.validity.startsWith('FULL') && r.workbooks);
  const other = { 'dev/0-29': 'dev2', 'dense/0-99': 'dense2', 'cross/0-99': 'cross2' };
  const pickd = new Map();
  const take = (list, why, n) => {
    for (const r of list) {
      if (n <= 0) break;
      if (pickd.has(r.world_id)) continue;
      pickd.set(r.world_id, why);
      n--;
    }
  };
  const ok = rows.filter((r) => r.score === '1000000');
  // the smallest exact worlds per packer (the worlds a candidate could come from)
  for (const p of ['brotli', 'crush', 'raw']) take(ok.filter((r) => r.packer === p).sort((a, b) => a.bytes - b.bytes), `smallest exact (${p})`, 4);
  // surprises: exact although a condition was expected to bite / exact on a synthetic family
  take(ok.filter((r) => r.seed_set !== 'dev/0-29').sort((a, b) => a.bytes - b.bytes), 'exact on a synthetic family', 6);
  take(rows.filter((r) => r.score !== '1000000' && r.conditions === '' && r.seed_set === 'dev/0-29' && Number(r.cells_exact) / Number(r.cells) > 0.995).sort((a, b) => b.cells_exact / b.cells - a.cells_exact / a.cells), 'failure boundary: under 0.5% of cells wrong on the official distribution', 8);
  take(rows.filter((r) => Number(r.timeouts) > 0).sort((a, b) => b.timeouts - a.timeouts), 'time-outs', 3);
  take(rows.filter((r) => r.score !== '1000000' && r.seed_set === 'dense/0-99').sort((a, b) => b.score - a.score), 'best on dense dependencies', 3);
  take(rows.filter((r) => r.seed_set === 'cross/0-99').sort((a, b) => b.cells_exact / b.cells - a.cells_exact / a.cells), 'best on cross-feature stress', 3);
  take(ok.sort((a, b) => b.wall_ms_per_10 - a.wall_ms_per_10), 'slowest exact', 2);
  const out = [];
  let n = 0;
  for (const [id, why] of pickd) {
    const r = rows.find((x) => x.world_id === id);
    out.push({ world_id: `W2R${String(n++).padStart(2, '0')}-${id}`, parent_id: id, depth: 1, stage: 'W2', levels: [...r.levels].map(Number), corpus: other[r.seed_set], reason: `re-test on other seeds: ${why}` });
  }
  // controls: the all-zero world on the other seeds, and every axis level alone
  out.push({ world_id: 'W2C-base', parent_id: 'W0000', depth: 1, stage: 'W2', levels: AXIS_IDS.map(() => 0), corpus: 'dev2', reason: 'control: the all-zero world on other seeds' });
  AXIS_IDS.forEach((id, a) => {
    for (let lv = 1; lv < 4; lv++) {
      if (id === 'workbook') continue;
      const levels = AXIS_IDS.map(() => 0);
      levels[a] = lv;
      out.push({ world_id: `W2C-${id}${lv}`, parent_id: 'W0000', depth: 1, stage: 'W2', levels, corpus: 'dev2', pack: id === 'compression' ? undefined : 'brotli', reason: `control: only ${id} moved to level ${lv}` });
    }
  });
  writeFileSync(at('./children/w2.jsonl'), out.map((o) => JSON.stringify(o)).join('\n') + '\n');
  console.log(`w2: ${pickd.size} re-tests, ${out.length - pickd.size} controls`);
} else if (cmd === 'w2x') {
  // transfer controls: every axis level alone on the two synthetic families and on validation seeds
  const out = [];
  for (const corpus of ['val', 'dense2', 'cross2']) {
    out.push({ world_id: `W2X-base-${corpus}`, parent_id: 'W0000', depth: 1, stage: 'W2', levels: AXIS_IDS.map(() => 0), corpus, pack: 'brotli', reason: `transfer control: the all-zero world on ${corpus}` });
    AXIS_IDS.forEach((id, a) => {
      if (id === 'workbook' || id === 'compression') return;
      for (let lv = 1; lv < 4; lv++) {
        const levels = AXIS_IDS.map(() => 0);
        levels[a] = lv;
        out.push({ world_id: `W2X-${id}${lv}-${corpus}`, parent_id: 'W0000', depth: 1, stage: 'W2', levels, corpus, pack: 'brotli', reason: `transfer control: only ${id} moved to level ${lv}, on ${corpus}` });
      }
    });
  }
  writeFileSync(at('./children/w2x.jsonl'), out.map((o) => JSON.stringify(o)).join('\n') + '\n');
  console.log(`w2x: ${out.length} transfer controls`);
} else if (cmd === 'w3') {
  const rows = readCsv(at('../WORLD_RESULTS.csv')).filter((r) => r.stage === 'W1' && r.validity === 'FULL' && r.workbooks);
  const parents = new Map();
  const add = (list, why, n) => {
    for (const r of list) {
      if (n <= 0) break;
      if (parents.has(r.world_id)) continue;
      parents.set(r.world_id, why);
      n--;
    }
  };
  const dev = rows.filter((r) => r.seed_set === 'dev/0-29' && r.conditions === '');
  add(dev.filter((r) => r.score === '1000000').sort((a, b) => a.bytes_raw - b.bytes_raw), 'smallest exact program text on the official distribution', 5);
  add(dev.filter((r) => r.score !== '1000000').sort((a, b) => b.cells_exact / b.cells - a.cells_exact / a.cells), 'nearest miss on the official distribution', 3);
  add(rows.filter((r) => r.seed_set === 'dense/0-99').sort((a, b) => b.score - a.score || a.bytes_raw - b.bytes_raw), 'best on dense dependencies', 2);
  add(rows.filter((r) => r.seed_set === 'cross/0-99').sort((a, b) => b.cells_exact / b.cells - a.cells_exact / a.cells), 'best on cross-feature stress', 2);
  const out = [];
  let lines = 0;
  for (const [id, why] of parents) {
    const r = rows.find((x) => x.world_id === id);
    const base = JSON.parse(r.switches);
    const levels = [...r.levels].map(Number);
    let n = 0;
    for (const v of VARIATIONS) {
      const [k, val] = Object.entries(v)[0];
      if ((base[k] ?? null) === val) continue;
      out.push({ world_id: `W3-${id}-${k}.${val}`, parent_id: id, depth: 1, stage: 'W3', levels, extra: v, pack: 'brotli', reason: `child of ${id} (${why}): ${k}=${val}` });
      n++;
    }
    lines++;
    console.log(`parent ${id}: ${n} children (${why})`);
  }
  writeFileSync(at('./children/w3.jsonl'), out.map((o) => JSON.stringify(o)).join('\n') + '\n');
  console.log(`w3: ${lines} parent lines, ${out.length} children`);
} else if (cmd === 'w4') {
  // lines: a start (switch overrides on the all-zero world) and what "better" means
  const LINES = {
    packed: { start: {}, pack: 'brotli', goal: 'bytes', note: 'smallest self-extracting program that stays exact on the official distribution, from the all-zero world' },
    plain: { start: {}, pack: 'raw', goal: 'bytes', note: 'smallest readable program text (the authorship-safe form) that stays exact on the official distribution' },
    crush: { start: {}, pack: 'crush', goal: 'bytes', note: 'smallest dictionary-packed program that stays exact on the official distribution' },
    general: { start: { syn: 'ast' }, pack: 'brotli', goal: 'general', note: 'most cells right on dense + cross families while exact on the official distribution, then bytes' },
    cycles: { start: { cyc: 'none', iff: 'eager' }, pack: 'brotli', goal: 'official', note: 'from a program with no cycle handling and eager IF: which single changes buy exactness on the official distribution first' },
  };
  const line = LINES[arg];
  const file = at(`./children/w4-${arg}.jsonl`);
  writeFileSync(file, '');
  const zero = AXIS_IDS.map(() => 0);
  const spec = (extra, corpus) => ({ levels: zero, extra, pack: line.pack, corpus });
  const value = (extra) => {
    const dev = measureSpec(spec(extra, 'dev'));
    if (dev.validity === 'INCOMPATIBLE') return null;
    const v = { exact: dev.exact, devCells: dev.cellsOk / dev.cells, bytes: dev.bytes };
    if (line.goal === 'general') {
      const a = measureSpec(spec(extra, 'dense'));
      const b = measureSpec(spec(extra, 'cross'));
      v.general = (a.cellsOk + b.cellsOk) / (a.cells + b.cells);
    }
    return v;
  };
  const better = (a, b) => {
    if (b === null) return true;
    if (line.goal === 'official') return a.devCells > b.devCells + 1e-12 || (Math.abs(a.devCells - b.devCells) <= 1e-12 && a.bytes < b.bytes);
    if (!a.exact) return false;
    if (line.goal === 'general') return a.general > b.general + 1e-12 || (Math.abs(a.general - b.general) <= 1e-12 && a.bytes < b.bytes);
    return a.bytes < b.bytes;
  };
  let cur = { ...line.start };
  let curV = value(cur);
  let parent = 'W0000';
  for (let depth = 1; depth <= 8; depth++) {
    let pick = null;
    let pickV = line.goal === 'official' || curV.exact ? curV : null;
    const tried = [];
    for (const v of VARIATIONS) {
      const [k, val] = Object.entries(v)[0];
      if ((cur[k] ?? null) === val) continue;
      const next = { ...cur, ...v };
      const nv = value(next);
      if (nv === null) continue;
      tried.push(`${k}=${val}:${nv.exact ? 'exact' : (100 * nv.devCells).toFixed(1) + '%'}:${nv.bytes}`);
      if (better(nv, pickV)) {
        pick = next;
        pickV = nv;
      }
    }
    if (pick === null) {
      console.log(`${arg}: depth ${depth}: no single change is better; stop`);
      break;
    }
    const changed = Object.keys(pick).filter((k) => pick[k] !== cur[k]);
    const id = `W4-${arg}-d${depth}`;
    appendFileSync(file, JSON.stringify({ world_id: id, parent_id: parent, depth, stage: 'W4', levels: zero, extra: pick, pack: line.pack, reason: `${line.note}; level ${depth}: ${changed.map((k) => k + '=' + pick[k]).join(',')} chosen among ${tried.length} single changes; bytes ${curV.bytes} -> ${pickV.bytes}${pickV.general !== undefined ? `; general ${pickV.general.toFixed(4)}` : ''}; official cells ${(100 * pickV.devCells).toFixed(2)}%` }) + '\n');
    console.log(`${arg}: depth ${depth}: ${changed.map((k) => k + '=' + pick[k]).join(',')} bytes ${curV.bytes} -> ${pickV.bytes} exact ${pickV.exact}${pickV.general !== undefined ? ' general ' + pickV.general.toFixed(4) : ''}`);
    cur = pick;
    curV = pickV;
    parent = id;
  }
  console.log(`${arg}: final ${JSON.stringify(cur)} ${JSON.stringify(curV)}`);
} else {
  console.log('usage: node lab/stages.mjs w2 | w3 | w4 <packed|plain|crush|general|cycles>');
}
