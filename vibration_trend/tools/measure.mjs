// Official size model wrapper: node tools/measure.mjs <dir> [--json]
// Weighs every regular file under <dir> (excluding .git) with make.fun's published size model
// (tools/size-model.ts, copied unmodified from the kit's harness source, SIZE_MODEL_VERSION 1).
import fs from 'node:fs';
import path from 'node:path';
import { compressedSizeMilli } from './size-model.ts';
function walk(dir, base, out) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (e.name === '.git') continue;
    const p = path.join(dir, e.name);
    if (e.isDirectory()) walk(p, base, out);
    else out.push({ path: path.relative(base, p).split(path.sep).join('/'), bytes: new Uint8Array(fs.readFileSync(p)) });
  }
  return out;
}
export function weighDir(dir) { return compressedSizeMilli(walk(dir, dir, [])) / 1000; }
export function weighFiles(files) { return compressedSizeMilli(files.map(f => ({ path: f.path, bytes: new Uint8Array(Buffer.from(f.text)) }))) / 1000; }
if (process.argv[1] && process.argv[1].endsWith('measure.mjs')) {
  for (const d of process.argv.slice(2)) console.log(weighDir(d).toFixed(3), d);
}
