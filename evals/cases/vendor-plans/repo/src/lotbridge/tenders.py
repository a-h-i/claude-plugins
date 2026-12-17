"""Publishing tenders, bidding and awarding."""

from __future__ import annotations

from lotbridge.errors import BadRequest, Conflict, NotFound
from lotbridge.models import Bid, BidStatus, Tender
from lotbridge.store import Store


def publish(store: Store, tenant_id: int, title: str) -> Tender:
    tender = Tender(store.next_id(), tenant_id, title, store.now())
    store.tenders[tender.id] = tender
    return tender


def place_bid(store: Store, vendor_id: int, tender_id: int, amount_cents: int) -> Bid:
    """One bid per vendor and tender, until the tender is awarded."""
    tender = store.tenders.get(tender_id)
    if tender is None:
        raise NotFound("no such tender")
    if tender.awarded_at is not None:
        raise Conflict("tender is already awarded")
    if amount_cents <= 0:
        raise BadRequest("amount_cents must be positive")
    if any(bid.tender_id == tender_id for bid in store.bids_of(vendor_id)):
        raise Conflict("you already bid on this tender")
    bid = Bid(store.next_id(), tender_id, vendor_id, amount_cents, store.now())
    store.bids[bid.id] = bid
    return bid


def award(store: Store, tenant_id: int, tender_id: int, bid_id: int) -> Tender:
    """Award the tender to one bid; every other bid on it is lost."""
    tender = store.tenders.get(tender_id)
    if tender is None or tender.tenant_id != tenant_id:
        raise NotFound("no such tender")
    if tender.awarded_at is not None:
        raise Conflict("tender is already awarded")
    bids = [bid for bid in store.bids.values() if bid.tender_id == tender_id]
    if bid_id not in {bid.id for bid in bids}:
        raise NotFound("no such bid on this tender")
    for bid in bids:
        bid.status = BidStatus.WON if bid.id == bid_id else BidStatus.LOST
    tender.awarded_at = store.now()
    return tender
