// Brute-force oracle tests for the line kernels of engine.cpp (small lines, exhaustive arrangements).
#define main engine_main
#include "engine.cpp"
#undef main
static void enumArr(int L, const vector<int>& c, int j, int pos, vector<uint8_t>& cur, vector<vector<uint8_t>>& all) {
  if (j == (int)c.size()) { all.push_back(cur); return; }
  for (int s = pos; s + c[j] <= L; s++) { for (int t = s; t < s + c[j]; t++) cur[t] = 1; enumArr(L, c, j + 1, s + c[j] + 1, cur, all); for (int t = s; t < s + c[j]; t++) cur[t] = 0; }
}
int main() {
  mt19937 rng(12345); Vit<double> vit; Marg<double> mg; Exact ex; long nv = 0, nm = 0, ne = 0, tie = 0, fpdiff = 0;
  for (int iter = 0; iter < 60000; iter++) {
    int L = 1 + rng() % 16; vector<int> c; int used = 0;
    while (true) { int b = 1 + rng() % 5; if (used + b + (c.empty() ? 0 : 1) > L || rng() % 4 == 0) break; used += b + (c.empty() ? 0 : 1); c.push_back(b); }
    vector<vector<uint8_t>> all; vector<uint8_t> cur(L, 0); enumArr(L, c, 0, 0, cur, all);
    // (1) Viterbi: dyadic costs (exact arithmetic) => all 4 representations must return the identical pattern and the brute-force optimum
    bool dyadic = iter % 2 == 0; vector<double> d(L);
    for (auto& v : d) v = dyadic ? ((int)(rng() % 9) - 4) / 8.0 : (rng() % 100000) / 50000.0 - 1 + 1e-13 * (rng() % 1000);
    double best = 1e18; int nbest = 0;
    for (auto& a : all) { double s = 0; for (int t = 0; t < L; t++) if (a[t]) s += d[t]; if (s < best - 1e-12) { best = s; nbest = 1; } else if (fabs(s - best) <= 1e-12) nbest++; }
    uint8_t o[4][32];
    for (int rep = 0; rep < 4; rep++) { vit.run(rep, d.data(), L, c, o[rep]); double s = 0; for (int t = 0; t < L; t++) if (o[rep][t]) s += d[t];
      vector<uint8_t> pat(o[rep], o[rep] + L); if (find(all.begin(), all.end(), pat) == all.end()) { printf("FAIL illegal rep %d\n", rep); return 1; }
      if (fabs(s - best) > 1e-9) { printf("FAIL cost rep %d %g vs %g\n", rep, s, best); return 1; } }
    if (nbest > 1) tie++;
    for (int rep = 1; rep < 4; rep++) if (memcmp(o[0], o[rep], L)) { if (dyadic) { printf("FAIL tie-break rep %d differs under exact arithmetic\n", rep); return 1; } fpdiff++; }
    nv++;
    // (2) marginals vs enumeration
    vector<double> p(L), q(L), ref(L, 0); for (auto& v : p) { int r = rng() % 10; v = r == 0 ? 0 : r == 1 ? 1 : 0.05 + 0.9 * (rng() % 1000) / 1000.0; }
    double Z = 0; for (auto& a : all) { double w = 1; for (int t = 0; t < L; t++) w *= a[t] ? p[t] : 1 - p[t]; Z += w; for (int t = 0; t < L; t++) if (a[t]) ref[t] += w; }
    bool ok = mg.run(p.data(), L, c, q.data());
    if (ok != (Z > 0)) { printf("FAIL marg feasibility\n"); return 1; }
    if (ok) for (int t = 0; t < L; t++) if (fabs(q[t] - ref[t] / Z) > 1e-9) { printf("FAIL marg %g vs %g\n", q[t], ref[t] / Z); return 1; }
    nm++;
    // (3) exact tri-state solver vs enumeration
    vector<int8_t> a(L), out(L); for (auto& v : a) { int r = rng() % 6; v = r == 0 ? 1 : r == 1 ? 2 : 0; }
    vector<int> can1(L, 0), can0(L, 0); int feas = 0;
    for (auto& arr : all) { bool m = true; for (int t = 0; t < L; t++) if ((a[t] == 1 && !arr[t]) || (a[t] == 2 && arr[t])) m = false; if (m) { feas++; for (int t = 0; t < L; t++) (arr[t] ? can1 : can0)[t] = 1; } }
    bool r = ex.run(a.data(), L, c, out.data());
    if (r != (feas > 0)) { printf("FAIL exact feasibility\n"); return 1; }
    if (r) for (int t = 0; t < L; t++) { int want = can1[t] && can0[t] ? 0 : can1[t] ? 1 : 2; if (out[t] != want) { printf("FAIL exact cell\n"); return 1; } }
    ne++;
  }
  printf("OK viterbi=%ld (ties=%ld, float-only pattern diffs between representations=%ld) marginals=%ld exact=%ld\n", nv, tie, fpdiff, nm, ne);
}
