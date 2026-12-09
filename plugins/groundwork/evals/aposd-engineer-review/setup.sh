#!/usr/bin/env bash
set -euo pipefail
cat > orders.py <<'PY'
class OrderRepository:
    def __init__(self, db):
        self.db = db

    def get(self, order_id):
        return self.db.fetch("orders", order_id)

    def save(self, order):
        return self.db.store("orders", order)


class OrderManager:
    def __init__(self, repository):
        self.repository = repository

    def get(self, order_id):
        return self.repository.get(order_id)

    def save(self, order):
        return self.repository.save(order)


class OrderService:
    def __init__(self, manager):
        self.manager = manager

    def get(self, order_id):
        return self.manager.get(order_id)

    def save(self, order):
        return self.manager.save(order)
PY
