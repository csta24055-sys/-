#!/usr/bin/env node
// LAB: pack a readable entry source into a self-extracting main.ts (a JS stub that Brotli-decompresses its own tail).
// The tail is raw Brotli bytes kept inside a block comment, so the packed file is still one JavaScript program:
//   eval(""+require("zlib").brotliDecompressSync(require("fs").readFileSync(__filename).slice(N,-2)))/*<brotli>*/
// The packer tries Brotli parameter sets and keeps the smallest stream that holds no "*/".
// usage: node lab/pack.mjs <source.js> [--out main.ts] [--quiet] [--stub-fs] [--keep-tail]
import { readFileSync, writeFileSync } from 'node:fs';
import zlib from 'node:zlib';

const C = zlib.constants;

export function brotliBest(buf) {
  let best = null;
  for (const mode of [C.BROTLI_MODE_TEXT, C.BROTLI_MODE_GENERIC, C.BROTLI_MODE_FONT]) {
    for (let lgwin = 10; lgwin <= 24; lgwin += 1) {
      for (const lgblock of [0, 16, 18]) {
        const out = zlib.brotliCompressSync(buf, {
          params: { [C.BROTLI_PARAM_MODE]: mode, [C.BROTLI_PARAM_QUALITY]: 11, [C.BROTLI_PARAM_LGWIN]: lgwin, [C.BROTLI_PARAM_LGBLOCK]: lgblock, [C.BROTLI_PARAM_SIZE_HINT]: buf.length },
        });
        if (out.includes('*/')) continue;
        if (best === null || out.length < best.length) best = out;
      }
    }
  }
  return best;
}

// opts.fs: the stub keeps require("fs") in f, and the source's own first line f=require('fs') is dropped.
// opts.tail: the stub slices only the front; the decoder is left to ignore the two bytes of the closing "*/"
//            (Node 22.23's brotliDecompressSync does; an older decoder may not, so this is an option, not the default).
export function stubFor(tailLength, opts = {}) {
  // N is the stub's own length plus the 2 bytes of "/*"; it depends on its own digit count.
  for (let digits = 2; digits <= 4; digits++) {
    const mk = (n) => `eval(""+require("zlib").brotliDecompressSync(${opts.fs ? '(f=require("fs"))' : 'require("fs")'}.readFileSync(__filename).slice(${n}${opts.tail ? '' : ',-2'})))/*`;
    const n = mk('9'.repeat(digits)).length;
    if (String(n).length === digits) return mk(n);
  }
  throw new Error('no stub');
}

export function pack(source, opts = {}) {
  if (opts.fs) {
    if (!source.startsWith("f=require('fs')\n")) throw new Error("--stub-fs needs a source whose first line is f=require('fs')");
    source = source.slice(16);
  }
  const body = brotliBest(Buffer.from(source, 'utf8'));
  if (body === null) throw new Error('every Brotli stream held "*/"');
  const stub = stubFor(body.length, opts);
  return Buffer.concat([Buffer.from(stub, 'latin1'), body, Buffer.from('*/', 'latin1')]);
}

if (process.argv[1] && process.argv[1].endsWith('pack.mjs')) {
  const args = process.argv.slice(2);
  const src = readFileSync(args[0], 'utf8').replace(/\n+$/, '');
  const packed = pack(src, { fs: args.includes('--stub-fs'), tail: args.includes('--keep-tail') });
  const outAt = args.indexOf('--out');
  if (outAt >= 0) writeFileSync(args[outAt + 1], packed);
  if (!args.includes('--quiet')) console.log(`raw ${Buffer.byteLength(src)} B -> packed ${packed.length} B (entry size with path "main.ts": ${packed.length + 7})`);
}
