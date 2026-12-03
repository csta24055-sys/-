#!/usr/bin/env node
// LAB puzzle-set generator. Uses the OFFICIAL kit generator modules (not copied; path via KIT env) with LAB-only
// seeds (sha256 of "nonogram-lab/<split>/<n>"), never the scored drand round. Besides the official puzzle.txt files it
// writes a compact bundle (clues + planted grid) for the C++ LAB engine. The planted grid is a DIAGNOSTIC ORACLE ONLY.
//   KIT=<kit dir> node lab/gen.mjs <split> <from> <to> <outdir> [geo=0|1|2|3]
// geo: 0 official distribution (asserted byte-identical to the kit's generate()); 1 small-slack (density +0.15);
//      2 left-right symmetric planted grid; 3 run-lengthened Markov planting (density x block-length stress).
import { createHash } from 'node:crypto';
import { mkdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
const KIT = process.env.KIT; if (!KIT) throw new Error('set KIT=<unpacked kit dir>');
const G = join(KIT, 'program/generator');
const { streamFor } = await import(join(G, 'rng.ts'));
const { generate, TIERS, ATTEMPTS, puzzleText } = await import(join(G, 'subject/generate.mjs'));
const { cluesOf, EMPTY, FILLED, lineSolve, makePuzzle } = await import(join(G, 'subject/nonogram.mjs'));
const [split, from, to, out, geoArg] = process.argv.slice(2);
const geo = Number((geoArg ?? 'geo=0').split('=')[1]);
const seedOf = (n) => createHash('sha256').update(`nonogram-lab/${split}/${n}`).digest('hex');

function plant(rng, index) {            // mirrors generate(); returns planted cells too
  const tier = TIERS[index];
  let last = null;
  for (let attempt = 0; attempt < ATTEMPTS; attempt++) {
    const width = rng.int(tier.side[0], tier.side[1]);
    const height = rng.int(tier.side[0], tier.side[1]);
    let density = tier.density[0] + (tier.density[1] - tier.density[0]) * rng.float();
    if (geo === 1) density += 0.15;
    const cells = new Int8Array(width * height);
    if (geo === 3) {                     // Markov rows: P(fill|prev fill)=0.8, stationary density kept
      const stay = 0.8, enter = density * (1 - stay) / (1 - density);
      for (let i = 0; i < cells.length; i++) {
        const prev = i % width ? cells[i - 1] === FILLED : rng.chance(density);
        cells[i] = rng.chance(prev ? stay : enter) ? FILLED : EMPTY;
      }
    } else for (let i = 0; i < cells.length; i++) cells[i] = rng.chance(density) ? FILLED : EMPTY;
    if (geo === 2) for (let y = 0; y < height; y++) for (let x = 0; x < width >> 1; x++) cells[y * width + width - 1 - x] = cells[y * width + x];
    const { rows, cols } = cluesOf(cells, width, height);
    const puzzle = makePuzzle(width, height, rows, cols);
    last = { puzzle, cells, attempt, lineSolvable: true };
    if (lineSolve(puzzle, new Int8Array(width * height)).status === 'solved') continue;
    last.lineSolvable = false;
    return last;
  }
  if (geo === 0) throw new Error('no grid');
  return last;                           // off-distribution geometries may keep a line-solvable grid (flagged)
}
let bundle = '';
for (let n = Number(from); n <= Number(to); n++) {
  const seed = seedOf(n), sid = String(n).padStart(4, '0');
  for (let k = 0; k < 10; k++) {
    const id = 'i' + String(k + 1).padStart(3, '0');
    const p = plant(streamFor(seed, 'instance', k), k);
    const text = puzzleText(p.puzzle);
    if (geo === 0) {
      const off = generate(streamFor(seed, 'instance', k), k).files['puzzle.txt'];
      if (off !== text) throw new Error('mirror of generate() diverged from the kit');
    }
    mkdirSync(join(out, 'sets', sid, id), { recursive: true });
    writeFileSync(join(out, 'sets', sid, id, 'puzzle.txt'), text);
    const { width: W, height: H } = p.puzzle;
    let g = '';
    for (let y = 0; y < H; y++) { for (let x = 0; x < W; x++) g += p.cells[y * W + x] === FILLED ? '#' : '.'; g += '\n'; }
    bundle += `P ${sid} ${k + 1} ${W} ${H} ${p.lineSolvable ? 1 : 0}\n` + text.split('\n').slice(1).join('\n') + g;
  }
}
writeFileSync(join(out, 'bundle.txt'), bundle);
console.log(`${split} ${from}..${to} geo=${geo} -> ${out}`);
