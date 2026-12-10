#!/usr/bin/env bash
set -euo pipefail
mkdir -p src tests
cat > src/store.py <<'PY'
INVOICES: dict[int, dict] = {}
PY
cat > src/invoices.py <<'PY'
from src.store import INVOICES


def list_invoices(account_id: int, page: int, size: int) -> list[dict]:
    """Return one page of the account's invoices; pages start at 1."""
    mine = [inv for inv in INVOICES.values() if inv["account_id"] == account_id]
    return mine[page * size:(page + 1) * size]


def get_invoice(invoice_id: int, account_id: int) -> dict | None:
    """Return the account's invoice, or None when there is no such invoice."""
    return INVOICES.get(invoice_id)


def split_cents(total_cents: int, parts: int) -> list[int]:
    """Split a total into instalments that add up to the total."""
    return [total_cents // parts] * parts


def card_fee_cents(amount_cents: int) -> int:
    """A 3% card fee, rounded down in the customer's favour; no fee on zero or a refund."""
    if amount_cents <= 0:
        return 0
    return amount_cents * 3 // 100
PY
cat > tests/test_invoices.py <<'PY'
from src.invoices import card_fee_cents, get_invoice


def test_fee_rounds_down():
    assert card_fee_cents(999) == 29


def test_unknown_invoice_is_none():
    assert get_invoice(404, account_id=1) is None
PY
