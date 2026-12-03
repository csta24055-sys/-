# TRANSFER — from LAB to ENTRY

LAB results do not enter the entry by copying code. A finding is first stated as a rule ("cycles can be detected during
evaluation"), then written again by hand in `entry/main.ts`, then re-verified under the real conditions. The builder
(`lab/build.mjs`) and the entry are two independent programs; the builder's text was never pasted into the entry.

## What was transferred

| finding (LAB evidence) | how it appears in ENTRY | re-verification under real rules |
|---|---|---|
| regular-expression rewrite + `eval` is the smallest exact architecture (syntax controls) | the rewrite chain in `j` | 30,000 official workbooks exact; practice set 1,000,000 |
| dynamic cycle detection equals the static rule on official workbooks (dependency 3) | memo slot exists-but-empty → `#CIRC!` | same; limit recorded (dense family 13/100) |
| rounding only where a number becomes text (arithmetic 3) | `toPrecision(15)` inside the text-of-value function only | same |
| memo keyed by formula text (storage 3) | `m[N]` with `N` the cell's content | same |
| every coercion/edge rule is needed (single-rule table, W3) | all eleven rules kept | each rule's removal fails 6–77% of workbooks |
| lazy IF by comma scan beats thunks (branch, evaluation) | scan callback in the last `replace` | same |
| Brotli self-extraction, stub binds `fs` (compression 2, hand line 3) | `entry-packed/main.ts` made by `lab/pack.mjs --stub-fs` | real processes, twice, byte-identical; equal outputs to the readable form |
| line order, equivalent spellings, identifier letters (hand line 4) | the text of `entry/main.ts` itself (rewritten by hand from the search recipe; byte-identical to the search output) | all checks repeated on the rewritten file |

## What was deliberately not transferred

| finding | why not |
|---|---|
| virtual conditions (numeric only, no IF, one error code, acyclic, ideal dates, integer only) | they hold only on a subset; the contest scores everything |
| static cycle rule, parser, rank comparison, unit ranges (the "general" line) | exact but 180–540 B larger; the official distribution does not reward them |
| no cache (−3 B) | time risk (4.5× slower; time-outs on dense workbooks) |
| stub without the trailing cut (−3 B) | relies on undocumented decoder behaviour |
| fold kernels, table-driven rewrite loop, split range arguments | smaller as text, larger packed; candidates for a text-size entry only |
| dictionary packer | 400+ B larger than Brotli |

## Order of the transfer checks (repeatable)

```sh
node lab/difftest.mjs entry/main.ts lab/.cache/dev-0-100.jsonl      # in-process, design seeds
node lab/difftest.mjs entry/main.ts lab/.cache/val-0-1000.jsonl     # validation seeds
node lab/pack.mjs entry/main.ts --stub-fs --out entry-packed/main.ts
node lab/proc.mjs entry lab/.cache/practice.jsonl                   # real process, official practice set
node lab/proc.mjs entry-packed lab/.cache/practice.jsonl
node lab/proc.mjs entry-packed lab/.cache/audit-0-1000.jsonl --max 1000   # audit seeds: once, at the end, never for a decision
```

Results of the last run of this sequence are in `AUDIT.md`.
