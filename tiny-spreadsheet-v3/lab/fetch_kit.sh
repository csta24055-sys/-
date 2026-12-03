#!/bin/sh
# Download the official kit into lab/.kit (git-ignored; never committed). Run from anywhere.
# The kit holds SPEC.md, the reference evaluator, the generator, the scorer and the practice set.
set -eu
HERE="$(cd "$(dirname "$0")" && pwd)"
SLUG="tiny-spreadsheet-01-run-20261201"
TMP="$HERE/.kit-download"
rm -rf "$TMP" && mkdir -p "$TMP"
curl -sSL "https://make.fun/c/$SLUG/kit" | tar xz -C "$TMP"
rm -rf "$HERE/.kit"
mv "$TMP/$SLUG-kit" "$HERE/.kit"
rm -rf "$TMP"
echo "kit unpacked to $HERE/.kit"
grep -o '"bundle_sha256": *"[0-9a-f]*"' "$HERE/.kit/kit.json"
