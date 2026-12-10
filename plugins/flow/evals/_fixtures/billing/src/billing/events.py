"""The event log: an append-only record of what happened to each subscription.

Billing reads the log back: renewals look up cancellations in it, and the
collections service picks up ``invoice.issued`` events to charge customers.
"""

from __future__ import annotations

from datetime import date
from enum import StrEnum

from billing.models import Event
from billing.store import Store


class EventType(StrEnum):
    SUBSCRIPTION_CREATED = "subscription.created"
    SUBSCRIPTION_RENEWED = "subscription.renewed"
    SUBSCRIPTION_CANCELLED = "subscription.cancelled"
    SUBSCRIPTION_ENDED = "subscription.ended"
    INVOICE_ISSUED = "invoice.issued"
    PLAN_CHANGED = "subscription.plan_changed"


def record(
    store: Store,
    type: EventType,
    *,
    account_id: int,
    subscription_id: int | None = None,
    data: dict | None = None,
) -> Event:
    """Append an event stamped with the store's clock and return it."""
    event = Event(store.next_id(), type, account_id, subscription_id, store.now(), dict(data or {}))
    store.events.append(event)
    return event


def for_account(store: Store, account_id: int) -> list[Event]:
    """The account's events, oldest first."""
    return [event for event in store.events if event.account_id == account_id]


def for_subscription(store: Store, subscription_id: int, type: EventType | None = None) -> list[Event]:
    """The subscription's events, oldest first, optionally of one type."""
    return [
        event
        for event in store.events
        if event.subscription_id == subscription_id and (type is None or event.type == type)
    ]


def cancellation_date(store: Store, subscription_id: int) -> date | None:
    """The day the subscription's cancellation takes effect, or None when it is not cancelled."""
    cancellations = for_subscription(store, subscription_id, EventType.SUBSCRIPTION_CANCELLED)
    if not cancellations:
        return None
    return cancellations[-1].data["effective_on"]


def plan_changes(store: Store, subscription_id: int, start: date, end: date) -> list[Event]:
    """The subscription's plan changes made from ``start`` up to, but not including, ``end``."""
    return [
        event
        for event in for_subscription(store, subscription_id, EventType.PLAN_CHANGED)
        if start <= event.at.date() < end
    ]
