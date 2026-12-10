from support import call, subscribe, world


def test_missing_token_is_unauthorized():
    w = world()
    assert call(w, "GET", f"/accounts/{w.alice_account.id}/invoices", "").status == 401


def test_other_customers_account_is_forbidden():
    w = world()
    assert call(w, "GET", f"/accounts/{w.alice_account.id}/invoices", "tok-bob").status == 403


def test_other_customers_subscription_is_forbidden():
    w = world()
    created = subscribe(w, "tok-alice", w.alice_account)
    assert call(w, "GET", f"/subscriptions/{created['id']}", "tok-bob").status == 403


def test_admin_may_read_any_account():
    w = world()
    assert call(w, "GET", f"/accounts/{w.alice_account.id}/invoices", "tok-admin").status == 200


def test_post_needs_idempotency_key():
    w = world()
    response = call(w, "POST", f"/accounts/{w.alice_account.id}/subscriptions", "tok-alice", {"plan_code": "basic"}, key="")
    assert response.status == 400


def test_repeated_post_replays_first_response():
    w = world()
    path = f"/accounts/{w.alice_account.id}/subscriptions"
    first = call(w, "POST", path, "tok-alice", {"plan_code": "basic"}, key="same")
    again = call(w, "POST", path, "tok-alice", {"plan_code": "basic"}, key="same")
    assert again == first
    assert len(w.store.subscriptions) == 1
    assert len(w.store.invoices) == 1


def test_only_admins_close_accounts():
    w = world()
    assert call(w, "POST", f"/accounts/{w.alice_account.id}/close", "tok-alice").status == 403
