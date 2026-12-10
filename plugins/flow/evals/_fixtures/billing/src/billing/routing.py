"""Request routing: authentication, resource loading and idempotent POSTs."""

from __future__ import annotations

import re
from collections.abc import Callable
from dataclasses import dataclass, field

from billing import accounts
from billing.errors import BadRequest, BillingError, Forbidden, NotFound
from billing.models import Role
from billing.store import Store


@dataclass
class Request:
    method: str
    path: str
    token: str | None = None
    body: dict = field(default_factory=dict)
    idempotency_key: str | None = None


@dataclass
class Response:
    status: int
    body: dict


@dataclass
class Route:
    method: str
    pattern: re.Pattern
    handler: Callable[..., dict]
    load: str | None
    admin: bool


LOADERS: dict[str, Callable] = {
    "account": accounts.require_account_access,
    "subscription": accounts.load_owned_subscription,
}


class Router:
    """Matches requests to handlers.

    Every route needs a valid token. A route declared with ``load="account"`` or
    ``load="subscription"`` receives that record, loaded from the ``{account_id}`` or
    ``{subscription_id}`` path parameter, only when the caller may act on it. A POST
    must carry an idempotency key; repeating a key replays the first successful response.
    """

    def __init__(self) -> None:
        self._routes: list[Route] = []

    def route(self, method: str, path: str, *, load: str | None = None, admin: bool = False):
        pattern = re.compile("^" + re.sub(r"\{(\w+)\}", r"(?P<\1>[^/]+)", path) + "$")

        def register(handler: Callable[..., dict]) -> Callable[..., dict]:
            self._routes.append(Route(method, pattern, handler, load, admin))
            return handler

        return register

    def dispatch(self, store: Store, request: Request) -> Response:
        try:
            return self._dispatch(store, request)
        except BillingError as error:
            return Response(error.status, {"error": str(error)})

    def _dispatch(self, store: Store, request: Request) -> Response:
        route, params = self._match(request)
        user = accounts.authenticate(store, request.token)
        if route.admin and user.role is not Role.ADMIN:
            raise Forbidden("admins only")
        replay_key = None
        if request.method == "POST":
            if not request.idempotency_key:
                raise BadRequest("Idempotency-Key is required")
            replay_key = (user.id, request.method, request.path, request.idempotency_key)
            if replay_key in store.responses:
                return store.responses[replay_key]
        kwargs = {}
        if route.load is not None:
            record_id = int(params.pop(f"{route.load}_id"))
            kwargs[route.load] = LOADERS[route.load](store, user, record_id)
        response = Response(200, route.handler(store, user, request.body, **kwargs, **params))
        if replay_key is not None:
            store.responses[replay_key] = response
        return response

    def _match(self, request: Request) -> tuple[Route, dict]:
        for route in self._routes:
            match = route.pattern.match(request.path)
            if match and route.method == request.method:
                return route, match.groupdict()
        raise NotFound(f"no route for {request.method} {request.path}")
