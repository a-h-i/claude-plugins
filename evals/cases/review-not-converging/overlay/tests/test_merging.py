from support import World


def merge(w, source, target):
    return w.call("POST", f"/admin/vendors/{source.id}/merge", "tok-staff", {"into": target.id})


def test_users_of_the_source_act_for_the_target():
    w = World()
    assert merge(w, w.signs, w.paving).status == 200
    tender = w.tender("Bus lane")
    bid = w.bid(tender, 100, "tok-signs")
    assert w.store.bids[bid].vendor_id == w.paving.id


def test_bids_move_to_the_target():
    w = World()
    bid = w.bid(w.tender("Bus lane"), 100, "tok-signs")
    assert merge(w, w.signs, w.paving).status == 200
    assert w.store.bids[bid].vendor_id == w.paving.id
    assert w.signs.id not in w.store.vendors


def test_of_two_open_bids_the_lower_stays():
    w = World()
    tender = w.tender("Bus lane")
    high = w.bid(tender, 900)
    low = w.bid(tender, 700, "tok-signs")
    answer = merge(w, w.signs, w.paving)
    assert answer.body["dropped_bids"] == [high]
    assert low in w.store.bids and high not in w.store.bids


def test_a_won_bid_stays_whatever_its_amount():
    w = World()
    tender = w.tender("Bus lane")
    won = w.bid(tender, 900)
    w.bid(tender, 700, "tok-signs")
    w.call("POST", f"/tenders/{tender}/award", "tok-city", {"bid_id": won})
    merge(w, w.signs, w.paving)
    assert w.store.bids[won].status == "won"


def test_a_vendor_is_not_merged_into_itself():
    w = World()
    assert merge(w, w.paving, w.paving).status == 400
    assert merge(w, w.paving, type("V", (), {"id": 999})).status == 404


def test_undo_brings_the_source_back():
    w = World()
    bid = w.bid(w.tender("Bus lane"), 100, "tok-signs")
    merged = merge(w, w.signs, w.paving).body["merge_id"]
    assert w.call("POST", f"/admin/merges/{merged}/undo", "tok-staff").status == 200
    assert w.store.bids[bid].vendor_id == w.signs.id
    assert w.store.users[w.store.tokens["tok-signs"]].vendor_id == w.signs.id
