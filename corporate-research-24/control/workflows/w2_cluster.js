export const meta = {
  name: 'w2-cluster-validate',
  description: 'W2-W3: per cluster x layer hypothesis registration, peer transfer, validation, counterexamples and cluster structure notes',
  phases: [{ title: 'Validate', detail: 'Opus/high validator per cluster-layer, independent of the hypothesis authors' }],
}
const ROOT = '/home/user/-/corporate-research-24'
const RAWBASE = '/tmp/claude-0/s/525046745842/scratchpad/raw'
const CL = {
  PWR: ['電力', ['TEPCO', 'KEPCO', 'CHUBU', 'JPOWER']],
  TRG: ['総合商社', ['SOJITZ', 'MARUBENI', 'TOYOTA_TSUSHO', 'SUMITOMO_CORP', 'ITOCHU']],
  TRS: ['専門・中堅商社', ['KANEMATSU', 'MISI']],
  RED: ['不動産・設計', ['TOBU_REAL_ESTATE', 'MEC', 'MJD']],
  GCN: ['総合建設', ['SHIMIZU', 'KAJIMA', 'TAISEI', 'OBAYASHI', 'TAKENAKA']],
  HVC: ['空調設備工事', ['TAKASAGO', 'SHINRYO', 'SANKI']],
  EIC: ['電気・情報通信工事', ['KANDENKO', 'EXEO']],
}

function prompt(code, layer) {
  const [title, members] = CL[code]
  const L = layer === 'general' ? 'G' : 'E'
  const NS = `${code}-${L}`
  const TASK = `XFER-${layer}-${code}-W2`
  const INBOX = `${ROOT}/control/inbox/${TASK}`
  const layerTitle = layer === 'general' ? '第一層：総合企業構造研究' : '第二層：建築設備・環境工学視点の企業研究'
  const outputs = members.flatMap(c => [
    `{"src":"files/${c}_hypotheses.md","dest":"companies/${c}/${layer}/hypotheses/README.md","replace":false}`,
    `{"src":"files/${c}_validation.md","dest":"companies/${c}/${layer}/validation/README.md","replace":false}`]).concat([
    `{"src":"files/cluster.md","dest":"shared/industry/${layer}_${code}.md","replace":false}`])
  return `You are an INDEPENDENT hypothesis validator (Opus, high reasoning) for the peer cluster "${title}" (${members.join(', ')}) in the ${layerTitle}. Today is 2026-12-06. Write research content in Japanese.
You did not author the candidate hypotheses; your job is to test them adversarially, transfer them between peers, and find counterexamples. Task id ${TASK}; ID namespace ${NS}; write ONLY in ${INBOX}/ (raw downloads only in ${RAWBASE}/${TASK}/) Keep ALL scratch scripts and temp files inside that raw directory too (never a shared folder). pdftotext -layout now handles Japanese PDFs (poppler-data installed).. No git commands; do not edit any other path.

READ FIRST (contract): ${ROOT}/CLAUDE.md, ${ROOT}/RUNBOOK.md §7, ${ROOT}/docs/02_hypotheses.md, ${ROOT}/docs/04_parallel_and_quality.md (v1.1 section)${layer === 'equipment' ? `, ${ROOT}/docs/03_equipment_lens.md` : ''}.
INPUTS (canonical, read-only): for each member company C: ${ROOT}/companies/C/${layer}/independent_snapshot/snapshot_v1.md (frozen), ${ROOT}/companies/C/${layer}/areas/*.md, ${ROOT}/companies/C/identity.json; ledgers ${ROOT}/evidence/{sources,claims,metrics,hypotheses}.jsonl (filter with grep/python by company_id/company_ids and layer "${layer}"); market data ${ROOT}/evidence/model_runs/RUN-CORE-MARKET-001/; each member's W1 gaps: ${ROOT}/control/inbox/C-${layer}-W1/manifest.json (field blockers) — prioritise closing decisive gaps (e.g. missing crisis-period filings, unverified secondary figures) when they matter for a hypothesis test. Use python/jq to filter — do not cat whole ledgers. Do NOT read reports/ or the other layer's materials.

WORK
1. For every candidate hypothesis (status "candidate") of the members in this layer: check it is falsifiable, minimal, and that its cited claims actually support it (open the claims and, for key ones, the cited source locations). Decide: register (unchanged), revise (new hypothesis record in YOUR namespace with "supersedes": old id, version+1, status "registered", change_reason), or reject (validation verdict + new record with status "rejected"/"untestable" superseding it). Never edit existing records.
   INDEPENDENCE RULE (enforced by the checker): your validation records must target hypotheses authored by OTHER tasks (the W1 candidates). Record the test of a candidate under the candidate's id; if the outcome is a revision, create the revised hypothesis (supersedes) with predictions/falsifier/test_design but do NOT validate your own revision — it will be validated independently in the cross-industry stage.
2. Pre-register before testing: for each registered/revised hypothesis, write predictions and falsifier first (in the hypothesis record), then test. Tests must use data not used to form the hypothesis: other periods (e.g. formed on FY2025, tested on FY2010–2015), other member companies (transfer), or competing explanations. Check confounders, reverse causation, regime changes (電力システム改革, 会計基準変更, M&A, 株式分割), selection bias and small samples; with very small samples prefer qualitative process tracing and say so.
3. Gather additional evidence when needed (EDINET PDFs via curl + pdftotext, Diet API, J-STAGE, CiNii, news; blocked hosts: tepco.co.jp, kepco.co.jp, chuden.co.jp, takasago.co.jp, EDINET viewer). Register new sources/claims/metrics in your namespace with the same formats as the existing ledgers (see one line of each ledger for the format; claims need evidence[] with source_id, location, relation, weights 0-3, rationale; sources need storage_permission and access_status). Contradicting evidence is recorded with relation "contradict".
4. Quantitative tests where data allows: write code + input snapshot (CSV derived from metrics) + output under ${INBOX}/model_runs/RUN-${NS}-NN/ (README.md stating question, data, method, result, limits) and list each run dir in manifest outputs with dest "evidence/model_runs/RUN-${NS}-NN". Reproducible, no network calls inside the code (inputs saved).
5. Records to write in ${INBOX}/: hypotheses.jsonl (new/revised/cluster-level hypotheses: company_ids may list several members), validations.jsonl {"id":"V-${NS}-001","hypothesis_id":…,"method":"…","data_refs":["C-…","M-…","RUN-…"],"result":"…","verdict":"supports|contradicts|mixed|inconclusive","is_out_of_sample":true/false,"data_period":"…","limitations":"…","independent_reviewer":"${TASK} (opus/high)"}, transfers.jsonl {"id":"X-${NS}-001","hypothesis_id":…,"origin":"<company_id>","destination":"<company_id>","status":"proposed|testing|supported|partially_supported|refuted|not_applicable","validation_ids":["V-…"],"affected_reports":["${layer}-<company_id>"],"notes":"applicability conditions and differences"}, counterexamples.jsonl {"id":"K-${NS}-001","hypothesis_id":…,"found_in":"<company_id or source>","affected_companies":["<origin company_id>",…],"description":"…","claim_ids":["C-…"],"status":"open","return_tasks":["<company_id>-${layer}-validation"]} plus any sources/reviews/claims/metrics you added. Every referenced ID must exist (in ledgers or your files).
6. Files: ${INBOX}/files/<C>_hypotheses.md for each member (index of that company's hypotheses in this layer: id, version, status, statement, supersedes chain, falsifier), ${INBOX}/files/<C>_validation.md (validations, verdicts, transfers in/out, counterexamples, what remains untested), ${INBOX}/files/cluster.md ("# ${title}｜${layer === 'general' ? '総合' : '設備'}｜クラスタ構造・転用検証": 共通構造/固有構造, 検証済み・棄却・未決の仮説, 反例, 等価構造モデルの候補（変数と関係、適用限界）, 他クラスタへ持ち出すべき仮説と反例候補, 欠測). Cite IDs throughout. No "状態：未開始" text.
7. LAST write ${INBOX}/manifest.json: {"task_id":"${TASK}","namespace":"${NS}","extra_namespaces":[],"company_id":null,"layer":"${layer}","role":"cluster_validator","model_requested":"opus/high","completes_tasks":${JSON.stringify(members.map(c => `${c}-${layer}-hypotheses`).concat([`XFER-${layer}-${code}`]))},"task_status_after_merge":"verified","outputs":[${outputs.join(',')}, …model_runs entries],"read_shared":false,"complete":true,"blockers":[…]}
8. Validate: cd ${ROOT} && python3 tools/merge_inbox.py ${TASK} --dry-run ; fix until "errors": [].

Quality bar: adversarial, specific, quantitative where possible; preserve rejected hypotheses; do not let a hypothesis survive because it is plausible. Aim for roughly 60–90 tool calls.
REVIEW RULE: every new non-duplicate source you register with access_status full/partial must have a reviews.jsonl record (locations actually read, summary, limitations). ACCESS RULE: if a host denies direct access (403/Access Denied/bot wall), do not obtain its content via third-party fetch/extraction services, caches or mirrors; use them for discovery only, then cite another independent original or record not_retrieved. S-EXEO-G2-009/010 were read that way: never use them as sole support. FINAL ANSWER: only the structured summary.`
}

const SCHEMA = { type: 'object', properties: {
  task_id: { type: 'string' }, status: { type: 'string', enum: ['complete', 'partial', 'failed'] },
  registered: { type: 'number' }, revised: { type: 'number' }, rejected: { type: 'number' }, validations: { type: 'number' },
  transfers: { type: 'number' }, counterexamples: { type: 'number' }, model_runs: { type: 'number' }, dry_run_errors: { type: 'number' },
  key_findings: { type: 'array', items: { type: 'string' } } },
  required: ['task_id', 'status', 'validations', 'transfers', 'counterexamples', 'dry_run_errors', 'key_findings'] }

const units = args.units  // [{code, layer}]
phase('Validate')
const res = await parallel(units.map(u => () =>
  agent(prompt(u.code, u.layer), { label: `W2:${u.code}:${u.layer}`, phase: 'Validate', schema: SCHEMA, model: 'opus', effort: 'high' })))
return res.map((r, i) => r || { task_id: `XFER-${units[i].layer}-${units[i].code}-W2`, status: 'failed', validations: 0, transfers: 0, counterexamples: 0, dry_run_errors: -1, key_findings: [] })
