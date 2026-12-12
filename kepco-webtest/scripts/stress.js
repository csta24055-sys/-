// ストレステスト用：各program カテゴリを1000問ずつ生成して出力。使い方: node scripts/stress.js out.json [N]
const fs = require('fs'), path = require('path');
const G = require('../src/generators.js');
const N = +(process.argv[3] || 1000), out = [];
for (const c of G.CATEGORIES) {
  const pats = G.PATTERNS[c];
  for (let i = 0; i < N; i++) out.push(G.generate(c, { seed: 500000 + i * 7 + 1, pattern: pats[i % pats.length], difficulty: Math.floor(i / pats.length) % 3 }));
}
fs.writeFileSync(process.argv[2], JSON.stringify(out));
