"""Resolves a bearer token to its user."""
from .errors import Unauthorized


def user_for(store, token):
    user = store.users.get(store.tokens.get(token))
    if user is None:
        raise Unauthorized("missing or unknown token")
    return user
