// LAB world engine for the NONOGRAM study (research only; never shipped in ENTRY).
// One switchable apparatus for the 15 counterfactual axes of WORLD_AXES.json. Each axis level maps to a real code
// path below (see lab/AXIS_IMPL.md for the registry). Axis GEO (input geometry) is chosen by the driver via the bundle.
//   engine <bundle> <15 level digits> [key=value ...]
// Output: one "R ..." line per puzzle. Work is counted in abstract line-ops (L*(k+1) per line operator call), never
// the clock, so every run is deterministic; wall ms is reported only as a measurement.
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
enum { VAR, CPL, LIN, OBJ, RLX, UPD, INF_, INI, SRC, GEO, CON, BUD, RST, PRC, DEC };
struct Cfg {
  int ax[15] = {0};
  double beta = 0.5, T1 = 0.25, Thi = 1.0, Tlo = 0.05, lam = 0.15, softfrac = 0.7, q = 0.1, mu = 1.0, budget = 2e8;
  int period = 200, seed = 1, swap = 0, trace = 0;
  string sol;
};
struct Puzzle { string sid; int idx, W, H, ls; vector<vector<int>> clue; vector<uint8_t> planted; };
struct Res { int solved = 0, relaxed = 0, phase = 0, restarts = 0, bad = -1; double ops = 0, ms = 0; ll iters = 0; vector<uint8_t> grid; };

// ---- exact tri-state line solver (0 unknown, 1 filled, 2 empty) ----
struct Exact {
  vector<int> pe, mark; vector<uint8_t> fe, fb, be, bb;
  bool run(const int8_t* a, int L, const vector<int>& c, int8_t* out) {
    int k = c.size(), W1 = L + 2;
    pe.assign(L + 1, 0); for (int i = 0; i < L; i++) pe[i + 1] = pe[i] + (a[i] == 2);
    fe.assign((k + 2) * W1, 0); fb.assign((k + 2) * W1, 0); be.assign((k + 2) * W1, 0); bb.assign((k + 2) * W1, 0);
    fe[0] = 1;
    for (int j = 0; j <= k; j++) { int b = j ? c[j - 1] : 0;
      for (int i = 1; i <= L; i++) {
        fe[j * W1 + i] = (fe[j * W1 + i - 1] || fb[j * W1 + i - 1]) && a[i - 1] != 1;
        if (j && i >= b) fb[j * W1 + i] = fe[(j - 1) * W1 + i - b] && pe[i] == pe[i - b];
      } }
    if (!fe[k * W1 + L] && !fb[k * W1 + L]) return false;
    be[k * W1 + L] = 1;
    for (int j = k; j >= 0; j--) for (int i = L - 1; i >= 0; i--) {
      if (j < k && i + c[j] <= L) bb[j * W1 + i] = pe[i + c[j]] == pe[i] && be[(j + 1) * W1 + i + c[j]];
      be[j * W1 + i] = (be[j * W1 + i + 1] || bb[j * W1 + i + 1]) && a[i] != 1;
    }
    mark.assign(L + 1, 0);
    for (int j = 0; j < k; j++) { int b = c[j];
      for (int s = 0; s + b <= L; s++) if (fe[j * W1 + s] && pe[s + b] == pe[s] && be[(j + 1) * W1 + s + b]) { mark[s]++; mark[s + b]--; } }
    int run = 0;
    for (int i = 0; i < L; i++) { run += mark[i]; bool f = run > 0, e = false;
      if (a[i] != 1) for (int j = 0; j <= k && !e; j++) e = (fe[j * W1 + i] || fb[j * W1 + i]) && (be[j * W1 + i + 1] || bb[j * W1 + i + 1]);
      if (!f && !e) return false;
      out[i] = f && e ? 0 : f ? 1 : 2; }
    return true;
  }
};

// ---- min-plus best-arrangement kernel in four line representations (axis LIN) ----
// d[i] = cost(fill) - cost(empty). Canonical tie-break in every representation: the last block ends as early as
// possible among optimal arrangements, recursively. rep 0: block DP, block cost by direct summation; 1: gap/slack DP;
// 2: finite automaton (cell-by-cell state machine); 3: block DP with prefix sums.
template <class T> struct Vit {
  vector<T> E, B, S, C, M, cur, nxt; vector<int> arg, pos; vector<uint8_t> bp;
  void run(int rep, const T* d, int L, const vector<int>& c, uint8_t* out) {
    int k = c.size(); fill(out, out + L, 0); if (!k) return;
    if (rep == 1) return gap(d, L, c, out);
    if (rep == 2) return nfa(d, L, c, out);
    const T INF = 1e30; int W1 = L + 1;
    S.resize(L + 1); S[0] = 0; for (int i = 0; i < L; i++) S[i + 1] = S[i] + d[i];
    E.assign((k + 1) * W1, INF); B.assign((k + 1) * W1, INF);
    for (int i = 0; i <= L; i++) E[i] = 0;
    for (int j = 1; j <= k; j++) { int b = c[j - 1]; T *Ej = &E[j * W1], *Bj = &B[j * W1], *Ep = &E[(j - 1) * W1];
      for (int i = 1; i <= L; i++) {
        Ej[i] = min(Ej[i - 1], Bj[i - 1]);
        if (i >= b && Ep[i - b] < INF) { T bc; if (rep == 3) bc = S[i] - S[i - b]; else { bc = 0; for (int t = i - b; t < i; t++) bc += d[t]; } Bj[i] = Ep[i - b] + bc; }
      } }
    int i = L, j = k; bool inE = E[k * W1 + L] <= B[k * W1 + L];
    while (j > 0) {
      if (inE) { inE = E[j * W1 + i - 1] <= B[j * W1 + i - 1]; i--; }
      else { int b = c[j - 1]; for (int t = i - b; t < i; t++) out[t] = 1; i -= b; j--; inE = true; }
    }
  }
  void gap(const T* d, int L, const vector<int>& c, uint8_t* out) {
    int k = c.size(), need = k - 1; for (int b : c) need += b; int sl = L - need, G1 = sl + 1; const T INF = 1e30;
    S.resize(L + 1); S[0] = 0; for (int i = 0; i < L; i++) S[i + 1] = S[i] + d[i];
    C.assign(k * G1, INF); M.assign(k * G1, INF); arg.assign(k * G1, 0);
    int base = 0;
    for (int j = 0; j < k; j++) { int b = c[j];
      for (int g = 0; g <= sl; g++) { int s = base + g; T prev = j ? M[(j - 1) * G1 + g] : (T)0;
        C[j * G1 + g] = prev + (S[s + b] - S[s]);
        if (g == 0 || C[j * G1 + g] < M[j * G1 + g - 1]) { M[j * G1 + g] = C[j * G1 + g]; arg[j * G1 + g] = g; }
        else { M[j * G1 + g] = M[j * G1 + g - 1]; arg[j * G1 + g] = arg[j * G1 + g - 1]; } }
      base += b + 1; }
    int g = sl;
    for (int j = k - 1; j >= 0; j--) { base -= c[j] + 1; g = arg[j * G1 + g]; for (int t = base + g; t < base + g + c[j]; t++) out[t] = 1; }
  }
  void nfa(const T* d, int L, const vector<int>& c, uint8_t* out) {
    int k = c.size(); const T INF = 1e30; pos.resize(k + 1); int Q = 0;
    for (int j = 0; j < k; j++) { pos[j] = Q; Q += 1 + c[j]; } pos[k] = Q++;
    cur.assign(Q, INF); nxt.assign(Q, INF); bp.assign((L + 1) * (k + 1), 0); cur[0] = 0;
    for (int i = 0; i < L; i++) {
      for (int j = 0; j <= k; j++) { T stay = cur[pos[j]], from = j ? cur[pos[j] - 1] : INF;
        if (stay <= from) { nxt[pos[j]] = stay; bp[(i + 1) * (k + 1) + j] = 0; } else { nxt[pos[j]] = from; bp[(i + 1) * (k + 1) + j] = 1; }
        if (j < k) for (int p = 1; p <= c[j]; p++) nxt[pos[j] + p] = cur[pos[j] + p - 1] < INF ? cur[pos[j] + p - 1] + d[i] : INF; }
      swap(cur, nxt); }
    int j = k, p = 0;                                  // state: block j offset p (p=0 is the gap state g_j)
    if (!(cur[pos[k]] <= cur[pos[k] - 1])) { j = k - 1; p = c[k - 1]; }
    for (int i = L; i >= 1; i--) {
      if (p == 0) { out[i - 1] = 0; if (bp[i * (k + 1) + j]) { j--; p = c[j]; } }
      else { out[i - 1] = 1; p--; }
    }
  }
};

// ---- sum-product line marginals (forward-backward over the same block states) ----
template <class T> struct Marg {
  vector<T> E, B, E2, B2, PP, acc, rp; vector<int> Z, rc;
  void fwd(vector<T>& E, vector<T>& B, const T* p, int L, const vector<int>& c) {
    int k = c.size(), W1 = L + 1; PP.resize(L + 1); Z.resize(L + 1); PP[0] = 1; Z[0] = 0;
    for (int i = 0; i < L; i++) { if (p[i] <= 0) { Z[i + 1] = Z[i] + 1; PP[i + 1] = PP[i]; } else { Z[i + 1] = Z[i]; PP[i + 1] = PP[i] * p[i]; } }
    E.assign((k + 1) * W1, 0); B.assign((k + 1) * W1, 0); E[0] = 1;
    for (int j = 0; j <= k; j++) { int b = j ? c[j - 1] : 0;
      for (int i = 1; i <= L; i++) {
        E[j * W1 + i] = (E[j * W1 + i - 1] + B[j * W1 + i - 1]) * (1 - p[i - 1]);
        if (j && i >= b && Z[i] == Z[i - b]) B[j * W1 + i] = E[(j - 1) * W1 + i - b] * (PP[i] / PP[i - b]);
      } }
  }
  bool run(const T* p, int L, const vector<int>& c, T* out) {
    int k = c.size(), W1 = L + 1;
    rp.resize(L); for (int i = 0; i < L; i++) rp[i] = p[L - 1 - i]; rc.assign(c.rbegin(), c.rend());
    fwd(E2, B2, rp.data(), L, rc); fwd(E, B, p, L, c);
    T Zt = E[k * W1 + L] + B[k * W1 + L]; if (!(Zt > 0)) return false;
    acc.assign(L + 1, 0);
    for (int j = 1; j <= k; j++) { int b = c[j - 1];
      for (int s = 0; s + b <= L; s++) if (Z[s + b] == Z[s]) { T w = E[(j - 1) * W1 + s] * (PP[s + b] / PP[s]) * E2[(k - j) * W1 + L - s - b]; acc[s] += w; acc[s + b] -= w; } }
    T run = 0; for (int i = 0; i < L; i++) { run += acc[i]; T v = run / Zt; out[i] = v < 0 ? 0 : v > 1 ? 1 : v; }
    return true;
  }
};

template <class T> struct Solver {
  const Puzzle& P; const Cfg& C; int W, H, N, NL; double ops = 0, budget; bool out = false; uint64_t rs;
  vector<int8_t> G; Exact ex; Vit<T> vit; Marg<T> mg;
  vector<T> x, y, ur, uc, ar, ac, t1, t2, prior, mfield; vector<uint8_t> cand, act, win, live, inq; vector<int> ord, fillc;
  double fullIter = 0, est = 1; ll it = 0, it0 = 0; int restarts = 0, bestBad = 1 << 30, relaxed = 0; vector<uint8_t> bestGrid;
  Solver(const Puzzle& p, const Cfg& c, double bud, int seedAdd) : P(p), C(c), W(p.W), H(p.H), N(p.W * p.H), NL(p.W + p.H), budget(bud) {
    rs = 0x9E3779B97F4A7C15ULL * (C.seed + 1000 * seedAdd + 1) ^ (uint64_t)(W * 131 + H) * 0xBF58476D1CE4E5B9ULL;
    G.assign(N, 0); for (auto* v : {&x, &y, &ur, &uc, &ar, &ac, &t1, &t2, &prior, &mfield}) v->assign(N, 0);
    cand.assign(N, 0); act.assign(NL, 1); win.assign(NL, 1); live.assign(NL, 1); inq.assign(NL, 0); fillc.assign(NL, 0);
    for (int l = 0; l < NL; l++) { for (int b : P.clue[l]) fillc[l] += b; fullIter += len(l) * (P.clue[l].size() + 1.0); }
  }
  inline int len(int l) const { return l < H ? W : H; }
  inline int cid(int l, int t) const { return l < H ? l * W + t : t * W + (l - H); }
  uint64_t rnd() { rs += 0x9E3779B97F4A7C15ULL; uint64_t z = rs; z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL; z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL; return z ^ (z >> 31); }
  double rnd01() { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }
  bool lineOK(const vector<uint8_t>& g, int l) const {
    const auto& c = P.clue[l]; int L = len(l), j = 0, run = 0, k = c.size();
    for (int t = 0; t <= L; t++) { bool f = t < L && g[cid(l, t)]; if (f) run++; else if (run) { if (j >= k || c[j] != run) return false; j++; run = 0; } }
    return j == k;
  }
  int badLines(const vector<uint8_t>& g, bool onlyActive = false) const { int b = 0; for (int l = 0; l < NL; l++) if ((!onlyActive || act[l]) && !lineOK(g, l)) b++; return b; }
  bool propagate(vector<int8_t>& g, vector<int>& q) {
    int8_t a[128], o[128];
    for (int l : q) inq[l] = 1;
    bool ok = true;
    while (!q.empty()) { int l = q.back(); q.pop_back(); inq[l] = 0; if (!ok) continue; int L = len(l);
      for (int t = 0; t < L; t++) a[t] = g[cid(l, t)];
      ops += L * (P.clue[l].size() + 1.0);
      if (!ex.run(a, L, P.clue[l], o)) { ok = false; continue; }
      for (int t = 0; t < L; t++) if (o[t] != a[t]) { g[cid(l, t)] = o[t]; int cl = l < H ? H + t : t; if (!inq[cl]) { inq[cl] = 1; q.push_back(cl); } } }
    return ok;
  }
  bool propagateAll(vector<int8_t>& g) { vector<int> q(NL); iota(q.begin(), q.end(), 0); return propagate(g, q); }
  int unknowns(const vector<int8_t>& g) const { int u = 0; for (auto v : g) u += !v; return u; }
  bool probing() {                                       // INF 3: contradiction information by probing each unknown cell
    for (bool moved = true; moved && ops < budget * 0.3;) { moved = false;
      for (int i = 0; i < N && ops < budget * 0.3; i++) if (!G[i]) {
        vector<int8_t> a = G, b = G; vector<int> q{i / W, H + i % W}; a[i] = 1; bool oa = propagate(a, q);
        q = {i / W, H + i % W}; b[i] = 2; bool ob = propagate(b, q);
        if (!oa && !ob) return false;
        if (!oa) { G = b; moved = true; } else if (!ob) { G = a; moved = true; }
        else for (int c = 0; c < N; c++) if (!G[c] && a[c] && a[c] == b[c]) { G[c] = a[c]; moved = true; } } }
    vector<int8_t> g = G; if (propagateAll(g)) G = g;
    return true;
  }
  bool dfs(vector<int8_t>& g) {                          // SRC 0 / 1: exact depth-first search over propagation
    int cell = -1; T bestc = -1;
    for (int i = 0; i < N; i++) if (!g[i]) { if (C.ax[SRC] != 1) { cell = i; break; } T cf = fabsl((long double)mfield[i] - 0.5L); if (cf > bestc) { bestc = cf; cell = i; } }
    if (cell < 0) return true;
    int first = C.ax[SRC] == 1 ? (mfield[cell] >= 0.5 ? 1 : 2) : 1;
    for (int v : {first, 3 - first}) {
      if (ops > budget) { out = true; return false; }
      vector<int8_t> g2 = g; g2[cell] = v; vector<int> q{cell / W, H + cell % W};
      if (propagate(g2, q) && dfs(g2)) { g = g2; return true; }
      if (out) return false; }
    return false;
  }
  bool repair(vector<uint8_t>& g, double limit) {         // SRC 2 / RST 3: min-conflict line repair
    vector<uint8_t> sat(NL); int nbad = 0; for (int l = 0; l < NL; l++) nbad += !(sat[l] = lineOK(g, l));
    T d[128]; uint8_t o[128]; int ptr = 0;
    while (ops < limit && nbad) {
      ptr = (ptr + 1 + rnd() % NL) % NL; while (sat[ptr]) ptr = (ptr + 1) % NL;
      int l = ptr, L = len(l);
      for (int t = 0; t < L; t++) { int c = cid(l, t), cl = l < H ? H + t : t; T cst = 1 + C.mu * sat[cl] + 1e-3 * rnd01();
        d[t] = G[c] == 1 ? -1e6 : G[c] == 2 ? 1e6 : g[c] ? -cst : cst; }
      ops += L * (P.clue[l].size() + 1.0); vit.run(3, d, L, P.clue[l], o);
      for (int t = 0; t < L; t++) { int c = cid(l, t); if (o[t] != g[c]) { g[c] = o[t]; int cl = l < H ? H + t : t; bool s = lineOK(g, cl); nbad += sat[cl] - s; sat[cl] = s; } }
      nbad -= !sat[l]; sat[l] = 1; }
    return nbad == 0;
  }
  void initField() {
    int ini = C.ax[INI];
    for (int i = 0; i < N; i++) { T v; int r = i / W, c = i % W;
      if (ini == 0) v = 0.5;
      else if (ini == 1) { T a = (T)fillc[r] / W, b = (T)fillc[H + c] / H, den = a * b + (1 - a) * (1 - b); v = den > 0 ? a * b / den : 0.5; }
      else if (ini == 2) v = rnd01();
      else v = (P.planted[i] != 0) != (rnd01() < 0.2) ? 1 : 0;
      if (restarts > 0 && ini < 2) v += (rnd01() - 0.5) * 0.1;
      if (G[i]) v = G[i] == 1;
      x[i] = y[i] = v; ur[i] = uc[i] = 0; ar[i] = ac[i] = v; }
    if (C.ax[CPL] == 3) for (int i = 0; i < N; i++) y[i] = 0;         // (mean, half-difference) storage
    it0 = it;
  }
  void computePrior() {                                  // INF 2: independent-line marginals (uniform arrangements), odds product
    vector<T> pr(N), pc(N); T p[128], o[128];
    for (int l = 0; l < NL; l++) { int L = len(l); for (int t = 0; t < L; t++) { int c = cid(l, t); p[t] = G[c] == 1 ? 1 : G[c] == 2 ? 0 : 0.5; }
      ops += L * (P.clue[l].size() + 1.0); mg.run(p, L, P.clue[l], o); for (int t = 0; t < L; t++) (l < H ? pr : pc)[cid(l, t)] = o[t]; }
    for (int i = 0; i < N; i++) { T a = min<T>(max<T>(pr[i], 1e-3), 1 - 1e-3), b = min<T>(max<T>(pc[i], 1e-3), 1 - 1e-3); prior[i] = log(a / (1 - a)) + log(b / (1 - b)); }
  }
  void applyDir(int dir, const vector<T>& in, vector<T>& o) {
    int l0 = dir ? H : 0, l1 = dir ? NL : H, ob = C.ax[OBJ], rl = C.ax[RLX], inf = C.ax[INF_];
    T d[128], p[128], q[128]; uint8_t pat[128];
    T frac = min<T>(1, (T)(it - it0) / max<T>(1, C.ax[RST] ? C.period : est));
    bool stage0 = rl == 3 && frac < 0.3;
    T Tm = rl == 2 ? C.Thi * pow(C.Tlo / C.Thi, (double)frac) : C.T1;
    for (int l = l0; l < l1; l++) { int L = len(l); const auto& cl = P.clue[l];
      if (!act[l]) { for (int t = 0; t < L; t++) { int c = cid(l, t); o[c] = in[c]; } continue; }
      if (!win[l]) continue;
      if (C.ax[DEC] == 1 && !live[l]) { for (int t = 0; t < L; t++) { int c = cid(l, t); o[c] = G[c] == 1; } continue; }
      for (int t = 0; t < L; t++) { int c = cid(l, t); T v = in[c], dd;
        if (ob == 0) dd = 0; else if (ob == 1) dd = v >= 0.5 ? -1 : 1; else if (ob == 2) dd = 1 - 2 * v;
        else { T vc = min<T>(max<T>(v, 1e-6), 1 - 1e-6); dd = log((1 - vc) / vc); }
        if (inf == 1) dd -= C.lam * (P.planted[c] ? 1 : -1); else if (inf == 2) dd -= C.lam * prior[c];
        if (G[c] == 1) dd = -1e6; else if (G[c] == 2) dd = 1e6;
        d[t] = dd; }
      ops += L * (cl.size() + 1.0);
      if (stage0) {                                      // RLX 3 stage 0: only the line's fill count is enforced
        vector<int> id(L); iota(id.begin(), id.end(), 0); stable_sort(id.begin(), id.end(), [&](int a, int b) { return d[a] < d[b]; });
        for (int t = 0; t < L; t++) o[cid(l, id[t])] = t < fillc[l];
      } else if (rl == 0 || rl == 3) { vit.run(C.ax[LIN], d, L, cl, pat); for (int t = 0; t < L; t++) o[cid(l, t)] = pat[t]; }
      else { for (int t = 0; t < L; t++) { int c = cid(l, t); p[t] = G[c] == 1 ? 1 : G[c] == 2 ? 0 : min<T>(max<T>(1 / (1 + exp(d[t] / Tm)), 1e-4), 1 - 1e-4); }
        if (mg.run(p, L, cl, q)) for (int t = 0; t < L; t++) o[cid(l, t)] = q[t]; else for (int t = 0; t < L; t++) o[cid(l, t)] = p[t]; }
    }
  }
  void hardProject(int dir, vector<T>& f) {             // VAR 3: the state is kept as a legal block arrangement
    T d[128]; uint8_t pat[128];
    for (int l = dir ? H : 0; l < (dir ? NL : H); l++) { int L = len(l);
      for (int t = 0; t < L; t++) { int c = cid(l, t); d[t] = G[c] == 1 ? -1e6 : G[c] == 2 ? 1e6 : 1 - 2 * f[c]; }
      ops += L * (P.clue[l].size() + 1.0); vit.run(3, d, L, P.clue[l], pat); for (int t = 0; t < L; t++) f[cid(l, t)] = pat[t]; }
  }
  void post(vector<T>& f) {
    int v = C.ax[VAR], pr = C.ax[PRC];
    for (int i = 0; i < N; i++) { T a = f[i];
      if (v == 0) a = a >= 0.5 ? 1 : 0; else if (v == 1) a = a < 0 ? 0 : a > 1 ? 1 : a;
      if (pr == 1) a = floor(a * 1024 + 0.5) / 1024; else if (pr == 2) a = floor(a * 8 + 0.5) / 8;
      f[i] = a; }
  }
  void step() {
    int cp = C.ax[CPL], up = C.ax[UPD]; T b = C.beta;
    if (cp == 3) for (int i = 0; i < N; i++) { T m = x[i], dd = y[i]; x[i] = m + dd; y[i] = m - dd; }
    if (cp == 1) { applyDir(0, x, ar); applyDir(1, y, ac); x = ar; y = ac; }
    else if (cp == 0) {
      if (up == 0) { applyDir(0, x, ar); applyDir(1, x, ac); for (int i = 0; i < N; i++) x[i] += b * ((ar[i] + ac[i]) / 2 - x[i]); }
      else if (up == 1) { applyDir(0, x, ar); applyDir(1, ar, ac); for (int i = 0; i < N; i++) x[i] += b * (ac[i] - x[i]); }
      else if (up == 2) { for (int i = 0; i < N; i++) t1[i] = x[i] - ur[i]; applyDir(0, t1, ar); for (int i = 0; i < N; i++) t1[i] = ar[i] + ur[i];
        applyDir(1, t1, ac); for (int i = 0; i < N; i++) { ur[i] += ar[i] - ac[i]; x[i] = ac[i]; } }
      else { applyDir(0, x, ar); for (int i = 0; i < N; i++) t1[i] = 2 * ar[i] - x[i]; applyDir(1, t1, ac); for (int i = 0; i < N; i++) x[i] += b * (ac[i] - ar[i]); }
      if (C.ax[VAR] == 3) hardProject(0, x);
      post(x);
    } else {
      if (up == 0) { applyDir(0, x, ar); applyDir(1, y, ac); for (int i = 0; i < N; i++) { T m = (x[i] + y[i]) / 2; x[i] += b * ((ar[i] + m) / 2 - x[i]); y[i] += b * ((ac[i] + m) / 2 - y[i]); } }
      else if (up == 1) { applyDir(0, x, ar); applyDir(1, y, ac); for (int i = 0; i < N; i++) { T m = (ar[i] + ac[i]) / 2; x[i] += b * (m - x[i]); y[i] += b * (m - y[i]); } }
      else if (up == 2) { for (int i = 0; i < N; i++) { t1[i] = x[i] - ur[i]; t2[i] = x[i] - uc[i]; } applyDir(0, t1, ar); applyDir(1, t2, ac);
        for (int i = 0; i < N; i++) { T z = ((ar[i] + ur[i]) + (ac[i] + uc[i])) / 2; ur[i] += ar[i] - z; uc[i] += ac[i] - z; x[i] = y[i] = z; } }
      else if (!C.swap) { applyDir(0, x, ar); applyDir(1, y, ac); for (int i = 0; i < N; i++) { T m = ((2 * ar[i] - x[i]) + (2 * ac[i] - y[i])) / 2; x[i] += b * (m - ar[i]); y[i] += b * (m - ac[i]); } }
      else { for (int i = 0; i < N; i++) { T m = (x[i] + y[i]) / 2; t1[i] = 2 * m - x[i]; t2[i] = 2 * m - y[i]; } applyDir(0, t1, ar); applyDir(1, t2, ac);
        for (int i = 0; i < N; i++) { T m = (x[i] + y[i]) / 2; x[i] += b * (ar[i] - m); y[i] += b * (ac[i] - m); } }
      if (C.ax[VAR] == 3) { hardProject(0, x); hardProject(1, y); }
      post(x); post(y);
    }
    for (int i = 0; i < N; i++) mfield[i] = cp == 0 ? x[i] : (x[i] + y[i]) / 2;
    if (cp == 3) for (int i = 0; i < N; i++) { T a = x[i], c = y[i]; x[i] = (a + c) / 2; y[i] = (a - c) / 2; }
  }
  void prepIter() {                                      // CON (active constraints) and DEC (windows) schedules
    int con = C.ax[CON], dec = C.ax[DEC]; T frac = min<T>(1, (T)it / max<T>(1, est));
    if (con == 1) for (int l = 0; l < NL; l++) act[l] = l < H;
    else if (con == 2) { int n = (int)(NL * min<T>(1, 0.3 + 0.7 * frac / 0.5)); for (int r = 0; r < NL; r++) act[ord[r]] = r < n; }
    else if (con == 3) { if (it == 0) for (int r = 0; r < NL; r++) act[ord[r]] = r < NL * 3 / 10;
      else if (it % 20 == 0) { vector<pair<int, int>> v;
          for (int l = 0; l < NL; l++) if (!act[l]) { int L = len(l), s = 0, runs = 0; bool pv = false; for (int t = 0; t < L; t++) { bool f = mfield[cid(l, t)] >= 0.5; s += f; runs += f && !pv; pv = f; } v.push_back({-(abs(s - fillc[l]) + abs(runs - (int)P.clue[l].size())), l}); }
          sort(v.begin(), v.end()); for (int r = 0; r < (int)v.size() && r < max(1, NL / 10); r++) act[v[r].second] = 1; } }
    if (dec >= 2) { int den = dec == 2 ? 3 : frac < 1.0 / 3 ? 4 : frac < 2.0 / 3 ? 2 : 1;
      int h = (H + den - 1) / den, w = (W + den - 1) / den, a = (int)((it * max(1, h / 2)) % H), b = (int)((it * max(1, w / 2)) % W);
      for (int l = 0; l < H; l++) win[l] = den == 1 || ((l - a + H) % H) < h;
      for (int l = 0; l < W; l++) win[H + l] = den == 1 || ((l - b + W) % W) < w; }
  }
  bool soft(double limit) {
    unordered_set<uint64_t> seen; int stagn = 0, localBest = 1 << 30; uint64_t prevh = 0;
    initField();
    while (ops < limit) {
      prepIter(); step(); it++;
      int bb = 1 << 30; const vector<T>* src[2] = {&ar, &ac};
      for (int s = 0; s < 2; s++) { for (int i = 0; i < N; i++) cand[i] = (*src[s])[i] >= 0.5; int b = badLines(cand);
        if (b < bb) bb = b; if (b < bestBad) { bestBad = b; bestGrid = cand; }
        if (!relaxed && C.ax[CON] && badLines(cand, true) == 0) relaxed = 1;
        if (b == 0) return true; }
      if (C.trace && it % C.trace == 0) fprintf(stderr, "T %lld %d %d\n", it, bb, bestBad);
      if (bb < localBest) { localBest = bb; stagn = 0; } else stagn++;
      uint64_t h = 1469598103934665603ULL;
      for (int i = 0; i < N; i++) { double a = (double)x[i], c = (double)y[i]; uint64_t u, v; memcpy(&u, &a, 8); memcpy(&v, &c, 8); h = (h ^ u) * 1099511628211ULL; h = (h ^ v) * 1099511628211ULL; }
      bool fixedPt = h == prevh, cyc = false; prevh = h;
      int rst = C.ax[RST];
      if (rst == 2) { cyc = !seen.insert(h).second; if (seen.size() > 50000) seen.clear(); }
      bool trig = rst == 1 ? (it - it0) >= C.period : rst >= 2 ? (stagn >= C.period || fixedPt || cyc) : false;
      if (rst == 0 && fixedPt && C.ax[RLX] != 2 && C.ax[RLX] != 3 && C.ax[CON] < 2 && C.ax[DEC] < 2) break;
      if (trig) { restarts++; stagn = 0; localBest = 1 << 30; seen.clear();
        if (rst == 3) { for (int i = 0; i < N; i++) cand[i] = mfield[i] >= 0.5; double lim = min(limit, ops + 0.05 * budget);
          if (repair(cand, lim)) { bestGrid = cand; bestBad = 0; return true; }
          for (int i = 0; i < N; i++) { x[i] = cand[i]; y[i] = C.ax[CPL] == 3 ? 0 : cand[i]; ur[i] = uc[i] = 0; } it0 = it; }
        else initField(); }
    }
    return false;
  }
  Res solve() {
    Res r; auto t0 = chrono::steady_clock::now();
    auto fin = [&](int phase) { r.phase = phase; r.ops = ops; r.iters = it; r.restarts = restarts; r.relaxed = relaxed;
      r.grid = bestGrid; r.bad = bestGrid.empty() ? -1 : badLines(bestGrid); r.solved = r.bad == 0;
      r.ms = chrono::duration<double, milli>(chrono::steady_clock::now() - t0).count(); return r; };
    auto fromG = [&](const vector<int8_t>& g) { bestGrid.assign(N, 0); for (int i = 0; i < N; i++) bestGrid[i] = g[i] == 1; };
    if (!propagateAll(G)) return fin(-1);
    if (C.ax[INF_] == 3 && !probing()) return fin(-1);
    if (!unknowns(G)) { fromG(G); return fin(1); }
    if (C.ax[INF_] == 2) computePrior();
    for (int l = 0; l < NL; l++) { live[l] = 0; for (int t = 0; t < len(l); t++) live[l] |= !G[cid(l, t)]; }
    ord.resize(NL); iota(ord.begin(), ord.end(), 0);
    stable_sort(ord.begin(), ord.end(), [&](int a, int b) { auto sl = [&](int l) { return len(l) - fillc[l] - (int)P.clue[l].size() + 1; }; return sl(a) < sl(b); });
    double softLimit = C.ax[OBJ] == 0 ? ops + 1.5 * fullIter : ops + C.softfrac * (budget - ops);
    if (C.ax[SRC] == 2) softLimit = ops + 0.8 * (budget - ops);
    est = max(1.0, (softLimit - ops) / fullIter);
    if (soft(softLimit)) return fin(2);
    int src = C.ax[SRC];
    if (src <= 1) { vector<int8_t> g = G; if (dfs(g)) { fromG(g); return fin(3); } return fin(0); }
    if (src == 2) { vector<uint8_t> g(N); for (int i = 0; i < N; i++) g[i] = G[i] ? G[i] == 1 : mfield[i] >= 0.5;
      bool ok = repair(g, budget); int b = badLines(g); if (b < bestBad || ok) { bestBad = b; bestGrid = g; } return fin(ok ? 3 : 0); }
    double qf = C.q;                                      // SRC 3: partition by decimation of confident cells + soft re-solve
    while (ops < budget) {
      vector<int> un; for (int i = 0; i < N; i++) if (!G[i]) un.push_back(i);
      if (un.empty()) { fromG(G); return fin(3); }
      stable_sort(un.begin(), un.end(), [&](int a, int b) { return fabsl((long double)mfield[a] - 0.5L) > fabsl((long double)mfield[b] - 0.5L); });
      int n = max(1, (int)(qf * un.size())); vector<int8_t> g = G; vector<int> q;
      for (int r = 0; r < n; r++) { g[un[r]] = mfield[un[r]] >= 0.5 ? 1 : 2; q.push_back(un[r] / W); q.push_back(H + un[r] % W); }
      sort(q.begin(), q.end()); q.erase(unique(q.begin(), q.end()), q.end());
      if (!propagate(g, q)) { if (n == 1) { G[un[0]] = mfield[un[0]] >= 0.5 ? 2 : 1; vector<int> q2{un[0] / W, H + un[0] % W}; if (!propagate(G, q2)) return fin(0); } else qf /= 2; continue; }
      G = g; if (!unknowns(G)) { fromG(G); return fin(3); }
      double lim = min(budget, ops + 0.25 * C.softfrac * budget); est = max(1.0, (lim - ops) / fullIter); it = 0;
      if (soft(lim)) return fin(3);
    }
    return fin(0);
  }
};

static Res runOne(const Puzzle& p, const Cfg& c, double bud, int seedAdd) {
  if (c.ax[PRC] == 3) { Solver<long double> s(p, c, bud, seedAdd); return s.solve(); }
  Solver<double> s(p, c, bud, seedAdd); return s.solve();
}
int main(int argc, char** argv) {
  if (argc < 3) { fprintf(stderr, "usage: engine <bundle> <15 digits> [k=v]\n"); return 2; }
  Cfg c; string ax = argv[2]; for (int i = 0; i < 15; i++) c.ax[i] = ax[i] - '0';
  for (int i = 3; i < argc; i++) { string a = argv[i]; auto e = a.find('='); string k = a.substr(0, e), v = a.substr(e + 1);
    if (k == "beta") c.beta = stod(v); else if (k == "T1") c.T1 = stod(v); else if (k == "Thi") c.Thi = stod(v); else if (k == "Tlo") c.Tlo = stod(v);
    else if (k == "lam") c.lam = stod(v); else if (k == "softfrac") c.softfrac = stod(v); else if (k == "q") c.q = stod(v); else if (k == "mu") c.mu = stod(v);
    else if (k == "budget") c.budget = stod(v); else if (k == "period") c.period = stoi(v); else if (k == "seed") c.seed = stoi(v);
    else if (k == "swap") c.swap = stoi(v); else if (k == "trace") c.trace = stoi(v); else if (k == "sol") c.sol = v;
    else { fprintf(stderr, "unknown key %s\n", k.c_str()); return 2; } }
  ifstream in(argv[1]); vector<Puzzle> ps; string tok;
  while (in >> tok) { Puzzle p; in >> p.sid >> p.idx >> p.W >> p.H >> p.ls; string line; getline(in, line);
    for (int l = 0; l < p.W + p.H; l++) { getline(in, line); istringstream ss(line); vector<int> cl; int v; while (ss >> v) if (v) cl.push_back(v); p.clue.push_back(cl); }
    for (int r = 0; r < p.H; r++) { getline(in, line); for (int j = 0; j < p.W; j++) p.planted.push_back(line[j] == '#'); }
    ps.push_back(p); }
  FILE* sf = c.sol.empty() ? nullptr : fopen(c.sol.c_str(), "w");
  for (size_t a = 0; a < ps.size();) { size_t b = a; while (b < ps.size() && ps[b].sid == ps[a].sid) b++;
    int n = b - a; vector<double> cost(n), bud(n); double tot = 0, BT = c.budget * n;
    for (int i = 0; i < n; i++) { const auto& p = ps[a + i]; for (int l = 0; l < p.W + p.H; l++) cost[i] += (l < p.H ? p.W : p.H) * (p.clue[l].size() + 1.0); tot += cost[i]; }
    int bm = c.ax[BUD]; vector<Res> rs(n);
    for (int i = 0; i < n; i++) bud[i] = bm == 0 ? BT * cost[i] / tot : bm == 1 ? 8 * c.budget : bm == 2 ? c.budget : 0.25 * c.budget;
    double used = 0; for (int i = 0; i < n; i++) { rs[i] = runOne(ps[a + i], c, bud[i], 0); used += rs[i].ops; }
    if (bm == 3) { double left = BT - used, wsum = 0; for (int i = 0; i < n; i++) if (!rs[i].solved) wsum += max(1, rs[i].bad);
      for (int i = 0; i < n; i++) if (!rs[i].solved && left > 0) { Res r2 = runOne(ps[a + i], c, left * max(1, rs[i].bad) / wsum, 1);
        r2.ops += rs[i].ops; r2.ms += rs[i].ms; r2.iters += rs[i].iters; r2.restarts += rs[i].restarts + 1; if (r2.solved || r2.bad < rs[i].bad || rs[i].bad < 0) rs[i] = r2; else { rs[i].ops = r2.ops; rs[i].ms = r2.ms; } } }
    for (int i = 0; i < n; i++) { const auto& p = ps[a + i]; const Res& r = rs[i];
      printf("R %s %d %d %d %d %d %d %.0f %lld %d %d %.1f\n", p.sid.c_str(), p.idx, p.W, p.H, r.solved, r.relaxed, r.phase, r.ops, r.iters, r.restarts, r.bad, r.ms);
      if (sf && !r.grid.empty()) { fprintf(sf, "S %s %d %d %d\n", p.sid.c_str(), p.idx, p.W, p.H); for (int y = 0; y < p.H; y++) { for (int x2 = 0; x2 < p.W; x2++) fputc(r.grid[y * p.W + x2] ? '#' : '.', sf); fputc('\n', sf); } } }
    a = b; }
  if (sf) fclose(sf);
  return 0;
}
