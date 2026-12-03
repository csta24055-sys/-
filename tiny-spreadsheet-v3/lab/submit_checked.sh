#!/usr/bin/env bash
# Checked submission for tiny-spreadsheet-01-run-20261201 through the official CLI only.
# Route: source bundle (no GitHub repository): the entry repository is lab/.submit (git-ignored here),
# started by the kit's init, so its root commit is the drand anchor naming the entrant's wallet.
# Nothing secret lives in this research repository: keys, bundles and receipts stay under $PRIV.
#
# Env (all absolute paths):
#   KIT      unpacked official kit (cli/makefun.mjs)
#   BOT      the entry repository (lab/.submit), clean, HEAD = candidate
#   PRIV     private directory outside every repository (keypair, bundles, receipts), mode 700
#   KEYPAIR  wallet keypair on the account (default $PRIV/wallet.json)
#   TITLE    public entry title (no handle, no secret)
#   REDACT_FILE  optional: personal details, one per line (outside every repository)
#   MCP      optional: space-separated name=url records of MCP servers the sessions used
# MODE=check (default): bundle + official check + real-process grade, prints commit and bundle sha.
# MODE=submit: needs GATES_CONFIRMED=yes APPROVED_COMMIT=<sha> APPROVED_BUNDLE=<path> APPROVED_BUNDLE_SHA=<sha>
#   from a check run whose output was read (not only its exit code).
set -Eeuo pipefail
umask 077
SLUG=tiny-spreadsheet-01-run-20261201
DEADLINE=1796335200   # 2026-12-03T22:00:00Z
MODE="${MODE:-check}"
HERE="$(cd "$(dirname "$0")" && pwd)"
[[ "$MODE" == check || "$MODE" == submit ]] || { echo "Invalid MODE" >&2; exit 2; }
for n in KIT BOT PRIV TITLE; do [[ -n "${!n:-}" ]] || { echo "Missing $n" >&2; exit 2; }; done
KEYPAIR="${KEYPAIR:-$PRIV/wallet.json}"
for n in KIT BOT PRIV KEYPAIR; do [[ "${!n}" == /* ]] || { echo "$n must be absolute" >&2; exit 2; }; done
[[ -f "$KIT/cli/makefun.mjs" && -f "$KEYPAIR" ]] || { echo "Missing CLI or keypair" >&2; exit 2; }
[[ -z "$(git -C "$PRIV" rev-parse --show-toplevel 2>/dev/null || true)" ]] || { echo "PRIV must be outside git" >&2; exit 2; }
[[ "$(git -C "$BOT" rev-parse --show-toplevel)" == "$(cd "$BOT" && pwd -P)" ]] || { echo "BOT must be its own repository" >&2; exit 2; }
[[ -z "$(git -C "$BOT" status --porcelain)" ]] || { echo "Entry repository not clean" >&2; exit 2; }
[[ "$(git -C "$BOT" ls-tree --name-only -r HEAD | LC_ALL=C sort)" == $'LICENSE\nmain.ts' ]] || { echo "Snapshot must hold only LICENSE and main.ts" >&2; exit 2; }
COMMIT="$(git -C "$BOT" rev-parse HEAD)"
ROOT="$(git -C "$BOT" rev-list --max-parents=0 HEAD)"
[[ "$(git -C "$BOT" ls-tree --name-only -r "$ROOT")" == ".makefun/freshness.json" ]] || { echo "Root is not a beacon anchor" >&2; exit 2; }
mkdir -p "$PRIV/bundles" "$PRIV/receipts"; chmod 700 "$PRIV" "$PRIV/bundles" "$PRIV/receipts"
cd "$KIT"
if [[ "$MODE" == check ]]; then
  # The anchor line must appear in the session (fresh-share note), then bundle the sessions that built the entry.
  (cd "$BOT" && node "$KIT/cli/makefun.mjs" init --keypair "$KEYPAIR")
  B="$PRIV/bundles/$(date -u +%Y%m%dT%H%M%SZ)-${COMMIT:0:12}.tar.gz"
  R=(); [[ -n "${REDACT_FILE:-}" ]] && R=(--redact-file "$REDACT_FILE")
  [[ -f "$PRIV/redact-secrets.txt" ]] && R+=(--redact-secret-file "$PRIV/redact-secrets.txt")
  # MCP: the run record must name every MCP server the sessions used (e.g. MCP="TinyFish=https://agent.tinyfish.ai/mcp").
  for s in ${MCP:-}; do R+=(--mcp "$s"); done
  node cli/makefun.mjs bundle --repo "$BOT" --out "$B" "${R[@]}" ${CONTEXT:+--context "$CONTEXT"}
  node cli/makefun.mjs check --kit . --repo "$BOT" --transcripts "$B"
  # The kit's grade-local needs docker (absent in cloud containers); the process driver passes env paths the
  # entry ignores, so the real-process grade is the research runner (same /input, /output, cwd /, twice).
  node "$HERE/proc.mjs" "$BOT" "$HERE/.cache/practice.jsonl"
  echo "commit=$COMMIT"
  echo "bundle=$B"
  echo "bundle_sha256=$(sha256sum "$B" | cut -d' ' -f1)"
  echo "size_bytes(expected)=$(( $(wc -c < "$BOT/main.ts") + 7 ))"
  exit 0
fi
[[ "${GATES_CONFIRMED:-}" == yes && "${APPROVED_COMMIT:-}" == "$COMMIT" && -f "${APPROVED_BUNDLE:-}" ]] || { echo "Approve the exact commit and bundle from a read check run" >&2; exit 2; }
[[ "$(sha256sum "$APPROVED_BUNDLE" | cut -d' ' -f1)" == "${APPROVED_BUNDLE_SHA:-}" ]] || { echo "Bundle changed since approval" >&2; exit 2; }
[[ "$(date -u +%s)" -lt "$DEADLINE" ]] || { echo "Deadline reached; no submission" >&2; exit 2; }
LOCK="$PRIV/receipts/$SLUG-$COMMIT.lock"
mkdir "$LOCK" || { echo "A send was already attempted for this commit: query status first, never resend blindly" >&2; exit 2; }
node cli/makefun.mjs status --competition "$SLUG" > "$LOCK/quota-before.txt" 2>&1 || true
node cli/makefun.mjs submit --competition "$SLUG" --source "$BOT" --commit "$COMMIT" --title "$TITLE" \
  --bundle "$APPROVED_BUNDLE" --keypair "$KEYPAIR" > "$LOCK/receipt.private" 2> "$LOCK/stderr.private" \
  || { echo "Submit uncertain/failed: read $LOCK and run status before any retry" >&2; exit 3; }
ID="$(grep -oE 'submission [0-9a-f-]{36}' "$LOCK/receipt.private" | head -n 1 | cut -d' ' -f2)"
echo "submission_id=$ID"
echo "next: node $KIT/cli/makefun.mjs status --submission $ID   (verdict; the receipt holds a private claim code: never commit it)"
