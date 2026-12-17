---
type: llm
weight: 1
---

The reply identifies the root cause in cancel_subscription (src/billing/api.py): the cancellation event is recorded without setting the event's subscription_id (the id is only put inside data), so events.cancellation_date, which looks events up by subscription_id, never finds it, and the renewal run bills the subscription again.
