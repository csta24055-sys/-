#!/usr/bin/env node
// LAB: tables from WORLD_RESULTS.csv -> WORLD_SUMMARY.md and TRANSFER_MATRIX.csv (machine-made; interpretation lives in AXIS_EFFECTS.md).
// usage: node lab/report.mjs
import { readFileSync, writeFileSync } from 'node:fs';
import { AXIS_IDS, LEVELS } from './worlds.mjs';

const at = (rel) => new URL(rel, import.meta.url);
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
const rows = readCsv(at('../WORLD_RESULTS.csv'));
const axes = JSON.parse(readFileSync(at('../plan/WORLD_AXES.json'), 'utf8')).axes;
const measured = (r) => r.workbooks !== '' && r.workbooks !== undefined;
const full = (r) => r.validity === 'FULL' || r.validity === 'FULL_DIAGNOSTIC_BYTES';
const exact = (r) => r.score === '1000000';
const success = (r) => exact(r) && r.packed_runs_same !== 'false';
const median = (list) => (list.length === 0 ? '' : [...list].sort((a, b) => a - b)[Math.floor((list.length - 1) / 2)]);
const pct = (a, b) => (b === 0 ? '-' : (100 * a / b).toFixed(1) + '%');
const out = [];
const p = (s = '') => out.push(s);

p('# WORLD_SUMMARY (made by lab/report.mjs from WORLD_RESULTS.csv; do not edit by hand)');
p();
p('Counts are kept apart on purpose: *generated* worlds are plans, *compatible* worlds have every axis level implemented and a builder');
p('configuration that exists, *executed* worlds were run, *measured success* means every qualifying workbook of the world\'s seed set');
p('was exact. A world with a NOT_IMPLEMENTED axis level is never counted as executed or measured: its row holds the projection onto the');
p('implemented axes, flagged as such.');
p();
p('## 1. Counts by stage');
p();
p('| stage | generated | incompatible | partial (NOT_IMPLEMENTED) | compatible | executed | measured success | projections run (not counted) |');
p('|---|---|---|---|---|---|---|---|');
for (const stage of ['W1', 'W2', 'W3', 'W4', 'all']) {
  const rs = rows.filter((r) => stage === 'all' || r.stage === stage);
  const f = rs.filter(full);
  p(`| ${stage} | ${rs.length} | ${rs.filter((r) => r.validity === 'INCOMPATIBLE').length} | ${rs.filter((r) => r.validity === 'PARTIAL_NOT_IMPLEMENTED').length} | ${f.length} | ${f.filter(measured).length} | ${f.filter((r) => measured(r) && success(r)).length} | ${rs.filter((r) => r.validity === 'PARTIAL_NOT_IMPLEMENTED' && measured(r)).length} |`);
}
p();
const odd = rows.filter((r) => full(r) && measured(r) && exact(r) && !success(r)).map((r) => r.world_id);
if (odd.length) p(`Not counted as success although every workbook was exact in-process: ${odd.join(', ')} (the real-process check of the packed file did not reproduce the in-process answers; cause not investigated). Later sections use the in-process verdict.`);
if (odd.length) p();
p('## 2. Main effect of every axis level over the W1 worlds');
p();
p('Only compatible, executed W1 worlds. "exact" = worlds whose every qualifying workbook is exact; "cells" = mean share of exact cells;');
p('"raw bytes" = median program text size + 7 (the size rule) of the executed worlds at that level. The 1,024 worlds are a sample of the');
p('4^15 grid, so these are averages over whatever the other axes happened to be, not controlled effects (those are in section 3).');
p();
p('| axis | level | planned meaning | realised as | worlds | compatible+executed | exact | cells | raw bytes (median) |');
p('|---|---|---|---|---|---|---|---|---|');
const w1 = rows.filter((r) => r.stage === 'W1');
AXIS_IDS.forEach((id, a) => {
  for (let lv = 0; lv < 4; lv++) {
    const L = LEVELS[id][lv];
    const rs = w1.filter((r) => Number(r.levels[a]) === lv);
    const ok = rs.filter((r) => full(r) && measured(r));
    const cells = ok.filter((r) => Number(r.cells) > 0).map((r) => Number(r.cells_exact) / Number(r.cells));
    const how = L.ni ? `NOT_IMPLEMENTED: ${L.ni}` : `${L.kind}: ${L.how ?? ''}`;
    p(`| ${id} | ${lv} | ${axes[a].values[lv]} | ${how.replace(/\|/g, '/')} | ${rs.length} | ${ok.length} | ${ok.filter(exact).length} (${pct(ok.filter(exact).length, ok.length)}) | ${cells.length ? (100 * cells.reduce((x, y) => x + y, 0) / cells.length).toFixed(2) + '%' : '-'} | ${median(ok.map((r) => Number(r.bytes_raw)))} |`);
  }
});
p();
p('## 3. Controlled effects: one axis level moved from the all-zero world (W2 controls)');
p();
p('Bytes are the self-extracting (Brotli) size + 7 unless the compression axis itself is moved. Seeds: dev2 = official generator sets');
p('dev/100-199 (1,000 workbooks); val = val/0-99 (1,000); dense2, cross2 = the synthetic families, sets 100-199.');
p();
const ctl = new Map();
for (const r of rows) {
  let m = /^W2C-([a-z_]+)(\d)$/.exec(r.world_id);
  if (m) ctl.set(`${m[1]}${m[2]}|dev2`, r);
  if (r.world_id === 'W2C-base') ctl.set('base|dev2', r);
  m = /^W2X-([a-z_]+?)(\d)-(\w+)$/.exec(r.world_id);
  if (m) ctl.set(`${m[1]}${m[2]}|${m[3]}`, r);
  m = /^W2X-base-(\w+)$/.exec(r.world_id);
  if (m) ctl.set(`base|${m[1]}`, r);
}
const cellOf = (r) => {
  if (!r) return 'not planned';
  if (r.validity === 'INCOMPATIBLE') return 'INCOMPATIBLE';
  if (r.validity === 'PARTIAL_NOT_IMPLEMENTED') return 'NOT_IMPLEMENTED';
  if (!measured(r)) return 'not run';
  return `${r.workbooks_exact}/${r.workbooks}${r.conditions ? ' (' + r.conditions + ')' : ''}${Number(r.timeouts) > 0 ? ' T' + r.timeouts : ''}`;
};
const corp = ['dev2', 'val', 'dense2', 'cross2'];
const base = ctl.get('base|val');
p('| axis level | bytes | diff from base | ' + corp.join(' | ') + ' | ms per 10 (val) |');
p('|---|---|---|' + corp.map(() => '---').join('|') + '|---|');
const matrix = [['axis', 'level', 'planned_meaning', 'realisation', 'bytes_brotli', 'bytes_diff_from_base', ...corp.map((c) => `exact_${c}`), ...corp.map((c) => `cells_${c}`), 'ms_per_10_val', 'in_entry', 'transfer_status']];
// which levels the hand-written entry (entry/main.ts) uses, and what happened to the others
const ENTRY = {
  value_space: [1, 0, 0, 0], dependency: [0, 0, 0, 1], syntax: [1, 0, 0, 0], evaluation: [1, 0, 0, 0], reference: [1, 0, 0, 0], errors: [1, 0, 0, 0], functions: [1, 0, 0, 0],
  branch: [1, 0, 0, 0], arithmetic: [0, 0, 0, 1], comparison: [1, 0, 0, 0], dates: [1, 0, 0, 0], text: [1, 0, 0, 0], storage: [0, 0, 0, 1], compression: [1, 0, 1, 0], workbook: [1, 0, 0, 0],
};
const cellRate = (r) => (r && measured(r) && Number(r.cells) > 0 ? (Number(r.cells_exact) / Number(r.cells)).toFixed(4) : '');
const rowOf = (label, key, id, lv) => {
  const rs = corp.map((c) => ctl.get(`${key}|${c}`));
  const v = rs[1] ?? rs[0];
  const bytes = v && v.bytes && v.validity !== 'PARTIAL_NOT_IMPLEMENTED' ? Number(v.bytes) : '';
  const diff = bytes !== '' && base && base.bytes ? bytes - Number(base.bytes) : '';
  p(`| ${label} | ${bytes} | ${diff === '' ? '' : (diff > 0 ? '+' : '') + diff} | ${rs.map(cellOf).join(' | ')} | ${v?.wall_ms_per_10 ?? ''} |`);
  if (id) {
    const L = LEVELS[id][lv];
    const a = AXIS_IDS.indexOf(id);
    const exactAll = rs.every((r) => r && measured(r) && exact(r));
    const exactOfficial = [rs[0], rs[1]].every((r) => r && measured(r) && exact(r));
    const status = L.ni ? 'NOT_IMPLEMENTED' : rs.every((r) => r && r.validity === 'INCOMPATIBLE') ? 'INCOMPATIBLE' : ENTRY[id][lv] ? 'IN_ENTRY' : rs.some((r) => r && r.conditions) ? 'CONDITIONAL_ONLY' : exactAll ? 'TRANSFERS_EVERYWHERE_NOT_SMALLER' : exactOfficial ? 'TRANSFERS_TO_OFFICIAL_ONLY' : 'DOES_NOT_TRANSFER';
    matrix.push([id, lv, axes[a].values[lv], L.ni ? 'NOT_IMPLEMENTED' : L.kind, bytes, diff, ...rs.map((r) => (r && measured(r) && full(r) ? `${r.workbooks_exact}/${r.workbooks}` : cellOf(r))), ...rs.map(cellRate), v?.wall_ms_per_10 ?? '', ENTRY[id][lv] ? 'yes' : 'no', status]);
  }
};
rowOf('all-zero world', 'base');
if (ctl.get('base|dev2')) p(`| all-zero world as plain text (compression 0) | ${ctl.get('base|dev2').bytes} | +${Number(ctl.get('base|dev2').bytes) - Number(base?.bytes ?? 0)} | ${cellOf(ctl.get('base|dev2'))} | | | | |`);
AXIS_IDS.forEach((id) => {
  if (id === 'workbook') return;
  for (let lv = 1; lv < 4; lv++) rowOf(`${id} ${lv}`, `${id}${lv}`, id, lv);
});
p();
p('`T n` = chunks of ten workbooks that hit the 4 s limit. A condition in parentheses means only the workbooks/cells that satisfy the');
p('virtual condition were scored (the world is then a statement about that subset, not about the contest).');
p();
p('## 4. Re-tests on other seeds (W2)');
p();
p('| re-test | parent | parent seeds | parent exact | re-test seeds | re-test exact | same verdict | why chosen |');
p('|---|---|---|---|---|---|---|---|');
const byId = new Map(rows.map((r) => [r.world_id, r]));
let agree = 0;
let retests = 0;
for (const r of rows.filter((x) => x.world_id.startsWith('W2R'))) {
  const par = byId.get(r.parent_id);
  if (!measured(r)) {
    p(`| ${r.world_id} | ${r.parent_id} | ${par.seed_set} | ${par.workbooks_exact}/${par.workbooks} | ${r.seed_set} | not run | - | ${r.reason} |`);
    continue;
  }
  const same = exact(r) === exact(par);
  retests++;
  if (same) agree++;
  p(`| ${r.world_id} | ${r.parent_id} | ${par.seed_set} | ${par.workbooks_exact}/${par.workbooks} | ${r.seed_set} | ${r.workbooks_exact}/${r.workbooks} | ${same ? 'yes' : '**no**'} | ${r.reason.replace('re-test on other seeds: ', '')} |`);
}
p();
p(`Verdict (all exact / not all exact) unchanged in ${agree} of ${retests} executed re-tests.`);
p();
p('## 5. Parent lines and their children (W3)');
p();
p('Children change one builder switch of the parent; bytes are Brotli self-extracting sizes + 7 on both sides (the parent is re-measured');
p('with the same packer as child `…-self`, when present, or taken from the smallest child that keeps the parent\'s switches).');
p();
p('| parent | children | incompatible | executed | exact | parent exact | smallest exact child | bytes | switches that lose exactness |');
p('|---|---|---|---|---|---|---|---|---|');
const w3 = rows.filter((r) => r.stage === 'W3');
for (const pid of [...new Set(w3.map((r) => r.parent_id))]) {
  const kids = w3.filter((r) => r.parent_id === pid);
  const run = kids.filter((r) => full(r) && measured(r));
  const ex = run.filter(exact).sort((a, b) => a.bytes - b.bytes);
  const par = byId.get(pid);
  const lose = run.filter((r) => !exact(r)).map((r) => r.world_id.split('-').pop());
  p(`| ${pid} (${par.seed_set}) | ${kids.length} | ${kids.filter((r) => r.validity === 'INCOMPATIBLE').length} | ${run.length} | ${ex.length} | ${par.workbooks_exact}/${par.workbooks} | ${ex[0] ? ex[0].world_id.split('-').pop() : '-'} | ${ex[0]?.bytes ?? ''} | ${exact(par) ? lose.join(' ') : '(parent not exact) children that become exact: ' + (ex.map((r) => r.world_id.split('-').pop()).join(' ') || 'none')} |`);
}
p();
p('## 6. Deep lines (W4)');
p();
p('| world | parent | depth | seeds | packer | exact | cells | bytes | ms per 10 | step |');
p('|---|---|---|---|---|---|---|---|---|---|');
for (const r of rows.filter((x) => x.stage === 'W4')) p(`| ${r.world_id} | ${r.parent_id} | ${r.depth} | ${r.seed_set} | ${r.packer} | ${measured(r) ? r.workbooks_exact + '/' + r.workbooks : 'not run'} | ${cellRate(r)} | ${r.bytes} | ${r.wall_ms_per_10} | ${r.reason.replace(/\|/g, '/')} |`);
p();
writeFileSync(at('../WORLD_SUMMARY.md'), out.join('\n'));
const csv = (v) => (/[",\n]/.test(String(v ?? '')) ? '"' + String(v).replace(/"/g, '""') + '"' : String(v ?? ''));
writeFileSync(at('../TRANSFER_MATRIX.csv'), matrix.map((r) => r.map(csv).join(',')).join('\n') + '\n');
// COUNTERFACTUALS.csv: the same controls read as counterfactuals, joined with the hand-written notes
const notes = JSON.parse(readFileSync(at('./notes/counterfactuals.json'), 'utf8'));
const cf = [['id', 'virtual_condition', 'realised_as', 'bytes_diff_from_all_zero_world', 'official_dev2', 'official_val', 'dense2', 'cross2', 'cause', 'counterexample', 'restored_to_real_rules', 'transfer_status']];
for (const m of matrix.slice(1)) {
  const [id, lv, meaning, kind, , diff, e1, e2, e3, e4] = m;
  const n = notes[`${id}${lv}`] ?? {};
  cf.push([`CF-${id}${lv}`, `${id}: ${meaning}`, kind === 'NOT_IMPLEMENTED' ? 'NOT_IMPLEMENTED' : `${kind}: ${LEVELS[id][lv].how}`, diff, e1, e2, e3, e4, n.cause ?? '', n.counterexample ?? '', n.restored ?? '', m[m.length - 1]]);
}
writeFileSync(at('../COUNTERFACTUALS.csv'), cf.map((r) => r.map(csv).join(',')).join('\n') + '\n');
console.log(`WORLD_SUMMARY.md: ${out.length} lines; TRANSFER_MATRIX.csv: ${matrix.length - 1} rows`);
