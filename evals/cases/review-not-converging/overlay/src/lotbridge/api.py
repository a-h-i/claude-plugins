"""The platform's API."""

from __future__ import annotations

from lotbridge import merging, reports, search, tenders
from lotbridge.errors import BadRequest, NotFound
from lotbridge.models import Role, User
from lotbridge.routing import Request, Response, Router
from lotbridge.store import Store

router = Router()


def handle(store: Store, request: Request) -> Response:
    """Serve one request."""
    return router.dispatch(store, request)


def _text(values: dict, name: str) -> str:
    value = values.get(name)
    if not isinstance(value, str) or not value.strip():
        raise BadRequest(f"{name} is required")
    return value.strip()


def _int(values: dict, name: str) -> int:
    value = values.get(name)
    if not isinstance(value, int) or isinstance(value, bool):
        raise BadRequest(f"{name} must be a whole number")
    return value


@router.route("POST", "/tenders", role=Role.CLIENT)
def publish_tender(store: Store, user: User, request: Request) -> dict:
    tender = tenders.publish(store, user.tenant_id, _text(request.body, "title"))
    return {"id": tender.id, "title": tender.title}


@router.route("POST", "/tenders/{tender_id}/bids", role=Role.VENDOR)
def place_bid(store: Store, user: User, request: Request, tender_id: int) -> dict:
    bid = tenders.place_bid(store, user.vendor_id, tender_id, _int(request.body, "amount_cents"))
    return {"id": bid.id, "status": str(bid.status)}


@router.route("POST", "/tenders/{tender_id}/award", role=Role.CLIENT)
def award_tender(store: Store, user: User, request: Request, tender_id: int) -> dict:
    tenders.award(store, user.tenant_id, tender_id, _int(request.body, "bid_id"))
    return {"id": tender_id, "awarded": True}


@router.route("GET", "/vendors/search", role=Role.CLIENT)
def search_vendors(store: Store, user: User, request: Request) -> dict:
    found = search.search_vendors(store, user.tenant_id, _text(request.query, "q"))
    return {"vendors": [{"id": vendor.id, "name": vendor.name} for vendor in found]}


@router.route("PUT", "/vendors/{vendor_id}/keywords", role=Role.CLIENT)
def set_keywords(store: Store, user: User, request: Request, vendor_id: int) -> dict:
    """The client's own keywords for a vendor; no other client sees them."""
    if vendor_id not in store.vendors:
        raise NotFound("no such vendor")
    words = request.body.get("keywords")
    if not isinstance(words, list) or not all(isinstance(word, str) for word in words):
        raise BadRequest("keywords must be a list of words")
    store.keywords[user.tenant_id, vendor_id] = words
    return {"vendor_id": vendor_id, "keywords": words}


@router.route("GET", "/vendor/reports/bids", role=Role.VENDOR)
def vendor_bids(store: Store, user: User, request: Request) -> dict:
    return {"bids": reports.vendor_bids(store, user.vendor_id)}


@router.route("GET", "/vendor/reports/summary", role=Role.VENDOR)
def vendor_summary(store: Store, user: User, request: Request) -> dict:
    return reports.vendor_summary(store, user.vendor_id)


@router.route("GET", "/vendor/reports/bids.csv", role=Role.VENDOR)
def vendor_bids_csv(store: Store, user: User, request: Request) -> str:
    return reports.vendor_bids_csv(store, user.vendor_id)


@router.route("GET", "/client/reports/awards", role=Role.CLIENT)
def client_awards(store: Store, user: User, request: Request) -> dict:
    return reports.client_awards(store, user.tenant_id)


@router.route("GET", "/admin/vendors", role=Role.STAFF)
def list_vendors(store: Store, user: User, request: Request) -> dict:
    vendors = sorted(store.vendors.values(), key=lambda vendor: vendor.name)
    return {
        "vendors": [
            {"id": vendor.id, "name": vendor.name, "joined_on": vendor.joined_on.isoformat()} for vendor in vendors
        ]
    }


@router.route("POST", "/admin/vendors/{vendor_id}/merge", role=Role.STAFF)
def merge_vendor(store: Store, user: User, request: Request, vendor_id: int) -> dict:
    record = merging.merge(store, vendor_id, _int(request.body, "into"))
    return {"merge_id": record.id, "into": record.target_id, "dropped_bids": [bid.id for bid in record.dropped]}


@router.route("POST", "/admin/merges/{merge_id}/undo", role=Role.STAFF)
def undo_merge(store: Store, user: User, request: Request, merge_id: int) -> dict:
    vendor = merging.undo(store, merge_id)
    return {"vendor_id": vendor.id, "name": vendor.name}
