from datetime import date

from billing import events, invoices
from billing.events import EventType
from support import call, subscribe, world


def change(w, token, account, subscription_id, plan_code, key=None):
    body = {"account_id": account.id, "subscription_id": subscription_id, "plan_code": plan_code}
    return call(w, "POST", "/plan-changes", token, body, key=key)


def test_change_plan_records_proration():
    w = world()
    created = subscribe(w, "tok-alice", w.alice_account, "basic")
    response = change(w, "tok-alice", w.alice_account, created["id"], "team")
    assert response.status == 200, response.body
    assert response.body["plan"] == "team"
    assert response.body["proration"] == {"credit_cents": -1900, "charge_cents": 4900, "net_cents": 3000}
    assert len(events.for_subscription(w.store, created["id"], EventType.PLAN_CHANGED)) == 1


def test_change_to_same_plan_is_a_conflict():
    w = world()
    created = subscribe(w, "tok-alice", w.alice_account, "team")
    assert change(w, "tok-alice", w.alice_account, created["id"], "team").status == 409


def test_change_needs_access_to_the_account():
    w = world()
    created = subscribe(w, "tok-alice", w.alice_account)
    assert change(w, "tok-bob", w.alice_account, created["id"], "team").status == 403


def test_renewal_bills_the_plan_change():
    w = world()
    created = subscribe(w, "tok-bob", w.bob_account, "basic")
    change(w, "tok-bob", w.bob_account, created["id"], "team")
    [invoice] = invoices.run_renewals(w.store, date(2026, 4, 1))
    assert [line.amount_cents for line in invoice.lines] == [4900, -1900, 4900]
    assert invoice.total_cents == 7900


def test_plan_change_is_billed_once():
    w = world()
    created = subscribe(w, "tok-bob", w.bob_account, "basic")
    change(w, "tok-bob", w.bob_account, created["id"], "team")
    invoices.run_renewals(w.store, date(2026, 4, 1))
    [invoice] = invoices.run_renewals(w.store, date(2026, 5, 1))
    assert [line.amount_cents for line in invoice.lines] == [4900]


def test_cancel_ends_at_period_end():
    w = world()
    created = subscribe(w, "tok-alice", w.alice_account)
    response = call(w, "POST", f"/subscriptions/{created['id']}/cancel", "tok-alice", {"reason": "too expensive"})
    assert response.status == 200, response.body
    assert response.body == {"id": created["id"], "status": "active", "ends_on": "2026-04-01"}
    cancelled = [e for e in events.for_account(w.store, w.alice_account.id) if e.type == EventType.SUBSCRIPTION_CANCELLED]
    assert len(cancelled) == 1


def test_cancel_other_customers_subscription_is_forbidden():
    w = world()
    created = subscribe(w, "tok-alice", w.alice_account)
    assert call(w, "POST", f"/subscriptions/{created['id']}/cancel", "tok-bob").status == 403
