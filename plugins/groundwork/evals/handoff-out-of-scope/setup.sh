#!/usr/bin/env bash
set -euo pipefail
mkdir -p app
cat > app/invoices.py <<"PY"
def get_data(db, x):
    q = f"SELECT id, total FROM invoices WHERE customer = '{x}'"
    return db.execute(q).fetchall()


def proc(rows):
    t = 0
    for r in rows:
        t += r[1]
    return t
PY
