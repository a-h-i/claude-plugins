"""Sales tax, by the account's country."""

from __future__ import annotations

from decimal import ROUND_HALF_EVEN, Decimal

from billing.models import Account

RATES: dict[str, Decimal] = {
    "DE": Decimal("0.19"),
    "FR": Decimal("0.20"),
    "GB": Decimal("0.20"),
    "NL": Decimal("0.21"),
}


def rate_for(account: Account) -> Decimal:
    """The account's tax rate; exempt accounts and countries without a rate pay none."""
    if account.tax_exempt:
        return Decimal(0)
    return RATES.get(account.country, Decimal(0))


def tax_cents(account: Account, taxable_cents: int) -> int:
    """Tax on a taxable amount, in cents; nothing below zero is taxed."""
    if taxable_cents <= 0:
        return 0
    amount = Decimal(taxable_cents) * rate_for(account)
    return int(amount.quantize(Decimal(1), rounding=ROUND_HALF_EVEN))
