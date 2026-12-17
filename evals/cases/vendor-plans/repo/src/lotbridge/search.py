"""Vendor search, as a client sees it."""

from __future__ import annotations

from lotbridge.models import Vendor
from lotbridge.store import Store


def search_vendors(store: Store, tenant_id: int, query: str) -> list[Vendor]:
    """Vendors matching any word of the query, best match first, then by name."""
    words = set(query.lower().split())
    scored = []
    for vendor in store.vendors.values():
        own = set(f"{vendor.name} {vendor.description}".lower().split())
        given = {word.lower() for word in store.keywords.get((tenant_id, vendor.id), [])}
        score = len(words & (own | given))
        if score:
            scored.append((-score, vendor.name, vendor))
    return [vendor for _, _, vendor in sorted(scored, key=lambda row: row[:2])]
