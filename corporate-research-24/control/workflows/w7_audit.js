export const meta = {
  name: 'w7-audit',
  description: 'W7: independent audit of formal reports (structure, evidence chain to originals, contract, bias), issue ledger',
  phases: [{ title: 'Audit', detail: 'Opus/xhigh auditors, separate from authors' }],
}
const ROOT = '/home/user/-/corporate-research-24'
const RAWBASE = '/tmp/claude-0/s/525046745842/scratchpad/raw'
function prompt(batch, layer, idx) {
  const TASK = `AUDIT-${layer}-B${idx}-W7`
  const INBOX = `${ROOT}/control/inbox/${TASK}`
  const list = batch.map(b => `${b.cid} -> ${ROOT}/${b.path}`).join('\n')
  return `You are an INDEPENDENT AUDITOR (Opus, extra-high reasoning). You did not write these reports. Today is 2026-12-06. Audit language: Japanese for findings. Task ${TASK}; write ONLY in ${INBOX}/ (raw downloads in ${RAWBASE}/${TASK}/) Keep ALL scratch scripts and temp files inside that raw directory too (never a shared folder). pdftotext -layout now handles Japanese PDFs (poppler-data installed).; no git; do not edit reports or ledgers.
Reports to audit (layer ${layer}):
${list}
CONTRACT: ${ROOT}/CLAUDE.md, ${ROOT}/RUNBOOK.md §8, ${ROOT}/docs/01_evidence.md, ${ROOT}/docs/05_report_contract.md, ${ROOT}/config/report_sections.json${layer === 'equipment' ? `, ${ROOT}/docs/03_equipment_lens.md (the equipment report must not be a shortened general report)` : ''}.
For EACH report:
1. Structure/contract: required headings present with substantive content; facts/考察/仮説/検証/限界/結論 separated; history vs latest year separated; equivalent model present; rejected hypotheses and counterexamples treated honestly; no advice to individuals, no ranking, no non-executive personal names.
2. Evidence chain: pick at least 8 of the most important numeric or decisive statements per report; resolve each cited ID in the ledgers (${ROOT}/evidence/*.jsonl, ${ROOT}/shared/*.jsonl; use python filtering) down to the source locator and location; for at least 3 per report actually re-open the original (curl/pdftotext for EDINET PDFs at disclosure2dl.edinet-fsa.go.jp, WebFetch for web pages; blocked hosts: tepco.co.jp, kepco.co.jp, chuden.co.jp, takasago.co.jp) and confirm the value/statement at the cited location. Record mismatches, unsupported inferences presented as facts, wrong periods/units/scopes (連結/単体, FY), double-counted same-original sources, missing contradicting evidence, overreach beyond evidence.
3. Logic: does the structure model follow from validated hypotheses? Are falsified hypotheses still used? Are causal claims guarded against confounding/reverse causation? Are conditional scenarios conditional?
4. Severity: critical = fabricated/false key fact or source, conclusion contradicted by evidence; major = material unsupported claim, wrong number used in an argument, contract section missing/hollow, independence breach; minor = local wording, citation precision, small omissions.
OUTPUT FILES in ${INBOX}/:
- issues.csv with header id,severity,target,evidence,finding,owner,status,resolution,recheck ; ids AUD-${layer.toUpperCase().slice(0, 3)}-<company_id>-NN ; target = report path + section ; evidence = IDs/locations/what you re-checked ; owner = "<company_id>-${layer}-W5" ; status "open" ; resolution and recheck empty.
- files/<company_id>.md per report: "# 独立監査記録｜<company_id>｜${layer}" with: verdict (pass / pass_with_minor / needs_fix / reject), checked statements table (statement, cited ID, resolved source+location, re-opened? yes/no, result), structural findings, strengths, required fixes.
- manifest.json LAST: {"task_id":"${TASK}","namespace":"AUD${idx}${layer[0].toUpperCase()}","extra_namespaces":[],"company_id":null,"layer":"${layer}","role":"auditor","model_requested":"opus/xhigh","completes_tasks":[],"task_status_after_merge":"reviewed","outputs":[${batch.map(b => `{"src":"files/${b.cid}.md","dest":"audit/reviews/${layer}_${b.cid}.md","replace":false}`).join(',')}],"read_shared":true,"complete":true,"blockers":[]}
- Then cd ${ROOT} && python3 tools/merge_inbox.py ${TASK} --dry-run ; fix until errors [].
Be rigorous and specific; do not inflate severity, do not wave issues through. Aim for 50–80 tool calls.
ACCESS RULE: if a host denies direct access (403/Access Denied/bot wall), do not obtain its content via third-party fetch/extraction services, caches or mirrors; use them for discovery only, then cite another independent original or record not_retrieved. S-EXEO-G2-009/010 were read that way: never use them as sole support. Also flag (major) any report statement presented as fact whose only support is a metadata_only/not_retrieved source or a search-engine index summary (UNVERIFIED RULE). FINAL ANSWER: structured summary only.`
}
const SCHEMA = { type: 'object', properties: {
  task_id: { type: 'string' }, verdicts: { type: 'array', items: { type: 'object', properties: { company_id: { type: 'string' }, verdict: { type: 'string' }, critical: { type: 'number' }, major: { type: 'number' }, minor: { type: 'number' }, statements_checked: { type: 'number' }, reopened: { type: 'number' } }, required: ['company_id', 'verdict', 'critical', 'major', 'minor'] } },
  dry_run_errors: { type: 'number' } }, required: ['task_id', 'verdicts', 'dry_run_errors'] }
phase('Audit')
const batches = args.batches // [{layer, idx, items:[{cid,path}]}]
const res = await parallel(batches.map(b => () => agent(prompt(b.items, b.layer, b.idx), { label: `W7:audit:${b.layer}:B${b.idx}`, phase: 'Audit', schema: SCHEMA, model: 'opus', effort: 'xhigh' })))
return res
