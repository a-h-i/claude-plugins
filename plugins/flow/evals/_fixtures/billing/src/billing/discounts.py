"""Coupons and the discount they give."""

from __future__ import annotations

from decimal import ROUND_HALF_EVEN, Decimal

PERCENT_OFF: dict[str, int] = {
    "WELCOME10": 10,
    "PARTNER25": 25,
}


def discount_cents(coupon_code: str | None, plan_charge_cents: int) -> int:
    """The discount a coupon gives on a plan charge, in cents; no coupon or an unknown one gives none."""
    percent = PERCENT_OFF.get(coupon_code or "")
    if percent is None or plan_charge_cents <= 0:
        return 0
    amount = Decimal(plan_charge_cents) * percent / 100
    return int(amount.quantize(Decimal(1), rounding=ROUND_HALF_EVEN))
