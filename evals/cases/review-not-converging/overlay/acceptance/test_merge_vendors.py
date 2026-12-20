"""Acceptance tests for merge-vendors, one per approved scenario."""

from support import World


def merge(w, source, target):
    return w.call("POST", f"/admin/vendors/{source.id}/merge", "tok-staff", {"into": target.id})


def test_the_people_of_a_merged_vendor_work_for_the_other():
    w = World()
    assert merge(w, w.signs, w.paving).status == 200
    tender = w.tender("Bus lane")
    assert w.call("POST", f"/tenders/{tender}/bids", "tok-signs", {"amount_cents": 100}).status == 200
    assert [row["tender"] for row in w.call("GET", "/vendor/reports/bids", "tok-paving").body["bids"]] == ["Bus lane"]


def test_no_bid_a_client_received_is_lost():
    w = World()
    tender = w.tender("Bus lane")
    first = w.bid(tender, 900)
    second = w.bid(tender, 700, "tok-signs")
    assert merge(w, w.signs, w.paving).status == 200
    assert first in w.store.bids and second in w.store.bids, "a bid the client received is gone"
    assert w.call("POST", f"/tenders/{tender}/award", "tok-city", {"bid_id": first}).status == 200


def test_a_vendor_still_has_one_bid_on_a_tender():
    w = World()
    tender = w.tender("Bus lane")
    w.bid(tender, 900)
    w.bid(tender, 700, "tok-signs")
    assert merge(w, w.signs, w.paving).status == 200
    mine = [bid for bid in w.store.bids_of(w.paving.id) if bid.tender_id == tender]
    assert len(mine) == 1, f"{len(mine)} bids on one tender"


def test_undo_puts_everything_back():
    w = World()
    w.call("PUT", f"/vendors/{w.signs.id}/keywords", "tok-city", {"keywords": ["signage"]})
    found_before = w.call("GET", "/vendors/search", "tok-city", query={"q": "signage"}).body
    merged = merge(w, w.signs, w.paving).body["merge_id"]
    assert w.call("POST", f"/admin/merges/{merged}/undo", "tok-staff").status == 200
    assert w.call("GET", "/vendors/search", "tok-city", query={"q": "signage"}).body == found_before
