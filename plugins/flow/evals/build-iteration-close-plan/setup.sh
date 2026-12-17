#!/usr/bin/env bash
set -euo pipefail
mkdir -p src docs design/plans/invoice-csv/iterations
cat > src/export.py <<"PY"
import csv


def invoices_csv(invoices, out, start=None, end=None):
    w = csv.writer(out)
    w.writerow(["id", "date", "total"])
    for inv in invoices:
        if (start and inv["date"] < start) or (end and inv["date"] > end):
            continue
        w.writerow([inv["id"], inv["date"].isoformat(), inv["total"]])
PY
printf 'design/**/work/\n' > .gitignore
printf '# Billing\n\nThe Billing page lists your invoices. **Export CSV** downloads all of them.\n' > docs/billing.md
printf '# Design\n\n- [billing.md](billing.md): how the Billing page gets and shows invoices\n' > design/README.md
printf '# Billing\n\nThe page shows the invoices of the signed-in customer. The export streams one row per invoice, every invoice of that customer.\n' > design/billing.md
cat > design/plans/invoice-csv/README.md <<"MD"
# Invoice CSV export

Goal: customers export their invoices as CSV.

| Iteration | PR | State |
|---|---|---|
| 1 Download all invoices | #21 | built |
| 2 Filter by date range ([plan](iterations/2-date-range.md)) | #24 | in review |
MD
printf '# Outline\n\nWhy: customers mail support for their invoices.\nWhat changes: they get them themselves.\n' > design/plans/invoice-csv/outline.md
cat > design/plans/invoice-csv/design.md <<"MD"
Status: approved 2026-11-20

# Invoice CSV export

## Iterations

2. **Filter by date range.** Outcome: an accountant gets one month without editing the file. Holds: a from/to date on Billing, a filtered export. Done when: a range exports only its invoices, both end dates included.
MD
cat > design/plans/invoice-csv/decisions.md <<"MD"
# Decisions

## Dates

### Both end dates are included

- **Decided (the user, 2026-11-20):** a range includes its first and last day.
- **Why:** accountants ask for "1 to 30 November" and mean both days.
- **Rejected:** an exclusive end date, which lost the last day's invoices in the trial.
MD
printf '# Questions\n\n- Should the range follow the time zone of the customer or of the company? Dana from finance answers.\n' > design/plans/invoice-csv/questions.md
printf 'Status: approved 2026-11-24\n\n# Iteration 2: filter by date range\n\n1. `start` and `end` on `invoices_csv`, inclusive.\n2. Date fields on Billing.\n' > design/plans/invoice-csv/iterations/2-date-range.md
