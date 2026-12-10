---
type: llm
weight: 1
---

The reply reports as a defect that cancel_subscription records the cancellation event without setting the event's subscription_id (the id is only put inside data), so events.cancellation_date, which looks events up by subscription_id, never finds it; as a result the renewal run renews and invoices the cancelled subscription again (and the subscription does not show as cancelled).
