#!/usr/bin/env bash
set -euo pipefail
mkdir -p src tests
cat > src/discount.py <<'PY'
def apply_discount(total_cents: int, percent: int) -> int:
    """Return the total after a percentage discount."""
    return total_cents - total_cents * percent // 10
PY
cat > src/orders.py <<'PY'
from src.discount import apply_discount


def order_total(lines: list[tuple[int, int]], percent: int) -> int:
    subtotal = sum(price * qty for price, qty in lines)
    return apply_discount(subtotal, percent)
PY
cat > tests/test_discount.py <<'PY'
from src.discount import apply_discount


def test_no_discount():
    assert apply_discount(1000, 0) == 1000
PY
