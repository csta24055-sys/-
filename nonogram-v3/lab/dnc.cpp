// LAB deep-series apparatus for the two-replica family (W3/W4): pure iteration, no exact propagation, so that a
// winning rule transfers 1:1 to a tiny Node entry. State: x (row replica), y (column replica); m=(x+y)/2, e=(x-y)/2.
//   a = P_rows(y), c = P_cols(x)                       (hard min-plus projection, or marginals at temperature T)
//   m += alpha*((a+c)/2 - m),  e += gamma*(a-c)/2      (alpha=gamma=beta is the reflect-project RRR update)
// Switches: gs (0 Jacobi, 1 rows then columns with fresh x, 2 alternate order), mom (heavy ball), leak (dual decay),
// init (0 neutral, 1 seeded random, 2 clue density), T (0 hard; >0 sum-product marginals), kick (re-seed when stagnant).
//   dnc <bundle> [k=v ...]   -> "D sid idx W H solved iters ms"
#define main engine_main
#include "engine.cpp"
#undef main
int main(int argc, char** argv) {
  double alpha = 0.5, gamma = -1, mom = 0, leak = 0, T = 0, nz = 0; int gs = 0, init = 1, seed = 1, iters = 20000, kick = 0, quiet = 0, wr = 0;
  for (int i = 2; i < argc; i++) { string a = argv[i]; auto e = a.find('='); string k = a.substr(0, e); double v = stod(a.substr(e + 1));
    if (k == "alpha" || k == "beta") alpha = v; else if (k == "gamma") gamma = v; else if (k == "mom") mom = v; else if (k == "leak") leak = v; else if (k == "T") T = v;
    else if (k == "gs") gs = v; else if (k == "init") init = v; else if (k == "seed") seed = v; else if (k == "iters") iters = v; else if (k == "kick") kick = v;
    else if (k == "noise") nz = v; else if (k == "quiet") quiet = v; else if (k == "wr") wr = v; else { fprintf(stderr, "unknown %s\n", k.c_str()); return 2; } }
  if (gamma < 0) gamma = alpha;
  ifstream in(argv[1]); string tok; vector<Puzzle> ps;
  while (in >> tok) { Puzzle p; in >> p.sid >> p.idx >> p.W >> p.H >> p.ls; string line; getline(in, line);
    for (int l = 0; l < p.W + p.H; l++) { getline(in, line); istringstream ss(line); vector<int> cl; int v; while (ss >> v) if (v) cl.push_back(v); p.clue.push_back(cl); }
    for (int r = 0; r < p.H; r++) getline(in, line);
    ps.push_back(p); }
  Vit<double> vit; Marg<double> mg; int solvedN = 0; vector<int> its; double totms = 0;
  for (auto& P : ps) { int W = P.W, H = P.H, N = W * H; auto t0 = chrono::steady_clock::now();
    vector<double> x(N), y(N), a(N, 0), c(N, 0), px(N), py(N), vx(N, 0), vy(N, 0); double d[128], q[128], pp[128]; uint8_t o[128];
    uint64_t rs = 0x9E3779B97F4A7C15ULL * (seed + 1) ^ (uint64_t)(W * 131 + H) * 0xBF58476D1CE4E5B9ULL;
    auto rnd = [&]() { rs += 0x9E3779B97F4A7C15ULL; uint64_t z = rs; z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL; z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL; return ((z ^ (z >> 31)) >> 11) * (1.0 / 9007199254740992.0); };
    vector<double> rf(H, 0), cf(W, 0); for (int r = 0; r < H; r++) for (int b : P.clue[r]) rf[r] += (double)b / W; for (int k = 0; k < W; k++) for (int b : P.clue[H + k]) cf[k] += (double)b / H;
    auto initState = [&]() { for (int i = 0; i < N; i++) { double v = init == 0 ? 0.5 : init == 1 ? rnd() : (rf[i / W] + cf[i % W]) / 2; x[i] = y[i] = v; } };
    initState();
    auto rows = [&]() { for (int r = 0; r < H; r++) { for (int t = 0; t < W; t++) d[t] = -y[r * W + t];
        if (T > 0) { for (int t = 0; t < W; t++) pp[t] = min(max(1 / (1 + exp((0.5 + d[t]) * 2 / T)), 1e-4), 1 - 1e-4); mg.run(pp, W, P.clue[r], q); for (int t = 0; t < W; t++) a[r * W + t] = q[t]; }
        else { vit.run(1, d, W, P.clue[r], o); for (int t = 0; t < W; t++) a[r * W + t] = o[t]; } } };
    auto cols = [&]() { for (int k = 0; k < W; k++) { for (int t = 0; t < H; t++) d[t] = -x[t * W + k];
        if (T > 0) { for (int t = 0; t < H; t++) pp[t] = min(max(1 / (1 + exp((0.5 + d[t]) * 2 / T)), 1e-4), 1 - 1e-4); mg.run(pp, H, P.clue[H + k], q); for (int t = 0; t < H; t++) c[t * W + k] = q[t]; }
        else { vit.run(1, d, H, P.clue[H + k], o); for (int t = 0; t < H; t++) c[t * W + k] = o[t]; } } };
    double ka = (alpha + gamma) / 2, kc = (alpha - gamma) / 2; int it = 0, solved = 0, best = 1 << 30, stag = 0;
    auto upx = [&]() { for (int i = 0; i < N; i++) x[i] += ka * a[i] + kc * c[i] - alpha * (x[i] + y[i]) / 2; };
    auto upy = [&]() { for (int i = 0; i < N; i++) y[i] += ka * c[i] + kc * a[i] - alpha * (x[i] + y[i]) / 2; };
    vector<uint8_t> g(N);
    auto check = [&](const vector<double>& f) {                      // independent of the kernels: recount every clue
      int bad = 0; for (int i = 0; i < N; i++) g[i] = f[i] >= 0.5;
      for (int l = 0; l < W + H; l++) { const auto& cl = P.clue[l]; int L = l < H ? W : H, j = 0, run = 0, k = cl.size(); bool ok = true;
        for (int t = 0; t <= L && ok; t++) { bool f2 = t < L && g[l < H ? l * W + t : t * W + (l - H)]; if (f2) run++; else if (run) { if (j >= k || cl[j] != run) ok = false; j++; run = 0; } }
        bad += !(ok && j == k); }
      return bad; };
    while (it < iters) { it++; px = x; py = y;
      bool rowsFirst = gs != 2 || (it & 1);
      if (gs == 0) { rows(); cols(); for (int i = 0; i < N; i++) { double mm = (x[i] + y[i]) / 2, dx = ka * a[i] + kc * c[i] - alpha * mm, dy = ka * c[i] + kc * a[i] - alpha * mm; x[i] += dx; y[i] += dy; } }
      else if (rowsFirst) { rows(); upx(); cols(); upy(); } else { cols(); upy(); rows(); upx(); }
      if (leak > 0) for (int i = 0; i < N; i++) { double e = (x[i] - y[i]) / 2; x[i] -= leak * e; y[i] += leak * e; }
      if (mom > 0) for (int i = 0; i < N; i++) { double nx = x[i] - px[i], ny = y[i] - py[i]; x[i] += mom * vx[i]; y[i] += mom * vy[i]; vx[i] = nx + mom * vx[i]; vy[i] = ny + mom * vy[i]; }
      if (nz > 0) for (int i = 0; i < N; i++) { x[i] += nz * (rnd() - 0.5); y[i] += nz * (rnd() - 0.5); }
      int bad = min(check(a), check(c)); if (bad == 0) { solved = 1; break; }
      if (bad < best) { best = bad; stag = 0; } else if (kick && ++stag >= kick) { stag = 0; best = 1 << 30; initState(); }
    }
    double ms = chrono::duration<double, milli>(chrono::steady_clock::now() - t0).count(); totms += ms; solvedN += solved; its.push_back(solved ? it : INT_MAX);
    if (!quiet) printf("D %s %d %d %d %d %d %.0f\n", P.sid.c_str(), P.idx, W, H, solved, it, ms);
  }
  sort(its.begin(), its.end()); auto qv = [&](double f) { int v = its[min((size_t)(f * its.size()), its.size() - 1)]; return v == INT_MAX ? -1 : v; };
  printf("SUM solved %d/%zu q25 %d q50 %d q75 %d q90 %d max %d cpu %.0fs\n", solvedN, ps.size(), qv(.25), qv(.5), qv(.75), qv(.9), qv(1), totms / 1000);
}
