export const meta = {
  name: 'learn-final-audit',
  description: 'Final logical audit (xhigh): hypotheses-as-laws, strengthening, rejected hypotheses, numbers, layers, assumed values; fix and recheck',
  phases: [{ title: 'Audit' }, { title: 'Recheck' }],
}
const ROOT = '/home/user/-/corporate-research-24'
const L = `${ROOT}/learning`
const AUD = {
  type: 'object',
  properties: {
    group: { type: 'string' },
    reports: { type: 'array', items: { type: 'object', properties: {
      report_id: { type: 'string' }, findings: { type: 'integer' }, fixed: { type: 'integer' },
      left_with_reason: { type: 'integer' }, validator_ok: { type: 'boolean' } },
      required: ['report_id', 'findings', 'fixed', 'left_with_reason', 'validator_ok'] } },
    notes: { type: 'string' },
  },
  required: ['group', 'reports', 'notes'],
}
const RCK = {
  type: 'object',
  properties: {
    group: { type: 'string' },
    reports: { type: 'array', items: { type: 'object', properties: {
      report_id: { type: 'string' }, checked: { type: 'integer' }, confirmed: { type: 'integer' },
      not_fixed: { type: 'integer' }, new_issues: { type: 'integer' }, refixed: { type: 'integer' }, validator_ok: { type: 'boolean' } },
      required: ['report_id', 'checked', 'confirmed', 'not_fixed', 'new_issues', 'refixed', 'validator_ok'] } },
    notes: { type: 'string' },
  },
  required: ['group', 'reports', 'notes'],
}
function files(rid) {
  if (rid.endsWith('-X')) return `横断問題 ${L}/07_questions/${rid}.json と解答 ${L}/08_answers/${rid}.json（教材は同じ層の統合章と各社の章）`
  return `教材（${L}/03_general・04_equipment・05_integrated_general・06_integrated_equipment のうち ${rid}_*.md）、問題 ${L}/07_questions/${rid}.json、解答 ${L}/08_answers/${rid}.json、分解済み原本 ${L}/02_learning_design/packets/${rid}.md`
}
function auditPrompt(g) {
  return `あなたは最終論理監査の担当です（執筆者・照合者とは独立）。作業ディレクトリは ${ROOT} です。対象：${g.ids.join(', ')}。
各対象について次を読む：${g.ids.map(files).join('；')}。候補一覧 ${L}/12_audit/final_audit/candidates/<ID>.json（機械抽出の候補。判定ではない）、仮説台帳の一覧 ${L}/02_learning_design/hypotheses_inventory.csv、執筆規約 ${L}/02_learning_design/執筆規約.md。
点検の観点（候補一覧はすべて判定し、加えて各教材の 11・13・14・16・17 節と問題・解答を自分で通読する）：
A 仮説を確立した法則として教えていないか（検証状態・版・未検証の明示）。
B 原本より強い説明になっていないか（引用単位の原文と照合。推定・考察を事実として書いていないか、条件や留保を落としていないか）。
C 棄却・旧版の仮説の扱い（現行のように教えていないか。後継・棄却理由が示されているか。台帳の状態と一致するか）。
D 数値・年度・企業の整合（本文・17 節・問題・解答の数値を原本の単位と照合）。
E 層の混同（一般層と設備層の知見・仮説を混ぜていないか）。
F 仮定値（教材用の仮定値が研究の実データと区別されているか）。
G 条件・反例の脱落（原本にある成立条件・反例・注意が教材と問題に残っているか）。
H 問題・解答の論理（解答が教材と原本に整合し、別の正解や誤った根拠がないか）。
直し方：問題があれば教材・問題・解答を最小限に直す。原本に無い内容を足さない。研究結果を強めない。引用〔単位 ID〕を保つ。重要度表と用語ファイルは必要なときだけ直す。直したら python3 -B learning/code/validate.py <ID> --stage=qa を実行し problems が空になるまで直す（横断問題は python3 -B learning/code/validate.py <ID>）。
記録：各対象について ${L}/12_audit/final_audit/<ID>.json を書く。形は {"report_id","auditor_round":1,"checks":{"A":{"status":"ok|fixed|issue_remaining","notes"},…"H":…},"findings":[{"id":"<ID>-FA-001","check":"A〜H","rule":"R1〜R7 または manual","location":"ファイル:行","finding","severity":"high|medium|low","action":"fixed|no_issue|left_with_reason","before","after","reason","unit_ids":[]}]}。候補一覧の各候補は findings に必ず 1 件ずつ入れる（no_issue も記録する）。
git 操作はしない。他の担当の対象ファイルは変更しない。最後に要約を返す。`
}
function recheckPrompt(g) {
  return `あなたは最終監査の再確認の担当です。作業ディレクトリは ${ROOT} です。対象：${g.ids.join(', ')}。
各対象の ${L}/12_audit/final_audit/<ID>.json を読み、action が fixed の指摘をすべて、現在のファイル（${g.ids.map(files).join('；')}）で確認する：直っているか、直しが原本（分解済み原本・仮説台帳の一覧）と整合するか、直しによって新しい誤り（研究結果の強化・条件の脱落・問題と解答の不一致・教材だけで解けない問題）が生じていないか。left_with_reason の理由が妥当かも確認する。
不備があれば最小限に直し、python3 -B learning/code/validate.py <ID> --stage=qa（横断問題は --stage なし）を通す。
記録：${L}/12_audit/final_audit/<ID>_recheck.json に {"report_id","checks":[{"finding_id","verdict":"confirmed|not_fixed|new_issue|reason_ok|reason_not_ok","detail","refix":null または {"before","after"}}]}。git 操作はしない。最後に要約を返す。`
}
const groups = args.groups.map((ids, i) => ({ name: `${args.prefix || 'FA'}${i + 1}`, ids }))
return await pipeline(groups,
  g => agent(auditPrompt(g), { label: `audit:${g.name}`, phase: 'Audit', schema: AUD, model: 'opus', effort: 'xhigh' }),
  (_, g) => agent(recheckPrompt(g), { label: `recheck:${g.name}`, phase: 'Recheck', schema: RCK, model: 'opus', effort: 'xhigh' }),
)
