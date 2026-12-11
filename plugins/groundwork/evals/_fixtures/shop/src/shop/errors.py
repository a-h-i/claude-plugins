"""HTTP errors a handler or loader raises; the router turns them into responses."""


class HttpError(Exception):
    status = 500

    def __init__(self, message):
        super().__init__(message)
        self.message = message


class Unauthorized(HttpError):
    status = 401


class NotFound(HttpError):
    status = 404


class Conflict(HttpError):
    status = 409
