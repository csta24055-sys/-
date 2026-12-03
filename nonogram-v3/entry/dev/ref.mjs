// Readable reference solver (development only, not the shipped entry): two-replica divide-and-concur with a
// reflect-project (RRR) update and an exact min-plus line projection. Work is counted in iterations, never the clock.
//   node ref.mjs <inputDir> <outputDir> [beta=0.5] [iters=20000] [seed=1]
import { mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
const [IN, OUT, ...kv] = process.argv.slice(2);
const opt = Object.fromEntries(kv.map((s) => s.split('=')));
const BETA = +(opt.beta ?? 0.5), ITERS = +(opt.iters ?? 20000), SEED = +(opt.seed ?? 1);

// Best legal arrangement of clue c on a line with fill costs d: gap ("slack") DP over (block j, extra shift g).
// C[j][g] = cost of block j at start base_j+g plus the best of blocks <j with shift <= g. O(k*slack) states.
const Cc = new Float64Array(40 * 80), Ag = new Int32Array(40 * 80), S = new Float64Array(80), Bs = new Int32Array(40);
function project(d, L, c, out) {
  const k = c.length; out.fill(0, 0, L); if (!k) return;
  let need = k - 1; for (let j = 0; j < k; j++) need += c[j];
  const G1 = L - need + 1; S[0] = 0; for (let i = 0; i < L; i++) S[i + 1] = S[i] + d[i];
  let base = 0;
  for (let j = 0; j < k; j++) {
    const b = c[j], o = j * G1, p = o - G1; let m = j ? 1e30 : 0, am = 0; Bs[j] = base;
    for (let g = 0; g < G1; g++) {
      if (j && Cc[p + g] < m) { m = Cc[p + g]; am = g; }
      Ag[o + g] = am; Cc[o + g] = m + (S[base + g + b] - S[base + g]);
    }
    base += b + 1;
  }
  let g = 0, m = 1e30; for (let t = 0, o = (k - 1) * G1; t < G1; t++) if (Cc[o + t] < m) { m = Cc[o + t]; g = t; }
  for (let j = k - 1; j >= 0; j--) { out.fill(1, Bs[j] + g, Bs[j] + g + c[j]); g = Ag[j * G1 + g]; }
}
function clueOf(g, n, at) { const r = []; let run = 0; for (let t = 0; t < n; t++) { if (g[at(t)]) run++; else if (run) { r.push(run); run = 0; } } if (run) r.push(run); return r; }
const same = (a, b) => a.length === b.length && a.every((v, i) => v === b[i]);

function solve(W, H, rows, cols) {
  const N = W * H, x = new Float64Array(N), y = new Float64Array(N), ar = new Uint8Array(N), ac = new Uint8Array(N);
  const d = new Float64Array(80), o = new Uint8Array(80);
  let s = (SEED * 2654435761 + W * 131 + H) >>> 0;
  const rnd = () => { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; };
  for (let i = 0; i < N; i++) x[i] = y[i] = rnd();
  for (let it = 1; it <= ITERS; it++) {
    for (let r = 0; r < H; r++) { for (let t = 0; t < W; t++) d[t] = 1 - 2 * x[r * W + t]; project(d, W, rows[r], o); for (let t = 0; t < W; t++) ar[r * W + t] = o[t]; }
    for (let c = 0; c < W; c++) { for (let t = 0; t < H; t++) d[t] = 1 - 2 * y[t * W + c]; project(d, H, cols[c], o); for (let t = 0; t < H; t++) ac[t * W + c] = o[t]; }
    let ok = true;                                            // ar satisfies every row; check the columns
    for (let c = 0; c < W && ok; c++) ok = same(clueOf(ar, H, (t) => t * W + c), cols[c]);
    if (ok) return { grid: ar, it };
    for (let i = 0; i < N; i++) { const m = ((2 * ar[i] - x[i]) + (2 * ac[i] - y[i])) / 2; x[i] += BETA * (m - ar[i]); y[i] += BETA * (m - ac[i]); }
  }
  return { grid: ar, it: -1 };
}
let total = 0;
for (const id of readdirSync(IN).sort()) {
  const lines = readFileSync(join(IN, id, 'puzzle.txt'), 'utf8').trim().split('\n');
  const [W, H] = lines[0].split(' ').map(Number);
  const clue = (l) => l.trim().split(' ').map(Number).filter((v) => v > 0);
  const rows = lines.slice(1, 1 + H).map(clue), cols = lines.slice(1 + H, 1 + H + W).map(clue);
  const t0 = performance.now(), r = solve(W, H, rows, cols), ms = performance.now() - t0; total += ms;
  let text = ''; for (let yy = 0; yy < H; yy++) { for (let xx = 0; xx < W; xx++) text += r.grid[yy * W + xx] ? '#' : '.'; text += '\n'; }
  mkdirSync(join(OUT, id), { recursive: true }); writeFileSync(join(OUT, id, 'solution.txt'), text);
  console.error(`${id} ${W}x${H} it=${r.it} ${ms.toFixed(0)}ms`);
}
console.error(`total ${(total / 1000).toFixed(1)}s`);
