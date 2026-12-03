# MODEL_ROUTER_STATUS

## 2026-12-03 20:50 JST — parent session stops (router rule)
- Parent: configured `claude-fable-5-2`, effort high, last served `claude-fable-5-2` (from the session record).
- `.claude/agents/makefun-*` arrived on the branch at 19:59 JST, after this session started; they are **not loaded**
  here (the Agent tool does not list them). Using them needs a new session on this branch.
- Worker that was running: one general-purpose agent requested with model opus, effort medium (recorded
  `requestedModel claude-opus-5-5`, effort medium), started before the router existed. Stopped by the parent at
  20:22 JST; its completed outputs are in `lab/out/dnc_variants.csv` (186 variants) and `lab/out/cmp/` (8 of 10
  confirmation configs).
- Budget: session counter reads cost_usd 31.02 for the parent session; rate-limit status `allowed_warning`
  (seven-day). Remaining allowance in points is not exposed → per the router: no further AI calls, report to user.
- Stage reached (router order): step 1 (worker: research, reproduction, experiments) partially complete; steps 2–5
  (architect, worker compression/regression, auditor, finalizer) **not started**.
- Measured sizes: best/safe 4,942 B, minimal 707 B (bytes + 7). Diff verification: practice 1,000,000 for all three;
  101-set perfect rates 99 / 92 / 77.
- Commits: branch `research/nonogram-v3`, see `git log`. No formal submission, no payment, no external transmission
  of records.
- Next stage when resumed: finish step 1 (modulated rule into the entry), then architect.
