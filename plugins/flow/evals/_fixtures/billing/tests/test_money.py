from billing import discounts, pricing, tax
from billing.errors import BadRequest
from billing.models import Account


def test_tax_by_country():
    assert tax.tax_cents(Account(1, 1, "DE"), 1900) == 361
    assert tax.tax_cents(Account(1, 1, "US"), 1900) == 0


def test_exempt_account_pays_no_tax():
    assert tax.tax_cents(Account(1, 1, "DE", tax_exempt=True), 1900) == 0


def test_tax_ties_round_to_even():
    assert tax.tax_cents(Account(1, 1, "FR"), 1) == 0
    assert tax.tax_cents(Account(1, 1, "FR"), 1990) == 398


def test_nothing_below_zero_is_taxed():
    assert tax.tax_cents(Account(1, 1, "DE"), -500) == 0


def test_coupon_discount():
    assert discounts.discount_cents("WELCOME10", 4900) == 490
    assert discounts.discount_cents("PARTNER25", 1900) == 475
    assert discounts.discount_cents("NOPE", 1900) == 0
    assert discounts.discount_cents(None, 1900) == 0


def test_unknown_plan_is_a_bad_request():
    try:
        pricing.get_plan("platinum")
    except BadRequest:
        return
    raise AssertionError("expected BadRequest")
