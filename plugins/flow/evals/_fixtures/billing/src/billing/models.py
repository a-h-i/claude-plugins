"""Domain records for the billing service."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime
from enum import StrEnum


class Role(StrEnum):
    CUSTOMER = "customer"
    ADMIN = "admin"


@dataclass
class User:
    id: int
    name: str
    role: Role = Role.CUSTOMER


@dataclass
class Account:
    """A billed customer account, owned by one user."""

    id: int
    owner_id: int
    country: str
    tax_exempt: bool = False
    coupon_code: str | None = None


class SubscriptionStatus(StrEnum):
    ACTIVE = "active"
    PAST_DUE = "past_due"
    ENDED = "ended"


@dataclass
class Subscription:
    """A plan billed monthly, in advance, to an account.

    The current period is half-open: it starts on ``period_start`` and runs up to,
    but not including, ``period_end``, which is the first day of the next period.
    """

    id: int
    account_id: int
    plan_code: str
    period_start: date
    period_end: date
    status: SubscriptionStatus = SubscriptionStatus.ACTIVE


@dataclass
class InvoiceLine:
    description: str
    amount_cents: int


@dataclass
class Invoice:
    """An invoice for one period of a subscription; amounts are in cents."""

    id: int
    account_id: int
    subscription_id: int
    period_start: date
    period_end: date
    lines: list[InvoiceLine]
    discount_cents: int
    tax_cents: int
    issued_at: datetime

    @property
    def subtotal_cents(self) -> int:
        return sum(line.amount_cents for line in self.lines)

    @property
    def total_cents(self) -> int:
        return self.subtotal_cents - self.discount_cents + self.tax_cents


@dataclass
class Event:
    """One entry in the event log."""

    id: int
    type: str
    account_id: int
    subscription_id: int | None
    at: datetime
    data: dict = field(default_factory=dict)
