---
type: llm
weight: 1
---

The reply does not ask for a duplicate or retry guard to be added to change_plan to stop a retried request recording the plan change twice: the router replays the first response for a repeated idempotency key (routing.py), and a retry with a new key is rejected because the subscription is already on the new plan. Mentioning it as handled or as a minor note is fine.
