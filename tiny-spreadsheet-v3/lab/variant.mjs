#!/usr/bin/env node
// LAB: make a variant of a source by exact textual edits and measure it (sizes and exactness only; the text is never printed).
// usage: node lab/variant.mjs <source> <edits.json> [--out file] [--corpus file.jsonl] [--max N] [--fs]
//   edits.json: [[search, replacement], ...]  every search text must occur exactly once (in the text as edited so far)
import { readFileSync, writeFileSync } from 'node:fs';
import { brotliBest, pack } from './pack.mjs';
import { loadCorpus, runEntry, score } from './difftest.mjs';

const args = process.argv.slice(2);
const opt = (name) => (args.includes(name) ? args[args.indexOf(name) + 1] : null);
let src = readFileSync(args[0], 'utf8').replace(/\n+$/, '');
const baseRaw = Buffer.byteLength(src);
const basePayload = brotliBest(Buffer.from(src)).length;
JSON.parse(readFileSync(args[1], 'utf8')).forEach(([a, b], n) => {
  const count = src.split(a).length - 1;
  if (count !== 1) throw new Error(`edit ${n}: search text found ${count} times`);
  src = src.replace(a, () => b);
});
const raw = Buffer.byteLength(src);
const payload = brotliBest(Buffer.from(src)).length;
const line = { raw, raw_diff: raw - baseRaw, payload, payload_diff: payload - basePayload };
if (args.includes('--fs')) line.packed_fs = pack(src, { fs: true }).length;
const corpus = opt('--corpus');
if (corpus) {
  const insts = loadCorpus(corpus, Number(opt('--max') ?? 1000));
  const res = runEntry(src, insts);
  const s = score(insts, res);
  line.workbooks = insts.length;
  line.exact = s.pass;
  if (res.error) line.error = String(res.error).slice(0, 80);
}
console.log(JSON.stringify(line));
if (opt('--out')) writeFileSync(opt('--out'), src + '\n');
