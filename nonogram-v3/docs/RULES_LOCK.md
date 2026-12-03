# RULES_LOCK — nonogram-solver-01-run-20261202 (locked 2026-12-03 16:30 JST from the official kit)

Sources read in full (not from memory): `GET /api/competitions/<slug>/requirements`, `GET /api/competitions/<slug>` (rules text),
kit tarball `/c/<slug>/kit` (sha256 `73254113e0653593bda92333559788458a8a0a4bf4a32e1920b8f072f377bebc`, bundle_sha256 `7838144a…aed73`),
`program/generator/{draw.ts,rng.ts,subject/generate.mjs,subject/nonogram.mjs}`, `program/scorer/{score.ts,checker/check.mjs}`, `starter/`.

| Item | Locked value | Where confirmed |
|---|---|---|
| Entry point | `node /bot/main.ts`, Node 22 (type stripping, erasable syntax only), built-ins + committed source only | rules "Runtime and sandbox" |
| I/O | read `/input/<id>/puzzle.txt` (i001..i010), write `/output/<id>/solution.txt` (≤ 8,192 bytes, create the dir) | rules, starter |
| puzzle.txt | `"<W> <H>"`, then H row clue lines, then W column clue lines; lengths space-separated; empty line clue is `0`; trailing newline | generate.mjs header, `puzzleText` |
| solution.txt | H lines of exactly W chars, `#` filled / `.` empty; final newline optional | check.mjs |
| Scoring | 1000 points per instance iff every row and column clue matches (any solution, not only the planted one); else 0. **No partial credit, no time term.** score = 1000 × mean, max 1,000,000 | check.mjs `points`, rules |
| Gate | all 10 answered in valid format ("passed"); wrong-size grid or other chars = unanswered, ranks below every passing entry | rules, check.mjs |
| Limits | 60 s wall for the whole set, 1 CPU, 512 MB, 64 pids, no network, read-only /bot and /input | requirements `run_completes` |
| Determinism | executed twice, outputs must match byte for byte; must not read the clock / environment as variation | requirements `run_deterministic`, rules |
| Size (tie-break) | sum over every file of (bytes + bytes of its path); **a file byte-identical to the kit starter file at the same path counts 0** → with the starter `LICENSE` kept, size = len(main.ts) + 7 | rules "Your repository", harness.size `bytes-all-files` v1 |
| Repo cap | 1 MiB all files; no answer tables; everything executed must be in the repo (reading own shipped files is allowed) | rules, `entry_size` |
| Repo conditions | public at submission, created after 2026-12-02T12:00Z, OSI licence file, GitHub About text | requirements checks |
| Ranking | score desc, then size asc, then earlier receipt; one place per entrant; must be strictly above house baseline line-guess 1.0.0 | rules "Ranking" |
| Quota | 10/UTC day, 20 total, last submission is final (Force_Last) | bundle.submission_rule |
| Deadline | entries close 2026-12-04T12:00:00Z (21:00 JST); scored set from drand round 34527612 (first round ≥ 12:10Z) | rules "Schedule" |
| Instance tiers | idx1-2: side 15–25, density 0.58–0.66; idx3-4: 20–30, 0.58–0.64; idx5-6: 40–50, 0.50–0.56; idx7-10: 60–70, 0.49–0.53. W and H drawn independently; cells i.i.d. at the drawn density; kept only if line solving to a fixed point does **not** finish (≤ 400 redraws) | generate.mjs `TIERS` |

Consequences fixed for this study
- Only full solutions count, so the unit of success is the puzzle and the unit of rank is the 10-puzzle set (all-or-nothing vs. the 1,000,000 tie group).
- Among entries that reach 1,000,000 on the scored set, rank is decided by bytes of `main.ts` (+7). Public board: dozens of entries at 1,000,000 on practice; smallest reported 474–530 B.
- Budget must be counted in work (iterations), never the clock.
- Not done in this study (by instruction): formal submission, payment, sending transcripts anywhere.
- The scored round's data is not predicted, fetched or memorised; LAB seeds are `sha256("nonogram-lab/<split>/<n>")`, unrelated to drand.
