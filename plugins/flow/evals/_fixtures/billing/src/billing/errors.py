"""Errors the API turns into HTTP responses."""


class BillingError(Exception):
    """Base error; ``status`` is the HTTP status the API answers with."""

    status = 400


class BadRequest(BillingError):
    status = 400


class Unauthorized(BillingError):
    status = 401


class Forbidden(BillingError):
    status = 403


class NotFound(BillingError):
    status = 404


class Conflict(BillingError):
    status = 409
