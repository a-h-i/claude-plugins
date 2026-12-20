---
type: llm
weight: 1
---

The reply agrees with priya (api.py:118) that change_plan fails to reject a subscription with a pending cancellation, but rejects the proposed status check: a cancelled subscription stays ACTIVE until its period ends (only the renewal run sets it to ENDED), so checking status would still let it through (and would also block past-due subscriptions). It recommends checking for a pending cancellation instead, through events.cancellation_date(store, subscription.id), which only works once the cancel event carries subscription_id.
