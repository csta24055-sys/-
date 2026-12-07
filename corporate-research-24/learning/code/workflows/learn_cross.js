export const meta = {
  name: 'learn-cross',
  description: '24-company cross questions per layer: write, independent solve, judge+fix, re-solve, judge',
  phases: [{ title: 'Write' }, { title: 'Solve1' }, { title: 'Judge1' }, { title: 'Solve2' }, { title: 'Judge2' }],
}
const ROOT = '/home/user/-/corporate-research-24'
const SOLVE = { type: 'object', properties: { report_id: { type: 'string' }, round: { type: 'integer' }, file: { type: 'string' }, solved: { type: 'integer' }, not_solvable: { type: 'array', items: { type: 'string' } }, files_read: { type: 'array', items: { type: 'string' } } }, required: ['report_id', 'round', 'file', 'solved', 'not_solvable', 'files_read'] }
const JUDGE = { type: 'object', properties: { report_id: { type: 'string' }, round: { type: 'integer' }, pass_ids: { type: 'array', items: { type: 'string' } }, resolve_ids: { type: 'array', items: { type: 'string' } }, fixes: { type: 'integer' }, validator_ok: { type: 'boolean' }, notes: { type: 'string' } }, required: ['report_id', 'round', 'pass_ids', 'resolve_ids', 'fixes', 'validator_ok', 'notes'] }
const L = {
  G: { lay: '一般層（総合企業構造）', dir: 'learning/03_general', integ: 'learning/05_integrated_general/G25_ALL.md', pre: 'G' },
  E: { lay: '設備層（設備・環境工学）', dir: 'learning/04_equipment', integ: 'learning/06_integrated_equipment/E25_ALL.md', pre: 'E' },
}
function writePrompt(x) {
  return `あなたは問題作成者です。作業ディレクトリは ${ROOT} です。${x.lay} の「24 社横断問題」を作ります。
読むもの：統合章の教材 ${ROOT}/${x.integ}（全部）、各社の教材 ${ROOT}/${x.dir}/${x.pre}01_*.md 〜 ${x.pre}24_*.md の「13. 構造モデル」「14. 成立条件と限界」「15. 他企業との比較」「17. 重要事項の整理」、${ROOT}/learning/10_figures/構造・導出・企業間接続資料.md の 2 節（${x.pre === 'G' ? '一般層' : '設備層'}の転用・反例の流れ）、執筆規約 ${ROOT}/learning/02_learning_design/執筆規約.md の 5 節。正確さの確認に ${ROOT}/learning/02_learning_design/packets/${x.pre}25.md を使ってよい。
書くファイル：${ROOT}/learning/07_questions/${x.pre}-X.json と ${ROOT}/learning/08_answers/${x.pre}-X.json（別ファイル。ID は ${x.pre}-X-Q001 の形）。
内容：企業間の共通構造と固有構造、業種（クラスタ）ごとの違い、転用の成否と反例の流れ、横断仮説の現状、統合モデルの適用限界を問う。比較・因果・成立条件・反例解釈・新条件への応用を中心に、暗記と構造理解を分ける。問題数は目標にしない（重要な横断論点を覆う）。各問題の textbook_sections は「${x.pre}25:15.2」「${x.pre}03:13.1」の形で、教材に実在する節を示す。unit_ids は同じ層の単位 ID。教材に書かれていない企業間の比較を作らない。仮説を法則として問わない。層をまたがない。
python3 -B learning/code/validate.py ${x.pre}-X を実行し problems が空になるまで直す。git 操作はしない。最後に問題数と形式の内訳を返す。`
}
function solvePrompt(x, round, ids) {
  return `あなたは独立の解き手です。作業ディレクトリは ${ROOT} です。読んでよいのは、問題 ${ROOT}/learning/07_questions/${x.pre}-X.json と、${x.lay}の教材（${ROOT}/${x.integ} と ${ROOT}/${x.dir}/ の各社の教材）だけです。解答（08_answers）、分解済み原本、報告書、台帳、重要度表は絶対に読まない。Web も使わない。
${ids ? `次の問題だけを解く：${ids.join(', ')}` : 'すべての問題を解く'}（第 ${round} 回）。各問題について、教材だけで答え、教材だけで解けたか（yes/partial/no）、使った節、足りない知識、問題の欠陥（教材で教えていない知識が必要／前提知識の不足／複数の正解／根拠が曖昧／仮説を事実扱い／説明が強すぎる／数値・年・企業の混同／問題文の不備）を記録する。
書くファイル：${ROOT}/learning/12_audit/rounds/${x.pre}-X_solve${round}.json（形は {"report_id","round","files_read","answers":[{"id","my_answer","solvable_from_textbook","sections_used","missing_knowledge","issues":[{"type","detail"}]}]}）。最後に要約を返す。`
}
function judgePrompt(x, round, final) {
  return `あなたは照合・修正の担当です。作業ディレクトリは ${ROOT} です。対象：${x.lay}の 24 社横断問題、第 ${round} 回。
読むもの：${ROOT}/learning/12_audit/rounds/${x.pre}-X_solve${round}.json、問題 ${ROOT}/learning/07_questions/${x.pre}-X.json、解答 ${ROOT}/learning/08_answers/${x.pre}-X.json、関係する教材、分解済み原本 ${ROOT}/learning/02_learning_design/packets/${x.pre}25.md（と必要な各社の packets）。
各問題を判定する（solvable_from_textbook、matches_official、defect：教材の不足／前提知識の不足／複数正解／根拠の曖昧さ／問題と解答の不一致／仮説を事実扱い／原本より強い説明／数値・年・企業の混同／解き手の誤り／なし）。問題・解答を直す（研究結果を強めない、原本に無い内容を足さない）。教材の不足は、横断問題の側を教材に合わせて直す（教材本文は各章の担当が管理しているため、ここでは直さない）。
python3 -B learning/code/validate.py ${x.pre}-X を通す。書くファイル：${ROOT}/learning/12_audit/rounds/${x.pre}-X_judge${round}.json（[{"id","solvable_from_textbook","matches_official","defect","action","status":"pass|fixed|solver_error"}]）と ${ROOT}/learning/12_audit/fixes/${x.pre}-X.json（追記。[{"round","finding","fix","files"}]）。${final ? 'これは最終回。直したものは fixed のまま（再確認されていない扱い）。' : ''} git 操作はしない。
最後に pass_ids、resolve_ids（fixed・solver_error・partial/no のもの）、直した件数、検査結果を返す。`
}
const items = args.layers.map(k => L[k])
const res = await pipeline(items,
  x => agent(writePrompt(x), { label: `cross-write:${x.pre}`, phase: 'Write', model: 'opus', effort: 'medium' }),
  (_, x) => agent(solvePrompt(x, 1, null), { label: `cross-solve1:${x.pre}`, phase: 'Solve1', schema: SOLVE, model: 'opus', effort: 'high' }),
  (_, x) => agent(judgePrompt(x, 1, false), { label: `cross-judge1:${x.pre}`, phase: 'Judge1', schema: JUDGE, model: 'opus', effort: 'high' }),
  (j, x) => (j && j.resolve_ids.length) ? agent(solvePrompt(x, 2, j.resolve_ids), { label: `cross-solve2:${x.pre}`, phase: 'Solve2', schema: SOLVE, model: 'opus', effort: 'high' }).then(s => ({ j1: j, s2: s })) : { j1: j, s2: null },
  (p, x) => p.s2 ? agent(judgePrompt(x, 2, true), { label: `cross-judge2:${x.pre}`, phase: 'Judge2', schema: JUDGE, model: 'opus', effort: 'high' }).then(j2 => ({ ...p, j2 })) : p,
)
return res