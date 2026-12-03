# RULES_LOCK — tiny-spreadsheet-01-run-20261201

Locked from the official kit on 2026-12-03 (UTC). The kit is not committed; `sh lab/fetch_kit.sh` downloads it again.
Where this file and the kit disagree, the kit wins and this file must be corrected.

| item | value |
|---|---|
| kit | `agent-fun/kit/v1`, phase `dev`, `bundle_sha256` `2e94f06b2bfc1324502e918f176de8aa422573592555b4f252a523bd7b86b514` |
| RULES.txt | sha256 `a6024215ccf56d530d38999d1a653a3b5604149f77989bea3166fc93384b45fb`, 82,709 B |
| scorer | `scorer@ced0c70a…bb03c`, `program@3116055f…f475` |
| entries | open 2026-12-01T22:00Z, close 2026-12-03T22:00Z (= 2026-12-04 07:00 JST); internal deadline of this study 2026-12-04 06:00 JST |
| scored set | drawn after the deadline from a drand quicknet round by the kit's generator (`program/generator`) |

## What an entry is (ENTRY rules)

- `node /bot/main.ts` on Node 22; JavaScript or TypeScript source only (type stripping, erasable syntax); nothing is
  installed; working directory `/`; `/bot` and `/input` read-only; `/output` writable and empty; 1 CPU, 512 MB;
  60 s for the whole set of 10 instances `i001`…`i010`; `TZ=UTC`.
- Input `/input/<id>/workbook.txt`: one cell a line, `<ref>\t<content>`, a formula when the content starts with `=`.
- Output `/output/<id>/values.txt` (the program creates `/output/<id>/`): one line `<ref>\t<value>` for every formula
  cell, each once, any order. A value is a number (`-?digits[.digits][e±digits]`, case-insensitive `e`), a JSON
  string, `TRUE`, `FALSE` or one of `#DIV/0!` `#VALUE!` `#REF!` `#NAME?` `#N/A` `#NUM!` `#CIRC!`.
- The entry is executed twice; the two outputs must be byte-identical.
- Score: 1,000 per instance only when every formula cell matches the key (same type; numbers within
  1e-9 × max(1, |key|)); otherwise 0 for that instance. Maximum 1,000,000 … shown as 1,000 × the mean.
  An answer off its stated format is invalid (0).
- A reward needs a score strictly above the house baseline `plain-eval 1.0.0`.
- Repository at the submitted commit: at most 8,192 B over all regular files.
- Tie-break `size_bytes`: for every file, its bytes plus the bytes of its path; a file byte-identical to the kit's
  starter file of the same path counts 0. With the starter `LICENSE` kept, size = `len(main.ts) + 7`.
- Rank: score, then smaller size, then earlier receipt. 10 submissions per UTC day, 20 in all; the latest one counts.

## What a submission needs besides the program (not exercised here: submission is prohibited in this study)

- A public repository created after entries opened, with an OSI licence file and the make.fun link in its About.
  The research repository predates the opening and holds other projects, so a real submission needs a new repository
  that holds only `main.ts` and `LICENSE` (the whole directory `entry/`).
- The AI coding-agent transcripts of the sessions that built the entry, uploaded with it. Lines of the entry count
  as authored where an agent's Write/Edit call first carries them; lines shown by a tool and typed again count as
  copied; files written by a program count as absent; binary files are left out.
  `rules/…requirements`: authored coverage at least 0.3, unwritten at most 0.4 (applies from 10 lines), the
  entrypoint needs at least one authored line; `competition.yaml` states `min_authored_coverage: 0.8`.
- `makefun compress` (the kit's own packer, LZMA stub) refuses Node entries: "keep it the readable source".
  Consequence for this study: a self-extracting Brotli `main.ts` is written by a program and is partly binary,
  so whether the transcript check accepts it is **unknown** (see AUDIT.md, "Open risks"). `entry/main.ts` is
  therefore kept as readable, hand-written source; the packed form is a second, clearly separated candidate.

## LAB versus ENTRY

- LAB (`lab/`): anything goes that helps research — the kit's generator and evaluator as oracle, virtual conditions,
  synthetic workbooks, extra tooling. Nothing in `lab/` is part of an entry.
- ENTRY (`entry/`): only `main.ts` and the starter `LICENSE`. No code of the kit, of the house baseline or of another
  competitor is copied into it. It must pass under the real conditions above; LAB results transfer to it only after
  re-verification (TRANSFER.md).
- Seeds: `dev` (design and world measurements), `val` (validation of accepted changes), `audit` (final check only,
  never used for a decision), practice set (the kit's). Seed of a set = sha256 of `lab/<family>/<n>`.

## Prohibited in this study

Formal submission; paying an entry fee or any new billing; sending transcripts anywhere; committing secrets or
session logs; changing other projects in the repository; creating a new repository.
