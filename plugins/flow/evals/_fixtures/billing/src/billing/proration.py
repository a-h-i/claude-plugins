"""Proration of a plan change made part-way through a billing period."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import ROUND_HALF_EVEN, Decimal

from billing import pricing
from billing.errors import BadRequest
from billing.models import Subscription


@dataclass(frozen=True)
class Proration:
    """What a plan change adds to the next invoice, in cents: a credit (negative) and a charge."""

    changed_on: date
    remaining_days: int
    period_days: int
    credit_cents: int
    charge_cents: int

    @property
    def net_cents(self) -> int:
        return self.credit_cents + self.charge_cents


def days_between(start: date, end: date) -> int:
    """The number of billing days from ``start`` to ``end``, counting both."""
    return (end - start).days + 1


def prorate(amt: int, days: int, period_days: int) -> int:
    """The part of a monthly amount that ``days`` of a ``period_days``-day period cost, in cents."""
    share = Decimal(amt) * days / period_days
    return int(share.quantize(Decimal(1), rounding=ROUND_HALF_EVEN))


def prorate_change(subscription: Subscription, new_plan_code: str, changed_on: date) -> Proration:
    """Prorate moving the subscription to another plan on ``changed_on``, which is billed on the new plan."""
    if not subscription.period_start <= changed_on < subscription.period_end:
        raise BadRequest("a plan change must fall in the current period")
    old = pricing.get_plan(subscription.plan_code)
    new = pricing.get_plan(new_plan_code)
    period_days = days_between(subscription.period_start, subscription.period_end)
    remaining = days_between(changed_on, subscription.period_end)
    return Proration(
        changed_on=changed_on,
        remaining_days=remaining,
        period_days=period_days,
        credit_cents=-prorate(old.monthly_cents, remaining, period_days),
        charge_cents=prorate(new.monthly_cents, remaining, period_days),
    )
