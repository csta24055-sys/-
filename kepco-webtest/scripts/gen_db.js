// 静的問題DB(data/nonverbal.json)を生成する。使い方: node scripts/gen_db.js
const fs = require('fs'), path = require('path');
const G = require('../src/generators.js');
const spec = JSON.parse(fs.readFileSync(path.join(__dirname, '../docs/exam_spec.json'), 'utf8'));
const MIX = [0.2, 0.5, 0.3];
const out = [];
let hash = 7;
for (const c of spec.categories.filter(c => c.generation === 'program')) {
  const n = c.target_count, pats = G.PATTERNS[c.id];
  let seed = 1000 * (++hash);
  const nd = [Math.round(n * MIX[0]), Math.round(n * MIX[1])]; nd.push(n - nd[0] - nd[1]);
  const diffs = [].concat(Array(nd[0]).fill(0), Array(nd[1]).fill(1), Array(nd[2]).fill(2));
  const slots = [];
  // パターンと難易度を均等に割り当てる（難易度ごとにパターンを巡回）
  let k = 0;
  [0, 1, 2].forEach(d => { for (let i = 0; i < nd[d]; i++) slots.push([pats[(k++) % pats.length], d]); });
  const seenP = new Set(), seenQ = new Set(), items = [];
  for (const [pat, d] of slots) {
    let q = null;
    for (let t = 0; t < 400 && !q; t++) {
      const x = G.generate(c.id, { seed: seed++, difficulty: d, pattern: pat });
      const kp = JSON.stringify(x.params);
      if (seenP.has(kp) || seenQ.has(x.question + '|' + (x.table ? JSON.stringify(x.table.rows) : ''))) continue;
      seenP.add(kp); seenQ.add(x.question + '|' + (x.table ? JSON.stringify(x.table.rows) : '')); q = x;
    }
    if (!q) { console.error('skip', c.id, pat, d); continue; }
    items.push(q);
  }
  items.sort((a, b) => 0);
  items.forEach((q, i) => { q.id = `${c.id}-${String(i + 1).padStart(3, '0')}`; out.push(q); });
  console.log(c.id, items.length + '/' + n);
}
fs.writeFileSync(path.join(__dirname, '../data/nonverbal.json'), JSON.stringify(out, null, 1));
console.log('total', out.length);
