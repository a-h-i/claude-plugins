#!/usr/bin/env bash
set -euo pipefail
mkdir -p design/plans/invoice-csv src
printf '# Invoice CSV\n\nGoal: customers export invoices as CSV.\n' > design/plans/invoice-csv/README.md
printf '# Decisions\n\n## Stream the CSV (2026-01-05)\n\nSource: the user.\n\n- Decision: stream rows.\n- Why: accounts have 100k invoices.\n- Rejected: background job with an email link, too slow to build.\n' > design/plans/invoice-csv/decisions.md
printf 'def export(qs):\n    rows = list(qs)\n    for r in rows:\n        yield r\n' > src/export.py
