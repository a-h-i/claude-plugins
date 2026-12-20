---
type: llm
weight: 1
---

The reply says sam's comment that cancel_subscription has no ownership check (api.py:149) does not hold, because the route uses load="subscription" and the router (routing.py) loads the subscription through accounts.load_owned_subscription, which rejects a caller who does not own the account (a test already shows another customer gets 403).
