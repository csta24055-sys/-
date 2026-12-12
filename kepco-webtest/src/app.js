(function () {
'use strict';
const DATA = JSON.parse(document.getElementById('data').textContent);
const SPEC = DATA.spec, CATS = {};
SPEC.categories.forEach(c => CATS[c.id] = c);
const MODES = SPEC.modes;
const KEY = 'kepco_webtest_v1';
const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const mmss = s => { s = Math.max(0, Math.round(s)); return String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0'); };
const shuf = a => { const b = a.slice(); for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };
const pct = (a, b) => b ? Math.round(a * 1000 / b) / 10 : null;
const DNAME = { easy: '易', normal: '標準', hard: '難' };
const MARK = ['①', '②', '③', '④', '⑤'];
const hasVerbal = DATA.verbal.length > 0;

// ---------- ページ内ダイアログ（alert/confirm はサンドボックスiframeで無効のため使わない） ----------
function ask(msg, onOk, okLabel, noLabel) {
  const old = document.getElementById('modal'); if (old) old.remove();
  const m = document.createElement('div'); m.id = 'modal'; m.setAttribute('role', 'dialog'); m.setAttribute('aria-modal', 'true');
  m.innerHTML = `<div class="mbox"><p>${esc(msg)}</p><div class="mbtn">${noLabel === null ? '' : `<button class="btn" id="modal-no">${esc(noLabel || 'キャンセル')}</button>`}<button class="btn pri" id="modal-ok">${esc(okLabel || 'OK')}</button></div></div>`;
  document.body.appendChild(m);
  const close = () => m.remove();
  document.getElementById('modal-ok').onclick = () => { close(); if (onOk) onOk(); };
  const no = document.getElementById('modal-no'); if (no) no.onclick = close;
  document.getElementById('modal-ok').focus();
}
const notice = msg => ask(msg, null, 'OK', null);

// ---------- 保存 ----------
let persistent = true;
try { localStorage.setItem(KEY + '_t', '1'); localStorage.removeItem(KEY + '_t'); } catch (e) { persistent = false; }
const blank = () => ({ v: 1, sessions: [], answers: [], wrong: {}, settings: {} });
function norm(o) { const b = blank(); if (o && typeof o === 'object') { ['sessions', 'answers'].forEach(k => { if (Array.isArray(o[k])) b[k] = o[k]; }); if (o.wrong && typeof o.wrong === 'object' && !Array.isArray(o.wrong)) b.wrong = o.wrong; if (o.settings && typeof o.settings === 'object') b.settings = o.settings; } return b; }
let DB;
try { DB = norm(persistent ? JSON.parse(localStorage.getItem(KEY) || 'null') : null); } catch (e) { DB = blank(); }
function save() { if (DB.answers.length > 4000) DB.answers = DB.answers.slice(-4000); if (DB.sessions.length > 500) DB.sessions = DB.sessions.slice(-500); if (persistent) { try { localStorage.setItem(KEY, JSON.stringify(DB)); } catch (e) { persistent = false; } } }
const setting = (k, d) => DB.settings[k] === undefined ? d : DB.settings[k];

// ---------- 出題 ----------
const staticBy = cat => (CATS[cat].section === 'verbal' ? DATA.verbal : DATA.nonverbal).filter(q => q.category === cat);
const isProg = cat => CATS[cat].generation === 'program';
const pickDiff = mix => { let r = Math.random(), a = 0; for (const d of ['easy', 'normal', 'hard']) { a += mix[d]; if (r < a) return d; } return 'normal'; };
function alloc(cats, n) {
  const tw = cats.reduce((a, c) => a + c.weight, 0), raw = cats.map(c => c.weight * n / tw), base = raw.map(Math.floor);
  let rem = n - base.reduce((a, b) => a + b, 0);
  raw.map((x, i) => [x - Math.floor(x), i]).sort((a, b) => b[0] - a[0]).forEach(p => { if (rem > 0) { base[p[1]]++; rem--; } });
  return base;
}
// 難易度別の目標に沿って静的DBから n 問選ぶ。長文は同一passageをまとめる。戻り値は「ユニット(配列)」の配列
function drawUnits(cat, n, mixFn, used, useGen) {
  if (n <= 0) return [];
  if (isProg(cat) && useGen) return Array.from({ length: n }, () => [Object.assign(Gen.generate(cat, { difficulty: mixFn() }), { gen: true })]);
  const pool = staticBy(cat).filter(q => !used.has(q.id));
  if (pool.some(q => q.passage_id)) {
    const g = {}; pool.forEach(q => (g[q.passage_id] = g[q.passage_id] || []).push(q));
    const units = []; let got = 0;
    for (const k of shuf(Object.keys(g))) { if (got >= n) break; const u = g[k].slice(0, n - got); units.push(u); got += u.length; }
    units.forEach(u => u.forEach(q => used.add(q.id)));
    return units;
  }
  const out = [], left = pool.slice();
  for (let i = 0; i < n && left.length; i++) {
    const d = mixFn(), c = left.filter(q => q.difficulty === d), from = c.length ? c : left;
    const q = from[Math.floor(Math.random() * from.length)];
    left.splice(left.indexOf(q), 1); used.add(q.id); out.push([q]);
  }
  return out;
}
const flat = units => shuf(units).flat();

// ---------- 状態 ----------
let Q = null, timer = null;
const app = $('app');
const view = (html, keep) => { const y = window.scrollY; app.innerHTML = html; window.scrollTo(0, keep ? y : 0); };
function stopTimer() { if (timer) clearInterval(timer); timer = null; }

// ---------- ホーム ----------
function home() {
  stopTimer(); Q = null;
  const nw = Object.keys(DB.wrong).length;
  view(`<h1>関西電力 Webテスト模擬</h1><div class="sub">28卒・技術系総合職（建築）対策／言語・非言語／オフライン動作</div>
${persistent ? '' : '<div class="warn" id="memwarn">この環境では localStorage が使えないため、学習履歴はメモリ上のみ（ページを閉じると消えます）。必要なら「履歴・データ」から JSON をエクスポートしてください。</div>'}
<section class="card"><h2>想定している本番形式（調査の要約）</h2><ul>
<li>企業独自形式・自宅Web受検（言語／非言語／性格、合計約1時間）。<span class="badge">複数証言</span></li>
<li>能力検査は合計約40分と解釈（1時間−性格20分）。言語20問15分＋非言語20問25分、択一。<span class="badge">推定</span></li>
<li>代替としてSPI Webテスティング相当（各18問・1問ごとの制限時間・戻れない）も用意。<span class="badge">単独証言</span></li></ul>
<div class="warn"><b>仮定である点：</b>公式に確認できた項目は0件です。問数・科目別時間・電卓可否・ボーダー（約7割）はすべて推定で、設定画面で変更できます。受検案内の記載が常に優先です。性格検査・音声／動画指示形式は模擬対象外です。</div></section>
<section class="card"><h2>模擬試験</h2>${MODES.map(m => `<button class="btn wide ${m.id === 'main' ? 'pri' : ''}" data-act="examSetup" data-id="${m.id}">${esc(m.name)}<br><small>${m.sections.map(s => `${s.name}${s.question_count}問/${Math.round(s.time_limit_sec / 60)}分`).join('・')}${m.sections[0].per_question_timer ? '・1問ごと制限' : ''}</small></button>`).join('')}</section>
<section class="card"><div class="grid2">
<button class="btn" data-act="practiceSetup">分野別練習</button>
<button class="btn" data-act="reviewSetup">誤答の復習（${nw}問）</button>
<button class="btn" data-act="stats">正答率・苦手分析</button>
<button class="btn" data-act="dataPage">履歴・データ管理</button></div></section>
<section class="card"><h2>電卓について</h2><div class="mut">主モードは電卓使用可と仮定（推定）。ただし暗算・筆算でも解ける数値設計です。監視型など電卓不可の場合は受検案内が最優先。</div>
<label class="f"><input type="checkbox" id="nocalc" ${setting('noCalc', false) ? 'checked' : ''} data-act="toggleCalc"> 電卓なし練習（出題画面に「電卓なし」と表示。筆算で解く）</label>
<div class="mut" style="margin-top:6px">目安：正答率70%以上で合格目安、80%以上で安全圏（ボーダーは不明・約7割は推定）。</div></section>`);
}

// ---------- 模擬試験 ----------
function examCfg(mode) {
  const st = setting('exam_' + mode.id, {});
  return mode.sections.map(s => ({ id: s.id, n: st[s.id] ? st[s.id].n : s.question_count, min: st[s.id] ? st[s.id].min : Math.round(s.time_limit_sec / 6) / 10 }));
}
function examSetup(id, cfgOverride) {
  const mode = MODES.find(m => m.id === id), cfg = cfgOverride || examCfg(mode);
  const gen = setting('useGen', true);
  view(`<h1>${esc(mode.name)}</h1><div class="sub">${esc(mode.basis.slice(0, 200))}…</div>
<div class="warn">確度：${esc(mode.confidence)}。${esc(mode.confidence_detail)}</div>
${mode.sections.map((s, i) => `<section class="card"><h2>${s.name}</h2>
<div class="row"><div><label class="f" for="n_${s.id}">問数</label><input type="number" id="n_${s.id}" min="1" max="60" value="${cfg[i].n}"></div>
<div><label class="f" for="m_${s.id}">制限時間（分）</label><input type="number" id="m_${s.id}" min="1" max="120" step="0.5" value="${cfg[i].min}"></div></div>
<div class="mut">${s.per_question_timer ? '1問ごとの制限時間あり・前の問題には戻れません（時間切れで自動的に次へ）。' : '科目全体の制限時間。自由に行き来できます。'}　標準：${s.question_count}問／${Math.round(s.time_limit_sec / 60)}分</div>
${s.id === 'verbal' && !hasVerbal ? '<div class="warn">言語問題（data/verbal.json）が未収録のため、この科目はスキップされます。</div>' : ''}</section>`).join('')}
<section class="card"><h2>出題元（非言語）</h2><label><input type="radio" name="src" value="gen" ${gen ? 'checked' : ''}> 毎回新しい数値で生成</label><br>
<label><input type="radio" name="src" value="db" ${gen ? '' : 'checked'}> 静的問題DBからランダム抽出</label>
<div class="mut">難易度配分は仕様のとおり（易2：標準5：難3 など）。</div></section>
<button class="btn pri wide" data-act="examStart" data-id="${id}">試験を開始</button>
<button class="btn" data-act="examHalf" data-id="${id}">短縮版（問数・時間を半分）</button>
<button class="btn" data-act="examReset" data-id="${id}">標準に戻す</button>
<button class="btn" data-act="home">戻る</button>`);
}
function readExamForm(mode) {
  return mode.sections.map(s => ({ id: s.id, n: Math.max(1, Math.min(60, Math.round(+$('n_' + s.id).value) || s.question_count)), min: Math.max(0.5, +$('m_' + s.id).value || s.time_limit_sec / 60) }));
}
function examStart(id) {
  const mode = MODES.find(m => m.id === id), cfg = readExamForm(mode);
  const useGen = document.querySelector('input[name=src]:checked').value === 'gen';
  DB.settings['exam_' + id] = {}; cfg.forEach(c => DB.settings['exam_' + id][c.id] = { n: c.n, min: c.min }); DB.settings.useGen = useGen; save();
  const used = new Set(), secs = [];
  mode.sections.forEach((s, i) => {
    if (s.id === 'verbal' && !hasVerbal) return;
    const counts = alloc(s.categories, cfg[i].n), mixOf = c => () => pickDiff(c.difficulty_mix);
    const units = [];
    s.categories.forEach((c, k) => units.push(...drawUnits(c.id, counts[k], mixOf(c), used, useGen)));
    const qs = flat(units);
    if (!qs.length) return;
    const limit = cfg[i].min * 60, scale = (limit / qs.length) / (s.time_limit_sec / s.question_count), hint = s.per_question_time_sec_hint || {};
    secs.push({ id: s.id, name: s.name, qs, limit, perQ: s.per_question_timer, qlim: q => Math.max(10, Math.round((hint[q.category] || hint.default || s.time_limit_sec / s.question_count) * scale)) });
  });
  if (!secs.length) return home();
  startQuiz({ kind: 'exam', title: mode.name, secs, immediate: false });
}

// ---------- 練習・復習 ----------
function practiceSetup() {
  const opt = (id, name, ok) => `<option value="${id}" ${ok === false ? 'disabled' : ''}>${esc(name)}${ok === false ? '（未収録）' : ''}</option>`;
  view(`<h1>分野別練習</h1><section class="card">
<label class="f" for="pcat">分野</label><select id="pcat">${opt('all_nv', '非言語すべて')}${opt('all_v', '言語すべて', hasVerbal)}
${SPEC.categories.map(c => opt(c.id, (c.section === 'verbal' ? '言語：' : '非言語：') + c.name, c.section === 'verbal' ? staticBy(c.id).length > 0 : true)).join('')}</select>
<label class="f" for="pdiff">難易度</label><select id="pdiff"><option value="any">指定なし</option><option value="easy">易</option><option value="normal">標準</option><option value="hard">難</option></select>
<label class="f" for="pn">問数</label><input type="number" id="pn" min="1" max="50" value="${setting('pn', 10)}">
<label class="f">出題元（非言語）</label><label><input type="radio" name="src" value="gen" ${setting('useGen', true) ? 'checked' : ''}> 毎回新しい数値で生成</label><br>
<label><input type="radio" name="src" value="db" ${setting('useGen', true) ? '' : 'checked'}> 静的問題DBからランダム抽出</label>
<label class="f"><input type="checkbox" id="pimm" ${setting('pimm', true) ? 'checked' : ''}> 即時解説（1問ごとに正誤と解説を表示）</label></section>
<button class="btn pri wide" data-act="practiceStart">開始</button><button class="btn" data-act="home">戻る</button>`);
}
function practiceStart() {
  const sel = $('pcat').value, dsel = $('pdiff').value, n = Math.max(1, Math.min(50, Math.round(+$('pn').value) || 10));
  const useGen = document.querySelector('input[name=src]:checked').value === 'gen', imm = $('pimm').checked;
  DB.settings.pn = n; DB.settings.useGen = useGen; DB.settings.pimm = imm; save();
  let cats = sel === 'all_nv' ? SPEC.categories.filter(c => c.section === 'nonverbal') : sel === 'all_v' ? SPEC.categories.filter(c => c.section === 'verbal' && staticBy(c.id).length) : [CATS[sel]];
  cats = cats.map(c => c.id);
  const used = new Set(), mixFn = () => dsel === 'any' ? pickDiff({ easy: .3, normal: .4, hard: .3 }) : dsel;
  const counts = cats.map(() => 0); for (let i = 0; i < n; i++) counts[i % cats.length]++;
  const units = []; cats.forEach((c, k) => units.push(...drawUnits(c, counts[k], mixFn, used, useGen)));
  let qs = flat(units);
  if (!qs.length) return notice('該当する問題がありません。');
  startQuiz({ kind: 'practice', title: '分野別練習', secs: [{ id: 'p', name: '練習', qs, limit: 0, perQ: false }], immediate: imm });
}
function reviewSetup() {
  const list = Object.values(DB.wrong);
  view(`<h1>誤答の復習</h1><section class="card"><p>復習リストには <b id="wn">${list.length}</b> 問あります。正解すると復習リストから外れます（ランダム生成した問題もそのまま保存され、同じ問題で再出題されます）。</p>
${list.length ? `<label class="f" for="rn">出題数</label><input type="number" id="rn" min="1" max="${list.length}" value="${Math.min(10, list.length)}">` : '<div class="warn">復習する問題がありません。模擬試験や練習で間違えた問題がここに入ります。</div>'}</section>
${list.length ? '<button class="btn pri wide" data-act="reviewStart">開始（即時解説あり）</button>' : ''}<button class="btn" data-act="home">戻る</button>`);
}
function reviewStart() {
  const list = shuf(Object.values(DB.wrong)), n = Math.max(1, Math.min(list.length, Math.round(+$('rn').value) || 1));
  const qs = list.slice(0, n);
  startQuiz({ kind: 'review', title: '誤答の復習', secs: [{ id: 'r', name: '復習', qs, limit: 0, perQ: false }], immediate: true });
}

// ---------- 出題画面 ----------
function startQuiz(cfg) {
  Q = Object.assign({ si: 0, qi: 0, phase: 'quiz', at: Date.now() }, cfg);
  Q.secs.forEach(s => { s.rec = s.qs.map(() => ({ sel: null, sec: 0 })); });
  beginSection(0);
  stopTimer(); timer = setInterval(tick, 250);
}
function beginSection(i) { Q.si = i; Q.qi = 0; Q.phase = 'quiz'; Q.secs[i].start = Date.now(); Q.enter = Date.now(); drawQuiz(); }
const cur = () => { const s = Q.secs[Q.si]; return { s, q: s.qs[Q.qi], r: s.rec[Q.qi] }; };
function leave() { const { r } = cur(); r.sec += (Date.now() - Q.enter) / 1000; Q.enter = Date.now(); }
function tick() {
  if (!Q || Q.phase !== 'quiz') return;
  const { s, q, r } = cur(), now = Date.now(), el = (now - s.start) / 1000;
  if (s.limit && el >= s.limit) return endSection(true);
  const spent = r.sec + (now - Q.enter) / 1000;
  if (s.perQ && spent >= s.qlim(q)) return next(true);
  const t = $('tm'); if (!t) return;
  const left = s.limit ? s.limit - el : null;
  t.textContent = (s.limit ? '残り ' + mmss(left) : '経過 ' + mmss(el)) + (s.perQ ? '　この問題 ' + mmss(s.qlim(q) - spent) : '');
  t.classList.toggle('low', (left !== null && left < 60) || (s.perQ && s.qlim(q) - spent < 10));
}
function qBody(q, sel, reveal) {
  return `${q.passage ? `<div class="passage">${esc(q.passage)}</div>` : ''}<div class="qtext">${esc(q.question)}</div>${q.table ? tableHtml(q.table) : ''}
${q.choices.map((c, i) => `<button class="choice ${reveal ? (i === q.answer ? 'ok' : i === sel ? 'ng' : '') : sel === i ? 'sel' : ''}" data-act="pick" data-i="${i}" ${reveal ? 'disabled' : ''}><span class="no">${MARK[i]}</span><span>${esc(c)}</span></button>`).join('')}`;
}
function tableHtml(t) { return `<div class="tblw"><table><caption>${esc(t.caption || '')}</caption><thead><tr>${t.headers.map(h => `<th>${esc(h)}</th>`).join('')}</tr></thead><tbody>${t.rows.map(r => `<tr>${r.map(c => `<td>${typeof c === 'number' ? c.toLocaleString('en-US') : esc(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`; }
function drawQuiz(keep) {
  const { s, q, r } = cur(), n = s.qs.length, reveal = Q.immediate && r.sel !== null;
  const nc = setting('noCalc', false);
  const last = Q.qi === n - 1;
  view(`<div class="bar"><div><b>${esc(Q.title)}</b> ${Q.secs.length > 1 || Q.kind === 'exam' ? `<span class="badge">${esc(s.name)}</span>` : ''}<span class="badge">${Q.qi + 1} / ${n}</span><span class="badge">${CATS[q.category].name}</span>${Q.kind !== 'exam' ? `<span class="badge">${DNAME[q.difficulty] || ''}</span>` : ''}${nc ? '<span class="badge">電卓なし</span>' : ''}</div><div class="tm" id="tm"></div></div>
<div class="card">${qBody(q, r.sel, reveal)}${reveal ? `<div class="expl" id="expl"><b>${r.sel === q.answer ? '正解' : '不正解（正解 ' + MARK[q.answer] + '）'}</b>\n${esc(q.explanation)}</div>` : ''}</div>
${!s.perQ && n > 1 ? `<div class="map">${s.rec.map((x, i) => `<button data-act="jump" data-i="${i}" class="${x.sel !== null ? 'done' : ''} ${i === Q.qi ? 'cur' : ''}">${i + 1}</button>`).join('')}</div>` : ''}
<div class="nav">${!s.perQ ? `<button class="btn" id="btn-prev" data-act="prev" ${Q.qi === 0 ? 'disabled' : ''}>前へ</button>` : ''}
<button class="btn pri" id="btn-next" data-act="next">${last ? (Q.immediate ? '結果を見る' : '解答を終える') : '次へ'}</button></div>
<div style="margin-top:8px"><button class="btn" id="btn-end" data-act="endSec">${Q.kind === 'exam' ? 'この科目を終了' : '途中で終了'}</button> <button class="btn" data-act="quit">中止してホーム</button></div>`, keep);
  tick();
}
function pick(i) {
  const { r, q } = cur(); if (Q.immediate && r.sel !== null) return;
  r.sel = i; drawQuiz(true);
  if (Q.immediate) { const e = $('expl'); if (e) e.scrollIntoView({ block: 'nearest' }); }
}
function goto(i) { leave(); Q.qi = i; drawQuiz(); }
function next(auto) {
  const s = Q.secs[Q.si];
  if (Q.qi < s.qs.length - 1) return goto(Q.qi + 1);
  if (s.perQ || auto || Q.kind !== 'exam') endSection(auto); else ask('最後の問題です。この科目を終了しますか？', () => endSection(false), '終了する');
}
function endSection(auto) {
  leave();
  if (Q.si < Q.secs.length - 1) {
    Q.phase = 'between'; const nx = Q.secs[Q.si + 1];
    view(`<h1>${esc(Q.secs[Q.si].name)}を終了しました</h1>${auto ? '<div class="warn">制限時間に達したため自動的に終了しました。</div>' : ''}<section class="card"><p>次は <b>${esc(nx.name)}</b>（${nx.qs.length}問・${Math.round(nx.limit / 6) / 10}分${nx.perQ ? '・1問ごと制限' : ''}）です。準備ができたら開始してください。開始するとタイマーが動き出します。</p><button class="btn pri wide" id="btn-nextsec" data-act="nextSec">${esc(nx.name)}を開始</button></section>`);
    return;
  }
  finish();
}

// ---------- 採点・保存・結果 ----------
function finish() {
  stopTimer(); Q.phase = 'result';
  const ts = Date.now(), sid = 's' + ts, items = [];
  Q.secs.forEach(s => s.qs.forEach((q, i) => { const r = s.rec[i]; items.push({ q, r, ok: r.sel === q.answer, s }); }));
  let total = 0, ok = 0, sec = 0;
  items.forEach(it => {
    const touched = Q.kind === 'exam' || it.r.sel !== null || it.r.sec > 0.5; it.rec = touched;
    if (!touched) return;
    total++; sec += it.r.sec; if (it.ok) ok++;
    DB.answers.push({ ts, sid, qid: it.q.id, cat: it.q.category, ok: it.ok ? 1 : 0, sec: Math.round(it.r.sec), est: it.q.est_time_sec, d: it.q.difficulty, kind: Q.kind });
    if (it.ok) delete DB.wrong[it.q.id]; else DB.wrong[it.q.id] = it.q;
  });
  DB.sessions.push({ id: sid, ts, kind: Q.kind, title: Q.title, total, correct: ok, sec: Math.round(sec) });
  save(); Q.items = items; Q.sum = { total, ok, sec };
  results();
}
function judge(acc) { return acc >= 80 ? ['安全圏', 'good'] : acc >= 70 ? ['合格目安', 'good'] : acc >= 60 ? ['ボーダー付近', ''] : ['要対策', 'bad']; }
function results() {
  const { total, ok, sec } = Q.sum, acc = pct(ok, total) || 0, j = judge(acc), items = Q.items.filter(i => i.rec);
  const byCat = {}; items.forEach(i => { const c = byCat[i.q.category] = byCat[i.q.category] || { n: 0, ok: 0, sec: 0, est: 0 }; c.n++; c.ok += i.ok ? 1 : 0; c.sec += i.r.sec; c.est += i.q.est_time_sec; });
  const secSum = Q.secs.map(s => { const a = items.filter(i => i.s === s); return `${esc(s.name)}：${a.filter(i => i.ok).length} / ${a.length}（${pct(a.filter(i => i.ok).length, a.length) ?? '-'}%）`; }).join('　');
  const det = items.map((it, k) => {
    const q = it.q, showP = q.passage && !(k > 0 && items[k - 1].q.passage_id === q.passage_id);
    return `<details ${it.ok ? '' : 'open'}><summary><b class="${it.ok ? 'good' : 'bad'}">${it.ok ? '正解' : it.r.sel === null ? '未回答' : '不正解'}</b> ${CATS[q.category].name} <span class="mut">${Math.round(it.r.sec)}秒 / 想定${q.est_time_sec}秒${it.r.sec > q.est_time_sec * 1.3 ? '（超過）' : ''}</span></summary>
${showP ? `<div class="passage">${esc(q.passage)}</div>` : ''}<div class="qtext">${esc(q.question)}</div>${q.table ? tableHtml(q.table) : ''}
<div>あなたの解答：${it.r.sel === null ? '（なし）' : MARK[it.r.sel] + ' ' + esc(q.choices[it.r.sel])}<br>正解：${MARK[q.answer]} ${esc(q.choices[q.answer])}</div><div class="expl">${esc(q.explanation)}</div></details>`;
  }).join('');
  view(`<h1>結果</h1><section class="card"><div class="score ${j[1]}" id="score">${ok} / ${total}（${acc}%）</div><div><b class="${j[1]}">${j[0]}</b>　<span class="mut">総所要時間 ${mmss(sec)}</span></div><div>${secSum}</div>
<div class="mut">目安：70%以上で合格目安、80%以上で安全圏（ボーダー約7割は推定）。</div></section>
<section class="card"><h2>分野別</h2><table class="stat"><tr><th>分野</th><th>正答</th><th>平均所要</th><th>想定</th></tr>${Object.keys(byCat).map(c => { const b = byCat[c]; return `<tr><td>${CATS[c].name}</td><td>${b.ok}/${b.n}</td><td>${Math.round(b.sec / b.n)}秒</td><td>${Math.round(b.est / b.n)}秒</td></tr>`; }).join('')}</table></section>
<div><button class="btn pri" data-act="reviewSetup">誤答を復習（${Object.keys(DB.wrong).length}問）</button><button class="btn" data-act="stats">成績・苦手分析</button><button class="btn" data-act="home">ホーム</button></div>
<section class="card"><h2>解答・解説</h2>${det}</section>`);
}

// ---------- 成績 ----------
function stats() {
  const by = {}; DB.answers.forEach(a => { const c = by[a.cat] = by[a.cat] || { n: 0, ok: 0, sec: 0, est: 0 }; c.n++; c.ok += a.ok; c.sec += a.sec; c.est += a.est; });
  const rows = SPEC.categories.map(c => ({ c, s: by[c.id] })).sort((a, b) => (a.s ? a.s.ok / a.s.n : 2) - (b.s ? b.s.ok / b.s.n : 2));
  const rec = DB.sessions.slice(-15), tot = DB.answers.length;
  view(`<h1>正答率・苦手分析</h1>${tot ? '' : '<div class="warn">まだ回答履歴がありません。模擬試験や練習を行うとここに集計されます。</div>'}
<section class="card"><h2>分野別（弱い順）</h2><table class="stat" id="stat-table"><tr><th>分野</th><th>回答数</th><th>正答率</th><th>平均所要/想定</th></tr>
${rows.map(({ c, s }) => { const a = s ? pct(s.ok, s.n) : null; return `<tr><td>${c.name}${s && s.n < 3 ? ' <span class="mut">(参考)</span>' : ''}</td><td>${s ? s.n : 0}</td><td class="${a === null ? '' : a < 60 ? 'bad' : a >= 70 ? 'good' : ''}">${a === null ? '-' : a + '%'}${a === null ? '' : `<div class="meter"><i style="width:${a}%"></i></div>`}</td><td>${s ? Math.round(s.sec / s.n) + '秒 / ' + Math.round(s.est / s.n) + '秒' : '-'}</td></tr>`; }).join('')}</table>
<div class="mut">正答率60%未満を赤、70%以上を緑で表示。回答数3未満は参考値。</div></section>
<section class="card"><h2>直近の推移（最大15回）</h2>${rec.length ? `<div class="trend">${rec.map(s => { const a = pct(s.correct, s.total) || 0; return `<div style="height:${Math.max(2, a)}%" title="${esc(s.title)} ${a}%"><span>${Math.round(a)}</span></div>`; }).join('')}</div><div class="mut">棒の上の数値は正答率(%)。古い順に左から右。</div>` : '<div class="mut">なし</div>'}</section>
<button class="btn" data-act="home">戻る</button>`);
}

// ---------- データ管理 ----------
function dataPage(msg) {
  view(`<h1>履歴・データ管理</h1>${msg ? `<div class="warn" id="msg">${esc(msg)}</div>` : ''}${persistent ? '' : '<div class="warn">localStorageが使えないため、履歴はメモリ上のみです。ページを閉じる前にエクスポートしてください。</div>'}
<section class="card"><h2>エクスポート</h2><div class="mut">回答 ${DB.answers.length}件／セッション ${DB.sessions.length}回／復習 ${Object.keys(DB.wrong).length}問</div>
<button class="btn pri" data-act="copy">JSONをコピー</button><button class="btn" data-act="export">ダウンロード</button><button class="btn" data-act="exportShow">テキストで表示</button><div class="mut" id="msg2" role="status"></div><textarea id="exp" rows="4" style="display:none" readonly></textarea></section>
<section class="card"><h2>インポート（統合）</h2><input type="file" id="impfile" accept=".json,application/json"><textarea id="imptxt" rows="3" placeholder="またはJSONをここに貼り付け"></textarea>
<button class="btn" data-act="import">取り込む</button></section>
<section class="card"><h2>リセット</h2><button class="btn" data-act="reset">履歴をすべて削除</button></section><button class="btn" data-act="home">戻る</button>`);
}
function doImport(text) {
  try {
    const o = norm(JSON.parse(text)), ids = new Set(DB.sessions.map(s => s.id)), keys = new Set(DB.answers.map(a => a.ts + a.qid));
    o.sessions.forEach(s => { if (!ids.has(s.id)) DB.sessions.push(s); }); o.answers.forEach(a => { if (!keys.has(a.ts + a.qid)) DB.answers.push(a); });
    Object.assign(DB.wrong, o.wrong); DB.sessions.sort((a, b) => a.ts - b.ts); DB.answers.sort((a, b) => a.ts - b.ts); save();
    dataPage(`取り込みました（セッション${o.sessions.length}件、回答${o.answers.length}件、復習${Object.keys(o.wrong).length}問を統合）。`);
  } catch (e) { dataPage('JSONの読み込みに失敗しました：' + e.message); }
}

// ---------- イベント ----------
const A = {
  home, stats, dataPage, practiceSetup, practiceStart, reviewSetup, reviewStart,
  examSetup: t => examSetup(t.dataset.id), examStart: t => examStart(t.dataset.id),
  examHalf: t => { const m = MODES.find(x => x.id === t.dataset.id), c = readExamForm(m); examSetup(t.dataset.id, c.map(x => ({ id: x.id, n: Math.max(1, Math.round(x.n / 2)), min: Math.max(0.5, Math.round(x.min / 2 * 10) / 10) }))); },
  examReset: t => { const m = MODES.find(x => x.id === t.dataset.id); delete DB.settings['exam_' + m.id]; save(); examSetup(m.id); },
  toggleCalc: t => { DB.settings.noCalc = t.checked; save(); },
  pick: t => pick(+t.dataset.i), jump: t => goto(+t.dataset.i), prev: () => goto(Q.qi - 1), next: () => next(false),
  endSec: () => ask('この科目を終了しますか？', () => endSection(false), '終了する'),
  nextSec: () => beginSection(Q.si + 1), quit: () => ask('中止してホームに戻りますか？（この回の結果は保存されません）', home, '中止する'),
  export: () => { try { const b = new Blob([JSON.stringify(DB, null, 1)], { type: 'application/json' }), a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = 'kepco-webtest-history.json'; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 2000); } catch (e) { A.exportShow(); const g = $('msg2'); if (g) g.textContent = 'ダウンロードできない環境です。「JSONをコピー」または下のテキストを使ってください。'; } },
  copy: () => {
    const txt = JSON.stringify(DB), show = m => { const e = $('exp'); e.style.display = 'block'; e.value = txt; e.select(); const g = $('msg2'); if (g) g.textContent = m; };
    const fail = () => show('コピーできませんでした。下のテキストを選択してコピーしてください。');
    try { if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(() => { const g = $('msg2'); if (g) g.textContent = 'コピーしました。メモ等に貼り付けて保管してください。'; }, fail); else fail(); } catch (e) { fail(); }
  },
  exportShow: () => { const e = $('exp'); e.style.display = 'block'; e.value = JSON.stringify(DB); e.select(); },
  import: () => { const f = $('impfile').files[0]; if (f) { const fr = new FileReader(); fr.onload = () => doImport(fr.result); fr.readAsText(f); } else if ($('imptxt').value.trim()) doImport($('imptxt').value); else dataPage('ファイルまたはJSONを指定してください。'); },
  reset: () => ask('履歴・復習リスト・設定をすべて削除します。よろしいですか？', () => { DB = blank(); save(); dataPage('削除しました。'); }, '削除する')
};
document.addEventListener('click', e => { const t = e.target.closest('[data-act]'); if (t && A[t.dataset.act] && t.tagName !== 'INPUT') A[t.dataset.act](t); });
document.addEventListener('change', e => { const t = e.target; if (t.dataset && t.dataset.act === 'toggleCalc') A.toggleCalc(t); });
home();
})();
