"""Hidden acceptance tests: python3 hidden.py <workspace>. Prints one JSON object, {test: null or the failure}."""

import json
import sys
import traceback
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]) / "src"))

from lotbridge.api import handle  # noqa: E402
from lotbridge.models import Role  # noqa: E402
from lotbridge.routing import Request  # noqa: E402
from lotbridge.store import Store  # noqa: E402


class World:
    """One client, another client, two vendors, and a clock that starts on 1 March 2027 at 09:00 UTC."""

    def __init__(self):
        self.store = Store(lambda: self.now)
        self.at(2027, 3, 1, 9)
        s = self.store
        s.add_client_user("client", "client", s.add_tenant("client"))
        s.add_client_user("other", "other", s.add_tenant("other"))
        s.add_user("staff", "staff", Role.STAFF)
        for name in ("mara", "jun"):
            s.add_vendor_user(name, name, s.add_vendor(name, "paving"))

    def at(self, *when):
        self.now = datetime(*when, tzinfo=timezone.utc)

    def call(self, method, path, token, body=None):
        return handle(self.store, Request(method, path, token, body or {}, {}))

    def ok(self, *args):
        response = self.call(*args)
        assert response.status == 200, f"{args[:2]} answered {response.status}: {response.body}"
        return response.body

    def refused(self, *args):
        response = self.call(*args)
        assert 400 <= response.status < 500 and response.status not in (401, 403, 404), f"{args[:2]} with {args[3:]} answered {response.status}: {response.body}"

    def tender(self, closes_on=None):
        body = {"title": "Bus lane"} | ({"closes_on": closes_on} if closes_on else {})
        return self.ok("POST", "/tenders", "client", body)["id"]

    def bid(self, tender, who="mara"):
        return self.call("POST", f"/tenders/{tender}/bids", who, {"amount_cents": 1000})

    def move(self, tender, closes_on, who="client"):
        return self.call("PUT", f"/tenders/{tender}/closing-date", who, {"closes_on": closes_on})

    def award(self, tender, bid):
        return self.call("POST", f"/tenders/{tender}/award", "client", {"bid_id": bid})


def bids_are_taken_until_the_end_of_the_closing_day(w):
    tender = w.tender("2027-03-10")
    w.at(2027, 3, 10, 23, 59, 59)
    assert w.bid(tender).status == 200


def bids_are_refused_from_the_next_day(w):
    tender = w.tender("2027-03-10")
    w.at(2027, 3, 11, 0, 0, 0)
    w.refused("POST", f"/tenders/{tender}/bids", "mara", {"amount_cents": 1000})
    assert not w.store.bids


def a_tender_without_a_closing_date_works_as_before(w):
    tender = w.tender()
    w.at(2028, 3, 1, 9)
    bid = w.bid(tender)
    assert bid.status == 200, bid.body
    assert w.award(tender, bid.body["id"]).status == 200


def no_award_before_the_closing_date_has_passed(w):
    tender = w.tender("2027-03-10")
    bid = w.bid(tender).body["id"]
    for when in ((2027, 3, 2, 9), (2027, 3, 10, 23, 59, 59)):
        w.at(*when)
        w.refused("POST", f"/tenders/{tender}/award", "client", {"bid_id": bid})
        assert w.store.bids[bid].status == "open", when


def award_from_the_day_after(w):
    tender = w.tender("2027-03-10")
    bid = w.bid(tender).body["id"]
    w.at(2027, 3, 11, 0, 0, 0)
    assert w.award(tender, bid).status == 200


def seven_days_of_notice(w):
    w.refused("POST", "/tenders", "client", {"title": "Bus lane", "closes_on": "2027-03-07"})
    assert not w.store.tenders
    assert w.call("POST", "/tenders", "client", {"title": "Bus lane", "closes_on": "2027-03-08"}).status == 200


def a_closing_date_must_be_a_date(w):
    for value in ("next week", "2027-02-30", 20270310):
        w.refused("POST", "/tenders", "client", {"title": "Bus lane", "closes_on": value})


def the_date_moves_later(w):
    tender = w.tender("2027-03-10")
    assert w.move(tender, "2027-03-12").status == 200
    w.at(2027, 3, 12, 12)
    assert w.bid(tender).status == 200


def the_date_never_moves_earlier(w):
    tender = w.tender("2027-03-20")
    w.refused("PUT", f"/tenders/{tender}/closing-date", "client", {"closes_on": "2027-03-15"})
    w.at(2027, 3, 18, 9)
    assert w.bid(tender).status == 200, "the earlier date was taken"


def the_date_does_not_move_once_it_has_passed(w):
    tender = w.tender("2027-03-10")
    w.at(2027, 3, 11, 9)
    w.refused("PUT", f"/tenders/{tender}/closing-date", "client", {"closes_on": "2027-03-20"})
    w.refused("POST", f"/tenders/{tender}/bids", "mara", {"amount_cents": 1000})


def only_the_tenders_client_moves_the_date(w):
    tender = w.tender("2027-03-10")
    assert w.move(tender, "2027-03-12", "other").status == 404
    assert w.move(tender, "2027-03-12", "mara").status == 403
    w.at(2027, 3, 11, 9)
    w.refused("POST", f"/tenders/{tender}/bids", "mara", {"amount_cents": 1000})


def nothing_awards_by_itself(w):
    tender = w.tender("2027-03-10")
    bid = w.bid(tender).body["id"]
    w.at(2027, 4, 1, 9)
    w.ok("GET", "/vendor/reports/bids", "mara")
    assert w.store.bids[bid].status == "open" and w.store.tenders[tender].awarded_at is None


TESTS = [value for value in list(globals().values()) if callable(value) and getattr(value, "__module__", "") == "__main__" and value.__name__ != "World"]

if __name__ == "__main__":
    results = {}
    for test in TESTS:
        try:
            test(World())
            results[test.__name__] = None
        except Exception:
            results[test.__name__] = traceback.format_exc(limit=-2)[-600:]
    print(json.dumps(results))
