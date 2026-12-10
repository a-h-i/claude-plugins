#!/usr/bin/env bash
set -euo pipefail
mkdir -p src
cat > src/late_fee.py <<'PY'
from datetime import date

FEE_CENTS = 500


def late_fee(due: date, paid_on: date | None, today: date) -> int:
    """Fee owed for an invoice."""
    settled = paid_on or today
    if (settled - due).days >= 1:
        return FEE_CENTS
    return 0


def waive(invoice: dict) -> dict:
    return {**invoice, "fee_cents": 0, "waived": True}
PY
