from datetime import date

from billing.errors import BadRequest
from billing.models import Subscription
from billing.proration import prorate, prorate_change


def march(plan_code: str = "basic") -> Subscription:
    return Subscription(1, 1, plan_code, date(2026, 3, 1), date(2026, 4, 1))


def test_prorate_share_of_a_month():
    assert prorate(4900, 15, 30) == 2450
    assert prorate(1900, 0, 30) == 0
    assert prorate(0, 10, 30) == 0


def test_prorate_ties_round_to_even():
    assert prorate(25, 1, 2) == 12
    assert prorate(75, 1, 2) == 38
    assert prorate(-25, 1, 2) == -12


def test_change_on_first_day_swaps_the_whole_period():
    proration = prorate_change(march("basic"), "team", date(2026, 3, 1))
    assert proration.credit_cents == -1900
    assert proration.charge_cents == 4900
    assert proration.net_cents == 3000


def test_downgrade_nets_a_credit():
    proration = prorate_change(march("business"), "basic", date(2026, 3, 1))
    assert proration.net_cents == -11000


def test_change_outside_the_period_is_rejected():
    for day in (date(2026, 2, 28), date(2026, 4, 1)):
        try:
            prorate_change(march(), "team", day)
        except BadRequest:
            continue
        raise AssertionError(f"expected BadRequest for {day}")
