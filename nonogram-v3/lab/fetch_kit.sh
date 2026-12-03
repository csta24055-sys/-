#!/bin/bash
# Fetch the official kit (not committed: ~17 MB, third-party). Usage: lab/fetch_kit.sh <dir>; then export KIT=<dir>/nonogram-solver-01-run-20261202-kit
set -e; mkdir -p "$1"; cd "$1"
curl -sS -o kit.tgz https://make.fun/c/nonogram-solver-01-run-20261202/kit
echo "expected sha256 (2026-12-03): $(cat "$(dirname "$0")/kit.sha256" 2>/dev/null)"; sha256sum kit.tgz
tar xzf kit.tgz
