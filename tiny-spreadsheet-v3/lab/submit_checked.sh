#!/usr/bin/env bash
set -Eeuo pipefail
umask 077
# Run with bash. Only official CLI; no keys or logs in the research repository.
# Required env: KIT (absolute kit dir), BOT (absolute submission checkout),
# BUNDLE (absolute actual transcript bundle), KEYPAIR (absolute connected wallet file),
# RECEIPTS (absolute private directory outside all repositories), TITLE.
# MODE=check by default. MODE=submit and APPROVED_COMMIT + APPROVED_BUNDLE_SHA
# are needed for an actual send, after the caller verifies all gates in SUBMIT_PIPELINE.md.
SLUG=tiny-spreadsheet-01-run-20261201
MODE="${MODE:-check}"
[[ "$MODE" == check || "$MODE" == submit ]] || { echo "Invalid MODE" >&2; exit 2; }
for n in KIT BOT BUNDLE KEYPAIR RECEIPTS TITLE; do [[ -n "${!n:-}" ]] || { echo "Missing $n" >&2; exit 2; }; done
for n in KIT BOT BUNDLE KEYPAIR RECEIPTS; do [[ "${!n}" == /* ]] || { echo "$n must be absolute" >&2; exit 2; }; done
[[ -f "$KIT/cli/makefun.mjs" && -f "$BUNDLE" && -s "$BUNDLE" && -f "$KEYPAIR" ]] || { echo "Missing CLI, real bundle, or connected wallet file" >&2; exit 2; }
[[ "$(git -C "$BOT" rev-parse --show-toplevel)" == "$(cd "$BOT" && pwd -P)" ]] || { echo "BOT must be submission repository root" >&2; exit 2; }
[[ -z "$(git -C "$BOT" status --porcelain)" ]] || { echo "Submission checkout not clean" >&2; exit 2; }
COMMIT="$(git -C "$BOT" rev-parse HEAD)"
[[ "$(git -C "$BOT" ls-tree --name-only -r HEAD | LC_ALL=C sort)" == $'LICENSE\nmain.ts' ]] || { echo "Unexpected files in submission commit" >&2; exit 2; }
[[ "$(git -C "$BOT" ls-tree HEAD main.ts | cut -d" " -f1)" == 100644 || "$(git -C "$BOT" ls-tree HEAD main.ts | cut -d" " -f1)" == 100755 ]] || exit 2
REMOTE="$(git -C "$BOT" remote get-url origin)"
case "$REMOTE" in https://github.com/*) REPO_URL="${REMOTE%.git}";; git@github.com:*) REPO_URL="https://github.com/${REMOTE#git@github.com:}"; REPO_URL="${REPO_URL%.git}";; *) echo "Unsupported repo remote; do not print credentials" >&2; exit 2;; esac
[[ "$REPO_URL" =~ ^https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ && "$REPO_URL" != https://github.com/csta24055-sys/- ]] || { echo "Invalid or research repository" >&2; exit 2; }
[[ "$(git -C "$BOT" ls-remote origin "$(git -C "$BOT" symbolic-ref HEAD)")" == "$COMMIT"$'\t'* ]] || { echo "Submission commit is not current remote branch head" >&2; exit 2; }
BUNDLE_SHA="$(node -e 'const fs=require("fs"),c=require("crypto");console.log(c.createHash("sha256").update(fs.readFileSync(process.argv[1])).digest("hex"))' "$BUNDLE")"
mkdir -p "$RECEIPTS"; chmod 700 "$RECEIPTS"
[[ -z "$(git -C "$RECEIPTS" rev-parse --show-toplevel 2>/dev/null || true)" ]] || { echo "Receipts must be outside git repositories" >&2; exit 2; }
if [[ "$MODE" == submit ]]; then
  [[ "${GATES_CONFIRMED:-}" == yes && "${APPROVED_COMMIT:-}" == "$COMMIT" && "${APPROVED_BUNDLE_SHA:-}" == "$BUNDLE_SHA" ]] || { echo "Exact candidate, bundle and gates need approval by executing parent" >&2; exit 2; }
  [[ "$(date -u +%s)" -lt 1796335200 ]] || { echo "Deadline reached; no submission" >&2; exit 2; }
fi
cd "$KIT"
node cli/makefun.mjs grade-local --kit . --bot "$BOT" --driver process
node cli/makefun.mjs check --kit . --repo "$BOT" --transcripts "$BUNDLE"
printf "commit=%s\nbundle_sha256=%s\n" "$COMMIT" "$BUNDLE_SHA"
[[ "$MODE" == submit ]] || exit 0
# Parent must inspect actual check verdicts and local grade, not just command exit code.
# Approval flags certify the SAME frozen candidate and bundle were inspected in check mode.
[[ "$(date -u +%s)" -lt 1796335200 ]] || { echo "Deadline reached; no submission" >&2; exit 2; }
LOCK="$RECEIPTS/$SLUG-$COMMIT.lock"
mkdir "$LOCK" || { echo "A send was already attempted for this commit; resolve receipt/status before retry" >&2; exit 2; }
printf "%s\n" "$BUNDLE_SHA" > "$LOCK/bundle.sha256"
node cli/makefun.mjs submit --competition "$SLUG" --repo-url "$REPO_URL" --commit "$COMMIT" --title "$TITLE" --bundle "$BUNDLE" --keypair "$KEYPAIR" > "$LOCK/receipt.private" 2> "$LOCK/stderr.private" || { echo "Submit uncertain/failed; inspect private receipt and query official status before retry." >&2; exit 3; }
echo "CLI submit returned; inspect private receipt, retrieve submission_id, query official status and verify eligibility. Do not assume accepted."
