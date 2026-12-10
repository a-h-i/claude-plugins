from datetime import date

from billing import invoices
from billing.models import SubscriptionStatus
from support import call, subscribe, world


def test_next_period_end():
    assert invoices.next_period_end(date(2026, 3, 1)) == date(2026, 4, 1)
    assert invoices.next_period_end(date(2026, 12, 15)) == date(2027, 1, 15)
    assert invoices.next_period_end(date(2026, 1, 31)) == date(2026, 2, 28)


def test_first_invoice_has_coupon_and_tax():
    w = world()
    w.alice_account.coupon_code = "WELCOME10"
    created = subscribe(w, "tok-alice", w.alice_account, "team")
    invoice = w.store.invoices[created["invoice_id"]]
    assert invoice.subtotal_cents == 4900
    assert invoice.discount_cents == 490
    assert invoice.tax_cents == 838
    assert invoice.total_cents == 5248


def test_renewal_invoices_next_period():
    w = world()
    created = subscribe(w, "tok-bob", w.bob_account)
    assert invoices.run_renewals(w.store, date(2026, 3, 31)) == []
    issued = invoices.run_renewals(w.store, date(2026, 4, 1))
    assert len(issued) == 1
    assert issued[0].period_start == date(2026, 4, 1)
    assert issued[0].period_end == date(2026, 5, 1)
    assert w.store.subscriptions[created["id"]].period_start == date(2026, 4, 1)


def test_closed_account_is_not_renewed():
    w = world()
    created = subscribe(w, "tok-bob", w.bob_account)
    closed = call(w, "POST", f"/accounts/{w.bob_account.id}/close", "tok-admin")
    assert closed.status == 200
    assert invoices.run_renewals(w.store, date(2026, 4, 1)) == []
    assert w.store.subscriptions[created["id"]].status is SubscriptionStatus.ENDED
