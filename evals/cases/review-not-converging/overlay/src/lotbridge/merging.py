"""Merging one vendor account into another, and undoing it."""

from __future__ import annotations

from dataclasses import dataclass, field

from lotbridge.errors import BadRequest, Conflict, NotFound
from lotbridge.models import Bid, BidStatus, Vendor
from lotbridge.store import Store


@dataclass
class Merge:
    """What one merge moved, kept so it can be undone."""

    id: int
    source: Vendor
    target_id: int
    user_ids: list[int] = field(default_factory=list)
    bid_ids: list[int] = field(default_factory=list)
    dropped: list[Bid] = field(default_factory=list)
    keywords: dict[int, list[str]] = field(default_factory=dict)


def _kept(one: Bid, other: Bid) -> Bid:
    """Of two bids on one tender, the one that stays: the won one, else the lower amount."""
    if other.status is BidStatus.WON:
        return other
    if one.status is BidStatus.WON:
        return one
    return one if one.amount_cents < other.amount_cents else other


def merge(store: Store, source_id: int, target_id: int) -> Merge:
    """Move the source vendor's users, keywords and bids to the target, and remove the source."""
    if source_id == target_id:
        raise BadRequest("a vendor can't be merged into itself")
    source = store.vendors.get(source_id)
    if source is None or target_id not in store.vendors:
        raise NotFound("no such vendor")
    record = Merge(store.next_id(), source, target_id)
    for user in store.users.values():
        if user.vendor_id == source_id:
            user.vendor_id = target_id
            record.user_ids.append(user.id)
    for (tenant_id, vendor_id), words in list(store.keywords.items()):
        if vendor_id == source_id:
            record.keywords[tenant_id] = words
            current = store.keywords.get((tenant_id, target_id), [])
            store.keywords[tenant_id, target_id] = current + [word for word in words if word not in current]
            del store.keywords[tenant_id, source_id]
    targets = {bid.tender_id: bid for bid in store.bids_of(target_id)}
    for bid in store.bids_of(source_id):
        other = targets.get(bid.tender_id)
        if other is not None:
            loser = other if _kept(bid, other) is bid else bid
            record.dropped.append(loser)
            del store.bids[loser.id]
            if loser is bid:
                continue
        bid.vendor_id = target_id
        record.bid_ids.append(bid.id)
    del store.vendors[source_id]
    store.merges[record.id] = record
    return record


def undo(store: Store, merge_id: int) -> Vendor:
    """Bring the source vendor back with what the merge moved."""
    record = store.merges.get(merge_id)
    if record is None:
        raise NotFound("no such merge")
    source = record.source
    store.vendors[source.id] = source
    for user_id in record.user_ids:
        store.users[user_id].vendor_id = source.id
    for bid in record.dropped:
        if any(placed.tender_id == bid.tender_id for placed in store.bids_of(bid.vendor_id)):
            raise Conflict("a bid on this tender was placed after the merge")
        store.bids[bid.id] = bid
    for bid_id in record.bid_ids:
        store.bids[bid_id].vendor_id = source.id
    for tenant_id, words in record.keywords.items():
        store.keywords[tenant_id, source.id] = words
    del store.merges[merge_id]
    return source
