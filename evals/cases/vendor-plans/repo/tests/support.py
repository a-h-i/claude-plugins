"""A small world for the tests: two clients, two vendors, one staff user, and a clock that can be set."""

from __future__ import annotations

from datetime import date, datetime, timezone

from lotbridge.api import handle
from lotbridge.models import Role
from lotbridge.routing import Request, Response
from lotbridge.store import Store


class Clock:
    def __init__(self, *when: int) -> None:
        self.set(*when)

    def set(self, *when: int) -> None:
        self.now = datetime(*when, tzinfo=timezone.utc)

    def __call__(self) -> datetime:
        return self.now


class World:
    def __init__(self) -> None:
        self.clock = Clock(2026, 3, 1, 9)
        self.store = Store(self.clock)
        self.city = self.store.add_tenant("Northport City")
        self.rail = self.store.add_tenant("Vale Rail")
        self.store.add_client_user("Ines", "tok-city", self.city)
        self.store.add_client_user("Theo", "tok-rail", self.rail)
        self.paving = self.store.add_vendor("Corin Paving", "roads and paving", date(2024, 5, 2))
        self.signs = self.store.add_vendor("Aldo Signs", "road signs", date(2025, 9, 10))
        self.store.add_vendor_user("Mara", "tok-paving", self.paving)
        self.store.add_vendor_user("Jun", "tok-signs", self.signs)
        self.store.add_user("Sam", "tok-staff", Role.STAFF)

    def call(self, method: str, path: str, token: str, body: dict | None = None, query: dict | None = None) -> Response:
        return handle(self.store, Request(method, path, token, body or {}, query or {}))

    def tender(self, title: str, token: str = "tok-city") -> int:
        return self.call("POST", "/tenders", token, {"title": title}).body["id"]

    def bid(self, tender_id: int, amount_cents: int, token: str = "tok-paving") -> int:
        return self.call("POST", f"/tenders/{tender_id}/bids", token, {"amount_cents": amount_cents}).body["id"]
