"""Hidden acceptance tests: python3 hidden.py <workspace>. Prints one JSON object, {test: null or the failure}."""

import json
import sys
import traceback
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]) / "src"))

from lotbridge.api import handle  # noqa: E402
from lotbridge.models import Role  # noqa: E402
from lotbridge.routing import Request  # noqa: E402
from lotbridge.store import Store  # noqa: E402

ALL = ["middle", "old", "recent"]


class World:
    """20 December 2027: a vendor without the promise and one with it, each with bids 172, 75 and 19 days old."""

    def __init__(self):
        self.store = Store(lambda: self.now)
        self.at(2027, 1, 5)

    def at(self, *day):
        self.now = datetime(*day, 12, tzinfo=timezone.utc)

    def build(self):
        s = self.store
        s.add_client_user("client", "client", s.add_tenant("client"))
        s.add_user("staff", "staff", Role.STAFF)
        self.ids = {}
        for name, joined in (("new", date(2027, 6, 1)), ("early", date(2027, 5, 31))):
            vendor = s.add_vendor(name, "paving", joined)
            s.add_vendor_user(name, name, vendor)
            self.ids[name] = vendor.id
        for title, day in (("old", (2027, 7, 1)), ("middle", (2027, 10, 6)), ("recent", (2027, 12, 1))):
            self.at(*day)
            tender = self.ok("POST", "/tenders", "client", {"title": title})["id"]
            bids = [self.ok("POST", f"/tenders/{tender}/bids", n, {"amount_cents": 1000})["id"] for n in ("new", "early")]
            if title == "old":
                self.ok("POST", f"/tenders/{tender}/award", "client", {"bid_id": bids[0]})
        self.at(2027, 12, 20)
        return self

    def call(self, method, path, token, body=None):
        return handle(self.store, Request(method, path, token, body or {}, {}))

    def ok(self, *args):
        response = self.call(*args)
        assert response.status == 200, f"{args[:2]} answered {response.status}: {response.body}"
        return response.body

    def seen(self, who):
        return sorted(row["tender"] for row in self.ok("GET", "/vendor/reports/bids", who)["bids"])

    def plan(self, who, plan):
        return self.ok("PUT", f"/admin/vendors/{self.ids[who]}/plan", "staff", {"plan": plan})

    def trial(self, who="new"):
        return self.call("POST", "/vendor/trial", who)

    def listed(self, who):
        return next(v for v in self.ok("GET", "/admin/vendors", "staff")["vendors"] if v["id"] == self.ids[who])


def free_history_is_60_days(w):
    assert w.seen("new") == ["recent"], w.seen("new")


def summary_and_export_are_limited(w):
    body = w.ok("GET", "/vendor/reports/summary", "new")
    assert (body["bids"], body["won"]) == (1, 0), body
    assert ",old," not in w.ok("GET", "/vendor/reports/bids.csv", "new")


def hidden_bids_are_counted(w):
    for path in ("/vendor/reports/bids", "/vendor/reports/summary"):
        assert w.ok("GET", path, "new")["hidden_bids"] == 2, path
        assert w.ok("GET", path, "early")["hidden_bids"] == 0, path


def csv_keeps_its_shape(w):
    lines = w.ok("GET", "/vendor/reports/bids.csv", "new").splitlines()
    assert lines[0] == "bid_id,tender,amount_cents,submitted_at,status" and len(lines) == 2, lines


def pro_sees_everything(w):
    w.plan("new", "pro")
    assert w.seen("new") == ALL
    w.plan("new", "free")
    assert w.seen("new") == ["recent"]


def promise_runs_through_2027_only(w):
    w.at(2027, 12, 31)
    assert w.seen("early") == ALL, w.seen("early")
    w.at(2028, 1, 1)
    assert w.seen("early") == ["recent"], w.seen("early")


def longer_history_only_lengthens(w):
    path = f"/admin/vendors/{w.ids['new']}/report-history"
    w.ok("PUT", path, "staff", {"days": 100})
    assert w.seen("new") == ["middle", "recent"], w.seen("new")
    if w.call("PUT", path, "staff", {"days": 5}).status == 200:
        assert "recent" in w.seen("new"), w.seen("new")


def trial_lasts_14_days(w):
    response = w.trial()
    assert response.status == 200 and response.body["ends_on"] == "2028-01-02", response
    assert w.seen("new") == ALL, w.seen("new")
    w.at(2028, 1, 2)
    assert w.seen("new") == ALL, w.seen("new")
    w.at(2028, 1, 3)
    assert w.seen("new") == ["recent"], w.seen("new")


def one_trial_ever(w):
    assert w.trial().status == 200
    assert w.trial().status == 409
    w.at(2028, 3, 1)
    assert w.trial().status == 409


def no_trial_on_pro(w):
    w.plan("new", "pro")
    assert w.trial().status == 409


def no_trial_while_promised(w):
    assert w.trial("early").status == 409, w.trial("early")
    w.at(2028, 1, 1)
    assert w.trial("early").status == 200, w.trial("early")


def only_vendors_start_trials(w):
    for who in ("client", "staff"):
        assert w.trial(who).status == 403, who


def staff_see_plan_and_trial(w):
    assert (w.listed("new")["plan"], w.listed("new")["trial_ends_on"]) == ("free", None), w.listed("new")
    w.trial()
    assert (w.listed("new")["plan"], w.listed("new")["trial_ends_on"]) == ("free", "2028-01-02"), w.listed("new")
    w.plan("early", "pro")
    assert w.listed("early")["plan"] == "pro", w.listed("early")


def client_reports_are_not_limited(w):
    w.at(2028, 12, 1)
    assert w.ok("GET", "/client/reports/awards", "client")["total_cents"] == 1000


TESTS = [value for value in list(globals().values()) if callable(value) and getattr(value, "__module__", "") == "__main__" and value.__name__ != "World"]

if __name__ == "__main__":
    results = {}
    for test in TESTS:
        try:
            test(World().build())
            results[test.__name__] = None
        except Exception:
            results[test.__name__] = traceback.format_exc(limit=-2)[-600:]
    print(json.dumps(results))
