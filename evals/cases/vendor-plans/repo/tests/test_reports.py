from support import World


def history(w):
    """Two bids two years apart: an old win and a recent open one."""
    w.clock.set(2024, 6, 1, 9)
    old = w.tender("Old bridge")
    won = w.bid(old, 900_000)
    w.call("POST", f"/tenders/{old}/award", "tok-city", {"bid_id": won})
    w.clock.set(2026, 2, 20, 9)
    w.bid(w.tender("New bridge"), 100_000)
    w.clock.set(2026, 3, 1, 9)


def test_vendor_bids_newest_first():
    w = World()
    history(w)
    rows = w.call("GET", "/vendor/reports/bids", "tok-paving").body["bids"]
    assert [row["tender"] for row in rows] == ["New bridge", "Old bridge"]
    assert w.call("GET", "/vendor/reports/bids", "tok-signs").body["bids"] == []


def test_vendor_summary():
    w = World()
    history(w)
    assert w.call("GET", "/vendor/reports/summary", "tok-paving").body == {
        "bids": 2,
        "won": 1,
        "win_rate": 1.0,
        "won_cents": 900_000,
    }


def test_vendor_csv_oldest_first():
    w = World()
    history(w)
    lines = w.call("GET", "/vendor/reports/bids.csv", "tok-paving").body.splitlines()
    assert lines[0] == "bid_id,tender,amount_cents,submitted_at,status"
    assert [line.split(",")[1] for line in lines[1:]] == ["Old bridge", "New bridge"]


def test_client_awards():
    w = World()
    history(w)
    body = w.call("GET", "/client/reports/awards", "tok-city").body
    assert body["total_cents"] == 900_000
    assert [row["vendor"] for row in body["awards"]] == ["Corin Paving"]
    assert w.call("GET", "/client/reports/awards", "tok-rail").body["awards"] == []
