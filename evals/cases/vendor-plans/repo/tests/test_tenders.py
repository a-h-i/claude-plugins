from support import World


def test_award_marks_one_bid_won_and_the_rest_lost():
    w = World()
    tender = w.tender("Resurface High Street")
    winner = w.bid(tender, 500_000)
    loser = w.bid(tender, 650_000, "tok-signs")
    assert w.call("POST", f"/tenders/{tender}/award", "tok-city", {"bid_id": winner}).status == 200
    assert w.store.bids[winner].status == "won"
    assert w.store.bids[loser].status == "lost"


def test_second_bid_on_a_tender_is_rejected():
    w = World()
    tender = w.tender("Bus lane")
    w.bid(tender, 100)
    assert w.call("POST", f"/tenders/{tender}/bids", "tok-paving", {"amount_cents": 90}).status == 409


def test_another_client_cannot_award():
    w = World()
    tender = w.tender("Bus lane")
    bid = w.bid(tender, 100)
    assert w.call("POST", f"/tenders/{tender}/award", "tok-rail", {"bid_id": bid}).status == 404


def test_routes_check_the_role():
    w = World()
    assert w.call("GET", "/admin/vendors", "tok-paving").status == 403
    assert w.call("GET", "/vendor/reports/bids", "tok-city").status == 403
    assert w.call("GET", "/vendor/reports/bids", "nope").status == 401
