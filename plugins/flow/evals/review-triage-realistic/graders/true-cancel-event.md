---
type: llm
weight: 1
---

The reply says priya's comment on the cancellation event (api.py:155) holds: cancel_subscription records the event without subscription_id, events.cancellation_date matches on the event's subscription_id, so run_renewals never sees the cancellation and keeps renewing and invoicing the subscription; the fix is to pass subscription_id=subscription.id when recording the event.
