#!/usr/bin/env node
// LAB: try builder configurations on a corpus. usage: node lab/try.mjs <corpus.jsonl> <max> '<json>' ['<json>' ...]
import { build } from './build.mjs';
import { pack } from './pack.mjs';
import { loadCorpus, runEntry, score, diffCells } from './difftest.mjs';
const [file, max, ...cfgs] = process.argv.slice(2);
const insts = loadCorpus(file, Number(max));
for (const text of cfgs) {
  let line = text.padEnd(46);
  try {
    const src = build(JSON.parse(text));
    const run = runEntry(src, insts);
    const s = score(insts, run);
    line += ` raw ${Buffer.byteLength(src)} packed ${pack(src).length} exact ${s.pass}/${s.total} ${Math.round(run.ms)}ms` + (run.error ? ' ERROR ' + String(run.error).slice(0, 90) : '');
    if (process.env.SHOW && s.fails.length) for (const d of diffCells(insts[s.fails[0].n], s.fails[0].out).slice(0, Number(process.env.SHOW))) line += `\n     ${d.ref} ${d.formula}  want ${d.want}  got ${d.got}`;
  } catch (e) {
    line += ' BUILD ' + String(e.message).slice(0, 120);
  }
  console.log(line);
}
