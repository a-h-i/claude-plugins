#!/usr/bin/env bash
set -euo pipefail
cp -r "$(dirname "$0")/../_fixtures/shop/." .
mkdir -p design/plans/refunds
cat > design/README.md <<'P'
# Design

- [plans/refunds](plans/refunds/README.md): refunds, not built yet
P
cat > design/plans/refunds/README.md <<'P'
# Refunds

Goal: a customer can ask for a refund from the order page.

| Iteration | State |
|---|---|
| 1. Ask for a refund | planned |
P
cat > BACKLOG.md <<'P'
# Backlog

Work we know about and haven't scheduled. Newest first.

## Order list is slow for large accounts

`Store.orders_for` reads every order before it filters. Accounts with thousands of orders wait seconds.

## No way to change an order's address

Support changes it by hand in the database, about twice a week.
P
