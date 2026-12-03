#!/usr/bin/env node
// LAB: build the sidecar payload (raw Brotli of a readable source, its first line f=require('fs') dropped: the loader sets f).
// usage: node lab/sidecar.mjs <source.js> [--out file]   prints payload bytes and contest size with the given loader length
import { readFileSync, writeFileSync } from 'node:fs';
import zlib from 'node:zlib';
const C = zlib.constants;
export function best(buf) {
  let b = null, p;
  for (const mode of [0, 1, 2]) for (let w = 10; w <= 24; w++) for (const lb of [0, 16, 17, 18, 19, 20, 21, 22, 23, 24]) {
    const o = zlib.brotliCompressSync(buf, { params: { [C.BROTLI_PARAM_MODE]: mode, [C.BROTLI_PARAM_QUALITY]: 11, [C.BROTLI_PARAM_LGWIN]: w, [C.BROTLI_PARAM_LGBLOCK]: lb, [C.BROTLI_PARAM_SIZE_HINT]: buf.length } });
    if (!b || o.length < b.length) { b = o; p = [mode, w, lb]; }
  }
  return [b, p];
}
if (process.argv[1].endsWith('sidecar.mjs')) {
  const a = process.argv.slice(2);
  let s = readFileSync(a[0], 'utf8').replace(/\n+$/, '');
  if (!s.startsWith("f=require('fs')\n")) throw new Error("source must start with f=require('fs')");
  const [b, p] = best(Buffer.from(s.slice(16)));
  const o = a.indexOf('--out'); if (o >= 0) writeFileSync(a[o + 1], b);
  const li = a.indexOf("--loader"), L = li >= 0 ? +a[li + 1] : 93;
  console.log(JSON.stringify({ raw: Buffer.byteLength(s), payload: b.length, params: p, contest_with_loader: L + 7 + b.length + 1 }));
}
