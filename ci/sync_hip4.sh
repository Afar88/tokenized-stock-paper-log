#!/usr/bin/env bash
# Copy the HIP-4 paper market-maker's data (branch hip4-data of tokenized-stock-scanner) into hip4/:
#   hip4/reports/  day files merged row by row (never loses a saved row), latest.md copied
#   hip4/db/hip4_paper.sqlite  latest ledger snapshot;  hip4/events.jsonl  latest event log
# Does nothing when the fetch failed (empty source dir).
set -euo pipefail
src="${1:?usage: ci/sync_hip4.sh <hip4-data checkout>}"
if [ ! -d "$src/reports" ]; then echo "no hip4 source at $src; skipping"; exit 0; fi
mkdir -p hip4/reports hip4/db
python3 ci/merge_reports.py "$src/reports" hip4/reports
[ -f "$src/hip4_paper.sqlite" ] && cp "$src/hip4_paper.sqlite" hip4/db/hip4_paper.sqlite
[ -f "$src/events.jsonl" ] && cp "$src/events.jsonl" hip4/events.jsonl
echo "hip4 synced"
