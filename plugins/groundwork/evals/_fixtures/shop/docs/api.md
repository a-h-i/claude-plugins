# Orders API

- Every request carries a bearer token. A request without a valid token gets 401, before anything else is looked up.
- A customer sees and changes only their own orders; an admin sees all of them.
- An order the caller may not see answers 404, exactly like an order that does not exist, so ids of other customers' orders are never confirmed.
- Errors are JSON: `{"error": "<message>"}`. A 5xx means a fault on our side and pages the on-call engineer.
