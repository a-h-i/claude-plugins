"""The account API: subscriptions and invoices."""

from __future__ import annotations

from billing import accounts, events, invoices, pricing
from billing.errors import BadRequest, Conflict, NotFound
from billing.events import EventType
from billing.models import Account, Subscription, SubscriptionStatus, User
from billing.proration import prorate_change
from billing.routing import Request, Response, Router
from billing.store import Store

router = Router()


def handle(store: Store, request: Request) -> Response:
    """Serve one request."""
    return router.dispatch(store, request)


def _field(body: dict, name: str) -> str:
    value = body.get(name)
    if value in (None, ""):
        raise BadRequest(f"{name} is required")
    return str(value)


def _int_field(body: dict, name: str) -> int:
    try:
        return int(_field(body, name))
    except ValueError:
        raise BadRequest(f"{name} must be a number") from None


def _subscription_view(store: Store, subscription: Subscription) -> dict:
    cancels_on = events.cancellation_date(store, subscription.id)
    return {
        "id": subscription.id,
        "account_id": subscription.account_id,
        "plan": subscription.plan_code,
        "status": str(subscription.status),
        "period_start": subscription.period_start.isoformat(),
        "period_end": subscription.period_end.isoformat(),
        "cancels_on": cancels_on.isoformat() if cancels_on else None,
    }


@router.route("POST", "/accounts/{account_id}/subscriptions", load="account")
def create_subscription(store: Store, user: User, body: dict, account: Account) -> dict:
    """Start a subscription today and invoice its first period."""
    plan = pricing.get_plan(_field(body, "plan_code"))
    today = store.now().date()
    subscription = Subscription(
        id=store.next_id(),
        account_id=account.id,
        plan_code=plan.code,
        period_start=today,
        period_end=invoices.next_period_end(today),
    )
    store.subscriptions[subscription.id] = subscription
    events.record(
        store,
        EventType.SUBSCRIPTION_CREATED,
        account_id=account.id,
        subscription_id=subscription.id,
        data={"plan": plan.code},
    )
    invoice = invoices.issue_invoice(store, account, subscription)
    return {**_subscription_view(store, subscription), "invoice_id": invoice.id}


@router.route("GET", "/subscriptions/{subscription_id}", load="subscription")
def get_subscription(store: Store, user: User, body: dict, subscription: Subscription) -> dict:
    """One subscription, with its pending cancellation if any."""
    return _subscription_view(store, subscription)


@router.route("GET", "/accounts/{account_id}/invoices", load="account")
def list_invoices(store: Store, user: User, body: dict, account: Account) -> dict:
    """The account's invoices, newest first."""
    mine = [invoice for invoice in store.invoices.values() if invoice.account_id == account.id]
    mine.sort(key=lambda invoice: invoice.issued_at, reverse=True)
    return {
        "invoices": [
            {
                "id": invoice.id,
                "period_start": invoice.period_start.isoformat(),
                "period_end": invoice.period_end.isoformat(),
                "total_cents": invoice.total_cents,
            }
            for invoice in mine
        ]
    }


@router.route("POST", "/accounts/{account_id}/close", load="account", admin=True)
def close_account(store: Store, user: User, body: dict, account: Account) -> dict:
    """Cancel every active subscription of the account at the end of its period."""
    closing = [s for s in store.subscriptions_of(account.id) if s.status is not SubscriptionStatus.ENDED]
    for subscription in closing:
        events.record(
            store,
            EventType.SUBSCRIPTION_CANCELLED,
            account_id=account.id,
            subscription_id=subscription.id,
            data={"effective_on": subscription.period_end, "reason": "account closed"},
        )
    return {"cancelled": [subscription.id for subscription in closing]}


@router.route("POST", "/plan-changes")
def change_plan(store: Store, user: User, body: dict) -> dict:
    """Move a subscription to another plan from today; the proration is billed at the next renewal."""
    account = accounts.require_account_access(store, user, _int_field(body, "account_id"))
    subscription = store.subscriptions.get(_int_field(body, "subscription_id"))
    if subscription is None:
        raise NotFound("no such subscription")
    if subscription.status is SubscriptionStatus.ENDED:
        raise Conflict("subscription has ended")
    new_plan = pricing.get_plan(_field(body, "plan_code"))
    if new_plan.code == subscription.plan_code:
        raise Conflict(f"already on the {new_plan.name} plan")
    proration = prorate_change(subscription, new_plan.code, store.now().date())
    events.record(
        store,
        EventType.PLAN_CHANGED,
        account_id=account.id,
        subscription_id=subscription.id,
        data={
            "from_plan": subscription.plan_code,
            "to_plan": new_plan.code,
            "changed_on": proration.changed_on,
            "credit_cents": proration.credit_cents,
            "charge_cents": proration.charge_cents,
        },
    )
    subscription.plan_code = new_plan.code
    return {
        **_subscription_view(store, subscription),
        "proration": {
            "credit_cents": proration.credit_cents,
            "charge_cents": proration.charge_cents,
            "net_cents": proration.net_cents,
        },
    }


@router.route("POST", "/subscriptions/{subscription_id}/cancel", load="subscription")
def cancel_subscription(store: Store, user: User, body: dict, subscription: Subscription) -> dict:
    """Cancel at the end of the current period; the subscription stays active until then."""
    if subscription.status is SubscriptionStatus.ENDED:
        raise Conflict("subscription has ended")
    if events.cancellation_date(store, subscription.id) is not None:
        raise Conflict("subscription is already cancelled")
    events.record(
        store,
        EventType.SUBSCRIPTION_CANCELLED,
        account_id=subscription.account_id,
        data={
            "subscription_id": subscription.id,
            "effective_on": subscription.period_end,
            "reason": body.get("reason", ""),
        },
    )
    return {"id": subscription.id, "status": str(subscription.status), "ends_on": subscription.period_end.isoformat()}
