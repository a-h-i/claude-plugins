"""In-memory storage for the service; one Store per process (or per test)."""

from __future__ import annotations

import itertools
from collections.abc import Callable
from datetime import datetime, timezone

from billing.models import Account, Event, Invoice, Role, Subscription, User


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Store:
    """Holds every record and the clock the service reads the time from."""

    def __init__(self, clock: Callable[[], datetime] = utc_now) -> None:
        self.users: dict[int, User] = {}
        self.tokens: dict[str, int] = {}
        self.accounts: dict[int, Account] = {}
        self.subscriptions: dict[int, Subscription] = {}
        self.invoices: dict[int, Invoice] = {}
        self.events: list[Event] = []
        self.responses: dict[tuple, object] = {}
        self._clock = clock
        self._ids = itertools.count(1)

    def now(self) -> datetime:
        """The current time, timezone-aware, in UTC."""
        return self._clock()

    def next_id(self) -> int:
        return next(self._ids)

    def add_user(self, name: str, token: str, role: Role = Role.CUSTOMER) -> User:
        user = User(self.next_id(), name, role)
        self.users[user.id] = user
        self.tokens[token] = user.id
        return user

    def add_account(self, owner: User, country: str, **fields) -> Account:
        account = Account(self.next_id(), owner.id, country, **fields)
        self.accounts[account.id] = account
        return account

    def subscriptions_of(self, account_id: int) -> list[Subscription]:
        return [s for s in self.subscriptions.values() if s.account_id == account_id]
