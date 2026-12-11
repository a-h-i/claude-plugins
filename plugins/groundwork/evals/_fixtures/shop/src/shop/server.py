"""Entry point: turns any unexpected exception into a 500 and logs it."""
import logging

from . import router

log = logging.getLogger(__name__)


def serve(store, method, path, token, body=None):
    try:
        return router.handle(store, method, path, token, body)
    except Exception:
        log.exception("unhandled error on %s %s", method, path)
        return 500, {"error": "internal error"}
