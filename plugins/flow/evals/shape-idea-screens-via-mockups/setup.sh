#!/usr/bin/env bash
set -euo pipefail
mkdir -p src
mkdir -p design/plans/invoice-csv && printf "# invoice-csv\n\nGoal: customers export invoices as CSV. Phase: screens.\n" > design/plans/invoice-csv/README.md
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
