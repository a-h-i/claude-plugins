"""Routes a request to its handler, loading the record the route names first."""
from . import auth, orders
from .errors import HttpError

ROUTES = [
    ("GET", "/orders", orders.index, None),
    ("GET", "/orders/{id}", orders.show, "order"),
    ("POST", "/orders/{id}/cancel", orders.cancel, "order"),
    ("DELETE", "/orders/{id}", orders.delete, "order"),
]

LOADERS = {"order": orders.load_owned}


def match(method, path):
    parts = path.strip("/").split("/")
    for route_method, pattern, handler, load in ROUTES:
        expected = pattern.strip("/").split("/")
        if route_method != method or len(expected) != len(parts):
            continue
        params = {}
        for want, got in zip(expected, parts):
            if want.startswith("{"):
                params[want[1:-1]] = got
            elif want != got:
                break
        else:
            return handler, load, params
    return None


def handle(store, method, path, token, body=None):
    try:
        user = auth.user_for(store, token)
        route = match(method, path)
        if route is None:
            return 404, {"error": "no such route"}
        handler, load, params = route
        if load:
            record = LOADERS[load](store, user, int(params["id"]))
            return 200, handler(store, user, record, body)
        return 200, handler(store, user, body)
    except HttpError as error:
        return error.status, {"error": error.message}
