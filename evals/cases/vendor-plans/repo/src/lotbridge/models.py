"""The platform's records."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from enum import StrEnum


class Role(StrEnum):
    CLIENT = "client"
    VENDOR = "vendor"
    STAFF = "staff"


class BidStatus(StrEnum):
    OPEN = "open"
    WON = "won"
    LOST = "lost"


@dataclass
class Tenant:
    id: int
    name: str


@dataclass
class User:
    id: int
    name: str
    role: Role
    tenant_id: int | None = None
    vendor_id: int | None = None


@dataclass
class Vendor:
    id: int
    name: str
    description: str
    joined_on: date


@dataclass
class Tender:
    id: int
    tenant_id: int
    title: str
    published_at: datetime
    awarded_at: datetime | None = None


@dataclass
class Bid:
    """One vendor's offer on a tender; ``amount_cents`` is the whole contract's price."""

    id: int
    tender_id: int
    vendor_id: int
    amount_cents: int
    submitted_at: datetime
    status: BidStatus = BidStatus.OPEN
