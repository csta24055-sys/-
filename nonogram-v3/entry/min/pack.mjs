#!/usr/bin/env node
// Pack a golfed source into a self-extracting main.ts and report every variant's size (contest size = bytes + 7 for
// the path "main.ts"). The stub reads its own file, skips the stub bytes and evals the decompressed payload, which
// sits in a comment so the parser never sees it: after `//` when it has no line terminator byte (rare), otherwise
// inside `/*...*/` (2 bytes more; the decompressors ignore the trailing `*/`; a payload containing `*/` is rejected).
//   node entry/min/pack.mjs <src.js> <out main.ts>
// The payload runs inside the stub's scope with `f` = require("fs") already bound, so a leading `f=require('fs')`
// line in the source is dropped before packing.
import zlib from 'node:zlib';
import { readFileSync, writeFileSync } from 'node:fs';
const [srcPath, outPath] = process.argv.slice(2);
const raw = readFileSync(srcPath, 'utf8').replace(/\n$/, '');
const body = raw.replace(/^f=require\('fs'\)\n/, '');
const stub = (fn, k, open) => `eval?.(""+require("zlib").${fn}((f=require("fs")).readFileSync(__filename).subarray(${k})))${open}`;
const badLine = (b) => b.includes(10) || b.includes(13) || b.includes(Buffer.from([0xe2, 0x80, 0xa8])) || b.includes(Buffer.from([0xe2, 0x80, 0xa9]));
const cands = [{ name: 'raw', buf: Buffer.from(raw) }];
const add = (name, fn, payload) => {
  for (const [open, close] of [['//', ''], ['/*', '*/']]) {
    let k = 90, s; do { s = stub(fn, k, open); if (Buffer.byteLength(s) === k) break; k = Buffer.byteLength(s); } while (true);
    if (open === '//' ? badLine(payload) : payload.includes('*/')) { cands.push({ name: name + ' (rejected)', buf: null }); continue; }
    cands.push({ name: name + ' ' + open, buf: Buffer.concat([Buffer.from(s), payload, Buffer.from(close)]) });
  }
};
// Trailing spaces/semicolons change the payload bytes without changing the program: used to dodge line terminators.
for (const pad of ['', ' ', ';', '  ', ' ;', ';;', '   ']) {
  const text = Buffer.from(body + pad);
  for (const lgwin of [10, 16, 22]) for (const mode of [0, 1])
    add(`brotli q11 lgwin${lgwin} mode${mode} pad${JSON.stringify(pad)}`, 'brotliDecompressSync', zlib.brotliCompressSync(text, { params: {
      [zlib.constants.BROTLI_PARAM_QUALITY]: 11, [zlib.constants.BROTLI_PARAM_LGWIN]: lgwin, [zlib.constants.BROTLI_PARAM_MODE]: mode, [zlib.constants.BROTLI_PARAM_SIZE_HINT]: text.length } }));
  for (const memLevel of [8, 9]) for (const strategy of [0, 1, 2])
    add(`deflate-raw L9 mem${memLevel} strat${strategy} pad${JSON.stringify(pad)}`, 'inflateRawSync', zlib.deflateRawSync(text, { level: 9, memLevel, strategy }));
}
const ok = cands.filter((c) => c.buf).sort((a, b) => a.buf.length - b.buf.length);
for (const c of ok.slice(0, 6)) console.log(String(c.buf.length + 7).padStart(5), 'B', c.name);
console.log(`rejected variants: ${cands.filter((c) => !c.buf).length}; raw source ${Buffer.byteLength(raw) + 7} B`);
writeFileSync(outPath, ok[0].buf);
console.log(`wrote ${outPath}: ${ok[0].buf.length} bytes (+7 = ${ok[0].buf.length + 7}) using ${ok[0].name}`);
