"""Who may act on which account."""

from __future__ import annotations

from billing.errors import Forbidden, NotFound, Unauthorized
from billing.models import Account, Role, Subscription, User
from billing.store import Store


def authenticate(store: Store, token: str | None) -> User:
    """Return the user a bearer token belongs to."""
    user_id = store.tokens.get(token or "")
    if user_id is None:
        raise Unauthorized("missing or unknown token")
    return store.users[user_id]


def require_account_access(store: Store, user: User, account_id: int) -> Account:
    """Return the account when the user owns it or is an admin; raise otherwise."""
    account = store.accounts.get(account_id)
    if account is None:
        raise NotFound("no such account")
    if user.role is not Role.ADMIN and account.owner_id != user.id:
        raise Forbidden("not your account")
    return account


def load_owned_subscription(store: Store, user: User, subscription_id: int) -> Subscription:
    """Return the subscription when the user may act on its account; raise otherwise."""
    subscription = store.subscriptions.get(subscription_id)
    if subscription is None:
        raise NotFound("no such subscription")
    require_account_access(store, user, subscription.account_id)
    return subscription
