#!/usr/bin/env node
// LAB: two synthetic workbook families that are NOT the official distribution. Their keys come from the kit's own
// evaluator (sheet.mjs), so they measure how far an implementation follows SPEC.md beyond what the generator draws.
//   dense  : long reference chains, diamonds, ranges over formula cells, cycles of several shapes (also behind IF/COUNT)
//   cross  : formulas drawn from the whole SPEC grammar with mixed-type operands, every function, odd argument counts
// Scores on these families are always reported apart from scores on the official distribution.
// usage: node lab/stress.mjs <dense|cross> <firstSeed> <count> <out.jsonl>
import { writeFileSync, mkdirSync } from 'node:fs';
import { dirname } from 'node:path';

const { evaluateWorkbook } = await import(new URL('./.kit/program/generator/subject/sheet.mjs', import.meta.url).href);

function rngOf(seed) {
  let a = (seed * 2654435761) >>> 0 || 1;
  const next = () => {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  const int = (lo, hi) => lo + Math.floor(next() * (hi - lo + 1));
  return { next, int, pick: (xs) => xs[int(0, xs.length - 1)], chance: (p) => next() < p };
}
const col = (c) => String.fromCharCode(64 + c);
const WORDS = ['apple', 'Pear', 'plum', 'FIG', 'kiwi', 'Lime', 'mango'];

function finish(family, seed, cells) {
  const all = [...cells.entries()].map(([ref, content]) => ({ ref, c: ref.charCodeAt(0) - 64, r: Number(ref.slice(1)), content }));
  all.sort((x, y) => x.r - y.r || x.c - y.c);
  const w = all.map((x) => `${x.ref}\t${x.content}`).join('\n') + '\n';
  return { set: `${family}/${seed}`, i: 3, plain: false, fam: [family], w, k: evaluateWorkbook(w) };
}

/** Dense dependencies: every formula reads earlier formulas; chains up to ~150 deep; cycles through ranges and IF. */
export function dense(seed) {
  const R = rngOf(seed);
  const cells = new Map();
  const made = [];
  const free = () => {
    for (;;) {
      const ref = col(R.int(1, 16)) + R.int(1, 40);
      if (!cells.has(ref)) return ref;
    }
  };
  for (let i = 0; i < 12; i++) {
    const ref = free();
    cells.set(ref, String(R.int(1, 9)));
    made.push(ref);
  }
  const n = R.int(60, 150);
  for (let i = 0; i < n; i++) {
    const ref = free();
    const a = made[made.length - 1 - R.int(0, Math.min(3, made.length - 1))];
    const b = R.pick(made);
    const c = R.pick(made);
    const roll = R.int(0, 9);
    let f;
    if (roll < 3) f = `${a}+${b}/${R.int(2, 9)}`;
    else if (roll < 5) f = `${a}-${b}+${c}`;
    else if (roll < 6) f = `IF(${a}>${b},${b},${c})`;
    else if (roll < 7) f = `SUM(${a},${b},${c})/3`;
    else if (roll < 8) {
      const cc = R.int(1, 16);
      const r1 = R.int(1, 36);
      f = `COUNT(${col(cc)}${r1}:${col(cc)}${r1 + R.int(1, 4)})+${a}`;
    } else if (roll < 9) f = `MAX(${a},${b})-MIN(${b},${c})`;
    else f = `${a}*1+${b}*0+${c}`;
    cells.set(ref, '=' + f);
    made.push(ref);
  }
  // cycles: plain ones, one hidden in an IF branch that is never taken, one read only through COUNT
  for (let i = R.int(0, 3); i > 0; i--) {
    const x = free();
    cells.set(x, '=0');
    const y = free();
    const kind = R.int(0, 4);
    if (kind === 0) {
      cells.set(x, `=${y}+1`);
      cells.set(y, `=${x}*2`);
    } else if (kind === 1) {
      cells.set(x, `=IF(1>2,${x},${R.int(1, 9)})`);
      cells.set(y, `=${x}+1`);
    } else if (kind === 2) {
      cells.set(x, `=${x}+${R.pick(made)}`);
      cells.set(y, `=COUNT(${x})+IF(TRUE,1,${x})`);
    } else if (kind === 3) {
      cells.set(x, `=${y}+1`);
      cells.set(y, `=IF(FALSE,${x},3)`);
    } else {
      const cc = x[0];
      const r = Number(x.slice(1));
      cells.set(x, `=SUM(${cc}${Math.max(1, r - 3)}:${cc}${r})`);
      cells.set(y, `=${x}&"z"`);
    }
  }
  return finish('dense', seed, cells);
}

/** Cross-feature stress: the SPEC grammar at large. */
export function cross(seed) {
  const R = rngOf(seed);
  const cells = new Map();
  const consts = [];
  const forms = [];
  const put = (content) => {
    for (;;) {
      const ref = col(R.int(1, 12)) + R.int(1, 30);
      if (cells.has(ref)) continue;
      cells.set(ref, content);
      return ref;
    }
  };
  for (let i = 0; i < 24; i++) {
    const roll = R.int(0, 9);
    const content = roll < 4 ? String(R.int(-20, 60) / R.pick([1, 1, 2, 4])) : roll < 6 ? R.pick(WORDS) : roll < 7 ? R.pick(['TRUE', 'FALSE']) : roll < 8 ? `'${R.int(0, 30)}` : roll < 9 ? R.pick(["'", ' 7 ', '3e2', '12%', '-.5', 'a b']) : String(R.int(0, 3));
    consts.push(put(content));
  }
  // a small sorted table at fixed cells for the lookups
  const T0 = 'N';
  for (let r = 1; r <= 6; r++) {
    cells.set(`${T0}${r}`, String(r * 5));
    cells.set(`O${r}`, R.pick(WORDS));
    cells.set(`P${r}`, String(R.int(1, 99)));
  }
  const blank = 'M40';
  const anyRef = () => (R.chance(0.08) ? blank : R.chance(0.35) && forms.length > 0 ? R.pick(forms) : R.pick(consts));
  const refT = (ref) => (R.chance(0.2) ? `$${ref[0]}$${ref.slice(1)}` : ref);
  const lit = () => {
    const roll = R.int(0, 9);
    return roll < 4 ? String(R.int(0, 40) / R.pick([1, 1, 4])) : roll < 6 ? `"${R.pick(WORDS)}"` : roll < 7 ? R.pick(['TRUE', 'FALSE']) : roll < 8 ? `"${R.int(0, 20)}"` : R.pick(['""', '" 5 "', '"1e2"', '"abc"', '"50%"']);
  };
  const range = () => {
    const c = R.int(1, 12);
    const r = R.int(1, 26);
    return R.chance(0.5) ? `${col(c)}${r}:${col(c)}${r + R.int(0, 4)}` : `${col(c)}${r}:${col(Math.min(16, c + R.int(0, 2)))}${r + R.int(0, 2)}`;
  };
  const expr = (d) => {
    if (d <= 0) return R.chance(0.55) ? refT(anyRef()) : lit();
    const e = () => expr(d - 1);
    switch (R.int(0, 25)) {
      case 0: return `${e()}+${e()}`;
      case 1: return `${e()}-${e()}`;
      case 2: return `${e()}*${e()}`;
      case 3: return `${e()}/${e()}`;
      case 4: return `${e()}^${R.pick(['2', '0.5', '-1', '0', e()])}`;
      case 5: return `${e()}&${e()}`;
      case 6: return `${e()}${R.pick(['=', '<>', '<', '>', '<=', '>='])}${e()}`;
      case 7: return `-${e()}`;
      case 8: return `${e()}%`;
      case 9: return `(${e()})`;
      case 10: return `IF(${e()},${e()}${R.chance(0.8) ? ',' + e() : ''})`;
      case 11: return `${R.pick(['SUM', 'AVERAGE', 'MIN', 'MAX', 'COUNT'])}(${R.chance(0.6) ? range() : e()}${R.chance(0.4) ? ',' + e() : ''})`;
      case 12: return `VLOOKUP(${R.chance(0.5) ? R.int(1, 35) : e()},${T0}1:P6,${R.int(0, 4)}${R.pick(['', ',TRUE', ',FALSE', ',0'])})`;
      case 13: return `INDEX(${R.pick([`${T0}1:P6`, 'O1:O6', `${T0}2:P2`, range()])},${R.int(0, 7)}${R.chance(0.5) ? ',' + R.int(0, 4) : ''})`;
      case 14: return `MATCH(${R.chance(0.5) ? R.int(1, 35) : e()},${R.pick([`${T0}1:${T0}6`, 'O1:O6', `${T0}1:P6`])}${R.pick(['', ',0', ',1', ',-1'])})`;
      case 15: return `CONCAT(${R.chance(0.5) ? range() : e()},${e()})`;
      case 16: return `${R.pick(['LEFT', 'RIGHT'])}(${e()}${R.chance(0.7) ? ',' + R.int(-1, 5) : ''})`;
      case 17: return `LEN(${e()})`;
      case 18: return `DATE(${R.pick([1899, 1900, 1999, 2024, 9999, 10000])},${R.int(-3, 15)},${R.int(-5, 40)})`;
      case 19: return `${R.pick(['YEAR', 'MONTH', 'DAY'])}(${R.pick([String(R.int(50, 80)), String(R.int(30000, 50000)), '2958466', e()])})`;
      case 20: return `${R.pick(['sum', 'Max', 'FOO', 'LEN'])}(${e()})`;
      case 21: return `+${e()}`;
      case 22: return `${e()} + ${e()}`;
      case 23: return `IF(${e()}>${e()},${e()},IF(${e()},${e()},${e()}))`;
      case 24: return range();
      default: return `${e()}*${e()}-${e()}`;
    }
  };
  const n = R.int(40, 90);
  for (let i = 0; i < n; i++) forms.push(put('=' + expr(R.int(1, 3))));
  return finish('cross', seed, cells);
}

if (process.argv[1] && process.argv[1].endsWith('stress.mjs')) {
  const [family, first, count, outFile] = process.argv.slice(2);
  const make = family === 'dense' ? dense : cross;
  const lines = [];
  for (let s = Number(first); s < Number(first) + Number(count); s++) lines.push(JSON.stringify(make(s)));
  mkdirSync(dirname(outFile), { recursive: true });
  writeFileSync(outFile, lines.join('\n') + '\n');
  console.log(`${family} seeds ${first}..${Number(first) + Number(count) - 1}: ${lines.length} workbooks -> ${outFile}`);
}
