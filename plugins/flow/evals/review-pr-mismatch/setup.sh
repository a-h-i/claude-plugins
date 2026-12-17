#!/usr/bin/env bash
set -euo pipefail
mkdir -p src design/plans/SHOP-50
cat > design/plans/SHOP-50/design.md <<'MD'
# SHOP-50 Late fees

## Agreed behaviour
- An invoice settled more than 3 days after its due date is charged a late fee of 500 cents. The 3 days are a grace period.
- A waived invoice is never charged a late fee, however late it is settled.
MD
cat > src/late_fee.py <<'PY'
from datetime import date

LATE_FEE_CENTS = 500


def late_fee(due: date, settled: date, waived: bool) -> int:
    """The late fee for an invoice settled on `settled`."""
    if waived:
        return 0
    if (settled - due).days >= 1:
        return LATE_FEE_CENTS
    return 0
PY
