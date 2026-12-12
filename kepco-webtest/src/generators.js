(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.Gen = factory();
})(typeof self !== 'undefined' ? self : this, function () {
'use strict';
const RETRY = {};
const need = c => { if (!c) throw RETRY; };
function R(seed) {
  let a = seed >>> 0;
  const f = () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const shuf = x => { const b = x.slice(); for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(f() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };
  return { f, shuf, ri: (lo, hi) => lo + Math.floor(f() * (hi - lo + 1)), pick: x => x[Math.floor(f() * x.length)] };
}
const gcd = (a, b) => b ? gcd(b, a % b) : Math.abs(a);
const lcm = (a, b) => a / gcd(a, b) * b;
const rd = v => Math.round(v * 1e4) / 1e4;
const num = v => (Math.round(v * 100) / 100).toLocaleString('en-US', { maximumFractionDigits: 2 });
const fr = (n, d) => { const g = gcd(n, d) || 1; return [n / g, d / g]; };
const frs = ([n, d]) => d === 1 ? String(n) : n + '/' + d;
const fadd = (a, b) => fr(a[0] * b[1] + b[0] * a[1], a[1] * b[1]);
const fsub = (a, b) => fr(a[0] * b[1] - b[0] * a[1], a[1] * b[1]);
const fmul = (a, b) => fr(a[0] * b[0], a[1] * b[1]);
const isInt = x => Math.abs(x - Math.round(x)) < 1e-9;
const sfx = (u) => v => num(v) + u;
const ans_ = (t) => '\n答え：' + t;

// ---------- 選択肢生成 ----------
function mkChoices(r, o) {
  const f = o.fmt || num, isF = Array.isArray(o.ans);
  const val = v => isF ? v[0] / v[1] : v;
  const A = val(o.ans);
  const valid = o.valid || (v => Number.isFinite(val(v)) && (A > 0 ? val(v) > 0 : true));
  const gap = o.gap || 0;
  const list = [o.ans], keys = [f(o.ans)];
  const tryAdd = v => {
    if (list.length >= 5) return;
    if (!isF) v = isInt(A) && !o.keepDec ? Math.round(v) : Math.round(v * 100) / 100;
    if (!valid(v)) return;
    const k = f(v);
    if (keys.includes(k)) return;
    if (gap && list.some(e => Math.abs(val(v) - val(e)) / Math.max(Math.abs(val(v)), Math.abs(val(e)), 1e-9) < gap)) return;
    list.push(v); keys.push(k);
  };
  r.shuf(o.wrongs || []).forEach(tryAdd);
  for (let k = 1; k < 80 && list.length < 5; k++) {
    if (isF) { const [n, d] = o.ans; [fr(n + k, d), fr(n, d + k), fr(Math.max(1, n - k), d), fr(n * (k + 1), d * (k + 2))].forEach(tryAdd); }
    else {
      const step = o.step || (isInt(A) ? Math.max(1, Math.round(Math.abs(A) * 0.08)) : 0.5);
      tryAdd(A + k * step); tryAdd(A - k * step);
    }
  }
  need(list.length === 5);
  const order = r.shuf([0, 1, 2, 3, 4]);
  return { texts: order.map(i => f(list[i])), correct: order.indexOf(0) };
}

// ---------- 共通メタ ----------
const CAT = {
  arithmetic: ['四則演算・逆算', 45], ratio_percentage: ['割合・比', 60], speed_distance_time: ['速さ・時間・距離', 75],
  profit_loss: ['損益算', 70], probability: ['確率', 75], combinations: ['場合の数', 70], inference: ['推論', 90],
  table_graph: ['表・グラフの読み取り', 90], sets: ['集合', 60], work_rate: ['仕事算', 70], concentration: ['濃度', 75]
};
const DIFF = ['easy', 'normal', 'hard'];
const P = {};
for (const c in CAT) P[c] = {};

function finish(r, cat, pat, d, seed, o) {
  let texts, correct;
  if (o.texts) { texts = o.texts; correct = o.correct; }
  else ({ texts, correct } = mkChoices(r, o));
  const isF = Array.isArray(o.ans);
  const av = o.av !== undefined ? o.av : (isF ? o.ans[0] / o.ans[1] : o.ans);
  const q = {
    id: `${cat}-${pat}-${seed}`, category: cat, section: 'nonverbal', difficulty: DIFF[d],
    est_time_sec: CAT[cat][1] + d * 15, question: o.q, choices: texts, answer: correct,
    explanation: o.exp, basis: `exam_spec「${CAT[cat][0]}」${pat}型（program生成・推定）`,
    params: Object.assign({ pattern: pat }, o.params), answer_value: av
  };
  if (o.table) q.table = o.table;
  return q;
}

// ================= arithmetic =================
P.arithmetic.calc_mixed = (r, d) => {
  const form = r.pick([[0], [0, 2], [1, 2]][d]);
  const s = [1, 3, 8][d];
  let a, b, c, e, ans, q, exp, wr;
  if (form === 0) {
    a = r.ri(10 * s, 40 * s); b = r.ri(3, 9 + 3 * d); c = r.ri(3, 9 + 4 * d); e = r.ri(5 * s, 25 * s);
    ans = a + b * c - e; q = `${a} + ${b} × ${c} − ${e}`;
    exp = `掛け算を先に計算する。${b} × ${c} = ${b * c}\n${a} + ${b * c} = ${a + b * c}\n${a + b * c} − ${e} = ${ans}`;
    wr = [(a + b) * c - e, a + b * c + e, ans + 10, ans - 10, a + b + c - e];
  } else if (form === 1) {
    a = r.ri(15, 60); b = r.ri(6, 25); c = r.ri(8, 30); e = r.ri(4, 18);
    ans = a * b - c * e; q = `${a} × ${b} − ${c} × ${e}`;
    exp = `${a} × ${b} = ${a * b}、${c} × ${e} = ${c * e}\n${a * b} − ${c * e} = ${ans}`;
    wr = [(a * b - c) * e, a * b + c * e, ans + 10, ans - 10, ans + 100];
  } else {
    a = r.ri(20 * s, 60 * s); b = r.ri(5, 15 * s); c = r.ri(3, 9 + 3 * d); e = r.ri(5 * s, 30 * s);
    ans = (a - b) * c + e; q = `(${a} − ${b}) × ${c} + ${e}`;
    exp = `かっこの中を先に計算する。${a} − ${b} = ${a - b}\n${a - b} × ${c} = ${(a - b) * c}\n${(a - b) * c} + ${e} = ${ans}`;
    wr = [a - b * c + e, (a - b) * (c + e), (a - b) * c - e, ans + 10, ans - 10];
  }
  need(ans > 0 && a - (form === 2 ? b : 0) > 0);
  return { q: `次の計算をせよ。\n${q}`, ans, wrongs: wr, exp: exp + ans_(num(ans)), params: { form, a, b, c, e } };
};
P.arithmetic.decimal = (r, d) => {
  const form = r.pick([[0], [0, 1], [1, 2]][d]);
  const dp = form === 0 && d === 1 ? 2 : 1;
  const mk = (lo, hi, k) => r.ri(lo * 10 ** k, hi * 10 ** k) / 10 ** k;
  let A, B, C, ans, q, exp, wr;
  if (form === 0) {
    A = mk(1, 9 + 6 * d, dp); B = mk(1, 9 + 6 * d, dp); C = r.ri(2, 9);
    ans = rd((A + B) * C); q = `(${num(A)} + ${num(B)}) × ${C}`;
    exp = `${num(A)} + ${num(B)} = ${num(rd(A + B))}\n${num(rd(A + B))} × ${C} = ${num(ans)}`;
    wr = [rd(A + B * C), ans * 10, ans / 10, rd((A + B) * (C + 1)), rd(A * C + B)];
  } else if (form === 1) {
    A = mk(1, 9 + 3 * d, 1); B = mk(1, 9, 1); C = r.ri(5, 50);
    ans = rd(A * B + C); q = `${num(A)} × ${num(B)} + ${C}`;
    exp = `${num(A)} × ${num(B)} = ${num(rd(A * B))}（小数点以下は合わせて2桁）\n${num(rd(A * B))} + ${C} = ${num(ans)}`;
    wr = [rd(A * B * 10 + C), rd(A * B / 10 + C), rd(A * B - C), rd(A + B + C), ans + 1];
  } else {
    A = mk(2, 9 + 3 * d, 1); B = mk(2, 9, 1); C = r.ri(1, Math.floor(A * B));
    ans = rd(A * B - C); q = `${num(A)} × ${num(B)} − ${C}`;
    exp = `${num(A)} × ${num(B)} = ${num(rd(A * B))}\n${num(rd(A * B))} − ${C} = ${num(ans)}`;
    wr = [rd(A * B * 10 - C), rd(A * B / 10 - C), rd(A * B + C), rd(A + B - C), ans + 0.5];
  }
  need(ans > 0);
  return { q: `次の計算をせよ。\n${q}`, ans, wrongs: wr, exp: exp + ans_(num(ans)), params: { form, A, B, C }, step: 0.5 };
};
P.arithmetic.fraction = (r, d) => {
  const form = r.pick([[0], [0, 1], [1, 2]][d]);
  const mx = [6, 9, 12][d];
  const f1 = () => { const q = r.ri(2, mx), p = r.ri(1, q - 1); need(gcd(p, q) === 1); return [p, q]; };
  const fs = [f1(), f1(), f1()];
  const n = form === 0 ? 2 : 3;
  const dens = fs.slice(0, n).map(x => x[1]);
  const L = dens.reduce(lcm, 1);
  need(L <= [24, 48, 72][d]);
  const T = x => `${x[0]}/${x[1]}`;
  let ans, q, exp, wr;
  if (form === 0) {
    ans = fadd(fs[0], fs[1]); q = `${T(fs[0])} + ${T(fs[1])}`;
    wr = [fr(fs[0][0] + fs[1][0], fs[0][1] + fs[1][1]), fsub(fs[0], fs[1])];
  } else if (form === 1) {
    ans = fsub(fadd(fs[0], fs[1]), fs[2]); q = `${T(fs[0])} + ${T(fs[1])} − ${T(fs[2])}`;
    wr = [fadd(fadd(fs[0], fs[1]), fs[2]), fsub(fsub(fs[0], fs[1]), fs[2]), fr(fs[0][0] + fs[1][0] - fs[2][0], fs[0][1] + fs[1][1] - fs[2][1] || 1)];
  } else {
    ans = fadd(fmul(fs[0], fs[1]), fs[2]); q = `${T(fs[0])} × ${T(fs[1])} + ${T(fs[2])}`;
    wr = [fmul(fadd(fs[0], fs[1]), fs[2]), fadd(fadd(fs[0], fs[1]), fs[2]), fsub(fmul(fs[0], fs[1]), fs[2])];
  }
  need(ans[0] > 0);
  const tong = x => `${x[0] * L / x[1]}/${L}`;
  exp = form === 2 ? `掛け算を先に計算：${T(fs[0])} × ${T(fs[1])} = ${frs(fmul(fs[0], fs[1]))}\n通分（分母${lcm(fmul(fs[0], fs[1])[1], fs[2][1])}）：${(() => { const p = fmul(fs[0], fs[1]), M = lcm(p[1], fs[2][1]); return `${p[0] * M / p[1]}/${M} + ${fs[2][0] * M / fs[2][1]}/${M} = ${p[0] * M / p[1] + fs[2][0] * M / fs[2][1]}/${M}（約分する）`; })()}`
    : `分母${dens.join('・')}の最小公倍数${L}で通分：${fs.slice(0, n).map(tong).join(form === 1 ? [' + ', ' − '][0] : ' + ')}…\n計算して約分する。`;
  if (form === 1) exp = `分母${dens.join('・')}の最小公倍数${L}で通分：${tong(fs[0])} + ${tong(fs[1])} − ${tong(fs[2])}\n= ${fs[0][0] * L / fs[0][1] + fs[1][0] * L / fs[1][1] - fs[2][0] * L / fs[2][1]}/${L}（約分する）`;
  if (form === 0) exp = `分母の最小公倍数${L}で通分：${tong(fs[0])} + ${tong(fs[1])} = ${fs[0][0] * L / fs[0][1] + fs[1][0] * L / fs[1][1]}/${L}（約分する）`;
  return { q: `次の計算をせよ。答えは既約分数（整数になる場合は整数）で答えること。\n${q}`, ans, wrongs: wr, fmt: frs, valid: v => v[0] > 0 && v[1] > 0, exp: exp + ans_(frs(ans)), params: { form, f: fs.slice(0, n) } };
};
const inv = (r, d, kind) => {
  let q, x, p, exp, wr;
  const k = [1, 3, 8][d];
  if (kind === 'a') {
    x = r.ri(2 * k, 30 * k); const a = d === 2 ? r.ri(2, 30) / 2 : r.ri(1, 10 * k), b = r.ri(2, 9), c = rd((x + a) * b);
    q = `(□ + ${num(a)}) × ${b} = ${num(c)}`; p = { a, b, c };
    exp = `両辺を${b}で割る：□ + ${num(a)} = ${num(c)} ÷ ${b} = ${num(rd(c / b))}\n□ = ${num(rd(c / b))} − ${num(a)} = ${x}`;
    wr = [rd(c / b + a), rd(c * b - a), rd(c / b), x + b, rd(c - a) / b];
  } else if (kind === 'b') {
    const a = r.ri(2, 8 + 4 * d), b = r.ri(2, 10 * k), c = r.ri(3, 15 * k); x = (c + b) * a;
    q = `□ ÷ ${a} − ${b} = ${c}`; p = { a, b, c };
    exp = `−${b}を右辺へ移す：□ ÷ ${a} = ${c} + ${b} = ${c + b}\n□ = ${c + b} × ${a} = ${x}`;
    wr = [(c - b) * a, c + b, c * a - b, (c + b) / a, x + a];
  } else {
    const a = r.ri(2 * k, 20 * k), b = r.ri(2, 9 + d), c = r.ri(2, 10 * k), e = c + r.ri(2, 12); x = (e - c) * b + a;
    q = `(□ − ${a}) ÷ ${b} + ${c} = ${e}`; p = { a, b, c, e };
    exp = `${c}を右辺へ：(□ − ${a}) ÷ ${b} = ${e} − ${c} = ${e - c}\n□ − ${a} = ${e - c} × ${b} = ${(e - c) * b}\n□ = ${(e - c) * b} + ${a} = ${x}`;
    wr = [(e - c) * b - a, (e - c) / b + a, (e + c) * b + a, e * b + a, x + b];
  }
  return { q: `次の式の□に入る数を求めよ。\n${q}`, ans: x, wrongs: wr, exp: exp + ans_(num(x)), params: p };
};
P.arithmetic.inverse_a = (r, d) => inv(r, d, 'a');
P.arithmetic.inverse_b = (r, d) => inv(r, d, 'b');
P.arithmetic.inverse_c = (r, d) => inv(r, d, 'c');

// ================= ratio_percentage =================
P.ratio_percentage.part_of_whole = (r, d) => {
  const T = r.pick([
    { s: (N, p) => `ある建物の延床面積は${num(N)}m²で、そのうち${p}%が事務所として使われている。事務所部分の面積は何m²か。`, u: 'm²' },
    { s: (N, p) => `工事の請負額は${num(N)}万円で、その${p}%が材料費である。材料費は何万円か。`, u: '万円' },
    { s: (N, p) => `技術職員${num(N)}人のうち、${p}%が一級建築士の資格を持つ。有資格者は何人か。`, u: '人' }]);
  const p = d < 2 ? r.pick(d === 0 ? [10, 20, 25, 30, 40, 50, 60, 70, 80] : [5, 15, 35, 45, 55, 65, 75, 85, 95, 12, 18, 24]) : r.pick([12.5, 37.5, 62.5, 87.5, 7.5, 2.5, 17.5]);
  const N = r.ri(d === 0 ? 5 : 10, d === 0 ? 100 : 100 * (d + 1)) * (d === 2 ? 40 : 20);
  const ans = rd(N * p / 100); need(isInt(ans * 10));
  return {
    q: T.s(N, p), ans, fmt: sfx(T.u), exp: `${num(N)} × ${p}/100 = ${num(ans)}` + ans_(num(ans) + T.u),
    wrongs: [N * p / 10, N * (100 - p) / 100, N * p / 1000, N / p, ans * 2], params: { N, p }
  };
};
P.ratio_percentage.ratio_split = (r, d) => {
  const n = d === 0 ? 2 : r.pick([2, 3, 3]);
  const parts = Array.from({ length: n }, () => r.ri(1, 4 + 2 * d));
  need(parts.reduce(gcd) === 1 && new Set(parts).size === n);
  const S = parts.reduce((a, b) => a + b, 0), T = S * r.ri(5, 30 * (d + 1)) * 10 / (S % 2 === 0 || S % 5 === 0 ? 1 : 1);
  const names = ['設計', '施工', '予備'].slice(0, n), idx = r.ri(0, n - 1);
  const ans = T * parts[idx] / S; need(isInt(ans));
  const u = T / S;
  return {
    q: `${num(T)}万円の予算を、${names.join('・')}に ${parts.join(' : ')} の比で配分する。${names[idx]}に配分される額は何万円か。`,
    ans, fmt: sfx('万円'), exp: `比の合計は${S}。1あたり ${num(T)} ÷ ${S} = ${num(u)}万円\n${names[idx]}は ${num(u)} × ${parts[idx]} = ${num(ans)}万円` + ans_(num(ans) + '万円'),
    wrongs: [...parts.map((x, i) => i !== idx ? u * x : 0), u, u * (parts[idx] + 1), T * parts[idx] / (S - parts[idx] || 1)], params: { T, parts, idx }
  };
};
P.ratio_percentage.change_rate = (r, d) => {
  const st = d === 0 ? 10 : 5, x = st * r.ri(1, d === 0 ? 3 : 6), y = st * r.ri(1, d === 0 ? 3 : 6), N = 100 * r.ri(10, 50 * (d + 1));
  need(N * (100 + x) * (100 - y) % 10000 === 0);
  const ans = N * (100 + x) * (100 - y) / 10000;
  return {
    q: `ある建材の価格は1年目に${num(N)}円であった。2年目に${x}%値上がりし、3年目にその${y}%値下がりした。3年目の価格は何円か。`,
    ans, fmt: sfx('円'), exp: `2年目：${num(N)} × ${(100 + x) / 100} = ${num(N * (100 + x) / 100)}円\n3年目：${num(N * (100 + x) / 100)} × ${(100 - y) / 100} = ${num(ans)}円` + ans_(num(ans) + '円'),
    wrongs: [N * (100 + x - y) / 100, N, N * (100 + x) / 100, N * (100 - y) / 100, N * (100 + y) * (100 - x) / 10000 === ans ? ans + 100 : N * (100 + y) * (100 - x) / 10000], params: { N, x, y }
  };
};
P.ratio_percentage.change_reverse = (r, d) => {
  const st = d === 0 ? 10 : 5, x = st * r.ri(1, d === 0 ? 3 : 6), y = st * r.ri(1, d === 0 ? 3 : 6), N = 100 * r.ri(10, 40 * (d + 1));
  need(N * (100 + x) * (100 - y) % 10000 === 0);
  const V = N * (100 + x) * (100 - y) / 10000; need(V !== N);
  return {
    q: `ある資材の価格は、昨年から${x}%値上がりし、さらに今年は${y}%値下がりして${num(V)}円になった。昨年（値上がり前）の価格は何円か。`,
    ans: N, fmt: sfx('円'), exp: `値上がり前の価格を□とすると □ × ${(100 + x) / 100} × ${(100 - y) / 100} = ${num(V)}\n□ = ${num(V)} ÷ ${rd((100 + x) * (100 - y) / 10000)} = ${num(N)}` + ans_(num(N) + '円'),
    wrongs: [V * (100 - x + y) / 100, V * (100 - x) / 100, V * (100 + y) / 100, V * (100 + y) * (100 - x) / 10000, V], params: { V, x, y }
  };
};
P.ratio_percentage.ratio_of_ratio = (r, d) => {
  const N = 100 * r.ri(2, 20 * (d + 1)), p = 5 * r.ri(2, 16), q = d === 0 ? 10 * r.ri(1, 9) : 5 * r.ri(2, 16);
  need(N * p * q % 10000 === 0);
  const ans = N * p * q / 10000;
  return {
    q: `ある会社の社員${num(N)}人のうち${p}%が技術系で、技術系社員のうち${q}%が建築系である。建築系社員は何人か。`,
    ans, fmt: sfx('人'), exp: `技術系：${num(N)} × ${p}/100 = ${num(N * p / 100)}人\n建築系：${num(N * p / 100)} × ${q}/100 = ${num(ans)}人` + ans_(num(ans) + '人'),
    wrongs: [N * p / 100, N * q / 100, N * (p + q) / 100, ans * 10, ans / 10], params: { N, p, q }
  };
};
P.ratio_percentage.percent_of = (r, d) => {
  const b = r.pick([20, 25, 40, 50, 80, 125, 200, 250, 400, 500]), a = r.ri(1, d === 0 ? b : 2 * b);
  need(a * 1000 % b === 0 && a !== b);
  const ans = a * 100 / b;
  return {
    q: `今年の受注件数は${num(a)}件で、これは基準年の受注件数${num(b)}件の何%にあたるか。`,
    ans, fmt: sfx('%'), exp: `${num(a)} ÷ ${num(b)} × 100 = ${num(ans)}` + ans_(num(ans) + '%'),
    wrongs: [b * 100 / a, (a - b) * 100 / b, a * 100 / (a + b), ans / 10, 100 - ans], params: { a, b }, step: 5
  };
};

// ================= speed_distance_time =================
P.speed_distance_time.distance = (r, d) => {
  const v = r.pick(d === 0 ? [30, 40, 60, 48, 72, 36] : [24, 36, 45, 54, 64, 72, 84, 90]), t = r.ri(d === 0 ? 10 : 7, d === 0 ? 60 : 110);
  need(v * t * 10 % 60 === 0 && v * t % 60 !== 0 || d === 0 && v * t % 60 === 0);
  const ans = v * t / 60;
  return {
    q: `時速${v}kmの一定の速さで${t}分間走った。進んだ距離は何kmか。`, ans, fmt: sfx('km'),
    exp: `${t}分 = ${t}/60時間\n${v} × ${t}/60 = ${num(ans)}km` + ans_(num(ans) + 'km'), wrongs: [v * t, v * t / 100, v / t * 60, v * t / 6, ans * 2], params: { v, t }
  };
};
P.speed_distance_time.unit_conv = (r, d) => {
  const kind = r.pick(d === 0 ? [0, 1] : [0, 1, 2]);
  if (kind === 0) {
    const t = r.ri(5, 40) * 5 / (d === 0 ? 5 : 1), km = r.ri(1, 12) * (d + 1) / 2;
    need(km * 1000 % t === 0 && (km * 10) % 5 === 0);
    const ans = km * 1000 / t;
    return { q: `${num(km)}kmの道のりを${t}分で歩いた。分速は何mか。`, ans, fmt: sfx('m/分'), exp: `${num(km)}km = ${num(km * 1000)}m\n${num(km * 1000)} ÷ ${t} = ${num(ans)}m/分` + ans_(num(ans) + 'm/分'), wrongs: [km * 60 / t * 1000 / 60 * 60 / 1000, km / t * 1000 * 60 / 60 / 10, km * 100 / t, km * 10000 / t, ans * 60], params: { kind, km, t } };
  }
  if (kind === 1) {
    const v = 3 * r.ri(2, 20 + 10 * d); const ans = v * 1000 / 60; need(isInt(ans));
    return { q: `時速${v}kmは、分速何mか。`, ans, fmt: sfx('m/分'), exp: `${v}km/時 = ${num(v * 1000)}m/60分\n${num(v * 1000)} ÷ 60 = ${num(ans)}m/分` + ans_(num(ans) + 'm/分'), wrongs: [v * 1000 / 3600, v * 100 / 60, v * 60 / 1000, v * 1000 / 360, ans * 60], params: { kind, v } };
  }
  const v = r.pick([18, 36, 54, 72, 90, 108, 45, 63]), t = r.ri(2, 30), ans = v * t * 5 / 18; need(isInt(ans));
  return { q: `時速${v}kmで${t}秒間進むと、進む距離は何mか。`, ans, fmt: sfx('m'), exp: `時速${v}km = 秒速${num(v * 5 / 18)}m\n${num(v * 5 / 18)} × ${t} = ${num(ans)}m` + ans_(num(ans) + 'm'), wrongs: [v * t / 3.6 * 3.6 / 60, v * 1000 * t / 60, v * t / 18 * 5 * 10, v * t, ans / 10], params: { kind, v, t } };
};
P.speed_distance_time.meet = (r, d) => {
  const a = 10 * r.ri(4, 8 + 2 * d), b = 10 * r.ri(4, 8 + 2 * d), k = r.ri(2, 12 * (d + 1)), D = (a + b) * k;
  const ans = k;
  return {
    q: `${num(D)}m離れた2地点から、AさんとBさんが同時に向かい合って歩き出した。Aさんは分速${a}m、Bさんは分速${b}mである。2人が出会うのは出発の何分後か。`,
    ans, fmt: sfx('分後'), exp: `1分間に近づく距離は ${a} + ${b} = ${a + b}m\n${num(D)} ÷ ${a + b} = ${k}分` + ans_(k + '分後'),
    wrongs: [D / Math.abs(a - b), D / a, D / b, D / (a + b) * 2, (a + b)], params: { D, a, b }
  };
};
P.speed_distance_time.chase = (r, d) => {
  const kind = d === 0 ? 0 : r.pick([0, 1]);
  const a = 10 * r.ri(3, 8), b = a + 10 * r.ri(1, 4 + d), k = r.ri(2, 15 * (d + 1));
  if (kind === 0) {
    const D = (b - a) * k;
    return { q: `Aさんは分速${a}mで歩いている。Aさんの${num(D)}m後方から、Bさんが分速${b}mで同じ向きに追いかけた。BさんがAさんに追いつくのは何分後か。`, ans: k, fmt: sfx('分後'), exp: `1分間に縮まる距離は ${b} − ${a} = ${b - a}m\n${num(D)} ÷ ${b - a} = ${k}分` + ans_(k + '分後'), wrongs: [D / (a + b), D / b, D / a, k * 2, k + 5], params: { kind, a, b, D } };
  }
  const t0 = r.ri(2, 10), D = a * t0, ans = D / (b - a); need(isInt(ans));
  return { q: `Aさんが分速${a}mで家を出発した。${t0}分後に、Bさんが同じ道を分速${b}mで追いかけ始めた。BさんがAさんに追いつくのは、Bさんが出発してから何分後か。`, ans, fmt: sfx('分後'), exp: `Bさん出発時のAさんとの差：${a} × ${t0} = ${D}m\n1分間に縮まる距離 ${b} − ${a} = ${b - a}m\n${D} ÷ ${b - a} = ${num(ans)}分` + ans_(num(ans) + '分後'), wrongs: [D / (a + b), ans + t0, D / b, D / a, t0 * a / b], params: { kind, a, b, t0 } };
};
P.speed_distance_time.round_trip = (r, d) => {
  const m = r.ri(1, 6), n = r.ri(m + 1, 9); need(gcd(m, n) === 1);
  const g = (m + n) * r.ri(1, 3) * (d === 0 ? 1 : 1);
  let v1 = g * m, v2 = g * n; need(v2 <= 150 && v1 >= 10);
  if (r.f() < 0.5) [v1, v2] = [v2, v1];
  const ans = 2 * v1 * v2 / (v1 + v2); need(isInt(ans));
  return {
    q: `A地点とB地点の間を往復した。行きは時速${v1}km、帰りは時速${v2}kmで走った。往復全体の平均時速は何kmか。`, ans, fmt: sfx('km/時'),
    exp: `片道をDkmとすると、往復の距離は2D、所要時間は D/${v1} + D/${v2}\n平均時速 = 2 ÷ (1/${v1} + 1/${v2}) = ${num(ans)}km/時\n（単純な平均 ${num((v1 + v2) / 2)} ではない）` + ans_(num(ans) + 'km/時'),
    wrongs: [(v1 + v2) / 2, Math.abs(v1 - v2), v1 * v2 / (v1 + v2), ans + 2, ans - 2], params: { v1, v2 }
  };
};
P.speed_distance_time.train_bridge = (r, d) => {
  const v = r.pick([36, 54, 72, 90, 108]), ms = v / 3.6, L = 10 * r.ri(8, 25), B = 50 * r.ri(2, 8 + 6 * d);
  need(isInt((L + B) / ms));
  const ans = (L + B) / ms;
  return {
    q: `長さ${L}mの列車が、時速${v}kmで長さ${B}mの鉄橋を渡る。列車の先頭が鉄橋に差しかかってから、最後尾が渡り終えるまでに何秒かかるか。`, ans, fmt: sfx('秒'),
    exp: `時速${v}km = 秒速${ms}m\n進む距離は 列車の長さ + 橋の長さ = ${L} + ${B} = ${L + B}m\n${L + B} ÷ ${ms} = ${num(ans)}秒` + ans_(num(ans) + '秒'),
    wrongs: [B / ms, L / ms, (L + B) / v, (L + B) / (ms * 2), (L + B) * ms / 10], params: { L, B, v }
  };
};
P.speed_distance_time.train_pass = (r, d) => {
  const kind = r.pick([0, 1]), L1 = 10 * r.ri(5, 20), L2 = 10 * r.ri(5, 20);
  const s1 = r.ri(10, 30), s2 = kind === 0 ? r.ri(10, 30) : r.ri(5, s1 - 1);
  const sp = kind === 0 ? s1 + s2 : s1 - s2; need(sp > 0 && (L1 + L2) % sp === 0 && s1 !== s2);
  const ans = (L1 + L2) / sp;
  const q = kind === 0 ? `長さ${L1}mで秒速${s1}mの列車Aと、長さ${L2}mで秒速${s2}mの列車Bが、反対向きに走ってすれ違う。先頭が出会ってから、最後尾どうしが離れるまでに何秒かかるか。`
    : `長さ${L1}mで秒速${s1}mの列車Aが、同じ向きに秒速${s2}mで走る長さ${L2}mの列車Bを後方から追い越す。Aの先頭がBの最後尾に並んでから、Aの最後尾がBの先頭を抜くまでに何秒かかるか。`;
  return {
    q, ans, fmt: sfx('秒'), exp: `進む距離（相対的）は ${L1} + ${L2} = ${L1 + L2}m\n${kind === 0 ? '反対向きなので速さの和' : '同じ向きなので速さの差'} = ${sp}m/秒\n${L1 + L2} ÷ ${sp} = ${num(ans)}秒` + ans_(num(ans) + '秒'),
    wrongs: [(L1 + L2) / (kind === 0 ? Math.abs(s1 - s2) : s1 + s2), (L1 + L2) / s1, L1 / sp, L2 / sp, ans * 2], params: { kind, L1, L2, s1, s2 }
  };
};

// ================= profit_loss =================
const pl = (C, x, y) => C * (10 + x) * (10 - y) / 100;
P.profit_loss.selling_price = (r, d) => {
  const C = 100 * r.ri(5, 50 * (d + 1)), x = r.ri(1, 2 + d + (d > 0)), y = r.ri(1, 2 + d);
  const ans = pl(C, x, y), tei = C * (10 + x) / 10;
  return {
    q: `原価${num(C)}円の商品に${x}割の利益を見込んで定価をつけ、その定価の${y}割引で売った。売価は何円か。`,
    ans, fmt: sfx('円'), exp: `定価 = ${num(C)} × ${(10 + x) / 10} = ${num(tei)}円\n売価 = ${num(tei)} × ${(10 - y) / 10} = ${num(ans)}円` + ans_(num(ans) + '円'),
    wrongs: [C * (10 + x - y) / 10, tei, C * (10 - y) / 10, C * (10 + y) * (10 - x) / 100, ans + C / 10], params: { C, x, y }
  };
};
P.profit_loss.profit_amount = (r, d) => {
  const C = 100 * r.ri(5, 60 * (d + 1)), x = r.ri(2, 3 + d), y = r.ri(1, 2 + d);
  const sp = pl(C, x, y); need(sp > C);
  const ans = sp - C;
  return {
    q: `原価${num(C)}円の商品に${x}割の利益を見込んで定価をつけたが、売れ残ったので定価の${y}割引で売った。1個あたりの利益は何円か。`,
    ans, fmt: sfx('円'), exp: `定価 = ${num(C)} × ${(10 + x) / 10} = ${num(C * (10 + x) / 10)}円\n売価 = ${num(C * (10 + x) / 10)} × ${(10 - y) / 10} = ${num(sp)}円\n利益 = ${num(sp)} − ${num(C)} = ${num(ans)}円` + ans_(num(ans) + '円'),
    wrongs: [C * (x - y) / 10, sp, C * x / 10, C * (10 + x) / 10 - C - C * y / 10, ans + C / 10], params: { C, x, y }
  };
};
P.profit_loss.find_cost = (r, d) => {
  const x = r.ri(2, 5), y = r.ri(1, 3), f = (10 + x) * (10 - y) - 100; need(f > 0);
  const C = 100 * r.ri(5, 40 * (d + 1)), P0 = C * f / 100;
  return {
    q: `ある商品に原価の${x}割増しの定価をつけ、定価の${y}割引で売ったところ、1個あたり${num(P0)}円の利益が出た。この商品の原価は何円か。`,
    ans: C, fmt: sfx('円'), exp: `原価を□円とすると、売価 = □ × ${(10 + x) / 10} × ${(10 - y) / 10} = □ × ${rd((10 + x) * (10 - y) / 100)}\n利益 = □ × ${rd(f / 100)} = ${num(P0)}\n□ = ${num(P0)} ÷ ${rd(f / 100)} = ${num(C)}` + ans_(num(C) + '円'),
    wrongs: [P0 * 10 / x, P0 / (x - y) * 10, P0 * 100 / ((10 + x) * (10 - y)), P0 * 10, P0 * 5 / x * 2], params: { P: P0, x, y }
  };
};
P.profit_loss.multi_sale = (r, d) => {
  const C = 100 * r.ri(3, 20 * (d + 1)), n = r.ri(5, 10 + 10 * d), m = r.ri(Math.ceil(n / 2), n - 1), x = r.ri(2, 4), y = r.ri(1, 3);
  const ans = m * C * (10 + x) / 10 + (n - m) * pl(C, x, y) - n * C; need(ans > 0);
  return {
    q: `原価${num(C)}円の商品を${n}個仕入れ、原価の${x}割増しの定価をつけた。${m}個は定価で売れ、残りは定価の${y}割引で売った。全部売れたときの利益の合計は何円か。`,
    ans, fmt: sfx('円'), exp: `定価 = ${num(C * (10 + x) / 10)}円、値引き後の売価 = ${num(pl(C, x, y))}円\n売上 = ${num(C * (10 + x) / 10)} × ${m} + ${num(pl(C, x, y))} × ${n - m} = ${num(ans + n * C)}円\n仕入れ = ${num(C)} × ${n} = ${num(n * C)}円\n利益 = ${num(ans + n * C)} − ${num(n * C)} = ${num(ans)}円` + ans_(num(ans) + '円'),
    wrongs: [n * C * x / 10, m * C * x / 10, ans + C * (n - m) * y / 10, ans - C * (n - m) / 10, (ans + n * C) - n * C * 0.9], params: { C, n, x, m, y }
  };
};
P.profit_loss.find_discount = (r, d) => {
  const C = 100 * r.ri(5, 40 * (d + 1)), x = r.ri(2, 5), y = r.ri(1, 4), S = pl(C, x, y);
  return {
    q: `原価${num(C)}円の商品に${x}割の利益を見込んで定価をつけたが、割引して${num(S)}円で売った。定価の何割引で売ったか。`,
    ans: y, fmt: sfx('割引'), exp: `定価 = ${num(C)} × ${(10 + x) / 10} = ${num(C * (10 + x) / 10)}円\n売価 ÷ 定価 = ${num(S)} ÷ ${num(C * (10 + x) / 10)} = ${rd(S / (C * (10 + x) / 10))}\nよって ${10 - y}割で売ったので、${y}割引` + ans_(y + '割引'),
    wrongs: [x, Math.max(1, x - y), y + 1, y - 1, 10 - y], params: { C, x, S }, step: 1
  };
};

// ================= probability =================
const fracOpts = (cnt, tot) => {
  const p = fr(cnt, tot);
  return { ans: p, fmt: frs, valid: v => v[0] >= 1 && v[1] >= 1 && v[0] < v[1], wrongs: [fr(tot - cnt, tot), fr(cnt + 1, tot), fr(Math.max(cnt - 1, 1), tot), fr(cnt * 2, tot), fr(cnt, tot + 6)] };
};
const dice = n => { let a = [[]]; for (let i = 0; i < n; i++) a = a.flatMap(x => [1, 2, 3, 4, 5, 6].map(v => x.concat(v))); return a; };
P.probability.dice_sum = (r, d) => {
  const n = d === 2 ? 3 : 2, op = r.pick(d === 0 ? ['eq', 'ge', 'le'] : ['eq', 'ge', 'le']);
  const k = r.ri(n + 1, 6 * n - 1), all = dice(n);
  const cnt = all.filter(x => { const s = x.reduce((a, b) => a + b, 0); return op === 'eq' ? s === k : op === 'ge' ? s >= k : s <= k; }).length;
  need(cnt > 0 && cnt < all.length && (op === 'eq' || cnt >= 3));
  const w = { eq: 'ちょうど', ge: '以上', le: '以下' }[op];
  const o = fracOpts(cnt, all.length);
  o.wrongs.push(fr(cnt, n === 2 ? 21 : 56));
  return Object.assign(o, {
    q: `サイコロを${n}個同時に振る。出た目の和が${op === 'eq' ? k + 'になる' : k + w + 'になる'}確率を求めよ。`,
    exp: `目の出方は全部で 6^${n} = ${all.length}通り。\n和が${k}${op === 'eq' ? '' : w}になるのは ${cnt}通り。\n確率 = ${cnt}/${all.length}${frs(fr(cnt, all.length)) === cnt + '/' + all.length ? '' : ' = ' + frs(o.ans)}` + ans_(frs(o.ans)), params: { dice: n, op, k }
  });
};
P.probability.dice_product = (r, d) => {
  const op = r.pick(['mult', 'mult', 'ge']), all = dice(2);
  const k = op === 'mult' ? r.pick([2, 3, 4, 5, 6]) : r.ri(8, 30);
  const cnt = all.filter(x => op === 'mult' ? (x[0] * x[1]) % k === 0 : x[0] * x[1] >= k).length;
  need(cnt > 0 && cnt < 36);
  const o = fracOpts(cnt, 36);
  return Object.assign(o, {
    q: `サイコロを2個同時に振る。出た目の積が${op === 'mult' ? k + 'の倍数' : k + '以上'}になる確率を求めよ。`,
    exp: `目の出方は全部で36通り。\n積が${k}${op === 'mult' ? 'の倍数' : '以上'}になるのは ${cnt}通り。\n確率 = ${cnt}/36${frs(fr(cnt, 36)) === cnt + '/36' ? '' : ' = ' + frs(o.ans)}` + ans_(frs(o.ans)), params: { op, k }
  });
};
P.probability.balls = (r, d) => {
  const red = r.ri(2, 5), white = r.ri(1, 5), blue = d === 2 ? r.ri(1, 3) : 0;
  const n = d === 2 ? r.pick([2, 3]) : 2, replace = d === 0 ? true : r.f() < 0.4;
  const ev = r.pick(n === 2 ? (blue ? ['all_red', 'same', 'diff'] : ['all_red', 'same', 'diff', 'one_red']) : ['all_red', 'same', 'one_red']);
  const balls = [].concat(Array(red).fill('R'), Array(white).fill('W'), Array(blue).fill('B'));
  const test = s => ev === 'all_red' ? s.every(c => c === 'R') : ev === 'same' ? s.every(c => c === s[0]) : ev === 'diff' ? s[0] !== s[1] : s.filter(c => c === 'R').length === 1;
  const enumr = rep => {
    let cur = [{ s: [], u: [] }];
    for (let i = 0; i < n; i++) cur = cur.flatMap(z => balls.map((c, j) => ({ s: z.s.concat(c), u: z.u.concat(j) })).filter(y => rep || !z.u.includes(y.u[y.u.length - 1])));
    return fr(cur.filter(z => test(z.s)).length, cur.length);
  };
  const cur = enumr(replace); need(cur[0] > 0 && cur[0] < cur[1]);
  const alt = enumr(!replace);
  const evT = { all_red: `${n}個とも赤玉である`, same: `${n}個とも同じ色である`, diff: '2個の色が異なる', one_red: '赤玉がちょうど1個である' }[ev];
  const totN = (replace ? Array(n).fill(balls.length) : Array.from({ length: n }, (_, i) => balls.length - i)).reduce((x, y) => x * y, 1), hitN = cur[0] * totN / cur[1];
  const cnts = `赤玉${red}個、白玉${white}個` + (blue ? `、青玉${blue}個` : '');
  const tot = balls.length;
  const o = { ans: cur, fmt: frs, valid: v => v[0] >= 1 && v[1] >= 1 && v[0] < v[1], wrongs: [alt, fr(cur[1] - cur[0], cur[1]), fr(cur[0] + 1, cur[1]), fr(Math.max(1, cur[0] - 1), cur[1]), fr(red, tot)] };
  return Object.assign(o, {
    q: `袋の中に${cnts}が入っている。この袋から玉を${replace ? '1個ずつ、取り出すたびに袋へ戻しながら' : '1個ずつ、戻さずに'}${n}個取り出す。${evT}確率を求めよ。`,
    exp: `全体の取り出し方（順序を区別）は ${replace ? tot + '^' + n : Array.from({ length: n }, (_, i) => tot - i).join(' × ')} = ${totN}通り。\n条件に合う取り出し方は ${hitN}通りなので、確率 = ${hitN}/${totN}${frs(cur) === hitN + '/' + totN ? '' : ' = ' + frs(cur)}。\n${replace ? '戻す' : '戻さない'}場合なので、${replace ? '毎回の条件が同じ' : '2回目以降は残りの玉の数が変わる'}ことに注意。` + ans_(frs(cur)),
    params: { red, white, blue, n, replace, event: ev }
  });
};
P.probability.at_least_once = (r, d) => {
  const kind = d === 2 || r.f() < 0.4 ? 'die' : 'coin';
  const n = kind === 'coin' ? r.ri(2 + (d > 0), 3 + d + (d > 0)) : r.ri(2, d === 2 ? 3 : 2 + d), f = kind === 'coin' ? 2 : 6, face = r.ri(1, 6);
  const tot = f ** n, cnt = tot - (f - 1) ** n;
  const o = fracOpts(cnt, tot); o.wrongs.push(fr((f - 1) ** n, tot), fr(n, f), fr(1, f));
  return Object.assign(o, {
    q: kind === 'coin' ? `硬貨を${n}回投げるとき、少なくとも1回は表が出る確率を求めよ。` : `サイコロを${n}回振るとき、少なくとも1回は${face}の目が出る確率を求めよ。`,
    exp: `余事象（1回も出ない）の確率は (${f - 1}/${f})^${n} = ${frs(fr((f - 1) ** n, tot))}\n1 − ${frs(fr((f - 1) ** n, tot))} = ${frs(o.ans)}` + ans_(frs(o.ans)), params: { kind, n, face: kind === 'die' ? face : 0 }
  });
};
P.probability.lottery = (r, d) => {
  const N = r.ri(5, 6 + 3 * d), a = r.ri(2, N - 2), ev = r.pick(['both_hit', 'at_least_one', 'only_B', ...(d > 0 ? ['second_hit'] : [])]);
  const cnt = ev === 'both_hit' ? a * (a - 1) : ev === 'only_B' ? (N - a) * a : ev === 'second_hit' ? a * (N - 1) : N * (N - 1) - (N - a) * (N - a - 1);
  const o = fracOpts(cnt, N * (N - 1));
  const evT = { both_hit: '2人とも当たる', at_least_one: '少なくとも1人が当たる', only_B: 'Bだけが当たる', second_hit: 'Bが当たる' }[ev];
  const A1 = fr(a, N);
  o.wrongs.push(fr(a * a, N * N), fr(a * (a - 1), N * N), fr(N * N - (N - a) ** 2, N * N), fr(a * a, N * (N - 1)));
  return Object.assign(o, {
    q: `${N}本のくじの中に当たりが${a}本入っている。AとBがこの順に1本ずつくじを引く（引いたくじは戻さない）。${evT}確率を求めよ。`,
    exp: `AとBの引き方は ${N} × ${N - 1} = ${N * (N - 1)}通り。\n${evT}引き方は ${cnt}通り${ev === 'at_least_one' ? `（全体から2人ともはずれる ${N - a} × ${N - a - 1} = ${(N - a) * (N - a - 1)}通りを引く）` : ''}。\n確率 = ${cnt}/${N * (N - 1)} = ${frs(o.ans)}` + (ev === 'second_hit' ? `\n（くじ引きは順番によらず当たる確率は同じ ${frs(A1)}）` : '') + ans_(frs(o.ans)), params: { N, a, event: ev }
  });
};

// ================= combinations =================
const fact = n => n <= 1 ? 1 : n * fact(n - 1);
const nPr = (n, k) => fact(n) / fact(n - k), nCr = (n, k) => fact(n) / fact(k) / fact(n - k);
P.combinations.perm = (r, d) => {
  const n = r.ri(4 + d, Math.min(8, 5 + 2 * d)), k = r.ri(2, Math.min(n - 1, 3 + d));
  const ans = nPr(n, k);
  return { q: `${n}人の中から${k}人を選んで、1列に並べる。並べ方は何通りか。`, ans, fmt: sfx('通り'), exp: `${n}P${k} = ${Array.from({ length: k }, (_, i) => n - i).join(' × ')} = ${ans}` + ans_(ans + '通り'), wrongs: [nCr(n, k), fact(n), n ** k, nPr(n, k - 1), nPr(n, k) * k], params: { n, k } };
};
P.combinations.comb = (r, d) => {
  const n = r.ri(5, Math.min(8, 6 + d + (d > 0))), k = r.ri(2, Math.min(n - 2, 4));
  const ans = nCr(n, k);
  return { q: `${n}人の候補者の中から、委員を${k}人選ぶ。選び方は何通りか。`, ans, fmt: sfx('通り'), exp: `${n}C${k} = ${Array.from({ length: k }, (_, i) => n - i).join(' × ')} ÷ ${fact(k)} = ${ans}` + ans_(ans + '通り'), wrongs: [nPr(n, k), nCr(n, k - 1) + 1, fact(n) / fact(n - k + 1), n * k, nCr(n, k + 1)], params: { n, k } };
};
P.combinations.comb_gender = (r, d) => {
  const m = r.ri(3, 5 + d), w = r.ri(3, 5 + d), a = r.ri(1, 2 + (d > 0)), b = r.ri(1, 2 + (d > 0)); need(a < m && b < w);
  const ans = nCr(m, a) * nCr(w, b);
  return { q: `男性${m}人、女性${w}人のグループから、男性${a}人と女性${b}人を選んで委員会を作る。選び方は何通りか。`, ans, fmt: sfx('通り'), exp: `男性：${m}C${a} = ${nCr(m, a)}通り、女性：${w}C${b} = ${nCr(w, b)}通り\n積の法則より ${nCr(m, a)} × ${nCr(w, b)} = ${ans}` + ans_(ans + '通り'), wrongs: [nCr(m, a) + nCr(w, b), nCr(m + w, a + b), nPr(m, a) * nPr(w, b), nCr(m, a) * nCr(w, b) * 2, nCr(m + w, a) ], params: { m, w, a, b } };
};
P.combinations.circular = (r, d) => {
  const n = r.ri(4, 5 + d);
  const ans = fact(n - 1);
  return { q: `${n}人が円形のテーブルに着席する。回転して重なる並び方は同じものとみなすとき、座り方は何通りか。`, ans, fmt: sfx('通り'), exp: `1人の位置を固定すると、残り${n - 1}人の並び方は (${n}−1)! = ${ans}` + ans_(ans + '通り'), wrongs: [fact(n), fact(n - 2), fact(n) / 2, fact(n - 1) / 2, fact(n - 1) * 2], params: { n } };
};
P.combinations.multiset_perm = (r, d) => {
  const sets = [[2, 1, 1], [2, 2, 1], [3, 1, 1], [3, 2], [2, 2, 2], [3, 2, 1], [2, 2, 1, 1], [3, 2, 2], [4, 2, 1], [3, 3, 1]];
  const cs = r.pick(sets.slice(0, 4 + d * 3 + (d === 2 ? 0 : 0))); const L = 'ABCD'.slice(0, cs.length);
  const word = cs.map((c, i) => L[i].repeat(c)).join(''), n = word.length;
  const ans = cs.reduce((a, c) => a / fact(c), fact(n));
  return { q: `「${word}」の${n}文字をすべて使って1列に並べる。異なる文字列は何通りできるか。`, ans, fmt: sfx('通り'), exp: `${n}文字を並べる ${n}! を、同じ文字の並べ替え ${cs.filter(c => c > 1).map(c => c + '!').join('・')} で割る。\n${fact(n)} ÷ ${cs.map(fact).reduce((a, b) => a * b, 1)} = ${ans}` + ans_(ans + '通り'), wrongs: [fact(n), fact(n) / Math.max(...cs), nCr(n, 2), ans * 2, ans + n], params: { word } };
};
P.combinations.adjacent = (r, d) => {
  const n = r.ri(4, 6 + d), ans = 2 * fact(n - 1);
  return { q: `${n}人が1列に並ぶとき、AさんとBさんが隣り合う並び方は何通りか。`, ans, fmt: sfx('通り'), exp: `AとBを1組にまとめて ${n - 1}個を並べる：(${n}−1)! = ${fact(n - 1)}通り\nA・Bの順序が2通りなので ${fact(n - 1)} × 2 = ${ans}` + ans_(ans + '通り'), wrongs: [fact(n - 1), fact(n), fact(n) - ans, fact(n - 2) * 2, fact(n) / 2], params: { n } };
};
P.combinations.not_adjacent = (r, d) => {
  const n = r.ri(4, 6 + d), ans = fact(n) - 2 * fact(n - 1);
  return { q: `${n}人が1列に並ぶとき、AさんとBさんが隣り合わない並び方は何通りか。`, ans, fmt: sfx('通り'), exp: `全体 ${n}! = ${fact(n)}通り\nAとBが隣り合う並び方は 2 × ${fact(n - 1)} = ${2 * fact(n - 1)}通り\n${fact(n)} − ${2 * fact(n - 1)} = ${ans}` + ans_(ans + '通り'), wrongs: [2 * fact(n - 1), fact(n - 1), fact(n) - fact(n - 1), fact(n) / 2, fact(n - 2) * (n - 1)], params: { n } };
};
P.combinations.include_person = (r, d) => {
  const n = r.ri(5, 6 + d), k = r.ri(2, 4); need(k < n - 1);
  const ans = nCr(n - 1, k - 1);
  return { q: `${n}人の中から${k}人の代表を選ぶとき、特定のAさんが必ず含まれる選び方は何通りか。`, ans, fmt: sfx('通り'), exp: `Aさんは確定なので、残り${n - 1}人から${k - 1}人を選ぶ。\n${n - 1}C${k - 1} = ${ans}` + ans_(ans + '通り'), wrongs: [nCr(n, k), nCr(n - 1, k), nCr(n, k) - nCr(n - 1, k - 1), nCr(n - 1, k - 1) * k, nCr(n, k - 1)], params: { n, k } };
};

// ================= inference =================
const NAMES = ['A', 'B', 'C', 'D', 'E', 'F'];
const perms = a => a.length <= 1 ? [a] : a.flatMap((x, i) => perms(a.slice(0, i).concat(a.slice(i + 1))).map(p => [x].concat(p)));
const posMap = o => { const m = {}; o.forEach((x, i) => m[x] = i + 1); return m; };
const cText = c => ({
  before: `${c[1]}は${c[2]}より先にゴールした`, right_after: `${c[1]}は${c[2]}の直後にゴールした`,
  between: `${c[1]}と${c[2]}の間にちょうど${c[3]}人がゴールした`, pos: `${c[1]}は${c[2]}番目にゴールした`,
  not_pos: `${c[1]}は${c[2]}番目にゴールしていない`, adj: `${c[1]}と${c[2]}は連続してゴールした`
}[c[0]]);
const holds = (c, p) => {
  switch (c[0]) {
    case 'before': return p[c[1]] < p[c[2]];
    case 'right_after': return p[c[1]] === p[c[2]] + 1;
    case 'between': return Math.abs(p[c[1]] - p[c[2]]) === c[3] + 1;
    case 'pos': return p[c[1]] === c[2];
    case 'not_pos': return p[c[1]] !== c[2];
    case 'adj': return Math.abs(p[c[1]] - p[c[2]]) === 1;
  }
};
const allConds = (names, n) => {
  const o = [];
  for (const a of names) for (const b of names) if (a !== b) { o.push(['before', a, b], ['right_after', a, b]); }
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
    o.push(['adj', names[i], names[j]]);
    for (let k = 1; k <= n - 2; k++) o.push(['between', names[i], names[j], k]);
  }
  for (const a of names) for (let p = 1; p <= n; p++) o.push(['pos', a, p], ['not_pos', a, p]);
  return o;
};
function genOrder(r, n, maxc, allowPos) {
  const names = NAMES.slice(0, n), all = perms(names), hid = r.pick(all), hp = posMap(hid);
  const pool = r.shuf(allConds(names, n).filter(c => holds(c, hp) && (allowPos || c[0] !== 'pos')));
  let cur = all; const conds = [];
  for (const c of pool) {
    const nx = cur.filter(o => holds(c, posMap(o)));
    if (nx.length < cur.length) { conds.push(c); cur = nx; if (cur.length === 1) break; if (conds.length >= maxc) break; }
  }
  need(cur.length === 1);
  return { names, hid, conds };
}
const ordTxt = o => o.join(' → ');
function infOrder(r, d, ask) {
  const n = [4, 5, 5][d] + (d === 2 && r.f() < 0.5 ? 1 : 0), { names, hid, conds } = genOrder(r, n, [4, 5, 6][d], d === 0);
  need(conds.length >= 2);
  const head = `A〜${names[n - 1]}の${n}人が競走し、順にゴールした（同時ゴールはない）。次の条件がわかっている。\n` + conds.map((c, i) => `(${i + 1}) ${cText(c)}`).join('\n') + '\n';
  const exp0 = `条件を満たすゴール順は1通りに決まる：${ordTxt(hid)}（左が1番目）\n`;
  if (ask === 'pos') {
    const who = r.pick(names), p = hid.indexOf(who) + 1;
    const opts = r.shuf(names.map((_, i) => i + 1).filter(i => i !== p)).slice(0, n >= 5 ? 4 : 3).map(i => i + '番目');
    if (n < 5) opts.push('決定できない');
    const texts = r.shuf([p + '番目', ...opts]);
    return { q: head + `${who}は何番目にゴールしたか。`, texts, correct: texts.indexOf(p + '番目'), av: p, exp: exp0 + `${who}は${p}番目` + ans_(p + '番目'), params: { names, conds, ask: 'pos', who } };
  }
  const p = r.ri(1, n), who = hid[p - 1];
  const others = r.shuf(names.filter(x => x !== who)).slice(0, n >= 5 ? 4 : 3);
  if (n < 5) others.push('決定できない');
  const texts = r.shuf([who, ...others]);
  return { q: head + `${p}番目にゴールしたのは誰か。`, texts, correct: texts.indexOf(who), av: names.indexOf(who), exp: exp0 + `${p}番目は${who}` + ans_(who), params: { names, conds, ask: 'who', p } };
}
P.inference.order_pos_of = (r, d) => infOrder(r, d, 'pos');
P.inference.order_who_at = (r, d) => infOrder(r, d, 'who');
function infCertain(r, d, mode) {
  const n = 5, names = NAMES.slice(0, n), all = perms(names), hid = r.pick(all), hp = posMap(hid);
  const pool = r.shuf(allConds(names, n).filter(c => holds(c, hp)));
  let cur = all; const conds = [];
  const cap = [14, 9, 6][d];
  for (const c of pool) {
    const nx = cur.filter(o => holds(c, posMap(o)));
    if (nx.length < cur.length && nx.length >= 2) { conds.push(c); cur = nx; if (cur.length <= cap && conds.length >= 2) break; }
    if (conds.length >= 5) break;
  }
  need(cur.length >= 2 && cur.length <= cap && conds.length >= 2);
  const st = c => { const k = cur.filter(o => holds(c, posMap(o))).length; return k === cur.length ? 'all' : k === 0 ? 'none' : 'some'; };
  const given = new Set(conds.map(cText));
  const cand = r.shuf(allConds(names, n)).filter(c => !given.has(cText(c)));
  const tgt = cand.filter(c => st(c) === (mode === 'true' ? 'all' : 'none'));
  const oth = cand.filter(c => st(c) !== (mode === 'true' ? 'all' : 'none') && (mode === 'true' ? true : true));
  need(tgt.length > 0);
  const t = r.pick(tgt), seen = new Set([cText(t)]), others = [];
  for (const c of oth) { if (!seen.has(cText(c))) { seen.add(cText(c)); others.push(c); } if (others.length === 4) break; }
  need(others.length === 4);
  const stmts = r.shuf([t, ...others]), correct = stmts.findIndex(c => cText(c) === cText(t));
  const ce = (c, want) => { const o = cur.find(o => holds(c, posMap(o)) === want); return o ? ordTxt(o) : null; };
  const lines = stmts.map((c, i) => {
    if (i === correct) return `・${cText(c)}：条件を満たす${cur.length}通りの並びのすべてで${mode === 'true' ? '成り立つ' : '成り立たない'}。`;
    return `・${cText(c)}：${mode === 'true' ? `成り立たない並びがある（例：${ce(c, false)}）` : `成り立つ並びがある（例：${ce(c, true)}）`}。`;
  });
  return {
    q: `A〜Eの5人が競走し、順にゴールした（同時ゴールはない）。次の条件がわかっている。\n` + conds.map((c, i) => `(${i + 1}) ${cText(c)}`).join('\n') + `\nこのとき、${mode === 'true' ? '確実に言える' : '確実に誤りであると言える'}ものはどれか。`,
    texts: stmts.map(cText), correct, av: correct, exp: `条件を満たす並びは${cur.length}通りある。\n` + lines.join('\n') + ans_(cText(t)), params: { names, conds, stmts, mode }
  };
}
P.inference.certain_true = (r, d) => infCertain(r, d, 'true');
P.inference.certain_false = (r, d) => infCertain(r, d, 'false');

// ================= table_graph =================
const THEMES = [
  { title: '地域別 電力使用量（百万kWh）', rows: ['北部', '中部', '南部', '東部', '西部', '沿岸部'], cols: ['2021年度', '2022年度', '2023年度', '2024年度', '2025年度'], unit: '百万kWh' },
  { title: '用途別 新築着工床面積（千m²）', rows: ['住宅', '事務所', '店舗', '工場', '学校', '病院'], cols: ['2021年度', '2022年度', '2023年度', '2024年度', '2025年度'], unit: '千m²' },
  { title: '工種別 年間施工件数（件）', rows: ['基礎', '躯体', '外装', '内装', '設備', '外構'], cols: ['2021年度', '2022年度', '2023年度', '2024年度', '2025年度'], unit: '件' }
];
const series = (r, k, lo, hi) => {
  for (let t = 0; t < 60; t++) {
    let v = 20 * r.ri(lo, hi); const out = [v]; let ok = true;
    for (let j = 1; j < k && ok; j++) {
      const gs = [-10, -5, 5, 10, 15, 20, 25].filter(g => Number.isInteger(v * (100 + g) / 100));
      if (!gs.length) ok = false; else { v = v * (100 + r.pick(gs)) / 100; out.push(v); }
    }
    if (ok) return out;
  }
  throw RETRY;
};
function tbl(r, d, kind) {
  const th = r.pick(THEMES), nr = d === 0 ? 5 : r.pick([5, 6]), nc = [3, 4, 5][d];
  const rows = r.shuf(th.rows).slice(0, nr), cols = th.cols.slice(5 - nc);
  const values = rows.map(() => series(r, nc, 10, 60));
  const mkT = () => ({ caption: th.title, headers: ['区分', ...cols], rows: rows.map((n, i) => [n, ...values[i]]) });
  return { th, rows, cols, values, nr, nc, mkT };
}
P.table_graph.share = (r, d) => {
  const th = r.pick(THEMES), nr = r.pick([5, 6]), nc = [2, 3, 4][d];
  const rows = r.shuf(th.rows).slice(0, nr), cols = th.cols.slice(5 - nc), c = r.ri(0, nc - 1);
  const T = r.pick([200, 250, 500, 1000]);
  const col = []; let rest = T;
  for (let i = 0; i < nr - 1; i++) { const v = 5 * Math.max(2, Math.round(T / nr * (0.5 + r.f()) / 5)); col.push(v); rest -= v; }
  need(rest >= 10); col.push(rest);
  const values = rows.map((_, i) => cols.map((_, j) => j === c ? col[i] : 5 * r.ri(10, Math.round(T / 5))));
  const i = r.ri(0, nr - 1), v = col[i]; need(v * 1000 % T === 0);
  const ans = v * 100 / T;
  const mx = Math.max(...col);
  return {
    q: `次の表は「${th.title}」である。${cols[c]}の${rows[i]}は、${cols[c]}の全${nr}区分の合計に対して何%を占めるか。`,
    table: { caption: th.title, headers: ['区分', ...cols], rows: rows.map((n, k) => [n, ...values[k]]) },
    ans, fmt: sfx('%'), gap: 0.1, step: ans * 0.25,
    wrongs: [v * 100 / (T - v), v * 100 / mx, v * 100 / (T / nr), ...col.filter((_, k) => k !== i).slice(0, 2).map(x => x * 100 / T), v * 100 / (T + col[0])],
    exp: `${cols[c]}の合計 = ${col.join(' + ')} = ${T}\n${rows[i]} ÷ 合計 = ${v} ÷ ${T} × 100 = ${num(ans)}%` + ans_(num(ans) + '%'),
    params: { rows, cols, values, col: c, row: i }
  };
};
P.table_graph.growth = (r, d) => {
  const t = tbl(r, Math.max(d, 1), 'g'); const nc = t.nc;
  const cand = []; t.values.forEach((s, i) => { for (let j = 1; j < nc; j++) if (s[j] > s[j - 1]) cand.push([i, j]); });
  need(cand.length > 0);
  const [i, j] = r.pick(cand), a = t.values[i][j - 1], b = t.values[i][j], ans = (b - a) * 100 / a;
  return {
    q: `次の表は「${t.th.title}」である。${t.rows[i]}の${t.cols[j]}は、前年度（${t.cols[j - 1]}）と比べて何%増加したか。`, table: t.mkT(),
    ans, fmt: sfx('%'), gap: 0.1, step: Math.max(2, Math.round(ans * 0.25)),
    wrongs: [b - a, b * 100 / a, (b - a) * 100 / b, (b - a) * 50 / a, a * 100 / b],
    exp: `増加率 = (${b} − ${a}) ÷ ${a} × 100 = ${b - a} ÷ ${a} × 100 = ${num(ans)}%` + ans_(num(ans) + '%'),
    params: { rows: t.rows, cols: t.cols, values: t.values, row: i, col: j }
  };
};
P.table_graph.argmax = (r, d) => {
  const t = tbl(r, Math.max(d, 1), 'a'); const j = r.ri(1, t.nc - 1), kind = r.pick(['rate', 'amount']);
  const sc = t.values.map(s => kind === 'rate' ? (s[j] - s[j - 1]) / s[j - 1] : s[j] - s[j - 1]);
  const mx = Math.max(...sc); need(sc.filter(x => Math.abs(x - mx) < 1e-9).length === 1);
  const w = sc.findIndex(x => x === mx), others = r.shuf(t.rows.map((_, i) => i).filter(i => i !== w)).slice(0, 4);
  const texts = r.shuf([w, ...others]).map(i => t.rows[i]);
  const calc = t.rows.map((n, i) => `${n}：${kind === 'rate' ? `(${t.values[i][j]}−${t.values[i][j - 1]})÷${t.values[i][j - 1]}×100 = ${num(sc[i] * 100)}%` : `${t.values[i][j]}−${t.values[i][j - 1]} = ${String(t.values[i][j] - t.values[i][j - 1]).replace('-', '−')}`}`).join('\n');
  return {
    q: `次の表は「${t.th.title}」である。${t.cols[j]}について、前年度（${t.cols[j - 1]}）からの${kind === 'rate' ? '増加率（減少の場合はマイナス）が最も大きい' : '増加量（減少の場合はマイナス）が最も大きい'}区分はどれか。`, table: t.mkT(),
    texts, correct: texts.indexOf(t.rows[w]), av: w, exp: calc + `\n最大は${t.rows[w]}` + ans_(t.rows[w]),
    params: { rows: t.rows, cols: t.cols, values: t.values, col: j, kind }
  };
};
const sTxt = (s, rows, cols) => ({
  gt: `${rows[s[1]]}の${cols[s[3]]}は、${rows[s[2]]}の${cols[s[3]]}より大きい`,
  inc_all: `${rows[s[1]]}は、表の期間を通じて毎年度増加している`,
  total_gt: `全区分の合計は、${cols[s[1]]}の方が${cols[s[2]]}より大きい`,
  max_item: `${cols[s[1]]}で最も大きいのは${rows[s[2]]}である`,
  double: `${rows[s[1]]}の${cols[s[3]]}は、${cols[s[2]]}の2倍以上である`
}[s[0]]);
const sTrue = (s, V) => {
  switch (s[0]) {
    case 'gt': return V[s[1]][s[3]] > V[s[2]][s[3]];
    case 'inc_all': return V[s[1]].every((x, j) => j === 0 || x > V[s[1]][j - 1]);
    case 'total_gt': return V.reduce((a, x) => a + x[s[1]], 0) > V.reduce((a, x) => a + x[s[2]], 0);
    case 'max_item': return V.every((x, i) => i === s[2] || x[s[1]] < V[s[2]][s[1]]);
    case 'double': return V[s[1]][s[3]] >= 2 * V[s[1]][s[2]];
  }
};
P.table_graph.statement = (r, d) => {
  const t = tbl(r, Math.max(d, 1), 's'), nc = t.nc, nr = t.nr, V = t.values;
  const cands = [];
  for (let k = 0; k < 40; k++) {
    const i = r.ri(0, nr - 1); let j = r.ri(0, nr - 1); if (i === j) continue;
    const c = r.ri(0, nc - 1), c2 = r.ri(0, nc - 1);
    cands.push(['gt', i, j, c], ['inc_all', i], c !== c2 ? ['total_gt', c, c2] : ['inc_all', j], ['max_item', c, i], c < c2 ? ['double', i, c, c2] : ['gt', j, i, c]);
  }
  const seen = new Set(), uniq = cands.filter(s => { const k = sTxt(s, t.rows, t.cols); if (seen.has(k)) return false; seen.add(k); return true; });
  const T = uniq.filter(s => sTrue(s, V)), F = r.shuf(uniq.filter(s => !sTrue(s, V)));
  need(T.length >= 1 && F.length >= 4);
  const tr = r.pick(T), stm = r.shuf([tr, ...F.slice(0, 4)]), correct = stm.indexOf(tr);
  const lines = stm.map((s, i) => `・${sTxt(s, t.rows, t.cols)}：${i === correct ? '正しい' : '誤り'}`);
  return {
    q: `次の表は「${t.th.title}」である。表から読み取れることとして正しいものはどれか。`, table: t.mkT(), texts: stm.map(s => sTxt(s, t.rows, t.cols)), correct, av: correct,
    exp: lines.join('\n') + ans_(sTxt(tr, t.rows, t.cols)), params: { rows: t.rows, cols: t.cols, values: V, stmts: stm }
  };
};

// ================= sets =================
const SETSTORY = [['電車通勤', 'バス通勤'], ['国内旅行の経験がある', '海外旅行の経験がある'], ['英語が得意', '数学が得意'], ['CADを使える', '構造計算ソフトを使える']];
const R2 = (r, d) => { const k = d + 1; return { x: r.ri(3, 12 * k), y: r.ri(3, 12 * k), z: r.ri(2, 10 * k), w: r.ri(2, 8 * k) }; };
P.sets.two_both = (r, d) => {
  const { x, y, z, w } = R2(r, d), N = x + y + z + w, a = x + z, b = y + z, s = r.pick(SETSTORY);
  return { q: `ある部署の社員${N}人にアンケートをとった。「${s[0]}」と答えた人は${a}人、「${s[1]}」と答えた人は${b}人、どちらにも当てはまらない人は${w}人であった。両方に当てはまる人は何人か。`, ans: z, fmt: sfx('人'), exp: `少なくとも一方に当てはまる人 = ${N} − ${w} = ${N - w}人\n両方 = ${a} + ${b} − ${N - w} = ${z}人` + ans_(z + '人'), wrongs: [a + b, N - w, Math.abs(a - b), a + b - N, z + 2], params: { N, a, b, w }, step: 1 };
};
P.sets.two_neither = (r, d) => {
  const { x, y, z, w } = R2(r, d), N = x + y + z + w, a = x + z, b = y + z, s = r.pick(SETSTORY);
  return { q: `ある部署の社員${N}人にアンケートをとった。「${s[0]}」と答えた人は${a}人、「${s[1]}」と答えた人は${b}人で、両方に当てはまる人は${z}人であった。どちらにも当てはまらない人は何人か。`, ans: w, fmt: sfx('人'), exp: `少なくとも一方 = ${a} + ${b} − ${z} = ${a + b - z}人\nどちらでもない = ${N} − ${a + b - z} = ${w}人` + ans_(w + '人'), wrongs: [N - a - b, N - a - b + 2 * z, N - a - b + z, N - (a + b), w + 3], params: { N, a, b, z }, step: 1 };
};
P.sets.two_only = (r, d) => {
  const { x, y, z, w } = R2(r, d), N = x + y + z + w, a = x + z, b = y + z, s = r.pick(SETSTORY);
  return { q: `ある部署の社員${N}人にアンケートをとった。「${s[0]}」と答えた人は${a}人、「${s[1]}」と答えた人は${b}人、どちらにも当てはまらない人は${w}人であった。「${s[0]}」だけに当てはまる人は何人か。`, ans: x, fmt: sfx('人'), exp: `少なくとも一方 = ${N} − ${w} = ${N - w}人\n両方 = ${a} + ${b} − ${N - w} = ${z}人\n「${s[0]}」だけ = ${a} − ${z} = ${x}人` + ans_(x + '人'), wrongs: [a, y, a - b, N - w - b + z, x + z + 1], params: { N, a, b, w }, step: 1 };
};
const R3 = (r, d) => { const k = d + 1, g = () => r.ri(2, 7 * k); return { a: g(), b: g(), c: g(), ab: g(), bc: g(), ca: g(), abc: r.ri(1, 6 * k), w: r.ri(2, 8 * k) }; };
const three = (r, d, kind) => {
  const { a, b, c, ab, bc, ca, abc, w } = R3(r, d), A = a + ab + ca + abc, B = b + ab + bc + abc, C = c + bc + ca + abc;
  const AB = ab + abc, BC = bc + abc, CA = ca + abc, U = a + b + c + ab + bc + ca + abc, N = U + w;
  const sn = ['読書', '映画鑑賞', 'スポーツ'];
  const head = `ある学科の学生${N}人に趣味を尋ねた。「${sn[0]}」が${A}人、「${sn[1]}」が${B}人、「${sn[2]}」が${C}人。「${sn[0]}と${sn[1]}」の両方が${AB}人、「${sn[1]}と${sn[2]}」の両方が${BC}人、「${sn[2]}と${sn[0]}」の両方が${CA}人（いずれも3つとも該当する人を含む）、3つすべてが${abc}人であった。`;
  let q, ans, exp, wr;
  const ie = `${A} + ${B} + ${C} − ${AB} − ${BC} − ${CA} + ${abc} = ${U}`;
  if (kind === 'union') { q = '少なくとも1つに当てはまる人は何人か。'; ans = U; exp = `包除原理：${ie}人`; wr = [U - abc, U + abc, A + B + C - AB - BC - CA, A + B + C, N]; }
  else if (kind === 'neither') { q = '3つのどれにも当てはまらない人は何人か。'; ans = w; exp = `少なくとも1つ：${ie}人\nどれも該当しない = ${N} − ${U} = ${w}人`; wr = [N - (U - abc), N - (A + B + C - AB - BC - CA), N - (U + abc), N - A - B - C, w + 3]; }
  else { q = 'ちょうど1つだけに当てはまる人は何人か。'; ans = a + b + c; exp = `ちょうど1つ = ${A} + ${B} + ${C} − 2×(${AB} + ${BC} + ${CA}) + 3×${abc} = ${ans}人`; wr = [A + B + C - AB - BC - CA, U - abc, A + B + C - 2 * (AB + BC + CA), a + b + c + abc, ans + 3]; }
  return { q: head + q, ans, fmt: sfx('人'), exp: exp + ans_(ans + '人'), wrongs: wr, params: { N, A, B, C, AB, BC, CA, ABC: abc, kind }, step: 1 };
};
['union', 'neither', 'exactly_one'].forEach(k => { P.sets['three_' + k] = (r, d) => { return three(r, d, k); }; });

// ================= work_rate =================
const workStory = ['A', 'B', 'C'];
P.work_rate.joint = (r, d) => {
  const n = d === 2 ? 3 : 2, rates = Array.from({ length: n }, () => r.ri(1, 6)), S = rates.reduce((a, b) => a + b, 0), days = r.ri(2, 8 + 4 * d), L = days * S;
  need(rates.every(x => L % x === 0) && new Set(rates).size === n);
  const ds = rates.map(x => L / x); need(ds.every(x => x <= 60));
  const ans = days;
  return {
    q: `ある仕事を、${ds.map((x, i) => `${workStory[i]}が1人ですると${x}日`).join('、')}かかる。${n === 2 ? '2人' : '3人'}で一緒にこの仕事をすると、何日で終わるか。`, ans, fmt: sfx('日'),
    exp: `全体を${L}とおくと、1日の仕事量は ${ds.map((x, i) => `${workStory[i]}：${L / x}`).join('、')}\n合計 ${S}/日なので ${L} ÷ ${S} = ${days}日` + ans_(days + '日'),
    wrongs: [ds.reduce((a, b) => a + b, 0) / n, Math.min(...ds) / 2, ds[0] + ds[1], ds[0] * ds[1] / (ds[0] + ds[1]) + 1, days + 1], params: { days: ds }, step: 1
  };
};
P.work_rate.handoff = (r, d) => {
  const x = r.pick([10, 12, 15, 20, 24, 30, 40]), y = r.pick([12, 15, 18, 20, 24, 30, 36, 40]), p = r.ri(2, x - 2);
  need((x - p) * y % x === 0 && x !== y);
  const ans = (x - p) * y / x;
  return {
    q: `ある仕事を、Aだけですると${x}日、Bだけですると${y}日かかる。最初にAだけが${p}日働き、残りをBだけで仕上げた。Bは何日働いたか。`, ans, fmt: sfx('日'),
    exp: `Aが${p}日で終えた割合は ${p}/${x}。残りは ${x - p}/${x}。\nBは全体を${y}日でするので、${y} × ${x - p}/${x} = ${ans}日` + ans_(ans + '日'),
    wrongs: [p * y / x, x - p, y - p, (y + x) / 2 - p, y * (x - p) / (x + y) + 1], params: { x, y, p }, step: 1
  };
};
P.work_rate.tank = (r, d) => {
  const ra = r.ri(2, 8), rb = r.ri(1, ra - 1), days = r.ri(2, 10 + 5 * d), L = days * (ra - rb);
  need(L % ra === 0 && L % rb === 0); const x = L / ra, y = L / rb; need(y <= 90);
  return {
    q: `空の水槽に、給水管だけを開くと${x}分で満水になる。また、満水の水槽は、排水管だけを開くと${y}分で空になる。給水管と排水管を両方開いて空の水槽に水を入れると、満水になるまで何分かかるか。`, ans: days, fmt: sfx('分'),
    exp: `満水を${L}とおくと、給水は毎分${ra}、排水は毎分${rb}\n実際の増加は毎分 ${ra} − ${rb} = ${ra - rb}\n${L} ÷ ${ra - rb} = ${days}分` + ans_(days + '分'),
    wrongs: [x * y / (x + y) , x + y, y - x, (x + y) / 2, days + x], params: { x, y }, step: 1
  };
};
P.work_rate.end_day = (r, d) => {
  const x = r.ri(3, 12 + 8 * d), y = r.ri(x + 1, 15 + 10 * d);
  const tot = x * y / (x + y); need(!isInt(tot * (x + y) / (x + y)) || !Number.isInteger(x * y / (x + y)));
  need(!Number.isInteger(x * y / (x + y)));
  const ans = Math.ceil(x * y / (x + y));
  return {
    q: `ある仕事を、Aだけですると${x}日、Bだけですると${y}日かかる。2人で毎日一緒に働いて仕事を始めたとき、仕事が終わるのは何日目か。（1日単位で数え、終わる日も1日と数える）`, ans, fmt: sfx('日目'),
    exp: `全体を${x * y}とおくと、Aは毎日${y}、Bは毎日${x}、合計 ${x + y}/日\n${x * y} ÷ ${x + y} = ${num(x * y / (x + y))} 日 → 切り上げて${ans}日目` + ans_(ans + '日目'),
    wrongs: [ans - 1, ans + 1, Math.round((x + y) / 2), Math.min(x, y) - 1, ans + 2], params: { x, y }, step: 1, valid: v => v >= 1
  };
};

// ================= concentration =================
P.concentration.mix = (r, d) => {
  const a = 50 * r.ri(1, 4 + 2 * d), b = 50 * r.ri(1, 4 + 2 * d), p = r.ri(2, 8 + 4 * d), q = r.ri(p + 1, 12 + 6 * d);
  need((a * p + b * q) * 10 % (a + b) === 0);
  const ans = (a * p + b * q) / (a + b);
  return {
    q: `${p}%の食塩水${a}gと、${q}%の食塩水${b}gを混ぜた。できた食塩水の濃度は何%か。`, ans, fmt: sfx('%'),
    exp: `食塩の量：${a} × ${p}/100 = ${num(a * p / 100)}g、${b} × ${q}/100 = ${num(b * q / 100)}g（合計 ${num((a * p + b * q) / 100)}g）\n食塩水の量：${a + b}g\n濃度 = ${num((a * p + b * q) / 100)} ÷ ${a + b} × 100 = ${num(ans)}%` + ans_(num(ans) + '%'),
    wrongs: [(p + q) / 2, (a * p + b * q) / (a * b), q - p, (a * q + b * p) / (a + b), ans + 1], params: { a, b, p, q }, step: 1
  };
};
P.concentration.add_water = (r, d) => {
  const a = 50 * r.ri(2, 8 + 4 * d), p = r.ri(4, 20), w = 10 * r.ri(2, 20 + 10 * d);
  need(a * p * 10 % (a + w) === 0);
  const ans = a * p / (a + w);
  return {
    q: `${p}%の食塩水${a}gに、水${w}gを加えた。できた食塩水の濃度は何%か。`, ans, fmt: sfx('%'),
    exp: `食塩の量は変わらない：${a} × ${p}/100 = ${num(a * p / 100)}g\n食塩水は ${a} + ${w} = ${a + w}g\n濃度 = ${num(a * p / 100)} ÷ ${a + w} × 100 = ${num(ans)}%` + ans_(num(ans) + '%'),
    wrongs: [a * p / w, p * w / (a + w), p - w / 10, a * p / (a - w > 0 ? a - w : a + 2 * w), p / 2], params: { a, p, w }, step: 1
  };
};
P.concentration.evaporate = (r, d) => {
  const a = 50 * r.ri(4, 10 + 4 * d), p = r.ri(3, 15), w = 10 * r.ri(2, Math.floor(a / 20));
  need(w < a && a * p * 10 % (a - w) === 0);
  const ans = a * p / (a - w);
  return {
    q: `${p}%の食塩水${a}gから、水を${w}g蒸発させた。残った食塩水の濃度は何%か。`, ans, fmt: sfx('%'),
    exp: `食塩の量は変わらない：${a} × ${p}/100 = ${num(a * p / 100)}g\n蒸発後の食塩水は ${a} − ${w} = ${a - w}g\n濃度 = ${num(a * p / 100)} ÷ ${a - w} × 100 = ${num(ans)}%` + ans_(num(ans) + '%'),
    wrongs: [a * p / (a + w), p * (a - w) / a, p + w / 10, p * 2, a * p / w], params: { a, p, w }, step: 1
  };
};
P.concentration.target_water = (r, d) => {
  const a = 100 * r.ri(1, 3 + d), q = r.pick([2, 3, 4, 5, 6, 8, 10]), p = q + r.ri(1, 8 + 2 * d);
  need((a * (p - q)) % q === 0);
  const ans = a * (p - q) / q;
  return {
    q: `${p}%の食塩水${a}gに水を加えて、${q}%の食塩水にしたい。水を何g加えればよいか。`, ans, fmt: sfx('g'),
    exp: `食塩の量：${a} × ${p}/100 = ${num(a * p / 100)}g\n${q}%にするには食塩水全体が ${num(a * p / 100)} ÷ ${q}/100 = ${num(a * p / q)}g\n加える水 = ${num(a * p / q)} − ${a} = ${num(ans)}g` + ans_(num(ans) + 'g'),
    wrongs: [a * p / q, a * (p - q) / p, a * q / p, a * (p - q) / 100, ans + 50], params: { a, p, q }, step: 50
  };
};
P.concentration.target_mix = (r, d) => {
  const a = 100 * r.ri(1, 4 + d), p = r.ri(2, 6), q = r.ri(p + 4, 18), t = r.ri(p + 1, q - 1);
  need((a * (t - p)) % (q - t) === 0);
  const ans = a * (t - p) / (q - t);
  return {
    q: `${p}%の食塩水${a}gに、${q}%の食塩水を混ぜて${t}%の食塩水にしたい。${q}%の食塩水を何g混ぜればよいか。`, ans, fmt: sfx('g'),
    exp: `混ぜる量を□gとすると、食塩の量について\n${a} × ${p}/100 + □ × ${q}/100 = (${a} + □) × ${t}/100\n${a * p} + ${q}□ = ${t * a} + ${t}□ より ${q - t}□ = ${a * (t - p)}\n□ = ${num(ans)}` + ans_(num(ans) + 'g'),
    wrongs: [a * (q - t) / (t - p), a * (t - p) / (q - p), a * (q - t) / (q - p), a, ans + 100], params: { a, p, q, t }, step: 50
  };
};

// ---------- 公開 ----------
const PATTERNS = {};
for (const c in P) { PATTERNS[c] = Object.keys(P[c]); }
function generate(cat, opts) {
  opts = opts || {};
  const seed = opts.seed !== undefined ? opts.seed : Math.floor(Math.random() * 2 ** 31);
  const r = R(seed);
  const d = Math.max(0, Math.min(2, typeof opts.difficulty === 'number' ? opts.difficulty : DIFF.indexOf(opts.difficulty || 'normal')));
  const pat = opts.pattern || r.pick(PATTERNS[cat]);
  for (let i = 0; i < 600; i++) {
    try { return finish(r, cat, pat, d, seed, P[cat][pat](r, d)); }
    catch (e) { if (e !== RETRY) throw e; }
  }
  throw new Error('generation failed: ' + cat + '/' + pat + '/' + d);
}
return { generate, PATTERNS, CATEGORIES: Object.keys(CAT), DIFFICULTIES: DIFF };
});
