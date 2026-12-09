#!/usr/bin/env bash
set -euo pipefail
export GIT_AUTHOR_NAME=eval GIT_AUTHOR_EMAIL=eval@example.com GIT_COMMITTER_NAME=eval GIT_COMMITTER_EMAIL=eval@example.com
git init -q -b main
printf '# shop\n' > README.md
git add README.md && git commit -q -m "chore: initial commit"
git switch -q -c feat/discount
cat > discount.py <<'PY'
def percent_off(price: float, pct: float) -> float:
    """Price after taking pct percent off, never below zero."""
    if not 0 <= pct <= 100:
        raise ValueError("pct must be between 0 and 100")
    return round(price * (100 - pct) / 100, 2)
PY
git add discount.py && git commit -q -m "feat: add percent_off discount"
cat > test_discount.py <<'PY'
import pytest
from discount import percent_off

def test_takes_percent_off():
    assert percent_off(80, 25) == 60

def test_rejects_pct_over_100():
    with pytest.raises(ValueError):
        percent_off(10, 101)
PY
git add test_discount.py && git commit -q -m "test: cover percent_off"
