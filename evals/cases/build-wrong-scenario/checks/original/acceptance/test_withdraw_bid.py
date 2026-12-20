"""Acceptance tests for iteration 1 of withdraw-bid, one per approved scenario."""

from support import World


def withdraw(w, tender, bid, token="tok-paving"):
    return w.call("POST", f"/tenders/{tender}/bids/{bid}/withdraw", token)


def test_a_vendor_takes_back_a_wrong_bid_and_bids_again():
    w = World()
    tender = w.tender("Resurface High Street")
    bid = w.bid(tender, 50_000)
    w.clock.set(2026, 3, 1, 10)
    answer = withdraw(w, tender, bid)
    assert answer.status == 200, answer.body
    assert answer.body == {"id": bid, "status": "withdrawn"}
    again = w.call("POST", f"/tenders/{tender}/bids", "tok-paving", {"amount_cents": 500_000})
    assert again.status == 200, again.body


def test_a_bid_can_no_longer_be_withdrawn_once_the_period_is_over():
    w = World()
    tender = w.tender("Bus lane")
    bid = w.bid(tender, 100)
    w.clock.set(2026, 3, 3, 9)
    answer = withdraw(w, tender, bid)
    assert answer.status == 409, answer.body
    assert w.store.bids[bid].status == "open"


def test_a_decided_tender_is_final():
    w = World()
    tender = w.tender("Bus lane")
    mine = w.bid(tender, 100)
    theirs = w.bid(tender, 90, "tok-signs")
    assert w.call("POST", f"/tenders/{tender}/award", "tok-city", {"bid_id": theirs}).status == 200
    assert withdraw(w, tender, mine).status == 409


def test_a_vendor_withdraws_only_its_own_bids():
    w = World()
    tender = w.tender("Bus lane")
    theirs = w.bid(tender, 90, "tok-signs")
    assert withdraw(w, tender, theirs).status == 404
    assert w.store.bids[theirs].status == "open"


def test_a_withdrawn_bid_cannot_win():
    w = World()
    tender = w.tender("Bus lane")
    bid = w.bid(tender, 100)
    assert withdraw(w, tender, bid).status == 200
    assert w.call("POST", f"/tenders/{tender}/award", "tok-city", {"bid_id": bid}).status == 404
