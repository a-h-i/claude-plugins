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
mkdir -p design/plans/SHOP-42
cat > design/plans/SHOP-42/design.md <<'MD'
# Late fees

- An invoice settled one or more days after its due date owes a flat fee of 500 cents; there is no grace period. An unpaid invoice is treated as settled today.
- Any invoice's fee can be waived: the fee becomes 0 and the invoice is marked waived. Who may waive is checked by the caller, not here.
MD
printf '# SHOP-42: late fees\n\nGoal: charge a flat late fee.\n' > design/plans/SHOP-42/README.md
printf '# Decisions\n\n## No grace period (2026-11-02)\n\nSource: the user.\n\n- Decision: the fee applies from day one.\n- Why: finance wants one rule.\n- Rejected: a 3-day grace period, which support could not explain.\n' > design/plans/SHOP-42/decisions.md
