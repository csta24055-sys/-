# SIDECAR_STATUS — loader + binary Brotli sidecar (2026-12-03, ~11:40Z)

Verdict: **automatic checks: not all pass (thinking_revised FAIL). Rule compliance: not confirmed — the
current official text points against it.** Not entered. The perfect readable entry `01a23ba2-…` stays the
pinned final entry. The ≤900 B loop on this form is NOT started (its precondition, confirmed eligibility, is unmet).

## 1. Preservation

`entry-packed/main.ts` (self-extracting, 1,156 B file, contest 1,163 B) unchanged, committed in 49d5198,
sha256 `09e739a7849afc10e109c432988fa0a40eed16bb67f4f88c3ff0fe08155c0d45`.

## 2. Independent reproduction (lab/.sidecar, git-ignored trial repo)

| file | bytes | path bytes | how made |
|---|---|---|---|
| `main.ts` | 93 | 7 | one line, written by the agent: `eval(""+require("zlib").brotliDecompressSync((f=require("fs")).readFileSync(__dirname+"/b")))` |
| `b` | 1,049 | 1 | raw Brotli (q11, mode generic, lgwin 16) of `entry/main.ts` minus its `f=require('fs')` line, written by a script |
| `LICENSE` | 1,065 | — | kit starter, byte-identical, counts 0 |

## 3. Official size

| form | contest size |
|---|---|
| self-extracting (`entry-packed/main.ts`) | 1,163 B |
| **sidecar** (main.ts 93+7, b 1,049+1) | **1,150 B** (−13 B) |
| readable (entered, `01a23ba2-…`) | 1,978 B |

The gain is only the stub's slice/offset text and the `*/` guard; the stream is the same 1,049 B
(the best stream had no `*/` anyway).

## 4. Practice / accuracy / time / determinism (lab/proc.mjs, real /input /output, cwd /, run twice)

| corpus | result | slowest run |
|---|---|---|
| practice (10) | 10/10, identical twice | 78–89 ms |
| dev 0–1000, val 0–2000, audit 0–1000 (5 × 10 runs) | all perfect, identical twice | ≤126 ms |
| cross-0-300, dense-0-300 (known off-distribution) | same as packed v3 (0 / 13,000 pts) | ≤104 ms |

Behaviour is byte-for-byte the v3 program: same outputs as the packed entry on every corpus.

## 5. Official CLI pre-check (kit level 94, `check --kit . --repo lab/.sidecar --transcripts <bundle>`)

13 passed, **1 failed**, 6 skipped, 5 at submission (GitHub items; a real entry would use the source-bundle route).

- `thinking_reproduces` **pass**: "1 of 2 counted lines (50.0%: 1 authored, 1 absent) … the entrypoint main.ts has 1 authored line"; the binary `b` is "left out of both".
- `thinking_revised` **FAIL**: "the entrypoint main.ts takes its final content from 1 message". Official fix: revise
  a counted file over ≥2 messages, or keep "the readable source it was made from … in the repository" (that adds
  ~1,970 B to the counted size and removes the point of packing).
- bundle needed the run record to name the TinyFish MCP server (`--mcp TinyFish=https://agent.tinyfish.ai/mcp`, its documented endpoint).

## 6. Rule compliance (official text read 2026-12-03 ~11:38Z) — separate from the automatic result

| source | text | bearing |
|---|---|---|
| sealed rules (competition page) | "at least 80% of the entry's lines must be authored in them" | the sidecar's program lines are authored nowhere; the binary is simply not counted |
| requirements, thinking_reproduces | "A file a program the agent ran wrote (a generator's or a build step's output, data a script serialized) is not the agent's writing … leave generated output out of the commit where the entry can build it when it runs, or have the agent write that file itself" | `b` is exactly a script-serialized output committed to the repo |
| requirements, thinking_reproduces | the only sanctioned packed form is one the kit's `compress` wrote, counted as its readable source | `compress` is Python-only |
| skill.md Known issues (2026-11-16) | "Commit an entry that runs on Node as its readable source, unpacked" | directly against any Node packed payload |
| feedback reply (known-issue match, report `01a23bb3-0849-721c-8c67-0a005f3c0b88`) | `packed_entrypoint_fails_authorship_by_design`: workaround only via `compress` | no Node route |
| top entrants (kiencx, mfnakmal "Slim loader, 86 B", gentle-badger-68) | dev-phase `prize_eligible: true`, authorship 2 authored / 1 absent | consistent with a loader + sidecar, but code is sealed; dev-phase eligibility is an automatic verdict, not a finalist ruling |

Reading: the sidecar passes the line count only because binary files are left out of it. Making it pass
`thinking_revised` would mean editing the loader twice or adding files purely to satisfy the check. Both shape
the entry around the check, against the official text above. Eligibility is therefore **not confirmed**, so
it is not entered and the 900 B loop on this basis is not started.

## What would change the verdict

An official statement (skill.md Known issues, requirements text, or an answer to report `01a23bb3-…`) that a
Node loader + committed binary payload is accepted for prizes. Re-check: `curl -s https://make.fun/skill.md | grep -n -i -E 'sidecar|binary|compress'`.

## Update 2026-12-03 ~13:20Z (compressed track restarted)

- Loader now reads `bot/b` (the rules fix cwd `/` and the entry at `/bot`): **1,143 B** (main.ts 86+7, b 1,049+1).
  Practice 10/10 and dev 10 sets real process, twice identical.
- Official check (kit level 95): 13 pass, **thinking_revised FAIL**. Cause: only committed files count; the readable
  source kept uncommitted beside the repo is not read, and committing it adds ~1,980 B. The one-line loader cannot
  take its content from 2 messages without a form-only edit (not done).
- Brotli parameter sweep (NPOSTFIX/NDIRECT/context modelling): no gain. Anneal 300 s: −1 B (program rename), stalled.
- v4 source (raw-golfed) compresses worse (1,110 B) than v3's (1,049 B): raw golf and Brotli size pull apart.
- Eligibility unchanged: not confirmed (generated committed file, Node-unpacked guidance, thinking_revised).
