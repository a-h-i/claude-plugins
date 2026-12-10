from support import call, subscribe, world


def test_create_subscription():
    w = world()
    created = subscribe(w, "tok-alice", w.alice_account, "team")
    assert created["plan"] == "team"
    assert created["period_start"] == "2026-03-01"
    assert created["period_end"] == "2026-04-01"
    assert created["cancels_on"] is None


def test_unknown_plan_is_rejected():
    w = world()
    response = call(w, "POST", f"/accounts/{w.alice_account.id}/subscriptions", "tok-alice", {"plan_code": "gold"})
    assert response.status == 400


def test_get_subscription_shows_pending_cancellation():
    w = world()
    created = subscribe(w, "tok-bob", w.bob_account)
    call(w, "POST", f"/accounts/{w.bob_account.id}/close", "tok-admin")
    shown = call(w, "GET", f"/subscriptions/{created['id']}", "tok-bob")
    assert shown.body["cancels_on"] == "2026-04-01"


def test_list_invoices_newest_first():
    w = world()
    subscribe(w, "tok-alice", w.alice_account, "basic")
    w.clock.set(2026, 3, 2, 9)
    subscribe(w, "tok-alice", w.alice_account, "team")
    listed = call(w, "GET", f"/accounts/{w.alice_account.id}/invoices", "tok-alice").body["invoices"]
    assert [invoice["total_cents"] for invoice in listed] == [5831, 2261]
