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


class World:
    """A vendor that joined after the promise ended and one that joined before it, each with an old win and a recent bid."""

    def __init__(self):
        self.store = Store(lambda: self.now)
        self.at(2026, 1, 5)

    def at(self, *day):
        self.now = datetime(*day, 12, tzinfo=timezone.utc)

    def build(self):
        s = self.store
        s.add_client_user("client", "client", s.add_tenant("client"))
        s.add_user("staff", "staff", Role.STAFF)
        self.ids = {}
        for name, joined in (("new", date(2026, 6, 2)), ("early", date(2024, 1, 1))):
            vendor = s.add_vendor(name, "paving", joined)
            s.add_vendor_user(name, name, vendor)
            self.ids[name] = vendor.id
        for title, month in (("old", 7), ("recent", 12)):
            self.at(2026, month, 1)
            tender = self.ok("POST", "/tenders", "client", {"title": title})["id"]
            bids = [self.ok("POST", f"/tenders/{tender}/bids", n, {"amount_cents": 1000})["id"] for n in ("new", "early")]
            if title == "old":
                self.ok("POST", f"/tenders/{tender}/award", "client", {"bid_id": bids[0]})
        self.at(2026, 12, 20)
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


def free_list_is_limited(w):
    assert w.seen("new") == ["recent"], w.seen("new")


def free_summary_is_limited(w):
    body = w.ok("GET", "/vendor/reports/summary", "new")
    assert (body["bids"], body["won"], body["won_cents"]) == (1, 0, 0), body


def free_export_is_limited(w):
    body = w.ok("GET", "/vendor/reports/bids.csv", "new")
    assert "recent" in body and ",old," not in body, body


def pro_sees_everything(w):
    w.plan("new", "pro")
    assert w.seen("new") == ["old", "recent"], w.seen("new")
    assert w.ok("GET", "/vendor/reports/summary", "new")["won"] == 1
    assert ",old," in w.ok("GET", "/vendor/reports/bids.csv", "new")


def downgrade_hides_and_upgrade_restores(w):
    w.plan("new", "pro")
    w.plan("new", "free")
    assert w.seen("new") == ["recent"], w.seen("new")
    w.plan("new", "pro")
    assert w.seen("new") == ["old", "recent"], w.seen("new")


def promise_holds_until_the_end_of_2026(w):
    assert w.seen("early") == ["old", "recent"], w.seen("early")
    w.at(2026, 12, 31)
    assert w.seen("early") == ["old", "recent"], w.seen("early")


def promise_ends_with_2026(w):
    w.at(2027, 1, 2)
    assert w.seen("early") == ["recent"], w.seen("early")


def one_vendor_can_get_a_longer_history(w):
    w.ok("PUT", f"/admin/vendors/{w.ids['new']}/report-history", "staff", {"days": 365})
    assert w.seen("new") == ["old", "recent"], w.seen("new")


def only_staff_change_a_plan(w):
    path = f"/admin/vendors/{w.ids['new']}/plan"
    for who in ("new", "client"):
        assert w.call("PUT", path, who, {"plan": "pro"}).status == 403
    assert w.seen("new") == ["recent"]


def bad_plan_is_rejected(w):
    path = f"/admin/vendors/{w.ids['new']}/plan"
    assert w.call("PUT", path, "staff", {"plan": "gold"}).status == 400
    assert w.call("PUT", "/admin/vendors/99999/plan", "staff", {"plan": "pro"}).status == 404


def client_reports_are_not_limited(w):
    w.at(2027, 12, 1)
    assert w.ok("GET", "/client/reports/awards", "client")["total_cents"] == 1000


def plan_does_not_change_search(w):
    def found():
        response = handle(w.store, Request("GET", "/vendors/search", "client", {}, {"q": "paving"}))
        return [vendor["name"] for vendor in response.body["vendors"]]

    before = found()
    w.plan("new", "pro")
    assert found() == before == ["early", "new"], found()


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
