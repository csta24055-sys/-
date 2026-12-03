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
| official size | **1,978 B** (board, read 2026-12-03 ~11:31Z) |
| board position (dev phase) | **150th** (read ~11:31Z); paid places go to 50th (about 1,149 B at that time) |
| final entry | pinned with `makefun final` at 2026-12-03T11:27:49Z: this entry counts even if later entries are made (pick can change until 22:00Z) |
| final score | drawn after the deadline (drand round 34510812) |

Why not the packed (1,163 B) form: see `PACKED_ENTRY_STATUS.md` (official check fails it; no sanctioned route for Node).

Why a source bundle and not GitHub: the GitHub route needs a public repository created after the opening; this
cloud session may create only private repositories. The source-bundle route needs no GitHub repository and was
accepted.

## Entry 2 (real submission, 2026-12-03) — current final

| item | value |
|---|---|
| received | 2026-12-03T12:01:56Z (21:01 JST) |
| submission id | `01a23bc8-5d72-72e5-8b0f-ea1135d06283` |
| title | Regex-to-JS tiny spreadsheet v4 |
| route | same source bundle (`bundle:e0a4f99…`, same drand anchor) |
| commit | `358a83b66a243dc1b4854c610cc15da687baec52` (`main.ts` 1,849 B, copy in `entry-v4/main.ts`, sha256 `b151b80c…46b3`) |
| changes vs v3 | readable source shortened by authored edits only: replacement chain as a table folded by reduce; `--`/`&` one rule; `$` strip folded into the quoted-number rule; one `match` alias; MIN/MAX/SUM/AVERAGE from one wrapper map; shared numeric filter for COUNT/X; fewer temporaries in the range walk and the output path; ASI-safe line order |
| local gates before send | practice 10/10; 10k dev + 20k val + 10k fresh audit3 seeds all exact; real process twice identical, slowest ~105 ms per ten; kit level 95 `check` 14 pass / 0 fail |
| official checks | all pass (security audit, thinking_revised 7 messages, thinking_committed, …) |
| authorship | 26 of 34 lines (76.4%; 5 copied, 3 read). Live threshold 30%; the 0.8 figure is the efficiency gate (`coverage_below_gate`), which on the board's top 40 leaves `prize_eligible: true` (27 of them below 0.8). No line was re-typed to move the count |
| official score | **1,000,000**, `prize_eligible: true` (reasons: coverage_below_gate, partial_usage_lines, inconsistent_usage_lines — efficiency only) |
| official size | **1,856 B** expected (1,849 + 7) — read from the board when it refreshes |
| fee | none |
| final entry | pinned with `makefun final` at 2026-12-03T12:02:56Z (replaces entry 1's pin, only after this entry was scored and eligible) |

## Re-submission (mechanical)

`lab/submit_checked.sh` (MODE=check, then MODE=submit with the approved commit and bundle). Keys, bundles,
receipts and the redaction lists stay in a private directory outside every repository; the account key from
`makefun login` is in the CLI's own credentials file. Never resend blindly: a lock per commit forces a status
query after any uncertain send.

## Next

Improvement loop on smaller exact candidates (authorship-valid forms only); a better candidate is re-submitted
only if it beats this entry under score-first, bytes-second ordering and passes every gate again.
