"""Shared setup for the tests: a store with a settable clock and two customers."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone

from billing import api
from billing.models import Account, Role, User
from billing.routing import Request, Response
from billing.store import Store


class Clock:
    def __init__(self, at: datetime) -> None:
        self.at = at

    def __call__(self) -> datetime:
        return self.at

    def set(self, *args: int) -> None:
        self.at = datetime(*args, tzinfo=timezone.utc)


@dataclass
class World:
    store: Store
    clock: Clock
    alice: User
    bob: User
    admin: User
    alice_account: Account
    bob_account: Account


def world() -> World:
    clock = Clock(datetime(2026, 3, 1, 9, 0, tzinfo=timezone.utc))
    store = Store(clock)
    alice = store.add_user("alice", "tok-alice")
    bob = store.add_user("bob", "tok-bob")
    admin = store.add_user("support", "tok-admin", Role.ADMIN)
    return World(
        store,
        clock,
        alice,
        bob,
        admin,
        store.add_account(alice, "DE"),
        store.add_account(bob, "US"),
    )


_keys = iter(range(1, 1_000_000))


def call(w: World, method: str, path: str, token: str, body: dict | None = None, key: str | None = None) -> Response:
    if method == "POST" and key is None:
        key = f"k{next(_keys)}"
    return api.handle(w.store, Request(method, path, token, body or {}, key))


def subscribe(w: World, token: str, account: Account, plan_code: str = "basic") -> dict:
    response = call(w, "POST", f"/accounts/{account.id}/subscriptions", token, {"plan_code": plan_code})
    assert response.status == 200, response.body
    return response.body
