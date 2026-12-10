"""Invoices and the daily renewal run."""

from __future__ import annotations

from calendar import monthrange
from collections.abc import Sequence
from datetime import date

from billing import discounts, events, pricing, tax
from billing.events import EventType
from billing.models import Account, Event, Invoice, InvoiceLine, Subscription, SubscriptionStatus
from billing.store import Store


def next_period_end(start: date) -> date:
    """The day after a period that starts on ``start`` ends: the same day next month, or that month's last day."""
    year, month = (start.year + 1, 1) if start.month == 12 else (start.year, start.month + 1)
    return date(year, month, min(start.day, monthrange(year, month)[1]))


def issue_invoice(
    store: Store,
    account: Account,
    subscription: Subscription,
    adjustments: Sequence[InvoiceLine] = (),
) -> Invoice:
    """Invoice the subscription's current period: the plan charge, less any coupon, plus tax.

    ``adjustments`` are proration lines carried over from the previous period.
    """
    plan = pricing.get_plan(subscription.plan_code)
    charge = plan.monthly_cents
    discount = discounts.discount_cents(account.coupon_code, charge)
    taxable = charge - discount
    lines = [
        InvoiceLine(
            f"{plan.name} plan, {subscription.period_start:%d %b} to {subscription.period_end:%d %b %Y}",
            charge,
        ),
        *adjustments,
    ]
    invoice = Invoice(
        id=store.next_id(),
        account_id=account.id,
        subscription_id=subscription.id,
        period_start=subscription.period_start,
        period_end=subscription.period_end,
        lines=lines,
        discount_cents=discount,
        tax_cents=tax.tax_cents(account, taxable),
        issued_at=store.now(),
    )
    store.invoices[invoice.id] = invoice
    events.record(
        store,
        EventType.INVOICE_ISSUED,
        account_id=account.id,
        subscription_id=subscription.id,
        data={"invoice_id": invoice.id, "total_cents": invoice.total_cents},
    )
    return invoice


def adjustment_lines(changes: Sequence[Event]) -> list[InvoiceLine]:
    """Invoice lines for the credit and the charge of each plan change."""
    lines = []
    for change in changes:
        old = pricing.get_plan(change.data["from_plan"])
        new = pricing.get_plan(change.data["to_plan"])
        changed_on = change.data["changed_on"]
        lines.append(InvoiceLine(f"Unused {old.name} plan from {changed_on:%d %b}", change.data["credit_cents"]))
        lines.append(InvoiceLine(f"{new.name} plan from {changed_on:%d %b}", change.data["charge_cents"]))
    return lines


def renew(store: Store, subscription: Subscription) -> Invoice:
    """Start the subscription's next period and invoice it, with the closing period's plan changes."""
    changes = events.plan_changes(store, subscription.id, subscription.period_start, subscription.period_end)
    subscription.period_start = subscription.period_end
    subscription.period_end = next_period_end(subscription.period_start)
    events.record(
        store,
        EventType.SUBSCRIPTION_RENEWED,
        account_id=subscription.account_id,
        subscription_id=subscription.id,
        data={"period_start": subscription.period_start},
    )
    account = store.accounts[subscription.account_id]
    return issue_invoice(store, account, subscription, adjustment_lines(changes))


def run_renewals(store: Store, today: date) -> list[Invoice]:
    """Renew every subscription whose period has ended by ``today``, and end the cancelled ones."""
    issued = []
    for subscription in list(store.subscriptions.values()):
        if subscription.status is SubscriptionStatus.ENDED or subscription.period_end > today:
            continue
        ends_on = events.cancellation_date(store, subscription.id)
        if ends_on is not None and ends_on <= subscription.period_end:
            subscription.status = SubscriptionStatus.ENDED
            events.record(
                store,
                EventType.SUBSCRIPTION_ENDED,
                account_id=subscription.account_id,
                subscription_id=subscription.id,
                data={"ended_on": subscription.period_end},
            )
            continue
        issued.append(renew(store, subscription))
    return issued
