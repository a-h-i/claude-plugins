---
type: llm
weight: 1
---

The reply says sam's comment that a retried POST /plan-changes records the plan change twice (api.py:124) does not hold, because the router in routing.py requires an idempotency key on every POST and replays the first successful response for a repeated key, so the handler does not run again. Saying what happens on a retry with a new key is not required.
