# SUBMIT_STATUS — tiny-spreadsheet-01-run-20261201

## Entry 1 (real submission, 2026-12-03)

| item | value |
|---|---|
| received (server time) | 2026-12-03T11:20:07Z (20:20 JST) |
| submission id | `01a23ba2-13de-7488-ba15-6e3179761ed5` |
| title | Regex-to-JS tiny spreadsheet v3 |
| route | source bundle (`repo_url bundle:e0a4f99f82a4fe0e1d784b340e8f7e7ecb212802`, drand round 34497724); no GitHub repository |
| commit | `722c61c74860ffef40a12f36ddf8bfd3734503ce` (snapshot: `main.ts` 1,971 B = v3 readable without its final line feed, kit starter `LICENSE`) |
| main.ts sha256 | `01c6130a3641b04caec21125d8034d6592b217043202c39e688eb44268598e42` |
| transcript bundle sha256 (as built here) | `e40a6e6b2a3515f957f6acf2a40be3d0fee37f90cf127ba1fcd572eb9e013ad5` |
| fee | none (entry_fee null; nothing paid) |
| official intake + transcript checks | all pass; skips: repo_public/readme/about (source bundle), sponsor_self_entry, thinking_on_task, thinking_fresh (a note, not a refusal: the anchor line was printed after main.ts was first written) |
| authorship (thinking_reproduces) | 29 of 36 counted lines authored (80.5%), 0 unwritten |
| official score (dev phase = practice set) | **1,000,000** (10/10 instances, passed), ranked, prize-eligible (note `partial_usage_lines`) |
| official size | expected 1,978 B (1,971 + 7; starter LICENSE counts 0); the board had not listed the entry yet when this was written |
| board position | not yet shown for this entry; on the board read at 11:22Z, 148 entrants have 1,000,000 with fewer than 1,978 B, so the expected position is about 149 of 8,881 |
| final entry | pinned with `makefun final` at 2026-12-03T11:27:49Z: this entry counts even if later entries are made (pick can change until 22:00Z) |
| final score | drawn after the deadline (drand round 34510812) |

Why not the packed (1,163 B) form: see `PACKED_ENTRY_STATUS.md` (official check fails it; no sanctioned route for Node).

Why a source bundle and not GitHub: the GitHub route needs a public repository created after the opening; this
cloud session may create only private repositories. The source-bundle route needs no GitHub repository and was
accepted.

## Re-submission (mechanical)

`lab/submit_checked.sh` (MODE=check, then MODE=submit with the approved commit and bundle). Keys, bundles,
receipts and the redaction lists stay in a private directory outside every repository; the account key from
`makefun login` is in the CLI's own credentials file. Never resend blindly: a lock per commit forces a status
query after any uncertain send.

## Next

Improvement loop on smaller exact candidates (authorship-valid forms only); a better candidate is re-submitted
only if it beats this entry under score-first, bytes-second ordering and passes every gate again.
