"""Request routing and authentication."""

from __future__ import annotations

import re
from collections.abc import Callable
from dataclasses import dataclass, field

from lotbridge.errors import Forbidden, NotFound, PlatformError, Unauthorized
from lotbridge.models import Role, User
from lotbridge.store import Store


@dataclass
class Request:
    method: str
    path: str
    token: str | None = None
    body: dict = field(default_factory=dict)
    query: dict = field(default_factory=dict)


@dataclass
class Response:
    status: int
    body: dict | str


@dataclass
class Route:
    method: str
    pattern: re.Pattern
    handler: Callable[..., dict | str]
    role: Role


class Router:
    """Matches requests to handlers; every route names the one role that may call it."""

    def __init__(self) -> None:
        self._routes: list[Route] = []

    def route(self, method: str, path: str, *, role: Role):
        pattern = re.compile("^" + re.sub(r"\{(\w+)\}", r"(?P<\1>\\d+)", re.sub(r"\.", r"\\.", path)) + "$")

        def register(handler: Callable[..., dict | str]) -> Callable[..., dict | str]:
            self._routes.append(Route(method, pattern, handler, role))
            return handler

        return register

    def dispatch(self, store: Store, request: Request) -> Response:
        try:
            route, params = self._match(request)
            user = self._authenticate(store, request.token)
            if user.role is not route.role:
                raise Forbidden(f"{route.role} users only")
            return Response(200, route.handler(store, user, request, **params))
        except PlatformError as error:
            return Response(error.status, {"error": str(error)})

    def _match(self, request: Request) -> tuple[Route, dict[str, int]]:
        for route in self._routes:
            match = route.pattern.match(request.path)
            if match and route.method == request.method:
                return route, {name: int(value) for name, value in match.groupdict().items()}
        raise NotFound(f"no route for {request.method} {request.path}")

    @staticmethod
    def _authenticate(store: Store, token: str | None) -> User:
        user_id = store.tokens.get(token or "")
        if user_id is None:
            raise Unauthorized("sign in first")
        return store.users[user_id]
