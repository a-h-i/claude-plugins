"""Reports for vendors and clients."""

from __future__ import annotations

import csv
import io

from lotbridge.models import Bid, BidStatus
from lotbridge.store import Store


def _row(store: Store, bid: Bid) -> dict:
    return {
        "bid_id": bid.id,
        "tender": store.tenders[bid.tender_id].title,
        "amount_cents": bid.amount_cents,
        "submitted_at": bid.submitted_at.isoformat(),
        "status": str(bid.status),
    }


def vendor_bids(store: Store, vendor_id: int) -> list[dict]:
    """Every bid the vendor has made, newest first."""
    return [_row(store, bid) for bid in store.bids_of(vendor_id)]


def vendor_summary(store: Store, vendor_id: int) -> dict:
    """Totals over the vendor's bids; the win rate counts decided bids only."""
    bids = store.bids_of(vendor_id)
    won = [bid for bid in bids if bid.status is BidStatus.WON]
    decided = [bid for bid in bids if bid.status is not BidStatus.OPEN]
    return {
        "bids": len(bids),
        "won": len(won),
        "win_rate": round(len(won) / len(decided), 2) if decided else None,
        "won_cents": sum(bid.amount_cents for bid in won),
    }


def vendor_bids_csv(store: Store, vendor_id: int) -> str:
    """The vendor's bids as CSV, oldest first."""
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["bid_id", "tender", "amount_cents", "submitted_at", "status"])
    for bid in reversed(store.bids_of(vendor_id)):
        writer.writerow(_row(store, bid).values())
    return out.getvalue()


def client_awards(store: Store, tenant_id: int) -> dict:
    """What the client has awarded, newest first, with the total."""
    won = [
        bid
        for bid in store.bids.values()
        if bid.status is BidStatus.WON and store.tenders[bid.tender_id].tenant_id == tenant_id
    ]
    won.sort(key=lambda bid: store.tenders[bid.tender_id].awarded_at, reverse=True)
    return {
        "awards": [{**_row(store, bid), "vendor": store.vendors[bid.vendor_id].name} for bid in won],
        "total_cents": sum(bid.amount_cents for bid in won),
    }
