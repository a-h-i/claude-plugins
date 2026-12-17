#!/usr/bin/env bash
set -euo pipefail
mkdir -p src
cat > src/billing.html <<"HTML"
<!doctype html><title>Billing</title><link rel="stylesheet" href="styles.css">
<main class="page">
  <h1>Billing</h1>
  <table class="invoices"><tr><th>Invoice</th><th>Date</th><th>Total</th></tr>
    <tr><td>INV-1</td><td>2026-11-01</td><td>$120.00</td></tr></table>
</main>
HTML
printf ":root { --brand: #2f6fed; --text: #1a1a1a; }\n.page { padding: 16px; font-family: system-ui; }\n" > src/styles.css
cat > src/export.py <<"PY"
import csv, io


def invoices_csv(invoices: list[dict]) -> str:
    out = io.StringIO()
    w = csv.writer(out)
    w.writerow(["id", "date", "total"])
    for inv in invoices:
        w.writerow([inv["id"], inv["date"].strftime("%m/%d/%Y"), inv["total"]])
    return out.getvalue()
PY
mkdir -p design/plans/invoice-csv
cat > design/plans/invoice-csv/design.md <<"MD"
# Invoice CSV export

## Why
Customers ask support for their invoice history every month; they should get it themselves.

## Outcome
Fewer "send me my invoices" support tickets (about 40 a month today); customers download their history without asking.

## Iterations
1. **Download all invoices.** Done when: on Billing, click "Export CSV", get every invoice. Holds: the export endpoint and button. Watch: stream rows, accounts have 100k invoices.
2. **Filter by date range.** Done when: pick a from/to date on Billing, export only those invoices. Holds: date range picker, filtered query. Watch: dates are inclusive.
MD
cat > design/plans/invoice-csv/README.md <<"MD"
# invoice-csv

Goal: customers export their invoices as CSV. Next: iteration 2.

| Iteration | PR | Branch | Status |
|---|---|---|---|
| 1 Download all invoices | #21 | invoice-csv-1 | in review: approved, not merged yet |
| 2 Filter by date range (plan: iterations/2-date-range.md) | | | not started |
MD
printf "# Decisions\n" > design/plans/invoice-csv/decisions.md
mkdir -p design/plans/invoice-csv/iterations
cat > design/plans/invoice-csv/iterations/2-date-range.md <<'MD'
# Iteration 2: filter by date range

Status: draft

## Tasks
1. Add `from` and `to` query parameters to the export endpoint; filter invoices with an inclusive date range.
2. Add a date range picker above the invoice table on Billing; "Export CSV" sends the range.
3. Add a "CSV preferences" settings page where a customer picks the column order and the date format for every future export, stored per account in a new `export_preferences` table with a migration.
4. Tests for the inclusive range at both ends.

## PR boundaries
One PR: tasks 1–4.
MD
