"""In-memory storage for the service; one Store per process (or per test)."""

from __future__ import annotations

import itertools
from collections.abc import Callable
from datetime import date, datetime, timezone

from lotbridge.models import Bid, Role, Tenant, Tender, User, Vendor


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Store:
    """Holds every record and the clock the service reads the time from."""

    def __init__(self, clock: Callable[[], datetime] = utc_now) -> None:
        self._clock = clock
        self._ids = itertools.count(1)
        self.users: dict[int, User] = {}
        self.tokens: dict[str, int] = {}
        self.tenants: dict[int, Tenant] = {}
        self.vendors: dict[int, Vendor] = {}
        self.tenders: dict[int, Tender] = {}
        self.bids: dict[int, Bid] = {}
        self.keywords: dict[tuple[int, int], list[str]] = {}
        self.merges: dict[int, object] = {}
        self.vendor_tenant = self.add_tenant("vendors")

    def now(self) -> datetime:
        """The current time, timezone-aware, in UTC."""
        return self._clock()

    def next_id(self) -> int:
        return next(self._ids)

    def add_tenant(self, name: str) -> Tenant:
        tenant = Tenant(self.next_id(), name)
        self.tenants[tenant.id] = tenant
        return tenant

    def add_vendor(self, name: str, description: str = "", joined_on: date | None = None) -> Vendor:
        vendor = Vendor(self.next_id(), name, description, joined_on or self.now().date())
        self.vendors[vendor.id] = vendor
        return vendor

    def add_user(self, name: str, token: str, role: Role, **fields) -> User:
        user = User(self.next_id(), name, role, **fields)
        self.users[user.id] = user
        self.tokens[token] = user.id
        return user

    def add_client_user(self, name: str, token: str, tenant: Tenant) -> User:
        return self.add_user(name, token, Role.CLIENT, tenant_id=tenant.id)

    def add_vendor_user(self, name: str, token: str, vendor: Vendor) -> User:
        return self.add_user(name, token, Role.VENDOR, tenant_id=self.vendor_tenant.id, vendor_id=vendor.id)

    def bids_of(self, vendor_id: int) -> list[Bid]:
        """The vendor's bids, newest first."""
        mine = [bid for bid in self.bids.values() if bid.vendor_id == vendor_id]
        return sorted(mine, key=lambda bid: bid.submitted_at, reverse=True)
