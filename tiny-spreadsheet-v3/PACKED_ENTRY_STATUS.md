# PACKED_ENTRY_STATUS — can the 1,163 B Brotli form be entered legitimately? (2026-12-03, ~11:30Z)

Verdict: **no sanctioned route was found. The packed form was not entered.** The perfect readable entry
(`01a23ba2-…`) stays entered and is pinned as the final entry (`makefun final`, Force_Last rule).

## Evidence

| source | finding |
|---|---|
| official check on a trial repository (packed `main.ts` as built, 1,156 B) | `thinking_reproduces` FAIL: the file is not UTF-8 text, so 0 authored lines; "if main.ts is packed, no packed form of it counts: compress packs only a Python entrypoint" |
| same with a hand-written stub line + generated payload | same FAIL (still not UTF-8); `thinking_revised` also fails |
| `bundle --compress-source main.ts=<readable source>` (the official link between a packed entry and its source) | source is uploaded, but the check re-packs it with `compress` (Python lzma stub, 1,298 B) and compares byte for byte: never matches a Node entry, FAIL |
| kit `compress --help` (kit level 94) | "a Node entry (main.ts, main.js) is refused, nothing written: keep it the readable source" |
| make.fun/skill.md, Known issues (listed 2026-11-13 and 2026-11-16) | "Commit an entry that runs on Node as its readable source, unpacked; where a size cap is in the way, shorten the source itself, since a payload packed any other way fails thinking_reproduces" |
| public records of the board's top entries (GET /api/submissions/<id>) | 892–979 B entries titled Brotli-packed are `prize_eligible: true` in the dev phase; their authorship summary is 3 counted lines: 2 authored, 1 absent (2 of 3 with `coverage_below_gate` among efficiency gaps). Their code and transcripts are sealed until the deadline, so how the payload line is encoded is not visible. Dev-phase eligibility is not a final ruling: finalist review comes later |
| web search (TinyFish) | no public write-up from those entrants on the authorship question |
| official feedback | question filed (report `01a23ba9-f85a-73e9-9bdd-861ce106fc90`); the service never replies directly, and no known issue matched |

## Reading

The only official link between a packed entrypoint and its readable source is `compress`, which is Python-only.
A UTF-8 stub-plus-payload file would pass the automatic line count (2 authored, 1 absent, under the 10-line
limit), but the guide says such payloads are outside the rule for Node. Building one to pass the count would be
shaping the file around the check, which this study's instructions forbid. So it was not done.

## What would change the verdict

- make.fun adds a Node stub to `compress` (or accepts `--compress-source` for Node), or
- the feedback is answered in the docs (skill.md Known issues / requirements) saying the stub-plus-payload form is accepted.

Re-check before the deadline with: `curl -s https://make.fun/skill.md | grep -n -i compress` and the kit's
`compress --help` from a freshly downloaded kit.
