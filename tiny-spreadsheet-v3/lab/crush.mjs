#!/usr/bin/env node
// LAB: a dictionary packer (repeated substrings replaced by single unused characters, decoded by a short loop).
// It is the "common dictionary" code representation: the output is plain JavaScript text, no binary tail.
//   _=`<text>`;for(Y of`<tokens>`)with(_.split(Y))_=join(pop());eval(_)
// usage: node lab/crush.mjs <source.js> [--out file]
import { readFileSync, writeFileSync } from 'node:fs';

function crushWith(src, quote) {
  // what one character costs inside the quoted text
  const cost = (ch) => (ch === '\\' || ch === quote ? 2 : quote === '`' ? (ch === '$' ? 2 : 1) : ch === '\n' ? 2 : 1);
  const costOf = (t) => {
    let n = 0;
    for (const ch of t) n += cost(ch);
    return n;
  };
  const tokens = [];
  for (let i = 1; i < 128; i++) {
    const ch = String.fromCharCode(i);
    if (ch === '\n' || ch === '\r' || ch === '\\' || ch === quote || ch === '$' || src.includes(ch)) continue;
    tokens.push(ch);
  }
  // printable tokens first
  tokens.sort((a, b) => (a >= ' ' && a < '\x7f' ? 0 : 1) - (b >= ' ' && b < '\x7f' ? 0 : 1));
  let s = src;
  let used = '';
  for (const tok of tokens) {
    const seen = new Map();
    let best = null;
    let bestGain = 0;
    for (let len = 1; len <= 48; len++) {
      for (let i = 0; i + len <= s.length; i++) {
        const sub = s.substr(i, len);
        if (seen.has(sub)) continue;
        seen.set(sub, 1);
        if (len > 1 && s.indexOf(sub, i + 1) < 0) continue;
        const r = s.split(sub).length - 1;
        const gain = r * costOf(sub) - r - (costOf(sub) + 1);
        if (gain > bestGain) {
          bestGain = gain;
          best = sub;
        }
      }
    }
    if (best === null) break;
    s = s.split(best).join(tok) + tok + best;
    used = tok + used;
  }
  let esc = '';
  for (const ch of s) esc += ch === '\\' || ch === quote ? '\\' + ch : quote === '`' ? (ch === '$' ? '\\$' : ch) : ch === '\n' ? '\\n' : ch;
  return `_=${quote}${esc}${quote};for(Y of${quote}${used}${quote})with(_.split(Y))_=join(pop());eval(_)`;
}

export function crush(src) {
  let best = null;
  for (const quote of ['`', "'", '"']) {
    const out = crushWith(src, quote);
    if (best === null || Buffer.byteLength(out) < Buffer.byteLength(best)) best = out;
  }
  return best;
}

if (process.argv[1] && process.argv[1].endsWith('crush.mjs')) {
  const args = process.argv.slice(2);
  const src = readFileSync(args[0], 'utf8').replace(/\n+$/, '');
  const out = crush(src);
  const at = args.indexOf('--out');
  if (at >= 0) writeFileSync(args[at + 1], out);
  console.log(`raw ${Buffer.byteLength(src)} B -> crushed ${Buffer.byteLength(out)} B`);
}
