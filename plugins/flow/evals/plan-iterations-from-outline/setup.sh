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
cat > design/plans/invoice-csv/outline.md <<"MD"
# Invoice CSV export

Why: customers mail support for their invoice history, about 40 times a month, mostly at month end for their accountant.
What changes: they get it themselves; we'd know by that ticket count dropping in the month after release.
Demo moment: on Billing, a customer clicks "Export CSV" and has every invoice. Waiting for a mail would make us wince.
First version: one button, every invoice, one fixed set of columns.
Later, once tickets drop: pick a date range; a scheduled monthly mail to the accountant.
Not doing: PDF copies. It would be a failure if a customer ever got another customer's invoices.
Costly choices: the column names and the ISO date format, because accountants build spreadsheets on them.
Assuming: the Billing page is server-rendered; the largest account has about 100k invoices.
MD
printf "# invoice-csv\n\nGoal: customers export their invoices as CSV. Next: plan it.\n" > design/plans/invoice-csv/README.md
printf "# Decisions\n" > design/plans/invoice-csv/decisions.md
