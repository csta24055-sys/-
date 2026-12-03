// Nonogram solver entry (readable, robustness-first version).
// Two-replica divide-and-concur: x is the copy handed to the column constraints, y the copy handed to the row
// constraints. Each sweep takes a = P_rows(y), c = P_cols(x) (exact nearest legal line, by a gap DP) and moves
//   mean m=(x+y)/2 by ALPHA*((a+c)/2 - m)   and   difference e=(x-y)/2 by GAMMA*(a-c)/2.
// Work is budgeted by a deterministic operation count shared by the whole set, never by the clock, so two runs
// write identical bytes. Plain JavaScript on purpose (Node 22 runs it as main.ts unchanged).
const fs = require('fs');
const P = { alpha: 0.5, gamma: 0.75, budget: 3e9, restart: 4000, grow: 2, seed: 1 };
const IN = process.env.MAKEFUN_INPUT_DIR || '/input', OUT = process.env.MAKEFUN_OUTPUT_DIR || '/output';

const MAXL = 128, best = new Float64Array(MAXL * MAXL), pre = new Float64Array(MAXL + 1);
// Best legal placement of `clue` on the line v[off + t*step], t < L, maximising the sum of v over filled cells
// (every legal placement fills the same number of cells, so this is the nearest legal line in squared distance).
// State (block j, extra shift g): block j starts at base_j + g; shifts are non-decreasing in j.
// best[j][g] = best total of blocks 0..j with block j shifted by at most g (a running maximum over g), so the
// placement is read back by walking g down while the value does not change. Writes 0/1 to out.
function project(v, off, step, L, clue, out) {
  const k = clue.length;
  for (let t = 0, i = off; t < L; t++, i += step) { out[i] = 0; pre[t + 1] = pre[t] + v[i]; }
  if (!k) return 0;
  let need = k - 1; for (let j = 0; j < k; j++) need += clue[j];
  const G = L - need + 1, b0 = clue[0];
  let m = -1e300;
  for (let g = 0; g < G; g++) { const u = pre[g + b0] - pre[g]; if (u > m) m = u; best[g] = m; }
  for (let j = 1, base = b0 + 1, o = G; j < k; base += clue[j++] + 1, o += G) {
    const hi = base + clue[j]; m = -1e300;
    for (let g = 0; g < G; g++) { const u = best[o - G + g] + pre[hi + g] - pre[base + g]; if (u > m) m = u; best[o + g] = m; }
  }
  for (let j = k - 1, g = G - 1, base = need - clue[k - 1], o = j * G; j >= 0; j--, o -= G) {
    while (g && best[o + g] === best[o + g - 1]) g--;
    for (let t = base + g, e = t + clue[j], i = off + t * step; t < e; t++, i += step) out[i] = 1;
    if (j) base -= clue[j - 1] + 1;
  }
  return k * G;
}

// Does the 0/1 grid g (already legal on every row) also match every column clue?
function colsOk(g, W, H, cols) {
  for (let q = 0; q < W; q++) {
    const cl = cols[q]; let j = 0, run = 0;
    for (let t = 0, i = q; t <= H; t++, i += W) {
      if (t < H && g[i]) run++;
      else if (run) { if (cl[j++] !== run) return false; run = 0; }
    }
    if (j !== cl.length) return false;
  }
  return true;
}

let work = 0;
function solve(W, H, rows, cols, id) {
  const N = W * H, x = new Float64Array(N), y = new Float64Array(N), a = new Uint8Array(N), c = new Uint8Array(N);
  const ka = (P.alpha + P.gamma) / 2, kc = (P.alpha - P.gamma) / 2;
  let s = (P.seed * 2654435761 + id * 40503 + W * 131 + H) >>> 0;
  const rnd = () => { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; };
  // Restart from a fresh random point after `restart` sweeps; each later attempt lasts `grow` times longer, so a
  // slow-but-converging puzzle is never cut short for good while a trapped trajectory is abandoned.
  let span = P.restart, next = 0;
  for (let it = 0; ; it++) {
    if (it === next) { for (let i = 0; i < N; i++) x[i] = y[i] = rnd(); next = span ? it + span : -1; span *= P.grow; }
    for (let r = 0; r < H; r++) work += project(y, r * W, 1, W, rows[r], a);
    for (let q = 0; q < W; q++) work += project(x, q, W, H, cols[q], c);
    work += 3 * N;
    // a is legal on every row; it need not equal c when the puzzle has several solutions, so test it directly.
    const ok = colsOk(a, W, H, cols);
    if (ok || work > P.budget) return { grid: a, it, ok };
    for (let i = 0; i < N; i++) {
      const m = (x[i] + y[i]) / 2, A = a[i], C = c[i];
      x[i] += ka * A + kc * C - P.alpha * m; y[i] += ka * C + kc * A - P.alpha * m;
    }
  }
}

for (const name of fs.readdirSync(IN).sort()) {
  const lines = fs.readFileSync(IN + '/' + name + '/puzzle.txt', 'utf8').split('\n');
  const [W, H] = lines[0].split(' ').map(Number);
  const clue = (l) => l.split(' ').map(Number).filter((n) => n > 0);
  const rows = lines.slice(1, 1 + H).map(clue), cols = lines.slice(1 + H, 1 + H + W).map(clue);
  const r = solve(W, H, rows, cols, +name.replace(/\D/g, '') || 0);
  let text = '';
  for (let i = 0; i < W * H; i++) text += (r.grid[i] ? '#' : '.') + ((i + 1) % W ? '' : '\n');
  fs.mkdirSync(OUT + '/' + name, { recursive: true });
  fs.writeFileSync(OUT + '/' + name + '/solution.txt', text);
  if (process.env.MAKEFUN_TRACE) console.error(name, W + 'x' + H, r.ok ? 'ok' : 'FAIL', 'it=' + r.it, 'work=' + work);
}
