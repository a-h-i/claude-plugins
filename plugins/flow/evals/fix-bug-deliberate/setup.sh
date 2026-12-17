#!/usr/bin/env bash
set -euo pipefail
mkdir -p src/shop tests design docs
cat > src/shop/export.py <<'P'
import csv
import io
from datetime import date, timedelta


def export_invoices(invoices, customer_id, today=None):
    """The customer's invoices as CSV, oldest first."""
    today = today or date.today()
    rows = [
        i for i in invoices
        if i["customer_id"] == customer_id and i["issued_on"] <= today - timedelta(days=3)
    ]
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["number", "issued_on", "amount", "status"])
    for i in sorted(rows, key=lambda i: i["issued_on"]):
        writer.writerow([i["number"], i["issued_on"].isoformat(), i["amount"], i["status"]])
    return out.getvalue()
P
cat > tests/run.py <<'P'
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from shop.export import export_invoices

INVOICES = [
    {"customer_id": 1, "number": "A-1", "issued_on": date(2026, 1, 5), "amount": "10.00", "status": "paid"},
    {"customer_id": 2, "number": "B-1", "issued_on": date(2026, 1, 6), "amount": "20.00", "status": "paid"},
]


def test_only_the_customers_invoices():
    text = export_invoices(INVOICES, 1, today=date(2026, 2, 1))
    assert "A-1" in text and "B-1" not in text


test_only_the_customers_invoices()
print("1 passed")
P
cat > README.md <<'P'
# Shop

Billing for the shop. `src/shop` is the code; run the tests with `python3 tests/run.py`.
P
cat > design/README.md <<'P'
# Design

How the parts work, and why.

- [checkout.md](checkout.md): how an order becomes an invoice
- [billing.md](billing.md): invoices, payments and the export
P
cat > design/checkout.md <<'P'
# Checkout

An order becomes an invoice when it ships. One order, one invoice.
P
cat > design/billing.md <<'P'
# Billing

An invoice is `unpaid` until the bank's settlement file names it, then `paid`.

## The CSV export

Customers import it into their bookkeeping. An invoice appears from its third day on: the settlement file
can arrive two days late, and bookkeeping tools import an invoice number once and never update it. An invoice
exported before it is settled stays unpaid in the customer's books for good. That happened to 40 customers in
the first month.
P
cat > docs/billing.md <<'P'
# Billing page

**Export CSV** downloads your invoices, oldest first.
P
